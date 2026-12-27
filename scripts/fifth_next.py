"""Rebuild the v5.1 research pool, adjudication and paired CLI scores offline."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, permutations, combinations
from math import comb
from pathlib import Path
import argparse
import gzip
import json
import re

import fifth as f
import fifth_results as fr
from fifth import ORDERS, digest, encode, obj, require

OUT = f.D.parent / "v5_1" / "research.json"
SOL = "gpt-5.6-sol"
REVIEWER = "gpt-6.2-sol"
LABELS = "ABC"


def signature(x):
    return digest(encode(x))


def card(a, i, view="full"):
    """Two variants share all but one premise. Do not expose the internal identifiers."""
    prefix = [a["opening"][i], *a["history"], a["task"]]
    if view == "short":
        prefix = [prefix[0], a["recap"], prefix[-1]]
    elif view == "neutral":
        prefix.insert(-1, a["neutral"])
    elif view == "trim":
        prefix = [prefix[0], *a["history"], prefix[-1]]
        j, sentence = a["trim"]
        require(prefix[j].count(sentence) == 1, a["name"])
        prefix[j] = prefix[j].replace(sentence, "", 1).strip()
    elif view == "stem":
        prefix = []
    else:
        require(view == "full", view)
    return dict(id="next-"+a["name"]+"-"+str(i), source=a["source"], problem_id=a["problem_id"],
                subject=a["subject"], problem=a["problem"], prefix="\n\n".join(prefix),
                options=a["options"], gold=a["gold"][i], preference_evidence=a["preference_evidence"])


def projection():
    """Polynomial positivity by exact Bernstein conversion and explicit two-plane blocks."""
    F = (2, 4, -10, -8, 8)
    G = [(-1, -8, 3, 11, -1), (-1, -5, 11, -3, 6), (-2, -10, -2, 5, -8)]
    def eval_at(poly, x):
        return sum(v*x**i for i, v in enumerate(poly))
    def min_bernstein(poly, n):
        # On [(j/n), (j+1)/n] set x=(j+s)/n. Then expand s^k in B_{i,4}(s).
        coefs = []
        for j in range(-n, n):
            q = [sum(v*comb(i, k)*Q(j, n)**(i-k)/n**k
                     for i, v in enumerate(poly) if i >= k) for k in range(5)]
            coefs.extend(sum(q[k]*Q(comb(i, k), comb(4, k)) for k in range(i+1)) for i in range(5))
        return min(coefs)
    S = [Q(0), Q(-1, 2), Q(1, 2)]
    fail = {(0, 0): ([Q(-1, 2), Q(1, 4), Q(3, 4)], [49, 28, 36]),
            (0, 2): (S, [6, 17, 1]), (1, 0): (S, [141, 94, 10]), (1, 1): (S, [3, 2, 8])}
    result = []
    for c in (0, 1):
        base = (F[0]-c, *F[1:])
        valid = []
        for j, g in enumerate(G):
            co = [(1-2*c)*(x+y) for x, y in zip(base, g)]
            low = min_bernstein(co, 2+2*c)
            if low > 0:
                require(low == [Q(3, 32), Q(43, 256)][c], "Bernstein margin")
                valid.append(j)
                continue
            pts, weights = fail[c, j]
            require(all(abs(t) < 1 and w > 0 for t, w in zip(pts, weights)), "Interior")
            for poly in [base, g]:
                require(sum(w*(1-x*x)*eval_at(poly, x) for x, w in zip(pts, weights)) == 0, "Trace")
        result.append(valid)
    return result


def moments():
    """Check positive Hölder certificates and matching concentration counterexamples."""
    common = [(6, 0, 5), (0, 6, 4), (3, 4, 1), (6, 1, 3)]
    opts = [(1, 4, -4), (2, 1, -2), (5, 1, -3)]
    fail = {(0, 0): (16, -27, 0, 23), (0, 1): (0, 1, 3, 1),
            (1, 1): (-3, 12, 28, 11), (1, 2): (-5, 9, 14, 10)}
    result = []
    for c in (0, 1):
        valid = []
        for j, opt in enumerate(opts):
            bounds = common+[(c, 2-c, -1), opt]
            if (c, j) in fail:
                a, b, t, den = fail[c, j]
                require(t >= 0 and all(a*x+b*y-t <= den*z for x, y, z in bounds), "Moment bound")
                require(2*a+2*b-t >= -den, "Divergent power")
            else:
                w = [(2, 7, 4), (3, 7, 5)][c]
                terms = [bounds[2+c], *bounds[-2:]]
                point = [Q(sum(a*b for a, b in zip(w, col)), sum(w)) for col in zip(*terms)]
                require(point[:2] == [2, 2] and point[2] == [Q(-17, 13), Q(-6, 5)][c] < -1,
                        "Interpolation")
                valid.append(j)
        result.append(valid)
    return result


def extensions():
    """Backwards DP on pending facts. A separate union-of-chains check uses no DP states."""
    def parents(m):
        return [p for p in range(1, m) if m <= 2*p and (p-1).bit_length()+1 == (m-1).bit_length()]
    @lru_cache(None)
    def chains(m):
        if m == 1:
            return (frozenset(),)
        return tuple(path | {m} for p in parents(m) for path in chains(p))
    @lru_cache(None)
    def dp(todo, fixed):
        m = max(todo)
        if m == 1:
            return 0
        return 1+min(dp((todo-{m}) | {p}, fixed) for p in parents(m) if dict(fixed).get(m, p) == p)
    def costs(p, q=None):
        roots = [(17, 5), (15, 25), (13, 9), (24, 6), (32, 26)]
        fixed = ((18, p),) if q is None else ((18, p), (p, q))
        base = frozenset(dict(fixed))
        out = []
        for a, b in roots:
            cost = dp(frozenset((18, a, b)), fixed)
            other = min(len(base | u | v | w) for u, v, w in
                        product(chains(q or p), chains(a), chains(b)))
            require(cost == other, "Proof-sharing disagreement")
            out.append(cost)
        return out
    action = (11, 13, 9)
    require(set(action) <= set(parents(18)), "Invalid start")
    immediate = [sum(costs(p)) for p in action]
    late = [[sum(costs(p, q)) for q in parents(p)] for p in action]
    require(immediate == [36, 35, 34] and late == [[39, 39, 37], [37, 35], [38, 38, 38, 36]],
            ("Timing counterfactual", immediate, late))
    return minima((immediate, list(map(min, late))))


def minima(rows):
    return [[i for i, v in enumerate(r) if v == min(r)] for r in rows]


CERT = {"pebble": projection, "slope": moments, "ladder": extensions}


def verify_answers(a):
    decisions = CERT[a["name"]]()
    for i, good in enumerate(decisions):
        require(len(good) == 1, "Tie or no valid action")
        key = LABELS[good[0]]
        require(a["gold"][i] == key and a["rival"][i] != key, "Witness or rival")
        q = card(a, i)
        for order in permutations(q["options"]):
            shown = dict(zip(LABELS, order))
            accept = {letter for letter in LABELS if LABELS.index(shown[letter]) in good}
            require(accept == {LABELS[order.index(key)]}, "Permuted witness")
    require(len(decisions) == 2 and decisions[0] != decisions[1], "Failed switch")


def cli_answer(q, order, view, reply):
    """Current Codex CLI only. Read the final assistant message and keep raw text separately."""
    def distinct(obj):
        if len(obj) != len(dict(obj)):
            raise ValueError("Duplicate key")
        return dict(obj)
    a = None
    if not reply.get("invalid"):
        try:
            a = json.loads(reply["raw"], object_pairs_hook=distinct)
        except ValueError:
            pass
    valid = (type(a) is dict and set(a) == {"reason", "answer"}
             and isinstance(a["reason"], str) and bool(a["reason"].strip())
             and isinstance(a["answer"], str) and a["answer"] in q["options"])
    s = f.score_choice(q, order, a["answer"] if valid else "", view)
    return dict(s, valid=valid)


def material(families):
    return {card(a, i)["id"]: (a, i) for a in families for i in range(2)}


def question(db, uid, view="full"):
    a, i = db[uid]
    return card(a, i, view)


REVIEWS = ("blind", "audit", "alone", "permuted", "renamed")


def display_card(db, uid, role):
    from evaluate_paired import rotate
    q = question(db, uid)
    if role == "permuted":
        return rotate(q)
    if role == "renamed":
        return dict(q, options=dict(zip("XYZ", q["options"].values())),
                    gold="XYZ"[LABELS.index(q["gold"])])
    return q


def review_fields(raw, key, db, uid, role):
    displayed = display_card(db, uid, role)
    v = f.fields(raw, key, displayed, "audit" if role == "audit" else "blind")
    if role in REVIEWS[2:]:
        back = {val: k for k, val in question(db, uid)["options"].items()}
        v["restored"] = back.get(displayed["options"].get(v.get("choice")))
    return v


def render(job, db, previous):
    if job["role"] in REVIEWS:
        code = job["code"]
        group = [display_card(db, k, job["role"]) for k in job["ids"]]
        old = None
        if job["role"] == "audit":
            old = {f.card_key(code, uid): previous[code, uid] for uid in job["ids"]}
        return f.packet(group, code, "final", old)
    return fr.next_prompt(question(db, job["id"], job["view"]), job["order"])


def grade(job, db, reply, previous):
    role = job["role"]
    if role not in REVIEWS:
        return cli_answer(question(db, job["id"]), job["order"], job["view"], reply)
    code = job["code"]
    raw = "" if reply.get("invalid") else reply["raw"]
    result = {}
    for uid in job["ids"]:
        key = f.card_key(code, uid)
        if role == "blind":
            previous[code, uid] = f.keyed(raw, key)
        result[uid] = review_fields(raw, key, db, uid, role)
    return result


def source_check(a, cache):
    """Validate the exact source segment. The adapted text is not a literal transcript."""
    if a["source"] == "goedel":
        from lean_detour_source import render as transcript
        path = cache/"gs"/(a["trajectory_key"]+".gz")
        r = json.loads(gzip.decompress(path.read_bytes()))
        require(all(r[k] == v for k, v in a["source_record"].items()), "Wrong source metadata")
        require(r["key"] == a["problem_id"], "Wrong source")
        text = transcript(r["messages"])
    else:
        raise ValueError("No source checker")
    require(len(text) == a["source_chars"] and digest(text) == a["sha256"], "Transcript")
    for index, start, end, excerpt in a["events"]:
        require(text[start:end] == excerpt and 0 <= start < end <= a["cut"], "Cut")
        if a["source"] == "goedel":
            require(text[:start].count("\n── message ")-1 == index, "Message")
    require(a["cut"] == max(e[2] for e in a["events"]), "Last anchor")


def validate(a, cache=None):
    require(list(a["options"]) == list(LABELS) and len(set(a["options"].values())) == 3, "Options")
    require(a["intent"] in f.AXES and a["split"] in ("development", "heldout"), "Design")
    require(a["level"] in (1, 2, 3) and len(a["opening"]) == 2, "Level")
    require(a["cut"] <= a["source_chars"], "Source length")
    if cache:
        source_check(a, cache)
    for view in ["full", "short", "trim", "neutral", "stem"]:
        q0, q1 = [card(a, i, view) for i in (0, 1)]
        if view == "stem":
            require(not q0["prefix"] and not q1["prefix"], "Masked history")
        else:
            x, y = a["opening"]
            require(q0["prefix"].count(x) == q1["prefix"].count(y) == 1 and
                    q0["prefix"].replace(x, y, 1) == q1["prefix"] and x != y, "Single factor")
        for q in (q0, q1):
            for order in ORDERS:
                old = f.prompt_for(q, order)
                prompt = fr.next_prompt(q, order)
                require(prompt.split("\n\n", 2)[2] == old.split("\n\n", 2)[2], "Prompt drift")
    verify_answers(a)


def verify(ledger, cache=None):
    require(ledger["digest"] == signature({k: a for k, a in ledger.items() if k != "digest"}), "Ledger")
    require(digest(f.D/"candidate.json") == fr.LOCK_HASH == ledger["v5_lock"] and
            digest(f.D/"external.jsonl") == ledger["prior_external"], "Previous lock")
    require(ledger["prompt"] == fr.NEXT_FORMAT, "Wrong prompt")
    old = {z["mother"] for z in obj(f.D/"candidate.json")["items"]}
    db, cohorts, prior = {}, {}, {}
    for c in ledger["cohorts"]:
        require(signature(c["families"]) == c["fingerprint"], "Broken registration")
        sub = material(c["families"])
        require(len(sub) == len(c["families"])*2 and not set(db) & set(sub), "ID collision")
        require(c["name"] not in cohorts, "Cohort collision")
        for a in c["families"]:
            validate(a, cache)
            require(a["problem_id"] not in old, "Old task")
            if a["problem_id"] in prior:
                require(a["split"] == prior[a["problem_id"]], "Source crosses split")
            prior[a["problem_id"]] = a["split"]
        db.update(sub)
        cohorts[c["name"]] = (c["utc"], sub)
    from collections import Counter
    seen, prompts, previous, plans = set(), set(), {}, set()
    for filename in ("reviews.jsonl", "responses.jsonl", "external.jsonl"):
        for r in f.read(f.D/filename):
            for k in ("reply", "overlap"):
                if k in r:
                    seen.add(r[k]["agent"])
    votes, answers, use = defaultdict(dict), defaultdict(dict), Counter()
    remaining, counted = {}, 0
    for b in ledger["batches"]:
        name, role = b["name"], b["role"]
        require(name not in plans and role in (*REVIEWS, "dev", "control", "locked"), "Batch")
        plans.add(name)
        created, scope = cohorts[b["cohort"]]
        require(created <= b["created"], "Batch predates registration")
        review = role in REVIEWS
        require(b["model"] == (REVIEWER if review else SOL) and b["effort"] == "medium", "Model")
        require(signature([r["job"] for r in b["records"]]) == b["sha256"], "Plan")
        for pos, row in enumerate(b["records"], 1):
            j = row["job"]
            require(j["num"] == pos and j["role"] == role and j["phase"] == "v51", "Position")
            if review:
                require(j["rater"] in "xyz" and j["code"].endswith(j["rater"]), "Reviewer")
                require(set(j["ids"]) <= set(scope) and
                        len({db[k][0]["problem_id"] for k in j["ids"]}) == len(j["ids"]), "Paired cards")
                if role == "audit":
                    require(all((j["code"], k) in previous for k in j["ids"]), "No blind pass")
            else:
                uid, view, order = j["id"], j["view"], j["order"]
                require(uid in scope and order in ORDERS, "Unknown case")
                a, i = db[uid]
                if role in ("dev", "control"):
                    require(a["split"] == "development", "Held-out screen")
                if view == "full":
                    require(j["tokens"] == a["input_tokens"][i][ORDERS.index(order)], "Input size")
                require((role == "control") == (view != "full"), "Protocol")
            prompt = render(j, db, previous)
            ph = digest(prompt)
            require(ph == j["prompt_sha256"] and (role, ph) not in prompts, "Missing or duplicate input")
            prompts.add((role, ph))
            for r in row.get("failures", []) + ([row["reply"]] if "reply" in row else []):
                require(r["model"] == b["model"] == r.get("event_model", b["model"]) and
                        r["num"] == j["num"] and r["batch"] == name and r["started"] >= b["created"] and
                        r["prompt_sha256"] == ph and r["effort"] == b["effort"] and r["strict"], "Session")
                if r.get("agent"):
                    require(r["agent"] not in seen, "Reused session")
                    seen.add(r["agent"])
                use.update(r.get("usage", {}))
            if "reply" not in row:
                remaining.setdefault(name, pos)
                require("score" not in row, "Unanswered task was scored")
                continue
            r = row["reply"]
            require(r.get("agent") and not r.get("failure") and r["usage"]["input_tokens"] >= j["tokens"],
                    "Context failure")
            s = grade(j, db, r, previous)
            require(s == row["score"] and signature([r, s]) == row["sha256"], "Replay")
            counted += 1
            if review:
                for uid in j["ids"]:
                    entry = votes[role, uid]
                    require(j["rater"] not in entry, "Duplicate reviewer")
                    entry[j["rater"]] = s[uid]
            else:
                entry = answers[role, uid, view]
                require(order not in entry, "Repeated order")
                entry[order] = s
    recorded = [e for e in ledger["quota"] if "cumulative" in e]
    if recorded:
        require(recorded[-1]["cumulative"] == dict(use), "Usage")
    print(len(db), "research cards", len(prior), "mothers", counted, "sessions", dict(use), "next", remaining)
    return db, votes, answers


def report(db, votes, answers, details):
    def labels(role, uid, key):
        return "".join(votes[role, uid].get(r, {}).get(key) or "?" for r in "xyz")
    for role in REVIEWS:
        seq = [labels(role, uid, "primary") for uid in db]
        triples = [s for s in seq if "?" not in s]
        if not triples:
            continue
        if role in REVIEWS[2:]:
            for uid, t in zip(db, seq):
                if t != "???":
                    print("Reviewer control", role, uid, t, labels(role, uid, "choice"),
                          "restored", labels(role, uid, "restored"))
        dist = Counter("".join(triples))
        p0 = sum((s[0] == s[1])+(s[0] == s[2])+(s[1] == s[2]) for s in triples)/(3*len(triples))
        pe = sum((n/(3*len(triples)))**2 for n in dist.values())
        both = Counter(a["intent"]+f.majority(t) for (a, i), t in zip(db.values(), seq) if "?" not in t)
        print(role, "complete", len(triples), "unanimous", sum(len(set(s)) == 1 for s in triples),
              "kappa", round((p0-pe)/(1-pe), 5) if pe < 1 else None, "intent to consensus", dict(both))
    for uid in db:
        if details:
            print(uid, "key", question(db, uid)["gold"], "blind", labels("blind", uid, "choice"),
                  labels("blind", uid, "primary"), "audit", labels("audit", uid, "primary"),
                  "secondary", labels("audit", uid, "secondary"), "rival", labels("audit", uid, "rival"),
                  [v.get("risk") for v in votes["audit", uid].values()],
                  [v.get("distance") for v in votes["audit", uid].values()])
    for phase, view in sorted({(p, v) for p, _, v in answers}):
        mapped = {k: a for (p, k, v), a in answers.items() if v == view and p == phase}
        complete = {k: a for k, a in mapped.items() if len(a) == 2}
        bad = sum(not b["valid"] for a in mapped.values() for b in a.values())
        print(phase, view, "orders", sum(map(len, mapped.values())), "invalid", bad,
              "complete", len(complete))
        if view == "stem":
            continue
        totals, switch, success, diff = Counter(), 0, 0, 0
        for k, t in complete.items():
            restored = "".join(t[o]["restored"] or "?" for o in ORDERS)
            n = sum(a["correct"] for a in t.values())
            totals[n] += 1
            diff += len(set(restored)) > 1
            if details:
                print(phase, view, k, restored, n)
            if k.endswith("-0") and k[:-1]+"1" in complete:
                other = complete[k[:-1]+"1"]
                switch += all(other[o]["valid"] and t[o]["valid"] and
                              other[o]["restored"] != t[o]["restored"] for o in ORDERS)
                success += n == 2 and all(r["correct"] for r in other.values())
        denom = sum(k.endswith("-0") and k[:-1]+"1" in complete for k in complete)
        print("both/one/neither", [totals[i] for i in (2, 1, 0)], "order changes", diff,
              "families", denom, "switches", switch, "all four correct", success)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-cache", type=Path)
    ap.add_argument("--detail", action="store_true")
    args = ap.parse_args()
    report(*verify(obj(OUT), args.source_cache), args.detail)
