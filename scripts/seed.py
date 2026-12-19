"""Print one seed as JSON. Offsets refer to the original, decoded Unicode fields."""
from collections import defaultdict
import argparse
from evaluate import read
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def rows(path):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            yield json.loads(line)


def check_prefixes():
    """Rebuild each AoPS and HLE prefix using original Unicode positions."""
    questions = read(ROOT / "outputs" / "official.json")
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
