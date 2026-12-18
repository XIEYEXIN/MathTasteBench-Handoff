# 从近期数学论文到策略选择题

[24 题与逐题出处](paper_strategy_questions.md) · [前 20 题](../outputs/paper_strategy/paper20/questions.jsonl) · [补充 4 题](../outputs/paper_strategy/paper06/questions.jsonl) · [逐题统计](../outputs/paper_strategy/paper20/comparison.json) · [检索脚本](../scripts/scan_paper_strategy.py)

**建议优先找论文明确说明某条路线缺了什么，再回到修复引理之前出题。** 这能找到可靠的判优依据。若三条路线中只有一条提及那个障碍，模型往往直接选中它。更有价值的分叉是三条策略都满足眼前条件，只有一条还能满足后续的全局要求。

2026-12-18 的试验取自 24 篇不同的 arXiv 预印本。GPT-5.6-Sol medium 在前 20 题的独立复测中双顺序通过 **16/20**，补充 4 题两轮都通过 **4/4**。论文题保留为独立试验，不计入正式 350 题或既有尝试集。近期上传、题目领域和论文声称解决的问题，都不足以证明单道改编题的难度或原论文结论已得到验证。

## 怎样找论文

1. 从 [组合数学](https://arxiv.org/list/math.CO/recent)、[概率论](https://arxiv.org/list/math.PR/recent)、[度量几何](https://arxiv.org/list/math.MG/recent)、[经典分析](https://arxiv.org/list/math.CA/recent)和[泛函分析](https://arxiv.org/list/math.FA/recent)的近期列表开始。先读题目、摘要和引言最后的证明路线图，再看关键引理的使用处。追踪开放问题时可从一篇论文的参考文献找到旧界、旧构造或被反例推翻的推广。仅凭标题里的“证明了某猜想”不能判定论文影响或正确性。
2. 本次取各分类首屏各 50 条，按 arXiv 编号去重得到 227 条。按上述顺序首次遇到的条数为 50、49、43、46、39。按能否识别明确局部目标、有无对照路线和可复核证据选读 35 份 PDF，其中组合 18、概率 8、几何 5、经典分析 2、泛函分析 2。先用 20 篇，另取 4 篇做补充试验。这个过程有人工取样，不能据此估计全体论文有多少可用分叉。
3. 把分类列表保存成 HTML，选中的论文按 arXiv 编号和版本下载到仓库外。脚本第一个用法按编号去重并显示题目和作者，第二个用法在 PDF 中定位障碍提示语和后续可能的修复语，输出 PDF 页码、版本与 SHA-256。只读本地文件，PDF 处理需 `pdftotext`。列表不断刷新，历史题目复查以题册的固定版本为准。

```bash
python -X utf8 scripts/scan_paper_strategy.py CO.htm PR.htm MG.htm CA.htm FA.htm
python -X utf8 scripts/scan_paper_strategy.py /path/to/pdfs --limit 5
```

全文检索可从 `not sufficient`、`too weak`、`fails`、`one might`、`main difficulty` 开始，再看附近的 `instead`、`to overcome`、`we replace`。脚本把 1,800 个字符内、最多跨一页的邻近命中排在前面，仍需人工核对。反证法里取最小反例、引言复述他人工作、结尾的未解问题都可能误报。真正的修复也可能相隔数节。脚本是在初次取样后整理的辅助工具，不能自动复现人工选题。

## 两种证据与前缀

| 标注 | 入题条件 | 本次题号 |
|---|---|---|
| `paper_obstruction` | 原文明确解释一条估计、构造或论证的局限，并给出相关处理。记录障碍页和修复位置 | 01–05、10、11、21、23 |
| `paper_node_constructed` | 能定位关键引理或证明节点。根据后续必需的性质另造竞争策略、变体或反例 | 06–09、12–20、22、24 |

第一类接近 [Detour](../skills/proof-detour/SKILL.md)。论文通常只给整理后的论证，原文介绍一种障碍并不能证明作者按这个时间顺序尝试、失败、再修复。两类题的选项均由项目编写。每题的 `source_record.paper_evidence` 归纳论文里的内容，`adaptation` 说明哪些条件、参数或竞争项是后来加入的。题册解析附作者、版本、PDF 页码和定位信息。

**从后文反推分叉。** 首先写下目标定理、当前已证事实、下一引理和后面第一次用到它的地方。找出后文真正需要的量词或不变量，例如对所有高度成立，或在某次条件抽样后仍有统一下界。只把判题必需的条件和局部目标写入前缀。作者姓名、题名、批评旧路线的结论、修复引理及其证明全部留在解析里。若省去某项假设会改变答案，就恢复它。实际发给评测者的是 `problem`、`state`、`local_goal` 和选项。

**让所有候选先过同一道检查。** 例如三种桥接都合法，三种抽样都服从同一个接受规则，几个参数都满足等号点。再找后续必须成立的性质，给优选写证明，为每个竞争项给出反例、有限穷举或确切的预算损失。若只能证明某个估计不够用，题面应写明比较的是这个估计。若有两项能达成题面目标，就改题或剔除。

### 四个可以复用的分叉

| 论文里的问题 | 前缀停在哪里 | 怎样让候选有竞争力 |
|---|---|---|
| [Chen，PDF 第 4–5 页](https://arxiv.org/pdf/2612.28753v1#page=4)解释合法的树间切换仍可能使遍历受阻 | [Q01](paper_strategy_questions.md#q01) 保留指定起点、两段状态和每次只改一个父节点 | 换成五顶点实例，三座桥都合法。分别检查旧段能否走到桥头和新段能否从桥尾走完。两种失败各占一个选项 |
| [Laschos，PDF 第 14–16 页](https://arxiv.org/pdf/2612.29309v1#page=14)用多项式抵消重复计入的损失 | [Q03](paper_strategy_questions.md#q03) 给出重叠移位和对余项允许使用的估计 | 三项都提取因子，改变放在哪一项。失败的两项只能说明当前证书有负余量 |
| [Liu 和 Gao，PDF 第 10–11 页](https://arxiv.org/pdf/2612.28847v1#page=10)用加权选点保证后续邻居数 | [Q14](paper_strategy_questions.md#q14) 保留权重变化和所需期望下降量，另加五元组条件抽样 | 每项都从同一接受样本里选点。必须比较条件分布，未经条件化的对称性不能决定哪一项可用 |
| [Keevash，例 2.5 和式 (18)](https://arxiv.org/pdf/2612.28575v1#page=9)指出有理函数解未必能直接特殊化，随后按线性因子修正 | [Q21](paper_strategy_questions.md#q21) 把逐因子消去改成怎样同时拼接两根坐标轴的局部修正 | 固定调整前的局部解。两个能提升的核空间之和恰好允许消去差值。交集太小，原点处的核又可能太大 |

## 盲测结果

使用 [Lean 策略试验的同一提示词](../prompts/eval_lean_detour.md)，GPT-5.6-Sol medium、`fork_turns="none"`，每包交给一个没有参与造题和复核的新上下文。原顺序 A/B/C 轮换成旧 C/A/B，同题两个顺序分包。盲测只允许读取给定匿名包，不提供文献、答案、工具计算或既有作答。两次都对计一分。

| 轮次 | 目的 | 双顺序均对 | 仅一次对 | 均错 |
|---|---|---:|---:|---:|
| [paper01](../outputs/paper_strategy/paper01) | 5 篇原文明示障碍 | 4/5 | 1 | 0 |
| [paper02](../outputs/paper_strategy/paper02) | 增加几何、概率和分析 | 5/6 | 0 | 1 |
| [paper03](../outputs/paper_strategy/paper03) | 加入条件抽样、递归拼接和配对 | 2/4 | 1 | 1 |
| [paper04](../outputs/paper_strategy/paper04) | 重写首批前三题，加长候选路线的检验 | 3/3 | 0 | 0 |
| [paper05](../outputs/paper_strategy/paper05) | 五个新节点，检验证书或极限余量 | 4/5 | 1 | 0 |
| 以上 23 个版本 | 包含 3 个重复来源 | 18/23 | 3 | 2 |
| 每篇取最新版本 | 20 个独立来源的历史筛选 | 16/20 | 2 | 2 |
| [paper20](../outputs/paper_strategy/paper20/eval/results/responses.jsonl) | 20 题整套独立复测 | **16/20** | 3 | 1 |
| [paper06](../outputs/paper_strategy/paper06/eval/results/responses.jsonl) | 另 4 篇的结构性分叉，首次盲测 | 4/4 | 0 | 0 |
| [paper06 重复](../outputs/paper_strategy/paper06/replication/results/responses.jsonl) | 同样 4 题再独立分包 | 4/4 | 0 | 0 |

[9caf9d8](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/9caf9d8) 固定前 20 题和复测分包。保留全部 20 个来源，前三篇用 paper04 改写版，其余沿用初版，未按错误数挑子集。原始位置优选 A/B/C 共 9/5/6，13 题三项等长。第五批在作答前将原版顺序的优选位置调整为 B、C、B、A、B，减少早期 A 偏多的情况，此后固定。历史筛选单次正确 34/40，整套复测为 35/40（原顺序 17，轮换 18），两轮共同通过 15 题。整套复测时原文明示障碍组 7/7，人工节点组 9/13。样本小且组间领域、粒度都不同，不能把差异单独归因于造题方式。

[8b63fca](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/8b63fca) 同时固定补充 4 题的两轮分包。题目来自四篇新论文，分别比较[局部解的拼接条件](paper_strategy_questions.md#q21)、[合并过程的双预算](paper_strategy_questions.md#q22)、[二进尺度求和中的分母修正](paper_strategy_questions.md#q23)、[矩形层次结构需要保留的统计量](paper_strategy_questions.md#q24)。Q21 与 Q23 有明示障碍，其余为节点改编。Q21 审查时发现若允许先修改给定解，再检验两个核空间的交集，另一项也可以成立。盲测前已将差值固定为调整前的输入。这批预先独立列出，不改变前 20 题分母。全部论文实验共 18 个作答上下文、102 份判断，无解析失败。paper04 第一包第二个返回键只给了四位，按唯一前缀及顺序恢复完整键，原始选项字母不变。

### 哪些错误值得研究

模型仅返回选项字母。这里给出能解释对错的数学差异，未把猜测当作模型的实际推理。下表将每次作答换回题册原始字母，例如 BC 表示原始顺序选 B，轮换后选中原题 C。

| 题目 | 优选 | 筛选 | 复测 | 判别点 |
|---|:---:|:---:|:---:|---|
| [Q08 对边覆盖](paper_strategy_questions.md#q08) | B | CC | BC | 要求 (1+u)(1+v)&lt;2。C 的乘积为 1.9773，确有可行朝向。B 的乘积为 2.002，才应排除 |
| [Q12 重定向](paper_strategy_questions.md#q12) | A | AA | BA | 需要覆盖每个六点子集和所有自由着色。检查单种分布不能排除其余情形 |
| [Q14 锦标赛抽样](paper_strategy_questions.md#q14) | C | AA | AA | 中间位置看似对称，但接受后边际权重带有平方偏项。端点的偏项和目标内积由反自伴性消去。三个不同规模的正则组给出另外两项的反例 |
| [Q15 递归拼接](paper_strategy_questions.md#q15) | B | AB | AB | A 在前几层保留可行颜色，直到第 5 层子树才失效，第 6 层根失效。B 的可行集达到非空不动点 |
| [Q19 带符号估计](paper_strategy_questions.md#q19) | A | AC | AA | 相同端点和同号输入不足以判别。两个异号反例分别落在比值 7/15 和 8/15 |

其余 15 题两轮均双顺序通过。前三道从原来的 2/3 变为改写后的 3/3。把状态数加大或增加参数未能稳定提高难度。Q16–Q20 的精确计算能复核判优，但部分题偏向参数验算。补充试验改用证明结构后，模型仍然全部通过。后续优先保留 Q14、Q15 这样的机制，比较条件化后的分布、全局可延拓性或递归不变量。先用浅层实例检验三项都能过关，再证明其中两项在后续某一层失效。不要用省略常量、量词或计算规则来提高难度。

## 复算与再出题

```bash
python -X utf8 scripts/check_lean_strategy.py paper01 paper02 paper03 paper04 paper05 paper20 paper06
python -X utf8 scripts/check_lean_strategy.py --paper-pdfs /path/to/pdfs paper20 paper06
python -X utf8 scripts/report_lean_strategy.py --release paper20
python -X utf8 scripts/strategy_extension_certificates.py
```

第一条离线重建匿名包、核验所有轮次的题面哈希、作答与判分。第二条可选，把原始 PDF 命名为 `编号v1.pdf` 或 `编号.pdf`，逐一比对 SHA-256。第三条核验前 20 题与各自筛选记录一致，并检查含补充题的题册。第四条用 SymPy 复核部分有限计算，包括 Q01–03、Q06–08、Q12–20 和早期版本中的算例。纸面证明、题意、论文与改编的对应关系仍需人工阅读。仓库不分发这些 PDF。

要对新模型复测，可按 [Lean 盲测步骤](lean_strategy.md#重新盲测) 将题库参数换成 `outputs/paper_strategy/paper20/questions.jsonl`，每包 10 题。补充题使用 `outputs/paper_strategy/paper06/questions.jsonl`，每包 4 题。两组分开生成匿名包并单独核分。只把 `public` 下的题包交给答题者。
