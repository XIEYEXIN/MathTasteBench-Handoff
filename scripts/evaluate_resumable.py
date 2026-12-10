"""Run a single-model evaluation, retrying failed/missing requests only."""
import argparse
import fcntl
import json
import subprocess
import sys
import time

from evaluate import ROOT, read


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--model',required=True)
    p.add_argument('--output',required=True)
    p.add_argument('--max-passes',type=int,default=5)
    p.add_argument('--questions',default='outputs/detour/questions.json')
    p.add_argument('--prompt',default='prompts/eval_variable_choice.md')
    a=p.parse_args()
    out=ROOT/a.output;out.mkdir(parents=True,exist_ok=True)
    lock=(out/'.resume.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    target=len(read(ROOT/a.questions))
    if target == 0:
        raise ValueError('No evaluation questions found')
    for attempt in range(a.max_passes):
        concurrency=max(1,3-attempt)
        print(f'Pass {attempt+1}/{a.max_passes}, concurrency={concurrency}; reusing successful requests.',flush=True)
        command=[sys.executable,str(ROOT/'scripts/evaluate.py'),'--models',a.model,
                 '--questions',a.questions,
                 '--prompt',a.prompt,'--output',str(out),
                 '--concurrency',str(concurrency),'--max-tokens','4096']
        subprocess.run(command,cwd=ROOT,check=True)
        summary=next(s for s in read(out/'summary.jsonl') if s['model']==a.model)
        counts=summary['groups']['all']['all']
        print(f'Progress: {counts["completed"]}/{target} responses, {counts["errors"]} failed/skipped, {counts["unparsed"]} unparsed.',flush=True)
        if counts['completed']==target:
            print('COMPLETE: every benchmark question has a successful API response.',flush=True)
            return
        if attempt+1<a.max_passes:
            print('Waiting 30 seconds before retrying failed requests.',flush=True)
            time.sleep(30)
    raise RuntimeError('Retry limit reached; evaluation remains incomplete. Successful results are saved.')


if __name__=='__main__':main()
