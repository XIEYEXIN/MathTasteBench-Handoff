"""Incremental double-order releases. Offline unless --restore-aops is requested. Never sends a prompt."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import iteration as it
from fifth import ORDERS, require, digest, obj, read
from fifth_next import signature, cli_answer

ROOT=it.HOME.parent


def path_for(edition):
    return ROOT/("v"+edition.replace(".","_"))


def verify_parameters(spec):
    require(spec["model"] in (it.MODEL,it.SIX) and spec["effort"]==it.LEVEL and
            spec["prompt"]==it.MANIFEST and spec["protocol_sha256"]==it.protocol_hash(),
            "Model, effort, extraction or rendering changed")


def materialized(spec,questions,ledger):
    """Confirm identity and original provenance, also for records from earlier ancestors."""
    verify_parameters(spec)
    refs={}
    stamp=set()
    units=set()
    for q in questions:
        for order in ORDERS:
            u=q["id"]
            edition,r=ledger[u,order]
            origin=r["job"]
            output=r["reply"]
            key=(edition,origin["num"])
            h=digest(it.fr.next_prompt(q,order))
            require(origin["order"]==order and origin["id"]==u and origin["phase"]=="official" and
                    origin["role"] in ("locked","delta") and origin["prompt_sha256"]==
                    output["prompt_sha256"]==h and output["model"]==spec["model"] and
                    output["effort"]==it.LEVEL and output["num"]==origin["num"] and
                    output.get("event_model",spec["model"])==spec["model"] and output["strict"] and
                    not output.get("failure"), "Inherited protocol")
            require(r["score"]==public_choice(q,order,output) and
                    r["sha256"]==signature([output,r["score"]]),"Changed historical outcome")
            require(key not in units and output["agent"] not in stamp and h not in refs,
                    "Repeated request, context or rendered prompt")
            refs[h]=(q,order,edition,origin["num"])
            units.add(key)
            stamp.add(output["agent"])
    require(len(ledger)==len(refs)==2*len(questions)==2*spec["count"] and
            it.f.challenge.fingerprint(questions)==spec["fingerprint"], "Incomplete ancestry")
    return refs


def lineage(parent,questions,ledger,after,version,batch):
    """Compute all displayed prompts, referencing untouched answers at their first release."""
    refs=materialized(parent,questions,ledger)
    require(len({q["id"] for q in after})==len(after)==parent["count"],"New coverage")
    retained,new={},[]
    old={q["id"] for q in questions}
    seen=set()
    for q in after:
        u=q["id"]
        hs=[digest(it.fr.next_prompt(q,o)) for o in ORDERS]
        require(not seen.intersection(hs) and len(set(hs))==2,"Duplicate released prompt")
        seen.update(hs)
        hits=[refs.get(h) for h in hs]
        if all(hits):
            require(all(a["id"]==u and b==o and c==hits[0][2]
                        for (a,b,c,n),o in zip(hits,ORDERS)),"Changed identities or split-source pair")
            prev=hits[0][0]
            require(q["gold"]==prev["gold"] and list(q["options"].items())==list(prev["options"].items()),
                    "Answer key or option change")
            retained[u]=[hits[0][2],hits[0][3],hits[1][3]]
        else:
            require(not any(hits) and u not in old,"An edit needs a new ID and two independent orders")
            new.extend(dict(id=u,order=o,phase="official",role="delta",prompt_sha256=h)
                       for o,h in zip(ORDERS,hs))
    new.sort(key=lambda j:digest(batch+"/"+j["prompt_sha256"]))
    jobs=[dict(j,num=i) for i,j in enumerate(new,1)]
    require(2*len(retained)+len(jobs)==2*parent["count"] and parent["edition"]!=version,"Lineage total")
    return dict(reuse=retained,jobs=jobs,jobs_sha256=signature(jobs),batch=batch)


def public_choice(question,order,reply):
    """Apply the historical parser to private or older records, and the same option map to published choices."""
    if "displayed" not in reply:
        return cli_answer(question,order,"full",reply)
    letter=reply["displayed"]
    require(letter is None or type(letter) is str and letter in question["options"],"Invalid displayed letter")
    return dict(it.f.score_choice(question,order,letter or "","full"),valid=letter is not None)


def public_delta(row,q):
    """Project a verified delta result. Never publish free-form answers, events or transport text."""
    job=row["job"]
    require(job["role"]=="delta" and job["phase"]=="official","Only for new official submissions")
    def fields(r):
        return {k:r[k]for k in ("batch","num","prompt_sha256","started","model","effort","strict","agent") if k in r}
    out=dict(job=job)
    if row.get("failures"):
        out["failures"]=[dict(fields(r),attempt_sha256=signature(r))for r in row["failures"]]
    if "reply" in row:
        r=row["reply"]
        score=cli_answer(q,job["order"],"full",r)
        require(score==row["score"] and signature([r,score])==row["sha256"],"Unverified extraction")
        stamp=dict(fields(r),usage=r["usage"],displayed=score["choice"] if score["valid"] else None,
                   submission_sha256=digest(r["raw"]),packet_sha256=signature(r))
        require(public_choice(q,job["order"],stamp)==score,"Different public score")
        out.update(reply=stamp,score=score,sha256=signature([stamp,score]))
    return out


def checked_deltas(spec,questions,seen,records):
    """Starting at 5.4 the Git archive has the extracted letter or null. Recompute every score from it."""
    if int(spec["edition"].split(".")[1])<4:
        return it.check_results(spec,questions,seen,records)
    import re
    db={q["id"]:q for q in questions}
    answers=defaultdict(dict)
    used=set(seen)
    usage=Counter()
    numbers=[]
    failures=0
    base={"batch","num","prompt_sha256","started","model","effort","strict","agent"}
    counters={"input_tokens","output_tokens","reasoning_output_tokens","cached_input_tokens","cache_write_input_tokens"}
    for rec in records:
        j=rec["job"]
        n=j["num"]
        require(type(n)is int and 1<=n<=len(spec["jobs"]) and spec["jobs"][n-1]==j
                and j["role"]=="delta" and j["phase"]=="official","Unexpected delta")
        numbers.append(n)
        earliest=spec["locked_utc"]
        def provenance(t,failed):
            extra={"attempt_sha256"} if failed else {"submission_sha256","packet_sha256","displayed","usage"}
            fields=base|extra
            if failed and "agent" not in t:
                fields=fields-{"agent"}
            require(set(t)==fields and t["model"]==spec["model"] and t["effort"]==it.LEVEL and
                    t["strict"] is True and t["batch"]==spec["batch"] and t["num"]==n and
                    t["prompt_sha256"]==j["prompt_sha256"] and
                    re.fullmatch(r"[0-9TZ.:+\-]{19,36}",t["started"]) and it.before(earliest,t["started"]),
                    "Public provenance")
            require(all(re.fullmatch(r"[0-9a-f]{64}",t[k])for k in extra if k.endswith("_sha256")),"Digest")
            if "agent" in t:
                require(re.fullmatch(r"[0-9a-f]{24}",t["agent"]) and t["agent"]not in used,"Session reuse")
                used.add(t["agent"])
        fields={"job"}
        if rec.get("failures"):
            fields.add("failures")
            for err in rec["failures"]:
                provenance(err,True)
                failures+=1
                earliest=err["started"]
        if "reply" in rec:
            fields.update(("reply","score","sha256"))
            t=rec["reply"]
            provenance(t,False)
            counts=t["usage"]
            require(set(counts)==counters and all(type(v)is int and v>=0 for v in counts.values())
                    and counts["input_tokens"]>=counts["cached_input_tokens"]
                    and counts["output_tokens"]>=counts["reasoning_output_tokens"],"Token counters")
            usage.update(counts)
            u,o=j["id"],j["order"]
            score=public_choice(db[u],o,t)
            require(rec["score"]==score and rec["sha256"]==signature([t,score])
                    and o not in answers[u],"Public score changed")
            answers[u][o]=score
        require(set(rec)==fields and fields!={"job"},"Unexpected public fields")
    require(numbers==sorted(set(numbers)),"Duplicate or unordered public rows")
    missing=[j["num"] for j in spec["jobs"] if j["order"] not in answers.get(j["id"],{})]
    return dict(answers=answers,usage=usage,failures=failures,missing=missing)


def replay_private(edition,root):
    """Audit the exact submitted text locally. No private output or filenames are written."""
    folder=path_for(edition)
    require(edition in LOCKS and digest(folder/"candidate.json")==LOCKS[edition]
            and int(edition.split(".")[1])>=4,"Unknown compact release")
    lock=obj(folder/"candidate.json")
    questions=read(folder/"candidate.json")
    db={q["id"]:q for q in questions}
    seen=set()
    for m in MODELS:
        spec=model_spec(lock,m)
        verify_parameters(spec)
        public=read(records_for(edition,m))
        checked=checked_deltas(spec,questions,seen,public)
        batch=root/spec["batch"]
        require(batch.is_dir(),"Local submissions missing")
        original=[]
        errors=read(batch/"failures.jsonl")
        for r in public:
            j=r["job"]
            n=j["num"]
            packet=obj(batch/"raw"/("%04d.json"%n)) if "reply"in r else None
            failures=[e for e in errors if e["num"]==n][:len(r.get("failures",[]))]
            record=it.record(j,db[j["id"]],packet,failures)
            require(public_delta(record,db[j["id"]])==r,"Submission does not match release")
            original.append(record)
        require(it.check_results(spec,questions,seen,original)==checked,"Original extraction did not reproduce")
        consume(original,seen)
        print("Private extraction matches",edition,m,len(public),"pending",len(checked["missing"]))


def join_runs(spec,questions,source,fresh,seen,require_complete=True):
    """The on-disk results for this edition contain exactly the changed jobs."""
    verify_parameters(spec)
    require(signature(spec["jobs"])==spec["jobs_sha256"],"Delta manifest")
    checked=checked_deltas(spec,questions,seen,fresh)
    require(not require_complete or not checked["missing"],"Missing new answers")
    ans=checked["answers"]
    records={}
    for u,(edition,*numbers) in spec["reuse"].items():
        require(len(numbers)==2 and u not in ans,"Duplicate answer via reuse")
        for o,n in zip(ORDERS,numbers):
            ver,r=source[u,o]
            require(n==r["job"]["num"] and edition==ver,"Wrong parent pointer")
            ans[u][o]=r["score"]
            records[u,o]=source[u,o]
    for record in fresh:
        if "reply" not in record:
            continue
        j=record["job"]
        records[j["id"],j["order"]]=(spec["edition"],record)
    if not checked["missing"]:
        materialized(spec,questions,records)
    return records,checked


def inherited(ledger):
    data=defaultdict(dict)
    for (u,o),(_,r) in ledger.items():
        data[u][o]=r["score"]
    return data


def composition(oldrows,newrows,previous,current,latest,bootstrap=False):
    """Describe version drift. No outcomes feed the selection method."""
    gone={r["id"] for r in oldrows}-{r["id"] for r in newrows}
    arrived={r["id"] for r in newrows}-{r["id"] for r in oldrows}
    require(len(gone)==len(arrived),"Net replacements")
    def rate(g,answers):
        c=it.pair_counts(g,answers)
        return [c[k] for k in ("n","both","one","neither","original","rotated","invalid","same_wrong")]
    print("n, both, one, neither, original, rotated, invalid, same mistaken action")
    old=[r for r in oldrows if r["id"] in gone]
    added=[r for r in newrows if r["id"] in arrived]
    print("replaced out",rate(old,previous),"in",rate(added,current))
    for k in it.f.AXES:
        print("replacement",k,rate([r for r in old if r["primary"]==k],previous),
              rate([r for r in added if r["primary"]==k],current))
    for split,part in sorted(it.fr.partition(added,lambda r:r["split"]).items()):
        print(latest,split,rate(part,current))
    require(not {it.fr.cluster(r) for r in old}&{it.fr.cluster(r) for r in added},
            "Changed problem families must stay separate")
    require(all(previous[r["id"]]==current[r["id"]] for r in newrows if r["id"] not in arrived),
            "The unchanged portion moved")
    if bootstrap:
        import random
        def sample(rows,scores,seed):
            rng=random.Random(seed)
            g=it.fr.partition(rows,it.fr.cluster)
            data=[(len(g[k]),sum(it.fr.both(scores[r["id"]]) for r in g[k])) for k in sorted(g,key=repr)]
            n=len(data)
            for _ in range(10000):
                v=rng.choices(data,k=n)
                yield sum(x[1] for x in v)/sum(x[0] for x in v)
        require(old and added,"Empty delta")
        vals=sorted(100*(a-b)*len(added)/len(newrows)
                    for a,b in zip(sample(added,current,20261229),sample(old,previous,20261230)))
        print("Contribution of replacements to total pp, fixed replacement proportion",
              round(vals[249],3),round(vals[9749],3))


def joint_turnover(prior,items,before,after):
    """Count shared outcomes on the same prompts and entire changed-condition pairs."""
    keep={r["id"]for r in prior}&{r["id"]for r in items}
    gone=[r for r in prior if r["id"]not in keep]
    added=[r for r in items if r["id"]not in keep]
    same=[r for r in items if r["id"]in keep]
    latest=max((r.get("first") or "5.0" for r in prior),key=lambda s:int(s.split(".")[1]))
    def stable_error(pair):
        choices={z["restored"]for z in pair.values()}
        if len(choices)==1 and all(z["valid"] and not z["correct"]for z in pair.values()):
            return next(iter(choices))
    print("Joint turnover. Items, both pass, first only, second only, neither,",
          "both stable errors, same distractor, both take rival. Models",MODELS)
    a,b=MODELS
    for name,block,data in (("out",gone,before),("kept",same,after),("in",added,after),
                            ("kept-single",[r for r in same if r["single_factor"]],after),
                            ("kept-from-"+latest,[r for r in same if r.get("first")==latest],after)):
        def answers(r):
            return [data[m][r["id"]]for m in (a,b)]
        def passed(r):
            return tuple(map(it.fr.both,answers(r)))
        def table(values):
            counts=Counter(values)
            return [counts[t]for t in ((True,True),(True,False),(False,True),(False,False))]
        by_id={r["id"]:r for r in block}
        errors=[]
        pairs=[]
        positions={r["id"]:i for i,r in enumerate(prior if name=="out" else items,1)}
        for r in block:
            x,y=map(stable_error,answers(r))
            if x and y:
                errors.append((positions[r["id"]],x==y,x==y==r.get("rival")))
            u=r["paired_with"]
            if not r["single_factor"] or u not in by_id or r["id"]>=u:
                continue
            t=by_id[u]
            require(t["paired_with"]==r["id"] and r["key"]!=t["key"],"Inconsistent paired actions")
            pairs.append(tuple(i and j for i,j in zip(passed(r),passed(t))))
        print("Joint turnover",name,len(block),*table(map(passed,block)),
              len(errors),sum(z[1]for z in errors),sum(z[2]for z in errors))
        print("All four in family",name,len(pairs),table(pairs))
        if name in ("out","in"):
            print("Shared stable errors",name,[z[0]for z in errors])


def masked_ceiling(edition,rows,questions,data):
    """Post-hoc diagnostic, no calls. Condition-free guesses see only the common stem and ordered choices."""
    import re
    from evaluate_paired import rotate
    qmap={q["id"]:q for q in questions}
    require(set(qmap)=={r["id"]for r in rows},"Masked coverage")
    by_input=defaultdict(list)
    surface=defaultdict(list)
    for r in rows:
        q=qmap[r["id"]]
        require(q["gold"]==r["key"],"Masked gold")
        stem=it.f.history(q,"stem")
        view=tuple(it.fr.next_prompt(stem,o).encode("utf-8")for o in ORDERS)
        code=(q["gold"],rotate(q)["gold"])
        by_input[view].append((r,code))
        for label,s in q["options"].items():
            clean=" ".join(s.casefold().split())
            record=((r["source"],r["mother"]),r["id"],label==q["gold"])
            surface["option",clean].append(record)
            words=re.findall(r"[a-z]+",clean)
            for n in range(3,7):
                for j in range(len(words)-n+1):
                    surface["phrase"," ".join(words[j:j+n])].append(record)
    for variant in ("option","phrase"):
        counts=Counter()
        for (kind,s),arr in surface.items():
            if variant!=kind:
                continue
            support=len({z[0]for z in arr})
            counts["distinct"]+=1
            counts["max"]=max(counts["max"],support)
            for t in (2,3,6,10):
                if support<t:
                    continue
                counts[t]+=1
                if len({z[2]for z in arr})==1:
                    role="always"if arr[0][2]else "never"
                    counts[role,t]+=1
                    if t==6:
                        print("Surface flag",edition,kind,role,support,repr(s[:90]))
        print("Surface",edition,variant,counts["distinct"],"max mothers",counts["max"],
              "support: total/always/never",{t:(counts[t],counts["always",t],counts["never",t])for t in (2,3,6,10)})
    for part in ("new","all"):
        cells=[[v for v in arr if part=="all"or v[0]["first"]==edition]for arr in by_input.values()]
        cells=[c for c in cells if c]
        total=sum(map(len,cells))
        bound=sum(max(Counter(z[1]for z in c).values())for c in cells)
        pairs=[(c[0][0],c[1][0])for c in cells if len(c)==2 and all(x!=y for x,y in zip(c[0][1],c[1][1]))]
        same=sum(a["paired_with"]==b["id"] and b["paired_with"]==a["id"]for a,b in pairs)
        print("Masked",edition,part,total,"sizes",dict(Counter(map(len,cells))),"bound",bound,
              "opposed",len(pairs),"registered",same)
        for m in MODELS:
            passed=lambda r:int(it.fr.both(data[m][r["id"]]))
            dist=Counter(passed(a)+passed(b)for a,b in pairs)
            print("Masked comparison",edition,part,m,"real",sum(passed(r)for c in cells for r,code in c),
                  "pair 0/1/2",[dist[i]for i in range(3)])


def alternative_appeal(edition,log,rows,questions,data,bootstrap=False):
    """Count wrong actions by mathematical role in three-option pairs, independently of errors used in screening."""
    lookup={r["id"]:r for r in rows if r.get("first")==edition}
    cards={q["id"]:q for q in questions}
    blind=defaultdict(dict)
    early=obj(it.v.OUT)["batches"] if edition=="5.1" else []
    for b in early+log["batches"]:
        if b["role"]!="blind":
            continue
        for rec in b["records"]:
            j=rec["job"]
            for uid in set(j["ids"])&set(lookup):
                require(j["rater"] not in blind[uid],"Repeat blind vote")
                blind[uid][j["rater"]]=rec["score"][uid].get("choice")
    stats=[]
    for k,r in lookup.items():
        u=r["paired_with"]
        if not r["single_factor"] or r["width"]!=3 or k>=u:
            continue
        t=lookup[u]
        require(t["paired_with"]==k and t["key"]!=r["key"] and t["mother"]==r["mother"]
                and cards[k]["options"]==cards[u]["options"] and cards[k]["problem"]==cards[u]["problem"],
                "Different action across variants")
        def choice(a,v):
            correct=a["key"]
            other=lookup[a["paired_with"]]["key"]
            if v not in cards[a["id"]]["options"]:
                return "invalid"
            return "right" if v==correct else "partner" if v==other else "third"
        require(all(set(blind[i])==set(it.RATERS)for i in (k,u)), "Insufficient blind votes")
        panel=Counter(choice(g,x)for g in (r,t)for x in blind[g["id"]].values())
        tag=dict(edition=edition,split=r["split"],primary=r["primary"],mother=(r["source"],r["mother"]),
                 designated=sum(g["rival"]==lookup[g["paired_with"]]["key"]for g in (r,t)),
                 panel=panel,blind=panel["right"]==6)
        for model in MODELS:
            flat=Counter()
            for g in (r,t):
                res=data[model][g["id"]]
                require(set(res)==set(ORDERS),"Missing order")
                arr=[choice(g,z["restored"]if z["valid"]else None)for z in res.values()]
                flat.update(arr)
                if arr[0]==arr[1]:
                    flat["fixed-"+arr[0]]+=1
                flat["named"]+=sum(z["valid"]and z["restored"]==g["rival"]for z in res.values())
            require(flat["right"]+flat["third"]+flat["partner"]+flat["invalid"]==4,"Wrong action count")
            tag[model]=flat
        stats.append(tag)
    require(2*len(stats)==sum(r["single_factor"] and r["width"]==3 for r in lookup.values()),"Missing variant")
    print("Rival appeal",edition,"three-choice pairs only. Panel: right/partner/third/invalid.",
          "Models: same counts, named errors, stable right/partner/third, pairs with a third choice, all four correct.")
    print("Partner is the other variant's gold, third is never correct. Model order",MODELS)
    for label,block in [("all",stats)]+[(str(k),v)for field in ("split","blind","primary")
            for k,v in sorted(it.fr.partition(stats,lambda x:x[field]).items())]:
        if not block:
            continue
        def n(t,keys):
            return [sum(z[t][k]for z in block)for k in keys.split()]
        def model_line(m):
            return n(m,"right partner third invalid named fixed-right fixed-partner fixed-third")+[
                sum(r[m]["third"]>0 for r in block),sum(r[m]["right"]==4 for r in block)]
        print("Appeal",edition,label,len(block),"nominated partner",sum(z["designated"]for z in block),
              "panel",n("panel","right partner third invalid"),*[model_line(m)for m in MODELS])
    if bootstrap and stats:
        import numpy as np
        # A common action can be wrong in both conditions. One weight per mother.
        clusters=it.fr.partition(stats,lambda t:t["mother"])
        draws=np.random.default_rng(590123).exponential(size=(4000,len(clusters)))
        for m in MODELS:
            t=np.array([[sum(r[m][key]for r in group)for key in ("partner","third")]
                        for group in clusters.values()])
            w=draws@t
            if t.sum():
                print("Partner share of valid errors",edition,m,round(100*t[:,0].sum()/t.sum(),3),
                      np.round(np.percentile(100*w[:,0]/w.sum(axis=1),[2.5,97.5]),3).tolist())


def fixed_mix(prior,items,before,after,bootstrap=False):
    """Hold v4's observed topic counts fixed. Use no v4 outcomes or fitted predictions."""
    qs,tags,_=it.f.baseline()
    def one(spec):
        rows,answers=spec
        require(len(rows)==600 and all(set(answers[r["id"]])==set(ORDERS) for r in rows),
                "Mixture analysis needs two answers on every item")
    for spec in ((prior,before),(items,after)):
        one(spec)
    def mother(r):
        return r["source"],r["mother"]
    clusters={k:i for i,k in enumerate(sorted(set(map(mother,prior+items))))}
    if bootstrap:
        import numpy as np
    for fine in (False,True):
        # A cell never borrows a rate from a different source, primary judgement or width.
        def key(origin,axis,n):
            return (origin,axis,n) if fine else (origin,axis)
        target=Counter(key(it.f.challenge.group(q),a["label"],len(q["options"]))for q,a in zip(qs,tags))
        def cells(group):
            return it.fr.partition(group,lambda r:key(r["source"],r["primary"],r["width"]))
        left,right=map(cells,(prior,items))
        support=sorted(set(target)&set(left)&set(right))
        mass=sum(target[x]for x in support)
        require(0<mass<=600,"No common reference cells")
        unobserved=sorted(set(target)-set(support))
        print("Fixed v4 mix",("source primary width" if fine else "source primary"),
              "reference, previous, current support",mass,*(sum(len(p[k])for k in support)for p in (left,right)),
              "missing reference",[(k,target[k])for k in unobserved])
        arrays=[]
        def hits(r,data):
            return (int(it.fr.both(data[r["id"]])),
                    sum(z["correct"]for z in data[r["id"]].values())/2)
        for groups,data in ((left,before),(right,after)):
            block=[]
            for k in support:
                g=groups[k]
                block.append((target[k]/mass,[clusters[mother(r)]for r in g],[hits(r,data)for r in g]))
            arrays.append(block)
        def calc(t,j):
            return 100*sum(w*sum(y[j]for y in yy)/len(yy)for w,ix,yy in t)
        def rounded(seq):
            return [round(float(x),3)for x in seq]
        for j,kind in enumerate(("both","single")):
            p,q=(calc(block,j)for block in arrays)
            raw=[100*sum(hits(r,data)[j]for r in rows)/600 for rows,data in ((prior,before),(items,after))]
            # Conservative identification interval if unavailable cells were arbitrary in either edition.
            change=(q-p)*mass/600
            span=100*(600-mass)/600
            print("Fixed v4",kind,"raw",rounded(raw),"aligned",rounded([p,q,q-p]),
                  "bounds full delta",rounded([change-span,change+span]),
                  "raw minus aligned delta",round(raw[1]-raw[0]-q+p,3))
        if bootstrap:
            # Draw the same multiplier for an old and a new row from a common source problem.
            rng=np.random.default_rng(20261231)
            draws=[]
            for _ in range(20):
                w=rng.exponential(size=(200,len(clusters)))
                contrast=np.zeros((200,2))
                for sign,block in zip((-1,1),arrays):
                    for wt,idx,yy in block:
                        sub=w[:,idx]
                        contrast+=sign*wt*(sub@np.array(yy))/sub.sum(axis=1,keepdims=True)
                draws.append(100*contrast)
            ci=np.quantile(np.concatenate(draws),[.025,.975],axis=0)
            print("Fixed v4 paired mother interval, common support, both then single",
                  rounded(ci[:,0]),rounded(ci[:,1]))


def drift_study(prior,items,before,after,bootstrap=False):
    """Describe a fully observed turnover. No hypothetical model predictions."""
    old={r["id"]:r for r in prior}
    new={r["id"]:r for r in items}
    keep=[r for u,r in old.items() if u in new]
    lost=[r for u,r in old.items() if u not in new]
    fresh=[r for u,r in new.items() if u not in old]
    require(len(old)==len(new)==600 and 0<len(lost)==len(fresh)<600,"Wrong delta")
    require(all(before[t["id"]]==after[t["id"]]for t in keep),"Retained score moved")
    scores={**before,**after}
    group=(fresh,keep,lost)
    def hit(r):
        return int(it.fr.both(scores[r["id"]]))
    def summary(rows):
        c=it.pair_counts(rows,scores)
        n=len(rows)
        invalid_blank=sum(all(not t["correct"]for t in scores[r["id"]].values())
                          and any(not t["valid"]for t in scores[r["id"]].values())for r in rows)
        two_wrong=c["neither"]-c["same_wrong"]-invalid_blank
        require(c["n"]==n and two_wrong>=0 and 2*c["both"]+c["one"]==c["original"]+c["rotated"]
                and c["both"]==sum(map(hit,rows)),"Partial score")
        return [n,c["both"],c["one"],c["same_wrong"],two_wrong,invalid_blank,
                c["original"]+c["rotated"],c["invalid"]]
    print("Drift columns: n, both, one, same wrong, different wrong, zero with invalid, single hits, invalid replies")
    for name,g in zip(("incoming","retained","departing"),group):
        print("Drift counts",name,summary(g))
        for k,v in sorted(it.fr.partition(g,lambda r:r["split"]).items()):
            print("Drift split",name,k,summary(v))
        for k,v in sorted(it.fr.partition(g,lambda r:it.fr.bucket(r["chars"])).items()):
            print("Drift length",name,k,summary(v))
    left,ref,right=(summary(g)for g in group)
    net=left[1]-right[1]
    gain=(left[-2]-right[-2])/2
    order=(right[2]-left[2])/2
    require(gain+order==net,"Order decomposition")
    print("Net change in both, half the single-hit change, minus half the change in one",net,gain,order)
    def rounded(x):
        return [round(a,3)for a in x]
    n=len(fresh)
    terms=(left[1]-n*ref[1]/len(keep),n*ref[1]/len(keep)-right[1])
    require(abs(sum(terms)-net)<1e-8,"Reference decomposition")
    print("Retained reference, hit contributions from incoming and departing",rounded(terms))
    def strata(g,fields):
        return it.fr.partition(g,lambda r:tuple(it.fr.bucket(r["chars"])if f=="length"
                                                else r[f]for f in fields))
    # Exponential multipliers keep all variants together, including when a mother
    # occurs in several cells. Cell shares are fixed at incoming frequencies.
    def align(fields,subsets,labels):
        dist=[strata(g,fields)for g in subsets]
        support=sorted(set.intersection(*(set(m) for m in dist)))
        groups=[[m[z]for z in support]for m in dist]
        cover=[sum(map(len,w))for w in groups]
        if not support:
            print("Aligned empty",fields,labels)
            return
        share=[len(g)/cover[0]for g in groups[0]]
        rates=[sum(w*sum(map(hit,g))/len(g)for w,g in zip(share,parts))for parts in groups]
        diff=rates[0]-rates[-1]
        print("Aligned",fields,labels,"cells",len(support),"n",cover,
              "full",[len(g)for g in subsets],"rates pp",rounded(100*z for z in rates),
              "gap pp",round(100*diff,3))
        if not bootstrap:
            return
        import numpy as np
        seed=np.random.default_rng(20261231)
        clusters={}
        layout=[]
        for blocks in groups:
            idx=[clusters.setdefault(it.fr.cluster(r),len(clusters)) for b in blocks for r in b]
            passed=[hit(r)for b in blocks for r in b]
            at=np.cumsum([0]+[len(b)for b in blocks[:-1]])
            layout.append((np.asarray(idx),np.asarray(passed),at))
        def means(g):
            idx,success,at=g
            ww=weights[:,idx]
            denom=np.add.reduceat(ww,at,axis=1)
            numer=np.add.reduceat(ww*success,at,axis=1)
            return ((numer/denom)*share).sum(axis=1)
        def columns(a):
            return [a[0]-a[-1]]+([a[0]-a[1],a[1]-a[2]]if len(a)==3 else [])
        values=[]
        for _ in range(50):
            weights=seed.exponential(size=(200,len(clusters)))
            values.append(np.column_stack(columns([means(g)for g in layout])))
        draws=np.concatenate(values)
        quant=np.quantile(100*draws,(.025,.975),axis=0)
        print("Aligned intervals pp",fields,labels,"clusters",len(clusters),"overall then successive gaps",
              quant.T.round(3).tolist())
    for f in ((),("primary","source","width"),("primary","source","width","split"),
              ("primary","source","width","length")):
        align(f,group,"in/kept/out")
    # Distinguish new designs from a change in prevalence of controlled pairs.
    latest=max((r.get("first") or "5.0" for r in prior),key=lambda s:int(s.split(".")[1]))
    for label,ref in (("retained single-factor",[r for r in keep if r["single_factor"]]),
                      ("retained most recent",[r for r in keep if r.get("first")==latest])):
        if not ref:
            continue
        for features in (("primary","source","width"),("primary","source","width","split")):
            align(features,(fresh,ref),"in/"+label)
    for field in ("heldout","development"):
        align(("primary","source","width"),
              [[r for r in g if r["split"]==field]for g in (fresh,lost)],field+" in/out")
    for label,fn in (("axis",lambda r:r["primary"]),("source",lambda r:r["source"]),
                     ("paired",lambda r:"factor" if r["single_factor"] else "paired" if r["paired_with"] else "solo")):
        vals=[it.fr.partition(g,fn)for g in group]
        for k in sorted(set.union(*(set(x) for x in vals))):
            print("Drift cells",label,k,[summary(m[k])[:3]for m in vals])


def screen_frontier(pool,bounds,chosen):
    """Change no lock. Minimize 3/4 or 4/4 screens at fixed development volume and identical fresh holdouts."""
    if "screen_mix" not in bounds:
        return
    import numpy as np
    from scipy.optimize import milp,Bounds,LinearConstraint
    from scipy.sparse import coo_matrix
    masks=defaultdict(set)
    counts=Counter()
    for u,r in pool.items():
        if r["prior_number"]:
            masks["old"].add(u)
        elif r["split"]=="heldout":
            require(not r["screen"],"Scored holdout")
            masks["holdout"].add(u)
        else:
            p=pool[r["paired_with"]]
            marks=[(s,k["key"])for k in (r,p) for s in k["screen"]]
            require(len(marks)==4 and p["split"]==r["split"]=="development","Incomplete screen")
            invalid=any(s=="-"for s,k in marks)
            n=sum(s==k for s,k in marks)
            masks["dev"].add(u)
            if n>=3 and not invalid:
                masks["high"].add(u)
            if u<r["paired_with"]:
                counts["invalid" if invalid else str(n)]+=1
    size=len(chosen & masks["dev"])
    observed=len(chosen & masks["high"])
    require(size%2==observed%2==0,"Incomplete selected pairs")
    print("Screen supply in families",sorted(counts.items()),"development families",size//2,
          "observed >=3",observed//2,"target at most a third",size//6)
    eqs=list(constraints(pool,bounds))
    eqs.append(({i:1 for i,u in enumerate(pool) if u in masks["dev"]},size,size))
    high=np.array([int(u in masks["high"])for u in pool])
    js,ks,ws,lo,hi=[],[],[],[],[]
    for j,(eq,a,b) in enumerate(eqs):
        lo.append(a)
        hi.append(b)
        for k,w in eq.items():
            js.append(j)
            ks.append(k)
            ws.append(w)
    mat=coo_matrix((ws,(js,ks)),shape=(len(lo),len(pool))).tocsc()
    for fixed in (True,False):
        same=masks["holdout"] | (masks["old"] if fixed else set())
        low=np.array([int(u in same and u in chosen)for u in pool])
        up=np.array([int(u not in same or u in chosen)for u in pool])
        opt=milp(high,integrality=np.ones(len(pool)),bounds=Bounds(low,up),
                 constraints=LinearConstraint(mat,lo,hi),options={"mip_rel_gap":0.0})
        require(opt.success,str(opt.message))
        x=np.rint(opt.x).astype(int)
        n=int(high@x)
        require(np.all(x>=low)and np.all(x<=up)and np.all(mat@x>=lo)and np.all(mat@x<=hi)
                and n%2==0 and n<=observed and abs(n-opt.fun)<.01,"Shadow feasibility")
        print("Screen minimum >=3 in families","reuse fixed" if fixed else "reuse free",n//2,
              "feasible at a third",3*n<=size,"shortfall in low-screen families",max(0,n//2-size//6))


def retention_frontier(edition):
    """Hold the actual incoming questions fixed. Never read any official response."""
    import numpy as np
    from scipy.optimize import milp,Bounds,LinearConstraint
    from scipy.sparse import coo_matrix
    require(int(edition.split(".")[1])>=3,"Need a prior incremental cohort")
    lock=obj(path_for(edition)/"candidate.json")
    prior=path_for(previous_name(edition))/"candidate.json"
    rows=base_rows(obj(prior),read(prior))
    old=set(rows)
    actual={r["id"]for r in lock["items"]}
    added=actual-old
    assert len(added)==len(old-actual)
    for r in lock["items"]:
        if r["id"] in added:
            require(not r["prior_number"] and r["first"]==edition,"Wrong birth cohort")
            rows[r["id"]]=r
    bounds=dict(lock["bounds"],add=len(added),max_add=len(added))
    verify_choice(edition,rows,bounds,actual)
    points={u:sum(merits(r,edition).values())for u,r in rows.items()}
    recent={u for u in old if int(rows[u]["first"].split(".")[1])>=2}
    obj0=sum(points[u]for u in actual)
    terms=list(constraints(rows,bounds))
    indices={u:i for i,u in enumerate(rows)}
    def optimum(cost,extra=()):
        ii,jj,vals,lo,hi=[],[],[],[],[]
        for i,(eq,mn,mx) in enumerate(terms+list(extra)):
            lo.append(mn)
            hi.append(mx)
            for j,v in eq.items():
                ii.append(i)
                jj.append(j)
                vals.append(v)
        c=[cost.get(u,0) for u in rows]
        a=coo_matrix((vals,(ii,jj)),shape=(len(lo),len(rows))).tocsc()
        out=milp(c,integrality=np.ones(len(rows)),bounds=Bounds(0,1),
                 constraints=LinearConstraint(a,lo,hi),options={"mip_rel_gap":0.0})
        require(out.success,str(out.message))
        z={u for u,y in zip(rows,out.x) if y>.5}
        verify_choice(edition,rows,bounds,z)
        require(added<=z and abs(sum(cost.get(u,0)for u in z)-out.fun)<.01,"Retirement bound")
        return z
    keep={u:1 for u in recent}
    weight={u:-v for u,v in points.items()}
    edge=optimum(keep)
    maximum=len(recent-edge)
    minimal=len(recent-optimum({u:-1 for u in recent}))
    best=optimum(weight,[({indices[u]:1 for u in recent},len(recent)-maximum,len(recent)-maximum)])
    same=optimum(keep,[({indices[u]:w for u,w in points.items()},obj0,obj0)])
    require(len(recent-best)==maximum and sum(points[u] for u in same)==obj0,"Frontier mismatch")
    loss=obj0-sum(points[u] for u in best)
    require(loss>=0 and minimal<=len(recent-actual)<=len(recent-same)<=maximum,"Retirement comparison")
    print("Retirement",edition,"fixed incoming",len(added),"previously added since 5.2",len(recent),
          "removed observed",len(recent-actual),"possible range",minimal,maximum,
          "maximum at equal points",len(recent-same),"loss at maximum",loss)
    for omit in (("paired","factor"),("screened_easy",),("paired","factor","screened_easy"),
                 ("paired","factor","screened_easy","distance","untouched","agreement","review","proof","holdout_proof","long","summary")):
        adjust={u:sum(p for k,p in merits(r,edition).items()if k not in omit) for u,r in rows.items()}
        # A one-point difference dominates any possible tie-break over a 600-item choice.
        low=optimum({u:-601*p-int(u in recent)for u,p in adjust.items()})
        high=optimum({u:-601*p+int(u in recent)for u,p in adjust.items()})
        require(sum(adjust[u] for u in low)==sum(adjust[u] for u in high),"Ablation points")
        if len(omit)>3:
            require((len(recent-low),len(recent-high))==(minimal,maximum),"Constant old item scores")
        print("Retirement ablation",edition,omit if len(omit)<=3 else "all inherited bonuses",
              "range at optimum",len(recent-low),len(recent-high))
    # This part still accepts no formal outcomes. Apply the same tie order to all four
    # objectives. Preserve the actual new families, source margins and development screens.
    achieved=targets({u:rows[u]for u in actual})
    floors={**bounds,**achieved}
    verify_choice(edition,rows,floors,actual)
    strict=list(constraints(rows,floors))
    relaxed=terms
    terms=strict
    require(added<=actual and len(terms)==len(relaxed),"Invalid support")
    screen_weights={u:sum(w for k,w in merits(r,edition).items()
                          if k in ("agreement","review","summary","screened_easy"))for u,r in rows.items()}
    max_screen=sum(screen_weights[u]for u in optimum({u:-v for u,v in screen_weights.items()}))
    quality_floor=({indices[u]:v for u,v in screen_weights.items()},max_screen,max_screen)
    free_max=len(recent-optimum(keep))
    fixed_max=len(recent-optimum(keep,[quality_floor]))
    fixed_min=len(recent-optimum({u:-1 for u in recent},[quality_floor]))
    print("Coverage capacity",edition,"observed",achieved,"maximum retirement",free_max,
          "at best quality and screen",fixed_min,fixed_max)
    require(fixed_min<=fixed_max<=free_max<=maximum,"Coverage ordering")
    terms=relaxed
    quality={"agreement","review","summary"}
    rules={"current":None,"no-pair":{"paired","factor"},"quality+screen":quality|{"screened_easy"},
           "quality":quality,
           "floor+screen":quality|{"screened_easy"},"floor":quality,
           "floor+screen+rotation":quality|{"screened_easy"}}
    panels={}
    for name,keys in rules.items():
        terms=strict if name.startswith("floor")else relaxed
        extra=[]
        if name=="floor+screen+rotation":
            extra=[quality_floor,({indices[u]:1 for u in recent},len(recent)-fixed_max,len(recent)-fixed_max)]
        def points_for(r):
            weights=merits(r,edition)
            if keys is None:return sum(weights.values())
            if name=="no-pair":return sum(x for k,x in weights.items()if k not in keys)
            return sum(x for k,x in weights.items()if k in keys)
        weights={u:points_for(r)for u,r in rows.items()}
        panels[name]=[]
        totals=set()
        for i in range(9):
            salt=edition if not i else "retirement-v1/"+str(i)+"/"+edition
            tie={u:int(digest(salt+"/"+u)[:8],16)%1000 for u in rows}
            cost={u:-1000000*weights[u]-tie[u]for u in rows}
            z=optimum(cost,extra)
            if name.startswith("floor"):
                verify_choice(edition,rows,floors,z)
            if name=="floor+screen+rotation":
                require(len(recent-z)==fixed_max and sum(screen_weights[u]for u in z)==max_screen,
                        "Coverage rotation changed the protected quality score")
            if not i and name=="current":
                require(z==actual,"Fixed incoming replay changed locked set")
            totals.add(sum(weights[u]for u in z))
            panels[name].append(z)
        require(len(totals)==1,"Tie break altered merit score")
    print("Replacement panel digest",edition,signature({k:[sorted(z)for z in v]for k,v in panels.items()}))
    return rows,panels


def describe_retirement(edition,rows,panels,prior,current):
    """Post-selection sensitivity. No missing or counterfactual answers are imputed."""
    chosen=panels["current"][0]
    old={u for u,r in rows.items()if r["prior_number"]}
    recent={u for u in old if int(rows[u]["first"].split(".")[1])>=2}
    models={}
    for m in MODELS:
        a,b=inherited(prior[m]),inherited(current[m])
        require(set(a)==old and set(b)==chosen and all(a[u]==b[u]for u in old&chosen),
                "Unknown or changed inherited result")
        models[m]={**a,**b}
    def summary(z):
        current_rows=[rows[u]for u in sorted(z)]
        assert z-old==chosen-old and len(z)==600
        out=[len(z-chosen),len(recent-z),sum(bool(r["paired_with"])for r in current_rows),
             sum(bool(r["single_factor"])for r in current_rows),
             sum((r["distance"]or 0)>=1000 for r in current_rows),
             sum(r["chars"]>=5000 for r in current_rows),
             sum(r["primary"]=="P"and r["route"]=="L"for r in current_rows),
             sum(r["split"]=="heldout"for r in current_rows)]
        for m in MODELS:
            p=it.pair_counts(current_rows,models[m])
            require(p["n"]==600 and not p["partial"],"Incomplete panel support")
            out.extend([p["both"],p["original"]+p["rotated"],p["one"],p["invalid"]])
        return list(map(int,out))
    print("Replacement panel columns swapped, recent dropped, paired, single factor, distant, long,"
          " P routes, held out, then both, singles, one, invalid for each model",list(MODELS))
    base=[summary(z)for z in panels["current"]]
    def span(values):
        return [(min(v),sorted(v)[4],max(v))for v in zip(*values)]
    for name,alternatives in panels.items():
        result=[summary(z)for z in alternatives]
        diffs=[[a-b for a,b in zip(p,q)]for p,q in zip(result,base)]
        print("Replacement replay",edition,name,"original tie",result[0],"min/median/max",span(result))
        print("Replacement matched changes",edition,name,span(diffs),"both by tie",
              [[d[k]for d in diffs]for k in (8,12)])


def split_account(edition,pool,selected,results,bootstrap=False):
    """Break down a realized split gap. Rejected development items have no official outcomes."""
    from fractions import Fraction
    fresh=[r for r in pool.values() if not r["prior_number"]]
    require(all(r["first"]==edition for r in fresh),"Wrong entry edition")
    base=[pool[u] for u in sorted(selected)]
    before=[r for r in base if int(r["first"].split(".")[1])<2]
    after=[r for r in base if int(r["first"].split(".")[1])>=2]
    def screen(r):
        require(r["split"]=="development" and r["screen"] and len(r["screen"])==2,
                "No evaluation for a development candidate")
        return sum(k==r["key"]for k in r["screen"])
    def official(r,m):
        require(r["id"]in selected and set(results[m][r["id"]])==set(ORDERS),"Unknown outcome")
        return sum(results[m][r["id"]][k]["correct"]for k in ORDERS)
    def pp(x):return round(100*float(x),3)
    def rates(group,fn):
        a=list(map(fn,group))
        return [Fraction(sum(a),2*len(a)),Fraction(a.count(2),len(a))]
    def table(vals):return [pp(z) for z in vals]
    for name in ["all",*it.f.AXES]:
        subset=[r for r in fresh if name in ("all",r["primary"])]
        d=[r for r in subset if r["split"]=="development"]
        s=[r for r in d if r["id"]in selected]
        h=[r for r in subset if r["split"]=="heldout" and r["id"]in selected]
        sizes=[len(d),len(s),len(h)]
        if min(sizes)==0:
            print("Unobserved screen contrast",edition,name,sizes)
            continue
        require(not any(r["screen"]for r in h),"Held-out screen found")
        initial,kept=rates(d,screen),rates(s,screen)
        full=[rates(x,lambda r:official(r,m))for m in MODELS for x in (s,h)]
        print("Split stages",edition,name,sizes,"invalid first orders",sum(r["screen"].count("-")for r in d),
              "pool/selected screen, selected and held per model, [single, both]",
              *map(table,(initial,kept,*full)))
        for label,x,y,dev,held,d6,h6 in zip(("single","both"),initial,kept,*full):
            # (x-y) is the observed contrast on screens, (y-dev) is the net repeat change.
            # (held-x) also includes source composition, cohort allocation and stochastic variation.
            parts=[x-y,y-dev,held-x]
            transfer=(h6-held)-(d6-dev)
            require(sum(parts)==held-dev and sum(parts)+transfer==h6-d6,"Split identity")
            print("Split accounting",edition,name,label,"pool minus selected / selected minus repeat / held minus pool",
                  table(parts),"gaps both models",table([held-dev,h6-d6]),"interaction",pp(transfer))
    def resample(title,g,h):
        if not bootstrap:return
        import numpy as np
        def matrix(group):
            out=[]
            grouped=it.fr.partition(group,it.fr.cluster)
            for k in sorted(grouped):
                a=grouped[k]
                row=[len(a)]
                for m in MODELS:
                    t=[official(r,m)for r in a]
                    row.extend([sum(t)/2,t.count(2)])
                out.append(row)
            return np.array(out,dtype=float)
        left,right=matrix(g),matrix(h)
        if min(len(left),len(right))<10:return
        rng=np.random.default_rng(int(digest("edition-split/"+edition+"/"+title)[:8],16))
        def sample(t):
            x=t[rng.integers(0,len(t),size=(10000,len(t)))].sum(axis=1)
            return x[:,1:]/x[:,:1]
        draws=sample(right)-sample(left)
        diffs=np.column_stack([draws,draws[:,2:]-draws[:,:2]])
        print("Split interval",edition,title,"mothers",len(left),len(right),"single/both by model then interaction",
              np.round(np.sort(diffs*100,axis=0)[[249,9749]].T,3).tolist())
    def summarize(title,g):
        d,h=([r for r in g if r["split"]==s]for s in ("development","heldout"))
        if not d or not h:return
        cells=[]
        for m in MODELS:
            a,b=(rates(arr,lambda r:official(r,m))for arr in (d,h))
            cells.append([table(a),table(b),table([y-x for x,y in zip(a,b)])])
        print("Split cohorts",edition,title,[len(d),len(h)],"dev/held/gap [single,both]",*cells)
        resample(title,d,h)
    for name,group in (("all",base),("early",before),("recent",after)):
        summarize(name,group)
        for ax in it.f.AXES:summarize(name+"-"+ax,[r for r in group if r["primary"]==ax])
    # An exact decomposition by time of entry, with the two split sizes as observed.
    # Use the development composition as one reference, then switch references symmetrically.
    cohorts=it.fr.partition(base,lambda r:r["first"])
    ds={v:[r for r in group if r["split"]=="development"]for v,group in cohorts.items()}
    hs={v:[r for r in group if r["split"]=="heldout"]for v,group in cohorts.items()}
    if not all(ds.values())or not all(hs.values()):
        print("Not every entry edition in both groups",edition)
        return
    for m in MODELS:
        for i,mode in enumerate(("single","both")):
            def strata(part):
                n=sum(map(len,part.values()))
                return {v:(Fraction(len(g),n),rates(g,lambda r:official(r,m))[i]) for v,g in part.items()}
            d,h=strata(ds),strata(hs)
            by_effect=[]
            for v in sorted(cohorts):
                p,x=d[v]
                q,y=h[v]
                by_effect.append(((x+y)*(q-p)/2,(y-x)*(p+q)/2))
            mix,residual=map(sum,zip(*by_effect))
            require(mix+residual==sum(q*y for q,y in h.values())-sum(p*x for p,x in d.values()),
                    "Entry decomposition changed total")
            print("Entry mix",edition,m,mode,"mix / within-edition / gap",table([mix,residual,mix+residual]),
                  "by entry",dict(zip(sorted(cohorts),map(table,by_effect))))


def entry_results(items,results):
    """After the structural analysis, tabulate outcomes by original entry, counting each ID once."""
    first=it.fr.partition(items,lambda r:r["first"])
    for k,g in sorted(first.items()):
        for model in MODELS:
            data=results[model]
            count=it.pair_counts(g,data)
            out=[count["n"],count["both"],count["one"],count["neither"]]
            print("Entry group",k,model,"n/both/one/neither",out,"by split",
                  [(s,len(h),it.pair_counts(h,data)["both"]) for s,h in
                   sorted(it.fr.partition(g,lambda r:r["split"]).items())])


def selection_study(edition,pool,bounds,chosen,prior,current):
    """A second optimization changes weights only. All tie breaks stay fixed."""
    alt="5.3" if int(edition.split(".")[1])>=4 else "5.4"
    for changed in (("long",),("screened_easy",),("long","screened_easy")):
        counter=solve(edition,pool,bounds,weights_from=(alt,changed))
        removed=sorted(chosen-counter)
        added=sorted(counter-chosen)
        print("Weight sensitivity, alternate rule",alt,changed,"exchanges",len(added))
        require(len(removed)==len(added),"Unequal optimizer sizes")
        def exposure(ids):
            rows=[pool[u]for u in ids]
            return (len(rows),sum(bool(r["prior_number"])for r in rows),
                    sum(r["chars"]>=5000 for r in rows),sum(r["chars"]>=10000 for r in rows),
                    sum(r["split"]=="heldout"for r in rows),
                    sum(r["screen"]==2*r["key"]for r in rows))
        print("Weight exposure: all, inherited, long, very long, held out, both screened right")
        print("Actual only",exposure(removed),"alternate only",exposure(added))
        for model in MODELS:
            scores={**inherited(prior[model]),**inherited(current[model])}
            def interval(ids):
                known=[pool[u]for u in ids if set(scores.get(u,{}))==set(ORDERS)]
                right=it.pair_counts(known,scores)["both"]
                return len(known),right,right+len(ids)-len(known)
            a,b=interval(removed),interval(added)
            require(a[0]==len(removed),"Actual outcomes incomplete")
            print("Alternative support",model,changed,"known, low, high",a,b,
                  "bounds on alternative minus observed",b[1]-a[1],b[2]-a[1])


def base_rows(parent,questions):
    """Carry previous structural evidence. No scores from the locked evaluation appear here."""
    require([r["id"] for r in parent["items"]]==[q["id"] for q in questions],"Parent item order")
    if parent["edition"]=="5.1":
        earlier={t["id"]:(t["summary_votes"],t["route_votes"]) for t in obj(it.fs.LOCK)["items"] if t["v5"]}
        log=obj(it.DIAGNOSTICS)
        fresh=[r for r in parent["items"] if not r["v5"]]
        plan=it.shape_jobs(it.FORM_NAME,fresh,{q["id"]:q for q in questions})
        require(parent["edition"]=="5.1" and log["release"]==it.LOCK and
                log["plan"]["sha256"]==it.FORM_LOCK and
                signature({k:v for k,v in log.items() if k!="digest"})==log["digest"],"Prior supplemental votes")
        new,_=it.read_shapes(log,it.FORM_NAME,plan,parent["locked_utc"],set(),True)
        earlier.update(new)
    items={}
    for a in parent["items"]:
        uid=a["id"]
        r={k:v for k,v in a.items() if k not in ("weights","replaces","number")}
        if parent["edition"]=="5.1":
            s,t=earlier[uid]
            label=t[0] if t and len(set(t))==1 and t[0]!="?" else None
            r.update(summary_votes=s,route_votes=t,summary=bool(a["summary"] or s=="YY"),
                     route=label,first="5.0" if a["v5"] else "5.1")
        r["prior_number"]=a["number"]
        items[uid]=r
    return items


def lexical_tests(a):
    """Independent per variant, except paired-only which has privileged access to both clues."""
    import re, unicodedata
    def tokens(s):
        return set(re.findall(r"[a-z]+|[0-9]+|[\u4e00-\u9fff]",unicodedata.normalize("NFKC",s).lower()))
    def numbers(s):
        return set(re.findall(r"[0-9]+",unicodedata.normalize("NFKC",s)))
    def similarity(a,b):
        return len(a&b)/max(1,len(a|b))
    pairs=[]
    for i in range(2):
        q=it.card(a,i)
        scores=defaultdict(dict)
        opening=a["opening"][i]
        changed=tokens(opening)-tokens(a["opening"][1-i])
        for k,v in q["options"].items():
            scores["length"][k]=len(v)
            scores["stem"][k]=similarity(tokens(q["problem"]),tokens(v))
            scores["history"][k]=similarity(tokens(q["prefix"]),tokens(v))
            scores["opening"][k]=similarity(tokens(opening),tokens(v))
            scores["digits"][k]=len(numbers(opening)&numbers(v))
            scores["paired-only"][k]=len(changed&tokens(v))
        pairs.append({method:{k for k,z in d.items() if z==max(d.values())}
                      for method,d in scores.items()})
    for method in pairs[0]:
        a0,b0=[s[method] for s in pairs]
        first,second=a["gold"]
        credits=((first in a0)/len(a0),(second in b0)/len(b0))
        net=(((first in a0)-(second in a0))/len(a0)+
             ((second in b0)-(first in b0))/len(b0))/2
        yield method, sum(credits)/2, net, a0!=b0, credits==(1,1)


def cue_flags(a):
    return [rule for rule,_,_,_,both in lexical_tests(a) if both]


def reduced_choices(a, code):
    """Post-authoring content probes. Only the opening and choices are inputs.
    Arithmetic rules are hand-designed for a single family, never fitted to participant replies.
    """
    import re
    def keep_endgame(h,s):
        m,n,p=map(int,re.search(r"multipliers (\d+), (\d+), (\d+) for",s).groups())
        transitions=[(0,m),(4,n),(-h,p)]
        bound=max(abs(d)//(m-1) for d,m in transitions)
        pool=set(range(-bound,bound+1))
        while pool:
            sub={x for x in pool if any((x or d) and (x-d)%m==0 and (x-d)//m in pool
                                        for d,m in transitions)}
            if sub==pool:
                return False
            pool=sub
        return True
    def misses(h,s):
        # The smaller reachable set can be spotted without the irreducibility argument.
        times=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
        square=(0,1,3,2)
        shift={"c":2,"d":1,"c+d":3}[s.split()[-1].rstrip(".")]
        closure={(0,0)}
        while True:
            more=set(closure)
            for r,t in closure:
                for z in (t,t^shift):
                    more.update(((2^r^square[r],z^square[h]),(times[r][z^times[h][square[z]]],z)))
            if more==closure:
                return len({r for r,_ in closure})<4
            closure=more
    def matches(t,s):
        if code=="modulus":
            r=int(re.search(r"r=(-?\d+)",t)[1])
            return f"L(10,{-r%10})" in s
        if code=="divisor":
            period=5 if "sqrt" in t else 3
            return int(re.search(r"A_\{(\d+)\}",s)[1])%period==0
        if code=="one redundant test":
            marker="3b" if "1,2,3,4" in t else "4c"
            return marker not in s
        if code=="one symmetry":
            h=int(re.search(r"h=(\d+)",t)[1])
            fixed=[i for i in range(12) if (2*i-h)%12==0]
            j=2+fixed[0]%2
            k=(6-sum(i%2==0 for i in fixed))//2
            return f"A_{{{j}{k}}}" in s
        if code=="terminal recurrence":
            return keep_endgame(int(re.search(r"h=(\d+)",t)[1]),s)
        if code=="small closure":
            return misses(3 if "ω²" in t else 2,s)
        raise ValueError("No reduced test")
    answer=[]
    for t in a["opening"]:
        key,=(k for k,s in a["options"].items()if matches(t,s))
        answer.append(key)
    return "".join(answer)


def content_checks(log):
    plans=[d for d in log["decisions"] if d["study"]=="reduced input probes"]
    if not plans:
        return {}
    plan,=plans
    from itertools import permutations
    masks=plan["rules"]
    require(all(it.before(plan["utc"],d["utc"]) for d in log["decisions"]
                if d["study"]=="incremental selection"),"Late reduced probes")
    db={a["name"]:a for c in log["cohorts"] for a in c["families"]}
    require(set(masks)<=db.keys(),"Missing candidate for reduced probe")
    for name,code in masks.items():
        a=db[name]
        opt=a["options"]
        for seq in permutations(opt):
            view=dict(zip(opt,(opt[k]for k in seq)))
            for step in (1,-1):
                keys=reduced_choices({"opening":a["opening"][::step],"options":view},code)
                require([view[k]for k in keys]==[opt[k]for k in a["gold"][::step]],
                        "Irreproducible content probe "+name)
    return masks


def decision_evidence(log):
    """Retrospective probes on four 5.3 sources. No selection or response changes."""
    from itertools import combinations,permutations,product
    from math import comb,gcd
    from fractions import Fraction as F
    import re
    db={a["name"]:a for c in log["cohorts"] for a in c["families"]}
    def report(a,i,probes):
        # probes maps a visible test to the set of actions that are still possible.
        key=a["gold"][i]
        expected={key}
        require(set.intersection(*map(set,probes.values()))==expected,"Inconsistent diagnostic "+a["name"])
        def count(arms):
            out={frozenset(a["options"]):0}
            for y in arms:
                for k,v in list(out.items()):
                    b=k&frozenset(y)
                    out[b]=min(out.get(b,v+1),v+1)
            return out[frozenset(expected)]
        winners=[k for k,y in probes.items() if set(y)==expected]
        print("Local diagnostic",a["name"],i,len(probes),"unique",len(winners),
              "minimum",count(probes.values()),"example",winners[:1])

    # R. Express powers directly as rotations on each two-letter orbit.
    a=db["tracktrace"]
    opts={k:list(map(int,re.findall(r"\d+",v))) for k,v in a["options"].items()}
    require(all(len(v)==4 for v in opts.values()),"Malformed speeds")
    def fixed(shift):
        d=30//gcd(30,shift)
        return 0 if 6%d else comb(30//d,6//d)
    steps=dict(zip("ABCDEFGH",(13,29,17,3,5,1,21,19)))
    def code(v,r):
        return (1+(-1)**r)*sum(fixed(r*d)for d in v)
    for i,opening in enumerate(a["opening"]):
        pairs=re.findall("([A-H])↔([A-H])",opening)+[("E","F"),("G","H")]
        require(sorted(x for edge in pairs for x in edge)==sorted(steps),"Swap partition")
        def actual(r):
            return 0 if r%2 else 2*sum(fixed(r//2*(steps[x]+steps[y]))for x,y in pairs)
        report(a,i,{r:{k for k,v in opts.items() if actual(r)==code(v,r)}for r in range(30)})
        print("Rotation r=2",actual(2),{k:code(v,2)for k,v in opts.items()})

    # R. The extreme intervals are determined by comparing the secant slope with 3.
    a=db["tracefold"]
    charts={k:re.search(r"\b[UV]{2}\b",v)[0]for k,v in a["options"].items()}
    for i,opening in enumerate(a["opening"]):
        c=F(re.search(r"0\.\d+",opening)[0])+F(12,25)
        checks={}
        for j,d in enumerate((F(9,10),F(6,5))):
            # s = 50c/(sqrt(p)+sqrt(q)). Clear radicals without rounding.
            p,q=(25*(c+t)**2+F(656,25) for t in (-d,d))
            excess=(50*c/3)**2-p-q
            require(excess<=0 or excess**2!=4*p*q,"Tangent endpoint")
            moving="U" if excess>0 and excess**2>4*p*q else "V"
            checks[j]={k for k,v in charts.items() if v[j]==moving}
        report(a,i,checks)

    # P. Exhaust all paths of order seven and test both cuts by direct connectivity.
    a=db["pathturn"]
    wants={k:int(re.search(r"beside (\d+)",v)[1])for k,v in a["options"].items()}
    def admissible(path,j):
        edges={frozenset(edge)for edge in zip(path,path[1:])}
        if {1,j} in edges:return True
        for left in edges:
            if 1 not in left:continue
            u,=left-{1}
            if u<=j:continue
            for right in edges:
                if j not in right or left&right:continue
                v,=right-{j}
                temp=(edges-{left,right})|{frozenset((1,j)),frozenset((u,v))}
                if len(temp)!=len(edges):continue
                seen={1}
                for _ in edges:
                    for e in temp:
                        if seen&e:seen|=e
                if len(seen)==len(path):return True
        return False
    for i,opening in enumerate(a["opening"]):
        x,y=map(int,re.findall(r"\d+",opening))
        paths=[(x,)+s+(y,)for s in permutations(sorted(set(range(1,8))-{x,y}))]
        report(a,i,{''.join(map(str,p)):{k for k,j in wants.items() if admissible(p,j)}for p in paths})

    # C. Retain only a subset of the requested starting signs. Feasibility is joint.
    a=db["twosidedmaxima"]
    opts={k:re.search(r"\[([.+]+)\]",v)[1]for k,v in a["options"].items()}
    ending=re.search(r"\[([.+]+)\]",a["recap"])[1]
    def signs(z):
        h=0
        out=""
        for x in z:
            h=max(0,h+x)
            out+="+" if h else "."
        return out
    for i,opening in enumerate(a["opening"]):
        h=int(re.search(r"[+−]1",opening)[0].replace("−","-"))
        low=[v for v in product(range(-2,3),repeat=4)if sum(v)==h and signs(v)==ending[:4]]
        high=[v for v in product(range(-2,3),repeat=5)if sum(v)==-h]
        support=Counter(signs((lo+hi)[::-1])[::-1]for lo in low for hi in high if signs(lo+hi)==ending)
        def feasible(sub):
            return {k for k,v in opts.items() if any(all(w[j]==v[j]for j in sub)for w in support)}
        require(feasible(range(9))=={a["gold"][i]},"Simultaneous row feasibility")
        for n in range(1,10):
            wins=[tuple(j+1 for j in sub)for sub in combinations(range(9),n)if len(feasible(sub))==1]
            if wins:break
        print("Local diagnostic",a["name"],i,"vectors",sum(support.values()),"patterns",len(support),
              "minimum signs",n,"examples",wins[:4],"witnesses",{k:support[v]for k,v in opts.items()})


def contrast_cues(log, keep=None):
    """Inventory from text and keys only. The comparison is conditional on the option set."""
    groups=[a for g in log["cohorts"] for a in g["families"] if keep is None or a["name"] in keep]
    print("Surface checks on pairs, independent of displayed position. Flags mark two unique correct maxima.")
    print("scope families binary equal lengths mean random credit")
    for scope in ("all","development","heldout"):
        part=[a for a in groups if scope=="all" or a["split"]==scope]
        if not part:continue
        base=sum(1/len(a["options"]) for a in part)/len(part)
        print(scope,len(part),sum(len(a["options"])==2 for a in part),
              sum(len(set(map(len,a["options"].values())))==1 for a in part),round(base,4))
        rows=defaultdict(list)
        for a in part:
            for method,credit,net,changed,both in lexical_tests(a):
                rows[method].append((credit,net,changed,both,a["name"]))
        print("rule mean-single mean-directional changed-top-sets both-unique pair-names")
        for method,table in rows.items():
            flags=[x[4]for x in table if x[3]]
            print(method,*[round(sum(x[i]for x in table)/len(table),4)for i in (0,1)],
                  sum(x[2]for x in table),len(flags),flags)
            if method in ("length","stem"):
                require(all(not x[1] and not x[2] and not x[3] for x in table),"Static policy flipped")


def structural(log,verified,base,cards,forms,*,capacity=False):
    """The proposed primary must survive the independent review of both variants."""
    db,votes,answers,pending,_,_=verified
    require(capacity or not pending,"Missing review or development results")
    shortcuts=content_checks(log)
    rows=dict(base)
    questions=dict(cards)
    panels=[]
    for cohort in log["cohorts"]:
        for a in cohort["families"]:
            h=it.v.adjudicate(a,votes)
            panels.append(h)
            if not h["eligible"]:
                continue
            if h["rows"][0]["primary"]!=a["intent"]:
                h.update(eligible=False,omit="intended boundary not supported")
                continue
            if a["name"] in shortcuts:
                h.update(eligible=False,omit="restricted information sufficient to choose both",
                         rules=[shortcuts[a["name"]]])
                continue
            flags=cue_flags(a)
            if flags:
                h.update(eligible=False,omit="surface clue recovered both variants",rules=flags)
                continue
            for i,r in enumerate(h["rows"]):
                uid=r["id"]
                q=it.card(a,i)
                src,m=it.family_key(a)
                require(uid not in rows and r["rival"] in q["options"] and
                        r["rival"]!=q["gold"]==r["gold"],"Invalid key or rival")
                sv,rv=forms[uid]
                screen=None
                if a["split"]=="development":
                    pair=answers.get((uid,"full"),{})
                    require(capacity or set(pair)==set(ORDERS),"Missing development screen")
                    screen="".join(pair[o].get("restored") or "-" for o in ORDERS if o in pair)
                elif (uid,"full") in answers:
                    raise ValueError("Screened holdout")
                rows[uid]=dict(id=uid,origin=cohort["name"],first=log["version"],prior_number=None,
                    primary=r["primary"],secondary=r["secondary"],source=src,mother=m,
                    key=q["gold"],rival=r["rival"],template=a["name"],level=a["level"],
                    width=len(a["options"]),subject=a["subject"],split=a["split"],screen=screen,
                    chars=len(q["prefix"]),source_chars=a["source_chars"],distance=r["distance"],
                    paired_with=h["rows"][1-i]["id"],single_factor=True,
                    initial="".join(k or "?" for k in r["initial"]),
                    final="".join(k or "?" for k in r["final"]),risk=r["risk"],
                    card_sha256=signature(q),tokens=a["input_tokens"][i][0],verified=False,
                    visible_tokens=a["input_tokens"][i],depth=a.get("depth"),v5=None,wave=None,
                    intent=a["intent"],visibility=a["visibility"],evidence=a["hinge"],
                    summary_votes=sv,route_votes=rv,summary=sv=="YY",
                    route=rv[0] if len(set(rv))==1 and rv[0]!="?" else None)
                questions[uid]=q
    if log["version"] in ("5.5","5.6"):
        probes=edited_premises(log,False)
        for row in rows.values():
            if row["prior_number"]:
                continue
            changed,far=probes.get(row["template"],(False,False))
            row.update(inner_switch=changed,inner_distant=changed and far)
    return rows,questions,panels


def targets(parent):
    def count(fn):
        return sum(1 for r in parent.values() if fn(r))
    return dict(distant=count(lambda r:(r["distance"] or 0)>=1000),
                pair=count(lambda r:r["paired_with"]),single=count(lambda r:r["single_factor"]),
                long=count(lambda r:r["chars"]>=5000),very_long=count(lambda r:r["chars"]>=10000),
                summaries=count(lambda r:r["primary"]=="R" and r["summary"]),
                routes=count(lambda r:r["primary"]=="P" and r["route"]=="L"),
                hidden_routes=count(lambda r:r["primary"]=="P" and r["route"]=="L" and r["split"]=="heldout"),
                heldout=count(lambda r:r["split"]=="heldout"))


def merits(r,edition):
    """Fixed before formal scoring. Two wrong development orders have no premium."""
    distance=(r["distance"] or 0)>=1000
    route=(r["primary"]=="P" and r["route"]=="L")
    held=r["split"]=="heldout"
    stable=len(set(r["final"]))==1
    require(not held or not r["screen"],"Held-out score leakage")
    common=dict(agreement=3*stable,review=-6*(r["risk"].count("OK")<3),
                distance=5*distance,long=14*(r["chars"]>=5000)+22*(r["chars"]>=10000),
                summary=-16*(r["summary"] and r["primary"]=="R"),proof=14*route,
                holdout_proof=8*(route and held),screened_easy=-7*(r["screen"]==2*r["key"]))
    if r["prior_number"]:
        common.update(prior=32,paired=4*bool(r["paired_with"]),factor=3*r["single_factor"],
                      untouched=3*held)
    else:
        common.update(confirmed_pair=32,proof_boundary=4*(r["primary"]=="B"),
                      hidden=3*held)
    if int(edition.split(".")[1])>=4:
        # Coverage floors protect the long cases. Keep difficulty evidence restricted
        # to the recorded development screen, including on inherited questions.
        common.update(long=2*(r["chars"]>=5000)+3*(r["chars"]>=10000),
                      screened_easy=-14*(r["screen"]==2*r["key"]))
    return {k:int(v) for k,v in common.items() if v}


def value(edition,r,weights_from=None):
    weights=merits(r,edition)
    if weights_from:
        other,fields=weights_from
        alternate=merits(r,other)
        for key in fields:
            weights[key]=alternate.get(key,0)
    base=sum(weights.values())
    return 1000000*base+int(digest(edition+"/"+r["id"])[:8],16)%1000


def constraints(rows,bounds):
    seq=list(rows.values())
    def cnt(f,a,b=None):
        return {i:1 for i,r in enumerate(seq) if f(r)},a,a if b is None else b
    yield cnt(lambda r:True,600)
    for cell,n in it.MIX.items():
        yield cnt(lambda r:(r["source"],r["width"])==cell,n)
    for cell,n in it.KEYS.items():
        yield cnt(lambda r:(r["width"],r["key"])==cell,n)
    for k in it.f.AXES:
        yield cnt(lambda r:r["primary"]==k,150)
        for s in it.f.SOURCES:
            yield cnt(lambda r:r["primary"]==k and r["source"]==s,12,65)
    ids={u:i for i,u in enumerate(rows)}
    for i,r in enumerate(seq):
        if not r["paired_with"]:
            continue
        j=ids[r["paired_with"]]
        require(seq[j]["paired_with"]==r["id"],"Broken pair")
        if i<j:
            yield {i:1,j:-1},0,0
    yield cnt(lambda r:r["paired_with"],bounds["pair"],600)
    yield cnt(lambda r:r["single_factor"],bounds["single"],600)
    yield cnt(lambda r:(r["distance"] or 0)>=1000,bounds["distant"],600)
    yield cnt(lambda r:r["chars"]>=5000,bounds["long"],600)
    yield cnt(lambda r:r["chars"]>=10000,bounds["very_long"],600)
    yield cnt(lambda r:r["primary"]=="R" and r["summary"],0,bounds["summaries"])
    yield cnt(lambda r:r["primary"]=="P" and r["route"]=="L",bounds["routes"],150)
    yield cnt(lambda r:r["primary"]=="P" and r["route"]=="L" and r["split"]=="heldout",
              bounds["hidden_routes"],150)
    yield cnt(lambda r:r["split"]=="heldout",bounds["heldout"],230)
    yield cnt(lambda r:not r["prior_number"],bounds.get("add",0),bounds.get("max_add",600))
    for k,n in bounds.get("new_axis",{}).items():
        yield cnt(lambda r:not r["prior_number"] and r["primary"]==k,n,150)
    for s,n in bounds.get("new_source",{}).items():
        yield cnt(lambda r:not r["prior_number"] and r["source"]==s,n,it.SIZES[s])
    if "inner" in bounds:
        for field,thirds in bounds["inner"].items():
            require(field in ("inner_switch","inner_distant") and thirds in (1,2,3),
                    "Unknown intervention target")
            yield {i:3*int(r[field])-thirds for i,r in enumerate(seq) if not r["prior_number"]},0,1800
    if "exclude_ids" in bounds:
        forbid=set(bounds["exclude_ids"])
        require(forbid<=rows.keys(),"Unknown format exclusion")
        yield cnt(lambda r:r["id"] in forbid,0)
    if "screen_mix" in bounds:
        # Keep a genuine unscreened comparison. A malformed answer cannot earn difficulty credit.
        opt=bounds["screen_mix"]
        fresh={u:r for u,r in rows.items() if not r["prior_number"]}
        require(all(r["paired_with"] in fresh and r["split"]==fresh[r["paired_with"]]["split"]
                    for r in fresh.values()),"Incomplete pair in development design")
        yield cnt(lambda r:r["id"] in fresh and "-" in (r["screen"] or ""),0)
        for split in ("heldout","development"):
            # At least one third of the changes from each split.
            yield {i:3*int(r["split"]==split)-1 for i,r in enumerate(seq) if r["id"] in fresh},0,1200
        def both_clear(r):
            return r["screen"]==2*r["key"]
        easy={u for u,r in fresh.items() if both_clear(r) and both_clear(fresh[r["paired_with"]])}
        pct=opt["max_easy_percent"]
        require(type(pct)is int and 0<=pct<=100,"Screen ceiling")
        yield {i:100*int(r["id"] in easy)-pct for i,r in enumerate(seq)
               if r["id"] in fresh},-60000,0


def verify_choice(edition,rows,bounds,chosen,*,weights_from=None):
    require(len(chosen)==600 and chosen<=rows.keys(),"Wrong coverage")
    bits=[u in chosen for u in rows]
    for i,(eq,lo,hi) in enumerate(constraints(rows,bounds)):
        require(lo<=sum(bits[j]*w for j,w in eq.items())<=hi,"Margin "+str(i))
    by=it.fr.partition([rows[u] for u in chosen],it.fr.cluster)
    require(all(len({r["split"] for r in g})==1 for g in by.values()),"Split group")
    return sum(value(edition,rows[k],weights_from) for k in chosen)


def solve(edition,rows,bounds,*,weights_from=None):
    import numpy as np
    from scipy.optimize import milp,Bounds,LinearConstraint
    from scipy.sparse import coo_matrix
    i,j,w,low,high=[],[],[],[],[]
    for row,(eq,lo,hi) in enumerate(constraints(rows,bounds)):
        low.append(lo)
        high.append(hi)
        for k,c in eq.items():
            i.append(row)
            j.append(k)
            w.append(c)
    matrix=coo_matrix((w,(i,j)),shape=(len(low),len(rows))).tocsc()
    opt=milp([-value(edition,r,weights_from) for r in rows.values()],integrality=np.ones(len(rows)),
             bounds=Bounds(0,1),constraints=LinearConstraint(matrix,low,high),
             options={"mip_rel_gap":0.0})
    require(opt.success,str(opt.message))
    selected={u for u,x in zip(rows,opt.x) if x>0.5}
    require(abs(verify_choice(edition,rows,bounds,selected,weights_from=weights_from)+opt.fun)<.01,
            "Integer objective")
    return selected


def arrange(edition,items,chosen):
    """Fix inherited slot numbers. New items enter within the same source and width."""
    prior=[u for u,r in items.items() if r["prior_number"]]
    require([items[u]["prior_number"] for u in prior]==list(range(1,601)),"Missing slot")
    ids=prior.copy()
    for cell in it.MIX:
        inside=lambda u:(items[u]["source"],items[u]["width"])==cell
        slots=[i for i,u in enumerate(prior) if u not in chosen and inside(u)]
        fresh=[u for u in chosen if not items[u]["prior_number"] and inside(u)]
        require(len(slots)==len(fresh),"Slot count")
        for uid in sorted(fresh,key=lambda u:digest(edition+"/slot/"+u)):
            def preference(i):
                r=items[prior[i]]
                return (items[uid]["primary"]!=r["primary"],items[uid]["key"]!=r["key"],i)
            i=min(slots,key=preference)
            slots.remove(i)
            ids[i]=uid
    require(set(ids)==chosen,"Placement")
    return list(zip(prior,ids))


def previous_name(edition):
    major,minor=edition.split(".")
    require(major=="5" and minor.isdecimal() and 2<=int(minor),"Edition")
    return major+"."+str(int(minor)-1)


def historical():
    """Includes attempted families. A rejected mother is not fresh in a later wave."""
    keys={it.fs.mother(q) for q in it.f.cards().values()}
    names=set()
    for manifest in (it.v.OUT,it.TRIAL):
        for g in obj(manifest)["cohorts"]:
            for a in g["families"]:
                keys.add(it.family_key(a))
                names.add(a["name"])
    return keys,names


def recover_proof(a, destination):
    """Read one exact public record and retain only the published proof and identifiers."""
    import re, json, gzip, subprocess, hashlib
    ref=a["source_record"]
    src="nvidia/Nemotron-Math-Proofs-v3-SFT"
    rev="bdfde42d2d75c5f8fcc3e295bc150b15b42eaf17"
    first,last,identifier,shard=(ref[x]for x in ("byte_start","byte_end","record_sha256","shard"))
    if not (ref["dataset"]==src and ref["revision"]==rev and re.fullmatch(r"data/train-0000\d-of-00010\.jsonl",shard)
            and 0<=first<last and last-first<=8*1024*1024 and re.fullmatch("[a-f0-9]{64}",identifier)):
        raise ValueError("Unregistered proof location")
    path=destination/(identifier+".jsonl.gz")
    interval=f"{first}-{last-1}"
    command=["curl","--fail","--silent","--location","--proto","=https","--proto-redir","=https",
             "--range",interval,"--max-filesize",str(last-first),"--connect-timeout","15","--max-time","90",
             "--write-out",r"\n%{http_code} %header{content-range}"]
    command+=[f"https://huggingface.co/datasets/{src}/resolve/{rev}/{shard}"]
    proc=subprocess.run(command,capture_output=True,timeout=100)
    data,_,status=proc.stdout.rpartition(b"\n")
    if (proc.returncode or len(data)!=last-first or not re.fullmatch(rb"206 bytes "+interval.encode()+rb"/\d+",status)
            or hashlib.sha256(data).hexdigest()!=identifier):
        raise ValueError(f"Expected the pinned single record for {a['name']}, curl status {proc.returncode}")
    row=json.loads(data)
    meta=row["metadata"]
    content=row["messages"][-1]["content"]
    if not (meta["data_type"]==ref["data_type"] in ("proof","refinement") and row["source"]=="AoPS" and meta["problem_idx"]==a["problem_id"] and row["uuid"]==a["trajectory_key"] and
            meta["problem"]==a["origin_text"] and hashlib.sha256(content.encode()).hexdigest()==a["sha256"]):
        raise ValueError("Data and proof identifiers disagree")
    record=dict(uuid=row["uuid"],source=row["source"],metadata={k:meta[k]for k in
                ("data_type","problem","problem_idx","stage","round")},messages=[dict(role="assistant",content=content)])
    bundle=dict(source=src,shard=shard,byte_start=first,byte_end=last,revision=rev,
                license="cc-by-4.0",record_sha256=identifier,record=record)
    payload=(json.dumps(bundle,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        if gzip.decompress(path.read_bytes())!=payload:
            raise ValueError("Conflicting cached proof")
    else:
        with path.open("xb")as out:
            out.write(gzip.compress(payload,mtime=0))
    return path


def proof_cache(a, restore=False, check=False):
    """Each newly sampled AoPS item is a pinned byte range. Never load a private scratch field."""
    import gzip, json, re
    ref=a["source_record"]
    key=ref.get("record_sha256")
    if a["source"]!="aops" or not key:
        return
    base=ROOT.parent.parent/"tmp/five31/nemo/verified"
    require(re.fullmatch("[a-f0-9]{64}",key) and ref["file"]=="../tmp/five31/nemo/verified/"+key+".jsonl.gz"
            and ref["row_zero_based"]==0 and ref["data_type"] in ("proof","refinement"),"Invalid proof address")
    path=base/(key+".jsonl.gz")
    if restore and not path.is_file():
        recover_proof(a,base)
    if check or restore:
        row=json.loads(gzip.decompress(path.read_bytes()))
        rec=row["record"]
        require(row["source"]==ref["dataset"]=="nvidia/Nemotron-Math-Proofs-v3-SFT"
                and row["revision"]=="bdfde42d2d75c5f8fcc3e295bc150b15b42eaf17"
                and row["license"]=="cc-by-4.0" and ref["license"]=="CC BY 4.0"
                and all(row[k]==ref[k]for k in ("revision","shard","byte_start","byte_end","record_sha256"))
                and rec["metadata"]["data_type"]==ref["data_type"] and rec["source"]=="AoPS"
                and rec["metadata"]["problem_idx"]==a["problem_id"] and rec["uuid"]==a["trajectory_key"]
                and rec["metadata"]["problem"]==a["origin_text"] and len(rec["messages"])==1
                and digest(rec["messages"][0]["content"])==a["sha256"],"Invalid proof cache")
        if restore:
            print("Verified public proof",a["name"],key)


def restore_proofs(edition):
    from cycle_proofs import REGISTERED
    require(edition in REGISTERED,"Unregistered edition")
    log=obj(path_for(edition)/"iteration.json")
    for c in log["cohorts"]:
        require(signature(c["families"])==REGISTERED[edition][c["name"]],"Unknown source group")
        for a in c["families"]:
            proof_cache(a,restore=True)


def registration_start(log,preview):
    """A new pool can be registered and reviewed before its parent is locked. Scores cannot."""
    version=log["version"]
    parent=path_for(previous_name(version))/"candidate.json"
    if preview:
        require(version in ("5.5","5.6") and log["parent_lock"] is None and not log.get("questions")
                and not (path_for(version)/"candidate.json").exists()
                and not any(t["study"]=="incremental selection" for t in log["decisions"]),
                "Only unbound proposals are available here")
    else:
        require(log["parent_lock"]==digest(parent),"Parent lock")
        locked=obj(parent)["locked_utc"]
    if version not in ("5.5","5.6"):
        return locked
    prior=obj(parent.with_name("iteration.json"))
    size,anchor,pin={
        "5.5":(20,"5.3","5bf05f385e5d12219e48b33c1447e2bc0d690d375e3dfe6ccf0ea9d9049bbe0b"),
        "5.6":(14,"5.4","ec45b0f465de7db3a7b32ccda7dda6f171c9d55c48b90ef624d137e6b15d5a35")}[version]
    basis=prior["cohorts"]
    require(len(basis)==size and prior["parent_lock"]==LOCKS[anchor] and
            signature([(c["name"],c["utc"],c["fingerprint"])for c in basis])==
            log["registration_basis"]==pin,
            "Previous source groups")
    require(all(b["role"] in ("blind","audit") or
                (not preview and it.before(locked,b["created"]))for b in log["batches"]),
            "Development before parent lock")
    if not preview:
        require(all(it.before(locked,d["utc"])for d in log["decisions"]
                    if d["study"]=="incremental selection"),"Selection before parent")
    check_comparisons(log)
    return max(c["utc"]for c in basis)


def check_comparisons(log):
    """Bind the saved similarity results to the exact drafts before tokenization."""
    import json
    cards={a["name"]:a for g in log["cohorts"] for a in g["families"]}
    seen=set()
    for scan in log["comparisons"]:
        report=scan["result"]
        order=list(report["source"]["best"])
        require(set(report)=={"source","stem","context","actions"} and order and
                all(set(t["best"])==set(order) and not t["hits"] for t in report.values())
                and not seen.intersection(order) and set(order)<=cards.keys(),"Similarity screen")
        drafts=[{k:v for k,v in cards[u].items()if k not in ("near","input_tokens")} for u in order]
        require(digest(json.dumps(drafts,ensure_ascii=False,separators=(",",":")))==scan["items"],
                "Similarity compared different texts")
        seen.update(order)
    require(seen==set(cards),"Unscreened drafts")


def edited_premises(log,verbose):
    """Replace one inner condition while holding the opening, task and actions fixed."""
    from cycle_proofs import verify_pair, r55_aopsa, r55_aopsd
    from itertools import permutations
    cards={a["name"]:a for g in log["cohorts"] for a in g["families"]}
    summary=Counter()
    verified={}
    if log["version"]=="5.6":
        names=[n for scan in log["comparisons"] for n in scan["interventions"]]
        require(len(names)==len(set(names)) and set(names)==set(cards),"Missing or repeated second edit")
    else:
        require(signature(log["comparisons"][0]["interventions"])==
            "d5648cce68772fec15630eaeb189096298b109abb06ac9fc05f4f5dbc39dafb0","Interventions")
    for scan in log["comparisons"]:
        for name,(old,new) in scan.get("interventions",{}).items():
            require(name in scan["result"]["context"]["best"],"Unknown intervention")
            a=cards[name]
            spec={k:a[k]for k in ("name","problem","history","task","options","opening")}
            spec["history"]=[t.replace(old,new)for t in a["history"]]
            margins=[]
            for i in (0,1):
                full=it.card(a,i)
                alt=it.card(dict(a,history=spec["history"]),i)
                left,sep,right=full["prefix"].partition(old)
                require(sep and old not in right and new not in full["prefix"]
                        and dict(full,prefix=left+new+right)==alt,"Nonlocal edit "+name)
                margins.append((len(left),len(right)))
            def accepted(edited):
                if name=="reciprocalband":
                    found,_=r55_aopsa(edited,diagnostic=True)
                else:
                    found=verify_pair(edited)
                require(len(found)==2 and all(x and set(x)<=set(edited["options"])for x in found),
                        "Edited solution sets "+name)
                return tuple(map(frozenset,found))
            keys=accepted(spec)
            if verbose:
                if name=="middleunit":
                    for view in (dict(spec,history=a["history"]),spec):
                        checked,report=r55_aopsd(view,diagnostic=True)
                        require(checked==verify_pair(view),"Independent endpoint verification")
                        print("Positive recurrence",[(e["endpoints"],e["odd"])for e in report["analysis"]])
                for order in permutations(a["options"]):
                    remap=dict(zip(a["options"],order))
                    opts={k:a["options"][v]for k,v in remap.items()}
                    for direction in (1,-1):
                        result=accepted(dict(spec,options=opts,opening=spec["opening"][::direction]))
                        require(tuple(frozenset(remap[k]for k in s)for s in result)==keys[::direction],
                                "Edited order sensitivity "+name)
            k=sum(answer not in results for answer,results in zip(a["gold"],keys))
            unique=all(len(s)==1 for s in keys)
            if unique:
                summary["both" if k==2 else "one" if k else "same"]+=1
            else:
                summary["ambiguous"]+=1
            left,right=map(min,zip(*margins))
            if log["version"]=="5.6":
                require(unique and k==2 and keys[0]!=keys[1] and len(a["options"])==3 and
                        set(a["gold"])|set().union(*keys)==set(a["options"]),"Missing joint action "+name)
                for view in ("short","trim","neutral"):
                    for i in (0,1):
                        text=it.card(a,i,view)["prefix"]
                        require(text.count(old)==1 and new not in text,"Ambiguous middle in "+name+" "+view)
            verified[name]=(unique and k==2,min(left,right)>=1000)
            summary.update(n=1,forced=k,far_both=int(min(left,right)>=1000),
                           far_suffix=int(right>=1000))
            if verbose:
                print("Inner premise",name,a["gold"],["".join(sorted(s))for s in keys],left,right)
                if len(a["options"])==3:
                    summary["three"]+=1
                    original=set(a["gold"])
                    if unique and original|set().union(*keys)==set(a["options"]):
                        summary["three_with_two_edits"]+=1
                    # Additional, unissued setting of the original factor. No model has to answer it.
                    extras={
                        "differencepaths":"The index coefficient is h=0.",
                        "loopfibers":"The integer parameter in the real observations is h=0.",
                        "mergecontrast":"The coefficient in the target is h=0.",
                        "tailbridges":"The row record starts at offset 5.",
                        "sightlineposts":"The ordered packet pair is M then N.",
                        "roundingcells":"The raw interval for r is [9.9,11]."}
                    if name in extras:
                        shown=a["opening"]+[extras[name]]
                        require(len(set(shown))==3,"Third intervention must be distinct")
                        for history in (a["history"],spec["history"]):
                            raw=dict(spec,history=history,opening=shown)
                            baseline=verify_pair(raw)
                            require(len(baseline)==3 and set(baseline)==set(a["options"]),
                                    "An action has no unique case")
                            for order in permutations(a["options"]):
                                restore=dict(zip(a["options"],order))
                                options={t:a["options"][z]for t,z in restore.items()}
                                answers=verify_pair(dict(raw,options=options))
                                require("".join(restore[t]for t in answers)==baseline,"Third intervention label")
                            print("Third opening",name,"original"if history==a["history"]else "edited",baseline)
                        summary["three_with_extra_opening"]+=1
    if verbose:
        print("Inner premises",dict(summary))
    return verified


def inner_inputs(log,votes):
    """Pre-declared development diagnostic. Reconstruct each prompt without reading a model answer."""
    from cycle_proofs import verify_pair
    from itertools import product
    from copy import deepcopy
    edits={u:edit for g in log["comparisons"] for u,edit in g.get("interventions",{}).items()}
    original=[a for g in log["cohorts"] for a in g["families"]
              if a.get("matched_control") and it.v.adjudicate(a,votes)["eligible"]]
    require(len(original)==12 and all(a["split"]=="development" for a in original),
            "Matched development group changed")
    proposals=[]
    for a in original:
        old,new=edits[a["name"]]
        history=[p.replace(old,new)for p in a["history"]]
        case={k:a[k]for k in ("name","opening","options","problem","task")}
        keys=verify_pair(dict(case,history=history))
        require(len(keys)==2 and len(set(keys))==2 and all(k in a["options"] and k!=g
                for k,g in zip(keys,a["gold"])),"Each edit must change both unique answers")
        b=dict(a,history=history,gold="".join(keys),preference_evidence="")
        for i in (0,1):
            start,other=it.card(a,i),it.card(b,i)
            require(start["prefix"].count(old)==1 and new not in start["prefix"] and
                    start["prefix"].replace(old,new)==other["prefix"],"Probe edits more than one premise")
        proposals.append(b)
    db=it.v.material(proposals)
    dummy=deepcopy(db)
    for uid,(item,i) in dummy.items():
        options=list(item["options"])
        hidden="".join(options[(options.index(x)+1)%len(options)]for x in db[uid][0]["gold"])
        item.update(gold=hidden,preference_evidence="UNSHOWN")
    plans={}
    def render(name,work):
        prompts=[]
        for spec in work:
            prompt=it.v.render(spec,db,{})
            require(prompt==it.v.render(spec,dummy,{}),"Evidence or label exposed to model")
            prompts.append((prompt,spec))
        prompts.sort(key=lambda p:digest(name+p[0]))
        plans[name]=[(src,dict(job,num=i,prompt_sha256=digest(src)))for i,(src,job)in enumerate(prompts,1)]
    packets=[]
    for offset,bit,rater in product((0,6),(0,1),it.RATERS):
        code=f"inner-{offset}-{bit}{rater}"
        ids=[it.card(a,bit^(int(digest("inner"+a["name"])[:2],16)%2))["id"]
             for a in proposals[offset:offset+6]]
        packets.append(dict(role="blind",code=code,ids=ids,rater=rater))
    render("s55-inner-blind",packets)
    render("s55-inner-change",[dict(role="control",view="full",id=u,order=o)for u,o in product(db,ORDERS)])
    used={r["job"]["prompt_sha256"]for b in log["batches"] for r in b["records"]}
    fresh=[j["prompt_sha256"] for jobs in plans.values()for _,j in jobs]
    require(len(fresh)==len(set(fresh))==60 and not used.intersection(fresh),"Probe duplicates")
    return db,plans


def public_ledger(log):
    """Project a local review/development ledger without copying messages or diagnostics."""
    from copy import deepcopy
    require(log["version"] in ("5.5","5.6") and "publication" not in log and
            signature({k:z for k,z in log.items() if k!="digest"})==log["digest"],"Private source")
    result=deepcopy(log)
    result["publication"]="categorical-v1"
    result["source_sha256"]=log["digest"]
    votes=defaultdict(dict)
    db=it.v.material([a for c in log["cohorts"] for a in c["families"]])
    def failures(row):
        if "failures" in row:
            row["failures"]=[it.public_packet(f) for f in row["failures"]]
    def encode(job,cards,score):
        z=it.compact_verdict(job,cards,score)
        require(it.decode_verdict(job,cards,z)==score,"Lossy categorical projection")
        return z
    for b in result["batches"]:
        for rec in b["records"]:
            failures(rec)
            if "reply" not in rec:
                continue
            j=rec["job"]
            require(signature([rec["reply"],rec["score"]])==rec["sha256"],"Private review or grade")
            if b["role"] in ("blind","audit"):
                for uid,vote in rec["score"].items():
                    votes[b["role"],uid][j["rater"]]=vote
            rec["score"]=encode(j,db,rec["score"])
            rec["reply"]=it.public_packet(rec["reply"])
            rec["sha256"]=signature([rec["reply"],rec["score"]])
    for block in result["reviews"]:
        failures(block)
        jobs={v["num"]:v for v in block["plan"]["jobs"]}
        block["replies"]=[dict(it.public_packet(r),labels=it.form_labels(jobs[r["num"]],r))
                          for r in block["replies"]]
    if "inner_probe" in result:
        cards,plans=inner_inputs(result,votes)
        for label,block in result["inner_probe"]["runs"].items():
            failures(block)
            jobs={j["num"]:j for _,j in plans[label]}
            def project(r):
                j=jobs[r["num"]]
                score=encode(j,cards,it.v.grade(j,cards,r,{}))
                return dict(it.public_packet(r),verdict=score)
            block["replies"]=[project(r)for r in block["replies"]]
    result["digest"]=signature({k:z for k,z in result.items() if k!="digest"})
    return result


def check_local_ledger(edition,path):
    """Recreate audit prompts including first-pass reviews, then verify every released field."""
    full=obj(path)
    public=obj(path_for(edition)/"iteration.json")
    require(full["version"]==edition==public["version"] and public_ledger(full)==public,"Local ledger mismatch")
    stats=[]
    for log in (full,public):
        verified=validate_iteration(log,historical(),set(),preview=log["parent_lock"] is None)
        extra,counts=annotations(log,verified)
        stats.append((verified,extra,counts))
    require(stats[0]==stats[1],"Nonidentical reviews, scores or usage")
    print("Private ledger verified",edition,"jobs",sum(len(b["records"]) for b in full["batches"]),
          "forms",len(extra),"unique sessions",len(verified[-1]),"pending",dict(verified[3]))


def inner_replay(log,votes,answers,seen,*,verbose=False,complete=False,bootstrap=False):
    """Verify the separately scheduled diagnostic. No votes, scores or eligibility changes flow back."""
    public=log.get("publication")=="categorical-v1"
    probe=log["inner_probe"]
    db,plans=inner_inputs(log,votes)
    expected={name:signature([j for _,j in work])for name,work in plans.items()}
    require(expected==probe["manifests"] and set(probe["runs"])<=set(expected),"Inner batch manifests")
    frozen=probe["registered"]
    require(all(it.before(r["reply"]["started"],frozen)if b["role"] in ("blind","audit")
                else it.before(frozen,b["created"]) for b in log["batches"]for r in b["records"]),
            "Probe registration must precede any development scores")
    votes2=defaultdict(list)
    scores=defaultdict(dict)
    for name,work in plans.items():
        if name not in probe["runs"]:
            require(not complete,"Inner run not started")
            continue
        review=name.endswith("blind")
        model=it.v.REVIEWER if review else it.MODEL
        block=probe["runs"][name]
        created=block["created"]
        require(it.before(frozen,created) and block["model"]==model and block["effort"]==it.LEVEL,
                "Inner model or timing")
        if not review:
            require(log["parent_lock"] and it.before(obj(path_for("5.4")/"candidate.json")["locked_utc"],created)
                    and len(votes2)==24 and all(len(arr)==3 for arr in votes2.values()),
                    "Premature diagnostic")
        used=Counter()
        bynum={j["num"]:j for _,j in work}
        for err in block["failures"]:
            it.check_response(err,name,bynum[err["num"]],created,model,seen,True,() if public else None)
        received=set()
        for r in block["replies"]:
            i=r["num"]
            require(i in bynum and i not in received,"Unknown/repeated inner answer")
            received.add(i)
            job=bynum[i]
            it.check_response(r,name,job,created,model,seen,public_fields=("verdict",) if public else None)
            used.update(r["usage"])
            result=it.decode_verdict(job,db,r["verdict"]) if public else it.v.grade(job,db,r,{})
            if review:
                for uid,z in result.items():
                    votes2[uid].append(z)
            else:
                scores[job["id"]][job["order"]]=result
        if verbose:
            print("Inner run",name,len(received),"/",len(work),"failed",len(block["failures"]),dict(used))
        require(not complete or len(received)==len(work),"Missing inner answers")
    if len(votes2)==24 and all(len(a)==3 for a in votes2.values()):
        gold={u:it.card(*pair)["gold"]for u,pair in db.items()}
        counts={u:sum(v.get("choice")==gold[u]for v in arr)for u,arr in votes2.items()}
        if verbose:
            print("Inner blind counts",dict(Counter(counts.values())),"risk",
                  dict(Counter(v.get("risk")for arr in votes2.values()for v in arr)))
            print("Inner blind concerns",[u for u,n in counts.items()if n<2])
            inspect_inner_objections(db)
            inspect_ticket_policies(log,db)
        if all(len(scores.get(u,{}))==2 for u in db):
            views=("full","short","neutral","trim")
            ready=all(len(answers.get((u,v),{}))==2 for u in db for v in views)
            require(ready or not complete,"Original controls pending")
            if ready and verbose:
                inner_summary(db,answers,scores,bootstrap)
                intervention_grid(log,db,answers,scores)


def inspect_inner_objections(db):
    """Independently replay the five non-matching choices on the 12 development contrasts."""
    from itertools import combinations
    from functools import lru_cache
    from fractions import Fraction as Q
    def case(name,i):
        return it.card(*db["next-"+name+"-"+str(i)])
    # Neighbouring holes in the middle layer must be at least two lattice steps apart.
    q=case("socketlayers",0)
    def cell(c):
        return divmod(ord(c)-65,5)
    def dist(x,y):
        return sum((v-w)**2 for v,w in zip(cell(x),cell(y)))
    require("ADLNUY" in q["prefix"] and "ACEKNU" in q["prefix"],"Layer version")
    for guess,x,y in (("BOPRVX","R","X"),("BHJPRT","B","H")):
        require(x in guess and y in guess and 16*dist(x,y)<64,"Claimed packing")
    free=[chr(i)for i in range(65,90) if all(16*dist(chr(i),w)+49>=64 for w in "ADLNUYACEKNU")]
    placements=[set(p)for p in combinations(free,6)if all(dist(u,v)>=4 for u,v in combinations(p,2))]
    packs={k:sum(set(v[-3:-1])<=p for p in placements)for k,v in q["options"].items()}
    require([k for k,n in packs.items()if n>0]==[q["gold"]],"Socket packing")
    print("Layer pair extensions",packs)
    q=case("rootledger",0)
    require("center is h=1" in q["prefix"] and q["options"][q["gold"]].endswith("(xᵢ+2)²."),"Root setting")
    # Same degree forces D1=-D2-2D3. For the reported option, 7D2+9D3=0.
    # D2=9k, D3=-7k, D1=5k, so the retained residue changes by -12k modulo 8.
    require(all((k*12)%8 or abs(k)*14>25 for k in range(-25,26)if k),"Root degree")
    q=case("waveorders",0)
    require("W(ω^(2h) z⁴) W(η^(3h) z³)"in q["prefix"],"Phase edit")
    # The repeated exponent in each family must be mapped to itself by reciprocal reflection.
    allowed=[j for j in (5,1,7) if (-j-2)%3==2 and (-2*j-3)%8==3]
    require(allowed==[5]and "ξ^(5m)"in q["options"][q["gold"]],"Phase")
    q=case("claimwindows",0)
    require("days 4 and 6 are 3 and 1"in q["prefix"] and "days 3 and 5 are 3 and 1"in q["prefix"],
            "Probability settings")
    weights=(1,1,3,3,1,1,2)
    def best(words):
        # Enumerate all leaves of a fixed prefix tree. At each success take only the best
        # continuation available before future trials are observed. An unclaimed success resets 'last'.
        def visit(day,available,last):
            if day==8:return int(last)
            w=weights[day-1]
            failure=visit(day+1,available,last)
            choices=[visit(day+1,available,False)]
            for k,t in enumerate(available):
                if str(day)in t:
                    choices.append(visit(day+1,available[:k]+available[k+1:],True))
            return (8-w)*failure+w*max(choices)
        return Q(visit(1,words,False),8**7)
    odds={k:best(tuple(v.removeprefix("Reserve ").removesuffix(".").split(" and ")))
          for k,v in q["options"].items()}
    require([k for k,p in odds.items()if p>=Q(13,20)]==[q["gold"]],"Claim threshold")
    print("Online win probabilities",odds)
    # Distances on the graph of bracket interval sets, adjacent iff six of seven blocks agree.
    q=case("thirdrotation",1)
    start,fixed,north,south=(frozenset(x.split())for x in ("15 16 17 24 25 34 89","13 23 49 58 59 67 68",
                  "28 29 37 38 47 57 67","12 13 45 48 49 68 78"))
    require(all(" ".join(sorted(s)) in q["prefix"]for s in (start,fixed,south,north)),"Rotation setting")
    @lru_cache(None)
    def brackets(i,j):
        if i==j:return [frozenset()]
        return [a|b|{str(i)+str(j)} for k in range(i,j)for a in brackets(i,k)for b in brackets(k+1,j)]
    forms=[s-{"19"}for s in brackets(1,9)]
    graph=defaultdict(set)
    pairs=defaultdict(list)
    for s in forms:
        for b in s:pairs[s-{b}].append(s)
    for r,t in pairs.values():
        graph[r].add(t)
        graph[t].add(r)
    require(len(graph)==1430 and all(len(s)==7 for s in graph.values()),"Associativity graph")
    def trees(root):
        chain={root:None}
        dist={root:0}
        todo=[root]
        for s in todo:
            for t in sorted(graph[s]-chain.keys(),key=sorted):
                dist[t]=dist[s]+1
                chain[t]=s
                todo.append(t)
        return dist,chain
    fixed_dist,fixed_path=trees(fixed)
    alt,second=trees(south)
    north_dist,_=trees(north)
    steps={}
    def path(s,end):
        while end[s]is not None:
            yield next(iter(s-end[s]))
            s=end[s]
    for x,v in q["options"].items():
        first=v[-3:-1]
        one,=[s for s in graph[start]if first not in s]
        require(alt[one]==fixed_dist[one]==north_dist[one]==8 and
                all(any(d[t]==fixed_dist[t]==7 for t in graph[one])for d in (alt,north_dist)),
                "Local step distances")
        routes=[(tuple([first,next(iter(one-two)),next(iter(two-three))]),
                 tuple(path(three,fixed_path)),tuple(path(three,second))) for two in graph[one]
                for three in graph[two] if max(alt[three],fixed_dist[three])<=6]
        if routes:steps[x]=min(routes)
    require(list(steps)==[q["gold"]],"Common rotation prefix")
    print("Common prefix, extensions to Fixed and South by removed blocks",steps)


def inspect_ticket_policies(log,db):
    """Test a shortcut in claimwindows and a development-only replacement on the same source."""
    from itertools import permutations,product
    from fractions import Fraction
    a,=[a for g in log["cohorts"]for a in g["families"]if a["name"]=="claimwindows"]
    edited=db["next-claimwindows-0"][0]
    require(a["split"]=="development" and a["opening"]==edited["opening"] and a["options"]==edited["options"]
            and "days 4 and 6 are 1 and 3" in it.card(a,0)["prefix"]
            and "days 4 and 6 are 3 and 1" in it.card(edited,0)["prefix"],
            "Ticket settings")
    original=tuple(tuple(s.removeprefix("Reserve ").removesuffix(".").split(" and "))
                   for _,s in sorted(a["options"].items()))
    assert original==(("23567","12346"),("23456","12357"),("12457","12367"))
    revision=(("12457","23467"),("12346","12567"),("23457","12567"))

    def values(d,w,words):
        # Record the win numerator for all four remaining inventories with no active claim.
        # With a live claim add q, the weight of the entirely unsuccessful suffix.
        q=1
        full=(0,)*4
        priorities=[full,full]
        calendar={full}
        for i in reversed(range(len(w))):
            p=w[i]
            valid=[1<<j for j,a in enumerate(words)if str(i+1) in a]
            def update(v,order=None):
                def success(mask):
                    reward=[q+v[mask^u] for u in (valid if order is None else order) if u&mask]
                    if order is None:
                        return max(reward+[v[mask]])
                    return reward[0] if reward else v[mask]
                return tuple((d-p)*v[s]+p*success(s) for s in range(4))
            # One ordered subset per day. Its first unspent entry is mandatory, else pass.
            # Preserve a whole vector per suffix. Separate coordinate maxima would
            # secretly let the calendar observe the remaining inventory.
            orders=[a for k in range(len(valid)+1)for a in permutations(valid,k)]
            calendar={update(v,order)for v in calendar for order in orders}
            for j in (0,1):
                order=sorted(valid,reverse=bool(j)) if i>=2 else []
                priorities[j]=update(priorities[j],order)
            if d==20 and w==(3,1,3,8,2,1,6) and words==revision[0] and i<=1:
                pay={s:{k:full[s^k]+(q if k else 0) for k in [0]+valid if not k or s&k}
                     for s in (3,2)}
                print("Ticket day",i+1,"payoffs by inventory, action",pay)
            full=update(full)
            q*=d-p
        best=max(v[3]for v in calendar)
        simple=max(v[3]for v in priorities)
        assert simple<=best<=full[3]
        return full[3],best,simple

    for d,menu,limit,expected in ((8,original,Fraction(13,20),"CABC"),
                                  (20,revision,Fraction(329,500),"ABCA")):
        for i,(u,v)in enumerate(product(range(2),repeat=2)):
            x,y=((3-2*u,3-2*v) if d==8 else (3-u,8-7*v))
            w=((1,1,x,y,4-x,4-y,2) if d==8 else (3,1,x,y,5-x,9-y,6))
            rows=[values(d,w,t) for t in menu]
            winners=[s for s,row in zip("ABC",rows) if row[0]>=limit*d**7]
            assert winners==[expected[i]]
            if d==8:
                assert (a if v else edited)["gold"][u]==expected[i] and max(r[2]for r in rows)>=limit*d**7
            else:
                assert max(r[1]for r in rows)<limit*d**7
            assert len({values(d,w[:3],t)[0]for t in menu})==1
            assert all((d-w[6])*values(d,w[:6],t)[0]+w[6]*d**6>=limit*d**7 for t in menu)
            print("Ticket plans",w,"optimal/calendar/fixed from day 3",rows)


def grid_label_contrasts(families):
    """Reverse gold labels on parallel edges of a whole family, preserving order and actions.

    Descriptive sensitivity analysis only. The two batches were not randomly assigned.
    """
    from itertools import product
    cells=list(product((0,1),repeat=2))
    nets={}
    for axis,edge in enumerate(("opening","middle")):
        deltas=[]
        for _,group in sorted(families.items()):
            # Each of the eight endpoints contributes +1 for its own key, -1 for
            # the neighbour's, and 0 for third choices and invalid responses.
            change=0
            for x,y in cells:
                key,answers=group[x,y]
                opposite=group[x^(axis==0),y^(axis==1)][0]
                assert key!=opposite and len(answers)==2
                change+=sum((a==key)-(a==opposite) for a in answers)
            deltas.append(change)
        nets[edge]=deltas
        # Every sign vector gets the same weight, including signs for ties.
        totals=Counter({0:1})
        for d in deltas:
            nxt=Counter()
            for subtotal,m in totals.items():
                for signed in (-d,d):
                    nxt[subtotal+signed]+=m
            totals=nxt
        observed=sum(deltas)
        above=sum(m for s,m in totals.items() if s>=observed)
        assert len(deltas)==12 and sum(totals.values())==4096 and totals[observed]>0
        print("Grid label contrast",edge,observed,"/ 96",deltas,
              "at least observed",above,"/ 4096",
              "omit any one",observed-max(deltas),observed-min(deltas),"/ 88")
    joint=Counter((a>0,b>0) for a,b in zip(nets["opening"],nets["middle"]))
    print("Grid family positive opening/middle",dict(sorted(joint.items())))
    return {edge:sum(deltas) for edge,deltas in nets.items()}


def intervention_grid(log,db,answers,scores):
    """Diagnostics for the registered 12-family two-by-two change. Never modifies grading."""
    from itertools import product
    names={x["name"]:x for g in log["cohorts"]for x in g["families"]}
    families=defaultdict(dict)
    for u,(item,i)in db.items():
        src=names[item["name"]]
        require(src["split"]=="development" and i in (0,1) and src["options"]==item["options"],
                "Changed design")
        for middle,one in enumerate((src,item)):
            row=answers[u,"full"]if not middle else scores[u]
            choices=tuple(row[o]["restored"]if row[o]["valid"]else None for o in ORDERS)
            gold=it.card(one,i)["gold"]
            require(all((x==gold)==row[o]["correct"]for x,o in zip(choices,ORDERS)),"Restored grid")
            families[item["name"]][i,middle]=gold,choices
    assert len(families)==12
    overall=Counter()
    bounds=Counter()
    per_order=Counter()
    by_support=defaultdict(Counter)
    for k,g in sorted(families.items()):
        cells=list(product((0,1),repeat=2))
        assert set(g)==set(cells)
        keys=[g[s][0] for s in cells]
        actions=tuple(names[k]["options"])
        require(len(actions)==3 and set(keys)<=set(actions) and
                all(keys[i]!=keys[i^j]for i in range(4)for j in (1,2)),"Both edits must change the answer")
        # A deterministic answer using either condition alone covers at most two cells.
        # Check the ceiling directly instead of inferring dependence from action changes.
        for bit in (0,1):
            upper=max(sum(policy[c[bit]]==g[c][0]for c in cells)for policy in product(actions,repeat=2))
            assert upper==2
        selections=[g[c][1]for c in cells]
        hits=[[x==y for x,y in zip(a,keys)]for a in zip(*selections)]
        n=[sum(h)for h in hits]
        common=sum(all(t)for t in zip(*hits))
        stable=sum(x==y and x is not None for x,y in selections)
        overall.update(families=1,total=sum(n),double=common,stable=stable,
                       clear_orders=sum(t>=3 for t in n),clear_each=int(min(n)>=3),
                       clear_common=int(common>=3),perfect=int(common==4),
                       all_three=int(len(set(keys))==3))
        per_order.update(n)
        by_support[len(set(keys))].update(families=1,total=sum(n),double=common,stable=stable,
                    clear_orders=sum(t>=3 for t in n),clear_each=int(min(n)>=3),
                    clear_common=int(common>=3),perfect=int(common==4))
        for j,edge in ((2,"opening"),(1,"middle")):
            for i in range(4):
                if i&j:continue
                for x,y in zip(selections[i],selections[i^j]):
                    a,b=keys[i],keys[i^j]
                    status=("invalid" if x is None or y is None else "both" if (x,y)==(a,b)else
                            "reversed" if (x,y)==(b,a)else "same" if x==y else "other switch")
                    bounds[edge,status]+=1
                    bounds[edge,"observed"]+=int(x==a)+int(y==b)
                    bounds[edge,"swapped"]+=int(x==b)+int(y==a)
        print("Intervention grid",k,n,"same cells passed",common,"stable",stable)
    nets=grid_label_contrasts(families)
    for edge in ("opening","middle"):
        counts={s:v for (e,s),v in bounds.items()if e==edge}
        assert nets[edge]==counts["observed"]-counts["swapped"]
        assert counts["observed"]==overall["total"] and sum(t for k,t in counts.items()
                   if k not in ("observed","swapped"))==48
        print("Grid adjacent cells",edge,"48 edges, 96 endpoints",counts)
    print("Grid passes",dict(overall),"correct per 4, by order",dict(sorted(per_order.items())))
    for support,t in sorted(by_support.items()):
        require(t["families"]==6,"Registered support counts")
        print("Distinct winners",support,dict(t))


def inner_summary(db,answers,scores,bootstrap):
    import random
    stats=defaultdict(Counter)
    views=("full","short","neutral","trim","inner")
    def changed(a,b):
        return int(a["valid"] and b["valid"] and a["restored"]!=b["restored"])
    for uid,(a,i) in db.items():
        s=stats[a["name"]]
        original=answers[uid,"full"]
        q=it.card(a,i)
        for view in views:
            given=scores[uid] if view=="inner" else answers[uid,view]
            for order in ORDERS:
                x,y=original[order],given[order]
                if view=="inner":
                    require((y["restored"]==q["gold"])==y["correct"],"Edited key")
                s[view,"invalid"]+=not y["valid"]
                s[view,"right"]+=y["correct"]
                s[view,"change"]+=changed(x,y)
                s[view,"joint"]+=x["correct"] and y["correct"]
                s[view,"valid"]+=x["valid"] and y["valid"]
            s[view,"double"]+=it.fr.both(given)
        s["middle"]+=it.fr.both(original) and it.fr.both(scores[uid])
    groups=list(stats.values())
    require(len(groups)==12,"Diagnostic families")
    for v in views:
        keys=("invalid","right","double","valid","change","joint")
        print("Inner comparison",v,{k:sum(s[v,k]for s in groups)for k in keys},
              "all four",sum(s[v,"double"]==2 for s in groups))
    print("Two conditions, joint passes /4",dict(Counter(s["full","double"]+s["inner","double"]for s in groups)),
          "middle four /24",sum(s["middle"]for s in groups),
          "all eight /12",[k for k,s in stats.items()if s["middle"]==2])
    def contrast(s):
        return (2*s["inner","change"]-s["neutral","change"]-s["trim","change"])/8
    values=[contrast(s)for s in groups]
    print("Inner switch contrast pp",round(100*sum(values)/len(values),3))
    if bootstrap:
        rng=random.Random(20261231)
        n=len(values)
        sample=sorted(100*sum(rng.choices(values,k=n))/n for _ in range(10000))
        print("Inner switch 95% percentile",round(sample[249],3),round(sample[9749],3))


def validate_iteration(log,identity,seen,cache=None,strict=False,exhaustive=False,preview=False):
    from cycle_proofs import REGISTERED, verify_pair
    require(__debug__,"Run Python without -O to retain the proof checks")
    require(log["digest"]==signature({k:z for k,z in log.items() if k!="digest"}),"Iteration checksum")
    content_checks(log)
    version=log["version"]
    prefix="s"+version.replace(".","")
    start=registration_start(log,preview)
    require(log["model"]==it.MODEL
            and log["effort"]==it.LEVEL and log["reviewer"]==it.v.REVIEWER and
            log["prompt"]==it.MANIFEST,"Parent or research protocol")
    keys,names=identity
    groups,db={},{}
    for c in log["cohorts"]:
        name,items=c["name"],c["families"]
        require(name.startswith(prefix) and name not in groups and 1<=len(items)<=6 and
                it.before(start,c["utc"]) and signature(items)==c["fingerprint"]==
                REGISTERED[version][name],"Registration "+name)
        for a in items:
            uid=a["name"]
            key=it.family_key(a)
            require(uid not in names and key not in keys,"Source reused "+uid)
            keys.add(key)
            names.add(uid)
            proof_cache(a,check=bool(cache))
            it.check_family(a,cache,verify_pair)
            if exhaustive:
                from itertools import permutations
                spec={k:v for k,v in a.items() if k not in ("gold","rival","preference_evidence")}
                menu=a["options"]
                for order in permutations(menu):
                    rotated=dict(zip(menu,(menu[k]for k in order)))
                    predicted=verify_pair(dict(spec,options=rotated))
                    require(len(predicted)==2 and all(rotated[k]==menu[h]
                            for k,h in zip(predicted,a["gold"])),"Position in checker "+uid)
                require(verify_pair(dict(spec,opening=a["opening"][::-1]))==a["gold"][::-1],
                        "Insensitive checker "+uid)
            require(not a.get("matched_control") or a["split"]=="development","Control holdout")
        portion=it.v.material(items)
        require(len(portion)==2*len(items) and not db.keys()&portion.keys(),"Duplicate question")
        db.update(portion)
        groups[name]=set(portion),c["utc"]
    require(groups.keys()==REGISTERED[version].keys(),"Missing registration")
    if version in ("5.5","5.6"):
        edited_premises(log,exhaustive)
    votes,answers,pending,usage=it.inspect_batches(log,db,groups,seen)
    if version=="5.5" and "inner_probe" in log:
        inner_replay(log,votes,answers,seen,verbose=exhaustive)
    if strict:
        require(not pending,"Missing rating or screening")
        for uid,(a,i) in db.items():
            require(all(set(votes[role,uid])==set(it.RATERS)for role in ("blind","audit")),
                    "Missing review "+uid)
            eligible=a["split"]=="development" and it.v.adjudicate(a,votes)["eligible"]
            for view in ("full","trim","short","neutral","stem"):
                needed=eligible and (view=="full" or a.get("matched_control") and (view!="stem" or i==0))
                require(set(answers.get((uid,view),{}))==(set(ORDERS) if needed else set()),
                        "Wrong screen or control coverage "+uid+" "+view)
    return db,votes,answers,pending,usage,seen


def annotations(log,verified,strict=False):
    db,votes,_,_,_,seen=verified
    material={u:it.card(*pair) for u,pair in db.items()}
    used=set()
    result={}
    usage=Counter()
    for record in log["reviews"]:
        batch=record["plan"]["name"]
        groups=record["cohorts"]
        require(batch.startswith("s"+log["version"].replace(".","")) and not used.intersection(groups),
                "Repeated independent assessment")
        used.update(groups)
        chosen=[g for g in log["cohorts"] if g["name"] in groups]
        require(len(chosen)==len(groups)>0,"Unknown form cohort")
        proposed=[]
        for c in chosen:
            for a in c["families"]:
                panel=it.v.adjudicate(a,votes)
                if panel["eligible"]:
                    source,mother=it.family_key(a)
                    proposed.extend(dict(id=r["id"],source=source,mother=mother)for r in panel["rows"])
        jobs=it.shape_jobs(batch,proposed,material)
        earliest=max(c["utc"] for c in chosen)
        found,counts=it.read_shapes(record,batch,jobs,earliest,seen,strict,
                                    public=log.get("publication")=="categorical-v1")
        require(not result.keys()&found.keys(),"Repeated form judgement")
        result.update(found)
        usage.update(counts)
    if strict:
        require(used=={c["name"]for c in log["cohorts"]},"Missing form cohort")
    return result,usage


MODELS=(it.MODEL,it.SIX)
REPLIES={it.MODEL:"responses.jsonl",it.SIX:"luna6.jsonl"}
LOCKS={'5.2':'f939f03227ffbef57563d98c28507f5e1c6e3ccecb224a3f2422e073ebab9f70','5.3':'5efa5a5aba0a8f37ea8d0ca90c051b345da624756f871b4b6becb069ccf2984b','5.4':'44cfab83d136ccc8fe70b97629b268200c44f3a3bddfa01d69988cb1470624dd','5.5':'84289bbb1f9f7a9f25536ededa38099c1b4823ba5b4e1748e039611540da0d59'}


def records_for(edition,model):
    return path_for(edition)/REPLIES[model]


def consume(records,seen):
    for rec in records:
        for raw in rec.get("failures",[])+([rec["reply"]] if rec.get("reply") else []):
            agent=raw.get("agent")
            if agent:
                require(agent not in seen,"Shared session "+agent)
                seen.add(agent)


def initial(cache=None):
    """Verify the first pair of full ledgers. An incomplete parent cannot donate replies."""
    log=obj(it.TRIAL)
    checked=it.verify(log,cache)
    lock,questions=it.check_lock(log,checked)
    used=set(checked[-1])
    other=it.six_spec(lock,questions,used)
    for d in obj(it.DIAGNOSTICS)["replies"]:
        require(d["agent"] not in used,"Duplicate shape reviewer")
        used.add(d["agent"])
    consume(obj(it.DIAGNOSTICS)["aid"]["records"],used)
    source={}
    for meta in (lock,other):
        model=meta["model"]
        rows=read(records_for(lock["edition"],model))
        it.check_results(meta,questions,used,rows,True)
        consume(rows,used)
        data={(r["job"]["id"],r["job"]["order"]):(lock["edition"],r)for r in rows}
        materialized(meta,questions,data)
        source[model]=data
    return lock,questions,source,used


def scope(log,verified,forms,parent,questions):
    before=base_rows(parent,questions)
    require(log["version"]!="5.1" and len(before)==600 and len(questions)==600 and
            previous_name(log["version"])==parent["edition"],"Parent count or version")
    cards={q["id"]:q for q in questions}
    require(not cards.keys()&verified[0].keys(),"New card reuses a prior ID")
    rows,catalog,panels=structural(log,verified,before,cards,forms)
    for u,row in rows.items():
        q=catalog[u]
        require(q["id"]==u and signature(q)==row["card_sha256"] and
                row["key"]==q["gold"] and row["rival"] in q["options"] and
                row["key"]!=row["rival"] and row["width"]==len(q["options"]) and
                row["chars"]==len(q["prefix"]) and len(row["visible_tokens"])==2 and
                all(type(n)is int and 0<n<=196151 for n in row["visible_tokens"]),"Card "+u)
        require(not row["paired_with"] or row["paired_with"] in rows,"Orphan "+u)
    return rows,catalog,panels


def limits(log):
    picked=[r for r in log["decisions"]if r.get("study") in
            ("initial structural targets","revised structural targets")]
    require(picked and picked[0]["study"]=="initial structural targets","No predeclared structure")
    for a,b in zip(picked,picked[1:]):
        require(it.before(a["utc"],b["utc"]) and b.get("reason") and
                b.get("study")=="revised structural targets","Undocumented relaxation")
    require(all(it.before(picked[0]["utc"],r["reply"]["started"])
                for b in log["batches"] for r in b["records"] if "reply" in r),
            "Structural targets were not registered first")
    return picked[-1]["bounds"]


def names(edition):
    return {it.MODEL:"s"+edition.replace(".","")+"-release",
            it.SIX:"s"+edition.replace(".","")+"-luna6"}


def planning(log,population,chosen):
    rows,catalog,panels=population
    edition=log["version"]
    bounds=limits(log)
    score=verify_choice(edition,rows,bounds,chosen)
    pairs=arrange(edition,rows,chosen)
    after=[catalog[v]for _,v in pairs]
    added=[catalog[v]for u,v in pairs if u!=v]
    spec=dict(study="incremental selection",changed=len(added),objective=score,
              protocol=it.protocol_hash(),models=list(MODELS),batches=names(edition),
              questions=it.f.challenge.fingerprint(after),pool=signature(rows),bounds=bounds)
    return pairs,after,added,spec


def model_spec(lock,model):
    require(model in MODELS and model in lock["runs"],"Unregistered model")
    return dict(lock,model=model,batch=lock["runs"][model]["batch"])


def assemble(log,parent,questions,parents,population,chosen,stamp):
    rows,catalog,panels=population
    edition=log["version"]
    prev=parent["edition"]
    pairs,after,added,spec=planning(log,population,chosen)
    decision,=(a for a in log["decisions"]if a.get("study")=="incremental selection")
    require(added and log["questions"]==added and decision==dict(spec,utc=decision["utc"]) and
            it.before(decision["utc"],stamp) and
            all(it.before(z["started"],decision["utc"]) for z in
                [rec["reply"] for b in log["batches"] for rec in b["records"]]+
                [t for ev in log["reviews"] for t in ev["replies"]]),"Post-selection changes")
    jobs=spec["batches"]
    layout=None
    runs={}
    for m in MODELS:
        # Same job order in both comparisons, separate sessions and archive names.
        meta=dict(parent,model=m)
        current=lineage(meta,questions,parents[m],after,edition,jobs[it.MODEL])
        if layout is not None:
            require(current==layout,"Models do not share exactly the same paired delta")
        layout=current
        require(all(it.before(r["reply"]["started"],stamp) for old,r in parents[m].values()),
                "Inherited response postdates lock")
        runs[m]=dict(batch=jobs[m],parent_archive=digest(records_for(prev,m)),
                     file=REPLIES[m],parent_ledger=signature([
                         [u,o,v,r["job"]["num"],r["sha256"]]for (u,o),(v,r)in sorted(parents[m].items())]))
    require(len(layout["jobs"])==2*len(added),"Fresh runs")
    materials=[dict(file="../v"+prev.replace(".","_")+"/candidate.json",count=600,
                    sha256=log["parent_lock"]),
               dict(file="iteration.json",count=len(added),
                    sha256=digest(path_for(edition)/"iteration.json"),
                    include_ids=[v for u,v in pairs if u!=v],replace_ids=[u for u,v in pairs if u!=v])]
    selected=[dict(rows[v],number=i,replaces=(u if u!=v else None),weights=merits(rows[v],edition))
              for i,(u,v) in enumerate(pairs,1)]
    require({u for u,v in pairs if u==v}==set(layout["reuse"]),"Inheritance map")
    return dict(edition=edition,status="locked candidate",count=600,question_files=materials,
                fingerprint=spec["questions"],locked_utc=stamp,previous=log["parent_lock"],
                objective=spec["objective"],bounds=spec["bounds"],items=selected,
                excluded=[p for p in panels if not p["eligible"]],
                omitted=[dict(id=u,weights=merits(r,edition),origin=r["origin"])
                         for u,r in rows.items()if u not in chosen],
                metric="Both orders correct. Invalid final JSON is wrong. No length cutoff.",
                comparator="No Sol threshold for Luna.",model=it.MODEL,effort=it.LEVEL,
                prompt=it.MANIFEST,protocol_sha256=it.protocol_hash(),runs=runs,**layout)


def instruction_risk(q):
    """Old answer instructions and trace headings need different treatment."""
    import re
    outer=re.search(
        r"\b(?:answers?|respond|reply|give|return|output|submit|print|enter|write)\b"
        r"[^.!?\n]{0,80}?\b(?:format|comma[- ]separated|as (?:a |one )?(?:binary |digit )?string|"
        r"Y if|T if|yes or no|true or false|without (?:explanation|spaces)|[YNTF]{4,})\b",
        q['problem'],flags=re.I)
    previous=re.search(r"self[ -]?evaluat|evaluation of (?:this|the|your) solution|"
                       r"evaluate (?:this|the|your) solution",q["prefix"],flags=re.I)
    title=re.search(r"##\s*Solution",q["prefix"],flags=re.I)
    return dict(response=bool(outer),self_evaluation=bool(previous),heading=bool(title))


def instruction_profile(questions):
    flags=[instruction_risk(q) for q in questions]
    for flag in ("response","self_evaluation","heading"):
        ids=[q["id"]for q,row in zip(questions,flags)if row[flag]]
        print("Quoted format",flag,len(ids),ids if flag=="response" else "")


def feedback_profile(log):
    """For six proof-planning pairs, vary when the next lemma is disclosed, offline.
    Changed rules with several or no possible starts have no accuracy target.
    """
    import re
    from itertools import combinations, permutations, product
    from functools import lru_cache
    families={a["name"]:a for g in log["cohorts"] for a in g["families"]}
    def ints(t):
        return tuple(map(int,re.findall(r"-?\d+",t.replace("−","-"))))
    def display(f,a,version,sets,observed):
        require(sets[observed]=={a["gold"][version]},"Unexpected policy "+f)
        print("Opening sets",f,version,["".join(sorted(s)) or "-" for s in sets],"actual column",observed+1)
    def compare(f,a,i,branches,length,deadline):
        # There must be ONE common sequence of commitments, not just a good
        # opening with a different decision for every as-yet unrevealed branch.
        res=[]
        for n in range(1,length+1):
            prefixes=set.intersection(*[{t[:n] for t in b} for b in branches])
            res.append({p[0] for p in prefixes})
        display(f,a,i,res,deadline-1)
    if "strengthening" not in families:
        return
    for f in ["unitrows","strengthening","medianproof","returnratios","stripdescent","movingpole"]:
        a=families[f]
        options=a["options"]
        for i,clue in enumerate(a["opening"]):
            if f=="unitrows":
                # Every leading minor in the selected row and column order must be a unit.
                M=dict(zip("JKLMNT",[ints(s) for s in re.findall(r"\(([^()]+)\)",a["history"][0])]))
                @lru_cache(None)
                def det(r,c):
                    if not r:return 1
                    return sum((-1)**j*M[r[0]]["xyzuvw".index(x)]*det(r[1:],c[:j]+c[j+1:])for j,x in enumerate(c))
                first={t[-2]:k for k,t in options.items()}
                def plans(t):
                    columns="xyz"+t
                    return {(first[p[0]],)+p[1:] for p in permutations(M) if p[0] in first and
                            all(abs(det(p[:j],columns[:j]))==1 for j in range(1,7))}
                compare(f,a,i,[plans("wuv"),plans("".join(re.findall(r"[uvw]",clue.split(" is ")[1])))],6,3)
            elif f=="strengthening":
                # Half-plane test on the four vertices, independent of the barycentric test.
                def points(text):
                    return [ints(t) for t in re.findall(r"\([−\d,]+\)",text)]
                matrices=dict(zip(("Ash","Birch","Elm"),points(a["history"][1])))
                _,*later=points(a["history"][2])
                def plans(tag):
                    A,B,C,D,E,F,d=matrices[tag]
                    def ok(vertices):
                        for (x,y),(u,v) in combinations(vertices,2):
                            def side(r,s,t):
                                return (u-x)*(s-y*t)-(v-y)*(r-x*t)
                            z=[side(r,s,1) for r,s in vertices]
                            w=[side(A*r+B*s+C,D*r+E*s+F,d) for r,s in vertices]
                            if (min(z)>=0 and min(w)<0) or (max(z)<=0 and max(w)>0):
                                return False
                        return True
                    return {(k,p,q) for k,t in options.items() for p,q in product(later[:3],later[3:])
                            if ok([(0,0),points(t)[0],p,q])}
                compare(f,a,i,[plans("Ash"),plans(clue.split()[-1][:-1])],3,2)
            elif f=="medianproof":
                def plans(row):
                    rad=[(2*sum(triple)-3*x)//9 for triple in (row[:3],row[3:])for x in triple]
                    def walk(old,path):
                        if len(old)==1 and next(iter(old.values()))<=4*316:
                            yield path
                        for b,c in combinations(sorted(old),2):
                            group="".join(sorted(b+c))
                            action=group
                            if not path:
                                key=[k for k,t in options.items()if sorted(re.findall(r"\b[a-f]\b",t))==list(group)]
                                if not key:continue
                                action=key[0]
                            new={k:v for k,v in old.items() if k not in (b,c)}
                            new[group]=2*(old[b]+old[c])
                            yield from walk(new,path+(action,))
                    return set(walk(dict(zip("abcdef",rad)),()))
                choices=[(84,168,36,49,103,178),(132,27,102,78,162,102),ints(clue)]
                compare(f,a,i,list(map(plans,choices)),5,2)
            elif f=="returnratios":
                # A negative discriminant excludes the invariant positive interval.
                rows=re.findall(r"(?m)^([XYZ]{3})\s+([−\d ]+)$",a["recap"])
                require(len(rows)==6,"Missing block traces")
                first={s[-2]:k for k,s in options.items()}
                def plans(A,B):
                    return {(first[t[0]],t[1],t[2]) for t,x in rows for p,q,r,s,_ in [ints(x)]
                            if (A*p-B*r+q)**2<4*748*B}
                t,=ints(clue)
                compare(f,a,i,[plans(10,21),plans(t,(t-1)*(t-2)//2)],3,1)
            elif f=="stripdescent":
                # The positive split of each current gap is always seen on its own edge.
                # Delay only the lemma, through 0, 1, 2 or 3 retained child choices.
                t,=ints(clue)
                @lru_cache(None)
                def wins(j,g,n,lag,S):
                    if not lag and len(S)>1:
                        return all(wins(j,g,n,0,(s,))for s in S)
                    if not n:
                        return g==1 and all((j-s)%6<3 for s in S)
                    return any(after(2*j+off,g,n,lag,S) for off in (0,1))
                def after(j,g,n,lag,S):
                    if not lag and len(S)>1:
                        return all(after(j,g,n,0,(s,))for s in S)
                    left=max(0,lag-1)
                    return all(wins(j,u,n-1,left,S) or wins(j+1,g-u,n-1,left,S) for u in range(1,g))
                display(f,a,i,[{k for k,x in options.items() if after(6+ints(x)[0],13,3,lag,(0,t))}
                               for lag in range(4)],1)
            else:
                # Compare the unrestricted problem, a single known enduring bar,
                # a varying announced bar and an unannounced adversarial bar.
                marks=[frozenset(divmod(x,10))for x in (1,2,3,4,5,12,13,24,35,14 if "vertex A" in clue else 15)]
                first={k:marks[["D(V+W)","U+W","V+W"].index(x[5:-1])] for k,x in options.items()}
                @lru_cache(None)
                def win(S,e,b):
                    if len(S)==6:return True
                    legal=[x for x in marks if x!=b and x&e and x-S]
                    if b=="late":
                        # The action has to survive every bar, including one placed on itself.
                        return any(all(x!=bar for bar in marks) and win(S|x,x,b) for x in legal)
                    return sum(win(S|x,x,b)for x in legal)>int(b=="each")
                display(f,a,i,[{k for k,e in first.items()if all(win(e,e,x) for x in bars)}
                               for bars in ([None],marks,["each"],["late"])],2)


def contingent_routes(log):
    """Offline changes to information and proof horizons, separate from model scores."""
    from itertools import product, combinations
    from functools import lru_cache
    from math import comb, prod
    from fractions import Fraction
    import re
    fam={a["name"]:a for cohort in log["cohorts"] for a in cohort["families"]}
    def nums(s):
        return tuple(map(int,re.findall(r"\d+",s)))
    def tuples(s):
        return [nums(t) for t in re.findall(r"\([\d,]+\)",s)]
    def code(s):
        return "".join(sorted(s)) or "-"
    def report(f,i,sets,actual,legend):
        require(sets[actual]=={fam[f]["gold"][i]},"Continuation mismatch "+f)
        print("Continuation",f,i,legend,[code(s) for s in sets],"observed",actual+1)

    # Change ONLY when the case is disclosed. A row describes the first action and the
    # exact subsequent witness, not just whether a complete answer exists.
    for f in ("phaseclock","listminor","slaborders","neighbourroute"):
        a=fam[f]
        options=a["options"]
        if f=="listminor":
            edges=re.findall(r"\b[a-f]{2}\b",a["recap"].split("and factors")[0])
            coeff=Counter({(0,)*6:1})
            for edge in edges:
                new=Counter()
                for e,c in coeff.items():
                    for v,s in zip(edge,[1,-1]):
                        r=list(e)
                        r["abcdef".index(v)]+=1
                        new[tuple(r)]+=s*c
                coeff=new
            require(len(edges)==9,"Bad graph")
        for i,text in enumerate(a["opening"]):
            if f=="phaseclock":
                u,=nums(text)
                def plans(p,q):
                    z=set()
                    for k,opt in options.items():
                        A,B=nums(opt)
                        d=p*p-A*p+B
                        if d==A*q-B-q*q:z.add((k,d))
                    return z
                b1,b2=plans(2,10),plans(u,u+4)
            if f=="listminor":
                def plans(lengths):
                    return {(k,e[3:]) for k,opt in options.items() for e,c in coeff.items()
                            if c and e[:3]==nums(opt) and all(v<n for v,n in zip(e[3:],lengths))}
                b1,b2=plans(tuples(a["recap"])[0]),plans(nums(text))
            if f=="slaborders":
                def plans(chart):
                    return {(k,b) for k,opt in options.items() for b in product((2,3),repeat=3)
                            if sum(nums(opt))>=6 and all((p*r<=12 if s==2 else q*r<=6)
                            for (p,q),r,s in zip(chart,nums(opt),b))}
                b1,b2=plans(tuples(a["recap"])),plans(tuples(text))
            if f=="neighbourroute":
                sides=nums(a["recap"])[:2]
                ordinary,wide,deep=tuples(a["recap"])
                def plans(req):
                    target,m=req
                    def holds(n,t):
                        d=sum(sides)-n
                        return n*3**t*d**t-comb(n,4)*((m-1)*4)**t>(target-1)*(4*d)**t
                    return {(k,n) for k,opt in options.items() for n in sides if holds(n,nums(opt)[0])}
                b1,b2=plans(ordinary),plans(wide if "wide" in text else deep)
            x,y=({k for k,_ in s}for s in (b1,b2))
            report(f,i,[x,y,x&y,{k for k,_ in b1&b2}],2,"case1/case2/shared_first/shared_both")

    # Check legal intermediate joins, not just extension to the final partition.
    f="geometricjoins"
    a=fam[f]
    for i,text in enumerate(a["opening"]):
        rows=dict(zip("abcdef",tuples(a["recap"])+[(2,nums(text)[0])]))
        @lru_cache(None)
        def stats(block):
            n=len(block)
            return n,Fraction(sum(rows[u][0]for u in block),n),prod(rows[u][1]for u in block)
        @lru_cache(None)
        def join(A,B):
            n,x,U=stats(A)
            m,y,V=stats(B)
            s,t=U**m,V**n
            return (s-t)*(x**(m*n)*s-y**(m*n)*t)<=0
        def depth(state):
            sizes=[1]
            layer={state}
            for _ in range(len(state)-1):
                layer={(s-{A,B})|{"".join(sorted(A+B))}
                       for s in layer for A,B in combinations(s,2) if join(A,B)}
                sizes.append(len(layer))
            return sizes
        paths={}
        for k,opt in a["options"].items():
            v=opt[-2]
            require(join("d",v),"Illegal first step")
            paths[k]=depth((frozenset(rows)-{"d",v})|{"".join(sorted("d"+v))})
        report(f,i,[{k for k,z in paths.items() if z[j]} for j in range(5)],4,"joins1..5")

    # For each marked set, every admissible class fits inside a singleton or an
    # affine line that avoids the marks. A cover gives a partition by assignment.
    f="coverorder"
    a=fam[f]
    points=tuples(a["recap"])
    universe=frozenset(range(len(points)))
    lines={frozenset([v]) for v in universe}
    for (x,y),(u,v) in combinations(points,2):
        lines.add(frozenset(j for j,(b,c) in enumerate(points) if ((x-u)*(c-y)-(y-v)*(b-x))%11==0))
    @lru_cache(None)
    def cover(mark):
        allowed=[t for t in lines if t.isdisjoint(mark)]
        return any(mark|x|y|z==universe for x,y,z in product(allowed,repeat=3))
    for i,text in enumerate(a["opening"]):
        goal,=nums(text)
        starts={k:nums(v)[0] for k,v in a["options"].items()}
        paths={k:[(v,goal)]+[(v,b,goal)for b in universe-{v,goal}] for k,v in starts.items()}
        def starts_for(test):
            return {k for k,routes in paths.items() if any(test(r) for r in routes)}
        def finish(p):return cover(frozenset(p))
        report(f,i,[starts_for(lambda r:finish(r[:1])),
                    starts_for(lambda r:len(r)==3 and finish(r[:1]) and finish(r[:2])),
                    starts_for(finish),
                    starts_for(lambda r:all(finish(r[:j])for j in range(1,len(r)+1)))],
               3,"first/first_two/final_only/full")

    # An online policy on phases, a policy with one digit of look-ahead, and an
    # offline existence check by the subset construction. The last one quantifies
    # over every finite input word. Finite branching gives an infinite path.
    f="diagonalstream"
    a=fam[f]
    period=tuple(map(int,re.search(r"period (\d+)",a["recap"]).group(1)))
    digits=range(3)
    phases=range(len(period))
    starts={k:nums(opt)[-1] for k,opt in a["options"].items()}
    for i,text in enumerate(a["opening"]):
        h,=nums(text)
        edges={(s,d):frozenset((s+j)%len(period) for j in [h-1,h,h+1]
                                if period[(s+j)%len(period)]!=d) for s in phases for d in digits}
        def labels(T):return {k for k,s in starts.items()if s in T}
        alive=set(phases)
        layers=[]
        while True:
            nxt={s for s in alive if all(edges[s,d]&alive for d in digits)}
            layers.append(labels(nxt))
            if nxt==alive:break
            alive=nxt
        state=set(edges)
        while True:
            nxt={(s,d)for s,d in state if all(any((y,e)in state for y in edges[s,d])for e in digits)}
            if nxt==state:break
            state=nxt
        look=labels({s for s in phases if all((s,d)in state for d in digits)})
        def offline(t):
            todo=[frozenset([t])]
            seen=set(todo)
            while todo:
                cur=todo.pop()
                for d in digits:
                    group=frozenset().union(*(edges[s,d]for s in cur))
                    if not group:return False
                    if group not in seen:
                        seen.add(group)
                        todo.append(group)
            return True
        clairvoyant={k for k,s in starts.items() if offline(s)}
        require(clairvoyant==set(starts) and layers[2]==set(starts),"Invalid side condition")
        report(f,i,layers+[look,clairvoyant],len(layers)-1,"horizons_to_fixed_point/one_ahead/full_future")


def review_profile(log,verified,annotated):
    """Report only finished rating triples. Developer controls keep their own denominators."""
    db,votes,answers,_,_,_=verified
    cards={u:it.card(*entry) for u,entry in db.items()}
    before,after,risks=Counter(),Counter(),Counter()
    prereview,postreview=[],[]
    open_score=Counter()
    flow=Counter()
    controls=[]
    screened=[]
    accepted_dev=[]
    reduced=content_checks(log)
    for g in log["cohorts"]:
        for a in g["families"]:
            ids=[it.card(a,i)["id"]for i in (0,1)]
            if any(len(votes["blind",u])!=3 for u in ids):
                continue
            flow["blind"]+=1
            for u in ids:
                panel=votes["blind",u]
                labels=[panel[k].get("primary") or "?" for k in it.RATERS]
                prereview.append("".join(labels))
                counts=Counter(labels)
                common=next((k for k,n in counts.items()if n>=2 and k in it.f.AXES),"?")
                before[a["intent"],common]+=1
                choices=[panel[k].get("choice")for k in it.RATERS]
                open_score[sum(x==cards[u]["gold"]for x in choices)]+=1
            if any(len(votes["audit",u])!=3 for u in ids):
                continue
            h=it.v.adjudicate(a,votes)
            flow["audited"]+=1
            for r in h["rows"]:
                postreview.append("".join(k or "?"for k in r["final"]))
                after[a["intent"],r["primary"] or "?"]+=1
                risks.update(k or "?"for k in r["risk"])
            if not h["eligible"]:
                flow["objection or incomplete agreement"]+=1
                continue
            if h["rows"][0]["primary"]!=a["intent"]:
                flow["different primary"]+=1
            elif a["name"] in reduced:
                flow["reduced probe"]+=1
            elif cue_flags(a):
                flow["lexical shortcut"]+=1
            else:
                flow["accepted-"+a["split"]]+=1
                if a["split"]=="development":
                    accepted_dev.append((a["intent"],ids))
            if a["split"]!="development":
                continue
            for i,r in enumerate(h["rows"]):
                row=dict(r,source=it.family_key(a)[0],paired_with=ids[1-i],template=a["name"])
                screened.append(row)
                if a.get("matched_control"):
                    controls.append(row)
    print("Families",dict(flow),"blind item vote counts matching key",dict(sorted(open_score.items())))
    for label,matrix,values in (("blind",before,prereview),("audit",after,postreview)):
        if not values:
            continue
        print(label,"matrix, intended by majority, columns R C B P ?",len(values))
        for k in "RCBP":
            print(k,[matrix[k,v]for v in "RCBP?"])
        if len(values)>=2 and len(set("".join(values))&set("RCBP"))>=2:
            print(label,"rating agreement",it.f.abilities.agreement(values))
    print("Audit assessments",dict(risks))
    if annotated:
        print("Summary votes",dict(Counter(x[0]for x in annotated.values())),
              "planning votes",dict(Counter(x[1]for x in annotated.values())))
    full={r["id"]:answers.get((r["id"],"full"),{})for r in screened}
    if not any(full.values()):
        return
    for field in ("primary","source"):
        for k,g in sorted(it.fr.partition(screened,lambda r:r[field]).items()):
            print("Dev",field,k,dict(it.pair_counts(g,full)),dict(it.contrast(g,cards,full)))
    # Restrict the second readout to families that retained the proposed label
    # and passed the lexical check. Do not count partially answered families.
    print("Screen by accepted proposal: planned pairs, complete pairs, both, singles, all four, invalid family")
    for tag in ["all",*it.f.AXES]:
        groups=[ids for axis,ids in accepted_dev if tag in ("all",axis)]
        done=[ids for ids in groups if all(set(full[u])==set(ORDERS) for u in ids)]
        counts=Counter()
        for ids in done:
            replies=[full[u][o] for u in ids for o in ORDERS]
            counts["both"]+=sum(it.fr.both(full[u]) for u in ids)
            counts["single"]+=sum(t["correct"] for t in replies)
            counts["four"]+=all(t["correct"] for t in replies)
            counts["bad"]+=not all(t["valid"] for t in replies)
        print("Screen accepted",tag,len(groups),len(done),*(counts[k]for k in ("both","single","four","bad")))
    example={r["template"]for r in controls}
    print("Registered controls eligible",sorted(example))
    for key in ("full","short","trim","neutral"):
        data={r["id"]:answers.get((r["id"],key),{})for r in controls}
        matched=[r for r in controls if len(data[r["id"]])==len(full[r["id"]])==2]
        n=stable=gains=losses=0
        for r in matched:
            u=r["id"]
            for o in ORDERS:
                x,y=full[u][o],data[u][o]
                if not x["valid"] or not y["valid"]:
                    continue
                n+=1
                stable+=x["restored"]==y["restored"]
                gains+=int(y["correct"] and not x["correct"])
                losses+=int(x["correct"] and not y["correct"])
        print("Control",key,dict(it.pair_counts(matched,data)),dict(it.contrast(matched,cards,data)),
              "valid orders, unchanged, gain, loss",n,stable,gains,losses)
    masked=[answers.get((r["id"],"stem"),{}) for r in controls if r["id"].endswith("-0")]
    require(all(t["correct"] is None for pair in masked for t in pair.values()),"Masked key leakage")
    print("Control stem, no key. Complete, same valid answer",sum(len(x)==2 for x in masked),
          sum(len(p)==2 and all(t["valid"]for t in p.values())and
              len({t["restored"]for t in p.values()})==1 for p in masked))


def descent_audit(cards):
    """Check a deceptive balanced split via bounded derivations, without using a height table."""
    import re
    from functools import lru_cache
    for side in ("forward","inverse"):
        card=cards["paper5-runs-"+side]
        text=card["prefix"]
        parts=text.splitlines()[1].strip().split()
        assert list(map(len,parts))==list(range(8,0,-1))
        word=[9]
        for i in range(8,0,-1):
            word.insert(parts[i-1].count("1"),i)
        word=tuple(word)
        def inverse(w):
            return tuple(w.index(k)+1 for k in range(1,10))
        inv=inverse(word)
        assert ["".join(str(int(inv[i]>v))for v in inv[i+1:])for i in range(8)]==parts
        assert "at most five strictly increasing" in text
        assert ("current inverse word p" in text)==(side=="inverse")
        def down(w):
            return {i+1 for i in range(8) if w[i]>w[i+1]}
        def change(w,i):
            return w[:i-1]+(w[i],w[i-1])+w[i+1:]
        def children(w,i):
            return (change(w,i),inverse(change(inverse(w),i)))
        @lru_cache(maxsize=None)
        def closes(w,k):
            if len(down(w if side=="forward" else inverse(w)))<=4:
                return True
            return k>0 and any(all(closes(x,k-1)for x in children(w,i))
                               for i in down(w)&down(inverse(w)))
        opts={int(re.fullmatch(r"Choose index (\d+)\.",v)[1]):t for t,v in card["options"].items()}
        assert set(opts)=={2,4,7} and set(opts)|{5}==down(word)&down(inv)
        assert set(children(word,4))==set(children(word,5))
        costs={i:tuple(next(d for d in range(8) if closes(w,d))for w in children(word,i))
               for i in sorted(opts)}
        print("Bounded height at children",side,costs)
        winners=[opts[i]for i,c in costs.items()if max(c)==min(map(max,costs.values()))]
        assert winners==[card["gold"]]
        closes.cache_clear()


def allowance_audit(cards):
    """Recheck the two public prediction games using bit sets, including the no-repeat rule."""
    from functools import lru_cache
    from itertools import combinations
    labels="abcdef"
    letters={c:1<<i for i,c in enumerate(labels)}
    mask=lambda xs:sum(letters[c] for c in xs)
    text=lambda m:"".join(c for c in labels if letters[c]&m)
    triples=[mask(g) for g in combinations(labels,3)]
    flags={m:1<<j for j,m in enumerate(triples)}
    charge={(t,u):sum(1<<(letters[u]+letters[c]) for c in text(t) if c!=u)
            for t in triples for u in text(t)}
    near={t:[u for u in triples if bin(u&t).count("1")==2]for t in triples}
    first=mask("abc")
    blocked=flags[mask("adf")]|flags[mask("bef")]
    used=charge[mask("adf"),"f"]|charge[mask("bef"),"f"]
    def run(ban,prior,horizon,report=False,initial=used):
        @lru_cache(None)
        def win(t,seen,one,two,i):
            feasible=""
            for c in text(t):
                hit=charge[t,c]
                if hit&two:
                    continue
                if i==horizon or all(win(z,seen|flags[z],one|hit,two|(one&hit),i+1)
                       for z in near[t] if not (seen&flags[z])
                       and (i<2 or not z&ban)):
                    feasible+=c
            return feasible
        head=(first,prior|flags[first],initial,0,1)
        choices=win(*head)
        def next_state(state,action,next_input):
            t,seen,one,two,i=state
            z=mask(next_input)
            hit=charge[t,action]
            assert not two&hit and not seen&flags[z] and z in near[t]
            assert i<2 or not (z&ban)
            return z,seen|flags[z],one|hit,two|(one&hit),i+1
        if report:
            for c in "abc":
                reply={text(t):win(*next_state(head,c,text(t))) for t in triples
                       if t in near[first] and not flags[t]&prior}
                print("Second replies",text(ban),c,reply)
            current=head
            moves=[]
            for s in ("ace","aef","abe",None) if ban==letters['d'] else ("bcd","bdf","abd",None):
                answers=win(*current)
                moves.append((text(current[0]),answers))
                if s:
                    assert len(answers)==1
                    current=next_state(current,answers,s)
            print("History-dependent responses",moves)
        win.cache_clear()
        return choices
    for i,c in enumerate("de"):
        card=cards["lean5-addition-errors-"+"ab"[i]]
        body=card["prefix"]
        assert body.startswith("From the third new test onwards, presented triples must omit "+c+".")
        assert all(k in body for k in ("adf predicted f","bef predicted f","at most six new tests",
            "No input may repeat","exactly two letters in common","more than two errors"))
        result=[run(letters[c],blocked,n,n==6)for n in (5,6,7)]
        print(c,"valid opening letters at horizons 5 to 7",result,"ablation at 6",
              {k:run(letters[c],m,6) for k,m in [("permit both",0),("forbid only adf",flags[mask("adf")]),
                                               ("forbid only bef",flags[mask("bef")])]},
              "prior errors cleared",repr(run(letters[c],blocked,6,initial=0)))
        assert result[1] and card['options'][card['gold']]=="Predict "+result[1]+"."
    print("No late restriction",repr(run(0,blocked,6)))


def orientation_profile(rows,oriented):
    """Count all single-factor classifications and separate order changes from condition-invariant choices."""
    ref={r["id"]:r for r in rows}
    def group(axis,key):
        groups=defaultdict(list)
        for uid,r in oriented[0].items():
            mate=ref[r["paired_with"]]
            if axis and r["axis"]!=axis:
                continue
            groups[key(r,mate)].append(uid)
        return sorted(groups.items())
    def both(u):
        return tuple(t[u]["category"] for t in oriented)
    print("Paired response types by model. Columns four fixed third reversed other unsteady invalid")
    for title,parts in [
        ("axis",group(None,lambda r,s:r["axis"])),
        ("P: agreed role on both conditions",group("P",lambda r,s:
            r["route"] if r.get("route") and r.get("route")==s.get("route") else "?")),
        ("P: split",group("P",lambda r,s:r["split"])),
        ("P: origin",group("P",lambda r,s:r.get("first") or ("5.0"if r.get("v5")else "5.1")))]:
        for label,ids in parts:
            diag=[]
            for t in oriented:
                c=Counter(t[u]["category"] for u in ids)
                counts=[c[k] for k in ("four","fixed","third","reversed","other","unsteady","invalid")]
                require(sum(counts)==len(ids),"Unknown paired type")
                diag.append(counts)
            print("Paired categories",title,label,len(ids),diag,
                  "both four",sum(both(u)==("four","four")for u in ids),
                  "each invariant (actions may differ)",sum(all(k in ("fixed","third")for k in both(u))for u in ids))


def response_shift(rows,cards,answers,bootstrap=False):
    """Conditional contrast with an order change on both sides of the comparison.

    A,B are the two conditions. Each margin compares the rate of action changes
    across conditions with the rate under a fixed condition. Both comparisons
    reverse the display order. A stable switch receives +1 even if reversed.
    Net target preference separately tests the direction against the two keys.
    """
    def effect(x,y):
        a,b=x
        c,d=y
        stable=((a!=b)+(c!=d))/2
        across=((a!=d)+(c!=b))/2
        return stable,across,across-stable
    require(effect("aa","bb")==effect("bb","aa")== (0,1,1)
            and effect("ab","ab")== (1,1,0)
            and effect("ab","ba")== (1,0,-1)
            and effect("aa","ab")== (.5,.5,0),"Change contrast algebra")
    oriented=[{r["id"]:r for r in it.orientation(rows,cards,answers[m]) if r["single_factor"]}
              for m in MODELS]
    require(oriented[0].keys()==oriented[1].keys(),"Pair coverage differs")
    orientation_profile(rows,oriented)
    observations=[]
    excluded=Counter()
    for u,r in oriented[0].items():
        v=r["paired_with"]
        a,b=cards[u],cards[v]
        if list(a["options"].items())!=list(b["options"].items()):
            excluded["letter map"]+=1
            continue
        if a["problem"]!=b["problem"]:
            excluded["stem"]+=1
            continue
        if any(data[u]["margin"] is None for data in oriented):
            excluded["invalid"]+=1
            continue
        values=[]
        for m,data in zip(MODELS,oriented):
            x,y=[[answers[m][key][o]["restored"] for o in ORDERS] for key in (u,v)]
            same,across,extra=effect(x,y)
            require(all(t in a["options"] for t in x+y),"Unknown semantic action")
            require(data[u]["category"] not in ("four","reversed") or extra==1,"Stable flip missing")
            values.extend([same,across,extra,data[u]["margin"]])
        observations.append(dict(r,stats=values+[values[6]-values[2],values[7]-values[3]]))
    print("Condition contrast, same stem and menu, clean single-factor pairs",len(observations),
          "out of",len(oriented[0]),"excluded",dict(excluded))
    print("5.6 then 6 in percent: changed within, changed across, excess, net target. "
          "Then 6 minus 5.6 for excess and net target. Both comparisons cross orders.")
    def line(k,block):
        if not block:return
        avg=[round(100*sum(z)/len(block),3)for z in zip(*(r["stats"] for r in block))]
        ci=[]
        if bootstrap and len(it.fr.partition(block,it.fr.cluster))>=10:
            for i in (2,6,8,9):
                ci.append(it.fr.boot(block,{r["id"]:r["stats"][i]for r in block})[1:])
        print("Condition shift",k,len(block),avg,"intervals excess by model, differences",ci)
    line("all",observations)
    roles={r["id"]:r.get("route") for r in rows}
    def shared_role(r):
        label=roles[r["id"]]
        return label if label and roles[r["paired_with"]]==label else "?"
    for role,g in sorted(it.fr.partition([r for r in observations if r["axis"]=="P"],shared_role).items()):
        line("P route "+role,g)
    for k in ("axis","source","split"):
        for name,g in sorted(it.fr.partition(observations,lambda r:r[k]).items()):
            line(name,g)
    if rows and "prior_number" in rows[0]:
        fresh=[r for r in observations if not r["prior_number"]]
    else:
        fresh=[r for r in observations if not r["v5"]]
    line("new",fresh)
    for name,g in sorted(it.fr.partition(fresh,lambda r:r["split"]).items()):
        line("new "+name,g)


def order_evidence(rows,answers,bootstrap=False):
    """How much can bad formatting change, and do both models pass the same cases?"""
    def flags(r,m):
        p=answers[m][r["id"]]
        require(set(p)==set(ORDERS),"Order not yet observed")
        return [p[o] for o in ORDERS]
    for m in MODELS:
        missing=[]
        for r in rows:
            pair=flags(r,m)
            for i,s in enumerate(pair):
                if s["valid"]:continue
                require(not s["correct"],"Invalid submission counted correct")
                missing.append((r["id"],ORDERS[i],pair[1-i]["valid"],pair[1-i]["correct"]))
        # Any correctly parsed wrong answer prevents double success even if every invalid
        # submission had been perfect. This gives an upper bound without imputing a choice.
        susceptible={u for u,o,valid,other in missing if other or not valid}
        print("Malformed",m,len(missing),"max extra single",len(missing),
              "max extra double",len(susceptible),"IDs, other valid, other correct",missing)
    def summary(pop):
        masks={m:{r["id"]:flags(r,m)for r in pop}for m in MODELS}
        def record(u,m):
            a,b=masks[m][u]
            if not (a["valid"] and b["valid"]):return "invalid"
            if a["restored"]!=b["restored"]:return "switch"
            return "correct" if a["correct"] else "wrong"
        a,b=MODELS
        item={r["id"]:(record(r["id"],a),record(r["id"],b)) for r in pop}
        cross=Counter(item.values())
        table=[[sum(c for v,c in cross.items() if v[j]==t)
                for t in ("correct","wrong","switch","invalid")]for j in (0,1)]
        require(all(sum(q)==len(pop)for q in table),"Missing class")
        return item,table,cross
    groups=[("all",rows)]
    for k in it.f.AXES:
        part=[r for r in rows if r["primary"]==k]
        groups.append((k,part))
        if k=="P":
            groups.extend((("P route",s),g)for s,g in sorted(it.fr.partition(
                          part,lambda r:r["route"] or "disputed").items()))
            groups.extend((("P split",s),g) for s,g in sorted(it.fr.partition(part,lambda r:r["split"]).items()))
        if k=="R":
            groups.extend((("R summary",s),g) for s,g in sorted(it.fr.partition(
                          part,lambda r:bool(r["summary"])).items()))
    print("Order partitions [double correct, stable mistake, different choices, invalid]")
    print("Intersection, union, observed minus product of marginal pass rates (pp), cluster interval")
    for label,pop in groups:
        if not pop:continue
        item,table,cross=summary(pop)
        n=len(pop)
        joint=cross["correct","correct"]
        a,b=[r[0] for r in table]
        overlap=100*(joint/n-a*b/n**2)
        interval=None
        if bootstrap and len(it.fr.partition(pop,it.fr.cluster))>=10:
            # Resample joint rows with their family. Keep the two margins random as well.
            import random
            blocks=[]
            for members in it.fr.partition(pop,it.fr.cluster).values():
                pair=[item[r["id"]] for r in members]
                blocks.append((len(pair),sum(x=="correct" for x,y in pair),
                               sum(y=="correct" for x,y in pair),pair.count(("correct","correct"))))
            rng=random.Random(20261229)
            values=[]
            for _ in range(10000):
                d,x,y,t=map(sum,zip(*rng.choices(blocks,k=len(blocks))))
                values.append(100*(t/d-x*y/d**2))
            values.sort()
            interval=[round(values[i],2)for i in (249,9749)]
        print("Overlap",label,n,table,joint,a+b-joint,round(overlap,2),interval)
        if label=="P":
            print("Joint P order partitions",dict(sorted(cross.items())))


def joint_actions(items,answers,bootstrap=False):
    """Agreement on actions, separately from agreement on pass/fail. Complete pairs only."""
    def code(r,p):
        require(set(p)==set(ORDERS),"Missing order")
        a,b=(p[o]for o in ORDERS)
        if not (a["valid"] and b["valid"]):return "I"
        if a["restored"]!=b["restored"]:return "O"
        if a["restored"]==r["key"]:return "K"
        if a["restored"]==r["rival"]:return "R"
        require(r["width"]==3,"Unexpected fourth or unknown action")
        return "T"
    by={}
    for r in items:
        u=r["id"]
        require(r["width"] in (2,3) and r["rival"] and r["rival"]!=r["key"],"Invalid rival")
        by[u]="".join(code(r,answers[m][u]) for m in MODELS)
        for m,c in zip(MODELS,by[u]):
            require((c=="K")==it.fr.both(answers[m][u]),"Unstable success")
    full=Counter(by.values())
    print("Action code K stable correct, R nominated rival, T third, O changes with order, I invalid")
    print("Rows 5.6, columns 6 in KRTOI order",len(items))
    for a in "KRTOI":
        print(a,[full[a+b]for b in "KRTOI"])
    require(len(items)==len(by)==sum(full.values()),"Duplicate card")
    segments={"primary":lambda r:r["primary"],"source":lambda r:r["source"],
              "split":lambda r:r["split"],"width":lambda r:r["width"]}
    if "prior_number" in items[0]:
        segments["scope"]=lambda r:"kept" if r["prior_number"] else "added-"+r["split"]
    else:
        segments["group"]=it.group51
    groups=[("all",items)]
    for field,fn in segments.items():
        groups.extend(((field,k),v) for k,v in sorted(it.fr.partition(items,fn).items()))
    print("Group n, shared stable decision, correct consensus, either invalid, any order change,",
          "3-way n, both stably wrong, same rival, same third, opposite distractors")
    for k,g in groups:
        counts=Counter(by[r["id"]]for r in g)
        tri=[r for r in g if r["width"]==3]
        mistakes=[r for r in tri if all(x in "RT" for x in by[r["id"]])]
        d=Counter(by[r["id"]]for r in mistakes)
        agree=counts["KK"]+counts["RR"]+counts["TT"]
        print(k,len(g),agree,counts["KK"],sum(v for t,v in counts.items()if "I"in t),
              sum(v for t,v in counts.items()if "O"in t),
              len(tri),len(mistakes),d["RR"],d["TT"],d["RT"]+d["TR"])
        if bootstrap and len(it.fr.partition(mistakes,it.fr.cluster))>=10:
            shared={r["id"]:int(by[r["id"]]in ("RR","TT"))for r in mistakes}
            print("  Same conditional wrong action, clustered interval",it.fr.boot(mistakes,shared))
    return by


def prior_rivals(rows,answers):
    """Compare recorded review rivals with stable developer mistakes only. Held-out rows excluded."""
    eligible=[r for r in rows if r["split"]=="development" and r["width"]==3 and r["screen"]]
    def stable(r):
        s=r["screen"]
        return len(s)==2 and s[0]==s[1] and s[0] in "ABC" and s[0]!=r["key"]
    for scope,group in sorted(it.fr.partition(eligible,
              lambda r:r.get("first") if "first" in r else it.group51(r)).items()):
        mistakes=[r for r in group if stable(r)]
        nominations=[r for r in mistakes if r["screen"][0]==r["rival"]]
        print("Development",scope,len(group),"stable wrong",len(mistakes),"named rival",len(nominations))
        for model in MODELS:
            counts=Counter()
            for r in mistakes:
                p=answers[model].get(r["id"],{})
                if set(p)!=set(ORDERS):continue
                a,b=(p[o] for o in ORDERS)
                h="named" if r["screen"][0]==r["rival"] else "other"
                if not(a["valid"] and b["valid"]):out="invalid"
                elif a["restored"]!=b["restored"]:out="changed"
                elif a["correct"]:out="both"
                elif a["restored"]==r["screen"][0]:out="repeat"
                else:out="different mistake"
                counts[h,out]+=1
            print(model,"by former distractor and new result",dict(counts))


def groups_for(rows,detail):
    segments={"dimension":lambda r:r["primary"],"source":lambda r:r["source"],
              "first":lambda r:r["first"],"split":lambda r:r["split"],
              "scope":lambda r:"retained" if r["prior_number"] else "new-"+r["split"]}
    if detail:
        segments.update(width=lambda r:r["width"],length=lambda r:it.fr.bucket(r["chars"]),
            dependence=lambda r:(r["distance"] or 0)>=1000,
            pairing=lambda r:"one-change" if r["single_factor"] else "other-pair" if r["paired_with"] else "single",
            subject=lambda r:r["subject"],source_axis=lambda r:(r["source"],r["primary"]),
            secondary=lambda r:r["primary"]+(r["secondary"]or"-"),
            level=lambda r:r.get("level","unrated"),form=lambda r:r["route"] if r["primary"]=="P" else
            ("summary" if r["summary"] else "other-R") if r["primary"]=="R" else "other")
    yield "all",rows
    for name,fn in segments.items():
        for k,g in sorted(it.fr.partition(rows,fn).items(),key=lambda pair:str(pair[0])):
            yield (name,k),g


def hidden_fields(questions):
    """Fail if a change restricted to key, rationale or record identity changes a single byte."""
    prompts=set()
    for q in questions:
        for order in ORDERS:
            ref=it.fr.next_prompt(q,order).encode("utf-8")
            for gold in q["options"]:
                if gold!=q["gold"]:
                    require(it.fr.next_prompt(dict(q,gold=gold),order).encode("utf-8")==ref,"Visible key")
            for alt in (dict(q,preference_evidence=""),dict(q,problem_id="withheld",source_record={})):
                require(it.fr.next_prompt(alt,order).encode("utf-8")==ref,"Visible evidence or record ID")
            prompts.add(digest(ref.decode("utf-8")))
    require(len(prompts)==2*len(questions),"Duplicate rendering")
    print("Prompt invariance under key, evidence and record changes",len(prompts))


def blind_transfer(version,bootstrap=False):
    """Can six pre-key votes per mother separate later difficulty within the selected pool?"""
    import random
    samples=[]
    distinct=set()
    for k in range(1,int(version.split(".")[1])+1):
        edition="5."+str(k)
        folder=path_for(edition)
        lock=obj(folder/"candidate.json")
        included={r["id"]:r for r in lock["items"] if (not r["v5"] if k==1 else r["first"]==edition)}
        ledgers=[obj(it.v.OUT),obj(it.TRIAL)] if k==1 else [obj(folder/"iteration.json")]
        votes=defaultdict(dict)
        for log in ledgers:
            for b in log["batches"]:
                if b["role"]!="blind":
                    continue
                for rec in b["records"]:
                    who=rec["job"]["rater"]
                    for u,grade in rec["score"].items():
                        if u not in included:
                            continue
                        require(who not in votes[u] and it.before(rec["reply"]["started"],lock["locked_utc"]),
                                "Repeated or late blind vote "+u)
                        votes[u][who]=grade
        require(set(votes)==set(included) and all(set(v)==set(it.RATERS)for v in votes.values()),"Blind coverage")
        results=[]
        for model in MODELS:
            answers={(r["job"]["id"],r["job"]["order"]):r for r in read(records_for(edition,model))}
            require(all((u,o) in answers and "score" in answers[u,o] for u in included for o in ORDERS),
                    "Incomplete blind-outcome check")
            results.append(answers)
        for u,r in sorted(included.items()):
            v=r["paired_with"]
            if u>v:
                continue
            base=r["source"],r["mother"]
            require(u<v and included[v]["paired_with"]==u and base not in distinct and
                    all(r[f]==included[v][f] for f in ("source","mother","primary","split")),"Inconsistent family")
            distinct.add(base)
            hits=sum(votes[i][z].get("choice")==included[i]["key"] for i in (u,v) for z in it.RATERS)
            ax=sum(votes[i][z].get("primary")==included[i]["primary"] for i in (u,v) for z in it.RATERS)
            outcome=tuple(sum(all(a[i,o]["score"]["correct"] for o in ORDERS)for i in (u,v))for a in results)
            samples.append((edition,r["split"],r["primary"],r["source"],hits,ax,outcome))
    def tally(group):
        return (len(group),*(sum(x[-1][m] for x in group)for m in (0,1)))
    def describe(label,group):
        print("Blind transfer",label,"families, both correct items by model (denominator 2 per family)",
              {n:tally([z for z in group if z[4]==n])for n in sorted({x[4] for x in group})})
    print("Reviewer check among included families",list(MODELS))
    for v in sorted({x[0] for x in samples}):
        describe(v,[x for x in samples if x[0]==v])
    for label in ("development","heldout","all"):
        group=[x for x in samples if label=="all" or x[1]==label]
        describe(label,group)
        conditions=[(4,"answer",3),(4,"answer+source",4),(5,"axis",3)]
        for j,code,depth in conditions:
            strata=defaultdict(lambda:[[],[]])
            for rec in group:
                strata[rec[:depth]][rec[j]==6].append(rec[-1])
            shared=[(a,b) for a,b in strata.values() if a and b]
            if not shared:
                continue
            # Weight both groups by the dissenting mothers' stratum frequencies.
            counts=[sum(len(x[idx])for x in shared)for idx in (0,1)]
            def contrast(m):
                diff=sum(len(a)*sum(t[m]for t in b)/len(b)-sum(t[m]for t in a)for a,b in shared)
                return round(50*diff/counts[0],2)
            value=[contrast(m)for m in (0,1)]
            null=[]
            if bootstrap:
                # Keep outcomes of both questions and both models together. Permuting
                # mothers within a matched cell gives a reference scale, not causal inference.
                gen=random.Random(631550)
                results=[[],[]]
                totals=[(len(a),len(b),a+b,tuple(map(sum,zip(*(a+b))))) for a,b in shared]
                for _ in range(5000):
                    out=[0,0]
                    for na,nb,pop,total in totals:
                        s=tuple(map(sum,zip(*gen.sample(pop,na))))
                        for m in (0,1):
                            out[m]+=(total[m]-s[m])*na/nb-s[m]
                    for m in (0,1):
                        results[m].append(round(50*out[m]/counts[0],2))
                null=[(z[125],z[4874]) for z in map(sorted,results)]
            print("Matched blind transfer",label,code,"strata",len(shared),"dissent/unanimous",counts,
                  "unmatched dissent",sum(v[j]<6 for v in group)-counts[0],"unanimous minus dissent pp",value,
                  "permutation reference",null)
    return samples


def repeat_contrasts(comparisons,bootstrap=False):
    """Compare restored actions across separate 5.6 Luna screening and release calls.
    Each family contributes four cells. All four comparisons cross the run boundary.
    """
    import random
    def metrics(x,y,truth):
        # The low bit is display order and the high bit is mathematical condition.
        rates=[sum(x[i]==y[i^j] and x[i]!="-"for i in range(4))/4 for j in range(4)]
        a,b,c,d=rates
        condition=(a+b-c-d)/2
        presentation=(a-b+c-d)/2
        interaction=(a-b-c+d)/2
        def margin(z):
            return sum(int(z[i]==truth[i])-int(z[i]==truth[i^2])for i in range(4))/4
        require(condition+interaction==a-c and presentation+interaction==a-b,"Contrast scale")
        return rates+[a-b,a-c,b-d,condition,presentation,interaction,margin(x),margin(y)]
    truth="AABB"
    for x,expected in (("AAAA",(0,0,0)),("AABB",(1,0,0)),("ABAB",(0,1,0)),("ABBA",(0,0,1))):
        require(tuple(metrics(x,x,truth)[7:10])==expected,"Action decomposition")
    require(metrics("BBAA","BBAA",truth)[10:]==[-1,-1] and
            metrics("AABB","ABBA",truth)[7:10]==[0,0,0],"Direction test")
    rows=[]
    for r in comparisons:
        if not r["matched"]:continue
        x,y=r["states"][:2]
        rows.append(dict(v=r["v"],n=r["n"],axis=r["axis"],valid="-"not in x+y,stats=metrics(x,y,r["truth"])))
    print("Repeat agreement: eligible",len(rows),"of",len(comparisons),
          "same / order / condition / both; order cost, condition cost fixed or crossed;",
          "condition, order, interaction; screen and retest net key over sibling")
    def line(label,g,intervals=False):
        if not g:return
        def means(arr):return [round(100*sum(u)/len(arr),3)for u in zip(*(z["stats"]for z in arr))]
        bounds=None
        if bootstrap and intervals and len(g)>=10:
            bins=list(it.fr.partition(g,lambda t:t["v"]).values())
            rng=random.Random(20261231)
            draws=[means([t for a in bins for t in rng.choices(a,k=len(a))])for _ in range(10000)]
            bounds=[(j,v[249],v[9749])for j in (4,5,6,7,8,9)for v in [sorted(d[j]for d in draws)]]
        print("Repeat agreement",label,len(g),means(g),bounds)
    line("invalid never agrees",rows)
    clean=[r for r in rows if r["valid"]]
    line("clean",clean,True)
    for k,g in sorted(it.fr.partition(clean,lambda t:t["v"]).items()):
        line(k,g)
    for k,g in sorted(it.fr.partition(clean,lambda t:t["axis"]).items()):
        line(k,g)
    for k in ("0-2","3","4"):
        line("screen "+k,[t for t in clean if ("0-2" if t["n"]<3 else str(t["n"]))==k])


def repeated_screen(version,bootstrap=False):
    """All editions through version, each new development family once. No extrapolation to rejected items."""
    import random
    from itertools import product
    # Keep the exploratory three editions separate from subsequent checks.
    seen=set()
    family=set()
    comparisons=[]
    for k in range(1,int(version.split(".")[1])+1):
        v="5."+str(k)
        folder=path_for(v)
        ledger=obj(it.TRIAL if k==1 else folder/"iteration.json")
        lock=obj(folder/"candidate.json")
        rows={r["id"]:r for r in lock["items"]if (not r["v5"]if k==1 else r["first"]==v)and r["screen"]}
        db=it.v.material([a for c in ledger["cohorts"]for a in c["families"]])
        jobs=set(product(rows,ORDERS))
        def indexed(arr):
            result={}
            for rec in arr:
                j=rec["job"]
                key=(j["id"],j["order"])
                if key not in jobs:
                    continue
                require(key not in result,"Multiple replies")
                result[key]=rec
            require(set(result)==jobs,"Incomplete repeat "+v)
            return result
        dev=indexed(t for b in ledger["batches"]if b["role"]=="dev"for t in b["records"]if t["job"]["view"]=="full")
        groups=[dev]+[indexed(it.f.read(records_for(v,m)))for m in MODELS]
        def choice(rec):
            r=rec["score"]
            return r["restored"] if r["valid"] else "-"
        for job in sorted(jobs):
            entries=[g[job]for g in groups]
            rowspec=rows[job[0]]
            require(rowspec["split"]=="development" and len({r["job"]["prompt_sha256"]for r in entries})==1,
                    "Repeated development input")
            for rec,m in zip(entries,(it.MODEL,*MODELS)):
                reply=rec["reply"]
                require(reply["model"]==m and reply["effort"]==it.LEVEL and reply["strict"]
                        and reply["agent"] not in seen and reply["prompt_sha256"]==rec["job"]["prompt_sha256"]
                        and bool(rec["score"]["correct"])==(choice(rec)==rowspec["key"]),"Different repeat protocol")
                seen.add(reply["agent"])
            require(it.before(entries[0]["reply"]["started"],lock["locked_utc"])
                    and all(it.before(lock["locked_utc"],r["reply"]["started"])for r in entries[1:]),
                    "Retest order")
        for uid,r in rows.items():
            partner=r["paired_with"]
            require(partner in rows and uid!=partner and rows[partner]["paired_with"]==uid and
                    r["screen"]=="".join(choice(dev[uid,o])for o in ORDERS),"Screen match")
            if uid>partner:
                continue
            name=(r["source"],r["mother"])
            require(name not in family and name==(rows[partner]["source"],rows[partner]["mother"]),"Repeated source")
            family.add(name)
            keys=list(product((uid,partner),ORDERS))
            truth=[rows[u]["key"]for u,_ in keys]
            states=[[choice(t[j])for j in keys]for t in groups]
            grades=[[x==g for x,g in zip(s,truth)]for s in states]
            double=[sum((x[0]and x[1],x[2]and x[3]))for x in grades]
            matched=False
            if r["single_factor"] and partner in db and uid in db and truth[0]!=truth[2]:
                a,i=db[uid]
                b,j=db[partner]
                matched=(i!=j and a==b and a["opening"][i]!=b["opening"][j]and
                         a["gold"][i]==truth[0] and b["gold"][j]==truth[2])
            comparisons.append(dict(v=v,axis=r["primary"],truth=truth,matched=matched,
                                    n=sum(grades[0]),valid="-"not in states[0],
                                    states=states,grades=grades,double=double))
    print("Independent screen repeats","families",len(family),"contexts",len(seen))
    repeat_contrasts(comparisons,bootstrap)
    def summary(group,code):
        g=[t for t in group if t["valid"]]
        print("Repeat",code,"families",len(group),"invalid first",len(group)-len(g),
              "order and double denominators",4*len(g),2*len(g),
              "orders", [sum(sum(a)for a in x)for x in zip(*(t["grades"]for t in g))],
              "doubles",[sum(x)for x in zip(*(t["double"]for t in g))])
    for v,group in sorted(it.fr.partition(comparisons,lambda t:t["v"]).items()):
        summary(group,v)
    clean=[t for t in comparisons if t["valid"]]
    summary(comparisons,"pooled")
    def period(t):
        return "5.1-3" if t["v"] in ("5.1","5.2","5.3") else t["v"]
    strata=it.fr.partition(clean,period)
    for label,group in sorted(strata.items()):
        for n in range(5):
            summary([t for t in group if t["n"]==n],label+" score="+str(n))
    for i,m in enumerate(MODELS,1):
        trans=Counter()
        for t in clean:
            for k,(x,y) in enumerate(zip(t["states"][0],t["states"][i])):
                a,b=t["grades"][0][k],t["grades"][i][k]
                trans["right" if a else "wrong","invalid" if y=="-"else "right" if b else
                      "same wrong" if x==y else "other wrong"]+=1
        print("Screen actions",m,dict(trans))
        def compare(arr):
            # Ignore differences between editions and ties in the four screening calls.
            numerator=0;size=0
            strata=defaultdict(Counter)
            for t in arr:
                strata[t["v"]][t["n"],t["double"][i]]+=1
            for tab in strata.values():
                for (a,x),na in tab.items():
                    for (b,y),nb in tab.items():
                        if a<=b:continue
                        numerator+=na*nb*((x>y)+.5*(x==y))
                        size+=na*nb
            return 100*numerator/size if size else None
        z=compare(clean)
        interval=None
        if bootstrap and z is not None:
            rng=random.Random(20261231)
            bins=list(it.fr.partition(clean,lambda t:t["v"]).values())
            draws=[compare([t for g in bins for t in rng.choices(g,k=len(g))])for _ in range(10000)]
            if None not in draws:
                draws.sort()
                interval=tuple(round(draws[j],3)for j in (249,9749))
        print("Screen rank",m,"within edition, ties half",None if z is None else round(z,3),interval)

        for label,group in sorted(strata.items()):
            # Resample the two items together, at fixed numbers of screened families in each bucket.
            three=[t["double"][i]for t in group if t["n"]==3]
            for name,b in [("0-2",[t["double"][i]for t in group if t["n"]<=2]),
                           ("4",[t["double"][i]for t in group if t["n"]==4])]:
                if not three or not b:
                    continue
                def gap(a,b):
                    return 50*(sum(a)/len(a)-sum(b)/len(b))
                interval=None
                if bootstrap and min(len(three),len(b))>=5:
                    rng=random.Random(20270101)
                    draws=sorted(gap(rng.choices(three,k=len(three)),rng.choices(b,k=len(b)))
                                 for _ in range(10000))
                    interval=tuple(round(draws[j],3)for j in (249,9749))
                print("Repeat gap",m,label,"3 minus",name,len(three),len(b),round(gap(three,b),3),interval)


def screen_check(changes,answers):
    """Describe later outcomes on registered full development pairs. Never reclassify scores."""
    paired={r["id"]:r for r in changes if r["single_factor"] and r["paired_with"]}
    pools=defaultdict(list)
    for u,r in paired.items():
        v=r["paired_with"]
        if u>=v:continue
        group=[r,paired[v]]
        require(paired[v]["paired_with"]==u and r["split"]==paired[v]["split"],"Paired screen")
        bucket="unseen" if r["split"]=="heldout" else "no screen"
        if all(t.get("screen") and len(t["screen"])==2 for t in group):
            require(r["split"]=="development","Holdout screen")
            bucket="invalid" if any("-" in t["screen"] for t in group) else (
                "all four" if all(t["screen"]==2*t["key"] for t in group) else "other valid")
        pools[bucket].extend(group)
    print("Development strata then locked scores. Group, items, both, answers right, invalid")
    for b,g in sorted(pools.items()):
        val=it.pair_counts(g,answers)
        print("Screen",b,len(g),val["both"],val["original"]+val["rotated"],val["invalid"])


def replacement_progress(edition,model,oldrows,rows,prev,current):
    """Account for all outcomes including slow requests. The bounds need no missingness model."""
    gone={r["id"]for r in oldrows}-{r["id"]for r in rows}
    new=[r for r in rows if not r["prior_number"]]
    lost=[r for r in oldrows if r["id"]in gone]
    same=[r for r in rows if r["prior_number"]]
    require(len(new)==len(lost)>0 and len(new)+len(same)==600,"Replacement counts")
    require(all(prev[r["id"]]==current[r["id"]] for r in same),"Changed inherited scores")
    def progress(r):
        d=current.get(r["id"],{})
        passed=sum(int(v["correct"])for v in d.values())
        return int(passed==2),int(len(d)==passed),passed,len(d)
    print("Turnover",edition,model,"counts. Omitted n/both. Incoming n/lower/upper, single correct/submitted. Net bounds.")
    for name,key in [("all",lambda r:"all"),("axis",lambda r:r["primary"]),
                     ("source",lambda r:r["source"]),("split",lambda r:r["split"]),
                     ("pair",lambda r:"single change" if r["single_factor"] else "pair" if r["paired_with"] else "solo"),
                     ("prefix",lambda r:it.fr.bucket(r["chars"])),("width",lambda r:r["width"])]:
        groups=it.fr.partition(lost+new,key)
        for label in sorted(groups,key=repr):
            before=[r for r in lost if key(r)==label]
            after=[r for r in new if key(r)==label]
            n=sum(it.fr.both(prev[r["id"]]) for r in before)
            lo,hi,calls_ok,total=[sum(t)for t in zip((0,0,0,0),*(progress(r)for r in after))]
            print(name,label,len(before),n,len(after),lo,hi,calls_ok,total,lo-n,hi-n)
            if name=="all":
                keep=sum(it.fr.both(prev[r["id"]])for r in same)
                print("Full bounds",keep+lo,keep+hi,"retained",keep,"prior complete",keep+n)
                require(keep+lo<=keep+hi<=600,"Bounds")
    # Compare R after applying the SAME form annotations to both sides.
    # Keep pre-existing and retrospectively annotated forms separate in the ledger.
    def strata(rows):
        return [[r for r in rows if r["primary"]=="R" and bool(r["summary"])==b]
                for b in (True,False)]
    oldr,newr=strata(lost),strata(new)
    for tag,parts,data in [("dropped",oldr,prev),("incoming",newr,current)]:
        for typ,g in zip(("summary","other"),parts):
            rate=it.pair_counts(g,data)
            lo,hi=(sum(it.fr.both(data[r["id"]])for r in g),)*2 if tag=="dropped" else (
                sum(progress(r)[0]for r in g),sum(progress(r)[1]for r in g))
            print("Representation",tag,typ,"n, lower, upper, stable rival, different actions, invalid",
                  len(g),lo,hi,rate["same_rival"],rate["changed"],rate["invalid"])
    if all(oldr) and sum(map(len,oldr))==sum(map(len,newr)):
        # Small-cell standardization only. This is not the expected score of a model on new tasks.
        def hits(g):return sum(it.fr.both(prev[r["id"]])for r in g)
        base=sum(map(hits,oldr))
        composition_only=sum(len(b)*hits(a)/len(a) for a,b in zip(oldr,newr))
        print("R fixed dropped-item rates: observed old, standardized at new counts, change in hits",
              base,round(composition_only,3),round(composition_only-base,3))
    # Each paired item inherits a stratum based on BOTH siblings in development.
    by={r["id"]:r for r in new}
    def partition(r):
        if r["split"]=="heldout":return "held out"
        scored=[r,by[r["paired_with"]]]
        if any("-"in t["screen"]for t in scored):return "screen invalid"
        return str(sum(t["screen"].count(t["key"])for t in scored))+" of 4"
    for label,group in sorted(it.fr.partition(new,partition).items()):
        lo,hi,calls_ok,total=map(sum,zip(*(progress(r)for r in group)))
        print("Screened families",label,len(group),lo,hi,calls_ok,total)


def ordered_prefixes(lock,current):
    """Descriptive single-prompt counts, never select the fastest responses."""
    rows={r["id"]:r for r in lock["items"]}
    print("Matched delta checkpoints. One observation per ordered prompt.",list(MODELS))
    prefix=[]
    for n,j in enumerate(lock["jobs"],1):
        u,o=j["id"],j["order"]
        pair=[current[m]["answers"].get(u,{}).get(o) for m in MODELS]
        if any(v is None for v in pair):
            print("First incomplete common job",n)
            break
        prefix.append((rows[u]["primary"],pair))
        if n%40 and n!=len(lock["jobs"]):
            continue
        q=Counter(tuple(int(v["correct"]) for v in p) for _,p in prefix)
        print("Common",n,"both, first only, second only, neither",
              [q[k] for k in [(1,1),(1,0),(0,1),(0,0)]])
        for ix,m in enumerate(MODELS):
            stats={}
            for axis in ["all",*it.f.AXES]:
                obs=[p[ix] for tag,p in prefix if axis in ("all",tag)]
                stats[axis]=[len(obs),sum(v["correct"] for v in obs),sum(not v["valid"] for v in obs)]
            print(m,"single n, correct, invalid",stats)


def report(lock,questions,current,detail=False,bootstrap=False):
    """Separate counts by model. Only the new calls contribute to the new usage totals."""
    rows=lock["items"]
    cards={q["id"]:q for q in questions}
    print("Structure",targets({r["id"]:r for r in rows}))
    print("Edition",lock["edition"],"reused items",len(lock["reuse"]),"new prompts per model",len(lock["jobs"]))
    # The earlier diagnostic routines take a Boolean inclusion flag with a legacy name.
    relative=[dict(r,v5=bool(r["prior_number"])) for r in rows]
    if detail:
        it.coverage(relative)
        it.surface(relative,questions)
        instruction_profile(questions)
        ordered_prefixes(lock,current)
    for m in MODELS:
        rr=current[m]
        data=rr["answers"]
        print(m,"delta usage",dict(rr["usage"]),"failed attempts",rr["failures"],
              "missing",len(rr["missing"]),rr["missing"][:10])
        print(m,"full pairs only",dict(it.pair_counts(rows,data)))
        if rr["missing"]:
            # A wrong answer on either order already rules out the item.
            # A missing reply on an otherwise perfect item remains undecided.
            for label,subset in (("all",rows),("delta",[r for r in rows if not r["prior_number"]])):
                seen=[data.get(r["id"],{}) for r in subset]
                low=it.pair_counts(subset,data)["both"]
                high=sum(all(v["correct"] for v in pair.values()) for pair in seen)
                require(0<=low<=high<=len(subset),"Inconsistent partial results")
                print("Full bounds",m,label,low,high,"of",len(subset),"observed orders",
                      sum(map(len,seen)),"pending",sum(2-len(p) for p in seen))
            continue
        require(len(data)==600 and all(set(d)==set(ORDERS)for d in data.values()),"Incomplete total")
        print("Mother-weighted",it.fr.by_mother(rows,data))
        if detail:
            it.controlled(relative,data,bootstrap)
            screen_check([r for r in rows if not r["prior_number"]],data)
        print("Group, n, both, one, neither, original, rotated, changed, invalid, same wrong, same rival")
        for k,g in groups_for(rows,detail):
            p=it.pair_counts(g,data)
            print(k,*(p[a]for a in ("n","both","one","neither","original","rotated",
                                    "changed","invalid","same_wrong","same_rival")))
        focus=[r for r in rows if not r["prior_number"]]
        for k,g in (("all",rows),("new",focus),("new heldout",[r for r in focus if r["split"]=="heldout"]),
                    ("single-factor",[r for r in rows if r["single_factor"]]),
                    ("distant",[r for r in rows if (r["distance"]or 0)>=1000])):
            print(k,"pairs and joint success",dict(it.contrast(g,cards,data)))
        for axis in it.f.AXES:
            g=[r for r in focus if r["primary"]==axis]
            print(axis,"new",dict(it.pair_counts(g,data)),dict(it.contrast(g,cards,data)))
    if any(t["missing"]for t in current.values()):
        return
    if detail:
        data={m:current[m]["answers"]for m in MODELS}
        joint_actions(rows,data,bootstrap)
        prior_rivals(rows,data)
        order_evidence(rows,data,bootstrap)
        response_shift(rows,cards,data,bootstrap)
        if lock['edition']=='5.2':
            allowance_audit(cards)
            descent_audit(cards)
    a,b=[current[m]["answers"]for m in MODELS]
    print("Model comparison: n, pass both, only 5.6, only 6, neither, difference in percentage points")
    for label,g in groups_for(rows,False):
        joint=Counter()
        delta={}
        for r in g:
            u=r["id"]
            z,w=int(it.fr.both(a[u])),int(it.fr.both(b[u]))
            delta[u]=w-z
            joint[z,w]+=1
        intervals=it.fr.boot(g,delta) if bootstrap and len(it.fr.partition(g,it.fr.cluster))>=10 else ""
        print(label,len(g),*(joint[p]for p in [(1,1),(1,0),(0,1),(0,0)]),
              round(100*sum(delta.values())/len(g),3),intervals)


def validate_release(log,parent,questions,records,verified,forms,seen,complete,reselect,detail,bootstrap,verbose):
    edition=log["version"]
    folder=path_for(edition)
    dest=folder/"candidate.json"
    require(edition in LOCKS and digest(dest)==LOCKS[edition],"Unknown or changed release")
    lock=obj(dest)
    population=scope(log,verified,forms,parent,questions)
    chosen={r["id"] for r in lock["items"]}
    if reselect:
        require(solve(edition,population[0],limits(log))==chosen,"Reselection")
    require(assemble(log,parent,questions,records,population,chosen,lock["locked_utc"])==lock,
            "Reconstruction changed")
    now=read(dest)
    require(now==[population[1][r["id"]]for r in lock["items"]] and
            it.f.challenge.fingerprint(now)==lock["fingerprint"],"Materialization")
    updated={}
    counts={}
    for m in MODELS:
        replies=read(records_for(edition,m))
        updated[m],counts[m]=join_runs(model_spec(lock,m),now,records[m],replies,seen,complete)
        consume(replies,seen)
        if verbose and detail:
            prior=list(base_rows(parent,questions).values())
            replacement_progress(edition,m,prior,lock["items"],inherited(records[m]),counts[m]["answers"])
        if verbose and not counts[m]["missing"]:
            print("Lineage",m)
            composition(parent["items"],lock["items"],inherited(records[m]),
                        counts[m]["answers"],edition,bootstrap)
            if detail:
                drift_study(prior,lock["items"],inherited(records[m]),counts[m]["answers"],bootstrap)
                fixed_mix(prior,lock["items"],inherited(records[m]),counts[m]["answers"],bootstrap)
    if verbose:
        if detail:
            hidden_fields(now)
        if detail and all(not c["missing"] for c in counts.values()):
            repeated_screen(edition,bootstrap)
            blind_transfer(edition,bootstrap)
            entry_results(lock['items'],{m:counts[m]['answers'] for m in MODELS})
            split_account(edition,population[0],chosen,{m:counts[m]["answers"]for m in MODELS},bootstrap)
            joint_turnover(prior,lock["items"],{m:inherited(records[m])for m in MODELS},
                           {m:counts[m]["answers"]for m in MODELS})
            alternative_appeal(edition,log,lock["items"],now,{m:counts[m]["answers"]for m in MODELS},bootstrap)
            masked_ceiling(edition,lock["items"],now,{m:counts[m]["answers"]for m in MODELS})
        if detail and reselect:
            screen_frontier(population[0],limits(log),chosen)
            if int(edition.split('.')[1])>=3:
                rows,panels=retention_frontier(edition)
                if all(not c["missing"] for c in counts.values()):
                    describe_retirement(edition,rows,panels,records,updated)
        if detail and reselect and all(not c["missing"] for c in counts.values()):
            selection_study(edition,population[0],limits(log),chosen,records,updated)
        report(lock,now,counts,detail,bootstrap)
    return lock,now,updated


def state(version,cache=None,exhaustive=False,reselect=False,detail=False,
          bootstrap=False,ready=False,complete=False,verbose=True):
    previous_name(version)
    last=int(version.split(".")[1])
    locked=(path_for(version)/"candidate.json").exists()
    require(locked or not complete,"Release missing")
    identity=historical()
    prior=last>2 or locked or ready
    if prior:
        parent,questions,sources,seen=initial(cache)
    else:
        parent=questions=sources=None
        seen=set()
    for n in range(2,last+1):
        edition="5."+str(n)
        log=obj(path_for(edition)/"iteration.json")
        require(log["version"]==edition,"Version in ledger")
        strict=ready or n<last or locked
        verified=validate_iteration(log,identity,seen,cache,strict,exhaustive)
        extra,cost=annotations(log,verified,strict)
        if verbose and n==last:
            print(edition,"source families",len(verified[0])//2,"independent shape ratings",len(extra),dict(cost))
            it.results(log,verified,detail)
            if detail:
                contrast_cues(log)
                print("Parent formats")
                instruction_profile(it.f.read(path_for(previous_name(edition))/"candidate.json"))
                print("Proposed formats")
                instruction_profile([it.card(a,i) for a,i in verified[0].values()])
                if edition=="5.2":
                    feedback_profile(log)
                elif edition=="5.3":
                    contingent_routes(log)
                    decision_evidence(log)
                review_profile(log,verified,extra)
        if n==last and not locked:
            if ready:
                rows,_,_=scope(log,verified,extra,parent,questions)
                if verbose:
                    print("Eligible pool",len(rows),targets(rows))
            return log,parent,questions,sources,verified,extra
        # Review-only inspection of an open draft may overlap its parent's two delta runs.
        # Choosing or reconstructing any child always requires both parent ledgers in full.
        reviewing_child=(n+1==last and not (locked or ready or complete))
        parent,questions,sources=validate_release(log,parent,questions,sources,verified,extra,seen,
               complete or (n<last and not reviewing_child),reselect,detail,bootstrap,verbose and n==last)
        if reviewing_child and verbose:
            print("Draft inspection only. Parent responses on file", {m:len(t) for m,t in sources.items()})
    return parent,questions,sources,seen


def observed_blocks(last,cache=None):
    """A descriptive snapshot only. No lineage records are produced from partial logs."""
    require(1<=last<=12,"Block index")
    log=obj(it.TRIAL)
    verified=it.verify(log,cache)
    lock,questions=it.check_lock(log,verified)
    seen=set(verified[-1])
    meta=it.six_spec(lock,questions,seen)
    refs=base_rows(lock,questions)
    ids={j["id"]for j in lock["jobs"] if j["block"]<=last}
    subset=[r for r in lock["items"] if r["id"] in ids]
    require(len(subset)==len(ids)==50*last,"Block size")
    out={}
    for plan in (lock,meta):
        model=plan["model"]
        ledger=read(records_for(lock["edition"],model))
        data=it.check_results(plan,questions,seen,ledger)["answers"]
        consume(ledger,seen)
        require(all(set(data.get(u,{}))==set(ORDERS) for u in ids),"Block not fully observed")
        out[model]={u:data[u]for u in ids}
    print("Prespecified order through block",last,len(ids),"complete questions, descriptive only")
    return subset,[refs[r["id"]]for r in subset],out



PERTURB_AUDIT=(
    # The two tuples use model order 5.6, 6. Each row is original, simple, hard.
    {
        "presentation":((1002,1206,1695,1712),(1002,1695,2175,3155),(267,554,757,1002,2675,3194)),
        "algebra":((2417,),(),(246,555,1020,1712,3157)),
        "reference":((),(),(981,)),
        "interpretation":((2194,),(2194,),(969,2194)),
        "miss":((246,976,3136),(734,1694,2436),(734,987,1695,1697,2673,3136)),
    },
    {
        "presentation":((1206,1712),(1206,1695),(554,987,1695,2675)),
        "algebra":((2417,),(2417,),(246,555,3157)),
        "reference":((),(),(981,)),
        "interpretation":((),(),(567,969)),
        "miss":((506,528),(246,),(16,1002,2673)),
    },
)


def perturb_sensitivity(archive,bootstrap=False):
    """Retrospective annotation, only for the two pinned releases. No input to panel scores."""
    kinds=("original","simple","hard")
    rows=[[r for r in data if r["job"]["id"].startswith("perturb:")] for data in archive]
    if any(len(group)!=213 or any("score" not in r for r in group)for group in rows):return
    pin=signature(sorted((r["model"],r["job"]["id"],r["reply_hash"],r["score_hash"])
                         for group in rows for r in group))
    require(pin=="f4fbff6bf4f49051888a45061ffb16b235c1b50040c12ec21762c82484ba64c9",
            "Retrospective annotations only apply to the original 426 answers")
    data=[]
    for model,group,notes in zip(MODELS,rows,PERTURB_AUDIT):
        q={}
        for r in group:
            _,kind,n=r["job"]["id"].split(":")
            key=(int(n),kinds.index(kind))
            require(r["model"]==model and key not in q,"Expected paired archive order")
            q[key]="credited" if r["score"]["correct"] else None
        for reason,lists in notes.items():
            for j,ids in enumerate(lists):
                for n in ids:
                    require(q[n,j] is None,"Annotation overlap or change in official grade")
                    q[n,j]=reason
        require(all(q.values()) and len(q)==213,"Unexplained miss")
        print("Perturb annotations",model,{k:[sum(z==k and col==j for (_,col),z in q.items())
              for j in range(3)]for k in sorted(set(q.values()))})
        data.append(q)
    require(data[0].keys()==data[1].keys(),"Missing matched answer")
    fixed={"credited","presentation","algebra"}
    excluded={513,567,969,981,2194}
    for style,accept,omit in (("unaltered",{"credited"},set()),("equivalent",fixed,set()),
                              ("equivalent plus reference",fixed|{"reference"},set()),
                              ("equivalent, remove flagged triples",fixed,excluded)):
        ids=sorted({n for n,_ in data[0]}-omit,key=str)
        assert len(ids)==71-len(omit)
        trials=[{n:tuple(int(q[n,j]in accept)for j in range(3))for n in ids}for q in data]
        controls=[n for n in ids if all(all(t[n][:2])for t in trials)]
        missed=sorted(n for n in controls if all(not t[n][-1]for t in trials))
        print("Perturb sensitivity",style,len(ids),"joint controls",len(controls),"both hard misses",missed)
        for model,t in zip(MODELS,trials):
            eligible=[n for n in ids if all(t[n][:2])]
            print("  ",model,"by form",list(map(sum,zip(*t.values()))),
                  "all / controls",sum(t[n][2]for n in eligible),len(eligible),
                  "hard gain and loss vs original",
                  [sum(t[n][2]-t[n][0]==s for n in ids)for s in (1,-1)])
        if bootstrap:
            import numpy as np
            x=np.array([[t[n][2]-t[n][0]for t in trials]for n in ids])
            draws=np.random.default_rng(20261231).integers(0,len(x),(10000,len(x)))
            s=100*x[draws].mean(axis=1)
            print("  hard minus original",np.round(100*x.mean(axis=0),3).tolist(),
                  "intervals",np.round(np.sort(s,axis=0)[[249,9749]].T,3).tolist())


def triple_check(jobs,checks,bootstrap=False):
    """Original, simple and hard variants remain one unit. No reading of model rationale."""
    from statistics import mean
    kinds=("original","simple","hard")
    ids=sorted(u for u in jobs if u.startswith("perturb:"))
    if not ids or not all(set(ids)<=b.keys()for b in checks):
        return
    groups=defaultdict(dict)
    for u in ids:
        _,k,n=u.split(":")
        assert k in kinds and k not in groups[n]
        groups[n][k]=u
    matched=Counter()
    all_rows=[]
    for n,v in groups.items():
        require(set(v)==set(kinds) and len({jobs[u]["cluster"]for u in v.values()})==1,"Triple split")
        if not all(jobs[u]["compare"]for u in v.values()):continue
        states=[tuple(int(b[v[k]]["correct"])for k in kinds)for b in checks]
        all_rows.append(states)
        for label,pred in (("all",lambda t:True),("both controls correct in both models",lambda t:all(t[:2]))):
            if all(map(pred,states)):
                matched[label,tuple(t[-1]for t in states)]+=1
    assert len(all_rows)==71
    for scope in sorted({s for s,_ in matched}):
        print("Joint triples",scope,"both hard, 5.6 only, 6 only, neither",
              [matched[scope,z]for z in ((1,1),(1,0),(0,1),(0,0))])
    for idx,ref in ((0,"original"),(1,"simple")):
        diffs=[[t[2]-t[idx]for t in states]for states in all_rows]
        pct=[round(100*mean(v),3)for v in zip(*diffs)]
        transfers=[dict(sorted(Counter(col).items()))for col in zip(*diffs)]
        limits=None
        if bootstrap:
            import numpy as np
            x=np.array(diffs,dtype=float)
            a=np.random.default_rng(20261231).integers(0,len(x),(10000,len(x)))
            samples=x[a].mean(axis=1)*100
            samples=np.column_stack([samples,samples[:,1]-samples[:,0]])
            limits=np.round(np.sort(samples,axis=0)[[249,9749]].T,3).tolist()
        print("Hard minus",ref,"all matched families",len(diffs),pct,"changes",transfers,
              "intervals by model and difference",limits)


def split_task_gaps(target,label,metric,catalog,jobs,internal,external):
    """Sensitivity to internal screening and case weights. External records do not change."""
    from statistics import mean
    from math import isclose
    def avg(data):
        require(data,"Empty split")
        return tuple(map(mean,zip(*data.values())))
    def equal_cluster(data,cluster):
        grouped=defaultdict(dict)
        for k,p in data.items():
            grouped[cluster(k)][k]=p
        return avg({name:avg(a) for name,a in grouped.items()}),len(grouped)
    def gap(out,ins):
        return [round((a-b)*100,3)for a,b in zip(out,ins)]
    def level(x):
        return [round(z*100,3)for z in x]
    def mother(k):
        return it.fr.cluster(catalog[k])
    ext=avg(external)
    internal_mean,ni=equal_cluster(internal,mother)
    external_mean,ne=equal_cluster(external,lambda k:jobs[k]["cluster"])
    parts=it.fr.partition(list(internal),lambda k:catalog[k]["split"])
    require(set(parts)=={"development","heldout"},"Unexpected split")
    dev,hold=parts["development"],parts["heldout"]
    require(not set(map(mother,dev))&set(map(mother,hold)),"Cross-split family")
    def subset(ids):return avg({k:internal[k]for k in ids})
    d,h=subset(dev),subset(hold)
    for a,b,m in zip(d,h,avg(internal)):
        require(isclose((a*len(dev)+b*len(hold))/len(internal),m,abs_tol=1e-12),"Split means")
    print("External sensitivity",target,label,metric,"outside",level(ext),"development",len(dev),
          level(d),"heldout",len(hold),level(h),"gaps all/dev/held/equal-family",
          gap(ext,avg(internal)),gap(ext,d),gap(ext,h),gap(external_mean,internal_mean),
          "equal-family inside/outside",ni,ne,level(internal_mean),level(external_mean))
    # Same source, principal judgment and number of options. Standardize to pooled
    # internal frequencies only on cells present on both sides of the split.
    def stratum(k):
        r=catalog[k]
        return r["source"],r["primary"],r["width"]
    a,b=(it.fr.partition(ids,stratum)for ids in (dev,hold))
    common=sorted(set(a)&set(b))
    na,nb=(sum(len(g[k])for k in common)for g in (a,b))
    if not common:
        print("Unshared support",target,label,metric)
        return
    def standardized(g):
        w={k:len(a[k])+len(b[k])for k in common}
        cells={k:subset(g[k])for k in common}
        return tuple(sum(w[k]*cells[k][j]for k in common)/(na+nb)for j in range(2))
    sc,sh=standardized(a),standardized(b)
    print("Split support",target,label,metric,"cells",len(common),"items",na,nb,"standardized dev/held",
          level(sc),level(sh),"held minus dev",gap(sh,sc),"gaps",gap(ext,sc),gap(ext,sh))


def paired_task_gaps(spec,rows,records,available,bootstrap=False):
    """Report only complete panels. Resample paired model contrasts within each study."""
    from statistics import mean
    import random
    jobs=spec["jobs"]
    raw=[inherited(records[m])for m in MODELS]
    checks=[available[m]for m in MODELS]
    triple_check(jobs,checks,bootstrap)
    def grouped(data,cluster):
        b=defaultdict(list)
        for k,(lo,hi)in data.items():
            b[cluster(k)].append(hi-lo)
        return b
    def stats(data):
        a,b=map(mean,zip(*data.values()))
        return a,b,b-a
    def sample(b,seed):
        rng=random.Random(seed)
        sums=[sum(z)for z in b.values()]
        sizes=list(map(len,b.values()))
        k=len(sizes)
        for _ in range(10000):
            ind=rng.choices(range(k),k=k)
            yield sum(sums[i]for i in ind)/sum(sizes[i]for i in ind)
    def percent(numbers):return [round(100*x,3)for x in numbers]
    scopes=(
        ("R","perturb-hard","correct",lambda u,s:u.startswith("perturb:hard:")),
        ("R","graph","correct",lambda u,s:s.startswith("graph.")),
        ("C","construct","correct",lambda u,s:s=="mc"),
        ("B","process-math","correct",lambda u,s:s.startswith("process.math.")),
        ("P","chain","viable",lambda u,s:s.startswith("chain.")),
        ("P","chain","correct",lambda u,s:s.startswith("chain.")),
        ("AoPS","aime25+26","correct",lambda u,s:s.startswith(("aime25.","aime26."))),
        ("AoPS","m500","correct",lambda u,s:s.startswith("m500.")),
        ("HLE","university","correct",lambda u,s:s.startswith("tqa.")),
        ("analysis","ocw","correct",lambda u,s:s in ("ocw.math","ocw.symbolic")),
        ("analysis","university","correct",lambda u,s:s.startswith("tqa.")),
        ("Lean","mini-start","correct",lambda u,s:s.startswith("mini.")and s!="mini.state"),
        ("Papers","papers","correct",lambda u,s:s=="lmb.february"),
        ("B","papers","correct",lambda u,s:s=="lmb.february"),
    )
    catalog={r["id"]:r for r in rows}
    print("Paired contrasts in pp. Each rate pair is 5.6 then 6. Intervals apply to the difference of paired changes.")
    for target,label,metric,keep in scopes:
        requested={u for u,j in jobs.items()if keep(u,j["stratum"])}
        require(requested,"Unknown external comparison")
        if not all(requested<=set(model)for model in checks):
            continue
        aligned=sorted(u for u in requested if jobs[u]["compare"])
        internal={r["id"]:tuple(mean(int(m[r["id"]][o]["correct"])for o in ORDERS)for m in raw)
                  for r in rows if (target in (r["primary"],r["source"]) or
                                    target=="analysis" and "".join(r["subject"].casefold().replace("_"," ").split())=="analysis")}
        external={u:tuple(int(m[u][metric])for m in checks)for u in aligned}
        i=grouped(internal,lambda u:it.fr.cluster(catalog[u]))
        e=grouped(external,lambda u:jobs[u]["cluster"])
        inside=stats(internal)
        outside=stats(external)
        sep=tuple(y-x for x,y in zip(inside,outside))
        require(abs(sep[1]-sep[0]-sep[2])<1e-10,"Unpaired differences")
        interval=None
        if bootstrap and min(len(i),len(e))>=10:
            draws=sorted(b-a for a,b in zip(sample(i,20261229),sample(e,20261230)))
            interval=percent((draws[249],draws[9749]))
        print("Paired gap",target,label,metric,"n",len(internal),len(external),"groups",len(i),len(e),
              "inside",percent(inside),"outside",percent(outside),"gaps,difference",percent(sep),"interval",interval)
        split_task_gaps(target,label,metric,catalog,jobs,internal,external)


def external_contrast(lock,records,bootstrap=False):
    """Apply the unchanged 5.1 mapping to a complete internal release. No external calls."""
    import iteration_external as ext
    rows=lock["items"]
    require(len(rows)==600,"Complete internal selection needed")
    available={}
    perturb_rows=[]
    called=set()
    for model in MODELS:
        require(len(records[model])==1200,"Complete internal result needed for both models")
        for _,rec in records[model].values():
            called.add(rec["reply"]["agent"])
    for model in MODELS:
        spec,base,_=ext.load_study(None,model==it.SIX)
        require(spec["model"]==model and spec["effort"]==it.LEVEL,"External model mismatch")
        outside=ext.archive_rows(spec)
        perturb_rows.append([r for r in outside if r["job"]["id"].startswith("perturb:")])
        require(not any(t.get("agent") in called for row in outside for t in
                        row.get("failures",[])+([row["reply"]] if "reply" in row else [])),
                "Internal and external sessions overlap")
        checked=ext.checked(spec,base,outside)
        ready={k for k,b in ext.completed(spec,base,checked).items() if not b["missing"]}
        ids={j["id"] for k,b in ext.batches(spec).items() if k in ready for j in b}
        usable={k:v for k,v in checked.items() if k[2] in ids}
        print("Frozen external mapping",lock["edition"],model,"complete panels",sorted(ready))
        require("pilot" in ready,"Pilot has not finished")
        ext.gaps(spec,usable,rows,inherited(records[model]),bootstrap)
        available[model]={u:v["score"] for (m,kind,u,_),v in checked.items()
                          if m==model and kind=="answer" and "score" in v}
    paired_task_gaps(spec,rows,records,available,bootstrap)
    perturb_sensitivity(perturb_rows,bootstrap)
    left,right=[available[m] for m in MODELS]
    for name in ("m500","graph","chain","mc","ocw","aime25","aime26"):
        common=sorted(u for u in left.keys()&right.keys() if ext.name(u)==name)
        hits=Counter((int(left[u]["correct"]),int(right[u]["correct"])) for u in common)
        if common:
            print("All overlapping graded IDs including partial panels, descriptive",name,len(common),
                  [hits[p] for p in [(1,1),(1,0),(0,1),(0,0)]])


def early_reviews(version,cache,exhaustive,detail):
    """Replay the unbound source pool. No released item is selected or scored."""
    from cycle_proofs import REGISTERED
    identity=historical()
    seen=set()
    for n in range(2,int(version.split(".")[-1])):
        edition="5."+str(n)
        old=obj(path_for(edition)/"iteration.json")
        require(old["version"]==edition and
                {g["name"]:signature(g["families"])for g in old["cohorts"]}==REGISTERED[edition],
                "Historical source pool")
        for g in old["cohorts"]:
            for a in g["families"]:
                identity[0].add(it.family_key(a))
                identity[1].add(a["name"])
        seen.update(r["reply"]["agent"]for b in old["batches"]for r in b["records"]if "reply"in r)
        seen.update(r["agent"]for ev in old["reviews"]for r in ev["replies"])
        seen.update(r["agent"]for ev in old.get("inner_probe",{}).get("runs",{}).values()for r in ev["replies"])
    log=obj(path_for(version)/"iteration.json")
    checked=validate_iteration(log,identity,seen,cache,exhaustive=exhaustive,preview=True)
    extra,usage=annotations(log,checked)
    if any("reply" in r for b in log["batches"] for r in b["records"]):
        limits(log)
    print(version,"unbound source pool",len(checked[0])//2,"families, shape ratings",len(extra),dict(usage))
    it.results(log,checked,detail)
    if detail:
        review_profile(log,checked,extra)
        for a in (a for g in log["cohorts"]for a in g["families"]):
            print("Draft cues",a["name"],cue_flags(a),instruction_risk(it.card(a,0))["response"])


def check_drafts(cache=None):
    """Replay the initial reserve before any registration or response was made."""
    import json
    from itertools import permutations
    from cycle_proofs import check_draft,REGISTERED
    require(__debug__,"Use Python with assertions enabled")
    data=obj(path_for("5.4")/"drafts.json")
    require(data["status"]=="unreviewed" and data["before_screens"] and
            data["digest"]==signature({k:v for k,v in data.items()if k!="digest"})==
            "48aa0f7b1b2f2132fe68b9d03d800fe87a10156b9d6de65b9c04eac354f1bbd2","Draft checksum")
    keys,names=historical()
    for edition in ("5.2","5.3"):
        log=obj(path_for(edition)/"iteration.json")
        for g in log["cohorts"]:
            require(REGISTERED[edition][g["name"]]==signature(g["families"])==g["fingerprint"],
                    "Earlier candidates changed")
            for a in g["families"]:
                names.add(a["name"])
                keys.add(it.family_key(a))
    require(signature([(g["name"],g["fingerprint"])for g in log["cohorts"]])==data["previous_groups"],
            "Different 5.3 cohorts")
    prev=data["earlier"]
    require(prev["digest"]=="f5dd9e6800d14310c5e8a56e5f2cbd7f06d96192cfa4d5c0b1a2c5abdc8b4465"
            and signature(data["families"][:prev["family_count"]])==prev["items"],"Original reserve items")
    step=data["after_five"]
    require(step["digest"]=="3a663522c81c8fa85bbee2b7f1004901b0aa174524c66aa3c23847e279ff339b"
            and signature(data["families"][:step["family_count"]])==step["items"],"Reserve changed")
    step=data["after_six"]
    require(step["digest"]=="bbddd887bc52d48fe6ff14bc201b5888f6085907c423ed45f1fabb189e01fd42"
            and signature(data["families"][:step["family_count"]])==step["items"],"Reserve changed")
    step=data["after_seven"]
    require(step["digest"]=="9ccbd2db302b6b20da95efc8400a82766a959149d6ab5f84fca902f32486f0e9"
            and signature(data["families"][:step["family_count"]])==step["items"],"Reserve changed")
    scan=data["similarity"]
    require(digest(json.dumps(data["families"],ensure_ascii=False,separators=(",",":")))==scan["items"]
            and not any(t["hits"] for t in scan["result"].values()),"Saved comparison record")
    print("Original pre-review snapshot. Historical similarity screen on file, documents",scan["count"])
    for a in data["families"]:
        key=it.family_key(a)
        tag=a["name"]
        require(key not in keys and tag not in names and not cue_flags(a),"Reuse or action cue "+tag)
        keys.add(key)
        names.add(tag)
        it.check_family(a,cache,check_draft)
        spec={k:v for k,v in a.items()if k not in ("gold","rival","preference_evidence")}
        require(not instruction_risk(it.card(a,0))["response"],"Old response format")
        menu=a["options"]
        for order in permutations(menu):
            labels=dict(zip(menu,order))
            items={k:menu[h]for k,h in labels.items()}
            for flip in (1,-1):
                actual=check_draft(dict(spec,options=items,opening=a["opening"][::flip]))
                require("".join(labels[k]for k in actual)==a["gold"][::flip],"Answer audit "+tag)
        print(tag,a["intent"],a["split"],len(it.card(a,0)["prefix"]))


def screen_capacity(log,verified,forms,parent,questions):
    """Structural feasibility only. Missing answers never become scores or lock inputs."""
    import numpy as np
    from scipy.optimize import milp,Bounds,LinearConstraint
    from scipy.sparse import coo_matrix
    db,votes,answers=verified[:3]
    for uid,(a,i) in db.items():
        require(all(set(votes[role,uid])==set(it.RATERS) for role in ("blind","audit")),
                "Finish independent reviews before checking capacity")
        if it.v.adjudicate(a,votes)["eligible"]:
            require(uid in forms and "?" not in "".join(forms[uid]),"Incomplete type rating")
    old=base_rows(parent,questions)
    rows,_,panels=structural(log,verified,old,{q["id"]:q for q in questions},forms,capacity=True)
    bounds=limits(log)
    require("screen_mix" in bounds,"Design has no screening ceiling")
    fresh={u:r for u,r in rows.items() if not r["prior_number"]}
    blocks=Counter()
    states={}
    for uid,r in fresh.items():
        mate=r["paired_with"]
        if uid>mate:
            continue
        a,b=r["screen"],fresh[mate]["screen"]
        if r["split"]=="heldout":
            require(a is b is None,"Leaked holdout")
            state="holdout"
        elif "-" in (a or "")+(b or ""):
            state="invalid"
        elif len(a or "")+len(b or "")<4:
            state="open"
        elif a==2*r["key"] and b==2*fresh[mate]["key"]:
            state="four"
        else:
            state="other"
        blocks[r["primary"],state]+=1
        states[uid]=states[mate]=state
    print("Screen capacity in pairs. No selection or scores for missing responses.")
    labels=("holdout","open","invalid","four","other")
    print("Axis",*labels)
    for k in it.f.AXES:
        print(k,*(blocks[k,label] for label in labels))
    print("Panel attrition",Counter(h.get("omit") or ("pass" if h["eligible"] else "review") for h in panels))
    # Keep all fixed constraints. Unfinished screens have no easy-pair penalty yet.
    # The second bound excludes every open family, even when one wrong reply is known.
    for name,include_pending in (("optimistic",True),("completed-only",False)):
        idx={u:j for j,u in enumerate(rows)}
        active=[include_pending or states.get(u)!="open" for u in rows]
        js,ks,ws,lo,hi=[],[],[],[],[]
        for j,(eq,lower,upper) in enumerate(constraints(rows,bounds)):
            lo.append(lower)
            hi.append(upper)
            for k,w in eq.items():
                js.append(j)
                ks.append(k)
                ws.append(w)
        mat=coo_matrix((ws,(js,ks)),shape=(len(lo),len(rows))).tocsc()
        limits01=Bounds(0,np.array(active,dtype=int))
        mask=np.array([int(u in fresh) for u in rows])
        def bound(coefficients):
            r=milp(coefficients,integrality=np.ones(len(idx)),bounds=limits01,
                   constraints=LinearConstraint(mat,lo,hi),options={"mip_rel_gap":0.0})
            if r.status==2:
                return None
            require(r.success and abs(r.fun-round(r.fun))<1e-6,"Indeterminate feasibility")
            return round(r.fun)
        largest=bound(-mask)
        if largest is None:
            print("Structural capacity",name,"infeasible")
            continue
        smallest=bound(mask)
        need=bound(np.array([int(states.get(u)=="open") for u in rows]))
        print("Structural capacity",name,"min/max changed items",smallest,-largest,
              "minimum unfinished items needed",need)


def route_tables(fixed,actions,menus,target,verbose=False):
    """All continuations, with the first action committed before the two menus separate."""
    from itertools import combinations
    colors="abcdef"
    def children(s):return [s.replace(c,"")for c in s]
    quads=["".join(x)for x in combinations(colors,4)]
    assert len(actions)==3 and len(menus)==2 and all(len(set(m))==2 for m in menus)
    assert set(actions).isdisjoint(fixed) and len(set(actions))==3
    def plans(t):
        known=set(fixed)|{t}
        savings={u:65-(1+sum(13 if x in known else 16 for x in children(u)))for u in quads}
        assert all(g>=0 for g in savings.values())
        possible=[{},{}]
        for count in range(4):
            for choice in combinations(quads,count):
                # Derive the final numerical certificate by the actual recursion.
                four={q:(65-savings[q] if q in choice else 65) for q in quads}
                five={c:1+sum(four[z] for z in children(colors.replace(c,"")))for c in colors}
                for m,menu in enumerate(menus):
                    total=1+sum(five[c] if c in menu else 326 for c in colors)
                    reduced=1957-sum(savings[z]*sum(c not in z for c in menu)for z in choice)
                    assert total==reduced
                    possible[m][choice]=total
        # A skipped five-colour update never helps. Both legal entries may be written.
        assert all(len(g)==576 for g in possible)
        return possible
    tables={x:plans(x)for x in actions}
    best={x:tuple(min(v.values())for v in z)for x,z in tables.items()}
    # A fixed four-colour table must work whichever of the two menus arrives.
    static={x:min(max(left[k],right[k])for k in left)for x,(left,right)in tables.items()}
    viable=[{x for x in actions if best[x][i]<=target}for i in (0,1)]
    win=viable[0]&viable[1]
    require(all(len(t)==2 for t in viable)and len(win)==1,"A branch alone cannot settle the choice")
    require(min(static.values())>target,"A single continuation already suffices")
    start=next(iter(win))
    examples=[sorted(k for k,v in z.items()if v<=target)for z in tables[start]]
    assert not set(examples[0])&set(examples[1])
    if verbose:print("Adapted table",sorted(fixed),menus,"bounds",best,"fixed",static,"start",start,
          "plans",[(len(a),a[0])for a in examples])
    return start


def route_families():
    """Same facts and two openings. Separate development vignettes, no release credit."""
    source=obj(path_for("5.6")/"iteration.json")
    mother=next(a for g in source["cohorts"]for a in g["families"]if a["name"]=="ramseyfiles")
    opening=["The fourth certified triple is "+t+"." for t in ("bce","bde")]
    statement=("We are certifying a bound on the size of a complete graph without a monochromatic "
               "triangle. Edge colours are a,b,c,d,e,f. The certificate is a table indexed by "
               "palettes, written in alphabetical order.")
    common=[
        "For any palette T an entry H(T) is an upper bound on the number of vertices in a subset "
        "using only colours in T. A vertex's neighbours reached in colour i cannot be joined by "
        "edges of colour i. Thus to update T write one plus the sum of H(T minus i) over i in T. "
        "This is the only update rule. The defaults at sizes three, four and five are 16, 65 "
        "and 326 respectively.",
        "The local hypothesis in this problem is that in a subset using at most three colours "
        "no vertex has more than four neighbours of any one colour in that subset. "
        "This allows the bound 13 for a triple. The format credits it only to named triples "
        "with a certificate. In addition to the fourth named in the opening, abc, acd and ace "
        "have been certified. One further triple is to be certified.",
        "That last triple must be entered before a notice arrives. A notice ab permits updates "
        "to the two five-colour palettes omitting a and omitting b, respectively. A notice ae "
        "permits the two omitting a and omitting e instead. After receiving the notice, update "
        "at most three distinct four-colour palettes, then both permitted five-colour palettes, "
        "then the full set once. An unwritten entry retains its default even if its children "
        "improved. Each written entry can be used by every parent that needs it. "
        "Success means the resulting six-colour bound is at most 1942."
    ]
    def family(tag,axis,task,opts,gold):
        return dict(name="table"+tag,source=mother["source"],problem_id=mother["problem_id"],
            subject=mother["subject"],split="development",intent=axis,problem=statement,
            opening=opening,history=common,task=task,options=dict(zip("ABC",opts)),gold=gold,
            preference_evidence="")
    return [
        family("north","R",
            "The last triple was bcf. A stored state describes exactly two four-colour entries "
            "to be updated. We wish to group states under a common code. Which pair can share "
            "a code while still recovering the exact final bound for either notice, if we "
            "stop at those two updates or add the same third entry absent from both states?",
            ["Group {abcf,bcde} with {acde,acdf}.",
             "Group {acdf,bcde} with {bcef,cdef}.",
             "Group {bdef,bcde} with {abcd,acde}."],"BC"),
        family("east","C",
            "The last triple was bcf and the notice is ae. Which three entries can be used "
            "together as the four-colour part of a successful certificate?",
            ["Enter abcd,bcdf,bdef.","Enter abcf,bcdf,cdef.","Enter acdf,bcdf,bcef."],"CA"),
        family("south","B",
            "The last triple was bcf and the notice is ae. A draft asserts success. It records "
            "bcdf and two other distinct four-colour updates but has lost their exact names. "
            "Which assurance by itself is enough to justify the assertion for every possible "
            "pair of lost names consistent with it?",
            ["Both are in {abcd,acdf,bcef}.","Both are in {abcd,abcf,bdef}.",
             "Both are in {abcf,bcef,bdef}."],"AB"),
        family("west","P",
            "Choose the last triple now. Which commitment lets you finish successfully "
            "whichever notice arrives, with all subsequent entries still at your discretion?",
            ["Certify the triple bcf.","Certify the triple ade.","Certify the triple bdf."],"AC")
    ]


def route_math(families):
    from itertools import combinations,permutations
    import re
    def kids(x):return [x.replace(t,"")for t in x]
    def value(selection,x,h,m):
        require(len(set(selection))==len(selection)<=3 and
                all(len(set(q))==4 and "".join(sorted(q))==q and set(q)<=set("abcdef")
                    for q in selection),"Bad palette")
        known={"abc","acd","ace",x,h}
        assert len(known)==5
        four={q:1+sum(13 if t in known else 16 for t in kids(q))for q in selection}
        return 1+sum(326 if c not in m else 1+sum(four.get(q,65)for q in kids("abcdef".replace(c,"")))
                     for c in "abcdef")
    for i,h in enumerate(("bce","bde")):
        for f in families:
            assert f["opening"][i]=="The fourth certified triple is "+h+"."
            mode=f["intent"]
            if mode=="P":
                order=[q.split()[-1][:-1]for q in f["options"].values()]
                goal=route_tables({"abc","acd","ace",h},order,("ab","ae"),1942,False)
            def ok(text):
                words=re.findall(r"\b[a-f]{4}\b",text)
                if mode=="R":
                    u,v=words[:2],words[2:]
                    assert len(u)==len(v)==2
                    more=[[]]+[[y]for y in map("".join,combinations("abcdef",4))if y not in u+v]
                    return all(value(u+w,"bcf",h,m)==value(v+w,"bcf",h,m)
                               for w in more for m in ("ab","ae"))
                if mode=="C":
                    assert len(words)==3
                    return value(words,"bcf",h,"ae")<=1942
                if mode=="B":
                    assert len(set(words))==3
                    vals=[value(("bcdf",)+c,"bcf",h,"ae")for c in combinations(words,2)]
                    require(min(vals)<=1942,"One easy rejection")
                    return max(vals)<=1942
                assert mode=="P"
                return text.split()[-1][:-1]==goal
            for p in permutations(f["options"]):
                require([k for k in p if ok(f["options"][k])]==[f["gold"][i]],"Nonunique "+f["name"])
            print("Matched target",mode,i,f["gold"][i])


def route_packets():
    from copy import deepcopy
    families=route_families()
    route_math(families)
    db=it.v.material(families)
    hidden=deepcopy(db)
    for a,_ in hidden.values():
        a.update(intent="UNSHOWN",gold="XX",preference_evidence="UNSHOWN")
    work=[]
    for i,u in enumerate(sorted(db)):
        for rater in it.RATERS:
            code="match"+str(i)+rater
            task=dict(role="blind",code=code,rater=rater,ids=[u])
            src=it.v.render(task,db,{})
            require(src==it.v.render(task,hidden,{}) and u not in src and "UNSHOWN"not in src,
                    "Label or identity in packet")
            work.append((src,task))
    work.sort(key=lambda x:digest("matched-31"+x[0]))
    require(len({p for p,j in work})==24,"Duplicate blind assignment")
    return db,[(src,dict(job,num=i,prompt_sha256=digest(src)))for i,(src,job)in enumerate(work,1)]


def route_comparison_inputs():
    """Remove only the opening. The common input is diagnostic and has no answer key."""
    families=route_families()
    db=it.v.material(families)
    arr=[]
    for u,(a,i)in sorted(db.items()):
        q=it.card(a,i)
        for o in ORDERS:
            full=it.fr.next_prompt(q,o)
            assert full==it.fr.next_prompt(dict(q,gold=next(t for t in q["options"]if t!=q["gold"]),preference_evidence="MASKED"),o)
            arr.append((full,dict(role="control",id=u,view="full",order=o,phase="v51")))
            if i==0:
                left,right=[it.fr.next_prompt(it.card(a,j),o).replace(a["opening"][j]+"\n\n","",1)
                            for j in (0,1)]
                require(left==right and all(t not in left for t in a["opening"]),"Opening leaks")
                require(left==it.fr.next_prompt(dict(q,prefix="\n\n".join([*a["history"],a["task"]])),o),
                        "Opening affects another section")
                arr.append((left,dict(role="control",id=u,view="stem",order=o,phase="v51")))
    arr.sort(key=lambda t:digest("common-source-31"+t[0]))
    require(len({p for p,_ in arr})==24,"Non-unique diagnostic")
    return db,[(p,dict(j,num=i,prompt_sha256=digest(p)))for i,(p,j)in enumerate(arr,1)]


def route_comparison():
    db,work=route_comparison_inputs()
    prompts=signature([j for p,j in work])
    require(prompts=="2866c443c25b7e56ab180de0d6593fdb06d34d6c000664d31eaccf2f10895536",
            "Changed comparison manifest")
    path=path_for("5.6")/"table6.json"
    if not path.exists():return
    log=obj(path)
    require(set(log)=={"batch","created","prompts","replies","failures","digest"} and
            log["batch"]=="s56-table6" and log["created"]=="2026-12-31T18:34:29+00:00"
            and log["prompts"]==prompts and log["digest"]==signature({k:v for k,v in log.items()if k!="digest"}),
            "Different table comparison")
    jobs={t["num"]:t for _,t in work}
    primary=obj(path.parent/"matched.json")
    seen={r["agent"]for r in primary["replies"]}
    accepted=set()
    usage=Counter()
    labels={}
    n=Counter()
    for fail,group in ((True,"failures"),(False,"replies")):
        for r in log[group]:
            j=jobs[r["num"]]
            it.check_response(r,log["batch"],j,log["created"],it.SIX,seen,fail,()if fail else ("verdict",))
            if fail:continue
            require(j["num"]not in accepted,"Repeated answer")
            accepted.add(j["num"])
            usage.update(r["usage"])
            s=it.decode_verdict(j,db,r["verdict"])
            a,i=db[j["id"]]
            entry=i if j["view"]=="full"else "common"
            require((s["correct"]is None)==(entry=="common"),"Unscored condition")
            labels[a["intent"],entry,j["order"]]=s["restored"] if s["valid"]else "-"
            n["invalid"]+=not s["valid"]
    require(len(labels)==len(accepted)==24,"Missing condition or order")
    for f in route_families():
        k=f["intent"]
        left,right,common=["".join(labels[k,i,o]for o in ORDERS)for i in (0,1,"common")]
        gold=f["gold"]
        hits=[sum(y==x for y in v)for x,v in zip(gold,(left,right))]
        n.update(items=2,individual=sum(hits),both=hits.count(2),all_four=int(sum(hits)==4),
                 stable_without=int(common[0]==common[1] and "-"not in common))
        print("Table comparison",k,gold,"left",left,"right",right,"no opening",common)
    print("Table test only",dict(n),"failures",len(log["failures"]),"usage",dict(usage))


def route_blind():
    """No public answer text. Bind the 24 distinct direct judgements to the exact input set."""
    db,work=route_packets()
    batch="s56-matched31"
    archive=path_for("5.6")/"matched.json"
    stamp="2026-12-31T18:27:45+00:00"
    prompts=signature([job for _,job in work])
    require(signature(route_families())=="35698a5c95893ae6a7f5e04ed884dde8a4910002dc215f59760f25d802f33f36"
            and prompts=="8edf89240041db4621be60ffe3106ca5bda12c3d89656e7c2114cb679f659f72","Changed task")
    if not archive.exists():
        print("Matched design, no reviews loaded",prompts)
        return
    direct_probe(db,work,batch,stamp,archive,it.v.REVIEWER,set())


def direct_probe(db,work,batch,stamp,archive,model,seen):
    """One private submission per prompt. Shared protocol for the two matched probes."""
    req={"batch","created","digest","prompts","replies","failures"}
    log=obj(archive)
    require(set(log)==req and log["prompts"]==signature([j for _,j in work])
            and log["batch"]==batch and log["created"]==stamp and
            signature({k:v for k,v in log.items()if k!="digest"})==log["digest"],"Probe record")
    jobs={j["num"]:j for _,j in work}
    found=set()
    for version in ("5.5","5.6"):
        p=obj(path_for(version)/"iteration.json")
        seen.update(x["reply"]["agent"]for b in p["batches"]for x in b["records"]if "reply"in x)
        seen.update(x["agent"]for b in p["reviews"]for x in b["replies"])
        seen.update(x["agent"]for b in p.get("inner_probe",{}).get("runs",{}).values()for x in b["replies"])
    stats=defaultdict(dict)
    usage=Counter()
    for group in ("failures","replies"):
        for r in log[group]:
            job=jobs[r["num"]]
            fail=group=="failures"
            it.check_response(r,batch,job,stamp,model,seen,fail,()if fail else ("verdict",))
            if fail:continue
            require(job["num"]not in found,"Repeated response")
            found.add(job["num"])
            usage.update(r["usage"])
            result=it.decode_verdict(job,db,r["verdict"])
            if job["role"]=="blind":
                u,=job["ids"]
                stats[u][job["rater"]]=result[u]
            else:
                require(job["role"]=="control"and job["view"]=="full","Unexpected view")
                stats[job["id"]][job["order"]]=result
    require(found==set(jobs) and set(stats)==set(db),"Incomplete probe")
    if model!=it.v.REVIEWER:
        require(len(found)==16 and all(set(d)==set(ORDERS)for d in stats.values()),"Order missing")
        print("Matched solver",model,"transport failures",len(log["failures"]),"usage",dict(usage))
        return stats
    require(len(found)==24 and all(set(d)==set(it.RATERS)for d in stats.values()),"Incomplete blind panel")
    counts=defaultdict(Counter)
    for u,(a,i)in sorted(db.items()):
        ordered=[stats[u][r]for r in it.RATERS]
        votes=[v.get("primary","?")for v in ordered]
        answers=[v.get("choice","?")for v in ordered]
        risk=[v.get("risk","?")for v in ordered]
        counts[a["intent"]].update(votes)
        print("Matched votes",u,"target",a["intent"],a["gold"][i],"primary",votes,
              "secondary",[v.get("secondary","?")for v in ordered],"choices",answers,
              "correct",answers.count(a["gold"][i]),"risk",risk)
    print("Matched blind matrix",{k:dict(counts[k])for k in "RCBP"},
          "transport failures",len(log["failures"]),"usage",dict(usage))


def cover_data():
    """A paired C/B diagnostic, kept in the original mother's development split."""
    source=obj(path_for("5.6")/"iteration.json")
    mother,=(a for g in source["cohorts"]for a in g["families"]if a["name"]=="pairedclasses")
    require(mother["split"]=="development"and mother["problem_id"]=="hard0p6_13977","Parent source")
    inputs=((1,12),(3,6),(0,6),(4,12),(6,12),(2,6),(5,4),(7,6),(8,6),(9,6),(11,4),(10,6))
    proposals=((2,6,10,11),(2,5,6,10),(5,6,10,11))
    statement=("We seek the minimum number of offers needed to cover every integer. Each offer has "
               "an index j from 0 to 11. The table gives (r,m) in order of increasing j, starting "
               "with j=0.\n"+" ".join(f"({r},{m})"for r,m in inputs)+
               "\nAn offer covers x if x is congruent to r modulo m OR to a*r+b modulo 12, "
               "or both. Only the three listed four-element sets are under consideration as answers.")
    common=("The coefficients z_j in our argument are nonnegative and the cost is their sum. "
            "For each residue modulo 12 we have an inequality saying that the sum of z_j over "
            "all offers containing that residue is at least one. An offer occurs at most once "
            "in any such inequality. A genuine four-offer solution has z_j equal to one on its "
            "chosen indices and zero elsewhere. To certify a lower bound we may instead add four "
            "of the inequalities, with unit multipliers. After adding, only the resulting single "
            "inequality and nonnegativity of the real z_j may be used.")
    tasks={"C":"Which listed set, used as the indices of the chosen offers, realizes a cost of four?",
           "B":"Which listed set, used as the residues whose inequalities we add, proves a cost of at least four?"}
    families=[]
    for tag,axis,b,gold in (("jade","C",1,"AC"),("flint","B",1,"CB"),
                            ("oak","C",3,"BA"),("ash","B",3,"AC")):
        families.append(dict(name="cover"+tag,source=mother["source"],problem_id=mother["problem_id"],
                             subject=mother["subject"],split="development",intent=axis,problem=statement,
                             opening=["The multiplier a is 11.","The multiplier a is 7."],
                             history=["The offset b is "+str(b)+".",common],task=tasks[axis],
                             options={k:"{"+", ".join(map(str,t))+"}"for k,t in zip("ABC",proposals)},
                             gold=gold,preference_evidence=""))
    return inputs,proposals,families


def cover_check():
    import itertools
    inputs,options,families=cover_data()
    answers={}
    for a,b in itertools.product((11,7),(1,3)):
        masks=[{x for x in range(12)if (x-r)%m==0 or (x-a*r-b)%12==0} for r,m in inputs]
        # Unlike merely summing the covered sizes, these are exact checks on a full period.
        matrix=[[int(x in mask)for x in range(12)]for mask in masks]
        require(all(12%m==0 and 0<=r<12 for r,m in inputs),"Period")
        for i,(r,m)in enumerate(inputs):
            require(masks[i]=={t%12 for t in range(r,12+r,m)}|{(a*r+b)%12},"Residue enumeration")
        universe=set(range(12))
        missing=[sorted(universe-set().union(*(masks[j]for j in s)))for s in options]
        conflict=[[i for i,m in enumerate(masks)if len(m.intersection(s))>1]for s in options]
        # A coefficient c>=2 gives a countermodel supported at that offer, with mass 4/c.
        for s,violations in zip(options,conflict):
            for j in violations:
                c=len(masks[j].intersection(s))
                z=[4*int(k==j)for k in range(12)]  # Scaled by the common denominator c.
                require(sum(z[k]*matrix[k][x]for k in range(12)for x in s)==4*c
                        and sum(z)<4*c,"Countermodel cost")
        require([sum(len(masks[j])for j in s)for s in options]==[14]*3,"Size cue")
        fixed=set.intersection(*map(set,options))
        left=universe-set().union(*(masks[j]for j in fixed))
        pieces=[left&masks[j]for j in set.union(*map(set,options))-fixed]
        require(fixed=={6,10} and len(left)==4 and sorted(map(len,pieces))==[0,2,2]
                and set.union(*pieces)==left,"Review common-offer shortcut")
        for axis,errors in (("C",missing),("B",conflict)):
            key,=(idx for idx,z in zip("ABC",errors)if not z)
            answers[axis,a,b]=key
            for p in itertools.permutations(range(3)):
                wins=[]
                for i in p:
                    v=[int(k in options[i]) for k in range(12)]
                    if axis=="C":
                        scores=[sum(row[j]*v[t] for t,row in enumerate(matrix))for j in range(12)]
                        ok=min(scores)>=1
                    else:
                        scores=[sum(x*y for x,y in zip(v,row))for row in matrix]
                        ok=max(scores)<=1
                    if ok:wins.append("ABC"[i])
                require(wins==[key],"Winner depends on presentation")
        require(all(len(set().union(*(masks[j]for j in s)))<12 for s in itertools.combinations(range(12),3)),
                "Direct lower bound")
        print("Cover",a,b,"uncovered residues",missing,"violating offers",conflict)
    for f in families:
        b=int(f["history"][0][-2])
        require(f["gold"]=="".join(answers[f["intent"],a,b]for a in (11,7)),"Wrong key")
    require(all(answers["C",a,b]!=answers["B",a,b]for a,b in itertools.product((11,7),(1,3))),"Role shortcut")
    for axis in ("C","B"):
        seq=[answers[axis,a,b]for a,b in itertools.product((11,7),(1,3))]
        require(set(seq)==set("ABC")and all(seq[i]!=seq[i^k]for i in range(4)for k in (1,2)),
                "Either factor can be ignored")
    return families


def dense_numbered_menus():
    """Count printed decimal runs, not mathematical objects. No responses or keys needed."""
    import re
    for number in (5,6):
        log=obj(path_for(f"5.{number}")/"iteration.json")
        rows=[a for c in log["cohorts"]for a in c["families"]]
        groups=[]
        for f in rows:
            vals=[len(re.findall(r"[0-9]+",opt))for opt in f["options"].values()]
            if min(vals)>=7:
                groups.append((f["name"],f["intent"],f["split"],vals))
        print("Numeric menus",number,len(rows),len(groups),groups)


def translate_families():
    """A necessary test for three winners, under a common catalogue of translated four-sets."""
    from itertools import combinations
    import numpy as np
    for n in (12,14,16,18):
        # Summing all constraints forces exactly two hits per row for a successful proposal.
        # The initial position of a four-set is immaterial, so include zero in its offsets.
        supports=np.array(list(combinations(range(n),n//2)))
        vectors=np.eye(n,dtype=np.int8)[supports].sum(axis=1,dtype=np.int8)
        answers={}
        for shifts in combinations(range(1,n),3):
            counts=vectors.copy()
            for d in shifts:
                counts+=np.roll(vectors,d,axis=1)
            valid=frozenset(np.flatnonzero((counts==2).all(axis=1)))
            if valid:answers.setdefault(valid,[]).append((0,)+shifts)
        # Three distinct winners need a support exclusive to each of three response families.
        room=sum(bool((a-b-c)and (b-a-c)and (c-a-b))for a,b,c in combinations(answers,3))
        require((len(answers),room)=={12:(8,0),14:(2,0),16:(8,18),18:(3,0)}[n],
                "Unexpected eligibility classes")
        print("Translate screen",n,"supports",len(supports),"solution families",len(answers),
              "triples with exclusive witnesses",room)


def double_data():
    """Double coverage improves the one-coordinate tests but does not force a long proof."""
    _,_,source=cover_data()
    parent=source[0]
    order=(0,1,5,12,2,4,6,14,3,7,13,11,8,15,9,10)
    extra=(0,1,2,4,5)
    opts=((0,2,3,7,8,10,11,15),(0,4,8,9,11,12,13,15),(0,3,5,10,11,12,13,14))
    statement=("We need a double cover of the residues modulo 16. Every offer has unit cost. "
               "For offers j=0 through 15, in order, the starting points are\n"
               +", ".join(map(str,order))+".\n"
               "From its starting point an offer covers the four offsets 0, p, p+q and "
               "12+(p-3)(q-4), by addition modulo 16. There is one further offer, numbered 16, "
               "covering just the residues {0, 1, 2, 4, 5}. Different offer numbers remain "
               "separate even when their covered sets coincide.")
    common=("Give offer j a nonnegative real coefficient z_j. The cost is the sum of all "
            "seventeen coefficients. Each residue gives one inequality. The sum of coefficients "
            "of offers covering that residue must be at least two. For a proposed double cover "
            "use coefficients one on the chosen offers and zero elsewhere. For a proposed lower "
            "bound add the indicated residue inequalities with unit multipliers, then use only "
            "the resulting single inequality and nonnegativity of the real coefficients.")
    tasks={"C":"Which listed set, used as the indices of the chosen offers, realizes a cost of eight?",
           "B":"Which listed set, used as the residues whose inequalities we add, proves a cost of at least eight?"}
    families=[]
    for label,axis,q,gold in (("rain","C",4,"BA"),("reed","B",4,"AC"),
                              ("lake","C",6,"CB"),("birch","B",6,"BA")):
        families.append(dict(name="double"+label,source=parent["source"],problem_id=parent["problem_id"],
            subject=parent["subject"],split="development",intent=axis,problem=statement,
            opening=["The first offset parameter p is 2.","The first offset parameter p is 4."],
            history=["The second offset parameter q is "+str(q)+".",common],
            task=tasks[axis],options={k:"{"+", ".join(map(str,t))+"}"for k,t in zip("ABC",opts)},
            gold=gold,preference_evidence=""))
    return order,extra,opts,families


def double_check():
    from itertools import product,permutations
    order,extra,opts,families=double_data()
    require(set(order)==set(range(16)) and len(order)==16 and
            all(len(s)==len(set(s))==8 and len(set(s)&set(extra))==2 for s in opts),"Index checks")
    expected={}
    for p,q in product((2,4),(4,6)):
        offsets=[0,p,p+q,12+(p-3)*(q-4)]
        S=[{(r+d)%16 for d in offsets}for r in order]+[set(extra)]
        require(all(len(s)==4 for s in S[:-1]),"Repeated offsets")
        if (p,q)==(2,6):
            # A disputed certificate. A single nonzero variable suffices to refute its implication.
            require(S[8]=={3,5,11,13} and S[8]<=set(opts[2]) and 4*len(S[8])==16,
                    "Countermodel for the proposed tie")
        if (p,q)==(4,4):
            counts=[Counter(order[j]%4 for j in action)for action in opts]
            require(all(S[j]==set(range(order[j]%4,16,4))for j in range(16)) and
                    [len(c)for c in counts]==[4,3,3] and set(counts[0].values())=={2},
                    "Modulo-four simplification")
        count=Counter(t for s in S[:-1]for t in s)
        require(count==Counter({i:4 for i in range(16)}),"Unbalanced translates")
        # Independent lookup works backwards from a required residue to possible starts.
        cols=[{order.index((i-d)%16)for d in offsets}|({16}if i in extra else set())for i in range(16)]
        require(all(v=={j for j in range(17)if i in S[j]}for i,v in enumerate(cols)),"Dual mismatch")
        for mode,rows in (("C",cols),("B",S)):
            values=[[len(set(action)&row)for row in rows]for action in opts]
            require(all(sum(v[:16])==32 for v in values),"Unequal budgets")
            # If a weight exceeds two, the sum of inequalities has a countermodel of cost 16/c.
            for action,v in zip(opts,values):
                if mode=="B"and max(v)>2:
                    k=v.index(max(v))
                    z=[16*int(j==k)for j in range(17)]  # denominator v[k]
                    require(sum(z[j]for i in action for j in cols[i])==16*v[k]
                            and sum(z)<8*v[k],"Lower-bound counterexample")
            for v in zip(*values):
                require(v.count(2)>=2,"One local equality separates all options")
            for perm in permutations(range(3)):
                win,=(j for j in perm if (min(values[j])>=2 if mode=="C" else max(values[j])<=2))
                require(all(t==2 for t in values[win]),"Saturation")
                expected[mode,p,q]="ABC"[win]
            print("Double",p,q,mode,"winner","ABC"[win],"distinct offers",len({frozenset(s)for s in S}),
                  "unequal positions",[[j for j,t in enumerate(v)if t!=2]for v in values])
    for f in families:
        require(f["gold"]=="".join(expected[f["intent"],p,int(f["history"][0][-2])]for p in (2,4)),
                "Double-cover key")
    for mode in ("C","B"):
        keys=[expected[mode,p,q]for p,q in product((2,4),(4,6))]
        require(set(keys)==set("ABC") and all(keys[i]!=keys[i^j]for i,j in product(range(4),(1,2))),
                "Both offsets required")
    require(all(expected["B",p,q]!=expected["C",p,q]for p,q in product((2,4),(4,6))),"Role check")
    return families


def cover_packets(double=False):
    return comparison_packets(double_check() if double else cover_check(),"double" if double else "cover")


def comparison_packets(families,tag):
    from copy import deepcopy
    db=it.v.material(families)
    hidden=deepcopy(db)
    for a,_ in hidden.values():
        a.update(intent="NOT-SHOWN",gold="BB",preference_evidence="NOT-SHOWN")
    blind,answer=[],[]
    for i,(u,(f,j))in enumerate(sorted(db.items())):
        q=it.card(f,j)
        for rater in it.RATERS:
            task=dict(role="blind",code=tag+str(i)+rater,rater=rater,ids=[u],phase="v51")
            text=it.v.render(task,db,{})
            require(text==it.v.render(task,hidden,{})and u not in text,"Label leak")
            blind.append((text,task))
        for o in ORDERS:
            text=it.fr.next_prompt(q,o)
            require(text==it.fr.next_prompt(dict(q,gold=next(t for t in q["options"]if t!=q["gold"]),preference_evidence="MISSING"),o)
                    and u not in text,"Evidence leak")
            answer.append((text,dict(role="control",id=u,view="full",order=o,phase="v51")))
    def index(arr):
        arr.sort(key=lambda x:digest(tag+"s-31"+x[0]))
        return [(p,dict(j,num=i,prompt_sha256=digest(p)))for i,(p,j)in enumerate(arr,1)]
    require(len({p for p,j in blind+answer})==40,"Repeated prompts")
    return db,index(blind),index(answer)


def counted_packets():
    """A single true, symmetric sentence inserted on all eight inputs, never just on errors."""
    from copy import deepcopy
    db,_,baseline=cover_packets(True)
    other=deepcopy(db)
    suffix=" Each of the three listed sets has exactly eight distinct elements."
    for a,i in other.values():
        if not a["problem"].endswith(suffix):a["problem"]+=suffix
    work=[]
    for text,j in baseline:
        q=it.card(*other[j["id"]])
        p=it.fr.next_prompt(q,j["order"])
        require(p.count(suffix)==1 and p.replace(suffix,"")==text,"Extraneous change")
        work.append((p,dict(j,prompt_sha256=digest(p))))
    work.sort(key=lambda x:digest("counted-31"+x[0]))
    require(len({p for p,j in work+baseline})==32,"Diagnostic overlap")
    return other,[(p,dict(j,num=i))for i,(p,j)in enumerate(work,1)]


def count_comparison(db,answer,baseline,seen):
    target=path_for("5.6")/"count6.json"
    other,work=counted_packets()
    require(signature([j for _,j in work])=="2caa1c88d7ffb851d19ce6cde0e8b22ad8155b43d2856aa2cfbe89813d81e922",
            "Counted input change")
    if not target.is_file():
        print("Count contrast registered")
        return
    check=direct_probe(other,work,"s56-count6","2026-12-31T19:11:51+00:00",target,it.SIX,seen)
    require(set(db)==set(other)==set(baseline)==set(check) and len(answer)==len(work)==16,"Changed population")
    counts=Counter()
    for u,(f,i)in sorted(db.items()):
        parts=["".join(t[u][o]["restored"]if t[u][o]["valid"]else "-"for o in ORDERS)
               for t in (baseline,check)]
        print("Count pair",u,f["gold"][i],parts)
        for a,b in zip(*parts):
            counts[(a==f["gold"][i],b==f["gold"][i])]+=1
        for name,answers in zip(("base","count"),parts):
            counts[name,"stable"]+=int(answers[0]==answers[1]and "-"not in answers)
            counts[name,"both"]+=int(answers==f["gold"][i]*2)
            counts[name,"invalid"]+=answers.count("-")
    print("Count paired hits both, original only, note only, neither",
          [counts[k]for k in ((True,True),(True,False),(False,True),(False,False))],
          "both orders / stable / invalid",[[counts[name,c]for c in ("both","stable","invalid")]
                                           for name in ("base","count")])


def cover_probe(double=False):
    db,blind,answer=cover_packets(double)
    if double:
        require(signature(double_data()[3])=="5a634f618a3e60b57ebe4ed2d71fe5ad7290570fd970259ebde300f3de38cf39" and
                signature([j for _,j in blind])=="88a514b926ae840dfb560fdd1851459629e03c2d7bd7d92eeff6fc7d3cf2d93b" and
                signature([j for _,j in answer])=="7de5ebfd14e70eb70a5e294f82506e1341fd1566e1f06e0962d29cf95caff878",
                "Changed double cover")
    else:
        require(signature(cover_data()[2])=="f4956a2ccad597e3b802c7be1e92bc98ad5663d52c29757721b4df937df7c57c" and
                signature([j for _,j in blind])=="5d25c0324cf7d666ba5aab39f2a8fcf0197f46aed7d6ba95b54ae537ca7c9dfe" and
                signature([j for _,j in answer])=="d9d6f696d36eb19b44bcd880eccb7dd9a329af7761d7cc846c9046714cbd80c5",
                "Changed paired cover")
    home=path_for("5.6")
    label="double" if double else "cover"
    stamp="2026-12-31T19:06:15+00:00" if double else "2026-12-31T18:53:52+00:00"
    seen={r["agent"]for name in ("matched.json","table6.json")for r in obj(home/name)["replies"]}
    if double:
        seen.update(r["agent"]for name in ("coverblind.json","cover6.json")for r in obj(home/name)["replies"])
    if not (home/(label+"blind.json")).is_file():
        print("Cover design only")
        return
    direct_probe(db,blind,"s56-"+label+"blind",stamp,home/(label+"blind.json"),it.v.REVIEWER,seen)
    if not (home/(label+"6.json")).is_file():return
    scores=direct_probe(db,answer,"s56-"+label+"6",stamp,home/(label+"6.json"),it.SIX,seen)
    outputs={}
    expected={}
    for u,(f,i)in sorted(db.items()):
        b=int(f["history"][0][-2])
        z=f["intent"],i,b
        outputs[z]="".join(scores[u][o]["restored"]if scores[u][o]["valid"]else "-" for o in ORDERS)
        expected[z]=f["gold"][i]
    require(len(outputs)==8,"Two by two by role")
    for axis in "CB":
        keys=sorted(k for k in outputs if k[0]==axis)
        counts=Counter(outputs[k].count(expected[k])for k in keys)
        print(label,"comparison",axis,"correct",[expected[k]for k in keys],"answers",[outputs[k]for k in keys],
              "two/one/neither",[counts[t]for t in (2,1,0)])
    for n,tag in enumerate(("goal","first parameter","second parameter")):
        counts=Counter()
        for k in outputs:
            for j in outputs:
                if not (k<j and k[n]!=j[n] and all(k[h]==j[h]for h in range(3)if h!=n)):continue
                require(expected[k]!=expected[j],"Identical targets")
                for a,b in zip(outputs[k],outputs[j]):
                    counts["invalid"if "-"in (a,b)else "both"if (a,b)==(expected[k],expected[j])else
                           "reversed"if (b,a)==(expected[k],expected[j])else "same"if a==b else "other"]+=1
        require(sum(counts.values())==8,"Missing edge")
        print(label,"change",tag,dict(counts))
    if double:count_comparison(db,answer,scores,seen)


def timing_families(verbose=False):
    """An offline pair of tables and an adaptive table express the same logical quantifiers."""
    from itertools import combinations
    log=obj(path_for("5.6")/"iteration.json")
    src,=(a for g in log["cohorts"]for a in g["families"]if a["name"]=="ramseyfiles")
    assert src["trajectory_key"]=="t922" and src["split"]=="development"
    letters="abcdef"
    fixed=("abc","abd","ace","def")
    starts=("bef","cdf")
    choices=("adf","aef","bcf")
    labels=(("abd","aef"),("ace","adf"))
    statement=("A complete graph has six available edge colours a,b,c,d,e,f and no monochromatic "
               "triangle. In every induced subgraph using at most three colours each vertex has "
               "at most four neighbours of any one colour. We seek a certificate for an upper "
               "bound of 1933 on the number of vertices. An entry for a palette bounds the size "
               "of any vertex subset using only these colours.")
    rules=("The default bounds for palettes of size three, four and five are 16, 65 and 326. "
           "The local degree assumption permits 13 at certified triples. Only the following "
           "certificate format is accepted. The triples abc, abd, ace, def and the fifth specified "
           "above are certified. Exactly one listed triple is added. All other triples retain 16. "
           "A table may then update at most three four-colour palettes, then at most two "
           "five-colour palettes, then the full palette. An update uses one plus the sum of the "
           "current entries obtained by deleting each colour in turn. Indeed the neighbours of "
           "one vertex along edges of any given colour cannot use that colour between them. "
           "Each palette is updated at most once but may be read any number of times. Each "
           "table starts from the certified triples and the defaults. A code lists exactly the "
           "colours whose omission is allowed in a five-colour update. For example code bde "
           "allows the palettes acdef, abcef and abcdf.")
    task={"C":"Which listed triple admits a pair of tables both certifying the bound, one "
              "for each of the two stated codes? The extra triple must be the same in both "
              "tables. The four- and five-colour entries may differ.",
          "P":"Which listed triple can you commit to before learning which of the two stated "
              "codes will apply, so that you can certify the bound in either case? You choose "
              "the four- and five-colour entries after learning the code."}
    quads=["".join(z)for z in combinations(letters,4)]
    tabs=[s for n in range(4)for s in combinations(quads,n)]
    assert len(tabs)==576
    result=[]
    for j,(left,right) in enumerate(labels):
        keys=""
        for op in starts:
            possible=[]
            for t in choices:
                cert=set(fixed+(op,t))
                mult={q:sum(set(x)<=set(q)for x in cert) for q in quads}
                assert sorted(mult.values())[-3:]==[2,2,2]
                def gain(row,code):
                    # All improvements are nonnegative, so we may fill both parent slots.
                    best=0
                    for pair in combinations(code,2):
                        score=sum(mult[q]*sum(d not in q for d in pair)for q in row)
                        # Independently propagate numeric bounds to the full palette.
                        def value(d):
                            if d not in pair:return 326
                            p=letters.replace(d,"")
                            return 1+sum(65-3*mult[q] if q in row else 65
                                         for q in (p.replace(m,"") for m in p))
                        assert 1+sum(map(value,letters))==1957-3*score
                        best=max(best,score)
                    return best
                cards=[[gain(row,code) for row in tabs]for code in (left,right)]
                masks=[{i for i,x in enumerate(row)if x>=8}for row in cards]
                assert not masks[0]&masks[1]
                possible.append(tuple(map(bool,masks)))
                if verbose:
                    print("Timing",op,left,right,t,"branch uses",list(map(max,cards)),
                          "winning tables",list(map(len,masks)),
                          "late disclosure",max(map(min,zip(*cards))))
            assert sorted(possible)==[(False,True),(True,False),(True,True)]
            keys+="ABC"[possible.index((True,True))]
        assert keys==("CA","BC")[j]
        for i,axis in enumerate(("C","P")):
            result.append(dict(name=("salt","maple","sand","cherry")[2*j+i],
                          source=src["source"],problem_id=src["problem_id"],subject=src["subject"],
                          split="development",intent=axis,problem=statement,
                          opening=[f"The fifth certified triple is {z}."for z in starts],
                          history=[f"The two codes are {left} and {right}.",rules],task=task[axis],
                          options={k:f"Certify the triple {t}."for k,t in zip("ABC",choices)},
                          gold=keys,preference_evidence=""))
    return result


def timing_packets():
    return comparison_packets(timing_families(),"calendar")


def timing_probe():
    db,blind,solving=timing_packets()
    require(signature(timing_families(True))=="54a058263ea035a21bd6e7e8cb89722a4b24cbfb9b82c6a3c5b288faef7af7e0" and
            signature([j for _,j in blind])=="deda45f587d66ffc0ab1f8ae10a8a7373d6d7ba22f0ce5c8d779230eece2c7b7" and
            signature([j for _,j in solving])=="66a7e5a6ca4b56b717c1ca371fea83d5633ae18eaaaee33485763bcb462580f3",
            "Changed timing design")
    directory=path_for("5.6")
    stamp="2026-12-31T20:25:15+00:00"
    seen={s["agent"]for name in ("matched","table6","coverblind","cover6","doubleblind","double6","count6")
          for s in obj(directory/(name+".json"))["replies"]}
    if (directory/"timingblind.json").exists():
        direct_probe(db,blind,"s56-timingblind",stamp,directory/"timingblind.json",it.v.REVIEWER,seen)
    if not (directory/"timing6.json").exists():return
    stats=direct_probe(db,solving,"s56-timing6",stamp,directory/"timing6.json",it.SIX,seen)
    paired=defaultdict(dict)
    for u,(f,i) in db.items():
        values=[stats[u][o]for o in ORDERS]
        result="".join(v["restored"]if v["valid"]else "-" for v in values)
        paired[f["opening"][i],f["history"][0],f["gold"][i]][f["intent"]]=result
    require(len(paired)==4 and all(set(v)=={"C","P"} for v in paired.values()),"Unmatched paraphrases")
    cross=Counter()
    for (condition,codes,key),both in sorted(paired.items()):
        print("Timing paired",condition,codes,key,both)
        for x,y in zip(both["C"],both["P"]):
            cross["invalid" if "-" in (x,y) else "both" if x==y==key else
                  "static only" if x==key else "online only" if y==key else
                  "same error" if x==y else "different errors"]+=1
    print("Timing paired, by order",dict(cross))


def route_probe():
    """A rejected P draft remains intact. This same-source development test produces no model score."""
    from itertools import permutations
    source=obj(path_for("5.6")/"iteration.json")
    src=next(a for g in source["cohorts"]for a in g["families"]if a["name"]=="ramseyfiles")
    actions=("bcf","ade","bdf")
    require(src["trajectory_key"]=="t922" and src["split"]=="development" and
            tuple(src["options"].values())==tuple(f"Certify the triple {a}."for a in actions),
            "Changed source of route probe")
    for fourth,winner in (("bce","bcf"),("bde","bdf")):
        fixed={"abc","acd","ace",fourth}
        for order in permutations(actions):
            for menus in (("ab","ae"),("ae","ab")):
                a=route_tables(fixed,order,menus,1942,
                               verbose=(order==actions and menus[0]=="ab"))
                assert a==winner
    print("Verified route branch coverage under all action and signal orders")
    route_blind()
    route_comparison()


def estimate_probe():
    """Development counterexample and repair. Never adds an item or response to a release."""
    from itertools import combinations,permutations,product
    from fractions import Fraction
    from math import prod

    def canonical(w):
        return min(order[i:]+order[:i]for order in (w,w[::-1])for i in range(len(w)))
    def old(a):
        total=Fraction(a[0]-a[1]+a[2]-a[3]+a[4],2)
        v=[total]
        for x in a[:-1]:
            v.append(x-v[-1])
        assert min(v)>0 and v[-1]+v[0]==a[-1]
        return v
    # The five-edge example is from a development family. Tie the test to its exact proposals.
    from re import findall
    family,=(a for b in obj(path_for("5.4")/"iteration.json")["cohorts"]
             for a in b["families"]if a["name"]=="neighborcaps")
    assert family["split"]=="development" and family["gold"]=="CA"
    for side,h in enumerate((22,24)):
        groups=defaultdict(list)
        maximum={}
        assert str(h) in family["opening"][side]
        for key,s in family["options"].items():
            p,q,r=map(int,findall(r"\d+",s))
            limits=(h,p,46-h,q,r)
            groups[canonical(limits)].append(key)
            v=old(limits)
            z=old([1/x for x in v])
            coeff=z[1:]+z[:1]
            assert all(coeff[i-1]+coeff[i]==1/v[i]for i in range(5))
            assert sum(x*y for x,y in zip(coeff,limits))==5
            assert prod(v).denominator==1
            maximum[key]=int(prod(v))
        winners=[s for s in maximum if maximum[s]<170000]
        assert winners==[family["gold"][side]]
        duplicates=[sorted(a)for a in groups.values() if len(a)>1]
        assert duplicates==([["A","B"]]if side==0 else [])
        print("Prior caps",h,"equivalent choices",duplicates,"exact maxima",maximum)

    # Every proposed proof supplies nine multiplicative bounds on the same positive variables.
    labels="abcdefghi"
    actions={"A":"adebfgich","B":"abgfcehdi","C":"aehbigcdf"}
    def edges(order):
        return {frozenset((i,j))for i,j in zip(order,order[1:]+order[:1])}
    graphs={a:edges(o)for a,o in actions.items()}
    assert all("".join(sorted(o))==labels for o in actions.values())
    assert all(len(g&h)==1 for g,h in combinations(graphs.values(),2))
    assert not set.intersection(*graphs.values())
    # Independent finite check with exponents in {-1,0,1}. When a test fails,
    # exactly one ternary assignment violates the goal and all nine entries matter.
    admissible={}
    for order in actions.values():
        at=[labels.index(k)for k in order]
        tested_edges=list(zip(at,at[1:]+at[:1]))
        admissible[order]=[z for z in product((-1,0,1),repeat=9)
                           if all(z[i]+z[j]<=0 for i,j in tested_edges)]
    orbits=set()
    exceptions=set()
    gold=[]
    tested=0
    for x,y in product(range(2),repeat=2):
        w=dict(zip(labels,[(31,21)[x],(21,31)[x],(30,19)[y],(19,30)[y],20,25,18,22,23]))
        assert sum(w.values())==209
        winners=[]
        for key,o in actions.items():
            g=graphs[key]
            a=tuple(w[i]for i in o)
            orbits.add(canonical(a))
            # Twice each exponent in the multiplicative certificate.
            b=[sum((-1)**k*a[(r+1+k)%9]for k in range(9))for r in range(9)]
            assert all(b[i-1]+b[i]==2*a[i]for i in range(9))
            diff={}
            for size in range(1,10):
                for ss in combinations(labels,size):
                    s=frozenset(ss)
                    if any(e<=s for e in g):continue
                    adj=set.union(*[set(e)-s for e in g if e&s])
                    diff[ss]=sum(w[i]for i in s)-sum(w[j]for j in adj)
                    if size<=3:assert diff[ss]<0
                    else:assert size==4 and len(adj)==5
            assert len(diff)==75 and all(v!=0 for v in diff.values())
            violating=[s for s,v in diff.items() if v>0]
            assert len(violating)==(0 if min(b)>0 else 1)
            if not violating:
                winners.append(key)
                for e in g:
                    # Deleting just this edge leaves an 8-edge path. Set its endpoints to two.
                    i=next(k for k in range(9)if frozenset((o[k-1],o[k]))==e)
                    v={o[(i+k)%9]:(-1)**k for k in range(9)}
                    assert all(sum(v[j]for j in h)==2*int(h==e)for h in g)
                    assert sum(w[j]*v[j]for j in labels)==b[i-1]>0
                    tested+=1
            else:
                s,=violating
                v={j:(1 if j in s else -1)for j in labels}
                assert all(sum(v[j]for j in e)<=0 for e in g)
                assert sum(w[j]*v[j]for j in labels)==diff[s]==-min(b)==3
                exceptions.add(s)
            print("Estimate",x,y,key,"min twice edge exponent",min(b),"independent-set margins",
                  [max(v for s,v in diff.items()if len(s)==k)for k in range(1,5)],
                  "violating support",["".join(s)for s in violating])
        assert len(winners)==1
        verdict={}
        for order,directions in admissible.items():
            bad=[z for z in directions if sum(w[i]*u for i,u in zip(labels,z))>0]
            assert len(bad)<=1 and all(0 not in z for z in bad)
            verdict[order]=not bad
        for perm in permutations(actions):
            selection=[i for i,k in enumerate(perm) if verdict[actions[k]]]
            assert len(selection)==1 and perm[selection[0]]==winners[0]
        gold+=winners
    assert len(orbits)==12 and len(exceptions)==8 and tested==36
    assert "".join(gold)=="BAAC"
    print("Development estimate only",len(orbits),"orbits",len(exceptions),
          "distinct witnesses",tested,"single deletions","keys","".join(gold))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version",default="5.2")
    parser.add_argument("--source-cache",type=Path)
    parser.add_argument("--restore-aops",action="store_true",help="Fetch only the missing pinned public AoPS proof records for this edition and exit")
    parser.add_argument("--require-ready",action="store_true",help="Require all registered review and development calls")
    parser.add_argument("--complete",action="store_true",help="Require all new answers and both assembled model scores")
    parser.add_argument("--exhaustive",action="store_true",help="Check each option permutation and swap both early conditions")
    parser.add_argument("--detail",action="store_true")
    parser.add_argument("--bootstrap",action="store_true",help="Resample by problem family")
    parser.add_argument("--reselect",action="store_true",help="Run the integer selection again")
    parser.add_argument("--actions51",action="store_true",help="Only inspect actions on the two complete 5.1 logs")
    parser.add_argument("--through",type=int,help="Restrict --actions51 to completed blocks 1..N")
    parser.add_argument("--external",action="store_true",help="Compare with graded external panels using the original 5.1 mappings")
    parser.add_argument("--check-drafts",action="store_true",help="Check the original 5.4 reserve or an unbound 5.5 or 5.6 pool")
    parser.add_argument("--capacity",action="store_true",help="Bound feasible changes without selecting a draft")
    parser.add_argument("--inner",action="store_true",help="Replay only the separate 5.5 development contrast")
    parser.add_argument("--private-replay",type=Path,help="Recheck public choices against original local run folders")
    parser.add_argument("--private-ledger",type=Path,help="Recompute public categorical notes from a full local ledger")
    parser.add_argument("--estimate-probe",action="store_true",help="Run the development estimate and symmetry checks")
    parser.add_argument("--route-probe",action="store_true",help="Verify the separate contingent proof table")
    parser.add_argument("--cover-probe",action="store_true",help="Compare construction and proof on the same sets")
    a=parser.parse_args()
    if a.cover_probe:
        require(not any(v for k,v in vars(a).items()if k not in ("version","cover_probe")),
                "Use the paired cover probe on its own")
        cover_probe()
        dense_numbered_menus()
        translate_families()
        return cover_probe(True)
    if a.route_probe:
        require(not any(v for k,v in vars(a).items()if k not in ("version","route_probe")),
                "Use separate route probe on its own")
        route_probe()
        return timing_probe()
    if a.estimate_probe:
        require(not any(v for k,v in vars(a).items()if k not in ("version","estimate_probe")),
                "Use estimate check on its own")
        return estimate_probe()
    if a.private_ledger:
        require(not any(v for k,v in vars(a).items()if k not in ("version","private_ledger")),
                "Separate ledger recheck")
        return check_local_ledger(a.version,a.private_ledger)
    if a.private_replay:
        require(not any(v for k,v in vars(a).items()if k not in ("version","private_replay")),
                "Separate private recheck from public analyses")
        return replay_private(a.version,a.private_replay)
    if a.restore_aops:
        require(not any(v for k,v in vars(a).items()if k not in ("version","restore_aops")),
                "Use --restore-aops separately from offline verification")
        return restore_proofs(a.version)
    if a.inner:
        require(a.version=="5.5" and not any(v for k,v in vars(a).items() if k not in
                ("version","inner","complete","bootstrap","source_cache")),"Use --version 5.5 --inner separately")
        log=obj(path_for("5.5")/"iteration.json")
        seen=set()
        verified=validate_iteration(log,historical(),seen,a.source_cache,preview=log["parent_lock"] is None)
        annotations(log,verified)
        checked={r.get("agent") for v in log["inner_probe"]["runs"].values()for r in v["failures"]+v["replies"]}
        return inner_replay(log,verified[1],verified[2],seen-checked,verbose=True,
                            complete=a.complete,bootstrap=a.bootstrap)
    if a.capacity:
        require(not (a.complete or a.require_ready or a.external or a.reselect or a.actions51 or a.through
                or a.check_drafts) and not (path_for(a.version)/"candidate.json").exists(),
                "Capacity requires an open development screen")
        log,parent,questions,_,verified,forms=state(a.version,a.source_cache,verbose=False)
        screen_capacity(log,verified,forms,parent,questions)
        return
    if a.check_drafts:
        require(not (a.complete or a.require_ready or a.external or a.reselect or a.actions51 or a.through),
                "Drafts cannot be evaluated as a release")
        if a.version in ("5.5","5.6"):
            return early_reviews(a.version,a.source_cache,a.exhaustive,a.detail)
        check_drafts(a.source_cache)
        return
    if a.external:
        require(a.through is None,"External comparisons require complete internal responses")
        if a.actions51:
            lock,questions,records,_=initial(a.source_cache)
        else:
            lock,questions,records,_=state(a.version,a.source_cache,a.exhaustive,a.reselect,
                                           complete=True,verbose=False)
        external_contrast(lock,records,a.bootstrap)
        return
    if a.through is not None:
        require(a.actions51 and not a.complete,"Only for paired 5.1 snapshots")
        rows,enriched,data=observed_blocks(a.through,a.source_cache)
        joint_actions(rows,data,a.bootstrap)
        prior_rivals(rows,data)
        order_evidence(enriched,data,a.bootstrap)
        return
    if a.actions51:
        lock,questions,records,_=initial(a.source_cache)
        data={m:inherited(records[m])for m in MODELS}
        for m in MODELS:
            print(m)
            screen_check([r for r in lock["items"] if not r["v5"]],data[m])
        joint_actions(lock["items"],data,a.bootstrap)
        prior_rivals(lock["items"],data)
        order_evidence(list(base_rows(lock,questions).values()),data,a.bootstrap)
        annotated=base_rows(lock,questions)
        alternative_appeal("5.1",obj(it.TRIAL),list(annotated.values()),questions,data,a.bootstrap)
        masked_ceiling("5.1",list(annotated.values()),questions,data)
        impact=[dict(r,route=annotated[r["id"]]["route"],first=annotated[r["id"]]["first"])for r in lock["items"]]
        response_shift(impact,{q["id"]:q for q in questions},data,a.bootstrap)
        return
    state(a.version,a.source_cache,a.exhaustive,a.reselect,a.detail,a.bootstrap,a.require_ready,a.complete)


if __name__=="__main__":
    main()
