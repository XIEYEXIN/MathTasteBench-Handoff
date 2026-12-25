"""Rebuild and verify GPT-5.6-Sol screening and fresh paired evaluations offline."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
import json
import re

from audit_studies import require
from blind_batch import digest
from evaluate import ROOT, answer, read
import compare_sol as v1


DIR = ROOT / "outputs/evaluations/challenge_600"
PLAN = DIR / "protocol.json"
LOG = DIR / "responses.jsonl"
OFFICIAL = ROOT / "outputs/official_600_v2.json"
CANDIDATES = ROOT / "outputs/extras/challenge/questions.jsonl"
GROUP = {"aops": "AoPS", "prim": "HLE", "revision": "HLE",
         "goedel": "Lean", "leanstral": "Lean", "arxiv": "Papers"}


def render(q, order):
    """Use the original prompts unchanged, including the complete supplied prefix."""
    trajectory = q.get("source") in ("goedel", "leanstral", "arxiv")
    return v1.render(q, 251 if trajectory else 1, order)


def group(q):
    return GROUP[q.get("source", "aops")]


def fingerprint(items):
    """Hash full questions in block order, preserving option order and every evidence field."""
    body = "".join(json.dumps(q, ensure_ascii=False, separators=(",", ":")) + "\n" for q in items)
    return v1.hash_text(body)


def check_questions(items):
    indexed = {}
    for q in items:
        uid, choices = q["id"], q["options"]
        require(uid and uid not in indexed and q["problem_id"], "Duplicate or missing ID " + uid)
        require(q["prefix"].strip() and q["problem"].strip() and q["source_record"]
                and q["preference_evidence"] and q["method"], "Missing context or evidence " + uid)
        require("".join(choices) in ("AB", "BA", "ABC") and q["gold"] in choices
                and len(set(choices.values())) == len(choices)
                and all(s.strip() for s in choices.values()), "Invalid alternatives " + uid)
        rec = q["source_record"]
        require(rec["adaptation"].strip(), "Missing source distinction " + uid)
        if group(q) in ("Lean", "Papers"):
            require(q["state"].strip() and q["local_goal"].strip()
                    and q["prefix"] == q["state"] + "\n\n" + q["local_goal"],
                    "Incomplete decision prefix " + uid)
        if group(q) == "Papers":
            arxiv = rec["arxiv"]
            require(re.fullmatch(r"\d{4}\.\d{4,5}v\d+", arxiv)
                    and q["problem_id"] == "arxiv/" + arxiv.split("v")[0]
                    and re.fullmatch(r"[0-9a-f]{64}", rec["pdf_sha256"])
                    and min(rec["pages"]) >= 1 and rec["title"] and rec["authors"]
                    and rec["url"] == f'https://arxiv.org/pdf/{arxiv}#page={rec["pages"][0]}'
                    and rec["locator"] and rec["paper_evidence"]
                    and rec["adaptation_scope"] in ("source_node", "transfer"),
                    "Incomplete article locator " + uid)
        if group(q) == "Lean":
            anchor = q["anchor"]
            require(anchor["start"] >= 0 and len(anchor["quote"]) == anchor["end"]-anchor["start"] > 0
                    and rec["repository"] and rec["revision"]
                    and all(re.fullmatch(r"[0-9a-f]{64}", rec[k])
                            for k in ("trajectory_sha256", "prefix_sha256")),
                    "Incomplete trajectory locator " + uid)
            if q["source"] == "leanstral":
                require(rec["path"] and rec["compile_ok"] and rec["verdict"] == "PASS",
                        "Missing completed attempt " + uid)
            else:
                require(rec["row"] >= 0 and rec["split"] and rec["config"]
                        and rec["license"] and rec["attribution"], "Missing Goedel record " + uid)
        indexed[uid] = q
    return indexed


def check_rows(questions, rows, agents, params):
    """Validate individual responses without interpreting missing judgments as failures."""
    out = defaultdict(dict)
    for r in rows:
        uid, o = r["id"], r["order"]
        require(uid in questions and o in v1.ORDERS and o not in out[uid], "Unexpected response " + uid)
        require(r["model"] == params["model"] and r["effort"] == params["effort"], "Unexpected model")
        require(re.fullmatch(r"[0-9a-f]{24}", r["agent"]) and r["agent"] not in agents,
                "Missing or reused agent")
        agents.add(r["agent"])
        q = questions[uid]
        require(v1.hash_text(render(q, o)) == r["prompt_sha256"], "Changed prompt " + uid)
        require(r["input_tokens"] > 0 and r["output_tokens"] >= 0
                and isinstance(r["raw"], str), "Invalid response " + uid)
        out[uid][o] = answer(r["raw"], "".join(q["options"]))
    return out


def pairs(questions, rows, agents, params):
    """Only score a complete set of pairs."""
    out = check_rows(questions, rows, agents, params)
    require(len(rows) == 2*len(questions), "Incomplete paired runs")
    return {uid: v1.restored(q, *(out[uid][o] for o in v1.ORDERS)) for uid, q in questions.items()}


def show(title, questions, responses, details=False):
    totals = defaultdict(Counter)
    seen = defaultdict(Counter)
    for uid, q in questions.items():
        replies = responses[uid]
        n = replies.count(q["gold"])
        k = group(q) if not details else q.get("source", "aops")
        if details and k == "arxiv":
            k += "/" + q["method"]
        for label in (k, "Total"):
            source = group(q), q["problem_id"]
            seen[label][source] += 1
            t = totals[label]
            t["source_pass", source] += (n == 2)
            t["items"] += 1
            t["pass"] += (n == 2)
            t["single"] += n
            t["fixed_error"] += (n == 0 and replies[0] == replies[1] and "?" not in replies)
            t["unparsed"] += replies.count("?")
    print(title)
    for key in sorted(totals, key=lambda k: (k == "Total", k)):
        row = totals[key]
        n, ok = row["items"], row["pass"]
        print(f"  {key}: {ok}/{n} ({ok/n:.1%}) both; {row['single']}/{n*2} individual; "
              f"{row['fixed_error']} same wrong action; {row['unparsed']} unparsed")
        rates = [row["source_pass", pid] / count for pid, count in seen[key].items()]
        print(f"    {len(rates)} source IDs, equal-weight mean {sum(rates)/len(rates):.1%}")


SOURCES = ("AoPS", "HLE", "Lean", "Papers")


def choose(all_items, screening, tokens, rules):
    """Replay selection using only the archived 5.6 score and the new screening pairs."""
    archived = {q["id"]: i for i, q in v1.QUESTIONS.items()}
    excluded, singles = set(rules["exclude"]), set(rules["single_families"])
    require(excluded <= all_items.keys(), "Unknown excluded decision")
    targets = rules["targets"]
    require(set(targets) == set(SOURCES) and sum(targets.values()) == 600,
            "Invalid source allocation")
    hits = {k: replies.count(all_items[k]["gold"]) for k, replies in screening.items()}
    selected = []
    for source in SOURCES:
        pool = {k: q for k, q in all_items.items()
                if k not in excluded and group(q) == source and (k not in archived or hits[k] != 2)}
        hard = {q["problem_id"] for k, q in pool.items() if hits[k] < 2}
        used, families, labels = Counter(), Counter(), Counter()
        taken = []
        squares = 0

        def feasible(k):
            q = pool[k]
            pid = q["problem_id"]
            family = q.get("family") or pid
            return (used[pid] < 2 and families[family] < (1 if family in singles else 2)
                    and (q.get("method") != "restricted_squares" or squares < 6))

        def rank(k):
            q = pool[k]
            pid, n, letter = q["problem_id"], len(q["options"]), q["gold"]
            score = 4 if k in archived else 0
            if hits[k] == 0 and screening[k][0] == screening[k][1]:
                score += 2
            if not used[pid]:
                score += 12
            if q.get("method") in ("trajectory_manual_rivals", "solution_prefix_manual_rivals",
                                   "revision_manual_rivals", "prim_manual_rivals",
                                   "revision_pair_manual_third", "paper_obstruction"):
                score += 1.2
            if q.get("method") in ("trajectory_detour", "trajectory_detour_manual_third"):
                score += 3
            if q.get("source_record", {}).get("adaptation_scope") == "source_node":
                score += 1.4
            if hits[k] == 2:
                if pid in hard:
                    score += 1.2
                score += min(2, tokens[k]/3500)
                if len(q["prefix"]) >= 700:
                    score += 0.5
            score -= max(-1.2, min(1.2, (labels[n, letter]-labels[n]/n)*0.2))
            return -score, v1.hash_text("mtb/600/" + k)

        for tier in (0, 1, 2):
            ready = {k for k in pool if hits[k] == tier}
            while len(taken) < targets[source]:
                ready = {k for k in ready if feasible(k)}
                if not ready:
                    break
                k = min(ready, key=rank)
                ready.remove(k)
                q = pool[k]
                taken.append(k)
                used[q["problem_id"]] += 1
                families[q.get("family") or q["problem_id"]] += 1
                squares += q.get("method") == "restricted_squares"
                labels[len(q["options"])] += 1
                labels[len(q["options"]), q["gold"]] += 1
        require(len(taken) == targets[source], "Insufficient eligible questions " + source)
        selected.extend(sorted(taken, key=lambda k: (k not in archived, archived.get(k, 0),
                                                     v1.hash_text("mtb/release/" + k))))
    return selected


def schedule(selected):
    """Twelve source-stratified partitions with a deterministic order fixed before replication."""
    seed = fingerprint(selected.values())
    blocks = {f"main{i:02d}": [] for i in range(1, 13)}
    for source in SOURCES:
        ids = [uid for uid, q in selected.items() if group(q) == source]
        require(len(ids) % len(blocks) == 0, "Unbalanced independent partitions")
        ids.sort(key=lambda k: v1.hash_text("mtb/retest/" + seed + "/" + k))
        for offset, pool in enumerate(blocks.values()):
            pool.extend(ids[offset::len(blocks)])
    return blocks


def condition_pairs(questions):
    """Same source and actions, but a different condition changes which action is best."""
    groups = defaultdict(list)
    for q in questions:
        groups[group(q), q["problem_id"]].append(q)
    for (source, _), batch in groups.items():
        if len(batch) != 2:
            continue
        a, b = batch
        if (set(a["options"].values()) == set(b["options"].values())
                and a["options"][a["gold"]] != b["options"][b["gold"]]):
            yield source, batch


def diagnostics(items, screening, independent):
    """Use paired outcomes to show repeatability, without inferring hidden reasoning."""
    transitions = Counter()
    for uid, q in items.items():
        transitions[screening[uid].count(q["gold"]), independent[uid].count(q["gold"])] += 1
    print("Correct orders, screening -> independent (columns 0/1/2)")
    for k in range(3):
        print(f"  {k} ->", *(transitions[k, h] for h in range(3)))
    # A changed condition can require a different action even with the same choice set.
    switched = Counter()
    for source, batch in condition_pairs(items.values()):
        picks = [q["options"].get(letter) for q in batch for letter in independent[q["id"]]]
        for key in (source, "Total"):
            switched[key, "n"] += 1
            switched[key, "passed"] += all(independent[q["id"]] == q["gold"]*2 for q in batch)
            switched[key, "constant"] += None not in picks and len(set(picks)) == 1
    print("Same source and actions, different gold action; independent 4/4 and constant action")
    for key in (*SOURCES, "Total"):
        if switched[key, "n"]:
            print(f"  {key}: {switched[key, 'passed']}/{switched[key, 'n']}, "
                  f"{switched[key, 'constant']} constant")


def verify(details=False, manifest=None, verbose=True):
    params = json.loads(PLAN.read_bytes())
    require(params["model"] == "gpt-5.6-sol" and params["effort"] == "medium"
            and params["channel"] == "Codex CLI subagent", "Unexpected protocol")
    require(params["previous_sha256"] == digest(v1.MANIFEST)
            and params["responses_sha256"] == digest(LOG)
            and params["candidates_sha256"] == digest(CANDIDATES), "Modified inputs")
    prior_path = v1.STUDY / "responses.jsonl"
    require(digest(prior_path) == v1.OFFICIAL["sha256"], "Changed archive")
    agents = {r["agent"] for r in read(prior_path)}
    old = {q["id"]: q for q in v1.QUESTIONS.values()}
    official = {}
    if params["status"] in ("retesting", "complete"):
        source = manifest or OFFICIAL
        doc = json.loads(source.read_bytes())
        info = doc["evaluation"]
        require(doc["count"] == 600 and info["sha256"] == digest(LOG)
                and info["protocol_sha256"] == digest(PLAN)
                and (source.parent / info["responses"]).resolve() == LOG.resolve()
                and (source.parent / info["protocol"]).resolve() == PLAN.resolve()
                and info["models"] == {params["model"]: ["independent"]}
                and all(info[k] == params[k] for k in ("effort", "channel")), "Invalid current release")
        official = {q["id"]: q for q in read(source)}
        require(fingerprint(official.values()) == params["selection_sha256"], "Changed selection")
    else:
        require(params["status"] in ("screening", "selected") and manifest is None,
                "No completed main runs")
    new_items = check_questions(read(CANDIDATES) + [q for uid, q in official.items() if uid not in old])
    require(not (old.keys() & new_items.keys()), "Reused archived ID")
    all_items = {**old, **new_items}
    require(all(all_items[k] == q for k, q in official.items()), "Changed archived item")
    selected = official
    if params["status"] == "selected":
        selected = {uid: all_items[uid] for uid in params["selected_ids"]}
        require(len(selected) == len(params["selected_ids"]) == 600
                and fingerprint(selected.values()) == params["selection_sha256"], "Changed shortlist")
    if selected:
        prompts = {v1.hash_text(render(q, o)) for q in selected.values() for o in v1.ORDERS}
        require(len(prompts) == 1200 and set(map(group, selected.values())) == set(GROUP.values()),
                "Duplicate prompts or missing source")
    planned = schedule(selected) if selected else {}
    grouped = defaultdict(list)
    output_tokens = Counter()
    for r in read(LOG):
        grouped[r["block"]].append(r)
        if r["phase"] == "screen":
            output_tokens[r["id"]] += r["output_tokens"]
    seen = set()
    by_phase = defaultdict(dict)
    for block in params["blocks"]:
        name, phase = block["name"], block["phase"]
        require(name not in seen and name in grouped and phase in ("screen", "independent"),
                "Invalid block " + name)
        seen.add(name)
        rows = grouped[name]
        ids = list(dict.fromkeys(r["id"] for r in rows))
        require(len(ids) == block["count"] and not (by_phase[phase].keys() & set(ids)),
                "Duplicate or missing item in phase " + phase)
        frozen = datetime.fromisoformat(block["frozen_utc"])
        require(all(r["phase"] == phase and datetime.fromisoformat(r["started_utc"]) >= frozen
                    for r in rows), "Response predates freeze or is in wrong phase")
        items = {uid: all_items[uid] for uid in ids}
        require(fingerprint(items.values()) == block["sha256"], "Changed frozen block " + name)
        if phase == "independent":
            require(frozen >= datetime.fromisoformat(params["selected_utc"]), "Main run predates selection")
            require(name in planned and ids == planned[name], "Changed independent partition " + name)
        by_phase[phase].update(pairs(items, rows, agents, params))
    main = by_phase["independent"]
    require(seen == grouped.keys() and by_phase["screen"].keys() == new_items.keys()
            and main.keys() <= official.keys(), "Missing or extra records")
    if official:
        names = [b["name"] for b in params["blocks"] if b["phase"] == "independent"]
        require(names == list(planned)[:len(names)] and info["tested"] == len(main)
                and (params["status"] == "complete") == (len(main) == len(official)),
                "Inconsistent independent coverage")
    if verbose:
        show("Screening only, new candidates", new_items, by_phase["screen"], details)
    if selected:
        require(all(datetime.fromisoformat(r["started_utc"]) <= datetime.fromisoformat(params["selected_utc"])
                    for name in grouped for r in grouped[name] if r["phase"] == "screen"), "Late screening")
        old_pairs = v1.collect(prior_path, verbose=False)["main56"]
        screening = {**by_phase["screen"],
                     **{q["id"]: old_pairs[i] for i, q in v1.QUESTIONS.items()}}
        replay = choose(all_items, screening, output_tokens, params["selection"])
        require(list(selected) == replay, "Selection does not match archived screening decisions")
        if verbose:
            show("Selected subset, screening only", selected, screening, details)
            if main:
                sample = {uid: q for uid, q in official.items() if uid in main}
                title = "Official, independent" if len(sample) == 600 else f"Independent subset, {len(sample)}/600"
                show(title, sample, main, details)
                if details:
                    for label, pool in (("retained", old), ("new", new_items)):
                        subset = {uid: q for uid, q in sample.items() if uid in pool}
                        show("Independent, " + label, subset, by_phase["independent"])
                    if len(sample) == len(official):
                        diagnostics(sample, screening, main)
    return all_items, by_phase


if __name__ == "__main__":
    from check_lean_strategy import upstream, upstream_arguments

    parser = argparse.ArgumentParser(description=__doc__)
    upstream_arguments(parser)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--sources", action="store_true",
                        help="Also compare local AoPS and HLE originals with each new item's anchors")
    parser.add_argument("--proofs", action="store_true",
                        help="Check all changed-condition pairs and additional mathematical certificates")
    args = parser.parse_args()
    items, phases = verify(args.details)
    if args.goedel or args.goedel_iter1 or args.leanstral or args.paper_pdfs:
        upstream([items[uid] for uid in phases["screen"]], args)
        print("Verified supplied upstream files for new candidates.")
    if args.sources:
        from seed import check_candidates
        check_candidates(items[uid] for uid in phases["screen"])
    if args.proofs:
        from checks.challenge_certificates import verify as verify_proofs
        from checks.condition_pairs import verify as verify_pairs
        checked = verify_proofs(items[uid] for uid in phases["screen"])
        verify_pairs(condition_pairs(read(OFFICIAL)), checked)
