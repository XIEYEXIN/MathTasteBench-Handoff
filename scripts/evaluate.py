"""Evaluate MathTasteBench using the relay's Chat Completions API."""
import argparse, asyncio, collections, hashlib, json, os, re, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    if not path.exists():
        return []
    if path.suffix == '.json':
        data = json.loads(path.read_text(encoding="utf8"))
        if isinstance(data, dict) and 'question_files' in data:
            rows, loaded = [], {}
            for part in data['question_files']:
                source = path.parent / part['file']
                if source not in loaded:
                    fingerprint = hashlib.sha256(source.read_bytes()).hexdigest()
                    if fingerprint != part['sha256']:
                        raise ValueError(f'{source}: question file changed')
                    loaded[source] = fingerprint, read(source)
                fingerprint, questions = loaded[source]
                if fingerprint != part['sha256']:
                    raise ValueError(f'{source}: inconsistent file hash')
                if 'include_ids' in part:
                    # A newer edition can retain selected decisions from a frozen earlier edition.
                    by_id = {q['id']: q for q in questions}
                    ids = part['include_ids']
                    if ('exclude_ids' in part or len(by_id) != len(questions)
                            or len(set(ids)) != len(ids) or set(ids) - by_id.keys()):
                        raise ValueError(f'{source}: invalid selection')
                    batch = [by_id[key] for key in ids]
                else:
                    excluded = set(part.get('exclude_ids', []))
                    batch = [q for q in questions if q['id'] not in excluded]
                if len(batch) != part['count']:
                    raise ValueError(f'{source}: unexpected question count')
                if 'replace_ids' in part:
                    # Apply a positional replacement to a checked base edition.
                    targets = part['replace_ids']
                    slots = {q['id']: i for i, q in enumerate(rows)}
                    if (not isinstance(targets, list) or len(set(targets)) != len(batch)
                            or len(targets) != len(batch) or len(slots) != len(rows)
                            or set(targets) - slots.keys() or any(q['id'] in slots for q in batch)):
                        raise ValueError(f'{source}: invalid replacement')
                    for uid, q in zip(targets, batch):
                        rows[slots[uid]] = q
                else:
                    rows.extend(batch)
            if len(rows) != data['count'] or len({q['id'] for q in rows}) != len(rows):
                raise ValueError(f'{path}: inconsistent question count or duplicate IDs')
            return rows
        rows = data.get('questions') if isinstance(data, dict) else data
        if not isinstance(rows, list):
            raise ValueError(f'{path}: expected a question list or an object containing questions')
        return rows
    return [json.loads(s) for s in path.read_text(encoding="utf8").splitlines() if s.strip()]

def question_type(q):
    if q.get('variant'):
        return q['variant']
    if 'after_step' in q:
        return 'initial' if q['after_step']==0 else 'intermediate'
    return 'detour'
def answer(text, labels='AB'):
    text=text.strip()
    chars=re.escape(labels)
    if re.fullmatch(rf'[{chars}][.!。]?',text): return text[0]
    hits=re.findall(rf'(?:answer|option|choice|答案|选项)\s*(?:is|:|：)?\s*\**([{chars}])\b',text,re.I)
    if hits: return hits[-1].upper()
    tail=re.search(rf'(?:^|\n)\s*\**([{chars}])\**[.!。]?\s*$',text)
    if tail: return tail[1]
    leading=re.match(rf'^\s*\**([{chars}])\**[.、:：]\s+',text)
    return leading[1] if leading else None
async def main():
    import httpx
    from dotenv import load_dotenv
    p=argparse.ArgumentParser()
    p.add_argument('--models',nargs='+',required=True)
    p.add_argument('--limit',type=int,default=0)
    p.add_argument('--concurrency',type=int,default=3)
    p.add_argument('--max-tokens',type=int,default=4096)
    p.add_argument('--output',default='runs/api')
    p.add_argument('--questions',default='outputs/official.json')
    p.add_argument('--prompt',default='prompts/strategy.md')
    a=p.parse_args()
    if a.concurrency<1 or a.max_tokens<1 or a.limit<0: p.error('Invalid numeric argument')
    load_dotenv(ROOT/'.env')
    template=(ROOT/a.prompt).read_text(encoding="utf8")
    qs=read(ROOT/a.questions)
    if not qs: raise ValueError('Benchmark is empty or missing')
    if a.limit: qs=qs[:a.limit]
    for q in qs:
        options=q.get('options') or {'A':q['option_a'],'B':q['option_b']}
        q['option_labels']=''.join(options)
        q['options_text']='\n\n'.join(f'{label}. {idea}' for label,idea in options.items())
        template.format(**q)  # fail before launching requests if the schema is incompatible
    out=ROOT/a.output;out.mkdir(parents=True,exist_ok=True)
    import fcntl
    lock=(out/'.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    path=out/'predictions.jsonl'; logs=out/'api_debug.log'
    base=os.environ['API_BASE'].rstrip('/')
    def append(path,row):
        with path.open('a',encoding='utf8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
    async with httpx.AsyncClient(timeout=240,trust_env=False,headers={'Authorization':'Bearer '+os.environ['API_KEY']}) as client:
        sem=asyncio.Semaphore(a.concurrency)
        for model in a.models:
            sig=hashlib.sha256(json.dumps([model,base,template,a.max_tokens,qs],sort_keys=True).encode()).hexdigest()
            print(f'Starting {model}: {len(qs)} questions, concurrency={a.concurrency}',flush=True)
            previous={r['id']:r for r in read(path) if r.get('signature')==sig and r.get('status')=='success'}
            halted=asyncio.Event()
            consecutive_errors=0
            halt_reason=''
            async def one(q):
                nonlocal consecutive_errors, halt_reason
                if q['id'] in previous:return previous[q['id']]
                async with sem:
                    start=time.monotonic(); row={'id':q['id'],'model':model,'signature':sig,'subject':q.get('subject','unspecified'),'type':question_type(q),'gold':q['gold'],'method':q.get('method',q.get('construction_method','unspecified'))}
                    if halted.is_set():
                        row.update(status='skipped',error='Circuit breaker: '+halt_reason,seconds=0)
                        append(path,row)
                        return row
                    print(f'{model} | {q["id"][:10]} | requesting',flush=True)
                    append(logs,{**row,'event':'started','time':time.time()})
                    try:
                        r=await client.post(base+'/chat/completions',json={'model':model,'messages':[{'role':'user','content':template.format(**q)}],'max_tokens':a.max_tokens})
                        if not r.is_success: raise RuntimeError(f'HTTP {r.status_code}: {r.text[:1500]}')
                        body=r.json();choice=body['choices'][0];msg=choice['message']
                        raw=msg.get('content') or ''; pred=answer(raw,q['option_labels'])
                        row.update(status='success',raw=raw,reasoning=msg.get('reasoning_content'),prediction=pred,correct=pred==q['gold'],finish_reason=choice.get('finish_reason'),usage=body.get('usage'),returned_model=body.get('model'))
                        consecutive_errors=0
                    except Exception as exc:
                        row.update(status='error',error=type(exc).__name__+': '+str(exc))
                        consecutive_errors+=1
                        unavailable=any(s in str(exc) for s in ['HTTP 401:', 'HTTP 403:', 'HTTP 404:'])
                        if unavailable or consecutive_errors>=5:
                            halt_reason=row['error']
                            halted.set()
                            print(f'{model} | STOP scheduling: {halt_reason}',flush=True)
                    row['seconds']=round(time.monotonic()-start,3)
                    append(path,row);append(logs,{k:v for k,v in row.items() if k not in {'raw','reasoning'}})
                    print(f'{model} | {q["id"][:10]} | {row["status"]} | prediction={row.get("prediction")} correct={row.get("correct")}',flush=True)
                    return row
            rows=await asyncio.gather(*(one(q) for q in qs))
            methods={q['id']:q.get('method',q.get('construction_method','unspecified')) for q in qs}
            choice_counts={q['id']:len(q.get('options',{'A':None,'B':None})) for q in qs}
            for row in rows:
                row['method']=methods[row['id']]
                row['choice_count']=choice_counts[row['id']]
            groups={}
            for dimension in ['all','subject','type','method','choice_count']:
                names=['all'] if dimension=='all' else sorted({r[dimension] for r in rows})
                groups[dimension]={}
                for name in names:
                    group=[r for r in rows if dimension=='all' or r[dimension]==name]
                    success=[r for r in group if r['status']=='success']
                    groups[dimension][name]={'total':len(group),'completed':len(success),'errors':len(group)-len(success),'unparsed':sum(r['prediction'] is None for r in success),'correct':sum(r['correct'] for r in success),'incorrect':sum(r['prediction'] is not None and not r['correct'] for r in success),'accuracy_completed':sum(r['correct'] for r in success)/len(success) if success else None}
            summaries=read(out/'summary.jsonl');summaries=[r for r in summaries if r['model']!=model]+[{'model':model,'signature':sig,'groups':groups}]
            (out/'summary.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in summaries), encoding="utf8")
            print(json.dumps(summaries[-1],ensure_ascii=False),flush=True)
if __name__=='__main__':asyncio.run(main())
