"""Audit screening, replication and paper condition changes without running a model."""
from collections import Counter, defaultdict
from fractions import Fraction
from csv import DictReader
import re
import json
from statistics import median

from blind_batch import digest
from evaluate import ROOT, read
from evaluate_paired import rotate

OFFICIAL = ROOT / "outputs" / "official"
EXTRAS = ROOT / "outputs" / "extras"
SCREENS = EXTRAS / "lean_strategy"
BASE = OFFICIAL / "papers"


def location(release):
    if release == "paper20":
        return BASE / release
    if release == "challenge":
        return SCREENS / release
    return OFFICIAL / "lean" / release


def require(ok, message):
    if not ok:
        raise ValueError(message)


def answers(q, pair):
    """Compare the choices by mathematical content, accounting for the rotation."""
    letters = [pair["first_prediction"], pair["second_prediction"]]
    require(pair["id"] == q["id"] and pair["both_parsed"], q["id"] + " incomplete")
    choices = list(q["options"].values())
    labels = list(q["options"])
    restored = labels[choices.index(rotate(q)["options"][letters[1]])]
    canonical = [letters[0], restored]
    correct = [letter == q["gold"] for letter in canonical]
    require(correct == [pair["first_correct"], pair["second_correct"]], "Scoring mismatch")
    return dict(letters=letters, original_labels=canonical, correct=correct,
                n_correct=sum(correct), same_choice=canonical[0] == canonical[1])


def summarize(items, stage):
    rows = [q[stage] for q in items]
    bins = Counter(r["n_correct"] for r in rows)
    return dict(
        questions=len(rows), both_correct=bins[2], one_correct=bins[1], both_wrong=bins[0],
        paired_accuracy=bins[2]/len(rows),
        original_correct=sum(r["correct"][0] for r in rows),
        rotated_correct=sum(r["correct"][1] for r in rows),
        correct_responses=2*bins[2]+bins[1],
        same_letter=sum(r["letters"][0] == r["letters"][1] for r in rows),
        same_choice=sum(r["same_choice"] for r in rows),
        same_wrong_choice=sum(r["same_choice"] and not r["n_correct"] for r in rows),
    )


def load_stage(d, run="eval"):
    path = d / "questions.jsonl"
    if not path.exists():
        path = d / "questions.json"
    pairs = {r["id"]: r for r in read(d / run / "results/paired_predictions.jsonl")}
    qs = read(path)
    require(len(qs) == len(pairs) and set(pairs) == {q["id"] for q in qs}, str(d))
    frozen = json.loads((d / run / "freeze.json").read_bytes())
    require(digest(path) == frozen["questions_sha256"], "Changed question file")
    return [(q, answers(q, pairs[q["id"]])) for q in qs]


def stability(before, after, stage):
    """Compare two paired runs on exactly the same questions in the same order."""
    require(len(before) == len(after), "Wrong replication size")
    matrix = [[0] * 3 for _ in range(3)]
    stable_errors = []
    for (q, first), second in zip(before, after):
        require(q["id"] == second["id"], "Question misalignment")
        last = second[stage]
        matrix[first["n_correct"]][last["n_correct"]] += 1
        if first["n_correct"] == 0 and len(set(first["original_labels"] + last["original_labels"])) == 1:
            stable_errors.append(q["id"])
    return dict(
        rows="correct responses at first retest (0, 1, 2)",
        columns="correct responses at second retest (0, 1, 2)",
        matrix=matrix, passed_both_runs=matrix[2][2], lost_pass=sum(matrix[2][:2]),
        gained_pass=matrix[0][2] + matrix[1][2], same_distractor_four_times=stable_errors,
    )


def length_diagnostics(questions):
    """Post hoc length-only controls. Ties are uniform, with optional sharing across orders."""
    n = len(questions)
    groups = [sorted(map(len, q["options"].values())) for q in questions]
    result = dict(questions=n, median_prefix_characters=median(len(q["prefix"]) for q in questions),
                  all_equal=sum(len(set(row)) == 1 for row in groups),
                  any_tie=sum(len(set(row)) < 3 for row in groups),
                  iid_uniform_expected_passes=n/9, shared_uniform_expected_passes=n/3)
    for index, name in enumerate(["shortest", "middle", "longest"]):
        probabilities = []
        matches = unique = 0
        for q, row in zip(questions, groups):
            target = row[index]
            correct = len(q["options"][q["gold"]]) == target
            ties = row.count(target)
            unique += ties == 1
            matches += correct and ties == 1
            probabilities.append(Fraction(int(correct), ties))
        result[name] = dict(unique=unique, correct_when_unique=matches,
                            expected_passes_independent_ties=float(sum(p*p for p in probabilities)),
                            expected_passes_shared_ties=float(sum(probabilities)))
    return result


def compare(release):
    directory = location(release)
    current = load_stage(directory)
    prior, replicate = [], []
    stages = ["screen", "retest"]
    if release == "challenge60":
        prior = load_stage(SCREENS / "challenge")
        replicate = load_stage(directory, "replication")
        stages.append("replication")
        require(len(current) == 60 and len(prior) == 50, "Wrong cohort size")
        require([q for q, _ in prior] == [q for q, _ in current[:50]], "Changed original 50")
        require((directory / "questions.jsonl").read_bytes().startswith(
                (SCREENS / "challenge/questions.jsonl").read_bytes()), "Original 50 bytes changed")
    screened, versions = {}, []
    prompts = set()
    evaluators = set()
    # Later screens must never change the denominator of a published run.
    if release == "paper20":
        batches = [EXTRAS / "paper_strategy" / f"paper{i:02d}" for i in range(1, 6)]
    else:
        numbers = range(24, 32) if release == "extension40" else range(1, 24)
        batches = [SCREENS / f"r{i:02d}" for i in numbers]
    all_runs = [d / "eval" for d in batches + ([SCREENS / "challenge"] if prior else []) + [directory]]
    if prior:
        all_runs.append(directory / "replication")
    keys = set()
    for run in all_runs:
        d = run.parent
        if d in batches:
            for q, pair in load_stage(d):
                require(q["id"] not in screened, "Repeated screen ID")
                screened[q["id"]] = (q, pair)
                versions.append(dict(screen=pair))
        manifest = json.loads((run / "freeze.json").read_bytes())
        require(not keys.intersection(manifest["keys"]), "Reused anonymous key")
        keys.update(manifest["keys"])
        prompts.add(manifest["prompt_sha256"])
        names = {r["agent"] for r in read(run / "results/responses.jsonl")}
        require(not evaluators.intersection(names) and len(names) == len(manifest["packets"]),
                "Reused packet context")
        evaluators.update(names)
    require(len(prompts) == 1, "Mixed prompt versions")
    items = []
    for index, (q, retest) in enumerate(current):
        s, screen = screened[q["screen_id"]]
        for field in ("problem_id", "problem", "prefix", "state", "local_goal", "gold",
                      "options", "method", "source", "source_record", "anchor"):
            if field != "anchor" or q["source"] != "arxiv":
                require(s[field] == q[field], f"{q['id']} changed {field}")
        require(list(s["options"]) == list(q["options"]) == list("ABC"), "Order changed")
        require((s["preference_evidence"] != q["preference_evidence"]) == bool(q.get("evidence_revision")),
                "Undocumented evidence revision")
        items.append(dict(id=q["id"], screen_id=s["id"], source=q["source"], subject=q["subject"],
                          scope=q["scope"], gold=q["gold"], screen=screen, retest=retest))
        if replicate:
            copy, repeated = replicate[index]
            require(q == copy, "Replication used different content")
            items[-1]["replication"] = repeated
    require(len(items) == len({q["problem_id"] for q, _ in current}), "Duplicate source problem")
    if release == "paper20":
        latest = {q["problem_id"]: q["id"] for q, _ in screened.values()}
        require([item["screen_id"] for item in items] == list(latest.values()),
                "Expected the latest version for each paper in first-seen order")
    if release == "extension40":
        chosen = {item["screen_id"] for item in items}
        require(len(chosen) == 40 and all(pair["n_correct"] == 2 or key in chosen
                for key, (_, pair) in screened.items()), "Extension selection changed")

    def comparison(group):
        return {key: summarize(group, key) for key in stages}

    strata = {}
    for field in ("source", "subject", "scope", "gold"):
        strata[field] = {v: comparison([r for r in items if r[field] == v])
                         for v in sorted({r[field] for r in items})}
    strata["screen_correct"] = {str(i): summarize(group, "retest") for i in (0, 1, 2)
                                if (group := [r for r in items if r["screen"]["n_correct"] == i])}
    by_position = {}
    if replicate:
        strata["replication_by_screen_correct"] = {
            str(i): summarize([r for r in items if r["screen"]["n_correct"] == i], "replication")
            for i in (0, 1, 2)}
    for stage in stages:
        counts, hits, picks = Counter(), Counter(), Counter()
        for q in items:
            shifted = "BCA"["ABC".index(q["gold"])]
            for pos, label in enumerate((q["gold"], shifted)):
                counts[label] += 1
                hits[label] += int(q[stage]["correct"][pos])
                picks[q[stage]["letters"][pos]] += 1
        by_position[stage] = {k: dict(gold=counts[k], picked=picks[k], correct=hits[k]) for k in "ABC"}
    report = dict(
        questions_sha256=digest(directory / "questions.jsonl"), prompt_sha256=next(iter(prompts)),
        screening_batches=len(batches), screened_problems=len({q["problem_id"] for q, _ in screened.values()}),
        all_screened_versions=summarize(versions, "screen"), selected=comparison(items),
        groups=strata, position_counts=by_position, items=items,
    )
    if prior or release in ("extension40", "paper20"):
        report["length_diagnostics"] = length_diagnostics([q for q, _ in current])
    if prior:
        shared, added = items[:len(prior)], items[len(prior):]
        require(all(r["screen"]["n_correct"] == 2 and r["source"] == "leanstral"
                    and r["subject"] != "inequalities" for r in added), "Unexpected additional item")
        report["cohorts"] = dict(shared50=comparison(shared), added10=comparison(added))
        report["replication_on_shared50"] = stability(prior, shared, "retest")
        report["replication_on_full60"] = stability(current, items, "replication")
    return report


def full_comparison():
    """Keep the two historical primary tests separate from the mixed 100-item test."""
    folder = location("full100")
    current = load_stage(folder)
    primary = load_stage(location("challenge60")) + load_stage(location("extension40"))
    questions = [q for q, _ in current]
    require(len(current) == len({q["problem_id"] for q in questions}) == 100, "Wrong Lean cohort")
    require(questions == [q for q, _ in primary], "Changed split cohort")
    require(read(ROOT / "outputs" / "official_450.json")[250:350] == questions, "Changed official ordering")
    first, extra = compare("challenge60"), compare("extension40")
    parts = first["items"] + extra["items"]
    freeze = json.loads((folder / "eval/freeze.json").read_bytes())
    require(freeze["prompt_sha256"] == first["prompt_sha256"] == extra["prompt_sha256"],
            "Changed mixed-run template")
    items = []
    for (q, paired), part in zip(current, parts):
        require(q["id"] == part["id"], "Misaligned cohort")
        item = {k: part[k] for k in ("id", "screen_id", "source", "subject", "scope", "gold", "screen")}
        item.update(primary=part["retest"], mixed=paired)
        items.append(item)

    def comparison(group):
        return {key: summarize(group, key) for key in ("screen", "primary", "mixed")}

    groups = {field: {v: comparison([q for q in items if q[field] == v])
                      for v in sorted({q[field] for q in items})}
              for field in ("source", "subject", "scope", "gold")}

    def screening_class(item):
        pair = item["screen"]
        if pair["n_correct"]:
            return "both_correct" if pair["n_correct"] == 2 else "one_correct"
        return "same_distractor" if pair["same_choice"] else "different_distractors"

    groups["screen_pattern"] = {}
    for label in sorted({screening_class(q) for q in items}):
        cohort = [q for q in items if screening_class(q) == label]
        groups["screen_pattern"][label] = dict(
            **comparison(cohort),
            four_errors=sum(q["primary"]["n_correct"] == q["mixed"]["n_correct"] == 0 for q in cohort))
    return dict(questions_sha256=digest(folder / "questions.json"), prompt_sha256=freeze["prompt_sha256"],
                selected=comparison(items), groups=groups, original60=comparison(items[:60]),
                extension40=comparison(items[60:]), primary_to_mixed=stability(primary, items, "mixed"),
                length_diagnostics=length_diagnostics(questions), items=items)


TITLES = {
    "quotients": "更换单项式生成元",
    "join": "让两个边缘分布相容",
    "winding": "加边后保留绕数解",
    "inversions": "避免子序列与等距嵌入",
    "eigenlines": "用特征线压低轨道数",
    "fence": "拼接有序集上的同伦",
    "symmetry": "借对称性控制体积余项",
    "correction": "插入旋转矩阵乘积",
    "reveal": "条件化之后的方差",
    "splitting": "在多项式环上消去匹配块",
    "support": "水平变量变换与全局支撑线",
    "junction": "谱比值局部模型中的三条分支",
    "window": "分配前后观察长度",
    "valley": "保留 Hilbert 分子的严格凹口",
    "packing": "矩形上的局部界与全局界",
    "shedding": "递归分解的第一个顶点",
    "density": "左区间密度最大值落在哪一支",
    "substitution": "从整块守恒到任意前缀有界",
    "blocks": "保留下调尾块的齐性",
    "columns": "补全一组条件良好的列",
    "palette": "根据对手的选择扩充颜色集",
    "slides": "扭曲交换下的消去顺序",
    "charts": "怎样分区才能缩短不等式证明",
    "stopping": "截断收益与一致保证",
}


def template(group):
    # Locate a common substitution even if a condition also occurs elsewhere.
    slots = None
    for q in group:
        text = q["problem"]+"\n"+q["state"]
        candidates = {text[:m.start()]+"〔◆〕"+text[m.end():]
                      for m in re.finditer(re.escape(q["condition"]), text)}
        slots = candidates if slots is None else slots & candidates
    require(len(slots) == 1, "Not a single well-defined condition change")
    return slots.pop().split("\n", 1)


def collect():
    families = {}
    sources = {}
    dirs = sorted(BASE.glob("paper[0-9][0-9][abc]"))
    for folder in dirs:
        initial = load_stage(folder)
        repeated = load_stage(folder, "replication")
        for (q, first), (other, second) in zip(initial, repeated):
            key = q["family"]
            require(q == other and key in TITLES and q["id"] == f"ps_{folder.name}_{key}", q["id"])
            require(sources.setdefault(q["problem_id"], key) == key, "source reused across families")
            group = families.setdefault(key, [])
            group.append(dict(q, initial=first, repeated=second, batch=folder.name))
    require(families and set(families) == set(TITLES), "Unexpected set of families")
    for key, group in families.items():
        require(len(group) == 3 and set(q["gold"] for q in group) == set("ABC"), key)
        require(len({q["condition"] for q in group}) == 3, "Condition repeated")
        batch = group[0]["batch"][:-1]
        require([q["batch"] for q in group] == [batch+s for s in "abc"], key)
        for field in ("local_goal", "options", "problem_id", "source_record", "preference_evidence", "method"):
            require(all(q[field] == group[0][field] for q in group), key+" "+field)
        template(group)
    return families


def report(name, groups):
    items = [q for group in groups for q in group]
    print(name, len(groups), "sources", len(items), "conditions")
    for stage in ("initial", "repeated"):
        summary = summarize(items, stage)
        solved = Counter(sum(q[stage]["n_correct"] == 2 for q in g) for g in groups)
        print(" ", stage, summary, "families by 0/1/2/3 pairs", [solved[i] for i in range(4)])
    changes = Counter((q["initial"]["n_correct"], q["repeated"]["n_correct"]) for q in items)
    print("  rows screening 0/1/2, cols replication 0/1/2",
          [[changes[i, j] for j in range(3)] for i in range(3)])
    print("  all correct across both stages", changes[2, 2], "items,",
          sum(all(q[s]["n_correct"] == 2 for q in g for s in ("initial", "repeated"))
              for g in groups), "families")
    for g in groups:
        print(" ", g[0]["family"], " ".join(q["gold"]+"=" + "/".join(
            "".join(q[s]["original_labels"]) for s in ("initial", "repeated")) for q in g))


def evidence_summary(groups):
    for method in sorted({g[0]["method"] for g in groups}):
        items = [q for g in groups if g[0]["method"] == method for q in g]
        print(method, len(items), "conditions, paired passes in screening and replication",
              [summarize(items, stage)["both_correct"] for stage in ("initial", "repeated")])
    stuck = []
    for group in groups:
        for q in group:
            chosen = q["initial"]["original_labels"] + q["repeated"]["original_labels"]
            if len(set(chosen)) == 1 and chosen[0] != q["gold"]:
                stuck.append(q["id"])
    print("Four choices of the same nonwinning action", len(stuck), stuck)


def proxy_summary(families):
    """Exploratory agreement with simple rules, chosen after observing errors."""
    for key in ("valley", "charts"):
        hits, letters = 0, []
        for q in families[key]:
            if key == "valley":
                costs = {k: abs(int(re.search(r"\d+", text)[0])-int(q["condition"]))
                         for k, text in q["options"].items()}
            else:
                p, b, r = map(int, q["condition"].replace("−", "-").strip("()").split(",")[-3:])
                mixed = {"Compare x and y.": r, "Compare y and z.": p, "Compare z and x.": b}
                costs = {k: mixed[text] for k, text in q["options"].items()}
            letter = min(costs, key=costs.get)
            require(list(costs.values()).count(costs[letter]) == 1, "Tied proxy")
            letters.append(letter)
            hits += sum(q[s]["original_labels"].count(letter) for s in ("initial", "repeated"))
        print(key, "proxy choices", letters, "matches", hits, "/12")


def search_summary(groups):
    snapshot = ROOT / "data" / "papers" / "search_20261219"
    with (snapshot / "listings.tsv").open(encoding="utf8") as f:
        lists = list(DictReader(f, delimiter="\t"))
    ids = [code for row in lists for code in row["arxiv_ids_in_order"].split()]
    with (snapshot / "sample.tsv").open(encoding="utf8") as f:
        sample = list(DictReader(f, delimiter="\t"))
    papers = {row["arxiv"].split("v")[0] for row in sample}
    require(len({row["list"] for row in lists}) == len(lists) == 30
            and len(sample) == len(papers) == 80 and papers <= set(ids), "Search sample mismatch")
    selected = {row["family"]: (row["arxiv"], row["sha256"]) for row in sample if row["family"] != "-"}
    require(selected == {f"S{i:02d}": (g[0]["source_record"]["arxiv"], g[0]["source_record"]["pdf_sha256"])
                         for i, g in enumerate(groups, 1)}, "Sample does not match source records")
    print("Lists, entries, unique papers, PDFs", len(lists), len(ids), len(set(ids)), len(sample))
    print("Search transitions", Counter((row["standard"], row["turns"]) for row in sample))


def diagnostic():
    folder = EXTRAS / "paper_strategy" / "paper11"
    # No inference about strategies from prose. Compare the actual choices with
    # the nearest alternative, even if the deletion is invisible in that arm.
    originals = {q["id"]: q for suffix in "abc"
                 for q in read(BASE / f"paper09{suffix}" / "questions.jsonl")
                 if q["family"] == "valley"}
    groups = defaultdict(list)
    for q in read(folder / "questions.jsonl"):
        parent = originals[q["diagnostic_of"]]
        arm = q["probe"]
        for key in ("problem", "condition", "gold", "local_goal", "problem_id"):
            require(q[key] == parent[key], "Probe mismatch "+key)
        if arm != "near":
            require(q["options"] == parent["options"], "Probe actions changed")
        if arm in ("control", "near"):
            require(q["state"] == parent["state"], "Probe state changed")
        if arm == "near":
            require(q["options"][q["gold"]] == parent["options"][q["gold"]], "Gold action changed")
        pool = set(map(int, re.search(r"\{([\d,]+)\}", parent["state"])[1].split(",")))
        pool.remove(int(q["condition"]))
        if arm == "hidden":
            current = "The current exponent set is {"+",".join(map(str, sorted(pool)))+"}. "
            require(q["state"] == current+"The three proposed"+parent["state"].split("The three proposed")[1],
                    "Hidden state changed")
        counts, winners, distances, actions = [], [], {}, []
        for letter, action in q["options"].items():
            v = int(re.search(r"\d+", action)[0])
            require(action == f"Insert exponent {v}." and v not in pool and v not in actions, q["id"])
            actions.append(v)
            distances[letter] = abs(v-int(q["condition"]))
            exponents = pool | {v}
            terms, sizes = {0}, [1]
            for _ in range(4):
                terms = {x+y for x in terms for y in exponents}
                sizes.append(len(terms))
            counts.append((sizes[2], sizes[3]))
            a, b, c = (z-2*y+x for x, y, z in zip(sizes, sizes[1:], sizes[2:]))
            require(c == 147 and sizes[1] == 35, "Incorrect common data")
            if a > b < c:
                winners.append(letter)
        require(winners == [q["gold"]], q["id"])
        if arm == "counts":
            sizes = ", ".join(f"({a},{b})" for a, b in counts)
            tail = (" We have also counted the distinct degree-two and degree-three sums after each possible insertion. "
                    f"The pairs of counts {sizes} correspond respectively to insertions "
                    f"{actions[0]}, {actions[1]} and {actions[2]}.")
            require(q["state"] == parent["state"] + tail, "Incorrect sumset sizes or action order")
        nearest = min(distances, key=distances.get)
        require(len(set(distances.values())) == 3 and (nearest == q["gold"]) == (arm == "near"), q["id"])
        groups[arm].append((q["id"], nearest))
    require(set(groups) == {"control", "hidden", "counts", "near"}
            and all(len(rows) == 3 for rows in groups.values()), "Incomplete diagnostic")
    if (folder / "eval/results/summary.json").exists():
        data = {q["id"]: r for q, r in load_stage(folder)}
        for arm, pairs in groups.items():
            score = sum(data[key]["n_correct"] == 2 for key, _ in pairs)
            hits = sum(data[key]["original_labels"].count(label) for key, label in pairs)
            print(arm, score, "/3 paired,", hits, "/6 nearest,",
                  ["".join(data[key]["original_labels"]) for key, _ in pairs])


if __name__ == "__main__":
    for release in ("challenge", "challenge60", "extension40", "paper20", "full100"):
        result = full_comparison() if release == "full100" else compare(release)
        require(result == json.loads((location(release) / "comparison.json").read_bytes()), release)
        print(release, "screening and repeated scores verified")
    diagnostic()
    families = collect()
    groups = list(families.values())
    for label in sorted({g[0]["batch"][:-1] for g in groups}):
        report(label, [g for g in groups if g[0]["batch"][:-1] == label])
    report("all", groups)
    evidence_summary(groups)
    proxy_summary(families)
    search_summary(groups)
