"""Validate the frozen Sol experiment and report paired choices without calling a model."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import json
from math import comb
from pathlib import Path

from audit_studies import require
from blind_batch import digest, original_manifest_digest
from checks import paper_switch_certificates
from evaluate import ROOT, answer, read
from evaluate_paired import rotate


STUDY = ROOT / "outputs/evaluations/sol_20261219"
CONFIG = json.loads((STUDY / "protocol.json").read_bytes())
EXT = json.loads((STUDY / "extension.json").read_bytes())
REDO = json.loads((STUDY / "replication_56.json").read_bytes())
# The historical protocol names the pre-expansion path. The archived file is byte-identical.
MANIFEST = ROOT / "outputs/official_450.json"
OFFICIAL = json.loads(MANIFEST.read_bytes())["evaluation"]
QUESTIONS = dict(enumerate(read(MANIFEST), 1))
RIVALS = read(STUDY / "paper_rivals.jsonl")
PARENTS = CONFIG["paper_experiment"]["parent_numbers"]
PILOT = CONFIG["pilot"]
REMAINDER = sorted(set(QUESTIONS) - set(PILOT))
EXPECTED = {"main": QUESTIONS, "pilot": PILOT, "extension": REMAINDER,
            "control": PARENTS, "manual": PARENTS, "control62": PARENTS, "manual62": PARENTS,
            "main56": QUESTIONS, "control56": PARENTS, "manual56": PARENTS}
MODELS = {**dict.fromkeys(("main", "control", "manual"), CONFIG["model"]),
          **dict.fromkeys(("pilot", "extension", "control62", "manual62"), EXT["model"]),
          **dict.fromkeys(("main56", "control56", "manual56"), REDO["model"])}
TEMPLATES = {k: (ROOT / path).read_text(encoding="utf8") for k, path in CONFIG["templates"].items()}
ORDERS = ("original", "rotated")


def hash_text(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def group(i):
    return "AoPS" if i <= 200 else "HLE" if i <= 250 else "Lean" if i <= 350 else "Papers"


def stratum(i):
    q = QUESTIONS[i]
    return "aops" if i <= 200 else q["source"] if i <= 350 else q["method"]


def verify_design():
    require(original_manifest_digest(MANIFEST) == "1cd13e76f80754fc8e5f4e1b6e7d544f48fcf17101f77c79cdee559dcb0120bf",
            "Manifest changed since the experiment")
    require(OFFICIAL["channel"] == "Codex CLI subagent" and OFFICIAL["effort"] == CONFIG["effort"]
            and OFFICIAL["models"] == {REDO["model"]: ["main56"], CONFIG["model"]: ["main"],
                                        EXT["model"]: ["pilot", "extension"]},
            "Invalid official model or comparison arm")
    require((MANIFEST.parent / OFFICIAL["responses"]).resolve() ==
            (STUDY / "responses.jsonl").resolve(), "Unexpected official response path")
    require(len(QUESTIONS) == CONFIG["questions"] == 450, "Unexpected manifest size")
    require(digest(STUDY / "protocol.json") == EXT["previous_protocol_sha256"] and
            digest(STUDY / "paper_rivals.jsonl") == EXT["rivals_sha256"], "Protocol changed")
    require(EXT["model"] == CONFIG["pilot_model"] and EXT["effort"] == CONFIG["effort"] and
            REDO["model"] == "gpt-5.6-sol" and REDO["effort"] == CONFIG["effort"],
            "Model or reasoning effort changed")
    require({a: len(items)*2 for a, items in EXPECTED.items()} ==
            {**EXT["expected_agents"], **REDO["expected_agents"]}, "Inconsistent job counts")
    require(REDO["same_prompts_as"] == {"main56": "main", "control56": "control", "manual56": "manual"},
            "Unexpected replication arms")
    selected, used = [], set()
    for source, quota in CONFIG["pilot_quota"].items():
        ranked = sorted((hash_text("MTB-450-SOL-v1/" + q["id"]), i)
                        for i, q in QUESTIONS.items() if stratum(i) == source)
        for _, i in ranked:
            pid = QUESTIONS[i]["problem_id"]
            if pid not in used:
                selected.append(i)
                used.add(pid)
                quota -= 1
                if quota == 0:
                    break
        require(quota == 0, source)
    require(sorted(selected) == PILOT and len(PILOT) == 36, "Pilot changed")
    require([r["parent"] for r in RIVALS] == PARENTS and
            len({QUESTIONS[i]["problem_id"] for i in PARENTS}) == 16, "Unexpected parents")
    for row in RIVALS:
        q = QUESTIONS[row["parent"]]
        replacements = row["replacements"]
        require(q["method"] == "paper_obstruction" and q["id"] == row["id"], "Wrong paper")
        require(set(replacements) == set(q["options"]) - {q["gold"]} and
                len(set(replacements.values()) | set(q["options"].values())) == 5 and
                all(replacements.values()) and row["evidence"], row["id"])
        # Nine parents have executable tests for all three options. The other seven
        # use the arguments in paper_rivals.jsonl and the official evidence.
        if "condition" in q:
            check = getattr(paper_switch_certificates, q["family"])
            actions = variant("manual", row["parent"])["options"]
            wins = [k for k, v in actions.items() if check(q["condition"], v)[0]]
            require(wins == [q["gold"]], "Changed winner " + row["id"])


def variant(arm, i):
    q = QUESTIONS[i]
    if arm.startswith("manual"):
        changes = RIVALS[PARENTS.index(i)]["replacements"]
        return dict(q, options={**q["options"], **changes})
    return q


def render(q, i, order):
    if order == "rotated":
        q = rotate(q)
    template = TEMPLATES["1-250" if i <= 250 else "251-450"]
    return CONFIG["instruction"] + template.format(
        problem=q["problem"], prefix=q["prefix"], option_labels="".join(q["options"]),
        options_text="\n\n".join(k + ". " + v for k, v in q["options"].items()))


@lru_cache(maxsize=None)
def prompt_hash(manual, i, order):
    q = variant("manual" if manual else "main", i)
    return hash_text(render(q, i, order))


def verify_prompts(plan, arms):
    jobs = {}
    for arm, tag in arms:
        manual = arm.startswith("manual")
        for i in EXPECTED[arm]:
            n = 451 + PARENTS.index(i) if manual else i
            for j, order in enumerate(ORDERS):
                jobs[f"{tag}_{n:03}_{j}"] = prompt_hash(manual, i, order)
    fingerprint = hash_text(json.dumps(jobs, sort_keys=True, separators=(",", ":")))
    require(fingerprint == plan["new_prompts_sha256"], plan["model"] + " prompt set changed")


def restored(q, original, rotated):
    # Express both choices using the original labels, even for the one BA item.
    trans = {text: label for label, text in q["options"].items()}
    mapping = {label: trans[text] for label, text in rotate(q)["options"].items()}
    return (original or "?") + mapping.get(rotated, "?")


def load_history():
    doc = json.loads(MANIFEST.read_bytes())
    index = {q["id"]: i for i, q in QUESTIONS.items()}
    pairs = {}
    for part in doc["question_files"]:
        for file in part["historical_gpt_5_6_sol_results"]:
            for row in read(MANIFEST.parent / file):
                if row["id"] in part.get("exclude_ids", []):
                    continue
                i = index[row["id"]]
                require(i not in pairs, "Duplicate historical row")
                q = QUESTIONS[i]
                pairs[i] = restored(q, row["first_prediction"], row["second_prediction"])
                require((pairs[i] == q["gold"]*2) == row["both_correct"], "Historical score mismatch")
    require(pairs.keys() == QUESTIONS.keys(), "Incomplete historical results")
    return pairs


def collect(path, partial=False, verbose=True):
    verify_design()
    require(path.is_file(), f"Missing responses file {path}")
    verify_prompts(EXT, (("extension", "s62"), ("control62", "r62"), ("manual62", "v62")))
    verify_prompts(REDO, (("main56", "s56"), ("control56", "r56"), ("manual56", "v56")))
    # The published log is append-only. Custom inputs may have a different row order.
    if path.resolve() == (STUDY / "responses.jsonl").resolve():
        require(digest(path) == OFFICIAL["sha256"], "Official response log changed")
        require(REDO["baseline_agents"] == sum(EXT["expected_agents"].values()), "Baseline size")
        with path.open("rb") as stream:
            previous = b"".join(stream.readline() for _ in range(REDO["baseline_agents"]))
        require(hashlib.sha256(previous).hexdigest() == REDO["baseline_responses_sha256"],
                "Previously published responses changed")
    agents, raw = set(), {}
    for row in read(path):
        arm, i, order = row["arm"], row["number"], row["order"]
        require(arm in MODELS and i in EXPECTED[arm] and order in ORDERS, "Outside protocol")
        q = variant(arm, i)
        require(row["id"] == q["id"] and row["model"] == MODELS[arm]
                and row["effort"] == CONFIG["effort"], "Metadata mismatch")
        require(len(row["agent"]) == 24 and row["agent"] not in agents, "Agent missing or reused")
        agents.add(row["agent"])
        require(row["prompt_sha256"] == prompt_hash(arm.startswith("manual"), i, order),
                "Prompt mismatch")
        key = (arm, i, order)
        require(key not in raw, "Repeated response")
        raw[key] = answer(row["raw"], "".join(q["options"]))
    pairs = {arm: {} for arm in EXPECTED}
    for arm, indices in EXPECTED.items():
        for i in indices:
            if partial and any((arm, i, o) not in raw for o in ORDERS):
                continue
            require(all((arm, i, o) in raw for o in ORDERS), f"Missing {arm} {i}")
            pairs[arm][i] = restored(variant(arm, i), *(raw[arm, i, o] for o in ORDERS))
    if verbose:
        print("Verified", len(agents), "agents;", sum(v is None for v in raw.values()), "unparsed.")
    return pairs


def hits(i, pair):
    return pair.count(QUESTIONS[i]["gold"])


def percent(passed, total):
    # Report one decimal place, half up, including 5/16 in the historical series.
    return f"{((2000 * passed + total) // (2 * total)) / 10:.1f}%"


def stats(name, pairs, subset):
    subset = list(subset)
    if not subset:
        return
    n = len(subset)
    bins = Counter(hits(i, pairs[i]) for i in subset)
    repeat_wrong = sum(pairs[i][0] == pairs[i][1] and "?" not in pairs[i] and
                       not hits(i, pairs[i]) for i in subset)
    print(f"{name:26} {bins[2]}/{n} ({percent(bins[2], n)})  single {2*bins[2]+bins[1]}/{2*n}"
          f"  split {bins[1]}  same wrong {repeat_wrong}")


def compare(label, a, b, indices):
    counts = Counter((hits(i, a[i]) == 2, hits(i, b[i]) == 2) for i in indices)
    x, y = counts[True, False], counts[False, True]
    # Use the exact matched test only in the one-question-per-source substudies.
    note = ""
    if len({QUESTIONS[i]["problem_id"] for i in indices}) == len(indices):
        n = x + y
        if n:
            p = min(1, 2 * sum(comb(n, k) for k in range(min(x, y) + 1)) / (2**n))
            note = "exact two-sided p=%.4g" % p
        else:
            note = "no discordant pairs"
    print(label, "both / only left / only right / neither", counts[True, True],
          x, y, counts[False, False], note)


def paper_breakdown(data):
    # Twenty-four papers have three conditions each. Do not treat these as
    # separate papers when averaging, or count incomplete families as failed.
    sources = defaultdict(list)
    for i in range(351, 451):
        sources[QUESTIONS[i]["problem_id"]].append(i)
    if not set(range(351, 451)) <= data.keys():
        return
    require(Counter(map(len, sources.values())) == {1: 28, 3: 24}, "Unexpected paper families")
    for g in ("paper_obstruction", "paper_node_constructed"):
        groups = [v for v in sources.values() if stratum(v[0]) == g]
        require(all(stratum(i) == g for v in groups for i in v), "Mixed construction")
        counts = [(sum(hits(i, data[i]) == 2 for i in v), len(v)) for v in groups]
        mean = sum(x/n for x, n in counts) / len(groups)
        triples = Counter(x for x, n in counts if n == 3)
        print(g, f"mean by paper {mean:.1%} ({len(groups)} papers)",
              "triples with 0/1/2/3 passes", [triples[i] for i in range(4)])
        for items, (passed, n) in zip(groups, counts):
            if n == 3 and passed == 0:
                print("No condition passed", QUESTIONS[items[0]]["family"], items)


def report_official(path, details=False):
    """Score only the 450 official items from the three Codex medium runs."""
    require(digest(path) == digest(MANIFEST), "Expected the official question manifest")
    results = collect(path.parent / OFFICIAL["responses"])
    classify = stratum if details else group
    for model, arms in OFFICIAL["models"].items():
        data = {i: pair for arm in arms for i, pair in results[arm].items()}
        require(data.keys() == QUESTIONS.keys() and sum(len(results[a]) for a in arms) == 450,
                "Missing or overlapping official pairs for " + model)
        print(OFFICIAL["channel"], model, OFFICIAL["effort"])
        groups = defaultdict(list)
        for i in QUESTIONS:
            groups[classify(i)].append(i)
        for label, indices in groups.items():
            stats(label, data, indices)
        stats("official " + model, data, QUESTIONS)


def historical_channels(hist, redo):
    """Match each AoPS item to its original evaluation channel, keeping that split fixed."""
    parts = json.loads(MANIFEST.read_bytes())["question_files"]
    index = {q["id"]: i for i, q in QUESTIONS.items() if group(i) == "AoPS"}
    groups = defaultdict(list)
    for part in parts:
        if part.get("group") == "aops":
            for file in part["historical_gpt_5_6_sol_results"]:
                for row in read(MANIFEST.parent / file):
                    groups[row["channel"]].append(index[row["id"]])
    require(sorted(i for ids in groups.values() for i in ids) == sorted(index.values()),
            "Incomplete AoPS channel split")
    for channel, ids in sorted(groups.items()):
        old = sum(hits(i, hist[i]) == 2 for i in ids)
        new = sum(hits(i, redo[i]) == 2 for i in ids)
        print(f"AoPS originally via {channel}: {old}/{len(ids)} historical, {new}/{len(ids)} rerun")


def report(results):
    hist = load_history()
    first, second = results["main"], {**results["pilot"], **results["extension"]}
    redo = results["main56"]
    models = [(MODELS["main56"], redo), (MODELS["main"], first), (MODELS["pilot"], second)]
    print("Official runs:", OFFICIAL["channel"], OFFICIAL["effort"])
    for name, data in models + [("historical 5.6", hist)]:
        if data is hist:
            print("Historical comparison only (mixed channels and batch sizes)")
        stats(name, data, data)
        for fn in (group, stratum):
            for g in dict.fromkeys(map(fn, sorted(data))):
                stats(g, data, (i for i in data if fn(i) == g))
        paper_breakdown(data)
    for label, items in (("all", QUESTIONS), ("pilot", PILOT), ("extension", REMAINDER)):
        if set(items) <= first.keys() & second.keys():
            if label != "all":
                for name, data in models:
                    if set(items) <= data.keys():
                        stats(label + " " + name, data, items)
            compare(label + " 6 vs 6.2", first, second, items)
    if first.keys() == second.keys() == QUESTIONS.keys():
        failed = [i for i in first if max(hits(i, first[i]), hits(i, second[i])) < 2]
        print("Neither passed", failed)
        print("Same non-gold choice (historical 5.6, 6, 6.2)",
              [i for i in failed if "?" not in hist[i] + first[i] + second[i]
               and len(set(hist[i] + first[i] + second[i])) == 1])
        if redo.keys() == QUESTIONS.keys():
            compare("historical vs rerun 5.6", hist, redo, QUESTIONS)
            historical_channels(hist, redo)
            compare("5.6 vs 6", redo, first, QUESTIONS)
            compare("5.6 vs 6.2", redo, second, QUESTIONS)
            print("None of the three passed", [i for i in failed if hits(i, redo[i]) < 2])
            print("Same non-gold choice (fresh 5.6, 6, 6.2)",
                  [i for i in failed if "?" not in redo[i] + first[i] + second[i]
                   and len(set(redo[i] + first[i] + second[i])) == 1])
    for (name, main), suffix in zip(models, ("56", "", "62")):
        control, manual = results["control" + suffix], results["manual" + suffix]
        if len(control) != len(PARENTS) or len(manual) != len(PARENTS):
            continue
        print(name, "paper comparison")
        stats("fresh originals", control, PARENTS)
        stats("replaced rivals", manual, PARENTS)
        compare("original vs manual", control, manual, PARENTS)
        if set(PARENTS) <= main.keys():
            stats("main on parents", main, PARENTS)
            compare("main vs repeat", main, control, PARENTS)
        print("No. gold main control manual (restored labels)")
        for i in PARENTS:
            print(i, QUESTIONS[i]["gold"], main.get(i, "--"), control[i], manual[i])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--responses", type=Path, default=STUDY / "responses.jsonl")
    parser.add_argument("--partial", action="store_true", help="Development only. Skip unmatched pairs.")
    args = parser.parse_args()
    report(collect(args.responses, args.partial))
