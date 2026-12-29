"""Rebuild the 5.1 selection and check anonymous JSON-answer runs locally.

This module never sends prompts. The historical letter protocol and the first
research cohorts retain their own checks in fifth_results and fifth_next.
"""
from collections import Counter, defaultdict
from datetime import datetime
from itertools import permutations, product
from pathlib import Path
import argparse
import json

import fifth as f
import fifth_next as v
import fifth_results as fr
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


def check_response(r, batch, job, earliest, model, used, failure=False):
    require(r["batch"] == batch and r["num"] == job["num"] and
            r["prompt_sha256"] == job["prompt_sha256"] and before(earliest, r["started"]) and
            r["model"] == model == r.get("event_model", model) and r["effort"] == LEVEL and
            r.get("strict") is True and bool(r.get("failure")) == failure, "Reply provenance")
    if r.get("agent"):
        require(r["agent"] not in used, "Reused context")
        used.add(r["agent"])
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


def check_family(a, cache):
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
    found = verify_pair({k: z for k, z in a.items() if k not in ("gold", "rival", "preference_evidence")})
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


def inspect_batches(log, db, groups, seen):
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
            ph = digest(v.render(j, db, prior))
            require(ph == j["prompt_sha256"] and ph not in prompt_ids, "Prompt identity")
            prompt_ids.add(ph)
            for err in rec.get("failures", []):
                check_response(err, name, j, b["created"], expected, seen, True)
            if "reply" not in rec:
                require(not ("score" in rec or "sha256" in rec), "Score without reply")
                pending[name] += 1
                continue
            r = rec["reply"]
            check_response(r, name, j, b["created"], expected, seen)
            score = v.grade(j, db, r, prior)
            require(score == rec["score"] and signature([r, score]) == rec["sha256"], "Reply/score")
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
    historical = {(f.origin(q)) for q in f.cards().values()}
    historical.update(f.origin(card(a, 0)) for c in previous["cohorts"] for a in c["families"])
    for g in log["cohorts"]:
        name, arr = g["name"], g["families"]
        require(name not in groups and signature(arr) == g["fingerprint"] == REGISTERED[name],
                "Unexpected registration " + name)
        for a in arr:
            check_family(a, cache)
            source = f.origin(card(a, 0))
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


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-cache", type=Path)
    ap.add_argument("--detail", action="store_true")
    ap.add_argument("--preflight", action="store_true", help="Offline JSON parser and rendering checks")
    args = ap.parse_args()
    log = obj(TRIAL)
    verified = verify(log, args.source_cache)
    results(log, verified, args.detail)
    if args.preflight:
        questions = f.read(f.D / "candidate.json")
        require(len(questions) == 600, "Previous candidate")
        for q in questions:
            v.check_cli(q)
        fr.check_next_prompt([{"id": q["id"]} for q in questions])
        print("Previous release test only, item widths", dict(Counter(len(q["options"]) for q in questions)))


if __name__ == "__main__":
    main()
