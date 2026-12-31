"""Rebuild the 5.1 selection and check anonymous JSON-answer runs locally.

This module never sends prompts. The historical letter protocol and the first
research cohorts retain their own checks in fifth_results and fifth_next.
"""
from collections import Counter, OrderedDict, defaultdict
from datetime import datetime
from itertools import permutations, product
from pathlib import Path
import argparse
import inspect
import json

import fifth as f
import fifth_next as v
import fifth_results as fr
import fifth_selection as fs
from fifth import ORDERS, digest, obj, require
from fifth_next import signature, card
from iteration_proofs import verify_pair, REGISTERED

HOME = v.OUT.parent
TRIAL = HOME / "iteration.json"
CANDIDATE = HOME / "candidate.json"
ANSWERS = HOME / "responses.jsonl"
MODEL = "gpt-5.6-luna"
PROBE = "The 'gpt-5.6-sol' model is not supported when using Codex with a ChatGPT account."
LEVEL = "medium"
SPLITS = ("development", "heldout")
RATERS = "xyz"


def before(t1, t2):
    return datetime.fromisoformat(t1) <= datetime.fromisoformat(t2)


def verify_network_packet(r):
    """Verify the original, including the wrapper alert, without duplicating a session."""
    if "transport_terminal" not in r:
        return
    prior=dict(r)
    package=dict(prior.pop("transport_terminal"))
    pin=package.pop("prior_sha256")
    faults=package.get("failure")
    require(set(package)=={"failure","nonmessage_events"} and not prior.keys()&package.keys()
            and isinstance(faults,list) and set(faults)=={"error"}
            and package["nonmessage_events"]==[["error",""] for _ in faults]
            and r.get("raw") and r.get("usage") and r.get("agent") and not r.get("invalid")
            and any("waiting for network" in s or "tls handshake eof" in s for s in r.get("transport",[])),
            "Not a completed transport recovery")
    prior.update(package)
    require(digest(json.dumps(prior,sort_keys=True,separators=(",",":"),ensure_ascii=False))==pin,
            "Original transport record changed")


# Later runs retain the original final submissions in a separate, local archive.
# The published form is a strict schema. The hashes bind it to the source packet.
def public_packet(r):
    require("packet_sha256" not in r and r.get("strict") is True,"Missing original packet")
    out={k:r[k] for k in ("batch","num","model","effort","prompt_sha256","started","strict","agent")
         if k in r}
    out["packet_sha256"]=signature(r)
    if r.get("failure"):
        out["failure"]=True
    else:
        verify_network_packet(r)
        out.update(usage=r["usage"],submission_sha256=digest(r["raw"]),invalid=bool(r.get("invalid")))
    check_public_packet(out)
    return out


def check_public_packet(r,extra=()):
    import re
    keys={"batch","num","model","effort","prompt_sha256","started","strict","packet_sha256"}|set(extra)
    if "agent" in r:
        require(re.fullmatch(r"[0-9a-f]{24}",r["agent"]),"Non-anonymous identifier")
        keys.add("agent")
    if r.get("failure"):
        keys.add("failure")
        require(r["failure"] is True,"Invalid transport marker")
    else:
        keys.update(("usage","invalid","submission_sha256"))
        require("agent" in r and type(r["invalid"]) is bool,"Missing submission data")
        use=r["usage"]
        require(set(use)=={"input_tokens","cached_input_tokens","cache_write_input_tokens",
                           "output_tokens","reasoning_output_tokens"}
                and all(type(v) is int and v>=0 for v in use.values())
                and use["cached_input_tokens"]<=use["input_tokens"]
                and use["reasoning_output_tokens"]<=use["output_tokens"],"Invalid usage")
    require(set(r)==keys and r["strict"] is True and type(r["num"]) is int and r["num"]>0 and
            re.fullmatch(r"[A-Za-z0-9.-]{2,65}",r["batch"]) and
            re.fullmatch(r"[0-9TZ.:+\-]{19,36}",r["started"]) and
            all(re.fullmatch(r"[0-9a-f]{64}",r[k])for k in keys if k.endswith("_sha256")),
            "Noncanonical public packet")


def check_response(r, batch, job, earliest, model, used, failure=False, public_fields=None):
    require(r["batch"] == batch and r["num"] == job["num"] and
            r["prompt_sha256"] == job["prompt_sha256"] and before(earliest, r["started"]) and
            r["model"] == model == r.get("event_model", model) and r["effort"] == LEVEL and
            r.get("strict") is True and bool(r.get("failure")) == failure, "Reply provenance")
    verify_network_packet(r)
    if r.get("agent"):
        require(r["agent"] not in used, "Reused context")
        used.add(r["agent"])
    if public_fields is not None:
        check_public_packet(r,public_fields)
        return
    if failure:
        return
    usage = r["usage"]
    require(r.get("agent") and isinstance(r["raw"], str) and
            0 <= usage["cached_input_tokens"] <= usage["input_tokens"] and
            0 <= usage["reasoning_output_tokens"] <= usage["output_tokens"], "Missing usage")
    require(not r.get("nonmessage_events") or r.get("invalid"), "Unexpected tool use")


def probe_status(log, seen):
    short = dict(id="sol-preflight-29", problem="Which number is divisible by seven?",
                 prefix="We have to select one of the following positive integers.",
                 options={"A": "18", "B": "35", "C": "46"}, gold="B")
    requests = Counter()
    for x in log["preflight"]:
        r = x["reply"]
        require(x["phase"] == "non-benchmark" and r["effort"] == LEVEL and r["strict"],
                "Not a preflight request")
        require(r.get("event_model", r["model"]) == r["model"], "Model changed")
        if r.get("agent"):
            require(r["agent"] not in seen, "Duplicate probe")
            seen.add(r["agent"])
        if x["view"] == "long":
            require(x["tokens"] == 196151 and r["model"] == MODEL and
                    r["usage"]["input_tokens"] >= x["tokens"] and
                    v.cli_answer(dict(short, options={"A": "ACB", "B": "CAB", "C": "CBA"}),
                                 "original", "full", r)["correct"], "Capacity probe")
        else:
            require(x["view"] == "short" and digest(fr.next_prompt(short, "original")) ==
                    r["prompt_sha256"], "Unexpected trial prompt")
            if r["model"] == v.SOL:
                require(r.get("failure") and PROBE in r.get("transport", []), "Sol probe changed")
            else:
                require(not r.get("failure") and v.cli_answer(short, "original", "full", r)["correct"],
                        "Failed short format probe")
        requests[r["model"], x["view"]] += 1
    require(requests == Counter({(v.SOL, "short"): 3, (MODEL, "short"): 1,
                                 ("gpt-6-luna", "short"): 1, (v.REVIEWER, "short"): 1,
                                 (MODEL, "long"): 1}), "Preflight coverage")


def family_key(a):
    src, uid = f.origin(card(a,0))
    if src == "Papers":
        uid = uid.removeprefix("arxiv/").split("v")[0]
        require(uid==a["source_record"]["version"].split("v")[0], "arXiv alias")
    elif src == "HLE":
        ix = a["source_record"]["row_zero_based"]
        require(uid==fs.hle_sources()["revision"][ix]["id"], "HLE alias")
    return src, uid


def check_family(a, cache, checker=verify_pair):
    uid, opts = a["name"], a["options"]
    require(a["split"] in SPLITS and a["intent"] in list(f.AXES) and a["level"] in (1, 2, 3)
            and list(opts) in [list("AB"), list("ABC")] and len(set(opts.values())) == len(opts)
            and len(a["gold"]) == 2 and len(set(a["gold"])) == 2 and
            len(a["rival"]) == 2 and all(x in opts and y in opts and x != y
            for x,y in zip(a["gold"],a["rival"])), uid)
    if cache:
        v.source_check(a, cache)
    require(a["events"] and a["cut"] == max(e[2] for e in a["events"]) <= a["source_chars"], uid)
    for view in ("full", "short", "neutral", "trim", "stem"):
        q, t = [card(a, i, view) for i in (0, 1)]
        x, y = a["opening"]
        if view == "stem":
            require(not q["prefix"] and not t["prefix"], "History masking")
        else:
            require(x != y and q["prefix"].count(x) == t["prefix"].count(y) == 1 and
                    q["prefix"].replace(x, y, 1) == t["prefix"], "Single change " + uid)
        for z in (q, t):
            for order in ORDERS:
                p = fr.next_prompt(z, order)
                require(p.split("\n\n", 2)[2] == f.prompt_for(z, order).split("\n\n", 2)[2], uid)
    # Proof checkers have no answer key, rating or solver response as input.
    found = checker({k: z for k, z in a.items() if k not in ("gold", "rival", "preference_evidence")})
    require(found == a["gold"], "Proof " + uid)
    for i, action in enumerate(found):
        q = card(a, i)
        for sequence in permutations(opts):
            permuted = dict(zip(opts, (opts[k] for k in sequence)))
            gold = next(k for k, value in permuted.items() if value == opts[action])
            # These are offline unit tests, not answer records.
            for k in permuted:
                perm = dict(q, options=permuted, gold=gold)
                raw = json.dumps(dict(reason="test", answer=k))
                result = v.cli_answer(perm, "original", "full", dict(raw=raw))
                require(result["correct"] == (permuted[k] == opts[action]), "Mapping " + uid)
        v.check_cli(q)


def compact_verdict(job,db,score):
    """Store only finite reviewer labels, offsets into the question, or a displayed choice."""
    if job["role"] not in ("blind","audit"):
        return score
    result={}
    for uid in job["ids"]:
        note=dict(score[uid])
        if "anchor" in note:
            text=note.pop("anchor")
            note["length"]=len(text)
        result[uid]=note
    return result


def decode_verdict(job,db,value):
    role=job["role"]
    if role not in ("blind","audit"):
        q=v.question(db,job["id"])
        letter=value["choice"] if value["valid"] else None
        require(letter is None or type(letter) is str and letter in q["options"],"Displayed choice")
        result=dict(f.score_choice(q,job["order"],letter or "",job["view"]),valid=letter is not None)
        require(signature(result)==signature(value),"Different displayed choice score")
        return result
    require(set(value)==set(job["ids"]),"Incomplete public vote")
    votes={}
    for uid,d in value.items():
        allowed={"primary","secondary","risk"}|({"choice"}if role=="blind" else {"rival","need","distance","length"})
        require(set(d)<=allowed and (not d or d["primary"] in list(f.AXES+"MU")) and
                d.get("secondary") in [None,*f.AXES,"-"] and d.get("risk") in
                (None,"OK","TIE","GAP","WRONG","CUE","LOW","UNC"),"Reviewer fields")
        q=v.question(db,uid)
        require(d.get("choice") in [None,"?",*q["options"]] and
                d.get("rival") in [None,*q["options"]] and d.get("rival")!=q["gold"] and
                d.get("need") in (None,"Y","N","?") and ("distance"in d)==("length"in d),"Review label")
        row=dict(d)
        if "length" in row:
            size,offset=row.pop("length"),row["distance"]
            text=q["prefix"]
            require(row["need"]=="Y" and type(size)is int and 10<=size<=85 and type(offset)is int and
                    0<=offset<=len(text)-size,"Invalid quoted interval")
            end=len(text)-offset
            row["anchor"]=text[end-size:end]
            require(text.rindex(row["anchor"])==end-size,"Quoted interval")
        votes[uid]=row
    return votes


def form_labels(job,r):
    out={}
    for u in job["ids"]:
        key=f.card_key(job["code"],u)
        t=f.keyed(r["raw"],key).split()
        ok=(not r.get("invalid") and len(t)==3 and t[0]==key and t[1] in list("YN?") and t[2] in list("QDFLN?"))
        out[u]="".join(t[1:]) if ok else "??"
    return out


def inspect_batches(log, db, groups, seen):
    public=log.get("publication")=="categorical-v1"
    if public:
        require(log["version"] in ("5.5","5.6"),"Unexpected public ledger")
    votes, answers = defaultdict(dict), defaultdict(dict)
    prior, prompt_ids, batches, pending, usage = {}, set(), set(), Counter(), Counter()
    audit_done = {}
    for b in log["batches"]:
        cohort, name, role = b["cohort"], b["name"], b["role"]
        keys, at = groups[cohort]
        require(role in ("blind", "audit", "dev", "control") and name not in batches
                and before(at, b["created"]), "Batch metadata")
        batches.add(name)
        review = role in ("blind", "audit")
        expected = v.REVIEWER if review else MODEL
        require(b["model"] == expected and b["effort"] == LEVEL, "Model or effort")
        jobs = [rec["job"] for rec in b["records"]]
        require(jobs and signature(jobs) == b["sha256"], "Batch manifest")
        if review:
            require(Counter((u, j["rater"]) for j in jobs for u in j["ids"]) ==
                    Counter(product(keys, RATERS)), "Reviewer coverage")
        else:
            eligible = [a for a in log["cohorts"] if a["name"] == cohort][0]["families"]
            allowed = {t["id"] for a in eligible if a["split"] == "development"
                       for panel in [v.adjudicate(a, votes)] if panel["eligible"] for t in panel["rows"]}
            if role == "dev":
                require(Counter((j["id"], j["order"]) for j in jobs) ==
                        Counter(product(allowed, ORDERS)), "Development coverage")
        for pos, rec in enumerate(b["records"], 1):
            j = rec["job"]
            require(j["num"] == pos and j["phase"] == "v51" and j["role"] == role, "Batch position")
            if review:
                require(j["rater"] in list(RATERS) and j["code"].endswith(j["rater"]) and
                        len({db[u][0]["problem_id"] for u in j["ids"]}) == len(j["ids"]), "Review mixing")
                if role == "audit":
                    require(all((j["code"], u) in prior for u in j["ids"]), "No blind entry")
            else:
                u, view = j["id"], j["view"]
                require(u in allowed and u in keys and j["order"] in ORDERS and
                        (view == "full" if role == "dev" else view in ("short", "trim", "neutral", "stem"))
                        and before(audit_done[u], b["created"]), "Eligibility")
                if view == "full":
                    a, i = db[u]
                    require(a["input_tokens"][i][ORDERS.index(j["order"])] == j["tokens"], u)
            if public and role=="audit":
                # Audit prompts include the first review verbatim. Only the local replay
                # can regenerate that field. The frozen batch digest binds these hashes.
                ph=j["prompt_sha256"]
            else:
                ph=digest(v.render(j, db, prior))
            require(ph == j["prompt_sha256"] and ph not in prompt_ids, "Prompt identity")
            prompt_ids.add(ph)
            for err in rec.get("failures", []):
                check_response(err, name, j, b["created"], expected, seen, True,() if public else None)
            if "reply" not in rec:
                require(not ("score" in rec or "sha256" in rec), "Score without reply")
                pending[name] += 1
                continue
            r = rec["reply"]
            check_response(r, name, j, b["created"], expected, seen,public_fields=() if public else None)
            if public:
                score=decode_verdict(j,db,rec["score"])
                require(compact_verdict(j,db,score)==rec["score"] and
                        signature([r,rec["score"]])==rec["sha256"],"Projected review or grade")
                if role=="blind":
                    for u in j["ids"]:
                        prior[j["code"],u]=r["packet_sha256"]
            else:
                score=v.grade(j,db,r,prior)
                require(score==rec["score"] and signature([r,score])==rec["sha256"],"Reply/score")
            usage.update(r["usage"])
            if review:
                for u in j["ids"]:
                    require(j["rater"] not in votes[role, u], "Duplicate vote")
                    votes[role, u][j["rater"]] = score[u]
                    if role == "audit":
                        audit_done[u] = max(audit_done.get(u, ""), r["started"])
            else:
                require(j["order"] not in answers[u,view], "Repeated score")
                answers[u,view][j["order"]] = score
    return votes, answers, pending, usage


def verify(log, cache=None):
    require(__debug__, "Run Python without -O to enable proof checks")
    require(log["digest"] == signature({k: z for k, z in log.items() if k != "digest"}), "Ledger")
    require(log["previous"] == digest(v.OUT) and log["v5_lock"] == digest(f.D / "candidate.json")
            == fr.LOCK_HASH and log["model"] == MODEL and log["prompt"] == fr.NEXT_FORMAT and
            log["reviewer"] == v.REVIEWER and log["effort"] == LEVEL, "Baseline")
    seen, db, groups = set(), {}, {}
    for filename in ("reviews.jsonl", "responses.jsonl", "external.jsonl"):
        for row in f.read(f.D/filename):
            for k in ("reply", "overlap"):
                if k in row:
                    seen.add(row[k]["agent"])
    previous = obj(v.OUT)
    seen.update(r["reply"]["agent"] for b in previous["batches"] for r in b["records"] if "reply" in r)
    probe_status(log, seen)
    historical = {fs.mother(q) for q in f.cards().values()}
    historical.update(family_key(a) for c in previous["cohorts"] for a in c["families"])
    for g in log["cohorts"]:
        name, arr = g["name"], g["families"]
        require(name not in groups and signature(arr) == g["fingerprint"] == REGISTERED[name],
                "Unexpected registration " + name)
        for a in arr:
            check_family(a, cache)
            source = family_key(a)
            require(source not in historical, "Source overlap")
            historical.add(source)
        sub = v.material(arr)
        require(len(sub) == 2*len(arr) and not set(sub).intersection(db), "Duplicate item")
        db.update(sub)
        groups[name] = set(sub), g["utc"]
    require(groups.keys() == REGISTERED.keys(), "Missing cohort")
    votes, answers, pending, usage = inspect_batches(log, db, groups, seen)
    return db, votes, answers, pending, usage, seen


def results(log, verified, detail):
    db, votes, answers, pending, usage, _ = verified
    total, eligible, reviewed = Counter(), [], 0
    for group in log["cohorts"]:
        for a in group["families"]:
            if any(len(votes[role,card(a,i)["id"]]) != 3 for i in range(2) for role in ("blind","audit")):
                continue
            h = v.adjudicate(a, votes)
            reviewed += 1
            if h["eligible"]:
                eligible.append(a["name"])
            codes = []
            for q in h["rows"]:
                r = answers.get((q["id"], "full"), {})
                if len(r) == 2:
                    total[sum(z["correct"] for z in r.values())] += 1
                codes.append("".join(r[o].get("restored") or "-" for o in ORDERS if o in r))
            if detail:
                print(a["name"], a["split"], a["intent"], a["gold"], h["eligible"], codes,
                      [(q["primary"], q["risk"], q["exclude"]) for q in h["rows"]])
    print("Current new items", len(db), "pairs reviewed", reviewed, "pairs eligible", len(eligible))
    print("Development only, both/one/neither", [total[i] for i in (2,1,0)],
          "pending calls", dict(pending), "preflight excluded", dict(usage))


# Old and new development scores have different lineages. Neither the first
# edition's held-out results nor any later locked scores enter the selector.
SEED = "MathTasteBench/20261229/5.1"
SIZES = {"AoPS":180, "HLE":132, "Lean":180, "Papers":108}
MIX = {(s,w):n for s,x,y in [("AoPS",46,134),("HLE",23,109),
       ("Lean",0,180),("Papers",0,108)] for w,n in [(2,x),(3,y)]}
KEYS = {(2,"A"):34,(2,"B"):35,(3,"A"):177,(3,"B"):177,(3,"C"):177}


def stable(x):
    return digest(SEED + "/" + str(x))


def existing():
    qs = f.read(f.D/"candidate.json")
    items = [r for r in obj(f.D/"candidate.json")["items"] if r["v5"]]
    entries = OrderedDict()
    for r, q in zip(sorted(items, key=lambda x:x["v5"]), qs):
        uid = r["id"]
        require(uid == q["id"] and q["gold"] == r["key"] and len(q["options"]) == r["width"], uid)
        e = {k:r[k] for k in ("source", "mother", "split", "primary", "secondary", "key", "rival",
                              "width", "template", "chars", "source_chars", "paired_with",
                              "distance", "v5", "wave", "summary", "route", "tokens")}
        e.update(origin="5.0", id=uid, subject=q.get("subject") or r["subject"],
                 visibility=r["visible"], depth=r["proposed_depth"], intent=r["origin_label"],
                 initial=r["blind"], final=r["audit"], risk=r["verdicts"],
                 single_factor=bool(r["paired_with"] and r["wave"]), card_sha256=signature(q),
                 screen=r["dev_restored"], verified=r["adjudication"] is not None)
        require(e["split"]=="development" or not e["screen"], "Hidden result used")
        entries[uid] = e
    require(len(entries)==600, "Prior edition")
    return entries, dict(zip(entries, qs))


def screened(a, votes, old):
    special = old and a["name"] in ("mirror", "chains", "tiles")
    if special:
        # Evidence amendments and all six votes predate this iteration.
        votes = dict(votes)
        for i in (0,1):
            uid = card(a, i)["id"]
            votes["audit",uid] = votes["clarified",uid]
    panel = v.adjudicate(a, votes)
    if "comparison" in a or a["name"] == "pivot":
        panel["eligible"] = False
        panel["omit"] = "target contrast" if "comparison" in a else "recent row-order cue"
    return panel, special


def pool(log, verified, partial=False):
    db, votes, answers, pending, _, _ = verified
    if not partial:
        require(not pending, "Incomplete review/screen")
    prior = obj(v.OUT)
    _, previous, _ = v.verify(prior)
    items, cards = existing()
    panels = []
    for data, ratings, old in ((prior,previous,True),(log,votes,False)):
        for group in data["cohorts"]:
            for a in group["families"]:
                missing = any(set(ratings.get((role,card(a,i)["id"]),{}))!=set(RATERS)
                              for role in ("blind","audit") for i in (0,1))
                if missing and partial:
                    continue
                require(not missing, "Incomplete panel " + a["name"])
                panel, amended = screened(a, ratings, old)
                panels.append(panel)
                if not panel["eligible"]:
                    continue
                for i, r in enumerate(panel["rows"]):
                    uid = r["id"]
                    q = card(a,i)
                    if amended:
                        q = v.clarify(q)
                    screen = None
                    if not old and a["split"]=="development":
                        pair = answers.get((uid,"full"),{})
                        if not partial:
                            require(set(pair) == set(ORDERS), "Incomplete development screen " + uid)
                        if set(pair) == set(ORDERS):
                            screen = "".join(pair[o].get("restored") or "-" for o in ORDERS)
                    require(uid not in items and r["primary"] in list(f.AXES), uid)
                    partner = panel["rows"][1-i]["id"]
                    items[uid] = dict(origin="early" if old else group["name"], id=uid,
                        source=f.origin(q)[0], mother=family_key(a)[1], split=a["split"],
                        primary=r["primary"], secondary=r["secondary"], key=q["gold"],
                        rival=r["rival"], width=len(q["options"]), template=a["name"],
                        subject=a["subject"], chars=len(q["prefix"]), source_chars=a["source_chars"],
                        paired_with=partner, distance=r["distance"], v5=None, wave=None, summary=None,
                        route=None, tokens=a["input_tokens"][i][0], single_factor=True,
                        initial="".join(k or "?" for k in r["initial"]),
                        final="".join(k or "?" for k in r["final"]), risk=r["risk"],
                        screen=screen, card_sha256=signature(q), verified=bool(amended),
                        intent=a["intent"], level=a["level"], depth=a.get("depth"),
                        visibility=a["visibility"], evidence=a["hinge"])
                    cards[uid] = q
    return items, cards, panels


def merit(r):
    """Preference to keep a row. The magnitudes are selection weights, never scores."""
    anchor = (r["distance"] or 0)>=1000
    unanimous = len(set(r["final"]))==1
    dev = r["screen"] if r["split"]=="development" else None
    if r["v5"]:
        # Preserve old pairs and long histories unless a stronger trade is available.
        terms = dict(base=36, paired=4*bool(r["paired_with"]), distant=6*anchor,
                     long=18*(r["chars"]>=5000)+30*(r["chars"]>=10000),
                     proof_route=18*(r["primary"]=="P" and r["route"]=="L"),
                     prior_agreement=3*unanimous, prior_questions=-7*(r["risk"].count("OK")<3),
                     repeat_summary=-9*(r["summary"] and r["primary"]=="R"),
                     passed_screen=-19*(dev==r["key"]*2), unseen=7*(dev is None))
    else:
        # Do not award mistakes. A joint failure is reason to review, not to admit.
        terms = dict(pair=27, new_source=3*(r["origin"]!="early"), distant=6*anchor,
                     strength=2*(r["level"]==3), focus=4*(r["primary"] in "RB"),
                     agreement=3*unanimous, qualifications=-8*(r["risk"].count("OK")<3),
                     passed_screen=-10*(dev==r["key"]*2), unseen=4*(r["split"]=="heldout"))
    return {k:v for k,v in terms.items() if v}


def value(r):
    return sum(merit(r).values())*1000000 + int(stable(r["id"])[:8],16)%1000


def constraints(items):
    """Exact margins and whole-pair constraints. Slot numbers are not matched items."""
    rows = list(items.values())
    def count(filt, lo, hi=None):
        return {i:1 for i,r in enumerate(rows) if filt(r)}, lo, lo if hi is None else hi
    yield count(lambda r:True,600)
    for cell,n in MIX.items():
        yield count(lambda r:(r["source"],r["width"]) == cell, n)
    for cell,n in KEYS.items():
        yield count(lambda r:(r["width"],r["key"]) == cell,n)
    for axis in f.AXES:
        yield count(lambda r:r["primary"]==axis,150)
    index = {u:i for i,u in enumerate(items)}
    for i,r in enumerate(rows):
        if r["paired_with"]:
            j=index[r["paired_with"]]
            require(rows[j]["paired_with"]==r["id"], "Orphan pair")
            if i<j:
                yield {i:1,j:-1},0,0
    yield count(lambda r:r["split"]=="heldout",150,205)
    yield count(lambda r:(r["distance"] or 0)>=1000,139,600)
    yield count(lambda r:r["primary"]=="R" and r["summary"],0,22)
    for s in f.SOURCES:
        for k in f.AXES:
            yield count(lambda r:r["source"]==s and r["primary"]==k,10,70)
    # Keep the rare long contexts as well as the new short decisions.
    for k in (5000,10000):
        yield count(lambda r:r["chars"]>=k, sum(bool(r["v5"]) and r["chars"]>=k for r in rows), 600)


def check_choice(items, chosen):
    require(len(chosen)==600 and set(chosen)<=set(items), "Selection coverage")
    x=[u in chosen for u in items]
    for i,(terms,lo,hi) in enumerate(constraints(items)):
        require(lo<=sum(w*x[k] for k,w in terms.items())<=hi, "Margin " + str(i))
    splits=defaultdict(set)
    for uid in chosen:
        r=items[uid]
        splits[r["source"],r["mother"]].add(r["split"])
    require(all(len(s)==1 for s in splits.values()), "Mother split")
    return sum(value(items[k]) for k in chosen)


def select(items):
    import numpy as np
    from scipy.optimize import milp, Bounds, LinearConstraint
    from scipy.sparse import coo_matrix
    i,j,w,low,high=[],[],[],[],[]
    for row,(eq,lo,hi) in enumerate(constraints(items)):
        low.append(lo)
        high.append(hi)
        for k,b in eq.items():
            i.append(row)
            j.append(k)
            w.append(b)
    mat=coo_matrix((w,(i,j)),shape=(len(low),len(items))).tocsc()
    opt=milp([-value(r) for r in items.values()], integrality=np.ones(len(items)),
             bounds=Bounds(0,1), constraints=LinearConstraint(mat,low,high),
             options={"mip_rel_gap":0.0})
    require(opt.success,str(opt.message))
    chosen={uid for uid,x in zip(items,opt.x) if x>0.5}
    require(abs(check_choice(items,chosen)+opt.fun)<0.01, "Solver result")
    return chosen


def layout(items, chosen):
    # Preserve original indices for every unchanged item, match by source and width.
    ids = [uid for uid,r in items.items() if r["v5"]]
    prior = ids.copy()
    for cell in MIX:
        inside=lambda u:(items[u]["source"],items[u]["width"])==cell
        slots=[i for i,u in enumerate(ids) if u not in chosen and inside(u)]
        new=sorted(u for u in chosen if not items[u]["v5"] and inside(u))
        require(len(slots)==len(new), "Slot sizes")
        for u in sorted(new,key=stable):
            def preference(i):
                r=items[ids[i]]
                return (r["primary"]!=items[u]["primary"],r["key"]!=items[u]["key"],i)
            i=min(slots,key=preference)
            slots.remove(i)
            ids[i]=u
    require(set(ids)==set(chosen), "Placement")
    return list(zip(prior,ids))


BATCH = "s51-release"
VERSION = "5.1"
MANIFEST = "brief-reason-json-v1"
# Pin the final file after the prospective lock. Analysis code is not part of the protocol.
LOCK = "4a5fe7bb10b8cb4f0c0137b5aacb47beccbfb674153def6f8025f95a25104b9c"


def protocol_hash():
    from evaluate import answer
    from evaluate_paired import rotate
    from compare_sol import CONFIG, TEMPLATES
    procedures = [fr.next_prompt, f.prompt_for, f.history, f.challenge.render, f.challenge.v1.render,
                  rotate, answer, f.score_choice, v.cli_answer]
    return signature([CONFIG["instruction"], TEMPLATES,
                      [inspect.getsource(h).strip() for h in procedures]])


def planned(items, questions):
    """Each 100-call block has both orders for 15/11/15/9 questions. No shared context."""
    by_id = {q["id"]: q for q in questions}
    require(list(by_id)==[r["id"] for r in items] and len(items)==600, "Order")
    bins = [[] for _ in range(12)]
    for s in f.SOURCES:
        rows = sorted((r for r in items if r["source"]==s), key=lambda r:stable("block/"+r["id"]))
        for i,r in enumerate(rows):
            for o in ORDERS:
                bins[i%12].append((r["id"],o))
    jobs = []
    for block, pairs in enumerate(bins,1):
        require(len(pairs)==100, "Block size")
        for u,o in sorted(pairs, key=lambda pair:stable("call/"+"/".join(pair))):
            q = by_id[u]
            prompt = fr.next_prompt(q,o)
            require(prompt.split("\n\n",2)[2] == f.prompt_for(q,o).split("\n\n",2)[2], "Input drift")
            jobs.append(dict(phase="official", role="locked", id=u, order=o, block=block,
                             num=len(jobs)+1, prompt_sha256=digest(prompt)))
    require(len({j["prompt_sha256"] for j in jobs})==1200 and
            Counter((j["id"],j["order"]) for j in jobs)==Counter(product(by_id,ORDERS)), "Job coverage")
    return jobs


def lengths(questions, measure):
    return {q["id"]:[measure(fr.next_prompt(q,o)) for o in ORDERS] for q in questions}


def assemble(log, stamp, pool_data, chosen, tokens):
    items,cards,panels = pool_data
    objective = check_choice(items,chosen)
    pairs = layout(items,chosen)
    change = [(x,y) for x,y in pairs if x!=y]
    selected = [cards[y] for _,y in pairs]
    new = [cards[y] for _,y in change]
    require(log.get("questions")==new, "Supplement does not match selection")
    prospect, = (x for x in log["decisions"] if x.get("study")=="selection before history controls complete")
    require(prospect["changed"]==len(new) and prospect["questions"]==f.challenge.fingerprint(selected)
            and before(prospect["utc"],stamp) and prospect["protocol"]==protocol_hash(),
            "Selection changed after development")
    require(fr.NEXT_FORMAT==MANIFEST and all(
        before(rec["reply"]["started"],stamp) for b in log["batches"] for rec in b["records"]),
        "Invalid selection date or protocol")
    questions = [dict(file="../v5/candidate.json", count=600, sha256=fr.LOCK_HASH),
                 dict(file=TRIAL.name, count=len(new), sha256=digest(TRIAL),
                      include_ids=[y for _,y in change], replace_ids=[x for x,_ in change])]
    # Keep exclusion evidence alongside the material, with all original panels in the ledgers.
    excluded = [u for u in panels if not u["eligible"]]
    replaced = {y:x for x,y in change}
    require(tokens.keys()==chosen and all(len(a)==2 and all(type(x) is int and 0<x<=196151 for x in a)
            for a in tokens.values()),"Visible token coverage")
    rows = [dict(items[y], number=i, replaces=replaced.get(y), weights=merit(items[y]),
                 visible_tokens=tokens[y])
            for i,(_,y) in enumerate(pairs,1)]
    omitted = [dict(id=u, weights=merit(items[u]), origin=items[u]["origin"])
               for u in items if u not in chosen]
    jobs=planned(rows,selected)
    require(signature(jobs)==prospect["jobs"], "Job order after development")
    return dict(edition=VERSION, status="locked candidate", count=600, question_files=questions,
                fingerprint=f.challenge.fingerprint(selected), locked_utc=stamp,
                previous=fr.LOCK_HASH, seed=SEED, objective=objective, excluded=excluded, omitted=omitted,
                metric="Both orders correct. Invalid final JSON is wrong. No length cutoff.",
                comparator="No Sol threshold for Luna.", model=MODEL, effort=LEVEL,
                prompt=MANIFEST, protocol_sha256=protocol_hash(), batch=BATCH, jobs=jobs,
                jobs_sha256=signature(jobs), items=rows)


def check_lock(log, verified, reselect=False, locked=None):
    if locked is None:
        require(LOCK and digest(CANDIDATE)==LOCK, "Candidate changed")
        locked=obj(CANDIDATE)
    data=pool(log,verified)
    ids={r["id"] for r in locked["items"]}
    tokens={r["id"]:r["visible_tokens"] for r in locked["items"]}
    check_controls(log, verified)
    require(assemble(log,locked["locked_utc"],data,ids,tokens)==locked, "Selection or plan changed")
    if reselect:
        require(select(data[0])==ids, "Reselection changed")
    qs = f.read(CANDIDATE)
    require(f.challenge.fingerprint(qs)==locked["fingerprint"], "Question fingerprint")
    aliases={card(a,i)["id"]:family_key(a) for p in (obj(v.OUT),log)
             for g in p["cohorts"] for a in g["families"] for i in (0,1)}
    for q,r in zip(qs,locked["items"]):
        require(q==data[1][r["id"]] and r["card_sha256"]==signature(q) and
                (r["source"],r["mother"])==(fs.mother(q) if r["v5"] else aliases[r["id"]]) and
                r["chars"]==len(q["prefix"]) and r["width"]==len(q["options"]) and
                r["rival"] in q["options"] and r["rival"]!=r["key"]==q["gold"], q["id"])
    return locked,qs


def check_controls(log, verified):
    """The last three cohorts were registered before any of their screens returned."""
    _, votes, answers, _, _, _ = verified
    spec, = (d for d in log["decisions"] if d.get("study")=="history controls")
    require(spec["cohorts"]==["s51m","s51n","s51o"] and
            spec["views"]==["short","neutral","trim","stem"], "Control registration")
    for group in log["cohorts"]:
        for a in group["families"]:
            h = v.adjudicate(a, votes)
            if a["split"]!="development" or not h["eligible"]:
                continue
            views = ["full"]
            if group["name"] in spec["cohorts"]:
                views += spec["views"]
            elif a["name"] in ("envelopes","modes","quintics","replies"):
                views += ["short","neutral"]
            for i,r in enumerate(h["rows"]):
                for view in views:
                    if view=="stem" and i==1:
                        continue
                    pair=answers.get((r["id"],view),{})
                    require(set(pair)==set(ORDERS), "Missing "+view+" "+r["id"])
                    if view=="stem":
                        require(all(z["correct"] is None for z in pair.values()),"Unscorable stem")
    for b in log["batches"]:
        if b["cohort"] in spec["cohorts"] and b["role"] in ("dev","control"):
            require(before(spec["utc"],b["created"]), "Control registration timing")


def record(job, q, reply, failures=()):
    row = dict(job=job)
    if failures:
        row["failures"]=list(failures)
    if reply is not None:
        score = v.cli_answer(q,job["order"],"full",reply)
        row.update(reply=reply, score=score, sha256=signature([reply,score]))
    return row


def check_results(lock, questions, used, records, complete=False):
    """Replay every terminal answer. Missing responses never become guessed answers."""
    cards = {q["id"]:q for q in questions}
    used = set(used)
    pairs, stats, order = defaultdict(dict), Counter(), []
    failures = 0
    for rec in records:
        j=rec["job"]
        n=j["num"]
        require(1<=n<=len(lock["jobs"]) and lock["jobs"][n-1]==j, "Unknown job")
        order.append(n)
        uid,o=j["id"],j["order"]
        errs=rec.get("failures",[])
        reply=rec.get("reply")
        t=lock["locked_utc"]
        for err in errs:
            check_response(err, lock["batch"], j, t, lock["model"], used, True)
            t=err["started"]
            failures+=1
        require((reply is not None or errs) and rec==record(j,cards[uid],reply,errs), "Response changed")
        if reply is not None:
            check_response(reply, lock["batch"], j, t, lock["model"], used)
            require(o not in pairs[uid],"Duplicate answer")
            pairs[uid][o]=rec["score"]
            stats.update(reply["usage"])
    require(order==sorted(set(order)), "Repeated or unordered record")
    missing=[j["num"] for j in lock["jobs"] if j["order"] not in pairs.get(j["id"],{})]
    if complete:
        require(not missing and len(pairs)==600, "Unfinished release evaluation")
    return dict(answers=pairs, usage=stats, failures=failures, missing=missing)


def pair_counts(rows, data):
    results=Counter()
    for r in rows:
        p=data.get(r["id"],{})
        if set(p)!=set(ORDERS):
            results["partial"]+=1
            continue
        x,y=(p[o] for o in ORDERS)
        results["n"]+=1
        results[("neither","one","both")[int(x["correct"])+int(y["correct"])]]+=1
        results["original"]+=int(x["correct"])
        results["rotated"]+=int(y["correct"])
        results["invalid"]+=int(not x["valid"])+int(not y["valid"])
        if x["valid"] and y["valid"]:
            results["valid_pairs"]+=1
            if x["restored"]!=y["restored"]:
                results["changed"]+=1
            elif not x["correct"]:
                results["same_wrong"]+=1
                results["same_rival"]+=int(x["restored"]==r["rival"])
    return results


def contrast(rows, cards, data):
    items={r["id"]:r for r in rows}
    groups=Counter()
    for u,x in items.items():
        t=x["paired_with"]
        if not t or t not in items or t<=u:
            continue
        p,q=cards[u],cards[t]
        if set(data.get(u,{}))!=set(ORDERS) or set(data.get(t,{}))!=set(ORDERS):
            continue
        # Compare mathematical actions, even when the letters were reassigned.
        def action(z,o):
            return z["options"].get(data[z["id"]][o]["restored"])
        require(p["options"][p["gold"]]!=q["options"][q["gold"]],"Identical best actions")
        changes=sum(None not in (action(p,o),action(q,o)) and action(p,o)!=action(q,o) for o in ORDERS)
        allfour=fr.both(data[u]) and fr.both(data[t])
        require(not allfour or changes==2,"Wrong order map")
        groups["pairs"]+=1
        groups["four"]+=allfour
        groups["switch"]+=changes==2
        groups["comparable"]+=int(set(p["options"].values())==set(q["options"].values()))
    return groups


def coverage(rows):
    from statistics import median
    def stats(group, field):
        data=sorted(r[field] for r in group if r.get(field) is not None)
        return [len(data),median(data),data[(9*len(data)-1)//10],
                *(sum(x>=k for x in data) for k in (1000,5000,10000))] if data else [0]
    print("Coverage per field: n median p90 >=1k >=5k >=10k")
    def enriched(r):
        return dict(r, visible_input=r["visible_tokens"][0],
                    depth_bound=min(r["depth"]) if isinstance(r["depth"],list) else r["depth"])
    for field in ("primary","source"):
        for k,group in sorted(fr.partition([enriched(z) for z in rows],lambda z:z[field]).items()):
            print(k,len(group),dict(Counter(r["visibility"] for r in group)))
            for key in ("source_chars","chars","visible_input","distance"):
                print(" ",key,stats(group,key))
            print("  claimed depth",dict(Counter(r["depth_bound"] for r in group)))
    for flag in (True, False):
        subset=[r for r in rows if bool(r["v5"])==flag]
        print("retained" if flag else "added",len(subset),"intended rows / adjudicated columns RCBP")
        for a in f.AXES:
            print(a,[sum(r["intent"]==a and r["primary"]==z for r in subset) for z in f.AXES])
        print("Secondary",dict(Counter(z["primary"]+z["secondary"] for z in subset if z["secondary"])))
    print("Sparse source by dimension",f.AXES)
    for s in f.SOURCES:
        print(s,[sum(z["source"]==s and z["primary"]==k for z in rows) for k in f.AXES])


def design(lock, detail=False):
    items=lock["items"]
    print("Candidate",lock["edition"],lock["model"],lock["effort"],lock["prompt"],lock["locked_utc"])
    print("Count",len(items),"mothers",len(fr.partition(items,fr.cluster)),
          "added",sum(not z["v5"] for z in items),"pairs",sum(bool(z["paired_with"]) for z in items)//2,
          "holdout",sum(z["split"]=="heldout" for z in items))
    for key in ("primary","source","width","visibility"):
        print(key,dict(Counter(r[key] for r in items)))
    for subset, title in [(items,"all"),([x for x in items if x["v5"]],"old"),
                          ([x for x in items if not x["v5"]],"added")]:
        for key in ("initial","final"):
            value=f.abilities.agreement([r[key] for r in subset])
            print(title,key,"unanimous",value["unanimous"],"/",len(subset),
                  "Fleiss kappa",round(value["fleiss_kappa"],5),value["disagreements"])
    print("Longest public prompt",max(max(r["visible_tokens"]) for r in items),
          "input list digest",lock["jobs_sha256"])
    if detail:
        coverage(items)


def release(lock, questions, result, detail=False, bootstrap=False):
    rows=lock["items"]
    answers=result["answers"]
    miss=result["missing"]
    print("Finished calls",sum(map(len,answers.values())),"missing",len(miss),miss[:12],
          "failed attempts",result["failures"],"usage",dict(result["usage"]))
    print("Partial" if miss else "Complete",dict(pair_counts(rows,answers)))
    if miss:
        return
    print("Mother weighted",fr.by_mother(rows,answers))
    cards={q["id"]:q for q in questions}
    fields={"source":lambda r:r["source"],"primary":lambda r:r["primary"],
            "split":lambda r:r["split"],"options":lambda r:r["width"],"length":lambda r:fr.bucket(r["chars"]),
            "origin":lambda r:"retained" if r["v5"] else "earlier" if r["origin"]=="early" else "current",
            "subject":lambda r:r["subject"],"visibility":lambda r:r["visibility"],
            "dependency":lambda r:(r["distance"] or 0)>=1000,
            "paired":lambda r:"new" if not r["v5"] else "v5" if r["paired_with"] else "single"}
    if detail:
        fields.update(mixed=lambda r:r["primary"]+(r["secondary"] or "-"),
                      topic=lambda r:(r["primary"],r["source"]),
                      holdout_topic=lambda r:(r["primary"],r["split"]))
    for name, fn in fields.items():
        for k,group in sorted(fr.partition(rows,fn).items(),key=lambda pair:str(pair[0])):
            stats=pair_counts(group,answers)
            print(name,k,*(stats[z] for z in ("n","both","one","neither","changed","invalid","same_wrong")))
    print("Conditions",dict(contrast(rows,cards,answers)))
    for label, subset in [("all",rows),("recent",[r for r in rows if r["origin"].startswith("s51")])]:
        for axis in f.AXES:
            group=[r for r in subset if r["primary"]==axis]
            print(label,axis,"same displayed letter",
                  sum(all(a["valid"] for a in answers[r["id"]].values()) and
                      len({a["choice"] for a in answers[r["id"]].values()})==1 for r in group),
                  "within-axis",dict(contrast(group,cards,answers)))
    for title, subset in (("5.1 additions",[r for r in rows if not r["v5"]]),
                          ("5.0 changes",[r for r in rows if r["v5"] and r["wave"]]),
                          ("earlier",[r for r in rows if r["v5"] and not r["wave"]])):
        print(title,dict(contrast(subset,cards,answers)))
    if bootstrap:
        for key,subset in [("all",rows),*fr.partition(rows,lambda r:r["primary"]).items(),
                           *fr.partition(rows,lambda r:r["split"]).items()]:
            scores={r["id"]:int(fr.both(answers[r["id"]])) for r in subset}
            print(key,"cluster bootstrap",fr.boot(subset,scores))


def diagnostics(log,verified):
    db,votes,answers,_,_,_=verified
    cards={u:card(a,i) for u,(a,i) in db.items()}
    rows,panels,ratings=[],[],[]
    for g in log["cohorts"]:
        for a in g["families"]:
            h=v.adjudicate(a,votes)
            panels.append(h)
            for i,r in enumerate(h["rows"]):
                ratings.append(dict(r,intent=a["intent"]))
                if not h["eligible"] or h["split"]!="development":
                    continue
                rows.append(dict(r, source=f.origin(cards[r["id"]])[0],
                                 paired_with=h["rows"][1-i]["id"], name=h["name"], cohort=g["name"]))
    print("Initial targets vs adjudicated RCBP (all new proposals)")
    for key in f.AXES:
        print(key,[sum(z["intent"]==key and z["primary"]==k for z in ratings) for k in f.AXES])
    for key in ("initial","final"):
        print(key,f.abilities.agreement(["".join(k or "?" for k in r[key]) for r in ratings]))
    print("Risks",dict(Counter(x for r in ratings for x in r["risk"])))
    full={r["id"]:answers.get((r["id"],"full"),{}) for r in rows}
    print("All development",dict(pair_counts(rows,full)),dict(contrast(rows,cards,full)))
    for key in ("primary","source"):
        for name, subset in sorted(fr.partition(rows,lambda r:r[key]).items()):
            unchanged_label=sum(len(full[r["id"]])==2 and
                                all(a["valid"] for a in full[r["id"]].values()) and
                                len({a["choice"] for a in full[r["id"]].values()})==1 for r in subset)
            print(name,dict(pair_counts(subset,full)),dict(contrast(subset,cards,full)),
                  "same displayed letter",unchanged_label)
    for name, cohorts, views in (("exploratory",["s51f","s51g"],["short","neutral"]),
                                  ("prospective",["s51m","s51n","s51o"],["short","trim","neutral"])):
        subset=[r for r in rows if r["cohort"] in cohorts and (name=="prospective" or
                r["name"] in ("quintics","envelopes","replies","modes"))]
        print(name,len(subset))
        for key in ["full"]+views:
            data={r["id"]:answers.get((r["id"],key),{}) for r in subset}
            matched=[r for r in subset if len(data[r["id"]])==len(full[r["id"]])==2]
            kept=sum(fr.both(full[r["id"]]) and fr.both(data[r["id"]]) for r in matched)
            unchanged=sum(all(data[r["id"]][o]["valid"] and
                          data[r["id"]][o]["restored"]==full[r["id"]][o]["restored"] for o in ORDERS)
                          for r in matched)
            print(key,dict(pair_counts(subset,data)),dict(contrast(subset,cards,data)),
                  "retained passes",kept,"unchanged",unchanged,"matched",len(matched))
        if name=="prospective":
            masked=[answers.get((r["id"],"stem"),{}) for r in subset if r["id"].endswith("-0")]
            print("Masked, no gold",sum(len(x) for x in masked),"calls, stable actions",
                  sum(len(x)==2 and all(v["valid"] for v in x.values()) and
                      len({v["restored"] for v in x.values()})==1 for x in masked))


def surface(rows,questions):
    """No model calls. Deterministic lexical and length rules, ties by display order."""
    from evaluate_paired import rotate
    from re import findall
    from unicodedata import normalize
    def words(x):
        return set(findall(r"[a-z]{2,}|[0-9]+|[\u4e00-\u9fff]",normalize("NFKC",x).lower()))
    def sim(x,y):
        return len(x&y)/max(1,len(x|y))
    cards={q["id"]:q for q in questions}
    tests={}
    for u,q in cards.items():
        statement,history=words(q["problem"]),words(q["prefix"])
        opts=list(q["options"].values())
        features={x:(len(x),-len(x),sim(words(x),statement),sim(words(x),history),
                     len(findall("[0-9]+",x))) for x in opts}
        orders=[opts,list(rotate(q)["options"].values())]
        gold=q["options"][q["gold"]]
        tests[u]=[all(max(seq,key=lambda x:features[x][i])==gold for seq in orders) for i in range(5)]
    print("Rule double accuracy, numerators: longest, shortest, stem, history, numbers")
    for group,subset in [("all",rows), ("added",[r for r in rows if not r["v5"]]),
                         *fr.partition(rows,lambda r:r["primary"]).items()]:
        print(group,len(subset),[sum(t) for t in zip(*(tests[r["id"]] for r in subset))])


# Secondary descriptive groups for 5.1 additions only. They do not vote on the primary axis.
JUDGMENTS = {
    "R/orbit": "wallpaper filters modes quintics signfields orbitkeys rings",
    "R/geometry": "arcscale squarepasses quarterturn pedal weave conemap",
    "R/loss": "sheets prior observation",
    "C/discrete": "bundles tiles queens balances chains silhouette",
    "C/algebra": "readings eighttangents balance envelopes mirror facets",
    "B/threshold": "cyclicloss threegaps green gap slope lineforms uppermom",
    "B/implication": "factorialgap banks charging rigidity multiplicity accounts",
    "P/feedback": "momentpath quotienttree bracket ladder polarize cyclecuts residuerays",
    "P/replies": "replies orchard paint",
    "P/branching": "oddbranches branching",
}


def group51(r):
    if r["v5"]:
        return "retained"
    if r["origin"]=="early":
        return "early"
    return "new-dev" if r["split"]=="development" else "new-holdout"


def taxonomy(rows):
    bins=defaultdict(list)
    assignments={k:label for label,ts in JUDGMENTS.items() for k in ts.split()}
    counts=Counter(r["template"] for r in rows if not r["v5"])
    require(len(assignments)==sum(len(t.split()) for t in JUDGMENTS.values()) and
            counts==Counter({k:2 for k in assignments}),"Secondary breakdown")
    for r in rows:
        if r["v5"]:
            continue
        label=assignments[r["template"]]
        require(label[0]==r["primary"],"Secondary and primary mismatch")
        bins[label].append(r)
    return bins


def compare_runs(rows,questions,result,verified,bootstrap=False):
    """Cross-session calibration on identical dev prompts. Never mix into release scores."""
    answers=result["answers"]
    cards={q["id"]:q for q in questions}
    groups=fr.partition(rows,group51)
    require({k:len(g) for k,g in groups.items()}==
            {"retained":494,"early":22,"new-dev":58,"new-holdout":26},"Origin split")
    mechanisms=taxonomy(rows)
    if result["missing"]:
        return
    for key,g in [*sorted(groups.items()),*sorted(mechanisms.items())]:
        print(key,dict(pair_counts(g,answers)),dict(contrast(g,cards,answers)))
    dev=groups["new-dev"]
    before={r["id"]:verified[2][r["id"],"full"] for r in dev}
    changes=Counter()
    shift={}
    for r in dev:
        u=r["id"]
        require("".join(before[u][o]["restored"] or "-" for o in ORDERS)==r["screen"],u)
        x,y=[sum(t[o]["correct"] for o in ORDERS) for t in (before[u],answers[u])]
        changes[x,y]+=1
        shift[u]=int(y==2)-int(x==2)
    print("Dev repeat, rows before and cols after both/one/neither",
          [[changes[x,y] for y in (2,1,0)] for x in (2,1,0)])
    print("Matched release minus dev",sum(shift.values()),"/",len(dev),
          "initial",dict(pair_counts(dev,before)))
    if bootstrap:
        print("Matched difference (pp)",fr.boot(dev,shift))
    for name,sub in fr.partition(rows,lambda r:r["primary"]).items():
        by_mix=fr.partition(sub,lambda r:r["secondary"] or "-")
        for second,g in sorted(by_mix.items()):
            stat=pair_counts(g,answers)
            print("Tags",name,second,stat["both"],len(g))
    print("Fresh reason sample",sorted(r["number"] for r in groups["new-holdout"]))
    repetition(dev,before,answers,bootstrap)


def common_mix(rows,data,fields,bootstrap=False):
    """Compare different questions in the same release with the same cell weights.

    Cells are fixed at observed new-question frequencies. Within each cohort an
    independent positive multiplier per source problem keeps all siblings together.
    Sparse or missing matches are shown, never extrapolated from another cell.
    """
    def cell(r):
        return tuple(fr.bucket(r["chars"]) if k=="length" else r[k] for k in fields)
    newer=[r for r in rows if not r["v5"]]
    old=fr.partition([r for r in rows if r["v5"]],cell)
    new=fr.partition(newer,cell)
    keys=sorted(new.keys() & old.keys())
    counts={k:len(new[k]) for k in keys}
    n=sum(counts.values())
    omit=len(newer)-n
    require(n,"No common cells")
    def avg(g):
        return sum(fr.both(data[r["id"]]) for r in g)/len(g)
    a,b=[sum(counts[k]*avg(g[k]) for k in keys)/n for g in (new,old)]
    print("Matched margins",fields,"supported",n,"excluded",omit,"new vs retained",
          round(100*a,3),round(100*b,3),"gap pp",round(100*(a-b),3))
    if bootstrap:
        import random
        rng=random.Random(20261229)
        processed=[]
        mothers={}
        for k in keys:
            pair=[]
            for g in (new[k],old[k]):
                pair.append([(mothers.setdefault(fr.cluster(r),len(mothers)),
                              int(fr.both(data[r["id"]]))) for r in g])
            processed.append((counts[k],*pair))
        diffs=[]
        for _ in range(10000):
            w=[rng.expovariate(1) for _ in mothers]
            def weighted(g):
                return sum(w[u] for u,z in g if z)/sum(w[u] for u,_ in g)
            diffs.append(100*sum(c*(weighted(s)-weighted(t)) for c,s,t in processed)/n)
        diffs.sort()
        print("Cluster multiplier interval, fixed mix",round(diffs[249],3),round(diffs[9749],3))


def controlled(rows,answers,bootstrap=False):
    """Descriptive comparison unit: a correct pair of terminal answers."""
    if any(len(answers.get(r["id"],{}))!=2 for r in rows):
        return
    first=["source","primary","width"]
    common_mix(rows,answers,first,bootstrap)
    common_mix(rows,answers,first+["length"],bootstrap)
    for key in ("source","width","primary","split"):
        partition=fr.partition(rows,lambda r:r[key])
        for k,part in sorted(partition.items()):
            g=pair_counts(part,answers)
            print("Order",k,*(g[m] for m in ("n","both","original","rotated","changed",
                                               "same_wrong","same_rival","invalid")))
    for label,predicate in (
        ("all",lambda r:True),("mixed",lambda r:bool(r["secondary"])),
        ("single",lambda r:not r["secondary"]),("flip",lambda r:r["single_factor"]),
        ("distant",lambda r:(r["distance"] or 0)>=1000),
        ("more than 10k",lambda r:r["chars"]>=10000)):
        g=[r for r in rows if predicate(r)]
        p=pair_counts(g,answers)
        print(label,"n/both/one/neither",*[p[k] for k in ("n","both","one","neither")])


def repetition(dev,before,after,bootstrap=False):
    """Different runs in both comparisons. Compare restored actions only when all four parse."""
    common=[r for r in dev if all(d[r["id"]][o]["valid"] for d in (before,after) for o in ORDERS)]
    gaps={}
    report=Counter()
    by_axis=defaultdict(Counter)
    for r in common:
        uid=r["id"]
        a,b,c,d=[t[uid][o]["restored"] for t in (before,after) for o in ORDERS]
        same=(a!=c)+(b!=d)
        cross=(a!=d)+(b!=c)
        gaps[uid]=(cross-same)/2
        counts=dict(items=1,same=same,cross=cross,within=(a!=b)+(c!=d),all_equal=len({a,b,c,d})==1,
                    all_gold=a==b==c==d==r["key"],same_wrong=a==b==c==d!=r["key"])
        by_axis[r["primary"]].update(counts)
        report.update(counts)
    print("Repeated across runs, mismatches out of 2n",dict(report),"unparsed",len(dev)-len(common))
    for axis,count in sorted(by_axis.items()):
        print(axis,dict(count))
    if common and bootstrap:
        print("Mismatch difference, cross minus same order, pp",fr.boot(common,gaps))


def orientation(rows, cards, data):
    """One entry per paired mother. Preserve mathematical actions across relabelings."""
    by={r["id"]:r for r in rows}
    out=[]
    for u,r in by.items():
        t=r["paired_with"]
        if not t or t not in by or u>=t:
            continue
        a,b=cards[u],cards[t]
        s=by[t]
        require(s["paired_with"]==u and fr.cluster(s)==fr.cluster(r) and
                s["single_factor"]==r["single_factor"],"Inconsistent pair")
        require(set(a["options"].values())==set(b["options"].values()),"Options differ")
        ga,gb=[q["options"][q["gold"]] for q in (a,b)]
        require(ga!=gb,"No change in best action")
        if any(set(data.get(k,{}))!=set(ORDERS) for k in (u,t)):
            continue
        p,q=[[z["options"].get(data[z["id"]][o]["restored"]) for o in ORDERS] for z in (a,b)]
        category="unsteady"
        if None in p+q:
            category="invalid"
        elif p[0]==p[1] and q[0]==q[1]:
            if p[0]==q[0]:
                category="fixed" if p[0] in (ga,gb) else "third"
            elif (p[0],q[0])==(ga,gb):
                category="four"
            elif (p[0],q[0])==(gb,ga):
                category="reversed"
            else:
                category="other"
        # +1 for this condition's target, -1 for its sibling's, 0 for a third action.
        margin=None if category=="invalid" else (p.count(ga)-p.count(gb)+q.count(gb)-q.count(ga))/4
        out.append(dict(r,axis=r["primary"] if r["primary"]==s["primary"] else "mixed",
                        category=category,margin=margin))
    return out


def by_condition(rows,questions,result,bootstrap=False):
    if result["missing"]:
        return
    cards={q["id"]:q for q in questions}
    pairs=orientation(rows,cards,result["answers"])
    require(len(pairs)*2==sum(bool(r["paired_with"]) for r in rows) and
            sum(r["category"]=="four" for r in pairs)==
            contrast(rows,cards,result["answers"])["four"],"Pairs or joint scores")
    changed=[r for r in pairs if r["single_factor"]]
    for name,part in [("pairs",pairs),("single factor",changed),
                      *sorted(fr.partition(changed,group51).items()),
                      *sorted(fr.partition(changed,lambda r:r["axis"]).items())]:
        print("Pair behavior",name,len(part),dict(Counter(r["category"] for r in part)))
        clean=[r for r in part if r["margin"] is not None]
        if clean:
            vals={r["id"]:r["margin"] for r in clean}
            print(" net preference",len(clean),round(100*sum(vals.values())/len(clean),3),
                  fr.boot(clean,vals) if bootstrap and len(clean)>=10 else "")


def diagnostic_power(rows,answers,bootstrap=False):
    """Null expectations only. No generated response or guessed score enters the record."""
    from statistics import mean
    for label,pop in [("all",rows),*sorted(fr.partition(rows,lambda r:r["primary"]).items()),
                      *sorted(fr.partition(rows,group51).items())]:
        if not pop or any(len(answers.get(r["id"],{}))!=2 for r in pop):
            continue
        single,paired,stable,excess={},{},{},{}
        for r in pop:
            u=r["id"]
            a,b=(answers[u][o] for o in ORDERS)
            w=r["width"]
            single[u]=(int(a["correct"])+int(b["correct"]))/2
            paired[u]=int(single[u]==1)
            stable[u]=int(a["valid"] and b["valid"] and a["restored"]==b["restored"])
            excess[u]=paired[u]-stable[u]/w
        vals=[mean(single.values()),mean(1/r["width"] for r in pop),
              mean(paired.values()),mean(1/r["width"]**2 for r in pop),
              mean(stable[r["id"]]/r["width"] for r in pop),
              sum(paired.values())/sum(stable.values()) if sum(stable.values()) else None]
        print("Power",label,len(pop),"stable",sum(stable.values()),
              "[one,uniform,both,iid,uniform_given_agreement,stable_precision]",
              [round(100*t,2) if t is not None else None for t in vals])
        if bootstrap:
            print("Excess over null with agreement held fixed, pp",fr.boot(pop,excess))


# Post-lock form annotations use the old blind rubric. They do not affect scores.
DIAGNOSTICS=HOME/"diagnostics.json"
FORM_NAME="s51-forms"
FORM_LOCK="83b613d9f270c9fa61f009b9866be0106cae9809afcfa435e0a688a9a8341ec5"


def shape_jobs(batch, additions, cards):
    """Mix conditions and keep each source problem out of its sibling's packet."""
    hd={r["id"]:i for i,r in enumerate(fs.hle_sources()["revision"])}
    rows={r["id"]:r for r in additions}
    def enrich(u):
        r=rows[u]
        q=cards[u]
        if r["source"]=="Papers":
            q=dict(q,source_record={"arxiv":r["mother"]})
        if r["source"]=="HLE":
            q=dict(q,source_row=hd[r["mother"]])
        require(fs.mother(q)==fr.cluster(r) and f.public_card(q,"a")==f.public_card(cards[u],"a"),
                "Metadata must not change anonymous problem")
        return q
    pairs=fr.partition(additions,fr.cluster)
    require(all(len(g)==2 for g in pairs.values()),"Pair coverage")
    prepared={u:enrich(u) for u in rows}
    jobs=[]
    for who in "mn":
        salt=batch+"/"+who+"/"
        ordered=[sorted((r["id"] for r in group),key=lambda u:digest(salt+u))
                 for group in pairs.values()]
        for i in range(2):
            side=sorted((pair[i] for pair in ordered),key=lambda u:digest(salt+"order/"+u))
            size=(len(side)+8)//9
            for j in range(size):
                ids=side[j::size]
                code=f"{batch}-{who}-{i}-{j}"
                packet=fs.format_packet(code,[prepared[u] for u in ids])
                jobs.append((packet,dict(code=code,rater=who,phase="v51",role="forms",ids=ids,
                                          num=len(jobs)+1,prompt_sha256=digest(packet))))
    return jobs


def read_shapes(log,batch,jobs,earliest,seen,strict=False,public=False):
    voters=defaultdict(dict)
    usage=Counter()
    plan=log["plan"]
    require(plan["model"]==v.REVIEWER and plan["effort"]==LEVEL and plan["name"]==batch and
            signature(plan["jobs"])==plan["sha256"] and plan["jobs"]==[j for _,j in jobs] and
            before(earliest,plan["created"]),"Form annotation plan")
    for err in log["failures"]:
        check_response(err,batch,plan["jobs"][err["num"]-1],plan["created"],v.REVIEWER,seen,True,() if public else None)
    replies={r["num"]:r for r in log["replies"]}
    require(len(replies)==len(log["replies"]) and set(replies)<=set(range(1,len(jobs)+1)) and
            (not strict or len(replies)==len(jobs)),"Form coverage")
    for packet,j in jobs:
        r=replies.get(j["num"])
        if not r:
            continue
        check_response(r,batch,j,plan["created"],v.REVIEWER,seen,
                       public_fields=("labels",) if public else None)
        if public:
            require(set(r["labels"])==set(j["ids"]) and all(type(t)is str and len(t)==2 and t[0] in "YN?"
                    and t[1] in "QDFLN?" for t in r["labels"].values()),"Unexpected form labels")
        usage.update(r["usage"])
        keys={u:f.card_key(j["code"],u) for u in j["ids"]}
        require(len(set(keys.values()))==len(keys),"Blind key collision")
        for u,key in keys.items():
            votes=voters[u]
            require(j["rater"] not in votes,"Repeated form vote")
            if public:
                votes[j["rater"]]=r["labels"][u]
                continue
            line=f.keyed(r["raw"],key).split()
            ok=(not r.get("invalid") and len(line)==3 and line[0]==key
                and line[1] in list("YN?") and line[2] in list("QDFLN?"))
            votes[j["rater"]]="".join(line[1:]) if ok else "??"
    return {u:tuple("".join(d.get(k,"??")[i] for k in "mn") for i in (0,1))
            for u,d in voters.items()},usage


def shapes(lock,questions,data,seen,strict=True):
    log=obj(DIAGNOSTICS)
    rows=lock["items"]
    cards={q["id"]:q for q in questions}
    fresh=[r for r in rows if not r["v5"]]
    jobs=shape_jobs(FORM_NAME,fresh,cards)
    require(log["release"]==LOCK and log["plan"]["sha256"]==FORM_LOCK and
            signature({k:value for k,value in log.items() if k!="digest"})==log["digest"],
            "Form review ledger")
    seen=set(seen)
    seen.update(r["reply"]["agent"] for r in f.read(ANSWERS) if "reply" in r)
    for pack in obj(f.D/"protocol.json")["formats"].values():
        seen.update(t["agent"] for t in pack["replies"])
    votes,usage=read_shapes(log,FORM_NAME,jobs,lock["locked_utc"],seen,strict)
    require(not strict or len(votes)==106,"New shapes")
    old={r["id"]:(r["summary_votes"],r["route_votes"]) for r in obj(fs.LOCK)["items"] if r["v5"]}
    print("Form reviews",len(log["replies"]),"of",len(jobs),"usage",dict(usage))
    if len(log["replies"])<len(jobs):
        return
    for label,pop in (("new",fresh),("retained",[r for r in rows if r["v5"]]),("all",rows)):
        for axis in ("R","P"):
            groups=defaultdict(list)
            for r in pop:
                if r["primary"]!=axis:
                    continue
                a,b=(old if r["v5"] else votes)[r["id"]]
                code=("summary" if r["summary"] or a=="YY" else "other") if axis=="R" else (
                    b[0] if len(set(b))==1 and b[0]!="?" else "disagree")
                groups[code].append(r)
            print("Form",label,axis,{k:len(g) for k,g in sorted(groups.items())})
            if not data["missing"]:
                for code,g in sorted(groups.items()):
                    p=pair_counts(g,data["answers"])
                    print(label,axis,code,"n,both,one,neither,original,rotated",
                          [p[z] for z in ("n","both","one","neither","original","rotated")])
    print("New shape votes by axis")
    for k,g in sorted(fr.partition(fresh,lambda r:r["primary"]).items()):
        print(k,*[dict(Counter(votes[r["id"]][i] for r in g)) for i in (0,1)])
    return votes


AID_NAME="s51-calculation"
AID_LOCK="a2814f347392f06c822ee5bfb4c53827abf0da6c8ff2cdcd06b0f62f35f64999"


def aid_bundle(lock,questions):
    from iteration_proofs import planning_tables
    tables=planning_tables()
    targets=[r for r in lock["items"] if not r["v5"] and r["primary"]=="P"]
    cards={q["id"]:q for q in questions}
    require(Counter(r["template"] for r in targets)==Counter({k:2 for k in tables}) and
            len(targets)==24,"No post-selection of P families")
    out={}
    for t,group in sorted(fr.partition(targets,lambda r:r["template"]).items()):
        kind,table,key=tables[t]
        pair=sorted(group,key=lambda r:r["id"])
        require(key=="".join(r["key"] for r in pair),"Intermediate table disagrees "+t)
        for r in pair:
            u=r["id"]
            q=cards[u]
            out[u]=dict(q,prefix=q["prefix"]+"\n\n"+table)
    seen={j["prompt_sha256"] for j in lock["jobs"]}
    jobs=[]
    for n,j in enumerate((a for a in lock["jobs"] if a["id"] in out),1):
        u,o=j["id"],j["order"]
        p=fr.next_prompt(out[u],o)
        orig=fr.next_prompt(cards[u],o)
        require(p.replace(out[u]["prefix"],cards[u]["prefix"],1)==orig and
                digest(orig)==j["prompt_sha256"] and digest(p) not in seen,"Bad substitution")
        seen.add(digest(p))
        jobs.append((p,dict(id=u,order=o,phase="v51",role="aid",source_job=j["num"],
                            num=n,prompt_sha256=digest(p))))
    return jobs,out,targets,{name:v[0] for name,v in tables.items()}


def aid_results(lock,questions,observed,seen,bootstrap=False,strict=False):
    from datetime import timedelta
    log=obj(DIAGNOSTICS)
    require(log["release"]==LOCK and log["digest"]==signature({k:v for k,v in log.items() if k!="digest"}),
            "Supplementary ledger")
    jobs,cards,rows,kinds=aid_bundle(lock,questions)
    extra=log["aid"]
    plan=extra["plan"]
    require(plan["name"]==AID_NAME and plan["jobs"]==[j for _,j in jobs] and
            plan["sha256"]==AID_LOCK==signature(plan["jobs"]) and plan["effort"]==LEVEL and
            plan["model"]==MODEL and before(lock["locked_utc"],plan["created"]),"Aid registration")
    used=set(seen)
    originals=f.read(ANSWERS)
    used.update(r["reply"]["agent"] for r in originals if "reply" in r)
    used.update(r["agent"] for r in log["replies"])
    if extra["records"]:
        require(not observed["missing"],"Finish main blind evaluation first")
        end=max(datetime.fromisoformat(r["reply"]["started"])+timedelta(seconds=r["reply"]["seconds"])
                for r in originals)
        starts=[r["started"] for t in extra["records"]
                for r in t.get("failures",[])+([t["reply"]] if "reply" in t else [])]
        require(end<=min(map(datetime.fromisoformat,starts)),"Early P diagnosis")
    spec=dict(jobs=plan["jobs"],batch=plan["name"],locked_utc=plan["created"],model=plan["model"])
    test=check_results(spec,list(cards.values()),used,extra["records"])
    print("Calculation aid",48-len(test["missing"]),"/ 48, failures",test["failures"],
          "missing",test["missing"][:8],"usage",dict(test["usage"]))
    require(not strict or not test["missing"],"Unfinished aid controls")
    if test["missing"]:
        return
    a,b=observed["answers"],test["answers"]
    groups=[("all",rows),*sorted(fr.partition(rows,lambda r:kinds[r["template"]]).items()),
            *sorted(fr.partition(rows,lambda r:r["split"]).items())]
    for label,pop in groups:
        print("P support",label,len(pop))
        for answers in (a,b):
            orient=orientation(pop,cards,answers)
            print(dict(pair_counts(pop,answers)),dict(Counter(p["category"] for p in orient)),
                  "net preference",sum(p["margin"] for p in orient if p["margin"] is not None),
                  "/",sum(p["margin"] is not None for p in orient))
        cases=Counter()
        changes={}
        for r in pop:
            u=r["id"]
            x,y=(sum(d[u][o]["correct"] for o in ORDERS) for d in (a,b))
            cases[x,y]+=1
            changes[u]=((y-x)/2,int(y==2)-int(x==2))
        print("Baseline x aided [both,one,neither]",[[cases[x,y] for y in (2,1,0)] for x in (2,1,0)])
        if label=="all" and bootstrap:
            print("Aided minus original pp, single and double, clustered",
                  [fr.boot(pop,{u:v[j] for u,v in changes.items()}) for j in (0,1)])
    for name,pop in sorted(fr.partition(rows,lambda r:r["template"]).items()):
        print(name,kinds[name],[[d[r["id"]][o]["restored"] for r in sorted(pop,key=lambda r:r["id"])
                                for o in ORDERS] for d in (a,b)])
    return test


# Supplementary evaluation requested during the Luna 5.6 run. No new rendering or item selection.
SIX="gpt-6-luna"
SIX_BATCH="s51-luna6"
SIX_PLAN=HOME/"luna6.json"
SIX_ANSWERS=HOME/"luna6.jsonl"
SIX_PIN="536a78a68b1acacf5bc468c85d619d682934ee14a2d857d3c6edd33f4a657ba1"


def second_manifest(lock,probe,stamp):
    return dict(edition=VERSION,model=SIX,effort=LEVEL,batch=SIX_BATCH,candidate=LOCK,
                fingerprint=lock["fingerprint"],jobs_sha256=lock["jobs_sha256"],
                protocol_sha256=protocol_hash(),count=1200,prompt=MANIFEST,locked_utc=stamp,
                anchor=BATCH,short_probe="iteration.json/preflight",capacity_probe=probe)


def six_spec(lock,questions,used,meta=None):
    if meta is None:
        require(SIX_PIN and digest(SIX_PLAN)==SIX_PIN,"Second-model registration")
        meta=obj(SIX_PLAN)
    require(digest(CANDIDATE)==LOCK and lock==obj(CANDIDATE) and
            meta==second_manifest(lock,meta["capacity_probe"],meta["locked_utc"]) and
            before(lock["locked_utc"],meta["locked_utc"]),"Changed second-model design")
    r=meta["capacity_probe"]
    j=dict(num=1,prompt_sha256="b73f8af57b43153b8f7542ea971d1d7b51112877008bc67afb2bf9bb03059cbb")
    check_response(r,"capacity-gpt-6-luna",j,lock["locked_utc"],SIX,used)
    require(before(r["started"],meta["locked_utc"]) and
            r["usage"]["input_tokens"]>=196151>=max(max(a["visible_tokens"]) for a in lock["items"]) and
            v.cli_answer(dict(id="capacity29",gold="B",options={"A":"ACB","B":"CAB","C":"CBA"}),
                         "original","full",r)["correct"],"Luna 6 capacity probe")
    require(planned(lock["items"],questions)==lock["jobs"] and
            signature(lock["jobs"])==meta["jobs_sha256"],"Different input or order map")
    return dict(lock,model=SIX,batch=SIX_BATCH,locked_utc=meta["locked_utc"])


def study_agents(used):
    used=set(used)
    def add(r):
        if not r.get("agent"):
            return
        require(r["agent"] not in used,"Reused research session")
        used.add(r["agent"])
    for rec in f.read(ANSWERS):
        for e in rec.get("failures",[]):
            add(e)
        if "reply" in rec:
            add(rec["reply"])
    supplement=obj(DIAGNOSTICS)
    for r in supplement["replies"]+supplement["failures"]:
        add(r)
    for rec in supplement["aid"]["records"]:
        for e in rec.get("failures",[]):
            add(e)
        if "reply" in rec:
            add(rec["reply"])
    return used


def two_models(rows,initial,second,bootstrap=False):
    """Compare the same displayed inputs. Never handle missing responses as rejected answers."""
    first=initial["answers"]
    other=second["answers"]
    if initial["missing"] or second["missing"]:
        print("Complete comparison pending",len(initial["missing"]),len(second["missing"]))
        return
    print("Model pairs by item. Both models pass, only 5.6, only 6, neither, delta 6 minus 5.6 in pp")
    for label,part in [("all",rows),*sorted(fr.partition(rows,lambda r:r["primary"]).items()),
                       *sorted(fr.partition(rows,lambda r:r["source"]).items()),
                       *sorted(fr.partition(rows,lambda r:r["split"]).items()),
                       *sorted(fr.partition(rows,group51).items())]:
        counts=Counter()
        delta={}
        single={}
        for r in part:
            u=r["id"]
            a,b=[int(fr.both(data[u])) for data in (first,other)]
            counts[a,b]+=1
            delta[u]=b-a
            single[u]=sum(int(other[u][o]["correct"])-int(first[u][o]["correct"]) for o in ORDERS)/2
        print("Contrast",label,len(part),[counts[k] for k in [(1,1),(1,0),(0,1),(0,0)]],
              "both-orders",round(100*sum(delta.values())/len(part),3),
              "single",round(100*sum(single.values())/len(part),3),
              [fr.boot(part,d) for d in [delta,single]] if bootstrap and len(fr.partition(part,fr.cluster))>=10 else "")


def luna6(lock,questions,used,primary,detail=False,bootstrap=False,complete=False):
    used=study_agents(used)
    spec=six_spec(lock,questions,used)
    result=check_results(spec,questions,used,f.read(SIX_ANSWERS),complete)
    print("Supplementary independent run",SIX,LEVEL)
    release(spec,questions,result,detail,bootstrap)
    if detail:
        by_condition(spec["items"],questions,result,bootstrap)
        diagnostic_power(spec["items"],result["answers"],bootstrap)
        controlled(spec["items"],result["answers"],bootstrap)
    two_models(lock["items"],primary,result,bootstrap)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-cache", type=Path)
    ap.add_argument("--detail", action="store_true")
    ap.add_argument("--preflight", action="store_true", help="Offline JSON parser and rendering checks")
    ap.add_argument("--lock", action="store_true", help="Check locked questions and manifest")
    ap.add_argument("--reselect", action="store_true", help="Recompute the optimum using SciPy")
    ap.add_argument("--complete", action="store_true", help="Require 1200 terminal answers")
    ap.add_argument("--bootstrap", action="store_true", help="Mother-clustered uncertainty")
    ap.add_argument("--tokens", action="store_true", help="Recount with local tiktoken o200k_base")
    ap.add_argument("--controls", action="store_true", help="Development and paired condition checks")
    ap.add_argument("--forms", action="store_true", help="Verify supplementary format judgments")
    ap.add_argument("--aid", action="store_true", help="Verify paired supplementary P inputs and scores")
    ap.add_argument("--luna6", action="store_true", help="Verify additional matched GPT-6 Luna run")
    args = ap.parse_args()
    log = obj(TRIAL)
    verified = verify(log, args.source_cache)
    results(log, verified, args.detail)
    if args.controls:
        diagnostics(log,verified)
    if args.lock or args.reselect or args.complete or args.bootstrap or args.tokens or args.forms or args.aid or args.luna6:
        lock,questions=check_lock(log,verified,args.reselect)
        design(lock,args.detail)
        if args.detail:
            surface(lock["items"],questions)
        if args.tokens:
            import tiktoken
            enc=tiktoken.get_encoding("o200k_base")
            require(lengths(questions,lambda x:len(enc.encode_ordinary(x)))==
                    {r["id"]:r["visible_tokens"] for r in lock["items"]}, "Public input sizes")
        if args.preflight:
            for q in questions:
                v.check_cli(q)
        result=check_results(lock,questions,verified[-1],f.read(ANSWERS),args.complete)
        release(lock,questions,result,args.detail,args.bootstrap)
        if args.forms:
            shapes(lock,questions,result,verified[-1])
        if args.aid:
            aid_results(lock,questions,result,verified[-1],args.bootstrap,args.complete)
        if args.detail:
            compare_runs(lock["items"],questions,result,verified,args.bootstrap)
            by_condition(lock["items"],questions,result,args.bootstrap)
            diagnostic_power(lock["items"],result["answers"],args.bootstrap)
            controlled(lock["items"],result["answers"],args.bootstrap)
        if args.luna6:
            luna6(lock,questions,verified[-1],result,args.detail,args.bootstrap,args.complete)
    elif args.preflight:
        questions = f.read(f.D / "candidate.json")
        require(len(questions) == 600, "Previous candidate")
        for q in questions:
            v.check_cli(q)
        fr.check_next_prompt([{"id": q["id"]} for q in questions])
        print("Previous release test only, item widths", dict(Counter(len(q["options"]) for q in questions)))


if __name__ == "__main__":
    main()
