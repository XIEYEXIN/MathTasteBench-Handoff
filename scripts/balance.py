"""Audit the balanced fourth edition, including the discarded decisions and all three votes."""

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import json
import re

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
    require(digest(abilities.STUDY) == ann["prior_labels_sha256"]
            and abilities.digest(rubric) == ann["rubric_sha256"], "Changed protocol or baseline votes")
    reviews = ann["reviews"]
    require(reviews.keys() == new.keys(), "Review coverage")
    for uid, review in reviews.items():
        key = abilities.digest(review["reviewer"].removeprefix("review_") + "/" + uid)[:6]
        require(review["key"] == key and review["blind"] in ("A", "B", "C", "?")
                and review["decision"] in ("ok", "fix") and review["note"].strip()
                and (review["decision"] == "ok" or review.get("repairs")), "Missing audit " + uid)
        for field, before, after in review.get("repairs", []):
            require(before != after and after in new[uid][field], "Invalid repair " + uid)
    annotators = set()
    candidates = {}
    controls = {}
    for panel in ann["panels"]:
        name = panel["name"]
        require(panel["raters"] == [f"label_{name}{x}" for x in "xyz"]
                and not annotators.intersection(panel["raters"]), "Duplicate rater")
        annotators.update(panel["raters"])
        ids = [uid for block in panel["batches"] for uid in groups[block]]
        require(ids == [k for k in panel["votes"] if k in new], "Packet and screening cohort differ")
        for j, suffix in enumerate("xyz"):
            cards = packets(panel, pool, suffix)
            content = json.dumps(cards, ensure_ascii=False, separators=(",", ":"))
            require(len(cards) == len(panel["votes"])
                    and abilities.digest(content) == panel["packet_sha256"][j], "Changed inputs " + name)
        for uid, votes in panel["votes"].items():
            target = candidates if uid in new else controls
            require(len(votes) == 3 and uid not in target, "Invalid vote count " + uid)
            for a, b, text in votes:
                require(a in list(AXES) and b in list(AXES + "-") and b != a and len(text.strip()) >= 3,
                        "Invalid vote " + uid)
            letters = "".join(a for a, _, _ in votes)
            target[uid] = {"id": uid, "panel": name, "label": abilities.majority(letters), "primary": letters}
    require(candidates.keys() == new.keys(), "Unlabeled candidate")
    if verbose:
        for title, group in (("Candidates", candidates), ("Blind controls", controls)):
            reliability = abilities.agreement([x["primary"] for x in group.values()])
            print(title, Counter(x["label"] for x in group.values()), reliability)
        print("Old majorities reproduced:", sum(prior[k]["label"] == t["label"] for k, t in controls.items()),
              "/", len(controls))
    return candidates


def check_trials(plan, pool, old, new, verbose):
    """Require a different session for every item in each order and for every phase."""
    log = read(LOG)
    require((not log and "responses_sha256" not in plan) or digest(LOG) == plan["responses_sha256"],
            "Unexpected response file")
    by_block = defaultdict(list)
    for r in log:
        by_block[r["block"]].append(r)
    phases = {k: {} for k in ("screen", "confirm", "independent")}
    groups = {}
    planned = defaultdict(list)
    agents = {r["agent"] for f in (challenge.v1.STUDY / "responses.jsonl", challenge.LOG, refinement.LOG)
              for r in read(f)}
    for block in plan["blocks"]:
        name, phase, ids = block["name"], block["phase"], block["ids"]
        batch = {k: pool[k] for k in ids}
        require(name not in groups and len(batch) == len(ids) == block["count"]
                and challenge.fingerprint(batch.values()) == block["sha256"], "Changed block " + name)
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
            require(r["phase"] == phase and t >= timestr(block["frozen_utc"]) and r["seconds"] >= 0,
                    "Invalid time or phase " + name)
            if phase != "independent" and "selected_utc" in plan:
                require(t + timedelta(seconds=r["seconds"]) <= timestr(plan["selected_utc"]) + timedelta(seconds=1),
                        "Screen leaked across lock " + name)
        scores = challenge.pairs(batch, rows, agents, plan)
        require(not scores.keys() & phases[phase].keys(), "Repeated decision " + name)
        phases[phase].update(scores)
    require(not by_block and all(Counter(planned[k]) == Counter(new.keys()) for k in ("screen", "confirm")),
            "Missing, duplicate or unknown paired runs")
    for retry in plan["technical_retries"]:
        require(retry["id"] in groups[retry["block"]] and retry["order"] in challenge.v1.ORDERS,
                "Unidentified technical retry")
    if verbose:
        for phase in phases:
            scores = phases[phase]
            if scores:
                challenge.show(phase, {k: pool[k] for k in scores}, scores)
    return phases, groups


def verify(certificates=False, sources=False, verbose=True, packet=None):
    plan = json.loads(PLAN.read_bytes())
    ann = json.loads(ANN.read_bytes())
    require(plan["edition"] == 4 and plan["model"] == "gpt-5.6-sol" and plan["effort"] == "medium"
            and plan["channel"] == "Codex CLI subagent" and digest(ANN) == plan["annotations_sha256"]
            and digest(refinement.OFFICIAL) == plan["previous_sha256"], "Wrong study, model or predecessors")
    prior = read(refinement.OFFICIAL)
    base = json.loads(abilities.STUDY.read_bytes())
    abilities.validate(base, prior)
    old = {q["id"]: q for q in prior}
    new = challenge.check_questions(read(EXTRAS) + read(ADDED))
    seq = [uid for block in plan["blocks"] if block["phase"] == "screen" for uid in block["ids"]]
    require(len(new) == plan["candidate_count"] == len(seq) and not old.keys() & new.keys()
            and challenge.fingerprint(new[k] for k in seq) == plan["candidate_sha256"], "Changed candidates")
    pool = {**old, **new}
    phases, groups = check_trials(plan, pool, old, new, verbose)
    labels = check_votes(ann, base, old, new, groups, verbose)
    if packet:
        panels = {p["name"]: p for p in ann["panels"]}
        require(packet[:-1] in panels and packet[-1] in "xyz", "Unknown packet")
        print(base["rounds"]["c"]["rubric"])
        for key, values in packets(panels[packet[:-1]], pool, packet[-1]).items():
            print(key, *values, sep="\n")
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
    args = parser.parse_args()
    verify(args.certificates, args.sources, not args.packet, args.packet)
