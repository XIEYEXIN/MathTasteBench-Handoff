# 从近期数学论文到策略选择题

[12 月 19 日续作](#switches) · [72 道配对题与两轮作答](paper_strategy_switches.md) · [原 24 题](paper_strategy_questions.md)

目前共 **52 篇论文、100 道策略题**。[总清单](../outputs/paper_strategy/full100.json)按冻结文件与哈希引用各批原题。GPT-5.6-Sol medium 双顺序筛选合计 77/100，分批独立复测为 **73/100**（16+4+49+4）。各批按前轮反馈迭代，同源三题有相关性，尚未统一重测。[单篇诊断](#diagnosis)与早期改写稿不计入 100 题。论文试验单列，未并入正式集。

清单顺序为前 24 题、07–10 各批的 a、b、c 问卷、末批 4 题。中间 72 题的题册按来源合并展示，可用每道题的 ID 对照清单。复测时须按各批分包，避免同一答题者看到同一分叉的多个条件。以下命令回放清单中的独立复测。

```bash
python -X utf8 scripts/blind_batch.py summary --questions outputs/paper_strategy/full100.json
```

## Q97–Q100 · 末批四篇

从本轮检索的 80 份全文中再取四篇，均与前 96 题的来源互异。保留判优需要的中间结构，减少逐项枚举。独立审题后明确 Q98 的置换群为指定的 S₃。随后[同时冻结两轮](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/ee669b2)，每轮用两个全新上下文，每包四题。下表将两种顺序的作答还原为原选项字母。

| 题目 | 下一步判断 | [筛选](../outputs/paper_strategy/paper12/eval/results/responses.jsonl) | [独立复测](../outputs/paper_strategy/paper12/replication/results/responses.jsonl) |
|---|---|:---:|:---:|
| [Q97](paper_strategy_questions.md#q97) | 两个单独都保留子群的对合，配对后能否排除公共不变子群 | BB | BB |
| [Q98](paper_strategy_questions.md#q98) | 压缩等变矩阵时能否保留行列式符号 | CC | CC |
| [Q99](paper_strategy_questions.md#q99) | 两条边接通分支后，如何用归一化逆矩阵恢复混合项 | AA | AA |
| [Q100](paper_strategy_questions.md#q100) | 固定两个系数后，两个频点的展开能否同时补全 | BB | BB |

四题共 16 次全对。Q98 已给出标准平面的复数表示，Q100 已知一组特解，因而可直接转入二维行列式和多项式整除。缩短计算并未保留预期难度。四篇均按原计划收录，不能用这四题估计整个领域的难度。复核用 `scripts/check_lean_strategy.py paper12`，有限判据见 `scripts/paper_switch_certificates.py`。两者都不能替代对证明的人工复核。

## 12 月 18 日首批试验

[24 题与逐题出处](paper_strategy_questions.md) · [前 20 题](../outputs/paper_strategy/paper20/questions.jsonl) · [补充 4 题](../outputs/paper_strategy/paper06/questions.jsonl) · [逐题统计](../outputs/paper_strategy/paper20/comparison.json) · [检索脚本](../scripts/scan_paper_strategy.py)

**建议优先找论文明确说明某条路线缺了什么，再回到修复引理之前出题。** 这能找到可靠的判优依据。若三条路线中只有一条提及那个障碍，模型往往直接选中它。更有价值的分叉是三条策略都满足眼前条件，只有一条还能满足后续的全局要求。

2026-12-18 的试验取自 24 篇不同的 arXiv 预印本。GPT-5.6-Sol medium 在前 20 题的独立复测中双顺序通过 **16/20**，补充 4 题两轮都通过 **4/4**。论文题保留为独立试验，不计入正式 350 题或既有尝试集。近期上传、题目领域和论文声称解决的问题，都不足以证明单道改编题的难度或原论文结论已得到验证。

### 怎样找论文

1. 从 [组合数学](https://arxiv.org/list/math.CO/recent)、[概率论](https://arxiv.org/list/math.PR/recent)、[度量几何](https://arxiv.org/list/math.MG/recent)、[经典分析](https://arxiv.org/list/math.CA/recent)和[泛函分析](https://arxiv.org/list/math.FA/recent)的近期列表开始。先读题目、摘要和引言最后的证明路线图，再看关键引理的使用处。追踪开放问题时可从一篇论文的参考文献找到旧界、旧构造或被反例推翻的推广。仅凭标题里的“证明了某猜想”不能判定论文影响或正确性。
2. 本次取各分类首屏各 50 条，按 arXiv 编号去重得到 227 条。按上述顺序首次遇到的条数为 50、49、43、46、39。按能否识别明确局部目标、有无对照路线和可复核证据选读 35 份 PDF，其中组合 18、概率 8、几何 5、经典分析 2、泛函分析 2。先用 20 篇，另取 4 篇做补充试验。这个过程有人工取样，不能据此估计全体论文有多少可用分叉。
3. 把分类列表保存成 HTML，选中的论文按 arXiv 编号和版本下载到仓库外。脚本第一个用法按编号去重并显示题目和作者，第二个用法在 PDF 中定位障碍提示语和后续可能的修复语，输出 PDF 页码、版本与 SHA-256。只读本地文件，PDF 处理需 `pdftotext`。列表不断刷新，历史题目复查以题册的固定版本为准。

```bash
python -X utf8 scripts/scan_paper_strategy.py CO.htm PR.htm MG.htm CA.htm FA.htm
python -X utf8 scripts/scan_paper_strategy.py /path/to/pdfs --limit 5
```

全文检索可从 `not sufficient`、`too weak`、`fails`、`one might`、`main difficulty` 开始，再看附近的 `instead`、`to overcome`、`we replace`。脚本把 1,800 个字符内、最多跨一页的邻近命中排在前面，仍需人工核对。反证法里取最小反例、引言复述他人工作、结尾的未解问题都可能误报。真正的修复也可能相隔数节。脚本是在初次取样后整理的辅助工具，不能自动复现人工选题。

### 两种证据与前缀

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

### 盲测结果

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

[8b63fca](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/8b63fca) 同时固定补充 4 题的两轮分包。题目来自四篇新论文，分别比较[局部解的拼接条件](paper_strategy_questions.md#q21)、[合并过程的双预算](paper_strategy_questions.md#q22)、[二进尺度求和中的分母修正](paper_strategy_questions.md#q23)、[矩形层次结构需要保留的统计量](paper_strategy_questions.md#q24)。Q21 与 Q23 有明示障碍，其余为节点改编。Q21 审查时发现若允许先修改给定解，再检验两个核空间的交集，另一项也可以成立。盲测前已将差值固定为调整前的输入。这批预先独立列出，不改变前 20 题分母。12 月 18 日的试验共 18 个作答上下文、102 份判断，无解析失败。paper04 第一包第二个返回键只给了四位，按唯一前缀及顺序恢复完整键，原始选项字母不变。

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

### 复算与再出题

```bash
python -X utf8 scripts/check_lean_strategy.py paper01 paper02 paper03 paper04 paper05 paper20 paper06
python -X utf8 scripts/check_lean_strategy.py --paper-pdfs /path/to/pdfs paper20 paper06
python -X utf8 scripts/report_lean_strategy.py --release paper20
python -X utf8 scripts/strategy_extension_certificates.py
```

第一条离线重建匿名包、核验所有轮次的题面哈希、作答与判分。第二条可选，把原始 PDF 命名为 `编号v1.pdf` 或 `编号.pdf`，逐一比对 SHA-256。第三条核验前 20 题与各自筛选记录一致，并检查含补充题的题册。第四条用 SymPy 复核部分有限计算，包括 Q01–03、Q06–08、Q12–20 和早期版本中的算例。纸面证明、题意、论文与改编的对应关系仍需人工阅读。仓库不分发这些 PDF。

要对新模型复测，可按 [Lean 盲测步骤](lean_strategy.md#重新盲测) 将题库参数换成 `outputs/paper_strategy/paper20/questions.jsonl`，每包 10 题。补充题使用 `outputs/paper_strategy/paper06/questions.jsonl`，每包 4 题。两组分开生成匿名包并单独核分。只把 `public` 下的题包交给答题者。

<a id="switches"></a>

## 12 月 19 日续作 · 一处条件改变，策略是否跟着变

[72 个决策与逐题来源](paper_strategy_switches.md) · [复算各题判优](../scripts/paper_switch_certificates.py) · [复算双顺序与跨条件成绩](../scripts/report_paper_switch.py)

**先定三种行动，再找三个能把它们区分开的证明状态。** 同一篇论文只取一个分叉。三道题的选项及其顺序、目标、已知进度完全相同，只有一个位置的条件不同。每个选项恰在一个条件下唯一可行。答题者看不到另外两种条件，也不知道三者的配对关系。这样能排除一种解释，即三题都答对只是因为模型一直偏爱某一种写法。它仍然可能用近邻、数值大小等捷径选中答案。

这批取自另外 24 篇论文，与 12 月 18 日的 24 篇不重合。明确借用原文障碍的有 S02、03、07、09–11、15、18、19、23、24，共 11 组。其余 13 组借用可定位的数学节点。每组有三道相关决策，统计时应同时报告题数与来源数。不能把它们当作 72 个独立研究问题。

### 扩大检索与核对误报

按下列顺序读取 [arXiv 数学分类](https://arxiv.org/archive/math) 的 `/list/math.分类/recent` 首屏，最多 50 条。先取 18 类再补 12 类。首屏合计 1,359 条，去重后 1,114 篇，覆盖上次的 227 篇，净增 887 篇。按反例、障碍、可验证的构造、估计损失等线索抽取 80 份 PDF 做全文检索，79 份是上次 35 份以外的材料。未对 1,114 篇逐篇通读。全文筛选和重点阅读也不能替代同行评议。

```text
DS GR AC RA OC AT GT LO DG CA CO PR SP GM RT OA MG FA
AP CV NA MP AG CT KT SG QA ST GN HO
```

旧检索规则在 80 份中给出 13 份邻近的障碍与修复词对、35 份只有障碍、32 份无障碍命中。新增 `--turns` 识别失去假设、转向新构造等表述，保留原先的距离与跨页限制，同一批变为 **20 / 35 / 25**。新命中 7 篇，回看段落有 4 篇确实说明了困难和应对。另三处暴露了检索噪声。这些是调参材料上的观察，不能据此声称新论文的检索准确率。

| 新增位置 | 回读判断 |
|---|---|
| [双层优化 p.18](https://arxiv.org/pdf/2612.28016v1#page=18) | 原来的凸次梯度关系失效，需要核对凸包接触点。用于 S11 |
| [距离代数 p.20](https://arxiv.org/pdf/2611.22513v1#page=20) | 多个恒等分量共享端点，经分解后才能配对。用于 S10 |
| [抛物面解耦 p.4](https://arxiv.org/pdf/2612.26385v1#page=4) | 只用中心得到短边尺度的误差，转用共享频率。与上次材料重合 |
| [多项式 Bernstein 问题 p.4–7](https://arxiv.org/pdf/2612.27914v1#page=4) | 欧氏范数的二阶检验缺乏有效方向，换范数后还要控制扰动的切向代价。值得继续挖掘 |
| [同伦论 p.2](https://arxiv.org/pdf/2612.21622v1#page=2)、[量子通道 p.44](https://arxiv.org/pdf/2612.29236v1#page=44)、[顶点代数 p.3](https://arxiv.org/pdf/2612.24660v1#page=3) | 依次是普通叙述中的过渡、下一节开头和含反例字样的页眉，均不足以构成分叉 |

[原始列表](../outputs/paper_strategy/search_20261219/listings.tsv)保留各分类的编号顺序。[抽样记录](../outputs/paper_strategy/search_20261219/sample.tsv)按抽样次序保存 80 篇的 arXiv 版本、PDF 哈希、两种检索结果、扩展检索首个词对的起始页和入题编号。列值 `pair` 指检测到邻近词对，`block` 只有障碍词，`none` 无命中。个别未入题的 PDF 提取文字时曾有字体警告，故无命中不能当作没有障碍。

### 冻结和计分

每批 6 篇论文、18 题。把每个分叉的三个条件分散到 a、b、c 三份问卷，每份各含 6 个不同来源，原序 A/B/C 各为优选两次。每份再用 `blind_batch.py` 生成两个匿名包，随机化逐题顺序和原序、轮换所在的包。每位评测者最多见到同一来源一次。独立数学审题先看打乱的题面，再读证明，技术问题在冻结前修正。S11 的一个实例本身严格凸，故改成“允许非凸”。S13 的图论用语若限定为简单路径，会让所有选项成立，故明确允许重复顶点、重复边，并且能看到中心标签。

所有作答均为 GPT-5.6-Sol medium 新上下文（`fork_turns="none"`），只读一个匿名包，禁止另查文件、联网或使用计算工具。只收键前缀和字母，按包内顺序与唯一前缀校验并回填完整键。paper07b 复测第一包首键、paper08c 与 paper10a 复测第二包首键只返回四位，均能唯一匹配，选项字母未改。两轮各用 24 个独立上下文，原题全部独立复测，无按难度删题。

**双顺序通过**指同一条件的两种顺序都选对。**整组通过**要求同一篇论文的三种条件共六次全对。整组分数更严，不能和单题双顺序率混用。**两轮共同通过**要求同一条件在筛选和独立复测中合计四次全对。题册中记录的字母已换回原序，原始字母、匿名键、评测者和包哈希在各批次目录中。

| 轮次与检验对象 | 筛选双序 | 复测双序 | 两轮共同通过 | 整组筛选 / 复测 |
|---|---:|---:|---:|---:|
| [07 局部可行与全局成立](paper_strategy_switches.md#s01) | 16/18 | 15/18 | 14/18 | 4/6 · 4/6 |
| [08 中间量与消去机制](paper_strategy_switches.md#s07) | 17/18 | 18/18 | 17/18 | 5/6 · 6/6 |
| [09 先选一步再延拓](paper_strategy_switches.md#s13) | 8/18 | 8/18 | 6/18 | 1/6 · 1/6 |
| [10 续选与最坏情况](paper_strategy_switches.md#s19) | 12/18 | 8/18 | 7/18 | 3/6 · 1/6 |
| 合计 | 53/72 | 49/72 | 44/72 | 13/24 · 12/24 |

筛选单次答对 117/144，复测 108/144，复测中原序 53/72、轮换 55/72。两个阶段共 288 个判断，均可解析。共有 10 个分叉两轮十二次全部通过。反过来，5 个条件在四次作答中始终选中同一错误内容，集中于 S14 的三个条件和 S23 的甲、丙两个条件。前两批合计复测 33/36，后两批合计 16/36。各批次的领域和计算量不同，不能将这一下降全部归因于先选再延拓。

按证据分组，原文明示障碍的 11 篇筛选 27/33，复测 26/33。取证明节点再人工设计竞争项的 13 篇筛选 26/39，复测 23/39。检索原文障碍有助于确定判据，本轮观察不到它本身能保证难度。各组按来源聚集，且没有将改编方式随机分配给论文。

07 在 [1053f58](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/1053f58) 固定题面和首次分包，保留全批复测。[5fa6663](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/5fa6663) 记录首轮结果和复测分包。08、09、10 分别在 [0574fcb](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/0574fcb)、[7d5e144](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/7d5e144)、[f8c1d9e](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/f8c1d9e) 同时固定两轮。各批 `eval/results` 是筛选，`replication/results` 是整批独立复测，[例如 09a 的逐次作答](../outputs/paper_strategy/paper09a/replication/results/responses.jsonl)。两轮用同一题面及提示词，重新生成匿名键、分包和上下文。各条件的对错有相关性，且题目按前轮结果改进过。单独展示较难的批次是方法探索，不能回填为全库成绩。

### 哪些分叉值得保留

- **把有希望的起点和可完成的证明分开。** [S01](paper_strategy_switches.md#s01) 删除 238 后，补入 138 能排到第七步，补入 278 可以排完十三步。复测两次都选了 138。同样的 138 在删除 127 时却是唯一正确答案。这是同一行动在另一种条件下确实很强的例子。
- **排除直接读出答案的充分条件。** [S03](paper_strategy_switches.md#s03) 只测绕数对应的频率便能淘汰两个错误选项。[S05](paper_strategy_switches.md#s05) 的整除关系能提示特征线是否分裂。08 进一步让三项通过低阶检验，仍未能降低复测成绩。以 [S09](paper_strategy_switches.md#s09) 为例，筛选失误只发生在一种条件的一个顺序，复测已全对。增加项数和使用高阶术语都缺乏稳定效果。
- **把后续自由度写清楚。** [S16](paper_strategy_switches.md#s16) 对两个子图都要证明，而各自可用不同的后续选择。错误起点也能过四至五层。[S17](paper_strategy_switches.md#s17) 在偏移量 14 时，停在 25 比停在 23 好，但 235 胜过 255。这个条件的复测两次都选 25。分别给出固定后续、自由补全、最坏回应三种不同的比较对象，常能发现题意中缺掉的量词。
- **让错误的起点也能完成证明。** [S23](paper_strategy_switches.md#s23) 的三种分区都保留真实性，考察给定规则下能否控制最坏分支的深度。甲、乙、丙的最优比较分别是 zx、xy、yz，深度都为 4，其他起点都要 5。若只比较当前负混合项绝对值最大的一对，会依次选 xy、yz、xy，三次全错。模型 12 次作答中有 11 次和这个简单规则一致。以甲为例，三个起点两边还需的最少层数分别是 (4,2)、(3,4)、(2,3)。xy 的第二支很短，但第一支将总代价推到 1+4。zx 的两支加上首次比较都在四层内。这几对数字可以用来做减少枚举量的对照，冻结原题不含这些提示。[S22](paper_strategy_switches.md#s22) 筛选三题全对，复测只有一题双序通过，不能以单次运行断定选择稳定。

这些解释来自可复核的数学判据和选项分布。评测者只给出字母，因此不能断言某个具体推理过程发生过。特别是有限搜索量较大的题，低通过率可能来自心算或枚举成本。要测试研究判断，下一步应把可机械复算的中间量单独作为控制条件，再观察是否仍然选错。

<a id="diagnosis"></a>

### 单篇诊断 · 靠近被删指数是否足够

[S14](paper_strategy_switches.md#s14) 来自 [Hibi 与 Miyashita 的单项式曲线](https://arxiv.org/pdf/2612.20699v2#page=3)。原例的 Hilbert 分子系数是 (1,33,147,146,147,33,1)。我们只保留寻找严格局部低谷这一步，不能从局部低谷推断编辑后的曲线仍为 Gorenstein。剔除 62、52、38 时，正确补入的指数依次为 39、64、51，最近的候选依次为 64、51、39。模型在筛选与全批复测共 **12 次**全选最近项，均错误。

在看完上述结果后选择这一题族做[独立诊断](../outputs/paper_strategy/paper11/questions.jsonl)。题目每次只发一题，四种版本各覆盖三次删除，每题两种顺序交给不同新上下文。同包题数可能影响可用推理量，故单题原版也重新测。[四种版本与分包](https://github.com/XIEYEXIN/MathTasteBench-Handoff/commit/9928413)在诊断作答前固定。第 8、9、10 包第一次运行被中断，未返回选项，用三个全新上下文重发原包，按实际评测者记录。它们是同一来源的配对控制，未并入 72 题，也没有用来修改原成绩。

| 条件 | 双序通过 | 单次选最近指数 | 改动 |
|---|---:|---:|---|
| 原版单题 | 1/3 | 1/6 | 同一题单独发放 |
| 隐去删除记录 | 1/3 | 1/6 | 只列出删除后的集合，最近项由后台按原删除值统计 |
| 补充和集计数 | 3/3 | 0/6 | 提供每种插入的二次与三次和集大小 |
| 让最近项正确 | 3/3 | 6/6 | 保留正确插入，仅改变一个或两个干扰项 |

例如删除 38 时，三种插入的二次和集大小同为 217，三次分别是 546、546、545。取二阶差分得到 h₂ 都为 148，h₃ 依次为 147、147、146，而 h₄ 均为 147。只差一个三次和就决定是否出现严格低谷。计数版只给出原始和集大小，仍需知道怎样从级数得到分子。

**最接近被删指数的选法没有稳定复现。** 六题一包时最近项被选中 12/12 次，单题原版仅 1/6。按删除 62、52、38 排列，单题原版的原序与轮换选择还原为 AA、BC、BB，隐去删除记录后是 AB、BB、BB。两版均为单次答对 3/6、双序通过 1/3，双序通过的条件却不同。不能据此将原错误归结为模型总会选近邻，也不能将变化全部归因于题包长度。分包、上下文和采样波动都可能有影响。

给出和集计数后，三题均双序通过。让正确项最近也得到相同成绩，但该版本同时更换了干扰项。删除 52、38 时保留了各选项的 (h₂,h₃,h₄)，删除 62 时部分数值也变了。这两个满分都不能单独证明模型采用了某条策略。这里只有一个事后挑出的来源，每版三个相关条件，没有估计总体效应。

**下一轮优先把机械计算与路线选择拆开。** 对新论文同时冻结原题与给出中间量的版本，固定每包题数，用不同评测者交叉作答。中间量应保留下一步数学判断，例如给出和集大小，留给模型判断怎样恢复分子。若提供计算就让差距消失，应将该题标作计算敏感，另找一个仍需比较证明路线的切点。

[单题作答](../outputs/paper_strategy/paper11/eval/results/responses.jsonl) · [题面及诊断分包](../outputs/paper_strategy/paper11/eval/freeze.json)

### 如何回放本轮

```bash
python -X utf8 scripts/scan_paper_strategy.py /path/to/pdfs --turns --limit 3
python -X utf8 scripts/check_lean_strategy.py --paper-pdfs /path/to/pdfs paper07a paper07b paper07c paper08a paper08b paper08c paper09a paper09b paper09c paper10a paper10b paper10c paper11
python -X utf8 scripts/paper_switch_certificates.py
python -X utf8 scripts/report_paper_switch.py
```

没有原始 PDF 时去掉第二条的 `--paper-pdfs /path/to/pdfs`，仍能核对题面、分包、答案及评测者是否复用。第三条对照冻结选项重算每一项的有限判据，包含整数行列式、有理数上下界、子集搜索及动态规划。它不替代论文证明的人工复核，也没有用 Lean 验证论文。第四条检查一处替换是否足以还原三个条件、三个优选是否恰好覆盖三个选项、两轮答案及诊断，校验合并题册。维护者修改题册模板时可另用 `--write` 重建。

后续评测从各批 `questions.jsonl` 生成新包，不要把合并题册或版本间的对应关系交给同一答题者。07–10 的 a、b、c 各单独制包，包大小 6。11 的诊断题必须一包一题。正式 350 题与此前 24 道论文题完全保留。
