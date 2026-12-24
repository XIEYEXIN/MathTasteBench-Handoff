"""Replay anonymized packets and scores, optionally checking the upstream Lean archives and paper PDFs."""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path

from blind_batch import digest
from evaluate import ROOT, answer, read
from evaluate_paired import pair_result, rotate
from lean_detour_source import render

OFFICIAL = ROOT / "outputs" / "official"
EXTRAS = ROOT / "outputs" / "extras"
BATCHES = (OFFICIAL / "lean", OFFICIAL / "papers", EXTRAS / "lean_strategy", EXTRAS / "paper_strategy")
PROMPT = ROOT / "prompts" / "trajectory.md"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(s):
    return hashlib.sha256(s.encode("utf8")).hexdigest()


def verify_source(q, messages):
    trace = render(messages)
    ref, anchor = q["source_record"], q["anchor"]
    a, b = anchor["start"], anchor["end"]
    require(0 <= a < b <= len(trace) and trace[a:b] == anchor["quote"]
            and sha(trace) == ref["trajectory_sha256"] and sha(trace[:b]) == ref["prefix_sha256"]
            and trace[:a].count("\n── message ") - 1 == ref["message"], q["id"] + " upstream mismatch")
    for step in ref.get("related_steps", []):
        start, end = step["start"], step["end"]
        require(0 <= start < end <= len(trace) and trace[start:end] == step["quote"]
                and trace[:start].count("\n── message ") - 1 == step["message"],
                q["id"] + " related step mismatch")


def upstream(qs, args):
    for config, parquet in (("iter2", args.goedel), ("iter1", args.goedel_iter1)):
        if parquet is None:
            continue
        import pyarrow.parquet as pq
        wanted = collections.defaultdict(list)
        for q in qs:
            if q["source"] == "goedel" and q["source_record"]["config"] == config:
                wanted[q["source_record"]["row"]].append(q)
        i = 0
        for batch in pq.ParquetFile(parquet).iter_batches(batch_size=64):
            for row in [n for n in wanted if i <= n < i + len(batch)]:
                r = batch.slice(row-i, 1).to_pylist()[0]
                for q in wanted.pop(row):
                    require(r["segments"] == 1 and all(
                        r[k] == q["source_record"][k] for k in
                        ("key", "task_id", "run", "copy", "segment", "group_id")
                    ), q["id"] + " source mismatch")
                    verify_source(q, r["messages"])
            i += len(batch)
            if not wanted:
                break
        require(not wanted, f"Missing Goedel {config} rows")
    for q in qs:
        if q["source"] != "arxiv":
            continue
        ref = q["source_record"]
        version = ref["arxiv"]
        require(re.fullmatch(r"\d{4}\.\d{4,5}v[1-9]\d*", version)
                and q["problem_id"] == "arxiv/" + version.split("v")[0]
                and q["method"] in {"paper_obstruction", "paper_node_constructed"}
                and ref["title"] and ref["authors"] and ref["pages"] and min(ref["pages"]) >= 1
                and ref["locator"] and ref["paper_evidence"] and ref["adaptation"]
                and ref["url"] == f"https://arxiv.org/pdf/{version}#page={ref['pages'][0]}"
                and re.fullmatch(r"[0-9a-f]{64}", ref["pdf_sha256"]), q["id"] + " paper metadata")
        if args.paper_pdfs:
            pdf = args.paper_pdfs / (version + ".pdf")
            if not pdf.exists():
                pdf = args.paper_pdfs / (version.split("v")[0] + ".pdf")
            require(digest(pdf) == ref["pdf_sha256"], f"{pdf}: source PDF mismatch")
    if args.leanstral:
        for q in qs:
            if q["source"] != "leanstral":
                continue
            ref = q["source_record"]
            d = args.leanstral / ref["path"]
            for name, expected in ref["sha256"].items():
                require(digest(d / name) == expected, q["id"] + " " + name)
            meta = json.loads((d / "metadata.json").read_bytes())
            require(meta["compile_ok"] and meta["verdict"] == "PASS"
                    and meta["token_budget"] == ref["budget"] and meta["attempt"] == ref["attempt"],
                    q["id"] + " verdict mismatch")
            verify_source(q, read(d / "vibe_stream.jsonl"))


def check(folder, agents, run_name="eval"):
    path = folder / "questions.jsonl"
    if not path.exists():
        path = folder / "questions.json"
    qs = read(path)
    by_id = {q["id"]: q for q in qs}
    require(len(qs) == len(by_id) > 0, "Duplicate or missing questions")
    diagnostic = folder.name == "paper11" and folder.parent.name == "paper_strategy"
    if diagnostic:
        cells = {(f"ps_paper09{suffix}_valley", arm) for suffix in "abc"
                 for arm in ("control", "hidden", "counts", "near")}
        require(len(qs) == len(cells) and {(q["diagnostic_of"], q["probe"]) for q in qs} == cells
                and {q["problem_id"] for q in qs} == {"arxiv/2612.20699"}, "Incomplete diagnostic")
    else:
        require(len(qs) == len({q["problem_id"] for q in qs}), "Duplicate source")
    for q in qs:
        require(q["prefix"] == q["state"] + "\n\n" + q["local_goal"]
                and q["gold"] in q["options"] and "".join(q["options"]) in ("AB", "ABC")
                and len(set(q["options"].values())) == len(q["options"]) and q["preference_evidence"],
                q["id"] + " question fields")
    run = folder / run_name
    manifest = json.loads((run / "freeze.json").read_bytes())
    require(digest(path) == manifest["questions_sha256"] and digest(PROMPT) == manifest["prompt_sha256"],
            str(folder) + " changed after freezing")
    pub = collections.defaultdict(str)
    template = PROMPT.read_text(encoding="utf8")
    seen = {}
    packet_agents = {}
    results = run / "results"
    rows = read(results / "responses.jsonl")
    require(len(rows) == len(manifest["keys"]) == 2*len(qs), "Missing responses")
    require(set(r["key"] for r in rows) == set(manifest["keys"]), "Unknown key")
    for r in rows:
        key = r["key"]
        meta = manifest["keys"][key]
        q = by_id[r["id"]]
        require(r["order"] in ("original", "rotated"), "Bad order")
        v = q if r["order"] == "original" else rotate(q)
        pair = (r["id"], r["order"])
        packet = r["packet"]
        labels = "".join(v["options"])
        prompt = template.format(problem=q["problem"], prefix=q["prefix"], option_labels=labels,
                                 options_text="\n\n".join(k + ". " + s for k, s in v["options"].items()))
        pub[packet] += json.dumps(dict(key=key, prompt=prompt), ensure_ascii=False) + "\n"
        require(pair not in seen and all(r[k] == meta[k] for k in ("id", "order", "packet", "gold"))
                and r["model"] == "gpt-5.6-sol" and r["effort"] == "medium" and r["status"] == "success"
                and r["gold"] == v["gold"] and answer(r["raw"], labels) == r["prediction"]
                and r["correct"] == (r["prediction"] == v["gold"]), "Invalid response " + key)
        seen[pair] = r
        require(r["agent"] and packet_agents.setdefault(packet, r["agent"]) == r["agent"], "Mixed packet")
    require({p: sha(s) for p, s in pub.items()} == manifest["packets"], "Packet digest mismatch")
    if diagnostic:
        require(len(pub) == len(rows), "A diagnostic evaluator saw more than one question")
    assigned = set(packet_agents.values())
    require(len(assigned) == len(pub) and not agents.intersection(assigned), "Reused evaluator ID")
    agents.update(assigned)
    pairs = []
    for q in qs:
        a, b = (seen[q["id"], order] for order in ("original", "rotated"))
        require(a["packet"] != b["packet"], "Both orders in one packet")
        pairs.append(pair_result(q, a, b))
    require(pairs == read(results / "paired_predictions.jsonl"), "Scores changed")
    total = len(qs)
    passed = sum(r["both_correct"] for r in pairs)
    once = sum(r["both_parsed"] and r["first_correct"] != r["second_correct"] for r in pairs)
    parsed = sum(r["both_parsed"] for r in pairs)
    summary = json.loads((results / "summary.json").read_bytes())
    require(summary == dict(questions=total, original_and_rotated_responses=2*total,
            model="gpt-5.6-sol", effort="medium", both_correct=passed,
            exactly_one_correct_both_parsed=once, both_wrong_both_parsed=parsed-once-passed,
            pairs_with_parse_failure=total-parsed, pass_rate=passed/total,
            questions_sha256=digest(path), prompt_sha256=digest(PROMPT)), "Summary mismatch")
    label = folder.name if run_name == "eval" else f"{folder.name}/{run_name}"
    print(f"{label}: {passed}/{total} both, {once} split, {parsed-passed-once} both wrong, "
          f"{total-parsed} unparsed, {len(assigned)} packet IDs")
    return qs


def upstream_arguments(parser):
    parser.add_argument("--goedel", type=Path, help="Path to the pinned iter2/train.parquet (needs PyArrow)")
    parser.add_argument("--goedel-iter1", type=Path, help="Path to the pinned iter1/train.parquet (needs PyArrow)")
    parser.add_argument("--leanstral", type=Path, help="Root of the pinned Leanstral repository")
    parser.add_argument("--paper-pdfs", type=Path, help="Directory of original arXiv PDFs named ID[vN].pdf")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    upstream_arguments(parser)
    parser.add_argument("runs", nargs="*", help="Batch names, default all scored batches")
    args = parser.parse_args()
    indexed = {p.parent.parent.parent.name: p.parent.parent.parent
               for root in BATCHES for p in root.glob("*/eval/results/summary.json")}
    if set(args.runs) - indexed.keys():
        parser.error("Unknown batch name")
    runs = [indexed[name] for name in (args.runs or sorted(indexed))]
    require(runs, "No scored batches")
    agents, unique = set(), {}
    for folder in runs:
        stages = ["eval"]
        if (folder / "replication/results/summary.json").is_file():
            stages.append("replication")
        for stage in stages:
            for q in check(folder, agents, stage):
                require(unique.setdefault(q["id"], q) == q, "Question ID reused with different content")
    upstream(unique.values(), args)
    print(f"Checked {len(unique)} distinct items and {len(agents)} evaluator IDs.")
