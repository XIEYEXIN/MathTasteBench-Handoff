"""Print one seed as JSON. Offsets refer to the original, decoded Unicode fields."""
from collections import defaultdict
import argparse
from evaluate import read
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def rows(path):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            yield json.loads(line)


def check_candidates(items):
    """Match source text, excerpts and attributed adaptations in the expansion."""
    by_file = defaultdict(lambda: defaultdict(list))
    for q in items:
        if q["source"] in ("aops", "prim", "revision"):
            rec = q["source_record"]
            path = ROOT / rec["file"]
            if RAW not in path.resolve().parents:
                raise ValueError("Unexpected source file " + str(path))
            by_file[path][rec["row_zero_based"]].append(q)

    def sha(text):
        return hashlib.sha256(text.encode("utf8")).hexdigest()

    def verify(q, row, file_hash):
        rec = q["source_record"]
        src = q["source"]
        if src == "aops":
            record = row["record"]
            problem = record["metadata"]["problem"]
            key = record["metadata"]["problem_idx"]
            last = record["messages"][-1]
            fields = {"reasoning_content": last["reasoning_content"],
                      "messages[-1].content": last["content"],
                      "record.messages[-1].content": last["content"]}
            if record["uuid"] != rec["uuid"] or rec["uuid"] != q["source_record_id"]:
                raise ValueError("Wrong trajectory " + q["id"])
        else:
            problem, fields = row["question"], row
            key = row.get("id") or prim_ids.get(str(rec["row_zero_based"])) or f'prim:test:{q["source_row"]}'
            if rec.get("sha256", file_hash) != file_hash or q["source_row"] != rec["row_zero_based"]:
                raise ValueError("Wrong seed file or row " + q["id"])
            if src == "revision" and (rec["author_name"], rec["canary"]) != (row["author_name"], row["canary"]):
                raise ValueError("Missing attribution " + q["id"])
        if q["problem_id"] != key or sha(problem) != rec["problem_sha256"]:
            raise ValueError("Wrong problem " + q["id"])
        for anchor in rec.get("anchors", [rec]):
            a, b = anchor["span"] if "span" in anchor else (anchor["start"], anchor["end"])
            text = fields[anchor["field"]]
            if not (0 <= a < b <= len(text)) or text[a:b] != anchor["quote"]:
                raise ValueError("Wrong source excerpt " + q["id"])
        if "prefix_field" in q:
            field = fields[q["prefix_field"]]
            a, b = q["prefix_start_char"], q["prefix_end_char"]
            if field[a:b] != q["prefix"] or sha(q["prefix"]) != rec["prefix"]["sha256"]:
                raise ValueError("Wrong original prefix " + q["id"])

    prim_ids = json.loads((RAW / "hle_pilot/prim/revision_match.json").read_bytes())
    count = 0
    for path, positions in by_file.items():
        file_hash = hashlib.sha256(path.read_bytes()).hexdigest() if "hle_pilot" in path.parts else None
        for number, row in enumerate(rows(path)):
            for q in positions.pop(number, []):
                verify(q, row, file_hash)
                count += 1
            if not positions:
                break
        if positions:
            raise ValueError("Missing source rows in " + str(path))
    print(f"Matched {count} new AoPS and HLE items to local source text.")


def check_prefixes():
    """Rebuild each AoPS and HLE prefix using original Unicode positions."""
    questions = read(ROOT / "outputs" / "official_450.json")
    index = defaultdict(list)
    for q in questions:
        if q.get("source") in ("prim", "revision"):
            index[q["source"], q["source_row"]].append(q)
        elif "source_record_id" in q and "option_roles" in q:
            index["aops", q["source_record_id"]].append(q)

    def match(key, record):
        for q in index.pop(key, []):
            if key[0] == "aops":
                text = record["messages"][-1]["reasoning_content"]
            else:
                text = record[q["prefix_field"]]
            if text[q.get("prefix_start_char", 0):q["prefix_end_char"]] != q["prefix"]:
                raise ValueError("Prefix mismatch: " + q["id"])

    count = sum(map(len, index.values()))
    if count != 250:
        raise ValueError(f"Expected 250 original prefixes, found {count}")
    for source in ("revision", "prim"):
        for number, row in enumerate(rows(RAW / "hle_pilot" / source / "text.jsonl.gz")):
            match((source, number), row)
    for file in sorted((RAW / "nemotron_proofs_v3").glob("*.jsonl.gz")):
        for row in rows(file):
            match(("aops", row["record"]["uuid"]), row["record"])
    if index:
        raise ValueError(f"Missing source records: {list(index)}")
    print(f"Verified {count} AoPS and HLE prefixes against source records.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=["aops", "revision", "prim", "check"])
    parser.add_argument("key", nargs="?", help="AoPS trajectory UUID; HLE zero-based source_row")
    args = parser.parse_args()
    if args.source == "check":
        return check_prefixes()
    if not args.key:
        parser.error("A source key is required")
    if args.source == "aops":
        for file in sorted((RAW / "nemotron_proofs_v3").glob("*.jsonl.gz")):
            for row in rows(file):
                if row["record"]["uuid"] == args.key:
                    print(json.dumps(row, ensure_ascii=True))
                    return
    else:
        if not args.key.isdecimal():
            parser.error("source_row must be a non-negative integer")
        for index, row in enumerate(rows(RAW / "hle_pilot" / args.source / "text.jsonl.gz")):
            if index == int(args.key):
                print(json.dumps(row, ensure_ascii=True))
                return
    parser.exit(1, "Seed not found\n")


if __name__ == "__main__":
    main()
