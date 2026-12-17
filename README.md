# MathTasteBench

MathTasteBench 测试模型在数学证明中选择下一步策略的能力。模型看到原题、当前证明进度和两到三条候选策略。旧题集保留分叉前的推理，新 Lean 实验把进度压缩成自足的数学状态。每题分别按原顺序和换序作答，**两次都答对才计为通过**。

| 题集 | 用途 | 题数 | GPT-5.6-Sol 双顺序通过率 |
|---|---|---:|---:|
| [正式题集](outputs/official.json) | AoPS 长证明、HLE 难题精选与 Lean 数学策略 | 310 | 45.2%（140/310） |
| [尝试题集](outputs/preliminary.json) | HLE 造题实验 166 题、Lean 证明轨迹实验 98 题 | 264 | 93.2%（246/264） |

两份清单按改造题 ID 去重，保留同一源题的不同分叉。正式集沿用[原 250 题](https://github.com/XIEYEXIN/MathTasteBench-Handoff/blob/1336cf7/outputs/official.json)的历史成绩（120/250），加上 Lean 60 题的独立主复测（20/60）。整套 310 题尚未统一独立复测。

[造题方法](docs/benchmark.md) · [复算成绩](#复算成绩) · [本地盲测](#本地盲测) · [克隆与同步](#本地与服务器同步)

## Lean 数学策略 60 题

[题册和解析](docs/lean_strategy_60.md) · [冻结题库](outputs/lean_strategy/challenge60/questions.jsonl) · [逐题作答对照](docs/lean_strategy_results.md) · [主复测原始作答](outputs/lean_strategy/challenge60/eval/results/responses.jsonl) · [独立重复原始作答](outputs/lean_strategy/challenge60/replication/results/responses.jsonl) · [研究记录与复算说明](docs/lean_strategy.md)

2026-12-17，GPT-5.6-Sol medium 在同一套 60 道三选一题上**独立主复测通过 20/60（33.3%），独立重复通过 21/60（35.0%）**。两轮共同通过 17 题。另有 10 题四次都选了同一条错误策略。入选题的历史筛选成绩为 12/60（20%）。这 60 题按题册顺序列为正式集第 251–310 题。独立重复成绩单列，尝试集仍为 264 题。

共从 [Goedel-Prover-V3](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train) 和 [Leanstral 1.5](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results) 的 155 个源题筛选 171 个版本，进行 23 轮盲测。首套 50 题独立复测 11/50。为增加不等式以外的题目，保留全部 50 题，补入 10 道筛选通过的 Leanstral 题，重新冻结并整套盲测。60 题中 Goedel 40 题、Leanstral 20 题。该通过率描述经筛选的题库，不能直接推断未筛选轨迹的难度。

每题给出可追溯的证明进度、具体局部目标和三条人工设计的策略，题解列出优选依据与竞争项失效的情形。例如 [Q04](docs/lean_strategy_60.md#q04) 比较三种局部搜索，判断何种操作不会停在次优环排列。[Q25](docs/lean_strategy_60.md#q25) 比较计数时保留哪些集合，[Q55](docs/lean_strategy_60.md#q55) 要求贪心删除时任意打破平局仍能留下足够多的顶点。

双顺序成绩也受策略选择一致性的影响。事后发现仅选字符数居中的选项、并列时独立均匀抽取，也能期望通过约 18.17 题。建议结合[长度对照、单次正确率和误判实例](docs/lean_strategy.md#长度和猜测基线)解读。

## 早期实验与发现

- **长前缀尚未达到难度目标。** 两来源首轮共 60 题，通过 53 题（88.3%）。[新试作](outputs/lean_detour/late15/questions.jsonl)保留证明代码、工具调用和反馈，前缀中位数从 20,319 增至 98,494 字符。4 道真实 Detour 和 2 道人工竞争题均通过双顺序盲测。两批源题不同，无法据此判断前缀长度的独立作用。
- **数学决策可能早于 Lean 报错。** 复核时发现两题在首次采用受阻路线前已写过修复思路，需要把切点前移。4 道真实 Detour 仅 Goedel 2952 能在后半程截题。它有 22 万字符的前缀，但对照多项式中可用的正项就能区分两种配对。
- **同题失败尝试可以提供竞争思路。** Leanstral FATE-M_053 用第 4 次尝试构造前缀，从第 3 次尝试提取两个想法，合成用顶点 0 的像和循环型判断置换的策略。模 6 的半周旋转和一个反射具有相同的两项信息。这个反例为人工竞争项提供了判优依据，原始尝试未完整采用该组合。
- **HLE 的优选方向取决于具体分叉。** 后续 50 道 Revision 中，28 题优选原解，22 题优选修订解。25 道同源题的五种题面通过数为 19–22 题。[消融记录](docs/hle_revision_study.md)

[Lean 逐题记录与来源](docs/lean_proof_trajectories.md) · [长前缀批次的双顺序作答](outputs/lean_detour/late15/eval/results/responses.jsonl)

## 正式 benchmark

| 源题 | 改造方式 | 改造题 | GPT-5.6-Sol 正确率 |
|---|---|---:|---:|
| [长证明 · Nemotron AoPS](outputs/detour/questions.json)（195 题） | Detour，同一轨迹中受阻的策略与后续修复配对 | 200 | [55.0%（110/200）](outputs/detour/eval/gpt_5_6_sol/paired_predictions.jsonl) |
| [HLE · 难题精选](outputs/hle_challenge50/questions.json)（50 题） | 按历史成绩筛选，Verified 34 题、Prim 16 题 | 50 | [20.0%（10/50）](outputs/hle_challenge50/eval/paired_predictions.jsonl) |
| [Lean · 数学策略](docs/lean_strategy_60.md)（60 题） | Goedel 40 题、Leanstral 20 题，从证明进度判断下一步策略 | 60 | [33.3%（20/60）](outputs/lean_strategy/challenge60/eval/results/paired_predictions.jsonl) |
| **合计** | | **310** | **45.2%（140/310）** |

AoPS 的 134 题由中转站评测，66 题由子智能体评测，另有 [DeepSeek v3.1 成绩](outputs/detour/eval/deepseek_v3_1) 31/54。HLE 精选的 34 道 Verified 和 16 道 Prim 各有 5 道两次都答对。

## 初步尝试题库

| 源题 | 改造方式 | 改造题 | GPT-5.6-Sol 正确率 |
|---|---|---:|---:|
| [HLE-Verified · 前期](outputs/hle/questions.json) | Revision，比较原解和修订解中的策略 | 62 | 90.3%（56/62） |
| [HLE Prim · 前期](outputs/hle/questions.json) | 从参考解取一步，人工构造竞争策略 | 41 | 100%（41/41） |
| [HLE-Verified · 后续](outputs/hle_revision_study/revision50) | Revision，重选分叉，允许用原解或修订解作前缀 | 45 | 97.8%（44/45） |
| HLE Prim · 后续（[首批](outputs/hle_revision_study/prim8)、[追加](outputs/hle_revision_study/prim12)） | 沿用参考解的局部目标，改变一个关键选择 | 18 | 100%（18/18） |
| [Lean · Goedel-Prover-V3](outputs/lean_detour/goedel) | Detour，证明会话与工具反馈 | 30 | 80.0%（24/30） |
| [Lean · daVinci-Prover](outputs/lean_detour/davinci) | Detour，RL 和 SFT 证明轨迹 | 30 | 86.7%（26/30） |
| [Lean · Leanstral 1.5](outputs/lean_detour/leanstral) | Detour，单次求解的完整事件流 | 30 | 96.7%（29/30） |
| [Lean · BlueprintTrace](outputs/lean_detour/blueprint) | Detour，证明蓝图修复轨迹 | 2 | 100%（2/2） |
| [Lean · Goedel-Prover-V3 长前缀](outputs/lean_detour/late15/questions.jsonl) | 真实 Detour 3 题、人工竞争项 1 题 | 4 | [100.0%（4/4）](outputs/lean_detour/late15/eval/results/paired_predictions.jsonl) |
| [Lean · Leanstral 1.5 长前缀](outputs/lean_detour/late15/questions.jsonl) | 真实 Detour 1 题、人工竞争项 1 题 | 2 | [100.0%（2/2）](outputs/lean_detour/late15/eval/results/paired_predictions.jsonl) |
| **250 道源题** | | **264** | **93.2%（246/264）** |

原 8 组共 282 题，双顺序通过 244 题。正式 HLE 精选收录了其中 24 题，前期 Verified 8 题、Prim 9 题，后续 Verified 5 题、Prim 2 题。初步尝试题库按题目 ID 排除这 24 题，余下 258 题，再加入长前缀试作 6 题。精选其余 26 题来自消融实验的 9 个题面和[筛选批次](outputs/hle_challenge50/mining)的 17 个题面。消融版本与候选记录留在原实验目录，不另计入题库。

### 两种 HLE 来源与批次

HLE-Verified 提供同题的原解和修订解。Revision 从两份解答各取一种策略，独立判优，原解也可胜出。Prim（Math-Primitive）提供参考解和专家洞见，出题者另写一条有竞争力的策略。正式 HLE 难题精选从这两类题中选取。

[前期实验](docs/hle_adaptive.md)包含首批和后续两轮，原始批次为 Verified 70 题、Prim 50 题。成绩保存在[首批](outputs/hle_pilot/eval)、[Revision 第一轮](outputs/hle_adaptive/revision1)、[第二轮](outputs/hle_adaptive/revision2)和 [Prim 新批](outputs/hle_adaptive/prim)。[后续实验](docs/hle_revision_study.md)有 Verified 50 题、Prim 20 题，均为数学题。后续 Verified 的 31 道原题首次使用，19 道复用了旧原题并重新造题。Revision 的选题与复核见[方法说明](skills/hle-revision/SKILL.md)。

[Lean 证明轨迹](docs/lean_proof_trajectories.md)记录各来源的会话格式、环境和实际分叉。每组的 `paired_predictions.jsonl` 保存逐题成绩，`responses.jsonl` 保存每个顺序的作答。AoPS 的 66 道子智能体题仅保留解析后的判断。

## 复算成绩

Lean 60 题及全部 23 轮筛选可用以下命令离线核分。详细的[上游比对和独立复测步骤](docs/lean_strategy.md#来源和回放)另列。

```bash
python -X utf8 scripts/check_lean_strategy.py
python -X utf8 scripts/report_lean_strategy.py
```

以下为正式题集和尝试题集的离线核分。所有命令均从仓库根目录运行，使用 Python 3.8+ 标准库，不调用模型，也不需要安装 Lean。

```bash
python -X utf8 scripts/blind_batch.py summary --questions outputs/official.json
python -X utf8 scripts/blind_batch.py summary --questions outputs/preliminary.json
python -X utf8 scripts/lean_detour_source.py
```

清单中每项的 `file` 和 `sha256` 定位冻结题面，`exclude_ids` 排除移入正式集的题，`gpt_5_6_sol_results` 指向对应的配对成绩。路径相对于清单目录。前两条命令核对题面哈希和题目 ID，按每个顺序的答案重新判分。第三条从归档回放 98 道 Lean 题，核对前缀、事件引文和引用的另一条尝试。Lean 编译结果沿用原始归档。

## 源种子

| 来源 | 本地材料 | 如何定位一道题 |
|---|---|---|
| [Goedel-Prover-V3](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train) | [已入题的会话](data/raw/lean_detour/goedel) | 按 `source_record` 中的版本和行号在 `iter2/train` 查找。单段会话的 `messages` 含推理、bash 和 Lean 反馈。 |
| [Leanstral 1.5](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results) | [已入题的尝试与竞争项来源](data/raw/lean_detour/leanstral) | 按 `source_record.path` 定位 `attempt_*`。阅读 `vibe_stream.jsonl`，用目标声明核对同题尝试，并对照 `metadata.json` 和提交文件。 |
| [NVIDIA Nemotron-Math-Proofs-v3-SFT](https://huggingface.co/datasets/nvidia/Nemotron-Math-Proofs-v3-SFT) | [485 条完整记录，434 个源题 ID](data/raw/nemotron_proofs_v3)。正式题集用了其中 195 题、195 条轨迹。 | 用 `source_record_id` 对应 `record.uuid`，在 assistant 消息里读 `reasoning_content` 与最终证明 `content`。 |
| [HLE-Verified Revision](https://huggingface.co/datasets/skylenage-ai/HLE-Verified) | [1,143 行，5 个原始 Parquet](data/raw/hle_pilot/revision) | `source_row` 为按分片名顺序合并后的零基行号。按 HLE ID 查重，对照原解、修订解和核验说明。 |
| [Prim / Math-Primitive](https://huggingface.co/datasets/shuoxing/Prim) | [182 道原题、参考解和专家洞见](data/raw/hle_pilot/prim) | `source_row` 为零基行号。跨来源查重可用同目录的 `revision_match.json`，未匹配时再比较题面。 |
| [Theoria](https://github.com/zaladbar/theoria) | [公开审计数据库](data/raw/hle_pilot/theoria/audit.db)，200 个题位、1,258 条评分、0 道成题 | 继续挖掘需要取得完整的 calls、attempts、verdicts。公开评分只能定位候选题。[日志访问入口](https://huggingface.co/datasets/i-eat-food/theoria-hle-audit) |

以下命令从仓库根目录读取已收录的轨迹与种子。新 Lean 源题请从上游数据集获取。输出含完整原文及来源字段，可以重定向到工作文件。

```bash
python -X utf8 scripts/lean_detour_source.py --id lean_late15_goedel_2952 --prefix
python scripts/seed.py aops 81234fff-c45f-5e1d-807c-da461bc5b79a
python scripts/seed.py revision 424
python scripts/seed.py prim 41
```

AoPS 原始 JSONL 逐文件无损 gzip 压缩；题集 `sources[].raw_file` 追加 `.gz` 即为包内文件名。HLE 两组均附逐行文本视图。Revision 文本视图把三个图像字段转为是否存在图像，图像原值保存在 Parquet 中。数据保留各来源署名、版本及 HLE 评测专用 canary。AoPS 原始数据为 CC BY 4.0。[AoPS 数据卡](https://huggingface.co/datasets/nvidia/Nemotron-Math-Proofs-v3-SFT)

## Antigravity 的职责

主智能体负责分配源题、组织独立复核、冻结题集、派发双顺序盲测并汇总成绩。开始前读[核心定义与四种造题流程](docs/benchmark.md)和[证明 Detour 挖掘 skill](skills/proof-detour/SKILL.md)。HLE 的最新取舍和具体难例在[两轮 Revision 与 Prim 实验](docs/hle_adaptive.md)，首批三种来源的选择、淘汰和歧义样例在[首轮记录](docs/hle_pilot.md)。

| 环节 | 子智能体看到什么 | 交回什么 |
|---|---|---|
| 挖掘 | 一组分配好的完整源题、轨迹和规则 | 真实前缀、两项及其出处、切点、两项在后续何处拉开差距 |
| 独立复核 | 先只给原题、前缀和选项，让它为竞争项辩护；记下判断后再给原文证据 | 标签成立的数学理由，或需要改写、换题的具体原因 |
| 盲测 | 给新的评测者一个匿名题包，使用独立上下文，只开放该题包 | 每个匿名 key 的原始作答，另记实际模型和推理设置 |

**造题方向**

- **Lean**　通读原始尝试，找需要数学判断的分叉。可以比较真实受阻路线和修复，或从同题不同尝试中提取、改编竞争项。记录策略来源以及它们在哪一步分出优劣。[长前缀试作](outputs/lean_detour/late15)可作格式样例。
- **AoPS**　读完整证明轨迹，从确实奏效的修复往前追，找到它解决的障碍和原先采用的策略。在首次采用原策略之前截断，保留此前全部原文。两项分别概括这两种策略及相近粒度的局部目标。原策略可以取得正确中间结论，例如得到的界不足以完成证明。
- **HLE Revision**　从原解和修订解各取一条实际走过的路线。优先找两项都能解释同一现象、沿用同一对象，但继续计数、还原或拼接时才出现差别的节点。从原解截取尽量长且尚未提示区别的前缀。用原题条件独立判优，原解也可以胜出。可先看第 424 行，两条路线都能化简质量表达式，到表示范围受限、需要交叉约分时才分出优劣。
- **HLE Prim**　用专家洞见定位参考解的关键一步，在第一次预告方法前截断。人工写一条能完成相同前期工作的竞争路线，注明它先能做到什么、在哪个情形下失效。第 41 行的两种棋盘计数都能按位置对分组，区别在还原棋子排列时两边的方向能否独立选择。
- **HLE Theoria**　获准取得完整日志后，在同一题的实际论证间核对策略与修复。可以从“答案相同、较晚的论证才通过”开始查。

**每轮收口**　先按源题 ID 和题面去重。两项都写可执行的下一阶段方法，反例和结果留在证据里。给每个分叉稳定的 `id`，按已有样例记录 `problem`、`prefix`、`options`、`gold`、来源、字符切点及依据。复核通过后，将 `{"questions": [...]}` 存入新的 `outputs/<批次>/questions.json` 再冻结。每个评测上下文只接收一个题包；同题两种顺序由不同的全新上下文独立作答，造题者和复核者不测自己的题。评测者不打开仓库、不联网查题。复盘双错题时区分“策略本身难判”和“题面有歧义”，修改放入下一版本。

## 本地盲测

Lean 批次使用 `prompts/eval_lean_detour.md` 和独立的 GPT-5.6-Sol medium 子智能体。即使模型列表未显示，本项目也已用 `spawn_agent` 显式传入 `model="gpt-5.6-sol"`、`reasoning_effort="medium"`、`fork_turns="none"` 完成盲测。

下面以正式集的 HLE 难题精选为例，AoPS 改用 `prompts/eval_variable_choice.md`。准备命令生成匿名题包，以及只给主智能体的冻结文件。默认一包一道，短前缀可用 `--batch-size 5`。同一题的两种顺序始终分在不同包。

```bash
python -X utf8 scripts/blind_batch.py prepare --questions outputs/hle_challenge50/questions.json --prompt outputs/hle_pilot/eval/prompt.txt --run outputs/hle_challenge50/eval/local-01
```

主智能体把 `public/packet-XXXX.jsonl` 的内容单独交给评测者，按原提示作答。主智能体将收到的原文保存为 `replies/packet-XXXX.jsonl`，每行格式如 `{"key":"原匿名key","raw":"B"}`。每个题包使用相同模型及设置，无法确认的字段填 `unknown`。收齐后评分。

```bash
python -X utf8 scripts/blind_batch.py score --questions outputs/hle_challenge50/questions.json --run outputs/hle_challenge50/eval/local-01 --model MODEL_NAME --effort unknown
```

`results/` 中保存原始响应、逐题配对和汇总。两种顺序都答对才通过，分母为冻结题数。三选一沿用仓库的循环换位规则。

## 本地与服务器同步

仓库公开可读。首次使用时克隆。已有副本先检查 `git status`，保留本地改动后执行 `git pull --ff-only`。

```bash
git clone https://github.com/XIEYEXIN/MathTasteBench-Handoff.git
cd MathTasteBench-Handoff
```

本地子智能体盲测无需服务器。若在 Linux 服务器上运行双顺序 API 评测器，使用服务器自己的 `API_BASE` 和 `API_KEY` 环境变量。每个模型和版本指定独立输出目录，将下列 `MODEL_NAME` 替换为服务实际模型名。

```bash
python -m pip install -r requirements.txt
python scripts/evaluate_paired.py --questions outputs/detour/questions.json --prompt prompts/eval_variable_choice.md --model MODEL_NAME --output outputs/detour/eval/MODEL_NAME-run01 --max-passes 3
python scripts/evaluate_paired.py --questions outputs/hle_challenge50/questions.json --prompt outputs/hle_pilot/eval/prompt.txt --model MODEL_NAME --output outputs/hle_challenge50/eval/MODEL_NAME-run01 --max-passes 3
```

服务器评测完成后将对应结果目录提交回仓库，本地再拉取。ZIP 可直接解压用于造题和本地盲测；用 Git 同步时从上面的克隆命令开始。
