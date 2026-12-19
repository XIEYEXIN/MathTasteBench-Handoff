"""Check matched paper conditions, print paired diagnostics and build the reader's booklet."""
import argparse
from collections import Counter
from html import escape
import re

from report_lean_strategy import ROOT, load_stage, require, summarize


BASE = ROOT / "outputs" / "paper_strategy"
BOOK = ROOT / "docs" / "paper_strategy_switches.md"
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


def prose(text):
    return escape(text, quote=False).replace("_", r"\_").replace("*", r"\*")


def render(families):
    out = [f"# 论文策略选择题 · {len(families)} 个分叉，{3*len(families)} 道题",
           "同一组共用题干和三个选项。任选一个条件代入 **〔◆〕** 后独立作答。"
           "这份合并题册供阅读，模型盲测使用分开冻结的匿名题包。",
           "[实验设计与结果](paper_strategy.md) · [复算脚本](../scripts/paper_switch_certificates.py)"]
    body = []
    for i, (key, group) in enumerate(families.items(), 1):
        q = group[0]
        ref = q["source_record"]
        title = f"S{i:02d}"
        out.append(f"[{title}](#{title.lower()})　{TITLES[key]} · {q['subject']}")
        problem, state = template(group)
        body.extend([f"## {title}", f"**{TITLES[key]}**", prose(problem), "**已知进度**　"+prose(state)])
        body.append("\n".join(f"- {tag}　`{v['condition']}`" for tag, v in zip("甲乙丙", group)))
        body.append("**下一步**　"+prose(q["local_goal"]))
        body.extend(f"**{label}.** {prose(option)}" for label, option in q["options"].items())
        body.append("<details>\n<summary>查看判优、证明、论文来源与两轮作答</summary>")
        table = ["| 条件 | 优选 | 筛选 | 独立复测 | 冻结题目 |", "|---|:---:|:---:|:---:|---|"]
        for tag, v in zip("甲乙丙", group):
            pair, fresh = ("".join(v[s]["original_labels"]) for s in ("initial", "repeated"))
            path = f"../outputs/paper_strategy/{v['batch']}/questions.jsonl"
            table.append(f"| {tag} | {v['gold']} | {pair} | {fresh} | [`{v['id']}`]({path}) |")
        body.extend(["\n".join(table), "两个字母依次表示原顺序、轮换顺序选中的内容，都已换回本页字母。",
                     prose(q["preference_evidence"])])
        kind = "原文明示障碍" if q["method"] == "paper_obstruction" else "证明节点改编"
        body.extend([f"**{kind}**　{prose(ref['paper_evidence'])}", "**改编范围**　"+prose(ref["adaptation"]),
                     f"[{prose(ref['title'])}]({ref['url']}) · {prose(', '.join(ref['authors']))}",
                     f"arXiv `{ref['arxiv']}` · PDF pp. {', '.join(map(str, ref['pages']))} · {prose(ref['locator'])}",
                     "</details>"])
    return "\n\n".join(out+body)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update the checked-in booklet")
    args = parser.parse_args()
    families = collect()
    groups = list(families.values())
    for label in sorted({g[0]["batch"][:-1] for g in groups}):
        report(label, [g for g in groups if g[0]["batch"][:-1] == label])
    report("all", groups)
    doc = render(families)
    if args.write:
        BOOK.write_bytes(doc.encode("utf8"))
    else:
        require(BOOK.read_text(encoding="utf8") == doc, "Booklet changed")
