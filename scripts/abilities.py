# -*- coding: utf-8 -*-
"""Rebuild problem-disjoint annotation batches and audit the ability study offline."""

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
import random

import challenge
from audit_studies import require
from evaluate import ROOT, read
import refinement


LABELS = "RCBP"
SOURCES = ("AoPS", "HLE", "Lean", "Papers")
STUDY = ROOT / "outputs/abilities_v3.json"
FINGERPRINT = "3e8591e8cd152e8f82b4b3a0ade169e12e60f5f9337878e54e47232208479ccd"
# Hand-inspected pairs with fixed underlying states and a different quantity to recover
# from the same three summaries. Identified by the earlier edition-3 item number.
READOUT = {250, 267, 276, 283, 354, 356, 357, 359, 368, 377, 391, 398, 407,
           413, 421, 426, 438, 466, 519, 520, 526, 533, 536, 581, 583}
# The two later binary reviews agreed with every locked summary_task flag except
# these additional positives. Store their full decisions as deltas, leaving labels intact.
EXTRA_SUMMARY = {"type_u": {281, 292, 529, 537}, "type_v": {292, 529, 537}}


def digest(text):
    return sha256(text.encode("utf8")).hexdigest()


def batches(items):
    """Assign intact problems to six batches, respecting the exact source quotas."""
    batches = [[] for _ in range(6)]
    for source in SOURCES:
        groups = defaultdict(list)
        for q in items:
            if challenge.group(q) == source:
                groups[q["problem_id"]].append(q)
        room = [sum(map(len, groups.values())) // 6] * 6

        def priority(pid):
            return -len(groups[pid]), digest(f"MathTaste/axis26/{source}/{pid}")

        for pid in sorted(groups, key=priority):
            j = max(range(6), key=lambda k: (room[k], digest(f"{source}/{pid}/{k}")))
            batches[j].extend(groups[pid])
            room[j] -= len(groups[pid])
        require(not any(room), f"Bad source split for {source}")
    return batches


def blind_cards(batch, run):
    """Replay the three shuffled packets. The entire prefix is available on request."""
    def flat(x):
        if isinstance(x, (list, dict)):
            return json.dumps(x, ensure_ascii=False, separators=(",", ":"))
        return " ".join(str(x).split())

    def clip(x, n):
        return x if len(x) <= n else x[:n // 3] + " […] " + x[-(n - n // 3):]

    for q in sorted(batch, key=lambda q: digest(f"{run}/{q['id']}")):
        key = digest(f"blind/{run}/{q['id']}")[:6]
        opts = " ".join(k + ") " + flat(v) for k, v in q["options"].items())
        ev = q.get("preference_evidence") or q.get("evidence") or {}
        if isinstance(ev, dict):
            ev = ev.get("why_repair_works") or ev.get("independent_warrant") or ev
        if isinstance(ev, dict) and set(ev) == set(q["options"]):
            ev = " ".join(k + " " + clip(flat(x), 290) for k, x in ev.items())
        yield key, [flat(q["problem"]), flat(q["prefix"]), opts, q["gold"] + " " + clip(flat(ev), 800)]


def majority(votes):
    label, count = Counter(votes).most_common(1)[0]
    return label if count > 1 else None


def agreement(triples):
    """Each triple has three unordered rater pairs. Kappa uses pooled marginals."""
    n = len(triples)
    counts = Counter("".join(triples))
    conflicts = Counter("".join(sorted((a, b))) for s in triples
                        for a, b in combinations(s, 2) if a != b)
    observed = 1 - sum(conflicts.values()) / (3 * n)
    expected = sum((count / (3 * n)) ** 2 for count in counts.values())
    # A positive-positive pair includes two positive votes. Each vote occurs in two pairs.
    specific = {k: 1 - sum(b for a, b in conflicts.items() if k in a) / (2 * counts[k])
                for k in LABELS if counts[k]}
    return {
        "n": n, "unanimous": sum(len(set(x)) == 1 for x in triples),
        "three_way": sum(len(set(x)) == 3 for x in triples),
        "pairwise": observed, "fleiss_kappa": (observed - expected) / (1 - expected)
        if expected < 1 else None, "positive_agreement": specific,
        "disagreements": dict(sorted(conflicts.items())), "votes": dict(counts),
    }


def vote_string(row, version):
    return "".join(p for p, _, _ in row["votes"][version])


def shared_alternate(row, version):
    """Require the same optional alternative from two raters who back the primary."""
    choices = Counter(s for p, s, _ in row["votes"][version] if p == row["label"] and s != "-")
    return next((s for s, n in choices.items() if n >= 2), None)


def validate(study, items):
    require(study["fingerprint"] == challenge.fingerprint(items) == FINGERPRINT,
            "Annotation study needs the original edition 3 questions")
    rows = study["items"]
    require(len(rows) == len(items) == 600, "Incomplete study")
    require([t["id"] for t in rows] == [q["id"] for q in items], "Question order or identifiers changed")
    by_id = {q["id"]: n for n, b in enumerate(batches(items), 1) for q in b}
    versions, final = study["rounds"], study["final"]
    require(final == "c" and set(versions) == set("abc"), "Unexpected protocol")
    raters = []
    for version, spec in versions.items():
        expected = set("123456" if version == final else "1")
        require(spec["rubric"] and set(spec["panels"]) == expected, "Missing instructions or panels")
        for names in spec["panels"].values():
            require(len(names) == 3, "Invalid panel")
            raters.extend(names)
    require(len(set(raters)) == len(raters), "Panel member reused")
    for t in rows:
        uid = t["id"]
        require(t["fold"] == by_id[uid] and t["label"] in list(LABELS), "Bad label or fold " + uid)
        require(isinstance(t.get("summary_task"), bool) if t["label"] == "R"
                else "summary_task" not in t, "Invalid summary-task marker " + uid)
        expected = {v for v in versions if str(t["fold"]) in versions[v]["panels"]}
        require(set(t["votes"]) == expected and final in expected, "Incomplete votes " + uid)
        for votes in t["votes"].values():
            require(len(votes) == 3, "Missing rater " + uid)
            for label, secondary, why in votes:
                require(label in list(LABELS) and secondary in list(LABELS + "-")
                        and label != secondary and len(why.strip()) >= 3, "Invalid annotation " + uid)
        result = majority(vote_string(t, final))
        if result:
            require(t["label"] == result and "adjudication" not in t, "Majority not applied " + uid)
        else:
            require(t["label"] in vote_string(t, final) and t.get("adjudication"), "Unresolved " + uid)
    return rows


def report_reliability(study, rows):
    for version in study["rounds"]:
        sample = [t for t in rows if version in t["votes"]]
        for name, part in (("pilot", [t for t in sample if t["fold"] == 1]),
                           ("held_out", [t for t in sample if t["fold"] != 1]),
                           ("all", sample)):
            if part and (name != "all" or len(sample) > 100):
                triples = [vote_string(t, version) for t in part]
                dist = Counter(majority(triple) or "?" for triple in triples)
                print(version, name, "majority", dict(dist), agreement(triples))
    final = study["final"]
    for number in range(1, 7):
        triples = [vote_string(t, final) for t in rows if t["fold"] == number]
        stats = agreement(triples)
        print("fold", number, "unanimous", stats["unanimous"], "kappa", stats["fleiss_kappa"])
    print("shared alternatives", Counter((t["label"], shared_alternate(t, final)) for t in rows))
    for a, b in combinations(study["rounds"], 2):
        changes = Counter((majority(vote_string(t, a)), majority(vote_string(t, b))) for t in rows
                          if a in t["votes"] and b in t["votes"])
        print("transitions", a, b, dict(changes))
    for label in LABELS:
        subset = [t for t in rows if t["label"] == label]
        print(label, len(subset), "unanimous", sum(len(set(vote_string(t, final))) == 1 for t in subset),
              "shared alternative", sum(shared_alternate(t, final) is not None for t in subset))


def coverage(items, rows, final):
    """Show the joint mix and whether reliability depends on the way cards are displayed."""
    for src in SOURCES:
        part = [t for q, t in zip(items, rows) if challenge.group(q) == src]
        print(src, "labels", dict(Counter(t["label"] for t in part)),
              agreement([vote_string(t, final) for t in part]))
    for abbreviated in (False, True):
        triples = [vote_string(t, final) for q, t in zip(items, rows)
                   if (len(" ".join(q["prefix"].split())) > 1300) == abbreviated]
        print("Abbreviated prefix" if abbreviated else "Full prefix", agreement(triples))
    by_problem = {q["id"]: q["problem_id"] for q in items}
    for k in LABELS:
        print(k, "distinct problems", len({by_problem[t["id"]] for t in rows if t["label"] == k}))
    print("Summary tasks within R by source", Counter(challenge.group(q) for q, t in zip(items, rows)
                                                       if t.get("summary_task")))
    print("Adjudicated numbers", [i for i, t in enumerate(rows, 1) if "adjudication" in t])


def summary_reviews(rows, cell):
    population = {i for i, t in enumerate(rows) if t["label"] == "R"}
    locked = {i for i in population if rows[i]["summary_task"]}
    positives = []
    for name, added in EXTRA_SUMMARY.items():
        extra = {n - 1 for n in added}
        require(extra <= population - locked, "Invalid binary review")
        current = locked | extra
        positives.append(current)
        print(name, "summary", cell(current), "other R", cell(population - current))
    u, v = positives
    n = len(population)
    same = n - len(u ^ v)
    expected = (len(u) * len(v) + (n - len(u)) * (n - len(v))) / n ** 2
    print("Binary reviewers", same, "/", n, "Cohen kappa", (same / n - expected) / (1 - expected))


def profile(q, response):
    require(len(response) == 2 and set(response) <= q["options"].keys(), "Invalid answer pair")
    hits = response.count(q["gold"])
    return (int(hits == 2), hits, int(response[0] == response[1]), int(hits == 1))


def pair_type(pair, answers):
    """Compare actual mathematical actions, since the letters may be different."""
    picks = [[q["options"][x] for x in answers[q["id"]]] for q in pair]
    stable = [a == b for a, b in picks]
    if not all(stable):
        return "one_unstable" if any(stable) else "both_unstable"
    correct = [row[0] == q["options"][q["gold"]] for row, q in zip(picks, pair)]
    if picks[0][0] == picks[1][0]:
        return "fixed_one" if any(correct) else "fixed_neither"
    return "switch_correct" if all(correct) else "switch_error"


def pair_report(items, rows, answers, details=False):
    lookup = {q["id"]: (i, t["label"]) for i, (q, t) in enumerate(zip(items, rows), 1)}
    table = defaultdict(Counter)
    paired = Counter()
    edits = Counter()
    per_condition = defaultdict(Counter)
    for source, pair in challenge.condition_pairs(items):
        (i, a), (j, b) = [lookup[q["id"]] for q in pair]
        key = a if a == b else "mixed"
        result = pair_type(pair, answers)
        subset = "readout" if i in READOUT else "other_edits"
        for group in ("all", source, key, subset):
            table[group][result] += 1
        for question in pair:
            both, single, same, _ = profile(question, answers[question["id"]])
            per_condition[subset].update(n=1, both=both, single=single, stable_wrong=same - both)
        q, r = pair
        edits["stem" if q["prefix"] == r["prefix"] else
              "prefix" if q["problem"] == r["problem"] else "both"] += 1
        edits["same_letter"] += q["gold"] == r["gold"]
        edits["permuted"] += q["options"] != r["options"]
        paired[sum(answers[q["id"]] == q["gold"] * 2 for q in pair)] += 1
        if details:
            print(f"pair {i}/{j} {source} {a}/{b} {result} {subset}",
                  [(z["gold"], answers[z["id"]]) for z in pair])
    print("Changes", dict(edits), "dual hits among the two conditions", dict(paired))
    require(sum(table["all"].values()) == 48, "Condition pairs changed")
    require(sum(table["readout"].values()) == len(READOUT) == 25, "Missing readout pairs")
    for key, counts in table.items():
        print("pairs", key, sum(counts.values()), dict(counts))
    for key, counts in per_condition.items():
        n, k = counts["n"], counts["both"]
        print(key, "per condition", dict(counts),
              "expected joint passes under uniform placement of k hits", k * (k - 1) / (2 * (n - 1)))


def performance(items, rows, answers, final):
    require(set(answers) == {q["id"] for q in items}, "Different retest item set")
    profiles = [profile(q, answers[q["id"]]) for q in items]
    strata = [challenge.group(q) for q in items]
    paired_ids = {q["id"] for _, pair in challenge.condition_pairs(items) for q in pair}
    old_ids = {q["id"] for q in read(challenge.OFFICIAL)}

    def cell(indices):
        if not indices:
            return "0/0"
        return f"{sum(profiles[i][0] for i in indices)}/{len(indices)}"

    for flag in (True, False):
        ids = [i for i, t in enumerate(rows) if t.get("summary_task") is flag]
        print("R, summary task" if flag else "R, other", cell(ids),
              "3-choice", cell([i for i in ids if len(items[i]["options"]) == 3]),
              "by source", {s: cell([i for i in ids if strata[i] == s]) for s in SOURCES})
        print("  individual hits", sum(profiles[i][1] for i in ids),
              "stable wrong", sum(profiles[i][2] - profiles[i][0] for i in ids),
              "unanimous", cell([i for i in ids if len(set(vote_string(rows[i], final))) == 1]))
        print("  retained", cell([i for i in ids if items[i]["id"] in old_ids]),
              "added", cell([i for i in ids if items[i]["id"] not in old_ids]),
              "outside pairs", cell([i for i in ids if items[i]["id"] not in paired_ids]))
    print("All other tasks", cell([i for i, t in enumerate(rows) if not t.get("summary_task")]))
    summary_reviews(rows, cell)
    for axis in ["all", *LABELS]:
        ids = [i for i, t in enumerate(rows) if axis == "all" or t["label"] == axis]
        stable = [i for i in ids if len(set(vote_string(rows[i], final))) == 1]
        core = [i for i in stable if shared_alternate(rows[i], final) is None]
        problems = defaultdict(list)
        for i in ids:
            problems[items[i]["problem_id"]].append(profiles[i][0])
        macro = sum(sum(hits) / len(hits) for hits in problems.values()) / len(problems)
        print(axis, "both/total", cell(ids), "individual_hits, same_action, one_hit",
              [sum(profiles[i][j] for i in ids) for j in (1, 2, 3)],
              "by source", {s: cell([i for i in ids if strata[i] == s]) for s in SOURCES})
        print("  problem macro", round(macro, 5), "unanimous", cell(stable), "core", cell(core),
              "3-choice", cell([i for i in ids if len(items[i]["options"]) == 3]),
              "held out", cell([i for i in ids if rows[i]["fold"] > 1]))
        print("  outside pairs", cell([i for i in ids if items[i]["id"] not in paired_ids]),
              "stable wrong", sum(profiles[i][2] - profiles[i][0] for i in ids))
        if axis != "all":
            # Extremes for each label separately if split decisions take any observed primary.
            possible = [i for i, t in enumerate(rows) if axis in vote_string(t, final) and i not in stable]
            bounds = [cell(stable + [i for i in possible if profiles[i][0] == hit]) for hit in (0, 1)]
            print("  split-vote bounds", bounds, "rater x/y/z",
                  [cell([i for i, t in enumerate(rows) if vote_string(t, final)[j] == axis])
                   for j in range(3)])


def resample(items, rows, answers, repeats=5000):
    """Sample problems within sources. Recompute the source x arity reference in each draw."""
    clusters = {s: defaultdict(list) for s in SOURCES}
    for q, t in zip(items, rows):
        src = challenge.group(q)
        ok = int(answers[q["id"]] == q["gold"] * 2)
        clusters[src][q["problem_id"]].append((t["label"], len(q["options"]), ok))
    groups = [list(g.values()) for g in clusters.values()]

    def estimates(samples):
        count = Counter()
        wins = Counter()
        expected = Counter()
        for group in samples:
            size = Counter()
            hits = Counter()
            mix = Counter()
            for problem in group:
                for axis, width, ok in problem:
                    count[axis] += 1
                    wins[axis] += ok
                    size[width] += 1
                    hits[width] += ok
                    mix[axis, width] += 1
            for (axis, width), n in mix.items():
                expected[axis] += n * hits[width] / size[width]
        return {axis: (wins[axis] / count[axis], (wins[axis] - expected[axis]) / count[axis])
                for axis in LABELS if count[axis]}

    point = estimates(groups)
    rng = random.Random(260126)
    draws = [estimates([rng.choices(g, k=len(g)) for g in groups]) for _ in range(repeats)]
    for axis in LABELS:
        for j, name in enumerate(("raw", "minus_source_width_mix")):
            values = sorted(d[axis][j] for d in draws if axis in d)
            lo, hi = [values[int(p * (len(values) - 1))] for p in (.025, .975)]
            print(axis, name, f"{point[axis][j]:.5f} [{lo:.5f}, {hi:.5f}]", len(values))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labels-only", action="store_true", help="Do not join historical Sol responses")
    parser.add_argument("--packet", help="Replay one anonymized packet, e.g. a1x, without other votes")
    parser.add_argument("--full-prefix", action="store_true", help="Print the entire prefix in the packet")
    parser.add_argument("--details", action="store_true", help="List individual condition pairs")
    parser.add_argument("--edition", type=int, choices=[3,4], default=4,
                        help="Use 3 to replay the original taxonomy study")
    args = parser.parse_args()
    if args.packet and args.packet.startswith(("d","s","f")):
        import balance
        return balance.verify(verbose=False, packet=args.packet, full_prefix=args.full_prefix)
    if args.edition == 4 and not args.packet:
        import balance
        return balance.report(args.labels_only, args.details, bootstrap=True)
    items = read(refinement.OFFICIAL)
    study = json.loads(STUDY.read_bytes())
    rows = validate(study, items)
    if args.packet:
        name = args.packet
        require(len(name) == 3 and name[0] in study["rounds"] and name[2] in "xyz"
                and name[1] in study["rounds"][name[0]]["panels"], "Invalid packet name")
        print(study["rounds"][name[0]]["rubric"])
        cards = blind_cards(batches(items)[int(name[1]) - 1], name)
        for key, (problem, prefix, options, evidence) in cards:
            if not args.full_prefix and len(prefix) > 1300:
                prefix = prefix[:300] + " [...] " + prefix[-1000:]
            print(key, problem, "\nState:", prefix, "\nChoices:", options, "\nEvidence:", evidence, "\n")
        return
    report_reliability(study, rows)
    coverage(items, rows, study["final"])
    if args.labels_only:
        return
    _, phases = refinement.verify(verbose=False)
    answers = phases["independent"]
    performance(items, rows, answers, study["final"])
    resample(items, rows, answers)
    pair_report(items, rows, answers, args.details)
    repeated = phases["replication"]
    require(set(repeated) == {q["id"] for q in items if challenge.group(q) == "HLE"},
            "Unexpected HLE replication")
    gold = {q["id"]: q["gold"] for q in items}
    for axis in LABELS:
        ids = [t["id"] for t in rows if t["id"] in repeated and t["label"] == axis]
        print("Separate HLE replication", axis, sum(repeated[k] == gold[k] * 2 for k in ids), "/", len(ids))
    for direction in (1, -1):
        diff = sum(a != b for k in repeated for a, b in zip(answers[k], repeated[k][::direction]))
        print("HLE across runs", "same order" if direction == 1 else "cross-order", diff, "/", 2 * len(repeated))


if __name__ == "__main__":
    main()
