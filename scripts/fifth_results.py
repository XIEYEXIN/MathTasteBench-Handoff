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


def check():
    require(digest(fs.LOCK) == LOCK_HASH, "Lock changed")
    votes = f.reviews()
    groups = f.paired_records()
    rows = fs.verify(votes, groups)
    return votes, groups, rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--design", action="store_true")
    args = parser.parse_args()
    votes, groups, rows = check()
    if args.design:
        design_table(rows)
        anchor_stats(rows, votes, f.cards())
    controls(groups)
    acceptance(rows, groups)
