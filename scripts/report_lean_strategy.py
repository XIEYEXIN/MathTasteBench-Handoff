"""Compare a locked Lean strategy set to its own screening records, by item."""
import argparse
from collections import Counter
from html import escape
import json

from blind_batch import digest
from evaluate import ROOT, read
from evaluate_paired import rotate

BASE = ROOT / "outputs" / "lean_strategy"
BOOKS = {"challenge": "lean_strategy_questions.md", "challenge60": "lean_strategy_60.md"}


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
             "commutative algebra": "交换代数", "group theory": "群论", "linear algebra": "线性代数"}

    def prose(value):
        return escape(value, quote=False).replace("_", r"\_").replace("*", r"\*")

    contents, body = {}, []
    for i, q in enumerate(questions, 1):
        title = f"Q{i:02d}"
        field = names[q["subject"]]
        contents.setdefault(field, []).append(f"[{title}](#{title.lower()})")
        body.extend([f"## {title}", f"**{field}**", prose(q["problem"]),
                     "**已知进度**　" + prose(q["state"]),
                     "**下一步**　" + prose(q["local_goal"])])
        body += [f"**{letter}.** {prose(text)}" for letter, text in q["options"].items()]
        source = q["source_record"]
        url = "https://huggingface.co/datasets/" + source["repository"] + "/tree/" + source["revision"]
        label = f"{source['config']} · row {source['row']}" if q["source"] == "goedel" else q["problem_id"]
        body.extend(["<details>\n<summary>查看优选、证明和反例</summary>",
                     f"**{q['gold']}**　" + prose(q["options"][q["gold"]]),
                     prose(q["preference_evidence"])])
        if q["scope"] == "restricted_family":
            body.append("本题比较给定策略族内的保证。原命题还可能有更直接的证法。")
        body.extend([f"[{source['repository']}]({url}) · `{label}` · `{q['id']}`", "</details>"])
    intro = [f"# Lean 证明策略选择题 · {len(questions)} 题",
             "每题从一段证明进度出发，在三条策略中选出能满足局部目标的一条。"
             f"题面和选项保留英文原文，顺序与[冻结题库](../outputs/lean_strategy/{release}/questions.jsonl)一致。"
             "作答后可以展开解析。模型盲测请按[实验说明](lean_strategy.md)单独生成匿名包。",
             "题目改编自 Goedel 和 Leanstral 轨迹。[数据来源、署名与许可](lean_strategy.md#来源和回放)"]
    intro += [f"**{name}**　" + " · ".join(links) for name, links in contents.items()]
    return "\n\n".join(intro + body) + "\n"


def load_stage(d):
    path = d / "questions.jsonl"
    pairs = {r["id"]: r for r in read(d / "eval/results/paired_predictions.jsonl")}
    qs = read(path)
    require(len(qs) == len(pairs) and set(pairs) == {q["id"] for q in qs}, str(d))
    frozen = json.loads((d / "eval/freeze.json").read_bytes())
    require(digest(path) == frozen["questions_sha256"], "Changed question file")
    return [(q, answers(q, pairs[q["id"]])) for q in qs]


def compare(release):
    directory = BASE / release
    current = load_stage(directory)
    prior = []
    if release == "challenge60":
        prior = load_stage(BASE / "challenge")
        require(len(current) == 60 and len(prior) == 50, "Wrong cohort size")
        require([q for q, _ in prior] == [q for q, _ in current[:50]], "Changed original 50")
        require((directory / "questions.jsonl").read_bytes().startswith(
                (BASE / "challenge/questions.jsonl").read_bytes()), "Original 50 bytes changed")
    screened, versions = {}, []
    prompts = set()
    evaluators = set()
    # Later screens must never change the denominator of a published run.
    batches = [BASE / f"r{i:02d}" for i in range(1, 24)]
    for d in batches + ([BASE / "challenge"] if prior else []) + [directory]:
        if d in batches:
            for q, pair in load_stage(d):
                require(q["id"] not in screened, "Repeated screen ID")
                screened[q["id"]] = (q, pair)
                versions.append(dict(screen=pair))
        manifest = json.loads((d / "eval/freeze.json").read_bytes())
        prompts.add(manifest["prompt_sha256"])
        names = {r["agent"] for r in read(d / "eval/results/responses.jsonl")}
        require(not evaluators.intersection(names) and len(names) == len(manifest["packets"]),
                "Reused packet context")
        evaluators.update(names)
    require(len(prompts) == 1, "Mixed prompt versions")
    items = []
    for q, retest in current:
        s, screen = screened[q["screen_id"]]
        for field in ("problem_id", "problem", "prefix", "state", "local_goal", "gold",
                      "options", "method", "source", "source_record", "anchor"):
            require(s[field] == q[field], f"{q['id']} changed {field}")
        require(list(s["options"]) == list(q["options"]) == list("ABC"), "Order changed")
        require((s["preference_evidence"] != q["preference_evidence"]) == bool(q.get("evidence_revision")),
                "Undocumented evidence revision")
        items.append(dict(id=q["id"], screen_id=s["id"], source=q["source"], subject=q["subject"],
                          scope=q["scope"], gold=q["gold"], screen=screen, retest=retest))
    require(len(items) == len({q["problem_id"] for q, _ in current}), "Duplicate source problem")

    def comparison(group):
        return {key: summarize(group, key) for key in ("screen", "retest")}

    strata = {}
    for field in ("source", "subject", "scope", "gold"):
        strata[field] = {v: comparison([r for r in items if r[field] == v])
                         for v in sorted({r[field] for r in items})}
    strata["screen_correct"] = {str(i): summarize(group, "retest") for i in (0, 1, 2)
                                if (group := [r for r in items if r["screen"]["n_correct"] == i])}
    by_position = {}
    for stage in ("screen", "retest"):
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
    if prior:
        shared, added = items[:len(prior)], items[len(prior):]
        require(all(r["screen"]["n_correct"] == 2 and r["source"] == "leanstral"
                    and r["subject"] != "inequalities" for r in added), "Unexpected additional item")
        report["cohorts"] = dict(shared50=comparison(shared), added10=comparison(added))
        matrix = [[0] * 3 for _ in range(3)]
        stable_errors = []
        for (q, first), second in zip(prior, shared):
            last = second["retest"]
            matrix[first["n_correct"]][last["n_correct"]] += 1
            if first["n_correct"] == 0 and len(set(first["original_labels"] + last["original_labels"])) == 1:
                stable_errors.append(q["id"])
        report["replication_on_shared50"] = dict(
            rows="correct responses at first retest (0, 1, 2)",
            columns="correct responses at second retest (0, 1, 2)",
            matrix=matrix, passed_both_runs=matrix[2][2], lost_pass=sum(matrix[2][:2]),
            gained_pass=matrix[0][2] + matrix[1][2], same_distractor_four_times=stable_errors,
        )
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", choices=list(BOOKS), help="Default checks both releases")
    parser.add_argument("--write", action="store_true", help="Rebuild comparison.json and the question booklet")
    args = parser.parse_args()
    for release in [args.release] if args.release else BOOKS:
        report = compare(release)
        path = BASE / release / "comparison.json"
        book = ROOT / "docs" / BOOKS[release]
        content = booklet(read(BASE / release / "questions.jsonl"), release)
        if args.write:
            path.write_bytes((json.dumps(report, indent=2, ensure_ascii=False) + "\n").encode("utf8"))
            book.write_bytes(content.encode("utf8"))
        else:
            require(report == json.loads(path.read_bytes()), "Stale comparison")
            require(content == book.read_text(encoding="utf8"), "Stale question booklet")
        print(release, json.dumps(report["selected"], indent=2))


if __name__ == "__main__":
    main()
