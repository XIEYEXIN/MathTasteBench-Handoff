"""Reproduce the 5.0 design, diagnostic and acceptance tables without model calls."""
from collections import Counter, defaultdict
from itertools import product
import argparse
import statistics

import fifth as f
import fifth_selection as fs
from fifth import D, AXES, SOURCES, ORDERS, both, digest, obj, read, require

LOCK_HASH = "d8867fa1d72976c7fe55b00510b2656ce9cef0dcd9eb8aa6f5872b61eddc0da8"
SEED = 20261227


def partition(rows, fn):
    groups = defaultdict(list)
    for r in rows:
        groups[fn(r)].append(r)
    return groups


def cluster(r):
    return r["source"], r["mother"]


def rate(n, k):
    return f"{n}/{k} ({100*n/k:.2f}%)" if k else "NA"


def label_table(rows):
    for field in ("blind", "audit"):
        a = f.abilities.agreement([z[field] for z in rows])
        print(field, a["unanimous"], "/", len(rows), "kappa", round(a["fleiss_kappa"], 6),
              "pairwise", round(a["pairwise"], 6), a["disagreements"])
    for title, part in (("retained", [r for r in rows if r["v4"]]),
                        ("new", [r for r in rows if r["wave"]])):
        print(title, "rows=original label/author target, columns=RCBP")
        for a in AXES:
            e = [r for r in part if r["origin_label"] == a]
            print(a, [sum(r["primary"] == b for r in e) for b in AXES])
    print("Secondary pairs", Counter(z["primary"]+z["secondary"] for z in rows if z["secondary"]))
    print("Checks", Counter(tuple(sorted(z["verdicts"], key=str)) for z in rows))
    print("Summary R", Counter(z["summary_votes"] for z in rows if z["primary"] == "R"))
    print("Route P", Counter(z["route_votes"] for z in rows if z["primary"] == "P"))
    for a, b in ("CB", "PC"):
        cells = [r for r in obj(fs.LOCK)["items"] if r["v4"] and r["origin_label"] == a
                 and r["prior_secondary"] == b]
        print("Original", a+b, len(cells), "all", Counter(r.get("primary", "-") for r in cells),
              "retained", Counter(r["primary"] for r in cells if r["v5"]))


def design_table(rows):
    ms = f.design()
    chosen = {z["id"] for z in rows}
    require(len(chosen) == 600, "Duplicate card")
    require({z["v5"] for z in rows} == set(range(1, 601)), "Missing edition slot")
    require(all(len({z["split"] for z in g}) == 1 for g in partition(rows, cluster).values()),
            "Source split across development and validation")
    print("Edition", len(rows), len(partition(rows, cluster)), "sources", Counter(z["source"] for z in rows))
    print("Status", Counter(z["status"] for z in obj(fs.LOCK)["items"]))
    print("Split", Counter((z["split"], z["wave"] > 0) for z in rows))
    print("Key", Counter((z["width"], z["key"]) for z in rows))
    print("Pairs", Counter((bool(z["wave"]), z["primary"]) for z in rows if z["paired_with"]))
    print("Char stats: n, median, nearest-rank p90, >=1k/5k/10k")
    label_table(rows)
    for k, cats in [("source", SOURCES), ("primary", AXES), (None, ["all"])]:
        for val in cats:
            vs = [r for r in rows if k is None or r[k] == val]
            print(val, Counter(r["visible"] for r in vs))
            for measure in ("source_chars", "chars", "tokens", "distance", "design_distance"):
                print(" ", measure, f.summary(r[measure] for r in vs if r[measure] is not None))
            print("  majority necessity", sum(r["needs"].count("Y") >= 2 for r in vs),
                  "new contrast>=1k", sum(r["wave"] > 0 and r.get("contrast", {}).get("suffix", -1) >= 1000 for r in vs))
            depths = [r["proposed_depth"] for r in vs if r["proposed_depth"] is not None]
            print("  author depth, heterogeneous units", Counter(depths), "unknown", len(vs)-len(depths))
    print("Source history kinds", Counter((z["source"], z["visible"]) for z in rows))
    print("Control type", Counter((ms[z["id"]]["trim_type"], ms[z["id"]]["neutral_type"])
                                  for z in rows if z["wave"]))
    for k in ("new", "retained"):
        changed = [r for r in rows if r["status"] == k and r["paired_with"]]
        print("Contrast items", k, len(changed), "gap", f.summary(r["contrast"]["suffix"] for r in changed))


def anchor_stats(rows, votes, db):
    """Added exact locations for data inspection. The audit quotation may be partial."""
    out = []
    allitems = obj(fs.LOCK)["items"]
    for row in allitems:
        if not row.get("panel"):
            continue
        q = db[row["id"]]
        panel = votes[row["panel"], "audit", row["id"]]
        for d, k, quote in row["anchors"]:
            assert panel[k]["need"] == "Y" and panel[k]["anchor"] == quote
            a = q["prefix"].rfind(quote)
            require(a >= 0 and len(q["prefix"])-a-len(quote) == d, "Changed quote")
            out.append((row["id"], a, d))
    print("Literal anchors (all completed panels)", len(out), "cards", len({v[0] for v in out}))
    print("Accepted cards with >=2 valid anchors", sum(r["distance"] is not None for r in rows))


def bucket(n):
    if n < 1000:
        return "0-999"
    if n < 5000:
        return "1000-4999"
    return "5000-9999" if n < 10000 else "10000+"


def bins(r):
    d = r["distance"]
    return dict(overall="all", axis=r["primary"], source=r["source"], subject=r["subject"],
                length=bucket(r["chars"]), width=str(r["width"]), history=r["visible"],
                split=r["split"], version=r["status"], cohort=str(r["wave"]),
                intervention=("new" if r["wave"] else "old") if r["paired_with"] else "none",
                dependence="unconfirmed" if d is None else ("remote" if d >= 1000 else "near"),
                summary=("summary" if r["summary"] else "other") if r["primary"] == "R" else None,
                route=(r["route"] or "?") if r["primary"] == "P" else None)


def stats(values):
    n = len(values)
    complete = [v for v in values if all(v.get(o) for o in ORDERS)]
    answers = [(v["original"], v["rotated"]) for v in complete]
    hits = Counter(sum(int(x["correct"]) for x in pair) for pair in answers)
    invalid = sum(not x["restored"] for pair in answers for x in pair)
    switches = sum(a["restored"] != b["restored"] for a, b in answers
                   if a["restored"] and b["restored"])
    valid = sum(bool(a["restored"] and b["restored"]) for a, b in answers)
    first = sum(a["correct"] for a, b in answers)
    rotated = sum(b["correct"] for a, b in answers)
    require(sum(hits.values()) == len(complete) and first+rotated == 2*hits[2]+hits[1],
            "Outcome conservation")
    return dict(n=n, pairs=len(answers), both=hits[2], one=hits[1], neither=hits[0],
                first=first, rotated=rotated, switches=switches, valid=valid, unparsed=invalid)


def summary_lines(rows, data):
    out = defaultdict(list)
    for z in rows:
        for field, key in bins(z).items():
            if key is not None:
                out[field, key].append(data[z["id"]])
    for key, values in sorted(out.items()):
        result = stats(values)
        print(*key, *result.values())


def standardized(rows, data, features):
    before = [r for r in obj(fs.LOCK)["items"] if r["v4"]]
    def cell(r):
        return tuple(r["origin_label"] if key == "primary" and not r["v5"] else r[key]
                     for key in features)
    base = Counter(tuple(r["origin_label"] if key == "primary" else r[key]
                         for key in features) for r in before)
    groups = partition(rows, cell)
    gaps = {k: w for k, w in base.items() if k not in groups}
    if gaps:
        return {"uncovered v4 cells": gaps}
    return sum(w*statistics.mean(int(both(data[r["id"]])) for r in groups[k])
               for k, w in base.items())/sum(base.values())


def by_mother(rows, data):
    groups = partition(rows, cluster)
    values = [statistics.mean(int(both(data[r["id"]])) for r in g) for g in groups.values()]
    return len(groups), statistics.mean(values)


def boot(rows, values, seed=SEED):
    """Equal sampling probabilities for mothers, keeping all correlated cards together."""
    import random
    rng = random.Random(seed)
    groups = partition(rows, cluster)
    keys = sorted(groups, key=repr)
    sizes = [len(groups[k]) for k in keys]
    counts = [sum(values[z["id"]] for z in groups[k]) for k in keys]
    results = []
    for _ in range(10000):
        ix = rng.choices(range(len(keys)), k=len(keys))
        results.append(sum(counts[i] for i in ix)/sum(sizes[i] for i in ix))
    results.sort()
    return tuple(round(100*x, 3) for x in (sum(counts)/sum(sizes), results[249], results[9749]))


def flip(rows, data):
    db = f.cards()
    def action(r, o):
        u = r["id"]
        return db[u]["options"].get(data[u][o]["restored"])
    keep = {r["id"]: r for r in rows}
    pairs = [(r, keep[r["paired_with"]]) for r in rows
             if r["paired_with"] and r["id"] < r["paired_with"]]
    for key, pairlist in partition(pairs, lambda pair: bool(pair[0]["wave"])).items():
        for name, values in [("all", pairlist), ("P/P", [p for p in pairlist if
                all(r["primary"] == "P" for r in p)]), ("gap>=1000", [p for p in pairlist if
                min(r["contrast"]["suffix"] for r in p) >= 1000])]:
            if not values:
                continue
            allfour = sum(all(both(data[r["id"]]) for r in p) for p in values)
            switch = sum(all(None not in (action(x, o), action(y, o)) and action(x, o) != action(y, o)
                             for o in ORDERS) for x, y in values)
            require(switch >= allfour, "Contrast coverage")
            print("Paired", "new" if key else "retained", name,
                  "4/4", rate(allfour, len(values)), "switch both orders", rate(switch, len(values)))


def acceptance(rows, groups):
    all_data = {}
    for b in fs.RUNS:
        plan = obj(D / "protocol.json")["paired"]["plans"][b]
        data = {r["id"]: groups[b, "full", r["id"]] for r in rows}
        stats_all = stats(data.values())
        print(b, plan["completed"], "sessions", "technical failures", plan["failed_attempts"])
        if plan["pending"]:
            print("INCOMPLETE, no final score", stats_all, "next plan positions", plan["pending"][:10])
            continue
        require(stats_all["pairs"] == 600, b)
        print(b, "both", rate(stats_all["both"], 600))
        print("group value n complete both one neither original rotated switches valid_pairs invalid_answers")
        summary_lines(rows, data)
        print("Equal mothers", by_mother(rows, data))
        for target in (("source", "width"), ("source", "primary"), ("primary", "width"),
                       ("source", "primary", "width")):
            print("v4-standardized", target, standardized(rows, data, target))
        print("Cluster 95% percentile CI, percent", boot(rows, {u: int(both(v)) for u, v in data.items()}))
        flip(rows, data)
        if b == "v5-sol":
            print("Integer threshold <=326", stats_all["both"] <= 326)
            base = f.historical_scores()
            old = [r for r in rows if r["v4"]]
            print("Retained (selection affected) historical vs fresh",
                  Counter((both(base[r["id"]]), both(data[r["id"]])) for r in old))
        all_data[b] = data
    if len(all_data) == 2:
        a, b = [all_data[x] for x in fs.RUNS]
        delta = {u: int(both(a[u]))-int(both(b[u])) for u in a}
        for name, sample in [("overall", rows)] + list(partition(rows, lambda r: r["primary"]).items()):
            print("Sol - Terra, percentage points", name, boot(sample, delta),
                  Counter((both(a[r["id"]]), both(b[r["id"]])) for r in sample))
    return all_data


def controls(groups):
    meta = f.design()
    for batch in range(1, 5):
        ids = [u for u, z in meta.items() if z["split"] == "development" and z["round"] == batch]
        results = [groups["screen"+str(batch), "full", u] for u in ids]
        print("Development", batch, stats(results))
    for variant in ("short", "trim", "neutral"):
        outcomes = defaultdict(Counter)
        for (name, v, uid), data in groups.items():
            if (name, v) != ("history1", variant) or meta[uid]["split"] == "debug":
                continue
            ref = groups["screen1", "full", uid]
            if any(not data.get(o) or not ref.get(o) for o in ORDERS):
                continue
            for key in {"all", meta[uid].get(variant+"_type", "all")}:
                c = outcomes[key]
                c["n"] += 1
                c["both_baseline"] += both(ref)
                c["both_variant"] += both(data)
                c["both_pass"] += both(data) and both(ref)
                c["same"] += all(bool(data[o]["restored"]) and data[o]["restored"] == ref[o]["restored"]
                                 for o in ORDERS)
        for key, counts in outcomes.items():
            print("History - nondebug", variant, key, dict(counts))
    shared = [e["job"] for e in read(D / "responses.jsonl") if e["batch"] == "history1"
              and e["job"]["variant"] == "stem" and e["job"]["order"] == "original"]
    print("Unscored stem-only unique displays per order", len(shared), "shared",
          sum(bool(j.get("equally_rendered")) for j in shared))


def surface_audit(rows):
    """Fixed non-fitted baselines. Each rule breaks ties at the first displayed action."""
    import re
    import unicodedata
    from evaluate_paired import rotate

    def words(s):
        return set(re.findall(r"[a-z]{2,}|[0-9]+|[\u4e00-\u9fff]", unicodedata.normalize("NFKC", s).lower()))

    def overlap(x, y):
        return len(x & y)/max(1, len(x | y))

    cards = f.cards()
    features = {}
    old = [r for r in obj(fs.LOCK)["items"] if r["v4"]]
    for r in old+[r for r in rows if r["wave"]]:
        uid = r["id"]
        card = cards[uid]
        stem, history = words(card["problem"]), words(card["prefix"])
        values = {}
        for opt in card["options"].values():
            tokens = words(opt)
            values[opt] = {"longest": len(opt), "shortest": -len(opt),
                           "stem_lexical": overlap(tokens, stem), "history_lexical": overlap(tokens, history),
                           "numerical": len(re.findall(r"[0-9]+", opt))}
        choices = [list(c["options"].values()) for c in (card, rotate(card))]
        features[uid] = {}
        require(card["gold"] == r["key"] and len(values) == r["width"], uid)
        for field in next(iter(values.values())):
            action = [max(v, key=lambda o: values[o][field]) for v in choices]
            ties = [o for o, vec in values.items() if vec[field] == values[action[0]][field]]
            win = card["options"][r["key"]] in ties
            features[uid][field] = (all(a == card["options"][r["key"]] for a in action),
                                    len(set(action)) == 1, win/len(ties), win/len(ties)**2,
                                    len(ties) == r["width"])
    for group, items in [("v4", old), ("v5", rows),
                         ("added", [r for r in rows if r["wave"]]),
                         ("added_holdout", [r for r in rows if r["wave"] and r["split"] != "development"])]:
        templates = Counter(z["template"] for z in items)
        print("Templates", group, len(items), "distinct", len(templates), "maximum", max(templates.values()),
              "excess", sum(v-1 for v in templates.values()),
              "pair collision", round(sum(v*(v-1) for v in templates.values())/len(items)/(len(items)-1), 5))
        print("Cue control", group, "n", len(items), "random fixed content",
              round(sum(1/z["width"] for z in items), 2), "independent guesses",
              round(sum(1/z["width"]**2 for z in items), 2))
        for field in next(iter(features.values())):
            scored = [features[r["id"]][field] for r in items]
            print(" ", field, "both", sum(t[0] for t in scored), "same", sum(t[1] for t in scored),
                  "tied random stable/fresh", round(sum(t[2] for t in scored), 2),
                  round(sum(t[3] for t in scored), 2), "all tied", sum(t[4] for t in scored))
    contrasts = [r for r in rows if r["wave"] and r["paired_with"]]
    keep = {z["id"]: z for z in rows}
    equal = Counter()
    for a in contrasts:
        b = keep[a["paired_with"]]
        if a["id"] >= b["id"]:
            continue
        c, d = cards[a["id"]], cards[b["id"]]
        equal["same_stem"] += c["problem"] == d["problem"]
        equal["same_option_set"] += set(c["options"].values()) == set(d["options"].values())
        equal["same_order"] += c["options"] == d["options"]
        equal["opposite"] += c["options"][c["gold"]] != d["options"][d["gold"]]
        equal["pairs"] += 1
    print("New counterfactual controls", dict(equal))


def horizons(rows):
    """Re-solve retained finite games. Numbers are action costs under stated rules only."""
    from collections import deque
    from fractions import Fraction
    from functools import lru_cache
    from itertools import combinations, combinations_with_replacement, permutations
    import math
    import re
    cards = f.cards()
    by_number = {r["v5"]: r for r in rows}

    def card(i):
        r = by_number[i]
        require(r["primary"] == "P" and r["v4"] == i and not r["wave"], str(i))
        return cards[r["id"]]

    def present(i, unit, cost, win):
        q = card(i)
        values = {k: cost(o) for k, o in q["options"].items()}
        require([k for k, val in values.items() if win(val)] == [q["gold"]], str(i))
        print(i, unit, "including first action", values, "key", q["gold"])

    def ints(s):
        return tuple(map(int, re.findall(r"[0-9]+", s)))

    # At most 14 consecutive integers, so a prime >13 never competes with a later assignment.
    def factors(v):
        primes = [i for i in range(2, v+1) if v % i == 0 and all(i % j for j in range(2, math.isqrt(i)+1))]
        return (0,) if max(primes) > 13 else tuple(1 << p for p in primes)

    factors_at = {v: factors(v) for v in range(167, 194)}

    @lru_cache(None)
    def alive(lo, hi, used):
        if hi-lo == 13:
            return 0
        return min(max((1+alive(min(lo, v), max(hi, v), used | p)
                        for p in factors_at[v] if not used & p), default=0)
                   for v in (lo-1, hi+1))

    present(54, "guaranteed assignments capped at 14",
            lambda o: 1+alive(180, 180, 1 << ints(o)[0]), lambda t: t == 14)

    # The growth bound rules out branches, never an alternative legal sum.
    def append_block(s, left):
        if s[-1] == 2004:
            return True
        if not left or s[-1] << left < 2004:
            return False
        nexts = {x+y for x, y in combinations_with_replacement(s, 2) if s[-1] < x+y <= 2004}
        return any(append_block(s+(n,), left-1) for n in sorted(nexts, reverse=True))

    def blocks(opt):
        have = (1, 2, 3, 6, 12, 24, 48, 96, 192)
        v = ints(opt)[0]
        require(any(x+y == v for x, y in product(have, repeat=2)), opt)
        return next((t for t in range(1, 7) if append_block(have+(v,), t-1)), ">6")

    present(55, "minimum appended blocks", blocks, lambda t: type(t) == int)

    # Partition possible hidden assignments by all three possible answers, including equality bands.
    pairs = list(combinations(range(6), 2))
    def comparable(world, pair):
        a, b = (world[i] for i in pair)
        return int(2*a < b)-int(2*b < a)

    triples = defaultdict(list)
    for xyz in permutations(range(1, 17), 3):
        triples[sum(xyz)].append(xyz)
    worlds = [v+w for opts in triples.values() for v, w in product(opts, repeat=2)
              if 2*v[0] < w[0] and 2*v[1] < w[1] and set(v).isdisjoint(w)]
    require(len(worlds) == 1362, "72 worlds")

    def masks(worlds, fn, predicates):
        out = {}
        for p in predicates:
            groups = defaultdict(int)
            for j, w in enumerate(worlds):
                groups[fn(w, p)] |= 1 << j
            out[p] = groups
        return out

    def resolve(worlds, partitions, targets):
        @lru_cache(None)
        def possible(m, steps):
            if targets is None:
                if m & (m-1) == 0:
                    return True
            elif any(m & t == m for t in targets):
                return True
            return steps > 0 and any(all(not (m & y) or
                                            (m & y != m and possible(m & y, steps-1))
                                            for y in outcomes.values())
                                     for outcomes in partitions.values())

        def rounds(p, cap):
            return next((d for d in range(1, cap+1) if
                         all(possible(v, d-1) for v in partitions[p].values())), ">"+str(cap))
        return rounds

    bands = masks(worlds, comparable, pairs)
    ask = resolve(worlds, bands, [g.get(0, 0) for g in bands.values()])
    present(72, "minimax comparisons",
            lambda o: ask(tuple(map("abcdef".index, re.findall(r"\b[a-f]\b", o))), 3),
            lambda t: isinstance(t, int) and t <= 2)

    # Integer rescaling makes all six pairwise averaging steps exact.
    def finish(opt):
        v = tuple(64*x for x in (-10, -4, 1, 2, 4, 7))
        def move(a, i, j):
            require((a[i]+a[j]) % 2 == 0, "averaging")
            w = (a[i]+a[j])//2
            return tuple(sorted([x for k, x in enumerate(a) if k not in (i, j)]+[w, w]))
        states = {move(v, *(i-1 for i in ints(opt)))}
        for step in range(1, 7):
            if (0,)*6 in states:
                return step
            if step < 6:
                states = {move(a, i, j) for a in states if sum(z != 0 for z in a) <= 2*(6-step)
                          for i, j in pairs if a[i] != a[j]}
        return ">6"

    present(74, "minimum pair averages", finish, lambda t: isinstance(t, int) and t <= 5)

    # Reverse BFS certifies a lower bound. Test exact six-move feasibility independently.
    def neighbors(pt):
        x, y = pt
        for i, j in product(range(-13, 14), repeat=2):
            if i*i+j*j == 169 and 0 <= x+i <= 16 and 0 <= y+j <= 21:
                yield x+i, y+j

    edge = {p: set(neighbors(p)) for p in product(range(17), range(22))}
    for i, goal in ((81, (9, 20)), (175, (4, 11))):
        dist, todo = {goal: 0}, deque([goal])
        while todo:
            a = todo.popleft()
            for b in edge[a]-dist.keys():
                dist[b] = dist[a]+1
                todo.append(b)
        reach = {goal}
        for _ in range(5):
            reach = {p for v in reach for p in edge[v]}
        for s in card(i)["options"].values():
            require(ints(s) in edge[(2, 17)] and ints(s) in dist
                    and ((ints(s) in reach) == (dist[ints(s)] == 5)), s)
        present(i, "minimum moves", lambda s: dist[ints(s)]+1, lambda t: t == 6)

    def min_lines(opt):
        first = ints(opt)[0]
        def certificate(n, known, left):
            if n in known:
                return True
            if not left:
                return False
            products = {i*j for i, j in combinations(known, 2)
                        if i*j <= n and math.gcd(i, j) == 1}
            if n in products:
                return True
            if left == 1:
                return False
            actions = (products | set(range(2, max(known))))-known
            return any(certificate(n, known | {v}, left-1) for v in actions)
        initial = {2, 3, 4, 5, 6, 7, first}
        return tuple(next((d for d in range(1, 5) if certificate(n, initial, d-1)), ">4")
                     for n in (106, 218))

    present(83, "minimum lines by revealed endpoint", min_lines, lambda v: ">4" not in v)

    # Exhaust the certified bounds for t=6 and test equality in original coordinates.
    worlds = []
    for a in range(1, 4):
        for b in range(a, 9):
            L, R = 5*a*b-2*a-2*b-4, 2*(a+2)*(b+2)
            if L <= 0:
                continue
            low = max(b, R//L+1)
            for A in range(2, 1+math.isqrt(6*a*b*low//(L*low-R))):
                den = L*A*A-6*a*b
                if den <= 0 or R*A*A % den or R*A*A//den < low:
                    continue
                x, y, z = a+1, b+1, R*A*A//den+1
                require(6*(A*A-1)*(x*x-1)*(y*y-1)*(z*z-1) == (A*(x+1)*(y+1)*(z+1))**2, "84")
                worlds.append((A, x, y, z))
    require(len(set(worlds)) == len(worlds) == 12, "84 worlds")
    tests = sorted({(j, v) for w in worlds for j, v in enumerate(w)})
    ask = resolve(worlds, masks(worlds, lambda w, p: w[p[0]] == p[1], tests), None)
    present(84, "minimax equality tests", lambda o: ask(
        ("Axyz".index(re.search(r"([Axyz])=", o)[1]), ints(o)[0]), 6),
        lambda t: isinstance(t, int) and t <= 5)

    unused = frozenset(range(1, 23))-{2, 17}
    progressions = {frozenset(range(a, a+4*d, d)) for d in range(1, 8) for a in range(1, 23-3*d)}
    @lru_cache(None)
    def decision(rem, total, pivot=None):
        if not rem:
            return 0
        branches = {v: [p for p in progressions if v in p and p <= rem] for v in rem}
        j = min(rem, key=lambda v: (len(branches[v]), v))
        if not branches[j]:
            return 0
        if len(branches[j]) == 1:
            return decision(rem-branches[j][0], total)
        agg = sum if total else max
        return 1+min(agg(decision(rem-g, total) for g in branches[k])
                     for k in ([pivot] if pivot else rem))

    for i, total, cap in [(217, False, 2), (242, True, 5)]:
        present(i, "minimum number of branching nodes" if total else "minimum worst branch depth",
                lambda o: decision(unused, total, ints(o)[0]), lambda t: t <= cap)

    for i, n, bound in ((360, 9, Fraction(1, 5)), (364, 10, Fraction(4, 25))):
        schedules = list(f.schedules(n))
        present(i, "fewest feasible blocks", lambda o: min(
            (len(seq) for seq, dev in schedules if seq[0] == ints(o)[0] and dev <= bound), default=None),
            lambda t: t is not None)


def strict_answer(card, order, raw):
    """Require exactly one allowed uppercase character, with no fallback extraction."""
    eligible = isinstance(raw, str) and len(raw) == 1 and raw in card["options"]
    return f.score_choice(card, order, raw if eligible else "", "full")


def recovery(rows):
    """Reuse complete v4 pairs for all exact matches. Never choose between observed scores."""
    db = f.cards()
    old = {c["id"]: c for c in f.baseline()[0]}
    refs, pending = {}, []
    fresh = {r["job"]["num"]: r for r in read(D/"responses.jsonl") if r["batch"] == "v5-sol"}
    require(len(fresh) == 1200, "Original plan")
    for h in read(f.E4/"responses.jsonl"):
        if h["phase"] == "independent":
            key = h["id"], h["order"]
            require(key not in refs and h["model"] == "gpt-5.6-sol" and h["effort"] == "medium", key)
            refs[key] = h
    require(len(refs) == 1200, "Historical test coverage")
    pairs, repeat = defaultdict(dict), defaultdict(dict)
    session_ids, selected = set(), {z["id"]: z for z in rows}
    usage, counts = defaultdict(Counter), Counter()
    new_jobs, reuse = [], []
    for pos, r in fresh.items():
        j = r["job"]
        u, o = j["id"], j["order"]
        q = db[u]
        require(j["phase"] == "official" and j["variant"] == "full" and
                j["prompt_sha256"] == digest(f.prompt_for(q, o)), u)
        a = r.get("reply")
        if a is not None:
            require(a["model"] == "gpt-5.6-sol" and a["effort"] == "medium" and
                    a["prompt_sha256"] == j["prompt_sha256"], u)
            raw = "" if a.get("invalid") else a["raw"]
            tokens = a["usage"]["output_tokens"]
            score = strict_answer(q, o, raw)
            repeat[u][o] = score
        if selected[u]["v4"]:
            h = refs[u, o]
            require(all(old[u][k] == q[k] for k in ("problem", "prefix", "options", "gold"))
                    and f.prompt_for(old[u], o) == f.prompt_for(q, o)
                    and h["prompt_sha256"] == j["prompt_sha256"], u)
            event, raw, tokens, source = h, h["raw"], h["output_tokens"], "v4"
            reuse.append(pos)
            counts["unused_fresh"] += a is not None
        else:
            new_jobs.append(pos)
            if a is None:
                pending.append(pos)
                continue
            event, source = a, "v5"
        require(event["agent"] not in session_ids, "Session reused within mixed evaluation")
        session_ids.add(event["agent"])
        require(o not in pairs[u], "Duplicate order")
        pairs[u][o] = strict_answer(q, o, raw)
        # Usage counts describe cost only, never the correctness of a valid letter.
        usage[source].update(n=1, output=tokens, over_1024=int(tokens > 1024),
                             invalid=int(pairs[u][o]["restored"] is None))
    require((len(reuse), len(new_jobs)) == (876, 324), "Changed reuse scope")
    return pairs, repeat, dict(usage), sorted(pending), sorted(new_jobs), counts["unused_fresh"]


def incremental_changes(rows, groups, data, old, historical):
    """An arithmetic decomposition, not a causal estimate of intrinsic difficulty."""
    import random
    kept = [z for z in rows if z["v4"]]
    added = [z for z in rows if z["wave"]]
    removed = [z for z in old if not z["v5"]]
    def hits(part, scores):
        return sum(both(scores[z["id"]]) for z in part)
    require(all(historical[z["id"]] == data[z["id"]] for z in kept), "Selected duplicates differ")
    print("Label accounting, n/pass by v4, removed, retained before and after reclassification, added, final")
    for a in AXES:
        parts = [(old, historical, "origin_label"), (removed, historical, "origin_label"),
                 (kept, historical, "origin_label"), (kept, data, "primary"),
                 (added, data, "primary"), (rows, data, "primary")]
        cells = []
        for batch, results, field in parts:
            e = [z for z in batch if z[field] == a]
            cells.append((len(e), hits(e, results)))
        for k in (0, 1):
            require(cells[0][k]-cells[1][k] == cells[2][k] and
                    cells[3][k]+cells[4][k] == cells[5][k], a)
        print("Accounting", a, *cells)
    for s in ("heldout", "development"):
        subset = [z for z in added if z["split"] == s]
        print("Added", s, stats([data[r["id"]] for r in subset]),
              "mothers", len(partition(subset, cluster)))
        if s == "development":
            table = Counter()
            for z in subset:
                dev = groups["screen"+str(z["wave"]), "full", z["id"]]
                require(all(dev.get(o) for o in ORDERS), z["id"])
                table[both(dev), both(data[z["id"]])] += 1
            print("Screen vs lock for selected additions only", table)

    # Resample a union of canonical mothers rather than equating replacement slot numbers.
    counts = defaultdict(lambda: [0, 0, 0, 0])
    for edition, sample, results in [(0, old, historical), (2, rows, data)]:
        for z in sample:
            c = counts[cluster(z)]
            c[edition] += 1
            c[edition+1] += int(both(results[z["id"]]))
    rng = random.Random(SEED)
    vectors = [counts[k] for k in sorted(counts, key=repr)]
    diffs = []
    for _ in range(10000):
        u, a, v, b = map(sum, zip(*rng.choices(vectors, k=len(vectors))))
        diffs.append(100*(b/v-a/u))
    diffs.sort()
    point = 100*(hits(rows, data)/len(rows)-hits(old, historical)/len(old))
    print("Paired cluster difference, v5 incremental minus v4, pp", len(counts),
          "mothers", tuple(round(t, 3) for t in (point, diffs[249], diffs[9749])))


def incremental(rows, groups):
    spec = obj(D/"protocol.json").get("incremental")
    if not spec:
        return
    require(spec["lock"] == LOCK_HASH and spec["v4_sha256"] == digest(f.E4/"responses.jsonl"),
            "Incremental input changed")
    pairs, repeat, usage, jobs, new, unused = recovery(rows)
    require(new == spec["new_plan_nums"] and unused == spec["retained_repeat_sessions"], "Reuse changed")
    require(set(jobs) <= set(spec["missing_at_switch"]), "Unexpected new missing calls")
    print("Incremental Sol; 438 v4 pairs + 162 v5 pairs. Earlier fresh repeat sessions separate", unused)
    for source in ("v4", "v5"):
        print("Incremental usage", source, dict(usage[source]))
    print("Uncovered new order positions", len(jobs), jobs[:15])
    matched = [z for z in rows if z["v4"] and len(repeat[z["id"]]) == 2]
    repeat_delta = {z["id"]: int(both(repeat[z["id"]]))-int(both(pairs[z["id"]])) for z in matched}
    print("Paired repeats before policy change", len(matched),
          Counter((both(pairs[r["id"]]), both(repeat[r["id"]])) for r in matched))
    if matched:
        print("Matched fresh minus historical, clustered points", boot(matched, repeat_delta))
    historical = f.historical_scores()
    old = [z for z in obj(fs.LOCK)["items"] if z["v4"]]
    if jobs:
        print("INCOMPLETE incremental. Do not interpret as a full retest.")
        return
    result = stats(pairs.values())
    require(len(pairs) == 600 and result["pairs"] == 600, "Incomplete order coverage")
    if "result" in spec:
        declared = spec["result"]
        axes = {k: stats([pairs[z["id"]] for z in rows if z["primary"] == k]) for k in AXES}
        require(result == declared["stats"] and usage == declared["usage"] and axes == declared["counts"]
                and declared["threshold_met"] == (result["both"] <= 326)
                and not declared["fresh_full"] and
                declared["cancelled_positions"] == obj(D/"protocol.json")["paired"]["plans"]["v5-sol"]["pending"],
                "Declared incremental result does not match raw responses")
    print("Incremental Sol", result, "numerical comparison <=326", result["both"] <= 326,
          "NOT the original fresh-release gate")
    print("Breakdown", Counter((z["status"], both(pairs[z["id"]])) for z in rows))
    removed = [r for r in old if not r["v5"]]
    print("Removed v4", sum(both(historical[r["id"]]) for r in removed), "of", len(removed))
    print("Equal mothers", by_mother(rows, pairs))
    print("Overall clustered 95% CI", boot(rows, {u: int(both(v)) for u, v in pairs.items()}))
    for features in (("source", "width"), ("source", "primary"), ("primary", "width"),
                     ("source", "primary", "width")):
        print("Incremental standardized", features, standardized(rows, pairs, features))
    summary_lines(rows, pairs)
    flip(rows, pairs)
    incremental_changes(rows, groups, pairs, old, historical)
    return pairs


# Prospective prompt only. No interface-specific response handling or token cap.
NEXT_FORMAT = "brief-reason-json-v1"


def next_prompt(q, order):
    """Preserve the whole public question, history, and order. Never include the key."""
    from compare_sol import CONFIG
    src = f.prompt_for(q, order)
    head = CONFIG["instruction"]
    require(src.startswith(head) and head.endswith("Respond only with the chosen letter.\n\n"), q["id"])
    stem, sep, rest = src[len(head):].partition("\n\n")
    labels = "".join(q["options"])
    old = (f" Answer with one of: {labels}.", f" Answer with one letter from {labels}.")
    suffix = next((a for a in old if stem.endswith(a)), None)
    require(suffix is not None and sep, "Unsupported prior template")
    instruction = (
        head.removesuffix("Respond only with the chosen letter.\n\n")+
        'Return one JSON object with exactly two string fields, "reason" and "answer". '
        'In "reason", briefly state the decisive mathematical fact supporting your choice. '
        'In "answer", give one uppercase option letter from '+labels+
        ". Do not include a code fence or text outside the JSON object.\n\n")
    return instruction+stem.removesuffix(suffix)+sep+rest


def check_next_prompt(rows):
    """Rendering only. Response handling is deferred until the actual interface is specified."""
    db, prompt_ids = f.cards(), set()
    for r in rows:
        q = db[r["id"]]
        for order in ORDERS:
            p = next_prompt(q, order)
            old = f.prompt_for(q, order)
            require(p.split("\n\n", 2)[-1] == old.split("\n\n", 2)[-1] and p != old, q["id"])
            require(all(x in p.split("\n\n")[0] for x in ['"reason"', '"answer"', "briefly"]), q["id"])
            prompt_ids.add(digest(p))
    require(len(prompt_ids) == 2*len(rows), "Prospective prompts collide")
    print(NEXT_FORMAT, "distinct prompts", len(prompt_ids), "render-only check")


def check():
    require(digest(fs.LOCK) == LOCK_HASH, "Lock changed")
    votes = f.reviews()
    groups = f.paired_records()
    rows = fs.verify(votes, groups)
    return votes, groups, rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--design", action="store_true")
    parser.add_argument("--horizons", action="store_true")
    parser.add_argument("--check-next-prompt", action="store_true")
    args = parser.parse_args()
    votes, groups, rows = check()
    if args.check_next_prompt:
        check_next_prompt(rows)
    if args.horizons:
        horizons(rows)
    if args.design:
        design_table(rows)
        surface_audit(rows)
        anchor_stats(rows, votes, f.cards())
    controls(groups)
    acceptance(rows, groups)
    incremental(rows, groups)
