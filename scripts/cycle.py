"""Incremental double-order releases. Offline reconstruction, never sends a prompt."""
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
            require(r["score"]==cli_answer(q,order,"full",output) and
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


def join_runs(spec,questions,source,fresh,seen,require_complete=True):
    """The on-disk results for this edition contain exactly the changed jobs."""
    verify_parameters(spec)
    require(signature(spec["jobs"])==spec["jobs_sha256"],"Delta manifest")
    checked=it.check_results(spec,questions,seen,fresh)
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


def structural(log,verified,base,cards,forms):
    """The proposed primary must survive the independent review of both variants."""
    db,votes,answers,pending,_,_=verified
    require(not pending,"Missing review or development results")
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
            for i,r in enumerate(h["rows"]):
                uid=r["id"]
                q=it.card(a,i)
                src,m=it.family_key(a)
                require(uid not in rows and r["rival"] in q["options"] and
                        r["rival"]!=q["gold"]==r["gold"],"Invalid key or rival")
                sv,rv=forms[uid]
                screen=None
                if a["split"]=="development":
                    pair=answers[uid,"full"]
                    require(set(pair)==set(ORDERS),"Missing development screen")
                    screen="".join(pair[o].get("restored") or "-" for o in ORDERS)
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


def merits(r):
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
    return {k:int(v) for k,v in common.items() if v}


def value(edition,r):
    return 1000000*sum(merits(r).values())+int(digest(edition+"/"+r["id"])[:8],16)%1000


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


def verify_choice(edition,rows,bounds,chosen):
    require(len(chosen)==600 and chosen<=rows.keys(),"Wrong coverage")
    bits=[u in chosen for u in rows]
    for i,(eq,lo,hi) in enumerate(constraints(rows,bounds)):
        require(lo<=sum(bits[j]*w for j,w in eq.items())<=hi,"Margin "+str(i))
    by=it.fr.partition([rows[u] for u in chosen],it.fr.cluster)
    require(all(len({r["split"] for r in g})==1 for g in by.values()),"Split group")
    return sum(value(edition,rows[k]) for k in chosen)


def solve(edition,rows,bounds):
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
    opt=milp([-value(edition,r) for r in rows.values()],integrality=np.ones(len(rows)),
             bounds=Bounds(0,1),constraints=LinearConstraint(matrix,low,high),
             options={"mip_rel_gap":0.0})
    require(opt.success,str(opt.message))
    selected={u for u,x in zip(rows,opt.x) if x>0.5}
    require(abs(verify_choice(edition,rows,bounds,selected)+opt.fun)<.01,"Integer objective")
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


def validate_iteration(log,identity,seen,cache=None,strict=False,exhaustive=False):
    from cycle_proofs import REGISTERED, verify_pair
    require(__debug__,"Run Python without -O to retain the proof checks")
    require(log["digest"]==signature({k:z for k,z in log.items() if k!="digest"}),"Iteration checksum")
    version=log["version"]
    prefix="s"+version.replace(".","")
    parent=path_for(previous_name(version))/"candidate.json"
    require(log["parent_lock"]==digest(parent) and log["model"]==it.MODEL
            and log["effort"]==it.LEVEL and log["reviewer"]==it.v.REVIEWER and
            log["prompt"]==it.MANIFEST,"Parent or research protocol")
    keys,names=identity
    groups,db={},{}
    start=obj(parent)["locked_utc"]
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
    votes,answers,pending,usage=it.inspect_batches(log,db,groups,seen)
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
        found,counts=it.read_shapes(record,batch,jobs,earliest,seen,strict)
        require(not result.keys()&found.keys(),"Repeated form judgement")
        result.update(found)
        usage.update(counts)
    if strict:
        require(used=={c["name"]for c in log["cohorts"]},"Missing form cohort")
    return result,usage


def scan(args):
    identity=historical()
    seen=set()
    for n in range(2,int(args.version.split(".")[1])+1):
        edition="5."+str(n)
        log=obj(path_for(edition)/"iteration.json")
        require(log["version"]==edition,"Version in ledger")
        strict=args.require_ready or edition!=args.version
        verified=validate_iteration(log,identity,seen,args.source_cache,strict,args.exhaustive)
        extra,cost=annotations(log,verified,strict)
        print(edition,"source families",len(verified[0])//2,"independent shape ratings",len(extra),dict(cost))
        it.results(log,verified,args.detail)
    return verified


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version",default="5.2")
    parser.add_argument("--source-cache",type=Path)
    parser.add_argument("--require-ready",action="store_true",help="Require all registered review and development calls")
    parser.add_argument("--exhaustive",action="store_true",help="Swap conditions and permute the options in each independent checker")
    parser.add_argument("--detail",action="store_true")
    args=parser.parse_args()
    previous_name(args.version)
    scan(args)


if __name__=="__main__":
    main()
