# 题源与造题方法

[正式清单](../outputs/official.json)按 AoPS 200 题、HLE 50 题、Lean Agent 100 题、数学论文 100 题排列。一个题号代表一次决策。不同切点或不同假设可以来自同一个源题，拆分训练集或统计泛化误差时应按来源分组。

## 从一次证明决策出题

1. 写清当前目标、已知事实和下一步必须保留的性质。沿证明往后找第一次真正用到这项性质的位置，确认它会影响路线选择。
2. 让候选从同一个状态出发。每项用一个动作说明对什么对象做什么，保持相近的推理跨度。先替竞争路线找一个能推进的情形，再找到它真正受阻的情形。
3. 确定切点。原文类保留约定范围内的连续文字，状态类交代全部必要定义、量词、后续自由度和限制。删除题解预告、作者结论、工具成败和只出现在优选中的褒义提示。
4. 独立审题者先看匿名题面，再核对出处和判优证据。可行性题给构造和反证，估计题给精确界与反例，效率题先说明规则和预算。两条路线都能同样达标就换分叉。
5. 冻结后再盲测。题意、顺序或选项实质改变时保存新版本。筛选成绩与独立复测分别保留。模型失误只能提示哪里值得复查。

## AoPS · 轨迹内 Detour

[NVIDIA Nemotron-Math-Proofs-v3-SFT](https://huggingface.co/datasets/nvidia/Nemotron-Math-Proofs-v3-SFT) 的 195 条源轨迹产生 200 个决策，192 道二选一，8 道三选一。原数据依 CC BY 4.0 提供。用 `source_record_id` 对应 `data/raw/nemotron_proofs_v3` 中的 `record.uuid`。冻结元数据中的 JSONL 文件名在本地追加 `.gz`。

从后面真正解除困难的一步往前找首次承诺的受阻策略。确认两步服务同一局部目标，并检查早先有没有已经写出修复方法。前缀取 `reasoning_content` 开头到 `prefix_end_char` 之前。用 `option_roles`、`evidence` 保留事件顺序、原文位置和数学理由。候选可以是选取辅助整数、重排约束或建立归纳引理。轨迹中后来放弃某个方案，本身不足以判它较差。

## HLE · 两份解答或一份参考解

50 道二选一均按历史成绩筛过，每个源题留一个版本。源数据位于 `data/raw/hle_pilot`。在对应子目录的 `text.jsonl.gz` 中按零基 `source_row` 定位，用 `prefix_field` 和起止字符恢复解答片段。Revision 文本视图只记录图像是否存在，原图在分片 Parquet 中。保留原始署名和 HLE 评测专用 canary。

- [HLE-Verified](https://huggingface.co/datasets/skylenage-ai/HLE-Verified) 的 34 题对照原解与修订解。找到两份解答还都能接续的进度，比较下一步的构造、分类或估计。单独核对数学后果，原解也可能更优。
- [Prim](https://huggingface.co/datasets/shuoxing/Prim) 的 16 题从参考解中取出关键选择，改变其中一个实质条件构造竞争项。先证明改法为何能通过眼前检验，再解释后续哪里失效。人工项不作为真实失败记录。

## Lean Agent · 从交互轨迹提炼状态

100 个独立源题均为三选一。沿工具调用和反馈定位数学分叉，把 Lean 环境压缩为可独立理解的 `state`，再写一个 `local_goal`。证明代码、报错和最终提交用于追溯。选项让模型选择下一步数学行动，例如限定一个对称群、选择归纳不变量或保留某项估计的余量。人工路线即使受另一轮尝试启发，也应说明改编范围。

核查 `source_record` 与 `anchor`。Goedel 依版本、分片和零基行号定位，Leanstral 依尝试路径、文件哈希和编译结果定位。旧的 `data/raw/lean_detour` 只覆盖早期实验。正式题的出处以题内记录为准。有限枚举可推翻全称策略，有限抽样通过不能替代证明。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) 使用 iter1/train 和 iter2/train 单段记录，行号从零起算。iter1 的 SHA-256 为 `2b9a3280c5fdc95a6c6fe5a8a0bf475f149f479c82fd157f7ce14bafe7e4a16d`，iter2 为 `94428e3cfd49a97f81c8dd8d6c565d038ae3cb1aa5d6742bf7ed7ef2adab4e2c`。该来源按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 提供，其改编题沿用相同许可，详见[上游署名](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/blob/2205e193110016515f81a5a799e2526910159add/ATTRIBUTION.md)。[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) 使用有编译成功和 PASS 记录的尝试，保留尝试路径、预算和相关文件哈希。

## 数学论文 · 在修复引理或关键选择之前停下

52 篇 arXiv 预印本产生 100 道三选一。“明示障碍”和“证明节点”说明分叉的出处。两类都可以人工设计选项。例如第 376 题取材于论文指出的障碍，题中的质量分配和三种匹配均由出题者设计。题内 `source_record` 保留题名、作者、版本、PDF 哈希、页码、定位、原文依据和人工改编范围。仓库不分发论文全文。

- **43 题取自明示障碍。** 在反例、估计损失、假设失效附近找后续修复，再向前回退到旧办法仍有吸引力的位置。论文按发表逻辑组织，不能据此推断作者曾按这个顺序试错。
- **57 题取自证明节点。** 从下一条引理第一次被调用的位置回推必须保留的性质，再设计两个当下合理的竞争项。写明只需证局部结论还是必须完成所有分支。
- **按来源计数。** 首批 24 篇与末批 4 篇各一题。中间 24 篇各有三个条件，目标和行动相同，只改变一个位置，让三个行动各赢一次。按 `problem_id` 隔离评测。三个条件共六次全对才算整个分叉通过，正式分数仍按每道题的两次作答计。

可从 [arXiv 数学分类](https://arxiv.org/archive/math) 近期列表提取题名，按编号去重后检索本地 PDF。扩展检索的 30 个分类、1,114 个去重编号和 80 份全文抽样记录保存在 `data/papers/search_20261219`。表中入题标记对应当时的 24 个三条件分叉。检索词只帮助找段落，最后要回读原文确认两个论述确实相关。

```bash
python -X utf8 scripts/scan_paper_strategy.py CO.htm PR.htm
python -X utf8 scripts/scan_paper_strategy.py /path/to/pdfs --turns --limit 3
```

### 如何区分数学判断与计算负担

同一分区起点可能给出正确证明，却需要更多层。把允许使用的规则和最坏深度写明，才有客观的比较依据。反过来，若必须枚举大量和集才能判断，可另设提供计数的对照版本。在单项式曲线的三个条件上，单题原版双序通过 1/3，提供和集计数后为 3/3。这是事后选出的一个来源，仅用于诊断，未计入正式题数。

### 只换竞争项能否增大难度

[16 组配对实验](evaluation.md#论文竞争项对照)固定原题、状态、局部目标和正确行动，只换两个竞争项。设计时先列出容易检查的必要条件，再让竞争项也满足它们，并保留一个决定成败的后续检验。例如第 360 题的新积分核不仅总积分相同，连第一步的修正也相同，要看后续步才能排除。

第 429 题可以精确比较。新旧选项允许再接三个位置的方案数都是 $(2,2,8)$，允许再接四个的方案数都是 $(0,0,2)$。换了候选数字，最后两层可行方案的数量没有变化。若想考查策略判断，可以把分叉前移到选择“保留哪些约束用于后续扩展”，再用不同后续条件检验各路线，避免仅靠扩大枚举量增加难度。

[数据格式与评测流程](evaluation.md) · [整理前的研究记录](https://github.com/XIEYEXIN/MathTasteBench-Handoff/tree/136222c/docs)
