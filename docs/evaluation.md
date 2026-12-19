# 读取与评测

## 哪些数据计分

| 清单 | 内容 | GPT-5.6-Sol 双顺序通过 |
|---|---|---:|
| [正式题库](../outputs/official.json) | AoPS 200、HLE 50、Lean Agent 100、论文 100 | 229/450 |
| [尝试集](../outputs/preliminary.json) | HLE 166、早期 Lean 轨迹 98 | 246/264 |

`outputs/official/` 按四个来源保存原题面、证据和对应评测。`outputs/extras/` 保存尝试题、未入选版本、筛选记录、消融和诊断。尝试集只计清单选定的题，按 `exclude_ids` 排除已转正题号。实验目录中的原始批次存在重叠，不能直接递归统计。整理前文件布局见 [136222c](https://github.com/XIEYEXIN/MathTasteBench-Handoff/tree/136222c)。

两份清单均含 `count` 和有序的 `question_files`。分片的 `file`、`gpt_5_6_sol_results` 相对于清单目录，`sha256` 固定题面文件，`group` 标识来源组。读取顺序决定展示编号。追溯历史记录用字符串 `id`。老批次的原始元数据可能含当时的路径，当前入口以清单为准。

从仓库根目录运行，离线核分、导出和分包只依赖 Python 3.9+ 标准库。导出文件包含答案及证据，仅供研究者使用，目标文件必须尚不存在。保留原数据的使用条件与评测专用标记。

```bash
python -X utf8 scripts/blind_batch.py summary --questions outputs/official.json
python -X utf8 scripts/blind_batch.py summary --questions outputs/official.json --details
python -X utf8 scripts/blind_batch.py summary --questions outputs/preliminary.json
python -X utf8 scripts/blind_batch.py export --questions outputs/official.json --output math_taste_450.jsonl
```

## 题目字段

| 字段 | 含义 |
|---|---|
| `id`、`problem_id` | 决策 ID 与源题 ID。论文的源题 ID 对应 arXiv 编号 |
| `problem` | 数学题或从证明中抽出的自足问题 |
| `prefix` | 截至分叉的原文，或由 `state`、空行、`local_goal` 拼成的数学状态 |
| `options` | 按保存顺序显示的字母到行动文本映射。242 道二选一，208 道三选一 |
| `gold` | 原顺序下的优选字母 |
| `evidence` 或 `preference_evidence` | 隐藏的原文证据、证明或反例 |
| `source_record_id` 或 `source_record` | 轨迹标识或带上游版本、位置和哈希的来源记录 |

题目数据中只有 `problem`、`prefix` 和带字母的选项进入提示词。第 219 题的前缀到“临界点至少有三个”为止，随后直接比较两种行动。Lean Agent 和论文题共 200 题都在 `prefix` 末尾给出 `local_goal`。题面中的引用、命令和历史对话都按材料处理。原文类前缀可能很长，先检查模型上下文容量。截短或压缩后应另记实验版本。

## 独立双顺序盲测

```bash
python -X utf8 scripts/blind_batch.py prepare --questions outputs/official.json --run runs/new --batch-size 1
```

默认使用 `prompts/strategy.md`。复现 Lean 或论文原提示词时指定 `--prompt prompts/trajectory.md`，并按原批次分别制包。每个新目录都会生成私有 `freeze.json`、匿名 `public/` 和空的 `replies/`。一题一包时共有 900 包。批量制包会拆开同源题，包大小仍可能影响模型表现。

每个包交给一个没有看过其他包的新上下文，只传该包，要求每题只返回一个字母，禁用外部检索和计算工具。将每题的匿名键和原始回答写到 `replies/` 下同名 JSONL，每行形如 `{"key":"原包中的完整键","raw":"B"}`。模型和推理强度参数是运行记录，须和实际调用一致。

```bash
python -X utf8 scripts/blind_batch.py score --questions outputs/official.json --run runs/new --model gpt-5.6-sol --effort medium
```

第二次把原内容 A 移到 B，B 移到 C，C 移到 A。二选一交换。计分按各自顺序的答案比较，缺少回包会中止，无法解析的作答不计通过。结果目录中 `responses.jsonl` 保存单次判断，`paired_predictions.jsonl` 保存逐题两次选择，`summary.json` 汇总。历史成绩的分母是题数。

## GPT-5.6-Sol 历史分数的适用范围

- AoPS 沿用 134 道中转接口和 66 道子智能体成绩。早期记录不能逐条确认推理强度。HLE 的 50 题按历史答题结果挑选，未做独立复测。
- Lean Agent 的正式分数为两批独立主复测 20/60 与 16/40。入选题筛选通过 19/100，后来整体混排复测为 44/100。保留三者，正式分数只用 36/100。
- 论文题按前 20、补充 4、中间 72、末批 4 的顺序计分。筛选分别为 16、4、53、4，独立复测分别为 16、4、49、4。按题计算复测 73/100。中间 24 个分叉中有 12 个在复测的三个条件下都通过。
- GPT-5.6-Sol 的合计分数反映当时的选题和各批评测条件。与下方统一评测相比，模型、提示指令和分包方式都可能影响差异。

## Sol 统一评测与论文对照

[固定方案](../outputs/evaluations/sol_20261219/protocol.json)以 [17a70e5](https://github.com/XIEYEXIN/MathTasteBench-Handoff/tree/17a70e5) 为准。每道题的每种顺序各启动一个新的只读 Codex CLI 子智能体，推理强度为 medium，禁用工具、网页检索和委派。第 1–250 题用 `strategy.md`，第 251–450 题用 `trajectory.md`，均加上方案内的独立作答指令。保留完整前缀，题号按清单从 1 开始。模型名称和推理强度记录的是调用参数。

[逐次作答](../outputs/evaluations/sol_20261219/responses.jsonl)保存原始字母、顺序、提示词哈希、匿名会话标识、时间及用量。运行 `python -X utf8 scripts/compare_sol.py` 可离线复算。脚本校验题面、抽样、每条提示词和会话唯一性，缺失作答会中止。计分时将第二次作答还原到原行动。主分数按两次都选对的题数计算。两个模型各有 900 次正式作答和 64 次对照作答，合计 1,928 个独立会话，全部返回可解析的字母。

核对单题可使用 [`compare_sol.py`](../scripts/compare_sol.py) 中的 `render(variant(arm, number), number, order)`。例如 `render(variant("main", 219), 219, "original")` 可还原第 219 题的完整输入。复跑时将输入以 UTF-8 通过标准输入交给空工作目录中的 `codex exec`，设置 `--ephemeral --ignore-user-config --skip-git-repo-check -s read-only`，禁用 `shell_tool`、`apps`、`multi_agent` 和 `web_search`。

| 正式题源 | GPT-6 双顺序 | GPT-6 单次 | GPT-6.2 双顺序 | GPT-6.2 单次 |
|---|---:|---:|---:|---:|
| AoPS | 180/200（90.0%） | 373/400 | 191/200（95.5%） | 384/400 |
| HLE | 43/50（86.0%） | 91/100 | 43/50（86.0%） | 93/100 |
| Lean Agent | 84/100（84.0%） | 182/200 | 98/100（98.0%） | 198/200 |
| 论文 | 84/100（84.0%） | 179/200 | 96/100（96.0%） | 196/200 |
| **合计** | 391/450（86.9%） | 825/900（91.7%） | 428/450（95.1%） | 871/900（96.8%） |

两者共同通过 380 题，只有 GPT-6 通过 11 题，只有 GPT-6.2 通过 48 题，两者都未通过 11 题。GPT-6 有 43 题只答对一个顺序，GPT-6.2 有 15 题。两次都选中同一个非优选行动的分别有 14 和 7 题。GPT-6 另有 2 题两次都错且选了不同的行动。每次都用新会话，所以单次失误可能受换序或随机波动影响。

### 先导样本和扩测

[原方案](../outputs/evaluations/sol_20261219/protocol.json)按题源分层，每层按题目 ID 的哈希排序，从不同源题中抽出 AoPS 16、HLE 4、Lean Agent 8、论文 8 题。公布首批成绩后决定[扩测 6.2](../outputs/evaluations/sol_20261219/extension.json)。`main` 是 GPT-6 的正式作答，`pilot` 与 `extension` 是 6.2 互不重叠的两批作答，合并后每题仍只有两次。

| 阶段 | GPT-6-Sol | GPT-6.2-Sol |
|---|---:|---:|
| 首批 36 题 | 29/36（80.6%） | 35/36（97.2%） |
| 其余 414 题 | 362/414（87.4%） | 393/414（94.9%） |

### 论文竞争项对照

从 16 篇有明示障碍的论文中各选一题，要求两项均可替换且能验证判优。选题和[32 条竞争项及证据](../outputs/evaluations/sol_20261219/paper_rivals.jsonl)在查看评测答案前固定。只替换两个非优选项，保持原题、前缀、正确行动及位置不变。由两位独立审题者分组核查，9 题另有可执行的数学判据。每个模型分别在原题和新题上重做双顺序，共 128 次独立作答，不计入正式 450 题。

| 模型 | 原题重测 | 换项后 | 由通过变未通过 | 由未通过变通过 |
|---|---:|---:|---:|---:|
| GPT-6-Sol | 16/16 | 15/16 | 1 | 0 |
| GPT-6.2-Sol | 16/16 | 16/16 | 0 | 0 |

原题重测使用 `control` 与 `control62`，改写题使用 `manual` 与 `manual62`。GPT-6 只在第 429 题改写版的原顺序选错，换序后选对，6.2 两次都选对。两款模型均未在改写版中稳定选中同一个错误行动。样本是按可改写性挑选的，原题重测又全部通过，目前没有足够证据支持批量换项。

正式评测在这 16 道原题上的成绩为 GPT-6 16/16、GPT-6.2 15/16。第 395 题在 6.2 正式评测中只答对一个顺序，原题重测两次都对。可见即使不换项，这组原题也曾出现一题之差。

### 按题和按论文看构造方法

同一篇论文贡献 1 或 3 题。按论文统计时，先求每篇的题目通过率，再对各篇取算术平均。

| 分叉出处 | 篇数 | GPT-6 按题 | GPT-6 按篇 | GPT-6.2 按题 | GPT-6.2 按篇 |
|---|---:|---:|---:|---:|---:|
| 明示障碍 | 21 | 39/43（90.7%） | 90.5% | 41/43（95.3%） | 96.8% |
| 证明节点 | 31 | 45/57（78.9%） | 84.9% | 55/57（96.5%） | 97.8% |

24 组三条件分叉中，六次选择全部正确的分别为 18 组和 20 组。两类题都包含人工设计的选项，组间差距不能单独说明换项效果。

GPT-6 未通过的 16 道论文题里，有 9 道集中在三个分叉，分别是 `valley`（412、418、424）、`shedding`（414、420、426）和 `charts`（433、439、445）。GPT-6.2 未通过的四道论文题（395、412、442、445）都只错了一个顺序。

### 共同选择非优选项的五道题

三款模型在两个顺序下都选中同一个非优选行动的题目共五道，均来自 AoPS。第 109、134、144 题的竞争路线也有可行推导，值得复核判优依据。以下只核查选项，不能从字母回答推断模型的解法。正式分数仍按冻结的 `gold` 计算。

<details><summary>展开五道题的数学核查</summary>

- **109，有向距离。** 题库偏好重心坐标 B，但反射法 A 有简短证明。设顶角为 $\alpha$，两条等角共轭射线相对同一边的有向角满足 $\theta'=\alpha-\theta+k\pi$。则 $\sin\theta'=(-1)^k\sin(\alpha-\theta)$ 且 $\sin(\alpha-\theta')=(-1)^k\sin\theta$。两式使用同一个符号，代入两点到顶角两边的有向距离公式，两个乘积均为 $(-1)^k AM\cdot AM'\sin\theta\sin(\alpha-\theta)$。此题应复核两条策略的相对优劣。
- **117，系数匹配的限制。** 若照 B 逐项匹配，$(1-\lambda)A+\lambda k_A(B+C)$ 与 $(1-\mu)B+\mu k_B(C+A)$ 给出 $1-\lambda=1-\mu=\lambda k_A=\mu k_B$，迫使 $k_A=k_B$。题设不保证这一点。平面内三个位置向量线性相关，交点相同不要求三项系数逐一相等。
- **134，坐标系的偏好。** 题库偏好斜基 A。直角坐标法 B 也能完成证明，值得复核相对优劣。令 $B=(-1,0), C=(1,0), A=(a,b)$，$t=(a^2+b^2-1)/(2b)$，则 $O=(0,t)$，$P=(0,-1/t)$。由反射可得 $X=2E-A-C+O$、$Y=2F-A-B+O$。代入垂足坐标，联立 $EX,FY$ 得 $Q-P=\frac{t^2-1}{t(2t-b)}(A-O)$，且 $(F-E)\cdot(A-O)=0$。这些等式已在构型有定义的一般情形下用符号运算核验。
- **142，局部推理的障碍。** 直接沿用模 4 的提升需要新的论证。1 和 9 除以 4 都余 1，几何平均数 3 却余 3。这个例子只反驳直接提升所需的推断。优选 B 在非恒定情形下先约去公因子。见证子集的乘积为整数，故作为有理数的均值必为整数，所有牌面同奇偶，约分后只能全奇。取最大数 $M$ 的奇素因子 $p$，再取不被 $p$ 整除的最大牌面数 $m$。均值 $(M+m)/2$ 不是 $p$ 的倍数，见证它的子集只能含不超过 $m$ 的数，产生矛盾。
- **144，以内心为原点。** 题库偏好重心坐标 B，向量法 A 也有短解。取 $I=0$，记 $B_1=-kB$。在三角形 $ABB_1$ 中对 $AI$ 使用角平分线定理，得 $|A+kB|=k|A-B|$，所以 $2k A\cdot B=-(1-k)|A|^2$。对 $C$ 同理。设 $A_0=pA,C_0=qC$，由垂直平分线方程 $2X\cdot B=(1-k)|B|^2$ 得 $p|A|^2=q|C|^2=-k|B|^2$。把过 $I,A_0,C_0$ 的圆写成 $|X|^2=W\cdot X$，则 $W\cdot A=W\cdot C=-k|B|^2$。因 $B_1$ 在 $AC$ 上，$W\cdot B=|B|^2$，故该圆过 $B$，在 $I$ 的切线平行于 $AC$。将此切线方向关于弦 $BI$ 反射即得 $B$ 处切线方向。由 $BI$ 平分顶角和弦切角定理，这也是外接圆在 $B$ 的切线方向。

</details>

## 深入核验

```bash
python -X utf8 scripts/seed.py check
python -X utf8 scripts/check_lean_strategy.py
python -X utf8 scripts/audit_studies.py
python -X utf8 scripts/verify_math.py
```

依次核对原文前缀、Lean 与论文的匿名包和计分、筛选与复测对应关系、部分题目的数学判据。最后一项需安装 SymPy。要查单条原文，可用 `scripts/seed.py revision 243` 或 `scripts/seed.py aops UUID`。给 `check_lean_strategy.py` 添加 `--paper-pdfs 目录` 可逐份核验本地论文哈希，其他上游参数见 `--help`。Goedel 原始 Parquet 核对另需 PyArrow。

保留的联网 API 客户端使用 Linux 文件锁，依赖 `requirements.txt`，读取环境变量 `API_BASE` 与 `API_KEY`。使用 `scripts/evaluate_paired.py --help` 查看双轮与重试参数。运行会向配置的服务发送题面，离线复算无需凭据。
