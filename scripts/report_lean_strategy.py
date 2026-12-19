"""Compare locked Lean and paper strategy sets with their own screening records."""
import argparse
from collections import Counter
from fractions import Fraction
from html import escape
import json
from statistics import median

from blind_batch import digest
from evaluate import ROOT, read
from evaluate_paired import rotate

BASE = ROOT / "outputs" / "lean_strategy"
BOOKS = {"challenge": "lean_strategy_questions.md", "challenge60": "lean_strategy_60.md",
         "extension40": "lean_strategy_40.md", "paper20": "paper_strategy_questions.md"}


def location(release):
    base = BASE.parent / "paper_strategy" if release == "paper20" else BASE
    return base / release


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


def booklet(questions, release):
    """GitHub-readable student view. This file contains solutions and is never an evaluator input."""
    names = {"inequalities": "不等式", "combinatorics": "组合", "algebra": "代数",
             "number theory": "数论", "topology": "拓扑", "analysis": "分析",
             "commutative algebra": "交换代数", "group theory": "群论", "linear algebra": "线性代数",
             "geometry": "几何", "real analysis": "实分析", "graph theory": "图论",
             "probability": "概率", "harmonic analysis": "调和分析", "extremal combinatorics": "极值组合",
             "algebraic combinatorics": "代数组合", "probabilistic combinatorics": "概率组合",
             "Representation theory": "表示论", "Spectral graph theory": "谱图论",
             "Group theory": "群论", "Numerical analysis": "数值分析"}

    def prose(value):
        return escape(value, quote=False).replace("_", r"\_").replace("*", r"\*")

    contents, body = {}, []
    for i, q in enumerate(questions, 1):
        if release == "paper20" and i == 21:
            body.append("## 补充试验 · 四篇独立来源")
        if release == "paper20" and i == 25:
            body.extend(["[Q25–Q96 三条件题册](paper_strategy_switches.md)", "## 末批四题 · 四个独立证明节点"])
        number = i + 72 if release == "paper20" and i >= 25 else i
        title = f"Q{number:02d}"
        field = names[q["subject"]]
        contents.setdefault(field, []).append(f"[{title}](#{title.lower()})")
        body.extend([f"## {title}", f"**{field}**", prose(q["problem"]),
                     "**已知进度**　" + prose(q["state"]),
                     "**下一步**　" + prose(q["local_goal"])])
        body += [f"**{letter}.** {prose(text)}" for letter, text in q["options"].items()]
        source = q["source_record"]
        body.extend(["<details>\n<summary>查看优选、证明和反例</summary>",
                     f"**{q['gold']}**　" + prose(q["options"][q["gold"]]),
                     prose(q["preference_evidence"])])
        if q["source"] == "arxiv":
            category = "原文明示障碍" if q["method"] == "paper_obstruction" else "证明节点改编"
            pages = ", ".join(str(n) for n in source["pages"])
            body.extend([f"**{category}**　" + prose(source["paper_evidence"]),
                         "**本题改编**　" + prose(source["adaptation"]),
                         f"[{prose(source['title'])}]({source['url']}) · {prose(', '.join(source['authors']))}",
                         f"arXiv `{source['arxiv']}` · PDF pp. {pages} · {prose(source['locator'])} · `{q['id']}`",
                         "</details>"])
            continue
        url = "https://huggingface.co/datasets/" + source["repository"] + "/tree/" + source["revision"]
        label = f"{source['config']} · row {source['row']}" if q["source"] == "goedel" else q["problem_id"]
        if q["scope"] == "restricted_family":
            body.append("本题比较给定策略族内的保证。原命题还可能有更直接的证法。")
        body.extend([f"[{source['repository']}]({url}) · `{label}` · `{q['id']}`", "</details>"])
    intro = [f"# Lean 证明策略选择题 · {len(questions)} 题",
             "每题从一段证明进度出发，在三条策略中选出能满足局部目标的一条。"
             f"题面和选项保留英文原文，顺序与[冻结题库](../outputs/lean_strategy/{release}/questions.jsonl)一致。"
             "作答后可以展开解析。模型盲测请按[实验说明](lean_strategy.md)单独生成匿名包。",
             "题目改编自 Goedel 和 Leanstral 轨迹。[数据来源、署名与许可](lean_strategy.md#来源和回放)"]
    if release == "paper20":
        intro = ["# 论文证明中的策略选择 · Q01–Q24 与 Q97–Q100",
                 "根据题面中的已知进度和局部目标选出一条策略。展开解析可查看证据、论文位置和改编范围。"
                 "选项由本项目设计，不能据此推断作者实际尝试过哪些方法。",
                 "[试验与复盘](paper_strategy.md) · [Q01–Q20 主题库](../outputs/paper_strategy/paper20/questions.jsonl)"
                 " · [Q21–Q24 补充试验](../outputs/paper_strategy/paper06/questions.jsonl)"
                 " · [Q25–Q96 三条件题册](paper_strategy_switches.md) · [Q97–Q100](../outputs/paper_strategy/paper12/questions.jsonl)"]
    intro += [f"**{name}**　" + " · ".join(links) for name, links in contents.items()]
    return "\n\n".join(intro + body) + "\n"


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
        prior = load_stage(BASE / "challenge")
        replicate = load_stage(directory, "replication")
        stages.append("replication")
        require(len(current) == 60 and len(prior) == 50, "Wrong cohort size")
        require([q for q, _ in prior] == [q for q, _ in current[:50]], "Changed original 50")
        require((directory / "questions.jsonl").read_bytes().startswith(
                (BASE / "challenge/questions.jsonl").read_bytes()), "Original 50 bytes changed")
    screened, versions = {}, []
    prompts = set()
    evaluators = set()
    # Later screens must never change the denominator of a published run.
    if release == "paper20":
        batches = [directory.parent / f"paper{i:02d}" for i in range(1, 6)]
    else:
        numbers = range(24, 32) if release == "extension40" else range(1, 24)
        batches = [BASE / f"r{i:02d}" for i in numbers]
    all_runs = [d / "eval" for d in batches + ([BASE / "challenge"] if prior else []) + [directory]]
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
    folder = BASE / "full100"
    current = load_stage(folder)
    primary = load_stage(BASE / "challenge60") + load_stage(BASE / "extension40")
    questions = [q for q, _ in current]
    require(len(current) == len({q["problem_id"] for q in questions}) == 100, "Wrong Lean cohort")
    require(questions == [q for q, _ in primary], "Changed split cohort")
    require(read(BASE.parent / "official.json")[250:350] == questions, "Changed official ordering")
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


def choice_table(report):
    """Show original option labels for the two orders, including earlier tests if available."""
    initial = {q["id"]: pair for q, pair in load_stage(BASE / "challenge")}
    repeat = {q["id"]: pair for q, pair in load_stage(BASE / "challenge60", "replication")}
    lines = [
        "# Lean 100 题逐题作答对照", "",
        "点击题号可查看题目和解析。每格依次列出原顺序和轮换后的选择，均换回题册的原始位置。"
        "例如 AB 表示先选原题 A，换序后选了原题 B。**粗体**表示两次均对，横线表示该轮未收录。",
        "",
        "分批主复测是原 60 题和新增 40 题各自第一次独立复测，正式清单沿用这一列。"
        "整套复测把 100 题混合后重新分包，用 20 个新上下文完成。旧 50 题与旧 60 题的额外测试单列。",
        "",
        "[方法与复盘](lean_strategy.md) · [100 题统计](../outputs/lean_strategy/full100/comparison.json)"
        " · [60 题主复测](../outputs/lean_strategy/challenge60/eval/results/responses.jsonl)"
        " · [60 题独立重复](../outputs/lean_strategy/challenge60/replication/results/responses.jsonl)"
        " · [40 题主复测](../outputs/lean_strategy/extension40/eval/results/responses.jsonl)"
        " · [整套复测](../outputs/lean_strategy/full100/eval/results/responses.jsonl)", "",
        "| 题号 | 来源 | 优选 | 历史筛选 | 首套 50 | 分批主复测 | 60 题重复 | 整套复测 |",
        "|---|---|:---:|:---:|:---:|:---:|:---:|:---:|",
    ]

    def cell(result):
        if result is None:
            return "—"
        labels = "".join(result["original_labels"])
        return f"**{labels}**" if result["n_correct"] == 2 else labels

    for i, item in enumerate(report["items"], 1):
        book, anchor = ("60", i) if i <= 60 else ("40", i-60)
        source = "Goedel" if item["source"] == "goedel" else "Leanstral"
        fields = [f"[Q{i:02d}](lean_strategy_{book}.md#q{anchor:02d})", source, item["gold"],
                  cell(item["screen"]), cell(initial.get(item["id"])), cell(item["primary"]),
                  cell(repeat.get(item["id"])), cell(item["mixed"])]
        lines.append("| " + " | ".join(fields) + " |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    releases = [*BOOKS, "full100"]
    parser.add_argument("--release", choices=releases, help="Default checks all releases")
    parser.add_argument("--write", action="store_true", help="Rebuild comparison.json and the question booklet")
    args = parser.parse_args()
    for release in [args.release] if args.release else releases:
        path = location(release) / "comparison.json"
        if release == "full100":
            report = full_comparison()
            documents = {ROOT / "docs/lean_strategy_results.md": choice_table(report)}
        else:
            report = compare(release)
            book = ROOT / "docs" / BOOKS[release]
            items = read(location(release) / "questions.jsonl")
            if release == "paper20":
                extra = read(location(release).parent / "paper06/questions.jsonl")
                require(len(items) == 20 and len(extra) == 4 and
                        len({q["problem_id"] for q in items + extra}) == 24, "Paper sources changed")
                tail = read(location(release).parent / "paper12/questions.jsonl")
                require(len(tail) == 4, "Missing final four paper items")
                items += extra + tail
            documents = {book: booklet(items, release)}
        if args.write:
            path.write_bytes((json.dumps(report, indent=2, ensure_ascii=False) + "\n").encode("utf8"))
        else:
            require(report == json.loads(path.read_bytes()), "Stale comparison")
        for filename, expected in documents.items():
            if args.write:
                filename.write_bytes(expected.encode("utf8"))
            else:
                require(expected == filename.read_text(encoding="utf8"), f"Stale report {filename.name}")
        print(release, json.dumps(report["selected"], indent=2))


if __name__ == "__main__":
    main()
