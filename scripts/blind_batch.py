"""Create isolated public question packets and score completed blind answers offline."""
import argparse
import hashlib
from decimal import Decimal, ROUND_HALF_UP
import json
import random
import secrets
from pathlib import Path

from evaluate import answer, read
from evaluate_paired import pair_result, rotate


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def original_manifest_digest(path):
    """Restore the identity of an existing question manifest after a results-only update."""
    if path.suffix != ".json":
        return digest(path)
    doc = json.loads(path.read_bytes())
    if not isinstance(doc, dict) or "evaluation" not in doc or "question_files" not in doc:
        return digest(path)
    doc.pop("evaluation")
    doc["question_files"] = [
        {("gpt_5_6_sol_results" if k == "historical_gpt_5_6_sol_results" else k): v
         for k, v in part.items()} for part in doc["question_files"]
    ]
    original = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf8")
    return hashlib.sha256(original).hexdigest()


def json_file(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def json_lines(path, rows):
    with path.open("w", encoding="utf-8", newline="\n") as out:
        for row in rows:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")


def prepare(args):
    qs = read(args.questions)
    if not qs or len({q["id"] for q in qs}) != len(qs) or args.batch_size < 1:
        raise ValueError("Expected unique questions and a positive packet size")
    if args.prompt:
        template = args.prompt.read_text(encoding="utf-8")
        prompt_id = digest(args.prompt)
    else:
        from challenge import render
        from compare_sol import CONFIG, TEMPLATES
        template = None
        body = json.dumps([CONFIG["instruction"], TEMPLATES], sort_keys=True)
        prompt_id = hashlib.sha256(body.encode()).hexdigest()
    rng = random.SystemRandom()
    groups = [[], []]
    for q in qs:
        labels = "".join(q["options"])
        if labels not in ("AB", "BA", "ABC") or q["gold"] not in labels or len(set(q["options"].values())) != len(labels):
            raise ValueError("Invalid choices for " + q["id"])
        start = rng.randrange(2)
        for index, variant in enumerate([q, rotate(q)]):
            options = variant["options"]
            if template is None:
                prompt = render(q, ("original", "rotated")[index])
            else:
                prompt = template.format(problem=q["problem"], prefix=q["prefix"], option_labels=labels,
                                         options_text="\n\n".join(k + ". " + v for k, v in options.items()))
            public = {"key": secrets.token_hex(16), "prompt": prompt}
            private = {"id": q["id"], "order": ["original", "rotated"][index], "gold": variant["gold"]}
            groups[(start + index) % 2].append((public, private))
    args.run.mkdir(parents=True, exist_ok=False)
    packets = args.run / "public"
    packets.mkdir()
    (args.run / "replies").mkdir()
    manifest = {"questions_sha256": digest(args.questions), "prompt_sha256": prompt_id,
                "questions_without_evaluation_sha256": original_manifest_digest(args.questions),
                "template_mode": "custom" if args.prompt else "codex_by_source", "packets": {}, "keys": {}}
    origins = {q["id"]: q.get("problem_id") or q["id"] for q in qs}
    for group in groups:
        rng.shuffle(group)
        # Keep alternative decision points from the same problem in separate contexts.
        buckets = []
        for item in group:
            origin = origins[item[1]["id"]]
            for batch, sources in buckets:
                if len(batch) < args.batch_size and origin not in sources:
                    break
            else:
                batch, sources = [], set()
                buckets.append((batch, sources))
            batch.append(item)
            sources.add(origin)
        for batch, _ in buckets:
            name = "packet-%04d.jsonl" % (len(manifest["packets"]) + 1)
            json_lines(packets / name, (pub for pub, _ in batch))
            manifest["packets"][name] = digest(packets / name)
            for pub, private in batch:
                manifest["keys"][pub["key"]] = dict(private, packet=name)
    json_file(args.run / "freeze.json", manifest)
    print(f'{len(qs)} questions, {2 * len(qs)} judgments, {len(manifest["packets"])} independent packets')


def score(args):
    manifest = json.loads((args.run / "freeze.json").read_text(encoding="utf-8"))
    if (digest(args.questions) != manifest["questions_sha256"] and
            original_manifest_digest(args.questions) != manifest.get(
                "questions_without_evaluation_sha256", manifest["questions_sha256"])):
        raise ValueError("Frozen question file changed")
    qs = read(args.questions)
    by_id = {q["id"]: q for q in qs}
    responses = []
    seen = {}
    replies = args.run / "replies"
    if {p.name for p in replies.glob("*.jsonl")} != set(manifest["packets"]):
        raise ValueError("Expected exactly one reply file per packet")
    for name, sha in manifest["packets"].items():
        if digest(args.run / "public" / name) != sha:
            raise ValueError("Frozen packet changed: " + name)
        for row in read(replies / name):
            key = row["key"]
            meta = manifest["keys"].get(key)
            if not meta or meta["packet"] != name or not isinstance(row["raw"], str):
                raise ValueError("Unexpected key, packet or raw response")
            pair = (meta["id"], meta["order"])
            if pair in seen:
                raise ValueError("Duplicate reply: " + key)
            pred = answer(row["raw"], "".join(by_id[meta["id"]]["options"]))
            record = dict(meta, key=key, model=args.model, effort=args.effort, raw=row["raw"],
                          prediction=pred, correct=pred == meta["gold"], status="success")
            seen[pair] = record
            responses.append(record)
    if len(responses) != 2 * len(qs):
        raise ValueError("Incomplete set of replies")
    pairs = [pair_result(q, seen[q["id"], "original"], seen[q["id"], "rotated"]) for q in qs]
    both = sum(p["both_correct"] for p in pairs)
    one = sum(p["both_parsed"] and p["first_correct"] != p["second_correct"] for p in pairs)
    parsed = sum(p["both_parsed"] for p in pairs)
    summary = dict(questions=len(qs), original_and_rotated_responses=len(responses), model=args.model,
                   effort=args.effort, both_correct=both, exactly_one_correct_both_parsed=one,
                   both_wrong_both_parsed=parsed-both-one, pairs_with_parse_failure=len(qs)-parsed,
                   pass_rate=both / len(qs), questions_sha256=manifest["questions_sha256"],
                   prompt_sha256=manifest["prompt_sha256"])
    result = args.run / "results"
    result.mkdir(exist_ok=False)
    json_lines(result / "responses.jsonl", responses)
    json_lines(result / "paired_predictions.jsonl", pairs)
    json_file(result / "summary.json", summary)
    print(json.dumps(summary))


def summary(args):
    """Default to unified Codex results and retain the older source-level scores."""
    path = args.questions
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if "protocol_sha256" in manifest.get("evaluation", {}):
        if args.historical:
            raise ValueError("For historical results, use --questions outputs/official_450.json")
        if manifest.get("edition") == 4:
            import balance
            if digest(path) != digest(balance.OFFICIAL):
                raise ValueError("Use the published fourth-edition manifest")
            return balance.report(details=args.details)
        if manifest.get("edition") == 3:
            from refinement import verify
        else:
            from challenge import verify
        return verify(args.details, path)
    if "evaluation" in manifest and not args.historical:
        from compare_sol import report_official
        return report_official(path, args.details)
    questions = {q["id"]: q for q in read(path)}
    totals, details = {}, {}
    passed = 0
    for part in manifest["question_files"]:
        excluded = set(part.get("exclude_ids", []))
        expected = {q["id"] for q in read(path.parent / part["file"])} - excluded
        correct = 0
        files = part.get("historical_gpt_5_6_sol_results", part.get("gpt_5_6_sol_results", []))
        for result in files:
            for row in read(path.parent / result):
                key = row["id"]
                if key in excluded:
                    continue
                if key not in expected:
                    raise ValueError(f"{result}: unexpected or duplicate answer for {key}")
                expected.remove(key)
                q = questions[key]
                first = row["first_prediction"] == q["gold"]
                second = row["second_prediction"] == rotate(q)["gold"]
                if (first, second, first and second) != (
                    row["first_correct"], row["second_correct"], row["both_correct"]
                ):
                    raise ValueError(f"{result}: score mismatch for {key}")
                correct += first and second
                label = q.get("source", "aops")
                if label == "arxiv":
                    label = q["method"]
                wins, size = details.get(label, (0, 0))
                details[label] = wins + (first and second), size + 1
        if expected:
            raise ValueError(f"{part['file']}: missing answers for {sorted(expected)}")
        group = part.get("group", part["file"])
        wins, size = totals.get(group, (0, 0))
        totals[group] = wins+correct, size+part["count"]
        passed += correct
    for group, (wins, size) in (details if args.details else totals).items():
        percent = (Decimal(100*wins)/size).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        print(f"{group}: {wins}/{size} ({percent}%)")
    print(f"{manifest['category']} historical GPT-5.6-Sol: {passed}/{len(questions)} ({passed/len(questions):.1%})")


def export_items(args):
    questions = read(args.questions)
    if not questions:
        raise ValueError("Empty or missing question set")
    with args.output.open("x", encoding="utf8", newline="\n") as out:
        for q in questions:
            out.write(json.dumps(q, ensure_ascii=False) + "\n")
    print(f"Exported {len(questions)} items with answers. Do not use as a blind packet.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    p = actions.add_parser("prepare")
    p.add_argument("--prompt", type=Path, help="Override the archived Codex instructions and source-specific template")
    p.add_argument("--batch-size", default=1, type=int)
    s = actions.add_parser("score")
    s.add_argument("--model", required=True)
    s.add_argument("--effort", default="unknown")
    report = actions.add_parser("summary", help="Verify Codex results or archived historical scores")
    report.add_argument("--questions", required=True, type=Path)
    report.add_argument("--historical", action="store_true", help="Use the original GPT-5.6-Sol batches")
    report.add_argument("--details", action="store_true", help="Break down the score by source/method")
    export = actions.add_parser("export", help="Write verified questions including gold and provenance")
    export.add_argument("--questions", required=True, type=Path)
    export.add_argument("--output", required=True, type=Path)
    for command in (p, s):
        command.add_argument("--questions", required=True, type=Path)
        command.add_argument("--run", required=True, type=Path)
    args = parser.parse_args()
    {"prepare": prepare, "score": score, "summary": summary, "export": export_items}[args.action](args)
