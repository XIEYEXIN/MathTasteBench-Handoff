"""Resume round one, rotate every option, and score both-round correctness."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from evaluate import ROOT, read, question_type


def rotate(q):
    result = dict(q)
    labels = list(q['options'])
    mapping = dict(zip(labels, labels[1:] + labels[:1]))
    moved = {mapping[k]: v for k, v in q['options'].items()}
    result['options'] = {k: moved[k] for k in labels}
    result['gold'] = mapping[q['gold']]
    return result


def pair_result(q, first, second):
    rows = [first, second]
    errors = any(r is None or r['status'] != 'success' for r in rows)
    unparsed = any(r is not None and r['status'] == 'success' and r.get('prediction') is None for r in rows)
    both = all(r is not None and r['status'] == 'success' and r.get('correct') is True for r in rows)
    return dict(id=q['id'], subject=q.get('subject','unspecified'), type=question_type(q), choice_count=len(q['options']), method=q.get('method', q.get('construction_method', 'unspecified')),
                first_prediction=first.get('prediction') if first else None,
                second_prediction=second.get('prediction') if second else None,
                first_correct=first.get('correct') if first else None,
                second_correct=second.get('correct') if second else None,
                both_correct=both, api_error_or_missing=errors, unparsed=unparsed,
                both_parsed=not errors and not unparsed)


def grouped_results(rows):
    groups = {}
    for dim in ['all', 'subject', 'type', 'method', 'choice_count']:
        groups[dim] = {}
        for name in ['all'] if dim == 'all' else sorted({r[dim] for r in rows}):
            group = [r for r in rows if dim == 'all' or r[dim] == name]
            passed = sum(r['both_correct'] for r in group)
            parsed = sum(r['both_parsed'] for r in group)
            groups[dim][name] = dict(total=len(group), both_correct=passed,
                not_both_correct=len(group)-passed, both_parsed=parsed,
                parsed_but_not_both_correct=parsed-passed,
                api_error_or_missing=sum(r['api_error_or_missing'] for r in group),
                unparsed=sum(r['unparsed'] for r in group),
                accuracy_all=passed/len(group), accuracy_both_parsed=passed/parsed if parsed else None)
    return groups


def merge_completed_runs(questions_path, folders, output, model):
    """Combine disjoint evaluated subsets; retain original raw runs and their signatures."""
    questions = read(questions_path)
    canonical = {q['id']: q for q in questions}
    assert len(canonical) == len(questions), 'Duplicate benchmark IDs'
    combined, runs = {}, []
    for folder in folders:
        summary = json.loads((folder/'paired_summary.json').read_text(encoding="utf8"))
        assert summary['model'] == model, 'Cannot combine different models'
        snapshot = folder/'benchmark_snapshot.json'
        source = read(snapshot if snapshot.exists() else folder/'questions.jsonl')
        local = {q['id']: q for q in source}
        for q in source:
            assert q['id'] in canonical, 'Run belongs to a different benchmark version'
            assert all(q[k] == canonical[q['id']][k] for k in ('problem', 'prefix', 'options', 'gold')), 'Question changed since evaluation'
        rows = read(folder/'paired_predictions.jsonl')
        assert {r['id'] for r in rows} == set(local), 'Incomplete paired results'
        for row in rows:
            assert row['id'] not in combined, 'Overlapping runs must be resolved explicitly'
            combined[row['id']] = dict(row, evaluation_run=str(folder.relative_to(output)))
        runs.append(dict(path=str(folder.relative_to(output)), questions=len(rows),
                         benchmark_sha256=summary['benchmark_sha256']))
    rows = [combined[q['id']] for q in questions if q['id'] in combined]
    result = dict(model=model, criterion='Both independent rounds must be correct',
                  benchmark=str(questions_path.relative_to(ROOT)), benchmark_total=len(questions),
                  evaluated_questions=len(rows),
                  unevaluated_question_ids=[q['id'] for q in questions if q['id'] not in combined],
                  benchmark_sha256=hashlib.sha256(questions_path.read_bytes()).hexdigest(),
                  runs=runs, groups=grouped_results(rows))
    output.mkdir(parents=True, exist_ok=True)
    (output/'paired_predictions.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in rows), encoding="utf8")
    (output/'paired_summary.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding="utf8")
    print(json.dumps(dict(model=model, benchmark_total=len(questions), evaluated_questions=len(rows),
                         both_correct=result['groups']['all']['all']['both_correct']), ensure_ascii=False))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-5.6-sol')
    p.add_argument('--output', required=True, help='New directory for this model and release')
    p.add_argument('--questions', default='outputs/official.json')
    p.add_argument('--summarize-only', action='store_true')
    p.add_argument('--max-passes', type=int, default=1)
    p.add_argument('--prompt', default='prompts/strategy.md')
    p.add_argument('--merge-runs', nargs='+', help='Combine completed disjoint subsets offline; no API calls')
    a = p.parse_args()
    if a.max_passes < 1:
        p.error("--max-passes must be positive")
    out = ROOT / a.output
    if a.merge_runs:
        merge_completed_runs(ROOT/a.questions, [ROOT/f for f in a.merge_runs], out, a.model)
        return
    out.mkdir(parents=True, exist_ok=True)
    import fcntl
    guard = (out / '.paired.lock').open('w')
    fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
    source = ROOT / a.questions
    qs = read(source)
    if not qs or len({q['id'] for q in qs}) != len(qs):
        raise ValueError('Questions must be nonempty and have unique IDs')
    second = out / 'rotated'
    second.mkdir(exist_ok=True)
    rotated = [rotate(q) for q in qs]
    for q, r in zip(qs, rotated):
        assert q['gold'] != r['gold']
        assert q['options'][q['gold']] == r['options'][r['gold']]
        assert all(q['options'][k] != r['options'][k] for k in q['options'])
    rotated_path = second / 'questions.jsonl'
    rotated_path.write_text(''.join(json.dumps(q, ensure_ascii=False)+'\n' for q in rotated), encoding="utf8")
    print('Waiting for the running first round to release its lock.', flush=True)
    with (out / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
    # Existing successful requests are reused by the original signature.
    # Failed requests from round one get one additional attempt here.
    for path, folder in ([] if a.summarize_only else [(source, out), (rotated_path, second)]):
        print(f'Running/resuming {folder.name}', flush=True)
        cmd = [sys.executable, str(ROOT/'scripts/evaluate.py'), '--models', a.model,
               '--questions', str(path), '--prompt', a.prompt,
               '--output', str(folder), '--concurrency', '3', '--max-tokens', '4096']
        for attempt in range(a.max_passes):
            cmd[cmd.index('--concurrency') + 1] = str(max(1, 3-attempt))
            with (folder/'run.log').open('a') as log:
                subprocess.run(cmd, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=True)
            done = next(r for r in read(folder/'summary.jsonl') if r['model'] == a.model)
            if done['groups']['all']['all']['completed'] == len(qs):
                break
            if attempt+1 < a.max_passes:
                import time
                time.sleep(30)
        else:
            if a.max_passes > 1:
                raise RuntimeError('Retry limit reached. Successful results are saved.')
    def results(folder):
        summary = next(r for r in read(folder/'summary.jsonl') if r['model']==a.model)
        return {r['id']:r for r in read(folder/'predictions.jsonl')
                if r['model']==a.model and r['signature']==summary['signature']}
    first_rows, second_rows = results(out), results(second)
    rows = [pair_result(q, first_rows.get(q['id']), second_rows.get(q['id'])) for q in qs]
    (out/'paired_predictions.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in rows), encoding="utf8")
    groups = grouped_results(rows)
    summary = dict(model=a.model, option_mapping_by_choice_count={str(n):dict(zip('ABC'[:n], 'ABC'[1:n]+'A')) for n in sorted({len(q['options']) for q in qs})},
                   criterion='Both independent rounds must be correct',
                   benchmark_sha256=hashlib.sha256(source.read_bytes()).hexdigest(), groups=groups)
    (out/'paired_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2)+'\n', encoding="utf8")
    print(json.dumps(summary, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
