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

## 分数的适用范围

- AoPS 沿用 134 道中转接口和 66 道子智能体成绩。早期记录不能逐条确认推理强度。HLE 的 50 题按历史答题结果挑选，未做独立复测。
- Lean Agent 的正式分数为两批独立主复测 20/60 与 16/40。入选题筛选通过 19/100，后来整体混排复测为 44/100。保留三者，正式分数只用 36/100。
- 论文题按前 20、补充 4、中间 72、末批 4 的顺序计分。筛选分别为 16、4、53、4，独立复测分别为 16、4、49、4。按题计算复测 73/100。中间 24 个分叉中有 12 个在复测的三个条件下都通过。
- 合计成绩反映这套选题和各批评测条件，尚未用同一配置重新跑完全部 450 题。

## 论文竞争项对照

从 16 篇有明示障碍的不同论文各选一道能替换两项且可验证判优的题。选题和[32 条竞争项及证据](../outputs/evaluations/sol_20261219/paper_rivals.jsonl)在查看评测答案前固定。只替换两个非优选项，保持原题、前缀、正确行动及位置不变。由两位独立审题者分组核查，9 题另有可执行的数学判据。两个模型分别以 medium 在原题和新题上重做双顺序，共 128 次独立作答，不计入正式 450 题。

| 模型 | 原题重测 | 换项后 | 由通过变未通过 | 由未通过变通过 |
|---|---:|---:|---:|---:|
| GPT-6-Sol | 16/16 | 15/16 | 1 | 0 |
| GPT-6.2-Sol | 16/16 | 16/16 | 0 | 0 |

原题重测使用 `control` 与 `control62`，改写题使用 `manual` 与 `manual62`。GPT-6 只在第 429 题改写版的原顺序选错，换序后选对，6.2 两次都选对。两款模型均未在改写版中稳定选中同一个错误行动。样本是按可改写性挑选的，原题重测又全部通过，目前没有足够证据支持批量换项。

## 深入核验

```bash
python -X utf8 scripts/seed.py check
python -X utf8 scripts/check_lean_strategy.py
python -X utf8 scripts/audit_studies.py
python -X utf8 scripts/verify_math.py
```

依次核对原文前缀、Lean 与论文的匿名包和计分、筛选与复测对应关系、部分题目的数学判据。最后一项需安装 SymPy。要查单条原文，可用 `scripts/seed.py revision 243` 或 `scripts/seed.py aops UUID`。给 `check_lean_strategy.py` 添加 `--paper-pdfs 目录` 可逐份核验本地论文哈希，其他上游参数见 `--help`。Goedel 原始 Parquet 核对另需 PyArrow。

保留的联网 API 客户端使用 Linux 文件锁，依赖 `requirements.txt`，读取环境变量 `API_BASE` 与 `API_KEY`。使用 `scripts/evaluate_paired.py --help` 查看双轮与重试参数。运行会向配置的服务发送题面，离线复算无需凭据。
