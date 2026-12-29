"""Reconstruct Luna's disjoint comparison and its separate external task denominators.

The v5 corpus, overlap components, tool versions and upstream evaluators are
read-only. Only the new manifest and original Luna outputs are stored here.
"""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
import argparse

import fifth_external as x
import iteration as it
from fifth import require, digest, obj, read
from fifth_next import signature

ROOT = it.HOME
FILE = ROOT / "external.json"
ROWS = ROOT / "external.jsonl"
SEED = "MathTasteBench/5.1/outside"
UNUSED = {"proof:352","proof:384","proof:412"}
CLOSE = "m500:test/intermediate_algebra/1300.json"
DICE = "process:math-661"
SWAPS = "8b41b2b31d20514415e732fac642d2f0c9c5844b621c7a79207508cbea6b5792"
FIXED = None


def rank(uid):
    return digest(SEED + "/" + uid)


def name(uid):
    return uid.split(":")[0]


def inventory(root, base, data):
    """Only draw eligible data. Connected components are the units of comparison."""
    tags={uid:s for s,uid in x.strata(root,data)}
    select=base["selection"]
    mothers={u:x.family(u,d) for u,d in data.items()}
    groups={u:select["groups"].get(m,m) for u,m in mothers.items()}
    exclude=set(select["rejects"])|set(select["excluded"])
    blocked={groups[u] for u in data if mothers[u] in exclude or u in UNUSED}
    # The sole historical edge for this dice problem came from the digit string
    # 112233445566 matching the surface of a transposition list. Keep it out
    # of alignment, but count its independent solution in the full MATH split.
    require(base["near"][DICE]=={SWAPS:{"formula":.71721}} and
            select["excluded"][DICE]==["hist:"+SWAPS] and groups[DICE]==DICE and
            not any(v==DICE for v in select["groups"].values()),"Revisit the manual edge")
    valid={u for u in tags if groups[u] not in blocked}|{DICE}
    require(set(UNSUPPORTED)<=valid,"Unexpected MiniF2F eligibility")
    valid-=set(UNSUPPORTED)
    require(set(base["order"])<=valid,"Original pilot no longer comparable")
    return tags,mothers,groups,blocked,valid


def series(root, base, data):
    tags,mothers,groups,blocked,valid=inventory(root,base,data)
    primary=base["order"]
    first=base["pilot"]
    scheduled=set()
    assigned={}
    panels=[]
    ignored=set()
    def add(label, ordered, full=False):
        ids=[]
        for u in ordered:
            if u in scheduled:
                continue
            require(u in valid,u)
            if not full and groups[u] in assigned and assigned[groups[u]]!=mothers[u]:
                ignored.add(u)
                continue
            ids.append(u)
            scheduled.add(u)
            if groups[u] not in (groups[CLOSE],groups[DICE]):
                assigned.setdefault(groups[u],mothers[u])
        if ids:
            panels.append((label,ids))
    def family_order(which):
        return sorted((u for u in valid if which(u)),key=lambda u:(rank(mothers[u]),rank(u)))
    def families(label, ds, full=False):
        add(label,family_order(lambda u:name(u)==ds),full)
    add("pilot",primary[:first])
    add("bridge",primary[first:])
    require(scheduled==set(primary), "Anchor panel")
    families("m500","m500",True)
    families("graph","graph",True)
    families("construct","mc",True)
    families("search","chain",True)
    # OCW questions in mathematics have several answer formats. Retain the fixed,
    # reference-tested subset. Original pilot examples in astrophysics stay separate.
    add("ocw",family_order(lambda u:tags[u] in ("ocw.math","ocw.symbolic")),True)
    # First broaden proof completion, then spend the next tier on competition error detection.
    def select_quota(fn,size):
        result=[]
        taken=set(assigned)
        for u in family_order(fn):
            if groups[u] in taken:
                continue
            result.append(u)
            taken.add(groups[u])
            if len(result)==size:
                break
        return result
    written=[]
    for t in ("Basic","Advanced"):
        written+=select_quota(lambda u:tags[u]=="imo."+t,2)
    add("written",written)
    formal=[]
    for s in ("algebra","nt","competition"):
        formal+=select_quota(lambda u:tags[u]=="mini."+s,6)
    add("formal",formal)
    add("critique",family_order(lambda u:tags[u].startswith("process.math.")),True)
    families("perturb","perturb")
    families("proof","proof")
    add("lean",family_order(lambda u:tags[u] in ("mini.algebra","mini.nt","mini.competition")))
    return panels,assigned,ignored



# Failures of the original statements with the pinned six imports, identified
# before any Luna calls on external items. No proof is scored during this check.
UNSUPPORTED = {
    "mini:aime_1997_p9": "Int.floor",
    "mini:algebra_2varlineareq_fp3zeq11_3tfm1m5zeqn68_feqn10_zeq7": "type instance",
    "mini:algebra_cubrtrp1oncubrtreq3_rcubp1onrcubeq5778": "type instance",
    "mini:amc12_2000_p6": "Nat.Prime",
    "mini:amc12a_2003_p5": "Nat.ofDigits",
    "mini:amc12a_2021_p12": "type instance",
    "mini:amc12a_2021_p18": "Nat.Prime",
    "mini:amc12a_2021_p25": "type instance",
    "mini:imo_1985_p6": "type mismatch",
    "mini:mathd_algebra_114": "type instance",
    "mini:mathd_algebra_153": "Int.floor",
    "mini:mathd_algebra_275": "type instance",
    "mini:mathd_algebra_289": "Nat.Prime",
    "mini:mathd_algebra_598": "type instance",
    "mini:mathd_algebra_756": "type instance",
    "mini:mathd_numbertheory_150": "Nat.Prime",
    "mini:mathd_numbertheory_341": "Nat.digits",
    "mini:numbertheory_2pownm1prime_nprime": "Nat.Prime",
}
PREFLIGHT = [
    "e188a1883dec78875350ca017e1dd41faad780e7a7f03f8ddd26b086ca0f5631",
    "e54fa595a2ca28eeb6391536786c7f428e08ab02fea8122711d196c995cf50cf",
    "3ecc1eaec71b317938d53bd4f5960af23b6d517e7d624053623bc0d076ce570c",
    "5f124c0bbe80fb2b5e501e9dd48755821b8e85844d052a9105018e747360bab8",
]


def test_statements(base,root,data,compiler):
    import re
    valid=inventory(root,base,data)[-1]
    keys=sorted(u for u in valid|set(UNSUPPORTED) if name(u)=="mini")
    require(len(keys)==142,"Statement pool")
    bad=set()
    seen=set()
    for b,expected in enumerate(PREFLIGHT):
        source=x.LEAN_HEADER
        lines={}
        for i,u in enumerate(keys[36*b:36*b+36]):
            text=x.lean_statement(u,data[u]).replace("theorem taskGoal","theorem inputGoal"+str(i),1)
            start=source.count("\n")+1
            source+=text+"\n  skip\n"
            for n in range(start,source.count("\n")+1):
                lines[n]=u
        require(x.sha(source)==expected,"Changed batch of targets")
        rc,out,_,_=compiler(source,120)
        require(rc==1 and "maximum number of errors" not in out,"Target preflight")
        for m in re.finditer(r"(?m)^<stdin>:(\d+):\d+: error[^\r\n]*",out):
            u=lines[int(m[1])]
            if "unsolved goals" in m[0]:
                seen.add(u)
            else:
                bad.add(u)
    require(seen==set(keys) and bad==set(UNSUPPORTED),"Elaboration status changed")
    print("Candidate statements",len(seen),"unsupported before answering",len(bad))


def source_neighbors(log):
    """Additional 5.1 sources checked against the same historical and external texts."""
    n=0
    for cohort in log["cohorts"]:
        for a in cohort["families"]:
            n+=1
            for field in ("origin_text","problem"):
                scores=a["near"][field]
                for k,cutoff in (("literal",.47),("family",.59),("formula",.67)):
                    if k in scores:
                        require(scores[k][1]<cutoff,"Review flagged link "+a["name"])
    return n


def generate(root, base, data, stamp):
    x.verify_sources(root,base)
    x.check_pool(root,base,data)
    groups0=source_neighbors(obj(it.v.OUT))
    groups1=source_neighbors(obj(it.TRIAL))
    tags,mothers,groups,blocked,valid=inventory(root,base,data)
    schedule,owned,skips=series(root,base,data)
    jobs={}
    all_batches=[]
    sequence=[]
    for label,ids in schedule:
        seq=[]
        for i,u in enumerate(ids,1):
            task=x.question(root,u,data[u],base["states"])
            h=x.sha(task)
            if u in base["jobs"]:
                require(base["jobs"][u]["prompt_sha256"]==h,"Pilot prompt changed")
            require(u not in jobs,u)
            jobs[u]=dict(stratum=tags[u],mother=mothers[u],cluster=groups[u],
                         compare=groups[u] not in (groups[CLOSE],groups[DICE]) and owned.get(groups[u])==mothers[u],
                         item_sha256=x.sha(data[u]),prompt_sha256=h)
            seq.append(dict(phase="external",id=u,num=i,prompt_sha256=h))
            sequence.append(u)
        all_batches.append(dict(panel=label,count=len(ids),sha256=signature(seq)))
    require(len(set(item["prompt_sha256"] for item in jobs.values()))==len(jobs),"Duplicate input")
    for key in ("perturb","mc","proof"):
        families=Counter(mothers[u] for u in jobs if name(u)==key)
        require(set(families.values())=={3},"Partial family "+key)
    counts=Counter(map(name,jobs))
    require(counts["m500"]==500 and counts["graph"]==340 and counts["mc"]==72 and
            counts["chain"]==40 and sum(u.startswith("process:math-") for u in jobs)==1000,"Coverage")
    positions=x.graph_records(root/"graph/input/dataset/sub_idx.pkl")
    require(len(positions)==50 and len(set(positions))==45 and all(
            {u for u in jobs if u.startswith("graph:"+level+":")}==
            {"graph:"+level+":"+str(i) for i in positions} for level in ("mid","hard")),
            "GraphPattern source positions")
    repeats={u:n for u,n in Counter("graph:"+level+":"+str(i)
             for level in ("mid","hard") for i in positions).items() if n>1}
    return dict(graph_repeats=repeats,version="5.1",seed=SEED,parent=x.EXTERNAL_SHA,release=it.LOCK,
                internal_results=digest(it.ANSWERS),model=it.MODEL,effort=it.LEVEL,
                judge=it.v.REVIEWER,locked_utc=stamp,checked_sources=[groups0,groups1],
                matched=dict(model=it.SIX,effort=it.LEVEL,internal_plan=it.SIX_PIN,
                    rule="Use the same prompts and graders. Prioritize the same pilot and bridge. "
                         "Report common completed panels separately, never replace primary responses."),
                screened=len(data),eligible=len(valid),blocked=sorted(blocked),
                unsupported=UNSUPPORTED,statement_check=PREFLIGHT,
                comparison_caution=[CLOSE,DICE],linked_not_drawn=sorted(skips),
                original_calibration=base["order"],panels=all_batches,jobs=jobs,order=sequence,
                rules="Pilot first. One call per unique input. Use whole completed panels in order. "
                      "Stop optional panels when needed to preserve a further iteration. "
                      "Cross-task comparisons use one mother per linked component.")


def batches(lock):
    result={}
    first=0
    for b in lock["panels"]:
        ids=lock["order"][first:first+b["count"]]
        seq=[dict(phase="external",id=u,num=i,prompt_sha256=lock["jobs"][u]["prompt_sha256"])
             for i,u in enumerate(ids,1)]
        require(b["sha256"]==signature(seq) and b["panel"] not in result,"External inputs")
        result[b["panel"]]=seq
        first+=len(seq)
    require(first==len(lock["jobs"])==len(set(lock["order"]))==len(lock["order"]),"Order")
    return result


def load_study(root=None,luna6=False):
    require(FIXED and digest(FILE)==FIXED,"External manifest changed")
    base=x.verify_lock()
    manifest=obj(FILE)
    require(manifest["release"]==it.LOCK==digest(it.CANDIDATE) and
            digest(it.ANSWERS)==manifest["internal_results"] and
            manifest["parent"]==x.EXTERNAL_SHA and manifest["model"]==it.MODEL and
            manifest["effort"]==it.LEVEL and manifest["judge"]==it.v.REVIEWER,"Protocol")
    data=x.datasets(root) if root else None
    if root:
        require(manifest==generate(root,base,data,manifest["locked_utc"]),"Reconstructed study")
    if luna6:
        require(manifest["matched"]["model"]==it.SIX and manifest["matched"]["effort"]==it.LEVEL and
                manifest["matched"]["internal_plan"]==it.SIX_PIN==digest(it.SIX_PLAN),"Secondary model")
        prior=obj(it.CANDIDATE)
        questions=read(it.CANDIDATE)
        used={r["reply"]["agent"] for r in read(it.ANSWERS) if "reply"in r}
        meta=it.six_spec(prior,questions,used)
        it.check_results(meta,questions,used,read(it.SIX_ANSWERS),True)
        manifest=dict(manifest,model=it.SIX)
    return manifest,base,data


def extend(base, manifest, subset=None):
    """Project the new job list into the earlier, frozen task-specific scorers."""
    keys=manifest["order"] if subset is None else subset
    groups=defaultdict(list)
    for u in keys:
        groups[manifest["jobs"][u]["mother"]].append(u)
    sample=[dict(mother=k,ids=ids) for k,ids in groups.items()]
    return dict(base,jobs=manifest["jobs"],order=keys,selection={"sample":sample})



def followups(root,manifest,base,data,index,kind):
    """Derived inputs are fixed by the original answer or its compiler diagnostic."""
    model=manifest["model"]
    result=[]
    require(kind in ("judge","repair"),kind)
    for uid in manifest["order"]:
        main=index.get((model,"answer",uid,None))
        if not main or "score" not in main:
            continue
        score=main["score"]
        if kind=="judge" and name(uid)=="imo" and score["submitted"]:
            for i in range(1,4):
                result.append((x.independent_grade(data[uid],main["reply"]["raw"],uid,model,i),
                               dict(phase="external_judge",id=uid,judge=i)))
        if (kind=="repair" and uid in base["states"] and not score["correct"] and
                not score.get("environment") and not main["reply"].get("invalid")):
            task=x.question(root,uid,data[uid],base["states"],x.feedback_for(main))
            result.append((task,dict(phase="external",id=uid)))
    return result


def archive_for(manifest):
    require(manifest["model"] in (it.MODEL,it.SIX),"External model")
    return ROWS if manifest["model"]==it.MODEL else ROOT/"external6.jsonl"


def task_panel(label,model=it.MODEL):
    require(model in (it.MODEL,it.SIX),"External namespace")
    return ("s51x-" if model==it.MODEL else "s51y-")+label


def checked(manifest,base,records,root=None,data=None):
    """Verify all calls, including grading calls and failed transports."""
    panels=batches(manifest)
    jobs={task_panel(k,manifest["model"]):v for k,v in panels.items()}
    chain=extend(base,manifest)
    used=set()
    other=ROOT/"external6.jsonl" if manifest["model"]==it.MODEL else ROWS
    for path in (it.ANSWERS,it.SIX_ANSWERS,other,it.f.D/"external.jsonl",it.f.D/"responses.jsonl",it.f.D/"reviews.jsonl"):
        for entry in read(path):
            if entry.get("reply"):
                used.add(entry["reply"]["agent"])
            used.update(e["agent"] for e in entry.get("failures",[]) if e.get("agent"))
    for path in (it.TRIAL,it.v.OUT):
        used.update(z["reply"]["agent"] for b in obj(path)["batches"] for z in b["records"] if z.get("reply"))
    index={}
    terminal=set()
    primary=set()
    for rec in records:
        job=rec["job"]
        kind=rec["kind"]
        k=job["id"]
        model=rec["model"]
        j=job["num"]
        batch=rec["batch"]
        key=(model,kind,k,job.get("judge"))
        require(key not in index and (batch,j) not in terminal and k in manifest["jobs"]
                and model==manifest["model"] and rec["lock"]==FIXED and j>=1, "Tuple")
        terminal.add((batch,j))
        index[key]=rec
        if kind=="answer":
            require(batch in jobs and j<=len(jobs[batch]) and jobs[batch][j-1]==job, "Manifest job")
            who=model
        else:
            src=index[model,"answer",k,None]
            require("score" in src and kind in ("repair","judge"),"Absent source")
            if kind=="judge":
                require(name(k)=="imo" and job.get("judge") in (1,2,3) and src["score"]["submitted"] and
                        batch==task_panel("judge-"+primary_panel(manifest,k),model) and
                        job["phase"]=="external_judge","Judge protocol")
                who=manifest["judge"]
            else:
                require(k in base["states"] and not src["score"]["correct"] and not src["score"].get("environment")
                        and not src["reply"].get("invalid") and batch==task_panel("repair",model)
                        and job.get("judge") is None and job["phase"]=="external","Lean retry")
                who=model
        if data is not None:
            prompt=x.replay_prompt(root,chain,data,rec,index.get((model,"answer",k,None)))
            require(x.sha(prompt)==job["prompt_sha256"],"Prompt")
        last=manifest["locked_utc"]
        for err in rec.get("failures",[]):
            it.check_response(err,batch,job,last,who,used,True)
            last=err["started"]
        if "reply" not in rec:
            require("score" not in rec and rec.get("failures"),"Vacant record")
            continue
        reply=rec["reply"]
        it.check_response(reply,batch,job,last,who,used)
        require(x.sha(reply)==rec["reply_hash"],"External output changed")
        if kind=="answer":
            primary.add(k)
        else:
            require(it.before(src["reply"]["started"],reply["started"]),"Followup chronology")
        if "score" not in rec:
            continue
        score=rec["score"]
        require(x.sha(score)==rec["score_hash"] and not (reply.get("invalid") and score.get("correct")),
                "External score")
        if data is not None and name(k) in ("chain","graph","proof","process","imo"):
            require(x.rescore(root,chain,data,rec)==score,"External replay")
    first=set(manifest["order"][:base["pilot"]])
    if primary-first:
        require(all("score" in index[manifest["model"],"answer",u,None] for u in first),"Missing pilot score")
    return index


def primary_panel(manifest,uid):
    for label,jobs in batches(manifest).items():
        if any(row["id"]==uid for row in jobs):
            return label
    raise ValueError(uid)


def regrade(manifest,base,root,data,records,python=None,library=None,perturb=None,lean=None,mathlib=None):
    """Require the original full evaluators to rerun arithmetic or Lean scoring."""
    live=extend(base,manifest)
    compiler=x.lean_compiler(lean,mathlib,base) if lean and mathlib else None
    if compiler:
        test_statements(base,root,data,compiler)
    done=Counter()
    for rec in records:
        if "score" not in rec:
            continue
        uid=rec["job"]["id"]
        ds=name(uid)
        if ds=="mini" and compiler:
            current=x.rescore(root,live,data,rec,compiler)
            require(x.same_compilation(current,rec["score"]),uid)
            done[ds]+=1
        elif ds in ("perturb","ocw","mc","ob","m500") and python:
            current=x.isolated_math(root,live,data,rec,python,library,perturb)
            require(current==rec["score"],uid)
            done[ds]+=1
    print("Additional rescoring",dict(done))


def subset_table(manifest,base,index,keys):
    subset=set(keys)
    subindex={k:r for k,r in index.items() if k[2] in subset}
    ordered=[u for u in manifest["order"] if u in subset]
    return x.external_table(extend(base,manifest,ordered),subindex,manifest["model"])


def completed(manifest,base,index):
    """Only issue a completion mark for panels with all outputs and all eligible followups."""
    status={}
    model=manifest["model"]
    for label,jobs in batches(manifest).items():
        need=[]
        rated=0
        for job in jobs:
            u=job["id"]
            row=index.get((model,"answer",u,None),{})
            if "score" not in row:
                need.append(("grade" if "reply" in row else "answer",u))
                continue
            rated+=1
            if name(u)=="imo" and row["score"]["submitted"]:
                for j in (1,2,3):
                    if "score" not in index.get((model,"judge",u,j),{}):
                        need.append(("judge",u,j))
            if (u in base["states"] and not row["score"]["correct"] and
                    not row["score"].get("environment") and not row["reply"].get("invalid") and
                    "score" not in index.get((model,"repair",u,None),{})):
                need.append(("repair",u))
        status[label]=dict(graded=rated,n=len(jobs),missing=need)
    return status


def report(manifest,base,index,detail=False,require_panels=()):
    status=completed(manifest,base,index)
    for k,r in status.items():
        print(k,r["graded"],"/",r["n"],"ready" if not r["missing"] else r["missing"][:1])
    if require_panels:
        for k in require_panels:
            require(k in status and not status[k]["missing"],"Missing calls for "+k)
    active={u for (m,kind,u,j),r in index.items() if kind=="answer" and "score" in r}
    aligned={u for u in active if manifest["jobs"][u]["compare"]}
    out=subset_table(manifest,base,index,active)
    print("Graded",len(active),"de-duplicated",len(aligned),"usage",
          dict(sum((Counter(r["reply"]["usage"]) for r in index.values() if "reply" in r),Counter())),
          "failed attempts",sum(len(r.get("failures",[])) for r in index.values()))
    if not active:
        return
    for label,keys in [("Available",active),("Dedup",aligned),
                       ("Original panel",active&set(manifest["original_calibration"]))]:
        if not detail and label!="Available":
            continue
        table=subset_table(manifest,base,index,keys)
        for key,entry in table.items():
            if (key in ("scored","missing","tokens","invalid","failed_attempts") or
                    (not detail and "." in key) or not entry):
                continue
            print(label,key,entry)
    if detail:
        model=manifest["model"]
        for tag,items in (("All",active),("Dedup",aligned)):
            for k in ("graph","m500","process","ocw"):
                families=defaultdict(list)
                for u in items:
                    if name(u)==k:
                        score=index[model,"answer",u,None]["score"]
                        families[manifest["jobs"][u]["cluster"]].append(int(score["correct"]))
                if families:
                    print(tag,k,"clusters",len(families),"mean",mean(mean(v) for v in families.values()))
        if out.get("perturb",{}).get("triples"):
            grouped=defaultdict(dict)
            for u in active:
                if name(u)=="perturb":
                    _,kind,key=u.split(":")
                    grouped[key][kind]=index[model,"answer",u,None]["score"]["correct"]
            hits=Counter(tuple(int(v[k]) for k in ("original","simple","hard"))
                         for v in grouped.values() if len(v)==3)
            print("MATH-Perturb (original / simple / hard)",dict(hits))
        for k in ("chain","mc","m500","graph","process","perturb","ob","mini","ocw"):
            panel=[u for u in base["order"] if name(u)==k]
            if not set(panel)<=active:
                continue
            old=[r for r in read(x.RECORDS) if r["kind"]=="answer" and r["job"]["id"] in panel]
            both=Counter((r["score"]["correct"],index[model,"answer",r["job"]["id"],None]["score"]["correct"])
                         for r in old if "correct" in r["score"])
            print("Same external items",k,"Sol/Luna",dict(both))


SUBJECTS={"m500.Algebra":{"algebra"},"m500.Intermediate Algebra":{"algebra"},
          "m500.Number Theory":{"numbertheory"},"m500.Geometry":{"geometry"},
          "m500.Counting & Probability":{"combinatorics","probability"},
          "ocw.math+symbolic":{"analysis"}}


def simplify(s):
    return "".join(s.casefold().replace("_"," ").split())


def gaps(manifest,index,items,responses,boot=False,exclude=()):
    """Two benchmarks, not matched items. Keep nominal pass criteria visible."""
    import random
    def resample(group, seed):
        rng=random.Random(seed)
        clusters=list(group.values())
        n=len(clusters)
        pos=[sum(row) for row in clusters]
        den=[len(row) for row in clusters]
        for _ in range(10000):
            idx=rng.choices(range(n),k=n)
            yield sum(pos[i] for i in idx)/sum(den[i] for i in idx)
    graded={u:r["score"] for (m,kind,u,_),r in index.items() if m==manifest["model"]
            and kind=="answer" and "score" in r}
    require(len(items)==len(responses)==600,"Missing item")
    require(all(set(responses[r["id"]])==set(it.ORDERS) for r in items),"Missing order")
    jobs=manifest["jobs"]
    blocked=set(exclude)
    def report(label,pop,test,field="correct"):
        planned=[u for u,t in jobs.items() if test(u,t["stratum"])]
        aligned=[u for u in planned if jobs[u]["compare"] and jobs[u]["cluster"] not in blocked]
        observed=[u for u in aligned if u in graded]
        if not observed or not pop:
            return
        inside,outside=defaultdict(list),defaultdict(list)
        for r in pop:
            inside[it.fr.cluster(r)].append(mean(int(v["correct"]) for v in responses[r["id"]].values()))
        for u in observed:
            outside[jobs[u]["cluster"]].append(int(graded[u][field]))
        a,b=[mean(v for arr in g.values() for v in arr) for g in (inside,outside)]
        c=mean(int(it.fr.both(responses[r["id"]])) for r in pop)
        interval=None
        if boot and min(len(inside),len(outside))>=10:
            draws=sorted(100*(y-x) for x,y in zip(resample(inside,20261229),resample(outside,20261230)))
            interval=[round(v,2) for v in (draws[249],draws[9749])]
        print("Gap",label,field,"external",sum(graded[u][field] for u in observed),len(observed),
              "planned_aligned",len(aligned),"clusters",len(outside),"inside",len(pop),
              "percent [single,both,outside,delta_single,delta_both]",
              [round(100*v,2) for v in (a,c,b,b-a,b-c)],"interval",interval)
    for label,primary,keep in (
            ("graph","R",lambda u,s:name(u)=="graph"),
            ("perturb-hard","R",lambda u,s:u.startswith("perturb:hard:")),
            ("construct","C",lambda u,s:name(u)=="mc"),
            ("process-math","B",lambda u,s:u.startswith("process:math-")),
            ("chain","P",lambda u,s:name(u)=="chain"),
            ("mini-state","P",lambda u,s:s=="mini.state"),
            ("mini-start","Lean",lambda u,s:name(u)=="mini" and s!="mini.state"),
            ("m500","AoPS",lambda u,s:name(u)=="m500"),
            ("ocw","all",lambda u,s:s in ("ocw.math","ocw.symbolic")),
            ("ob","all",lambda u,s:name(u)=="ob")):
        report(label+"/all",items,keep)
        if primary!="all":
            g=[r for r in items if primary in (r["primary"],r["source"])]
            report(label+"/"+primary,g,keep)
            if label=="chain":
                report(label+"/P",g,keep,"viable")
    for tag,subjects in SUBJECTS.items():
        tags={"ocw.math","ocw.symbolic"} if tag=="ocw.math+symbolic" else {tag}
        report(tag,[r for r in items if simplify(r["subject"]) in subjects],lambda u,s:s in tags)


def matching_subjects(manifest, index, bootstrap=False):
    """Do not pool internal double-order judgments and external free solutions."""
    items=obj(it.CANDIDATE)["items"]
    responses=defaultdict(dict)
    for row in read(it.ANSWERS if manifest["model"]==it.MODEL else it.SIX_ANSWERS):
        j=row["job"]
        if "score" in row:
            responses[j["id"]][j["order"]]=row["score"]
    require(len(responses)==600 and all(set(o)==set(it.ORDERS) for o in responses.values()),
            "Complete the internal evaluation first")
    graded={u:r["score"] for (model,kind,u,_),r in index.items()
            if kind=="answer" and "score" in r}
    jobs=manifest["jobs"]
    def stat(group):
        return sum(graded[u]["correct"] for u in group),len(group)
    gaps(manifest,index,items,responses,bootstrap)
    for label,subjects in SUBJECTS.items():
        inside=[r for r in items if simplify(r["subject"]) in subjects]
        tags={"ocw.math","ocw.symbolic"} if label=="ocw.math+symbolic" else {label}
        eligible=[u for u,t in jobs.items() if t["stratum"] in tags]
        available=[u for u in eligible if u in graded]
        if not available:
            continue
        compare=[u for u in available if jobs[u]["compare"]]
        counts=it.pair_counts(inside,responses)
        print("Cross-task subject",label,"internal both, original, rotated, n",
              [counts[f] for f in ("both","original","rotated","n")],
              "outside (correct,n), planned n",stat(available),len(eligible),"aligned",stat(compare))
    graphs={u for u in jobs if name(u)=="graph"}
    if graphs<=graded.keys():
        repeats=manifest["graph_repeats"]
        for tag in ("easy","mid","hard","all"):
            sub=[u for u in graphs if tag=="all" or jobs[u]["stratum"]=="graph."+tag]
            weighted=[u for u in sub for i in range(repeats.get(u,1))]
            print("GraphPattern",tag,"unique",stat(sub),"position weighted",stat(weighted))
    for label,keep in (("all",lambda u:True),("aligned",lambda u:jobs[u]["compare"])):
        errors=Counter()
        for u,t in graded.items():
            if u.startswith("process:math-") and keep(u):
                y=t["predicted"]
                if not t["parsed"]:
                    errors["unparsed"]+=1
                elif t["gold"]==-1:
                    errors["correct.accept" if y==-1 else "correct.flag"]+=1
                else:
                    k="miss" if y==-1 else "early" if y<t["gold"] else "late" if y>t["gold"] else "exact"
                    errors["error."+k]+=1
        if errors:
            print("ProcessBench MATH",label,dict(errors))


def paired_panels(manifest,base,second,data=None,root=None,bootstrap=False):
    """Restrict the descriptive contrast to entire panels completed by both models."""
    require(manifest["model"]==it.SIX,"Second archive required")
    main=obj(FILE)
    require(manifest==dict(main,model=it.SIX),"Same external slate")
    first=checked(main,base,read(ROWS),root,data)
    indices=[first,second]
    ready=[{k for k,t in completed(meta,base,idx).items() if not t["missing"]}
           for meta,idx in zip((main,manifest),indices)]
    both=ready[0]&ready[1]
    print("Matched external panels",sorted(both))
    ids=[j["id"]for panel,jobs in batches(main).items() if panel in both for j in jobs]
    samples=defaultdict(list)
    for u in ids:
        if not main["jobs"][u]["compare"]:
            continue
        label=name(u)
        if label=="mini":
            label+=".state" if u in base["states"] else ".start"
        if label=="perturb":
            label+="."+u.split(":")[1]
        if label=="process":
            label+="."+u.split(":")[1].rsplit("-",1)[0]
        if label=="ocw":
            label=main["jobs"][u]["stratum"]
        samples[label].append(u)
    print("First submissions. n, correct both, only 5.6, only 6, neither, delta 6 minus 5.6 in pp")
    for label,items in sorted(samples.items()):
        if label in ("proof","imo"):
            # Keep ordinal grades, agreement and unparsed counts in their native units.
            for meta,index in zip((main,manifest),indices):
                scores=subset_table(meta,base,index,items)
                print("Shared",label,meta["model"],scores.get(label))
            continue
        for metric in (["correct","viable"] if label=="chain" else ["correct"]):
            table=Counter()
            gaps={}
            clusters=[]
            for u in items:
                a,b=[int(idx[m,"answer",u,None]["score"][metric])for idx,m in
                     zip(indices,(it.MODEL,it.SIX))]
                table[a,b]+=1
                gaps[u]=b-a
                clusters.append(dict(id=u,source="external",mother=main["jobs"][u]["cluster"]))
            size=len({k["mother"]for k in clusters})
            interval=it.fr.boot(clusters,gaps) if bootstrap and size>=10 else ""
            print("Shared",label,metric,len(items),[table[k]for k in [(1,1),(1,0),(0,1),(0,0)]],
                  round(100*sum(gaps.values())/len(items),3),"clusters",size,interval)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for field in ("root","math-python","library","perturb-library","lean","mathlib"):
        ap.add_argument("--"+field,type=Path)
    ap.add_argument("--detail",action="store_true")
    ap.add_argument("--luna6",action="store_true",help="Evaluate the matched second archive only")
    ap.add_argument("--bootstrap",action="store_true",help="Cluster intervals for matched topic gaps")
    ap.add_argument("--require",nargs="+",default=[])
    args=ap.parse_args()
    manifest,base,data=load_study(args.root,args.luna6)
    print("External reference",manifest["model"],manifest["effort"])
    records=read(archive_for(manifest))
    index=checked(manifest,base,records,args.root,data)
    report(manifest,base,index,args.detail,args.require)
    if args.detail or args.bootstrap:
        matching_subjects(manifest,index,args.bootstrap)
        if args.luna6:
            paired_panels(manifest,base,index,data,args.root,args.bootstrap)
    if args.math_python or args.lean:
        require(args.root is not None,"Specify --root")
        regrade(manifest,base,args.root,data,records,args.math_python,args.library,
                args.perturb_library,args.lean,args.mathlib)


if __name__=="__main__":
    main()
