# 可挖掘数学策略分叉的 Lean 证明轨迹

2026-12-17 的[后续实验](lean_strategy.md)从 Goedel-Prover-V3 与 Leanstral 1.5 的真实轨迹提取数学状态，再人工构造竞争策略。[60 题题册](lean_strategy_60.md)和[独立主复测](../outputs/lean_strategy/challenge60/eval/results/summary.json)单独发布。下文保留早期调研、98 道旧题与长前缀尝试的记录。

早期核查日期为 2026-12-12。首选 daVinci-Prover 的 RL 数据，其次是 Goedel-Prover-V3。前者已经找到一个有具体反例、后续修正和通过记录的数学分叉，后者提供数万 token 的研究级证明历史。Leanstral 的公开评测归档同时保存通过和未通过的尝试，适合继续考察 Parallel。

## 三个可直接取样的数据集

| 来源 | 一条记录包含什么 | 实查及适合的分叉 |
|---|---|---|
| **Goedel-Prover-V3，2026-12** | 一个证明尝试的一个会话段。依序保存定理任务、模型推理、bash 命令和返回。Agent 在固定的 Lean 4.34.0、Mathlib v4.34.0 环境里读写文件和调用 Lean。两轮训练分别有 2,733、4,693 段，来自 1,815、2,861 次尝试。 | 实读 `iter2/train` 前三行，分别有 **55,475、48,604、80,370 个数据集计数的 token**，31、22、33 条工具返回。第一题是 Brooks 图着色定理的辅助引理，第三题是 Erdős 501 项目中的测度引理。文件查找、改写失败与实际数学探索都保留。初筛可选 `segments=1`；长会话在约 18 万 token 时压缩，跨段要按同次尝试的 `run/key/copy/segment` 恢复可见历史。文件中预先给定的引理与本次证明中新建立的引理应分别标明。[数据及字段](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train) · [代码](https://github.com/princeton-pli/Goedel-Prover-V3) |
| **daVinci-Prover，2026-11** | SFT 发布 35,291 条通过的 Lean 轨迹。RL 单独公开 4,030 个任务、4,115 条成功轨迹，每题带固定工作区、难度、工具交互、推理及最终源码。RL 中 2,266 题来自 Nemotron-Math-Proofs-v3-RL 的 Lean 形式化。 | 实读 RL 前三题各自第一条轨迹，分别有 **74、104、81 条消息**，元数据记 **36、53、39 次工具调用**，状态均为 passed。SFT 前三条里也能看到参数类型不匹配，以及证明已完成后又执行 tactic 的错误。优先查 RL 的 medium/hard，再从实质改变过的引理或数学判断向前找切点。[RL 数据](https://huggingface.co/datasets/davinci-prover/agentic-prover-RL) · [SFT 数据](https://huggingface.co/datasets/davinci-prover/agentic-prover-SFT) · [论文](https://arxiv.org/abs/2611.16433) |
| **Leanstral 1.5 评测归档，2026-08 更新** | 按竞赛、原题和尝试编号存放事件流、原始定理、修改后的 Lean 文件、编译日志和 SafeVerify 结果。覆盖 miniF2F、ProofNet、FATE-M/H 和 PutnamBench。 | 实读 FATE-H 第 001 题第一次尝试的事件流开头和元数据，编译成功、验证为 PASS，单次任务保留 `vibe_stream.jsonl`、`OriginalTarget.lean`、`Submission.lean`、`verify.log`。PutnamBench 有 672 题的首次尝试，作者只对其中 614 个未解题追加运行。2M/4M 是运行预算，未测量这些题分叉前的实际前缀长度。同题多个 attempt 可以从相同起点比较，追加运行的预算和选择条件需一并保留。[原始归档](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results) · [模型说明](https://mistral.ai/news/leanstral-1-5/) |

### 实际分叉：连续区间映射的不动点

daVinci RL 第 2 行的任务 ID 为 `nmp3_0038fcfc-14de-5989-bd2e-befab5715d65`。连续自映射把区间内的两个点分别映到两个端点，目标是证明二次迭代有至少三个不同的不动点。源轨迹中有两个可对照的方向。[原始行](https://datasets-server.huggingface.co/rows?dataset=davinci-prover%2Fagentic-prover-RL&config=default&split=train&offset=1&length=1)

- **原方向**。由两个内点划出区间，尝试在左右外侧分别定位一个根，再利用中间的不动点。
- **可核验的障碍**。工具返回一个分段线性例子，节点为 0、0.3、0.7、1，函数值约为 0.35459、1、0、0.23863。可以直接核算：在右段 [0.7,1] 上，函数值都落在第一段，因此二次迭代也是仿射函数；它在两端的值分别约为 0.35459 和 0.86797，都小于相应自变量。整段没有不动点。
- **修复方向**。最终提交保留了按端点函数值和两个内点的相对位置分类的证明，再用介值定理为不同情形定位不动点。辅助文件中有多条带严格端点条件的不动点引理，主定理通过验证。日志共 104 条消息，初次尝试固定根位置发生在较早阶段。这个例子证实有数学 Detour；它的可用前缀长度还要从首次提出该位置约束之前单独计量。[原始数据及验证字段](https://huggingface.co/datasets/davinci-prover/agentic-prover-RL)

## 其他开放工作，按发布时间往前

| 工作 | 轨迹形式与用途 |
|---|---|
| **mini-Lean-agent，2026-10** | 只给模型 bash，在仓库内检索、编辑、试编译，提交后另行验证。每次运行写 `.traj.json` 和验证元数据。适合以后从固定工作区、同一版 theorem 自己生成 Parallel。Goedel V3 已有该类环境的现成轨迹。[代码](https://github.com/TomasOrtega/mini-lean-agent) · [论文](https://arxiv.org/abs/2610.17331) |
| **IFM research-lean-formalization-rollouts，2026-10，11 月更新** | 官方文件清单分 ArXivLean、矩阵浓缩教材和本科教材。仓库为自动授权访问；匿名读取原始文件返回 401。本次核实到文件名，单条会话和 Detour 产率待核。[数据入口](https://huggingface.co/datasets/IFM/research-lean-formalization-rollouts) · [RepoProver](https://github.com/facebookresearch/repoprover) |
| **BlueprintRepair / BlueprintTrace，2026-07 论文，09 月数据** | 141 道 miniF2F 原题、142 个有缺陷的证明蓝图。两套轨迹压缩包各 426 个 episode，来自三种修复接口。每步保存请求、回复、接受或拒绝，以及 Lean 证据。实验预设的缺陷与 agent 后来实际选择的路线要分别处理。适合从同一 episode 找第一次修复受阻、第二次换引理或依赖后成功的情况。63 个状态的名字含缺陷提示。[论文](https://aclanthology.org/2026.mathnlp-main.3/) · [轨迹目录](https://huggingface.co/datasets/Karifannaa/BlueprintTrace/tree/main/trajectories) |
| **Goedel-Architect，2026-06** | 先建有依赖关系的引理图。每条引理有单独的证明会话，失败时可以提交否定证明或诊断，然后上层修改引理和依赖。各阶段写 `traces.jsonl`。适合挖“原归纳命题过弱，后来加强命题”的结构性选择。项目页已经公开部分 IMO 2025、Putnam 2025、USAMO 2026 等题的逐轮蓝图，可以切换迭代并查看节点的 Lean 源码。IMO 2025 第 1、4 题的公开目录均从 iter0 到 iter4。尚未确认到覆盖全部评测的原始对话包。[逐轮蓝图](https://goedelarchitect.github.io/)[代码及运行目录](https://github.com/goedelarchitect/goedel-architect) · [论文](https://arxiv.org/abs/2606.06468) |
| **OProver / OProofs，2026-05** | 论文的训练循环有检索、失败证明、Lean 反馈和多轮修订。HF 公开版的 6,804,694 行采用四个字段：定理、证明、可空的 CoT 和 prompt。样例有单份证明及解题说明。可能在文本内部找到修正；这个公开 schema 没有独立的逐轮动作、反馈或父子关系。[公开数据](https://huggingface.co/datasets/m-a-p/OProofs) · [论文](https://arxiv.org/abs/2605.17283) |
| **APRIL，2026-02** | 约 26 万个错误证明及其编译反馈、解释、修复推理和正确证明。这个单位是一对错误与修复样例，构造流程包含专门产生错误证明的步骤。适合研究“哪一种修复奏效”；实读测试集一行，保留了失败前的 `state_before`、报错处的 `state_at_error`、Lean 未关闭的目标和修复建议。[数据](https://huggingface.co/datasets/uw-math-ai/APRIL) · [构造代码](https://github.com/uw-math-ai/lean-error-correction) |
| **Numina-Lean-Agent，2026-01** | Agent 可编译、检索 Mathlib、咨询非形式证明。Putnam 2025 发布目录能核对最终证明、耗时和长度。未确认比赛全部调用都可从这个发布目录回放。[论文](https://arxiv.org/abs/2601.14027) · [比赛产物](https://github.com/project-numina/Numina-Putnam2025) |
| **2025 年的 BFS-Prover-V2、Seed-Prover 1.5、Goedel-Prover-V2** | BFS 对 Lean 目标生成候选 tactic、在状态树中搜索，仓库有 7 题的预生成计划，适合日后保留失败子树做 Parallel。Seed 使用 Lean 反馈、引理检索和 Python 辅助证明。Goedel V2 支持用编译反馈做两轮自修正。三者均有公开方法或评测产物，本次未核实到像 daVinci RL 一样可以逐行读取的全量原始交互集。[BFS 代码](https://github.com/ByteDance-Seed/BFS-Prover-V2) · [Seed 发布](https://github.com/ByteDance-Seed/Seed-Prover/tree/main/SeedProver-1.5) · [Goedel V2](https://github.com/Goedel-LM/Goedel-Prover-V2) |
| **2025 年的 DeepSeek-Prover-V2、Kimina-Prover** | 直接生成路线也能有长推理。DeepSeek 用子目标分解生成证明，公开 miniF2F 证明和 325 题 ProverBench。Kimina 的重点是正式证明前的长推理和测试时搜索。NuminaMath-LEAN 是可用的形式题源。仅靠一份最终证明难以恢复曾执行的失败策略。[DeepSeek](https://github.com/deepseek-ai/DeepSeek-Prover-V2) · [Kimina](https://arxiv.org/abs/2504.11354) · [NuminaMath-LEAN](https://huggingface.co/datasets/AI-MO/NuminaMath-LEAN) |
| **LeanDojo / ReProver，2023 起** | 从库中已完成的证明抽取定理、tactic 及证明状态，并提供与 Lean 交互的环境。适合精确构造“当前局部假设、未解目标，接下来做什么”的题面，也可从同一状态重新搜索。静态成功路径通常没有作者此前放弃过的尝试。[LeanDojo 与数据发布](https://leandojo.org/leandojo) · [ReProver](https://github.com/lean-dojo/ReProver) |

检索时也核对了关注度。GitHub 的 DeepSeek-Prover-V2、LeanDojo、Seed-Prover 分别为 1,337、860、444 星。HF 的 NuminaMath-LEAN、DeepSeek-ProverBench、Goedel V3 训练集分别为 64、47、38 个赞。OpenAlex 对 LeanDojo、DeepSeek-Prover-V2、Kimina-Prover Preview 三条对应论文记录的引用数分别为 820、446、292。最新的 daVinci RL 当时只有 0 个 HF 赞，按热度筛选会漏掉本次确认度最高的轨迹。[LeanDojo 引文](https://openalex.org/W7133195287) · [DeepSeek 引文](https://openalex.org/W4417525574) · [Kimina 引文](https://openalex.org/W4416052712) · [DeepSeek-ProverBench](https://huggingface.co/datasets/deepseek-ai/DeepSeek-ProverBench)

## 如何把 Lean 环境写进题面

从最终通过的证明向前找到有效修复，再定位先前首次选择对应路线的时刻。题面放入当时可见的定理、定义、已经证明的引理、打开的子目标和此前实际发生的工具调用与返回。在两个选项中分别概括原策略和修复策略，例如“尝试在两个固定外侧区间定位根”和“按端点函数值分类后为每一类选择介值区间”。修复后的文件、之后才出现的反例和验证结果留作标签依据。如果切点没有现成的目标快照，就保留当时的文件与日志，并注明状态来自哪一条记录。

Parallel 可优先用 Leanstral 同一预算下的独立尝试。先找有明确数学失败的分支，再与通过分支寻找共同状态；只在开头相同的，能做开头题。要获得长共同前缀，可以用 mini-Lean-agent 从同一份中间工作区快照重新分支。快照需固定 theorem、Lean/Mathlib 版本、已写入的引理和模型可见历史。

## 本轮实际造题

按归档时间依次核查 Goedel V3、daVinci、IFM、BlueprintTrace 和 Leanstral。Goedel 取有完整上下文的单段提交，daVinci 取有精确目标验证的单次 RL 或 SFT 尝试，Leanstral 取同一目录下有完整事件流、最终提交和 PASS 的尝试。IFM 的公开文件清单需要授权才能读取正文。BlueprintTrace 额外保留了通过复核的题目，预设的缺陷只作为初始状态。

每道题先由一名子智能体读完一次尝试，再从后来起作用的修复向前定位原路线第一次被采用的位置。在这个位置截断，之前的推理、文件改动、Lean 返回与失败尝试按原序保留。假设、局部目标和可调用的引理以当时的文件、工具返回为准。两项各写一种接下来可执行的数学方法，保留使原路线受阻的那一项具体选择。例如两条路线都想给循环和的每一项分配同一笔总量，区别只在把哪一对变量的乘积分给当前项。

另一名评阅者先读题面，为两条路线寻找成立的理由，随后检查来源和标签。Goedel 的一道候选因此淘汰：原轨迹确实先后用了不同的估计，但在拟定的切点之前已经写出正确项的公式。原始记录和成题放在 [来源记录](../data/raw/lean_detour/) 和 [Lean Detour 题集](../outputs/lean_detour/)；在仓库根目录运行 `python3 scripts/lean_detour_source.py` 可逐题重建并核对前缀、事件位置和全文哈希。

各题的 `environment` 保存归档可核实的环境，`local_state` 记录切点时的证明进度。Goedel 的目标是 `/work/Main.lean`，Lean 和 Mathlib 均为 4.34.0。daVinci 使用 Lean 4.35.0 和 Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`，只允许修改 `Submission.lean` 和 `Submission/`。Leanstral 的目标在 `Problem.lean`，所取归档未统一给出工具链和 Mathlib 版本，对应字段留空。盲测只提供原题、环境说明、完整前缀和两项策略。切点摘要、后续事件和判优依据不进入盲测提示词。

## 入集与评测

三个主来源各收录 30 道不同原题。只统计默认子智能体已完整通读并留有记录的轨迹。每题独立复核后冻结，两个未参与该题的子智能体在独立上下文中分别作答，选项顺序相反，两次都选中修复路线才计为通过。BlueprintTrace 的 2 题单列。

| 来源 | 完整通读 | 已入集 | 轨迹中位长度 | 前缀中位长度 | 首次回复起的历史中位长度 | 分叉前已有 ≥3 次工具返回 | 两次均对 |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Goedel-Prover-V3](../outputs/lean_detour/goedel/questions.jsonl) | 45 | 30 | 117,161.5 | 16,041.0 | 12,143.0 | 13 | [24/30（80.0%）](../outputs/lean_detour/goedel/eval/results/paired_predictions.jsonl) |
| [daVinci-Prover](../outputs/lean_detour/davinci/questions.jsonl) | 81 | 30 | 61,301.5 | 7,060.5 | 3,914.5 | 10 | [26/30（86.7%）](../outputs/lean_detour/davinci/eval/results/paired_predictions.jsonl) |
| [Leanstral 1.5](../outputs/lean_detour/leanstral/questions.jsonl) | 65 | 30 | 141,723.0 | 21,392.0 | 5,558.5 | 12 | [29/30（96.7%）](../outputs/lean_detour/leanstral/eval/results/paired_predictions.jsonl) |
| [BlueprintTrace（补充）](../outputs/lean_detour/blueprint/questions.jsonl) | 11 | 2 | 26,456.5 | 20,385.5 | — | — | [2/2（100.0%）](../outputs/lean_detour/blueprint/eval/results/paired_predictions.jsonl) |

长度按字符计。前缀从会话开始计，首次回复起的历史只计从第一段助手输出到分叉的内容。BlueprintTrace 按回合保存工作区，未换算消息数。Lean 验证依据归档中的工具返回和提交结果，本轮未重新编译。

daVinci-Prover 的 RL 入集 19 题，双顺序通过 16/19。SFT 入集 11 题，双顺序通过 10/11。SFT 使用 messages 配置，验证记录为 verified_exact_target。

三个主来源已完成双顺序盲测 90 题，两次均对 79 题（87.8%），仅一次对 6 题，两次均错 5 题，解析失败 0 题。各组的 `eval/results/` 下保存逐次回复、逐题配对和汇总。

三个主来源的 90 题均由 GPT-5.6-Sol 子智能体以 medium 推理档位完成双顺序盲测，使用同一份[提示词](../prompts/eval_lean_detour.md)。按单次判断计，共答对 164/180（91.1%）。daVinci 最后 5 题沿用冻结题面，由两个独立的 GPT-5.6-Sol 子智能体补测，10 次全部答对。此前默认子智能体的作答未计入汇总。[daVinci 逐次作答](../outputs/lean_detour/davinci/eval/results/responses.jsonl) · [汇总](../outputs/lean_detour/davinci/eval/results/summary.json)

## 长前缀试作（2026-12-15）

另取 Goedel 和 Leanstral 各 6 道新源题，逐条读完 12 条成功轨迹及 Leanstral 两条同题失败轨迹。独立复核后冻结 [6 道试题](../outputs/lean_detour/late15/questions.jsonl)，计入初步尝试题库。盲测保留从第一个事件到切点的全部历史。题面给出原题和环境，证明进度摘要、出处、后续验证和判优证据仅供复核。

| 来源及题号 | 选项比较 | 前缀字符 | 占轨迹 | Lean 调用 | 双顺序 |
|---|---|---:|---:|---:|---|
| Goedel 1673 | Detour，三项 Engel 估计的分子权重 | 37,388 | 24.3% | 2 | 2/2 |
| Goedel 2952 | Detour，第四小题中带权平方的变量配对 | 222,189 | 78.1% | 12 | 2/2 |
| Goedel 62 | Detour，根式换元后的 Engel 权重 | 83,447 | 33.1% | 3 | 2/2 |
| Goedel 773 | 人工，平移后的倒数和用配对估计或端点化 | 121,168 | 74.0% | 5 | 2/2 |
| Leanstral FATE-H_092 | Detour，素理想整除的因子配对 | 71,316 | 28.5% | 17 | 2/2 |
| Leanstral FATE-M_053 | 人工，二面体群作用的单射判据 | 113,541 | 53.1% | 14 | 2/2 |

Lean 调用统计包含运行 Lean 文件的 bash 调用和 `lean_run_code`，含引理查询和试验代码。文件诊断、搜索和普通命令另计。验证采用原归档的工具返回和提交记录。两来源原 60 题的前缀中位数为 20,319 字符，本批为 98,494。去掉首次助手回复前的内容后，中位数分别为 7,562.5 和 88,620 字符。4 道真实 Detour 中，只有 Goedel 2952 的切点在全程一半之后。Goedel 1673 和 FATE-H_092 为避免提前给出修复方法，切点移到了较早位置。

FATE-M_053 的前缀和核判据取自第 4 次尝试。第 3 次尝试分别考虑过循环结构和特定点的像。人工项把两者合成一个判据。模 6 时，平移 x ↦ x+3 和反射 x ↦ 3−x 都把 0 送到 3，循环型也相同。题目保存了这次失败尝试的引文与改编说明。Putnam 1985 B6 的两条轨迹在首次运行 Lean 之前就提到了投影迹与转置问题，因此排除。

GPT-5.6-Sol medium [逐题成绩](../outputs/lean_detour/late15/eval/results/paired_predictions.jsonl)为双顺序均对 6/6，单次答对 12/12。每次判断使用独立匿名题包。前后两批源题不同，无法单独归因于前缀长度。
