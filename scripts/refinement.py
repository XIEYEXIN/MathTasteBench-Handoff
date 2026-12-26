"""Replay the third edition from the second edition and two paired candidate screens."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import json
from pathlib import Path
import random

import challenge as prev
from audit_studies import require
from blind_batch import digest
from evaluate import ROOT, read


DIR = ROOT / "outputs/evaluations/refinement_600"
PLAN = DIR / "protocol.json"
LOG = DIR / "responses.jsonl"
CANDIDATES = ROOT / "outputs/extras/refinement/questions.jsonl"
OFFICIAL = ROOT / "outputs/official_600_v3.json"
MODULES = ("HLE", "Lean", "Papers")


def baseline():
    """Both historical rounds now inform selection, including the old independent run."""
    archive, phases = prev.verify(verbose=False)
    previous = {q["id"]: q for q in read(prev.OFFICIAL)}
    old_log = prev.v1.STUDY / "responses.jsonl"
    v1_pairs = prev.v1.collect(old_log, verbose=False)["main56"]
    first = {**{q["id"]: v1_pairs[i] for i, q in prev.v1.QUESTIONS.items()}, **phases["screen"]}
    second = phases["independent"]
    agents = {r["agent"] for path in (old_log, prev.LOG) for r in read(path)}
    tokens = Counter()
    for row in read(prev.LOG):
        if row["phase"] == "independent":
            tokens[row["id"]] += row["output_tokens"]
    require(second.keys() == previous.keys() == tokens.keys() and second.keys() <= first.keys(),
            "Incomplete historical baseline")
    return previous, first, second, tokens, agents, archive.keys()


def choose(old, new, first, second, tokens, rules):
    """Pair replacements in the same module. Never takes third-edition retest outputs."""
    protected = {q["id"] for _, pair in prev.condition_pairs(old.values()) for q in pair}
    quotas, excluded = rules["swap_counts"], set(rules["exclude"])
    require(set(quotas) == set(MODULES) and excluded <= new.keys(), "Bad replacement rules")
    replacements = {}
    for group in MODULES:
        want = quotas[group]
        require(type(want) is int and want > 0, "Missing replacement quota")
        previous = {k: q for k, q in old.items() if prev.group(q) == group}
        sources = Counter(q["problem_id"] for q in previous.values())
        families = Counter(q.get("family") or q["problem_id"] for q in previous.values())
        labels = Counter(q["gold"] for q in previous.values() if len(q["options"]) == 3)
        pool = {k: q for k, q in new.items() if prev.group(q) == group and k not in excluded
                and len(q["options"]) == 3 and "?" not in first[k] + second[k]
                and first[k] != q["gold"]*2 and second[k] != q["gold"]*2}
        replaceable = {k for k, q in previous.items() if k not in protected
                       and len(q["options"]) == 3 and first[k] == second[k] == q["gold"]*2
                       and q.get("method") not in ("paper_obstruction", "revision_pair_manual_third")}
        added = []

        def preference(uid):
            q = pool[uid]
            choices = first[uid] + second[uid]
            # Reuse only if justified by difficult decisions, and prefer a reproducible rival.
            n = choices.count(q["gold"])
            return (n + int(bool(sources[q["problem_id"]])), n,
                    -max(Counter(choices).values()), labels[q["gold"]],
                    prev.v1.hash_text("refine/add/" + uid))

        for _ in range(want):
            eligible = [k for k, q in pool.items() if sources[q["problem_id"]] < 2
                        and families[q.get("family") or q["problem_id"]] < 2]
            require(eligible, "Insufficient paired misses in " + group)
            uid = min(eligible, key=preference)
            q = pool.pop(uid)
            added.append(uid)
            sources[q["problem_id"]] += 1
            families[q.get("family") or q["problem_id"]] += 1
            labels[q["gold"]] += 1

        def removal(uid):
            q = previous[uid]
            # Protect scarce original nodes. Within the same label prefer short, stable successes.
            return (q["source_record"].get("adaptation_scope") == "source_node",
                    -labels[q["gold"]], tokens[uid], prev.v1.hash_text("refine/drop/" + uid))

        dropped = []
        for _ in range(want):
            require(replaceable, "Insufficient stable successes in " + group)
            uid = min(replaceable, key=removal)
            replaceable.remove(uid)
            labels[previous[uid]["gold"]] -= 1
            dropped.append(uid)
        replacements.update(zip(dropped, added))
    return [replacements.get(uid, uid) for uid in old]


def comparison_items(previous, selected):
    """Order both versions of every changed slot, without consulting any predictions."""
    require(len(previous) == len(selected) == 600, "Comparison needs two official editions")
    batch = {}
    for old, new in zip(previous.values(), selected.values()):
        if old["id"] == new["id"]:
            continue
        require(prev.group(old) == prev.group(new) and len(old["options"]) == len(new["options"]) == 3,
                "Incomparable replacement")
        batch[old["id"]] = old
        batch[new["id"]] = new
    require(set(batch) == previous.keys() ^ selected.keys(), "Reordered or repeated slots")
    return batch


def shuffled_jobs(block, ids):
    """Permute all jobs in a frozen block before filtering completed calls."""
    jobs = [(uid, order) for uid in ids for order in prev.v1.ORDERS]
    random.Random("mtp21/" + block).shuffle(jobs)
    return jobs


def comparison_order(batch, block="swap"):
    prompts = [prev.v1.hash_text(prev.render(batch[uid], order))
               for uid, order in shuffled_jobs(block, batch)]
    require(len(set(prompts)) == len(prompts), "Duplicate study prompt")
    return prompts


def hle_items(selected):
    batch = {uid: q for uid, q in selected.items() if prev.group(q) == "HLE"}
    require(len(batch) == 132, "Replication must contain the full HLE module")
    return batch


def check_comparison(params, previous, selected, rows, agents, finished):
    """Verify the optional post-test comparison. No response contributes to the main score."""
    plan = params["replacement_check"]
    batch = comparison_items(previous, selected)
    require(len(batch) == 2 * sum(params["selection"]["swap_counts"].values()), "Bad comparison size")
    return check_study(params, plan, batch, rows, agents, finished, "swap", "comparison")


def check_study(params, plan, batch, rows, agents, finished, block, phase):
    """Validate fresh post-test sessions separately. Only complete studies get scores."""
    queue = comparison_order(batch, block)
    frozen = datetime.fromisoformat(plan["frozen_utc"])
    require(plan["count"] == len(batch)
            and plan["sha256"] == prev.fingerprint(batch.values())
            and plan["queue_sha256"] == prev.v1.hash_text("\n".join(queue))
            and frozen >= datetime.fromisoformat(params["selected_utc"])
            and plan["responses"] == len(rows) <= len(queue), "Changed study " + block)
    require(not rows or (params["status"] == "complete" and all(
        r["block"] == block and r["phase"] == phase and r["seconds"] >= 0
        and datetime.fromisoformat(r["started_utc"]) >= max(frozen, finished) for r in rows)),
        "Invalid start time or study phase " + block)
    if len(rows) < len(queue):
        prev.check_rows(batch, rows, agents, params)
        return {}
    return prev.pairs(batch, rows, agents, params)


def screening_stability(added, phases):
    """Track choices after restoring each rotation. Both follow-ups must be complete."""
    strata = Counter()
    fixed = repeated = 0
    for uid, q in added.items():
        a, b, c, d = (phases[k][uid] for k in ("screen", "confirm", "independent", "comparison"))
        hits = (a + b).count(q["gold"])
        strata[hits, "total"] += 1
        strata[hits, "missed"] += c != q["gold"] * 2 and d != q["gold"] * 2
        if "?" not in a + b and len(set(a + b)) == 1 and a[0] != q["gold"]:
            fixed += 1
            repeated += len(set(a + b + c + d)) == 1
    for n in range(3):
        print(f"Added, {n}/4 correct at screening: {strata[n, 'missed']}/{strata[n, 'total']} "
              "failed both fresh paired runs")
    print(f"One wrong action throughout screening: {repeated}/{fixed} repeated it on all four later calls")


def paired_blocks(params, pool, selected, agents, previous):
    planned = prev.schedule(selected) if selected else {}
    locked = datetime.fromisoformat(params["selected_utc"]) if selected else None
    by_name, phases, frozen_sets, finished = defaultdict(list), defaultdict(dict), {}, {}
    for row in read(LOG):
        by_name[row["block"]].append(row)
    for block in params["blocks"]:
        name, phase = block["name"], block["phase"]
        require(name not in frozen_sets and name in by_name and phase in ("screen", "confirm", "independent"),
                "Unknown or duplicate block " + name)
        rows = by_name[name]
        ids = list(dict.fromkeys(r["id"] for r in rows))
        pending = "pending_responses" in block
        if pending:
            # A stopped run can retain every observation without scoring a biased partial block.
            require(params["status"] == "retesting" and phase == "independent"
                    and block == params["blocks"][-1] and name in planned
                    and 0 < len(rows) == block["pending_responses"] < 2 * len(planned[name]),
                    "Invalid pending block " + name)
            ids = planned[name]
        frozen = datetime.fromisoformat(block["frozen_utc"])
        require(len(ids) == block["count"] > 0 and not phases[phase].keys() & set(ids)
                and all(r["phase"] == phase and r["seconds"] >= 0
                        and datetime.fromisoformat(r["started_utc"]) >= frozen for r in rows),
                "Invalid phase, coverage or start time " + name)
        batch = {uid: pool[uid] for uid in ids}
        require(prev.fingerprint(batch.values()) == block["sha256"], "Changed frozen block " + name)
        finished[name] = max(datetime.fromisoformat(r["started_utc"]) +
                             timedelta(seconds=r["seconds"]) for r in rows)
        if phase == "independent":
            require(locked and frozen >= locked and ids == planned.get(name), "Unplanned retest " + name)
        else:
            # Start timestamps and freeze times are stored to whole seconds.
            require(not locked or finished[name] <= locked + timedelta(seconds=1), "Late screen " + name)
            if phase == "confirm":
                require(name.startswith("c") and frozen_sets.get(name[1:]) == ("screen", ids)
                        and frozen + timedelta(seconds=1) >= finished[name[1:]], "Unmatched repeat " + name)
        frozen_sets[name] = phase, ids
        if pending:
            prev.check_rows(batch, rows, agents, params)
        else:
            phases[phase].update(prev.pairs(batch, rows, agents, params))
    runs = [k for k, (phase, _) in frozen_sets.items() if phase == "independent"]
    if "replacement_check" in params:
        comparison = by_name.pop("swap", [])
        phases["comparison"] = check_comparison(
            params, previous, selected, comparison, agents, max(finished.values()))
    if "hle_replication" in params:
        plan = params["hle_replication"]
        require(phases.get("comparison") and datetime.fromisoformat(plan["frozen_utc"]) >= max(finished.values()),
                "Expected a post-test HLE replication after the complete comparison")
        end = max(datetime.fromisoformat(r["started_utc"]) + timedelta(seconds=r["seconds"]) for r in comparison)
        phases["replication"] = check_study(params, plan, hle_items(selected), by_name.pop("repeat", []),
                                            agents, end, "repeat", "replication")
    require(frozen_sets.keys() == by_name.keys() and runs == list(planned)[:len(runs)],
            "Incomplete partitions or untracked responses")
    return phases


def verify(details=False, manifest=None, verbose=True):
    params = json.loads(PLAN.read_bytes())
    status = params["status"]
    require(params["model"] == "gpt-5.6-sol" and params["effort"] == "medium"
            and params["channel"] == "Codex CLI subagent" and params["edition"] == 3
            and params["previous_sha256"] == digest(prev.OFFICIAL)
            and params["responses_sha256"] == digest(LOG)
            and params["candidates_sha256"] == digest(CANDIDATES), "Unexpected experiment or changed files")
    old, first, second, tokens, agents, prior_ids = baseline()
    official = {}
    if status in ("retesting", "complete"):
        path = manifest or OFFICIAL
        doc = json.loads(path.read_bytes())
        info = doc["evaluation"]
        require(doc["count"] == 600 and doc["edition"] == 3 and info["sha256"] == digest(LOG)
                and info["protocol_sha256"] == digest(PLAN)
                and (path.parent / info["responses"]).resolve() == LOG.resolve()
                and (path.parent / info["protocol"]).resolve() == PLAN.resolve()
                and info["models"] == {params["model"]: ["independent"]}
                and all(info[k] == params[k] for k in ("effort", "channel")), "Invalid third edition")
        official = {q["id"]: q for q in read(path)}
    else:
        require(status in ("screening", "selected") and manifest is None, "Missing third edition")
    new = prev.check_questions(read(CANDIDATES) + [q for k, q in official.items() if k not in old])
    require(not new.keys() & prior_ids and all(prev.group(q) in MODULES for q in new.values()),
            "Reused candidate ID or wrong module")
    pool = {**old, **new}
    selected = official
    if status == "selected":
        selected = {uid: pool[uid] for uid in params["selected_ids"]}
        require(len(params["selected_ids"]) == len(selected), "Repeated item")
    if status != "screening":
        require(len(selected) == 600 and prev.fingerprint(selected.values()) == params["selection_sha256"]
                and all(q == pool[uid] for uid, q in selected.items()), "Changed release")
        prompts = {prev.v1.hash_text(prev.render(q, o)) for q in selected.values() for o in prev.v1.ORDERS}
        sources = Counter((prev.group(q), q["problem_id"]) for q in selected.values())
        require(len(prompts) == 1200 and max(sources.values()) <= 2, "Duplicate prompts or source overuse")
    phases = paired_blocks(params, pool, selected, agents, old)
    screen, confirm, main = (phases[k] for k in ("screen", "confirm", "independent"))
    require(screen.keys() == confirm.keys() == new.keys() and main.keys() <= official.keys(),
            "Missing records or extra judgments")
    if official:
        require(info["tested"] == len(main) and (status == "complete") == (len(main) == 600),
                "Unexpected independent coverage")
    if verbose:
        prev.show("New candidates, screening round 1", new, screen, details)
        prev.show("New candidates, screening round 2", new, confirm, details)
    if selected:
        first.update(screen)
        second.update(confirm)
        replay = choose(old, new, first, second, tokens, params["selection"])
        require(replay == list(selected), "Cannot reproduce replacement decisions")
        if verbose:
            prev.show("Selected, 2nd selection input (old retest or new second screen)", selected, second, details)
            if not main:
                print("Independent third edition: no complete batches published (0/600).")
            if main:
                subset = {k: q for k, q in selected.items() if k in main}
                prev.show(f"Independent third edition, {len(main)}/600", subset, main, details)
                if details:
                    for label, items in (("retained", old), ("added", new)):
                        sample = {k: q for k, q in subset.items() if k in items}
                        prev.show("Independent, " + label, sample, main)
                    if status == "complete":
                        prev.diagnostics(selected, second, main)
                    if phases.get("comparison"):
                        for label, items in (("removed", old), ("added", selected)):
                            arm = {k: q for k, q in items.items() if k in phases["comparison"]}
                            prev.show("Separate replacement check, " + label, arm, phases["comparison"])
                        screening_stability({k: q for k, q in selected.items() if k in new}, phases)
                    if phases.get("replication"):
                        prev.show("Separate HLE replication", hle_items(selected), phases["replication"])
            if params["blocks"] and "pending_responses" in params["blocks"][-1]:
                block = params["blocks"][-1]
                print(f'{block["name"]}: {block["pending_responses"]} responses saved, block not yet scored.')
    return pool, phases


def remaining(selected, responses, phase="independent"):
    """Reconstruct one queue, skipping even unscored partial-block observations."""
    done = {(row["block"], row["id"], row["order"]) for row in responses if row["phase"] == phase}
    if phase == "independent":
        blocks = prev.schedule(selected)
    elif phase == "comparison":
        require("replacement_check" in json.loads(PLAN.read_bytes()), "Comparison not planned")
        previous = {q["id"]: q for q in read(prev.OFFICIAL)}
        selected = comparison_items(previous, selected)
        blocks = {"swap": selected}
    else:
        require(phase == "replication" and "hle_replication" in json.loads(PLAN.read_bytes()),
                "HLE replication not planned")
        blocks = {"repeat": hle_items(selected)}
    for block, ids in blocks.items():
        for uid, order in shuffled_jobs(block, ids):
            if (block, uid, order) in done:
                continue
            prompt = prev.render(selected[uid], order)
            yield dict(block=block, id=uid, order=order,
                       prompt_sha256=prev.v1.hash_text(prompt), prompt=prompt)


if __name__ == "__main__":
    from check_lean_strategy import upstream, upstream_arguments

    parser = argparse.ArgumentParser(description=__doc__)
    upstream_arguments(parser)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--proofs", action="store_true",
                        help="Recompute finite mathematical checks for all new selections")
    parser.add_argument("--sources", action="store_true", help="Verify local HLE anchors")
    parser.add_argument("--remaining", type=Path, metavar="QUEUE.jsonl",
                        help="Export unpublished judgments to a new private file. Send only prompt to each session.")
    parser.add_argument("--phase", choices=("independent", "comparison", "replication"),
                        default="independent", help="Which phase to use with --remaining")
    args = parser.parse_args()
    items, phases = verify(args.details)
    if args.remaining:
        require(json.loads(PLAN.read_bytes())["status"] in ("retesting", "complete"),
                "The third edition has not been released")
        selected = {q["id"]: q for q in read(OFFICIAL)}
        queue = list(remaining(selected, read(LOG), args.phase))
        with args.remaining.open("x", encoding="utf-8", newline="\n") as out:
            for job in queue:
                out.write(json.dumps(job, ensure_ascii=False) + "\n")
        print(f"Missing judgments: {len(queue)}. First block: {queue[0]['block'] if queue else 'none'}.")
    candidates = [items[uid] for uid in phases["screen"]]
    if args.sources:
        from seed import check_candidates
        check_candidates(candidates)
    if args.proofs:
        from checks.refinement_certificates import verify as verify_proofs
        protocol = json.loads(PLAN.read_bytes())
        require(protocol["status"] != "screening", "Selection has not been locked")
        ids = (protocol["selected_ids"] if protocol["status"] == "selected"
               else [q["id"] for q in read(OFFICIAL)])
        added = set(ids) & phases["screen"].keys()
        checked = verify_proofs(candidates)
        require(added <= checked, "Unchecked new decisions: " + str(sorted(added - checked)))
        print("Newly selected decisions with exact checks:", len(added))
    if args.goedel or args.goedel_iter1 or args.leanstral or args.paper_pdfs:
        upstream(candidates, args)
        print("Verified supplied upstream files for third-edition candidates.")
