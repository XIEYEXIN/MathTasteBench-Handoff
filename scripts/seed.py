"""Print one seed as JSON. Offsets refer to the original, decoded Unicode fields."""
import argparse
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def rows(path):
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            yield json.loads(line)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=["aops", "revision", "prim"])
    parser.add_argument("key", help="AoPS trajectory UUID; HLE zero-based source_row")
    args = parser.parse_args()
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
