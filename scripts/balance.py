"""Audit the balanced fourth edition, including the discarded decisions and all three votes."""

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import json

import abilities
from audit_studies import require
from blind_batch import digest
import challenge
from evaluate import ROOT, read
import refinement
import seed


DIR = ROOT / "outputs/evaluations/balanced_600"
PLAN = DIR / "protocol.json"
LOG = DIR / "responses.jsonl"
ANN = DIR / "annotations.json"
EXTRAS = ROOT / "outputs/extras/balance/questions.jsonl"
ADDED = ROOT / "outputs/official/balance/questions.jsonl"
OFFICIAL = ROOT / "outputs/official.json"
STUDY = ROOT / "outputs/abilities.json"
AXES = abilities.LABELS


def timestr(s):
    t = datetime.fromisoformat(s)
    require(t.utcoffset() == timedelta(), "Expected UTC time")
    return t


def packets(panel, pool, suffix):
    items = [pool[k] for k in panel["votes"]]
    return dict(abilities.blind_cards(items, panel["name"] + suffix))


def check_votes(ann, base, old, new, groups, verbose):
    """Controls are repeated measurements. They never replace earlier votes."""
    prior = {row["id"]: row for row in base["items"]}
    pool = {**old, **new}
    rubric = base["rounds"]["c"]["rubric"]
    require(
        digest(abilities.STUDY) == ann["prior_labels_sha256"]
        and abilities.digest(rubric) == ann["rubric_sha256"],
        "Changed protocol or baseline votes",
    )
    old_origins = {(challenge.group(q), q["problem_id"]) for q in old.values()}
    require(
        all((challenge.group(q), q["problem_id"]) not in old_origins for q in new.values()),
        "New source overlaps a third-edition source",
    )
    reviews = ann["reviews"]
    require(reviews.keys() == new.keys(), "Review coverage")
    for uid, review in reviews.items():
        key = abilities.digest(review["reviewer"].removeprefix("review_") + "/" + uid)[:6]
        require(
            review["key"] == key
            and review["blind"] in ("A", "B", "C", "?")
            and review["decision"] in ("ok", "fix")
            and review["note"].strip()
            and (review["decision"] == "ok" or review.get("repairs")),
            "Missing audit " + uid,
        )
        for field, before, after in review.get("repairs", []):
            require(before != after and after in new[uid][field], "Invalid repair " + uid)
    annotators = set()
    candidates = {}
    controls = {}
    for panel in ann["panels"]:
        name = panel["name"]
        require(
            panel["raters"] == [f"label_{name}{x}" for x in "xyz"]
            and not annotators.intersection(panel["raters"]),
            "Duplicate rater",
        )
        annotators.update(panel["raters"])
        origins = [(challenge.group(pool[k]), pool[k]["problem_id"]) for k in panel["votes"]]
        require(len(origins) == len(set(origins)), "Related conditions in the same panel")
        calibration = Counter(
            (challenge.group(old[k]), prior[k]["label"]) for k in panel["votes"] if k in old
        )
        require(
            calibration == Counter({(s, a): 1 for s in challenge.SOURCES for a in AXES}),
            "Changed calibration sample",
        )
        ids = [uid for block in panel["batches"] for uid in groups[block]]
        require(ids == [k for k in panel["votes"] if k in new], "Packet and screening cohort differ")
        for j, suffix in enumerate("xyz"):
            cards = packets(panel, pool, suffix)
            content = json.dumps(cards, ensure_ascii=False, separators=(",", ":"))
            require(
                len(cards) == len(panel["votes"])
                and abilities.digest(content) == panel["packet_sha256"][j],
                "Changed inputs " + name,
            )
        for uid, votes in panel["votes"].items():
            target = candidates if uid in new else controls
            require(len(votes) == 3 and uid not in target, "Invalid vote count " + uid)
            for a, b, text in votes:
                require(
                    a in list(AXES) and b in list(AXES + "-") and b != a and len(text.strip()) >= 3,
                    "Invalid vote " + uid,
                )
            letters = "".join(a for a, _, _ in votes)
            target[uid] = {
                "id": uid,
                "panel": name,
                "label": abilities.majority(letters),
                "primary": letters,
            }
    require(candidates.keys() == new.keys(), "Unlabeled candidate")
    require(
        len({(challenge.group(old[k]), old[k]["problem_id"]) for k in controls}) == len(controls),
        "Repeated calibration source",
    )
    require(all(v["label"] in list(AXES) for v in candidates.values()), "No majority")
    if verbose:
        for title, group in (("Candidates", candidates), ("Blind controls", controls)):
            reliability = abilities.agreement([x["primary"] for x in group.values()])
            print(title, Counter(x["label"] for x in group.values()), reliability)
        print(
            "Old majorities reproduced:",
            sum(prior[k]["label"] == t["label"] for k, t in controls.items()),
            "/",
            len(controls),
        )
    return candidates


def check_trials(plan, pool, old, new, verbose):
    """Require a different session for every item in each order and for every phase."""
    log = read(LOG)
    require(
        (not log and "responses_sha256" not in plan) or digest(LOG) == plan["responses_sha256"],
        "Unexpected response file",
    )
    by_block = defaultdict(list)
    for r in log:
        by_block[r["block"]].append(r)
    phases = {k: {} for k in ("screen", "confirm", "independent")}
    groups = {}
    planned = defaultdict(list)
    agents = {
        r["agent"]
        for f in (challenge.v1.STUDY / "responses.jsonl", challenge.LOG, refinement.LOG)
        for r in read(f)
    }
    for block in plan["blocks"]:
        name, phase, ids = block["name"], block["phase"], block["ids"]
        batch = {k: pool[k] for k in ids}
        require(
            name not in groups
            and len(batch) == len(ids) == block["count"]
            and challenge.fingerprint(batch.values()) == block["sha256"],
            "Changed block " + name,
        )
        if phase == "independent":
            require(timestr(block["frozen_utc"]) >= timestr(plan["selected_utc"]), "Early retest")
        else:
            require(batch.keys() <= new.keys(), "Old question in screen")
        groups[name] = ids
        planned[phase].extend(ids)
        rows = by_block.pop(name, [])
        require(block["complete"] == bool(rows), "Unexpected partial upload")
        if not rows:
            require(plan["status"] == "screening" or phase == "independent", "Missing screen " + name)
            continue
        for r in rows:
            t = timestr(r["started_utc"])
            require(
                r["phase"] == phase and t >= timestr(block["frozen_utc"]) and r["seconds"] >= 0,
                "Invalid time or phase " + name,
            )
            if phase != "independent" and "selected_utc" in plan:
                require(
                    t + timedelta(seconds=r["seconds"])
                    <= timestr(plan["selected_utc"]) + timedelta(seconds=1),
                    "Screen leaked across lock " + name,
                )
        scores = challenge.pairs(batch, rows, agents, plan)
        require(not scores.keys() & phases[phase].keys(), "Repeated decision " + name)
        phases[phase].update(scores)
    require(
        not by_block and all(Counter(planned[k]) == Counter(new.keys()) for k in ("screen", "confirm")),
        "Missing, duplicate or unknown paired runs",
    )
    for retry in plan["technical_retries"]:
        require(
            retry["id"] in groups[retry["block"]] and retry["order"] in challenge.v1.ORDERS,
            "Unidentified technical retry",
        )
    if verbose:
        for phase in phases:
            if phase == "independent" and plan["status"] != "complete":
                continue
            scores = phases[phase]
            if scores:
                challenge.show(phase, {k: pool[k] for k in scores}, scores)
    return phases, groups


def summary_packet(entry, pool, code):
    items = [pool[k] for k in entry["votes"]]
    return {k: v[:3] for k, v in abilities.blind_cards(items, code)}


def review_pairs(entry, pool, name):
    """Validate two independently shuffled anonymous packets and their binary judgments."""
    votes = entry["votes"]
    for i, code in enumerate([name + "a", name + "b"]):
        cards = summary_packet(entry, pool, code)
        content = json.dumps(cards, ensure_ascii=False, separators=(",", ":"))
        require(
            len(cards) == len(votes) and abilities.digest(content) == entry["packet_sha256"][i],
            "Changed packet " + code,
        )
    pairs = {}
    for k, answers in votes.items():
        require(
            len(answers) == 2 and all(a in ("Y", "N") and len(r.strip()) >= 4 for a, r in answers),
            "Invalid binary vote " + k,
        )
        pairs[k] = "".join(a for a, _ in answers)
    return pairs


def show_binary(name, pairs):
    n = len(pairs)
    groups = Counter(pairs.values())
    observed = (groups["YY"] + groups["NN"]) / n
    p, q = [sum(a[i] == "Y" for a in pairs.values()) / n for i in (0, 1)]
    chance = p * q + (1 - p) * (1 - q)
    print(
        name,
        dict(groups),
        "observed",
        observed,
        "Cohen kappa",
        (observed - chance) / (1 - chance) if chance < 1 else None,
    )


def grouped_reviews(entry, pool, prefix, role):
    flags = {}
    for i, p in enumerate(entry["panels"], 1):
        name = f"{prefix}{i}"
        require(
            p["name"] == name
            and p["raters"] == [f"{role}_{name}{x}" for x in "ab"]
            and flags.keys().isdisjoint(p["votes"]),
            "Repeated review",
        )
        require(
            len({(challenge.group(pool[k]), pool[k]["problem_id"]) for k in p["votes"]}) == len(p["votes"]),
            "Related conditions seen together",
        )
        flags.update(review_pairs(p, pool, name))
    return flags


def summary_flags(entry):
    """Combine new candidates, prior controls and the remaining archived R items exactly once."""
    panels = [entry, entry["additional"], *entry["baseline"]["panels"]]
    return {k: "".join(v[0] for v in votes) for panel in panels for k, votes in panel["votes"].items()}


def check_summary(entry, pool, labels, base, verbose):
    latest = {k: v for k, v in labels.items() if v["panel"] == "d5"}
    other = {k: v for k, v in labels.items() if k not in latest}
    excluded = check_summary_panel(entry, pool, other, base, verbose, "s4", 3)
    require(bool(latest) == bool(entry.get("additional")), "Missing or extra summary panel")
    if latest:
        review = entry["additional"]
        require(
            review["rubric"] == entry["rubric"] and entry["votes"].keys().isdisjoint(review["votes"]),
            "Repeated summary card or new rubric",
        )
        excluded.update(check_summary_panel(review, pool, latest, base, verbose, "s5", 1))
    if "baseline" in entry:
        prior_r = {r["id"]: r["summary_task"] for r in base["items"] if r["label"] == "R"}
        covered = set(entry["votes"]) | set(entry["additional"]["votes"])
        remaining = grouped_reviews(entry["baseline"], pool, "s", "summary")
        require(remaining.keys() == prior_r.keys() - covered, "Missing old structure review")
        flags = summary_flags(entry)
        require(
            set(flags) == set(prior_r) | {k for k, t in labels.items() if t["label"] == "R"},
            "Unexpected structure review",
        )
        if verbose:
            show_binary("All prior R", {k: flags[k] for k in prior_r})
            print(
                "Prior R by old tag and new votes", Counter((val, flags[k]) for k, val in prior_r.items())
            )
    return excluded


def check_summary_panel(entry, pool, labels, base, verbose, name, per_group):
    prior = {r["id"]: r for r in base["items"]}
    votes = entry["votes"]
    population = {k for k, v in labels.items() if v["label"] == "R"}
    controls = set(votes) - population
    require(
        entry["rubric"]
        and entry["raters"] == ["summary_" + name + x for x in "ab"]
        and population <= votes.keys()
        and controls <= prior.keys(),
        "Missing summary reviews",
    )
    expected = Counter({(s, t): per_group for s in challenge.SOURCES for t in (True, False)})
    require(
        Counter((challenge.group(pool[k]), prior[k].get("summary_task")) for k in controls) == expected,
        "Changed summary controls",
    )
    pairs = review_pairs(entry, pool, name)
    if verbose:
        show_binary("Summary reviews", pairs)
        print(
            "New R",
            Counter(pairs[k] for k in population),
            "control labels reproduced",
            [sum((pairs[k][i] == "Y") == prior[k]["summary_task"] for k in controls) for i in (0, 1)],
            "/",
            len(controls),
        )
    return {k: "Summary vote " + pairs[k] for k in sorted(population) if pairs[k] != "NN"}


def feedback_flags(entry, pool, labels, base, verbose):
    """Binary route diagnostic only. This is never an allocation variable."""
    prior = {r["id"]: r for r in base["items"]}
    population = {k for k, v in {**prior, **labels}.items() if v["label"] == "P"}
    flags = grouped_reviews(entry, pool, "f", "feedback")
    require(flags.keys() == population and entry["rubric"], "Missing route review")
    if verbose:
        show_binary("Feedback reviews", flags)
    return flags


def check_external_sources(items, root):
    """Optional checks on a separate trajectory and paper cache, never on model inputs."""
    import gzip
    from pathlib import Path
    from lean_detour_source import render

    root = Path(root)
    attempts = {}
    for code, name in zip("phmir", ("putnam", "fate_h", "fate_m", "minif2f", "proofnet")):
        path = root / (name + ".jsonl")
        if path.exists():
            for r in read(path):
                attempts[r["selected_attempt"]] = root / (code + str(r["dataset_index"]))
    papers = defaultdict(list)
    for path in root.rglob("*.pdf"):
        papers[path.stem.split("v")[0]].append(path)
    checked = Counter()
    for q in items:
        uid, ref = q["id"], q["source_record"]
        if challenge.group(q) == "Papers":
            paths = papers[ref["arxiv"].split("v")[0]]
            require(any(digest(p) == ref["pdf_sha256"] for p in paths), "Missing or changed PDF " + uid)
        elif challenge.group(q) == "Lean":
            if q["source"] == "goedel":
                key = {"iter2": "g", "iter1": "t"}[ref["config"]] + str(ref["row"])
                row = json.loads(gzip.decompress((root / "gs" / (key + ".gz")).read_bytes()))
                require(
                    row["segments"] == 1
                    and row["segment"] == 0
                    and row["key"] == q["problem_id"]
                    and all(ref[k] == row[k] for k in ("task_id", "run", "copy", "group_id")),
                    "Wrong Goedel trajectory " + uid,
                )
                messages = row["messages"]
            else:
                path = attempts.get(ref["path"], root / ref["path"])
                for name, expected in ref["sha256"].items():
                    require(digest(path / name) == expected, "Changed attempt " + uid)
                meta = json.loads((path / "metadata.json").read_bytes())
                require(meta["verdict"] == "PASS" and meta["compile_ok"], "Unverified attempt " + uid)
                messages = read(path / "vibe_stream.jsonl")
            text = render(messages)
            a = q["anchor"]
            require(
                abilities.digest(text) == ref["trajectory_sha256"]
                and abilities.digest(text[: a["end"]]) == ref["prefix_sha256"]
                and text[a["start"] : a["end"]] == a["quote"],
                "Changed Lean anchor " + uid,
            )
            for z in ref.get("related_steps", []):
                require(text[z["start"] : z["end"]] == z["quote"], "Changed related step " + uid)
        else:
            continue
        checked[q["source"]] += 1
    print("Verified against external source files", dict(checked))


def historical_pairs(old):
    """Align two earlier pairs. The latest one is always the third-edition retest."""
    result = {}
    used = set()
    for phase, file, which in (
        ("independent", challenge.LOG, 0),
        ("confirm", refinement.LOG, 0),
        ("independent", refinement.LOG, 1),
    ):
        raw = [r for r in read(file) if r["phase"] == phase and r["id"] in old]
        items = {r["id"]: old[r["id"]] for r in raw}
        a = challenge.pairs(items, raw, used, {"model": "gpt-5.6-sol", "effort": "medium"})
        for uid, pair in a.items():
            require((uid, which) not in result, "Repeated historical answer")
            result[uid, which] = pair
    return {k: (result[k, 0], result[k, 1]) for k in old}


def allocation_rules():
    return {
        "old_summary_count": 36,
        "summary_pairs_retained": 15,
        "route_pairs_added": 11,
        "minimum_summaries": {"AoPS": 2, "HLE": 4, "Lean": 12, "Papers": 6},
        "source_letter_slack": 1,
        "axis_letter_slack": 2,
        "total_letter_slack": 1,
        "minimum_per_cell": 15,
        "keep_subsources": True,
        "long_route_threshold": 1000,
        "minimum_new_long_routes": 16,
        "minimum_new_long_by_source": {"AoPS": 4, "HLE": 4, "Lean": 2, "Papers": 2},
        "exclude": {},
    }


def frozen_inputs(old, base, labels, phases):
    axes = {r["id"]: r["label"] for r in base["items"]}
    axes.update({k: r["label"] for k, r in labels.items()})
    summary = {r["id"] for r in base["items"] if r.get("summary_task")}
    trials = historical_pairs(old)
    trials.update({k: (phases["screen"][k], phases["confirm"][k]) for k in labels})
    return axes, summary, trials


def decide(old, new, base, labels, phases, rules):
    """Select in one constrained optimization. No edition-four retest is an input.

    Checking a locked release only needs the standard library. Exact reselection
    optionally uses scipy.optimize.milp, with a fixed problem order and integer costs.
    """
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import coo_matrix
    import numpy as np

    axes, summary, trials = frozen_inputs(old, base, labels, phases)
    q = {**old, **new}
    keys = sorted(q)
    idx = {k: i for i, k in enumerate(keys)}
    prior_pairs = [tuple(z["id"] for z in p) for _, p in challenge.condition_pairs(old.values())]
    protected = {k for p in prior_pairs if not set(p) <= summary for k in p}
    protected.update(
        k
        for k, item in old.items()
        if (axes[k] in "RP" and k not in summary)
        or len(item["options"]) == 2
        or len(item["prefix"]) > 10000
        or item.get("method")
        in ("trajectory_detour_manual_third", "paper_obstruction", "revision_pair_manual_third")
    )
    protected.update(list(old)[i - 1] for i in (33, 192, 356, 429, 505))
    allowed = {
        k
        for k in new
        if axes[k] in ("R", "P") and k not in rules["exclude"] and "?" not in "".join(trials[k])
    }
    require(rules["exclude"].keys() <= new.keys(), "Unknown exclusion")
    split = {k for k, t in labels.items() if len(set(t["primary"])) > 1}

    def penalty(k):
        # Equal priority for all old summaries. Their prior accuracy is not used.
        score = 0
        if k not in summary:
            g = q[k]["gold"]
            for v in trials[k]:
                score += 12 * int(v == g * 2) + 4 * v.count(g)
                score -= int(v[0] == v[1] and v[0] != g and v[0] in "ABC")
            score += 14 * int(k in split)
            score -= 6 * int(
                k in old
                and q[k].get("method")
                in (
                    "trajectory_state_constructed",
                    "trajectory_manual_rivals",
                    "revision_manual_rivals",
                    "prim_manual_rivals",
                )
            )
        tie = int(abilities.digest("mtb4/allocation/" + k)[:9], 16) % 1000003
        return 1000000000 * score + tie

    costs = [penalty(k) for k in keys]
    low = [int(k in protected) for k in keys]
    high = [int(k in old or k in allowed) for k in keys]
    ri, ci, vs, limits = [], [], [], []

    def add(terms, lo, hi=None):
        for col, value in terms:
            ri.append(len(limits))
            ci.append(col)
            vs.append(value)
        limits.append((lo, lo if hi is None else hi))

    def total(subset, lo, hi=None):
        add(((idx[k], 1) for k in sorted(subset)), lo, hi)

    def soft_target(subset, target, weight):
        # Integer auxiliary variables count absolute departure from ideal source coverage.
        j = len(costs)
        costs.extend([weight * 1000000000] * 2)
        low.extend([0, 0])
        high.extend([600, 600])
        add([(idx[k], 1) for k in subset] + [(j, 1), (j + 1, -1)], target)

    def letters(subset, n, slack):
        for letter in "ABC":
            total(
                [k for k in subset if len(q[k]["options"]) == 3 and q[k]["gold"] == letter],
                n // 3 - slack,
                (n + 2) // 3 + slack,
            )

    long_routes = [
        k
        for k in sorted(allowed)
        if axes[k] == "P" and len(q[k]["prefix"]) >= rules["long_route_threshold"]
    ]
    total(long_routes, rules["minimum_new_long_routes"], len(long_routes))
    for src, minimum in rules["minimum_new_long_by_source"].items():
        total([k for k in long_routes if challenge.group(q[k]) == src], minimum, len(long_routes))
    total(summary, rules["old_summary_count"])
    total([k for p in prior_pairs for k in p if k in summary], 2 * rules["summary_pairs_retained"])
    for a, b in prior_pairs:
        add([(idx[a], 1), (idx[b], -1)], 0)
    for axis in AXES:
        ids = [k for k in keys if axes[k] == axis]
        total(ids, 150)
        letters(ids, 150 - sum(len(q[k]["options"]) == 2 for k in ids), rules["axis_letter_slack"])
    for src, n in Counter(map(challenge.group, old.values())).items():
        ids = [k for k in keys if challenge.group(q[k]) == src]
        total(ids, n)
        total(summary.intersection(ids), rules["minimum_summaries"][src], n)
        for axis in AXES:
            cell = [k for k in ids if axes[k] == axis]
            total(cell, rules["minimum_per_cell"], n)
            soft_target(cell, n // 4, 4)
        letters(ids, n - sum(len(q[k]["options"]) == 2 for k in ids), rules["source_letter_slack"])
    letters(keys, 531, rules["total_letter_slack"])
    for src in ("prim", "goedel"):
        ids = [k for k in keys if q[k].get("source") == src]
        n = sum(k in old for k in ids)
        if rules["keep_subsources"]:
            total(ids, n)
        else:
            soft_target(ids, n, 4)
    # Pre-committed goal-sensitive comparisons. Shared stems go into different blind panels.
    contrasts = {frozenset(z["id"] for z in pair) for _, pair in challenge.condition_pairs(new.values())}
    route_pairs = sorted(tuple(sorted(ids)) for ids in contrasts if all(axes[k] == "P" for k in ids))
    for a, b in route_pairs:
        add([(idx[a], 1), (idx[b], -1)], 0)
    total([k for p in route_pairs for k in p], 2 * rules["route_pairs_added"])
    for field in ("problem_id", "family"):
        groups = defaultdict(list)
        for k in keys:
            groups[challenge.group(q[k]), q[k].get(field) or q[k]["problem_id"]].append(k)
        for ids in groups.values():
            if len(ids) > 1 and any(k in new for k in ids) and frozenset(ids) not in contrasts:
                total(ids, 0, 1)
    A = coo_matrix((vs, (ri, ci)), shape=(len(limits), len(costs))).tocsr()
    left, right = zip(*limits)
    opt = milp(
        np.asarray(costs, dtype=float),
        integrality=np.ones(len(costs)),
        bounds=Bounds(low, high),
        constraints=LinearConstraint(A, left, right),
        options={"mip_rel_gap": 0.0},
    )
    require(opt.success, "No optimal selection: " + str(opt.message))
    solution = np.rint(opt.x).astype(int)
    require(np.all((A @ solution >= left) & (A @ solution <= right)), "Invalid integer solution")
    chosen = {k for k in keys if solution[idx[k]]}
    order = list(old)
    for src in challenge.SOURCES:
        slots = [i for i, k in enumerate(order) if k not in chosen and challenge.group(old[k]) == src]
        additions = sorted(
            (k for k in chosen if k in new and challenge.group(q[k]) == src),
            key=lambda k: abilities.digest("mtb4/slot/" + k),
        )
        require(len(slots) == len(additions), "Wrong swap count")
        for i, k in zip(slots, additions):
            order[i] = k
    require(set(order) == chosen and len(chosen) == 600, "Replacement failed")
    return order, sum(int(x) * y for x, y in zip(solution, costs))


def retest_blocks(items):
    """Each block has the same mixture of sources. Each prompt still gets a fresh context."""
    by_id = {q["id"]: q for q in items}
    for name, ids in challenge.schedule(by_id).items():
        yield "v4" + name, [by_id[k] for k in ids]


def assembled_labels(items, base, labels, ann):
    summaries = summary_flags(ann["summary_reviews"])
    feedback = {
        k: "".join(v[0] for v in vals)
        for p in ann["feedback_reviews"]["panels"]
        for k, vals in p["votes"].items()
    }
    prior = {r["id"]: r for r in base["items"]}
    rows = []
    for q in items:
        uid = q["id"]
        if uid in prior:
            t = prior[uid]
            record = dict(
                id=uid, panel="c" + str(t["fold"]), label=t["label"], primary=abilities.vote_string(t, "c")
            )
            if t["label"] == "R":
                record["summary_task"] = t["summary_task"]
        else:
            record = dict(labels[uid])
            if record["label"] == "R":
                record["summary_task"] = False
        if record["label"] == "R":
            record["summary_votes"] = summaries[uid]
        if record["label"] == "P":
            record["feedback_votes"] = feedback[uid]
        rows.append(record)
    return rows


def check_selection(plan, ann, old, new, base, labels, exclusions, phases, reselect):
    rules = allocation_rules()
    rules["exclude"].update(exclusions)
    require(plan["selection"] == rules, "Unrecorded change to allocation")
    selected = plan["selected_ids"]
    doc = json.loads(OFFICIAL.read_bytes())
    info = doc["evaluation"]
    study = json.loads(STUDY.read_bytes())
    items = read(OFFICIAL)
    chosen = set(selected)
    added = chosen & new.keys()
    stored = read(ADDED)
    require(
        [q["id"] for q in items] == selected
        and doc["edition"] == study["edition"] == 4
        and len(items) == doc["count"] == len(chosen) == 600
        and len(added) == 130
        and challenge.fingerprint(items) == study["fingerprint"] == plan["selection_sha256"]
        and plan["labels_sha256"] == doc["abilities_sha256"] == digest(STUDY)
        and doc["abilities"] == STUDY.name,
        "Changed lock or labels",
    )
    require(
        study["prior_sha256"] == ann["prior_labels_sha256"]
        and study["votes_sha256"] == digest(ANN)
        and study["rubric"] == base["rounds"]["c"]["rubric"]
        and study["items"] == assembled_labels(items, base, labels, ann),
        "Changed votes or labels",
    )
    require(
        [z["id"] for z in stored] == [k for k in selected if k in added]
        and [z for z in items if z["id"] in added] == stored,
        "Wrong selected data",
    )
    require(
        info["models"] == {plan["model"]: ["independent"]}
        and info["channel"] == plan["channel"]
        and info["effort"] == plan["effort"]
        and info["sha256"] == digest(LOG)
        and info["protocol_sha256"] == digest(PLAN)
        and (OFFICIAL.parent / info["protocol"]).resolve() == PLAN.resolve()
        and (OFFICIAL.parent / info["responses"]).resolve() == LOG.resolve()
        and info["tested"] == len(phases["independent"])
        and ((plan["status"] == "complete") == (len(phases["independent"]) == 600)),
        "Unbound evaluation or missing predictions",
    )
    require(
        all(
            timestr(z["created"]) <= timestr(plan["selected_utc"])
            for z in [
                *ann["panels"],
                ann["summary_reviews"]["baseline"],
                ann["summary_reviews"],
                ann["summary_reviews"].get("additional", ann["summary_reviews"]),
                *[v for v in ann["feedback_reviews"]["panels"] if "created" in v],
            ]
        ),
        "Post-lock panel",
    )
    independent = [(b["name"], b["ids"]) for b in plan["blocks"] if b["phase"] == "independent"]
    require(
        independent == [(name, [q["id"] for q in b]) for name, b in retest_blocks(items)],
        "Incorrect retest cohort",
    )
    require(
        all(
            challenge.group(a) == challenge.group(b)
            and (
                a == b
                or (
                    b["id"] in added
                    and len(a["options"]) == len(b["options"]) == 3
                    and len(a["prefix"]) <= 10000
                )
            )
            for a, b in zip(old.values(), items)
        ),
        "Altered a retained question or used an invalid slot",
    )
    axes = {r["id"]: r["label"] for r in study["items"]}
    summary = {r["id"] for r in base["items"] if r.get("summary_task")}
    require(
        Counter(axes.values()) == Counter({k: 150 for k in AXES})
        and len(summary & chosen) == rules["old_summary_count"]
        and not added.intersection(exclusions)
        and all(axes[k] in ("R", "P") for k in added)
        and all(
            r["id"] in chosen for r in base["items"] if r["label"] in ("R", "P") and r["id"] not in summary
        ),
        "Unbalanced or protected item removed",
    )
    require(
        len([q for q in items if len(q["options"]) == 2]) == 69
        and Counter(q.get("source", "aops") for q in items)
        == Counter(q.get("source", "aops") for q in old.values()),
        "Source or width composition",
    )
    require(
        max(Counter((challenge.group(q), q["problem_id"]) for q in items).values()) <= 2,
        "More than two questions from one source problem",
    )
    long_routes = Counter(
        challenge.group(new[k])
        for k in added
        if axes[k] == "P" and len(new[k]["prefix"]) >= rules["long_route_threshold"]
    )
    require(
        sum(long_routes.values()) >= rules["minimum_new_long_routes"]
        and all(long_routes[s] >= n for s, n in rules["minimum_new_long_by_source"].items()),
        "Insufficient longer route prefixes",
    )
    for _, (x, y) in challenge.condition_pairs(old.values()):
        require((x["id"] in chosen) == (y["id"] in chosen), "Separated contrast")
    new_pairs = list(challenge.condition_pairs(stored))
    require(
        len(new_pairs) == rules["route_pairs_added"]
        and all(
            axes[a["id"]] == axes[b["id"]] == "P" and labels[a["id"]]["panel"] != labels[b["id"]]["panel"]
            for _, (a, b) in new_pairs
        ),
        "Missing matched routes or non-blind panels",
    )
    require(len(list(challenge.condition_pairs(items))) == 48, "Contrast count")
    for feature, limit in [
        (lambda q: axes[q["id"]], "axis"),
        (challenge.group, "source"),
        (lambda q: "all", "total"),
    ]:
        counts = defaultdict(Counter)
        for q in items:
            if len(q["options"]) == 3:
                counts[feature(q)][q["gold"]] += 1
        for row in counts.values():
            n = sum(row.values())
            tol = rules[limit + "_letter_slack"]
            require(all(n // 3 - tol <= row[k] <= (n + 2) // 3 + tol for k in "ABC"), "Answer imbalance")
    for src in challenge.SOURCES:
        cell = [q for q in items if challenge.group(q) == src]
        require(
            sum(q["id"] in summary for q in cell) >= rules["minimum_summaries"][src]
            and all(sum(axes[q["id"]] == k for q in cell) >= rules["minimum_per_cell"] for k in AXES),
            "Missing cell or summaries",
        )
    if reselect:
        replay, objective = decide(old, new, base, labels, phases, rules)
        require(replay == selected and plan["objective"] == objective, "Cannot replay selection")
        print("Selection independently reproduced", objective)
    return items, study["items"]


def simple_baselines(items):
    """Expected double-order pass rates. Length ties choose one action uniformly and keep it."""
    from fractions import Fraction

    require(len(items) > 0, "No questions for baselines")
    totals = Counter()
    for q in items:
        n = len(q["options"])
        totals["independent"] += Fraction(1, n * n)
        totals["consistent"] += Fraction(1, n)
        lengths = {letter: len(t) for letter, t in q["options"].items()}
        for name, f in (("shortest", min), ("longest", max)):
            length = f(lengths.values())
            ties = [letter for letter, size in lengths.items() if size == length]
            totals[name] += Fraction(int(q["gold"] in ties), len(ties))
    return {key: float(totals[key] / len(items)) for key in totals}


def axis_report(items, rows, answers, extra, details=False):
    """Scores conditional on this locked item set. Do not infer the cause of any single choice."""
    ids = {q["id"]: i for i, q in enumerate(items)}
    axes = {t["id"]: t["label"] for t in rows}
    controls = {q["id"] for _, pair in challenge.condition_pairs(items) for q in pair}
    passed = {uid: answers[uid] == q["gold"] * 2 for uid, q in zip(ids, items)}

    def counts(questions):
        n = len(questions)
        yes = sum(passed[q["id"]] for q in questions)
        individual = sum(answers[q["id"]].count(q["gold"]) for q in questions)
        wrong = sum(
            v[0] == v[1] and "?" not in v and not passed[k]
            for k in (q["id"] for q in questions)
            for v in (answers[k],)
        )
        return dict(n=n, both=yes, individual=individual, same_wrong=wrong)

    def cell(questions):
        if not questions:
            return "n/a"
        return f"{sum(passed[q['id']] for q in questions)}/{len(questions)}"

    for name in ["all", *AXES]:
        part = [q for q in items if name == "all" or axes[q["id"]] == name]
        core = [q for q in part if len(set(rows[ids[q["id"]]]["primary"])) == 1]
        strata = {s: cell([q for q in part if challenge.group(q) == s]) for s in challenge.SOURCES}
        print(name, counts(part), "sources", strata)
        if details:
            print("  choice baselines", simple_baselines(part))
        print(
            "  retained",
            cell([q for q in part if q["id"] not in extra]),
            "added",
            cell([q for q in part if q["id"] in extra]),
            "unanimous",
            cell(core),
            "three choices",
            cell([q for q in part if len(q["options"]) == 3]),
            "outside pairs",
            cell([q for q in part if q["id"] not in controls]),
        )
        if name != "all":
            possible = [
                q for q, t in zip(items, rows) if name in t["primary"] and len(set(t["primary"])) > 1
            ]
            print(
                "  split-vote extremes",
                [cell(core + [q for q in possible if passed[q["id"]] == hit]) for hit in (False, True)],
            )
    for k in AXES:
        for cohort in sorted({r["panel"] for r in extra.values()}):
            batch = [
                q
                for q in items
                if q["id"] in extra and axes[q["id"]] == k and extra[q["id"]]["panel"] == cohort
            ]
            if batch:
                print("Added", k, cohort, counts(batch))
    print(
        "Longer P (>=1000 characters)",
        counts([q for q in items if axes[q["id"]] == "P" and len(q["prefix"]) >= 1000]),
    )
    for flag in (True, False):
        part = [q for q, t in zip(items, rows) if t.get("summary_task") is flag]
        print("Summary" if flag else "Other R", counts(part))
    study = json.loads(ANN.read_bytes())
    reviewed = summary_flags(study["summary_reviews"])
    for flag in ("YY", "NN", "split"):
        part = [
            q
            for q in items
            if axes[q["id"]] == "R"
            and (reviewed[q["id"]] == flag if flag != "split" else len(set(reviewed[q["id"]])) > 1)
        ]
        print("Rechecked summary", flag, counts(part))
    feedback = study["feedback_reviews"]
    flags = {k: "".join(v[0] for v in vals) for p in feedback["panels"] for k, vals in p["votes"].items()}
    for flag in ("YY", "NN", "split"):
        part = [
            q
            for q in items
            if axes[q["id"]] == "P"
            and (flags[q["id"]] == flag if flag != "split" else len(set(flags[q["id"]])) > 1)
        ]
        print(
            "Feedback",
            flag,
            counts(part),
            "by source",
            {s: cell([q for q in part if challenge.group(q) == s]) for s in challenge.SOURCES},
        )
    table = defaultdict(Counter)
    for src, pair in challenge.condition_pairs(items):
        a, b = pair
        u, v = a["id"], b["id"]
        group = axes[u] if axes[u] == axes[v] else "mixed"
        kind = "unparsed" if "?" in answers[u] + answers[v] else abilities.pair_type(pair, answers)
        for key in ("all", group, "new" if u in extra else "retained"):
            table[key][kind] += 1
        if details:
            print(
                f"pair {ids[u] + 1}/{ids[v] + 1}",
                src,
                group,
                kind,
                [(q["gold"], answers[q["id"]]) for q in pair],
            )
    for name, vals in table.items():
        print("Condition pairs", name, sum(vals.values()), dict(vals))


def session_changes(items, rows, reference, answers):
    """Compare the two fresh choices to the prior pair, already decoded to action IDs."""
    totals = defaultdict(Counter)
    for q, row in zip(items, rows):
        k = q["id"]
        old, new = reference[k], answers[k]
        for group in ("all", row["label"]):
            counts = totals[group]
            if "?" in old + new:
                counts["incomplete"] += 1
                continue
            counts["n"] += 1
            counts["same_order_differences"] += sum(a != b for a, b in zip(old, new))
            counts["cross_order_differences"] += sum(a != b for a, b in zip(old, new[::-1]))
            counts["within_retest_differences"] += new[0] != new[1]
            counts["same_wrong_in_all_four"] += len(set(old + new)) == 1 and new[0] != q["gold"]
    return totals


def report(labels_only=False, details=False, bootstrap=False):
    pool, extra, phases = verify(verbose=False)
    items = read(OFFICIAL)
    rows = json.loads(STUDY.read_bytes())["items"]
    print("Final panel agreement", abilities.agreement([t["primary"] for t in rows]))
    for src in challenge.SOURCES:
        qs = [(q, t) for q, t in zip(items, rows) if challenge.group(q) == src]
        print(
            src, dict(Counter(t["label"] for q, t in qs)), "replaced", sum(q["id"] in extra for q, t in qs)
        )
    if labels_only or len(phases["independent"]) != 600:
        if not labels_only:
            print("Independent evaluation not yet complete.")
        return
    answers = phases["independent"]
    kept = {q["id"]: q for q in items if q["id"] not in extra}
    chosen = {q["id"]: q for q in items if q["id"] in extra}
    old = {q["id"]: q for q in read(refinement.OFFICIAL)}
    prior = historical_pairs(old)
    reference = {**{k: prior[k][1] for k in kept}, **{k: phases["confirm"][k] for k in chosen}}
    challenge.show("Selection reference only", {q["id"]: q for q in items}, reference)
    challenge.show("Independent evaluation", {q["id"]: q for q in items}, answers)
    axis_report(items, rows, answers, extra, details)
    if details:
        for axis, counts in session_changes(items, rows, reference, answers).items():
            print("Cross-session comparison", axis, dict(counts))
        for title, batch in [("Retained", kept), ("Added", chosen)]:
            challenge.show(title, batch, answers, details=True)
        challenge.diagnostics({q["id"]: q for q in items}, reference, answers)
        for phase in ("screen", "confirm"):
            challenge.show(phase + " (all candidates)", {k: pool[k] for k in extra}, phases[phase])
            challenge.show(phase + " (selected only)", chosen, phases[phase])
    if bootstrap:
        abilities.resample(items, rows, answers)


def verify(
    certificates=False,
    sources=False,
    verbose=True,
    packet=None,
    reselect=False,
    source_cache=None,
    full_prefix=False,
):
    plan = json.loads(PLAN.read_bytes())
    ann = json.loads(ANN.read_bytes())
    require(
        plan["edition"] == 4
        and plan["model"] == "gpt-5.6-sol"
        and plan["effort"] == "medium"
        and plan["channel"] == "Codex CLI subagent"
        and digest(ANN) == plan["annotations_sha256"]
        and digest(refinement.OFFICIAL) == plan["previous_sha256"],
        "Wrong study, model or predecessors",
    )
    prior = read(refinement.OFFICIAL)
    base = json.loads(abilities.STUDY.read_bytes())
    abilities.validate(base, prior)
    old = {q["id"]: q for q in prior}
    new = challenge.check_questions(read(EXTRAS) + read(ADDED))
    seq = [uid for block in plan["blocks"] if block["phase"] == "screen" for uid in block["ids"]]
    require(
        len(new) == plan["candidate_count"] == len(seq)
        and not old.keys() & new.keys()
        and challenge.fingerprint(new[k] for k in seq) == plan["candidate_sha256"],
        "Changed candidates",
    )
    pool = {**old, **new}
    phases, groups = check_trials(plan, pool, old, new, verbose)
    labels = check_votes(ann, base, old, new, groups, verbose)
    require(plan["status"] in ("screening", "retesting", "complete"), "Unknown lock status")
    entry = ann.get("summary_reviews")
    if entry:
        exclusions = check_summary(entry, pool, labels, base, verbose)
    feedback = ann.get("feedback_reviews")
    if feedback:
        feedback_flags(feedback, pool, labels, base, verbose)
    if plan["status"] != "screening":
        require(
            entry is not None
            and "baseline" in entry
            and feedback
            and timestr(feedback["created"]) <= timestr(plan["selected_utc"]),
            "Missing subgroup reviews or post-lock annotation",
        )
        check_selection(plan, ann, old, new, base, labels, exclusions, phases, reselect)
    else:
        require(not reselect and not phases["independent"], "Selection not frozen")
    if packet:
        if packet in ("f1a", "f1b", "f2a", "f2b", "f3a", "f3b", "f4a", "f4b"):
            require(feedback and len(feedback["panels"]) >= int(packet[1]), "Unknown feedback packet")
            require(feedback is not None, "Feedback review unavailable")
            print(feedback["rubric"])
            cards = summary_packet(feedback["panels"][int(packet[1]) - 1], pool, packet)
        elif packet in ("s1a", "s1b", "s2a", "s2b", "s3a", "s3b"):
            require(entry and "baseline" in entry, "Unknown old structure packet")
            print(entry["rubric"])
            cards = summary_packet(entry["baseline"]["panels"][int(packet[1]) - 1], pool, packet)
        elif packet in ("s4a", "s4b", "s5a", "s5b"):
            if packet.startswith("s5") and entry:
                entry = entry.get("additional")
            require(entry is not None, "No binary packet")
            print(entry["rubric"])
            cards = summary_packet(entry, pool, packet)
        else:
            panels = {p["name"]: p for p in ann["panels"]}
            require(packet[:-1] in panels and packet[-1] in "xyz", "Unknown packet")
            print(base["rounds"]["c"]["rubric"])
            cards = packets(panels[packet[:-1]], pool, packet[-1])
        for key, values in cards.items():
            problem, prefix, *other = values
            start, end = (300, 1300 if len(values) == 3 else 1000)
            if not full_prefix and len(prefix) > start + end:
                prefix = prefix[:start] + " [...] " + prefix[-end:]
            print(key, problem, prefix, *other, sep="\n")
    if source_cache:
        check_external_sources(new.values(), source_cache)
    if sources:
        seed.check_candidates(list(new.values()))
    if certificates:
        from checks import balance_certificates

        balance_certificates.verify(list(new.values()), ann["reviews"])
    if verbose:
        print(plan["status"], len(new), "candidates and", len(phases["independent"]), "post-lock pairs")
    return pool, labels, phases


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificates", action="store_true", help="Run finite mathematical checks")
    parser.add_argument("--sources", action="store_true", help="Match AoPS and HLE source records")
    parser.add_argument("--packet", help="Replay an anonymous label packet including warrants, e.g. d1x")
    parser.add_argument("--full-prefix", action="store_true", help="Show unclipped prefixes with --packet")
    parser.add_argument("--source-cache", help="Optional root for the original external Lean and PDF cache")
    parser.add_argument(
        "--reselect", action="store_true", help="Solve the constrained selection again using SciPy"
    )
    parser.add_argument(
        "--details", action="store_true", help="Report conditions, subgroups and score diagnostics"
    )
    args = parser.parse_args()
    verify(
        args.certificates,
        args.sources,
        not args.packet,
        args.packet,
        args.reselect,
        args.source_cache,
        args.full_prefix,
    )
    if args.details and not args.packet:
        report(details=True)
