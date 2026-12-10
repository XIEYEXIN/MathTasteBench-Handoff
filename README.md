# MathTasteBench

给模型原题、分叉前的真实推理和两条或三条策略，让它选出此时更值得推进的一条。当前有 **320 道选择题**。AoPS 的两个方向来自同一条证明轨迹；HLE Revision 的两个方向来自原解和修订解；HLE Prim 的竞争方向由出题者构造。

## 题集和已有成绩

| 题集 | 选择题 | 双顺序均答对 | 题目与成绩 |
|---|---:|---:|---|
| AoPS 证明 Detour | 200 | GPT-5.6-Sol 110/200；DeepSeek v3.1 31/54 | [正式题集](outputs/detour/questions.json) · [GPT](outputs/detour/eval/gpt_5_6_sol) · [DeepSeek](outputs/detour/eval/deepseek_v3_1) |
| HLE Revision 首批 | 30 | 29/30 | [冻结题集](outputs/hle_pilot/questions.json) · [成绩](outputs/hle_pilot/eval) |
| HLE Revision 第一轮 | 20 | 15/20 | [题集与成绩](outputs/hle_adaptive/revision1) |
| HLE Revision 第二轮 | 20 | 13/20 | [题集与成绩](outputs/hle_adaptive/revision2) |
| HLE Prim 首批 | 30 | 27/30 | [冻结题集](outputs/hle_pilot/questions.json) · [成绩](outputs/hle_pilot/eval) |
| HLE Prim 新批 | 20 | 17/20 | [题集与成绩](outputs/hle_adaptive/prim) |

**服务器评测直接读 [AoPS 200](outputs/detour/questions.json) 或 [HLE 120](outputs/hle/questions.json)。** HLE 合集保留冻结版每题的 ID、顺序、标签和证据。首批 Revision 与 Prim 共用一个 60 题文件。HLE 成绩均来自隔离子智能体，以全批题数为分母。AoPS 的 GPT 成绩含中转站 134 题和子智能体 66 题，本版题目曾按 GPT 成绩筛选。DeepSeek 覆盖其中 54 题。

逐题成绩见各目录的 `paired_predictions.jsonl`，每个顺序的记录见 `responses.jsonl`。AoPS 的 66 道子智能体题留有 132 条选项判断；历史文件只保存了解析结果。HLE 另有匿名题面 `forms.jsonl` 和冻结哈希 `freeze.json`。

## 源种子

| 来源 | 本地材料 | 如何定位一道题 |
|---|---|---|
| [NVIDIA Nemotron-Math-Proofs-v3-SFT](https://huggingface.co/datasets/nvidia/Nemotron-Math-Proofs-v3-SFT) | [485 条完整记录，434 个源题 ID](data/raw/nemotron_proofs_v3)。正式题集用了其中 195 题、195 条轨迹。 | 用 `source_record_id` 对应 `record.uuid`，在 assistant 消息里读 `reasoning_content` 与最终证明 `content`。 |
| [HLE-Verified Revision](https://huggingface.co/datasets/skylenage-ai/HLE-Verified) | [1,143 行，5 个原始 Parquet](data/raw/hle_pilot/revision) | `source_row` 为按分片名顺序合并后的零基行号。按 HLE ID 查重，对照原解、修订解和核验说明。 |
| [Prim / Math-Primitive](https://huggingface.co/datasets/shuoxing/Prim) | [182 道原题、参考解和专家洞见](data/raw/hle_pilot/prim) | `source_row` 为零基行号。跨来源查重可用同目录的 `revision_match.json`，未匹配时再比较题面。 |
| [Theoria](https://github.com/zaladbar/theoria) | [公开审计数据库](data/raw/hle_pilot/theoria/audit.db)，200 个题位、1,258 条评分、0 道成题 | 继续挖掘需要取得完整的 calls、attempts、verdicts。公开评分只能定位候选题。[日志访问入口](https://huggingface.co/datasets/i-eat-food/theoria-hle-audit) |

从仓库根目录读取种子，无需安装依赖。输出含完整原文及来源字段，可以重定向到工作文件。

```bash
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

- **AoPS**　读完整证明轨迹，从确实奏效的修复往前追，找到它解决的障碍和原先采用的策略。在首次采用原策略之前截断，保留此前全部原文。两项分别概括这两种策略及相近粒度的局部目标。原策略可以取得正确中间结论，例如得到的界不足以完成证明。
- **HLE Revision，当前主线**　从原解和修订解各取一条实际走过的路线。优先找两项都能解释同一现象、沿用同一对象，但继续计数、还原或拼接时才出现差别的节点。从原解截取尽量长且尚未提示区别的前缀。用原题条件独立判优，原解也可以胜出。可先看第 424 行，两条路线都能化简质量表达式，到表示范围受限、需要交叉约分时才分出优劣。
- **HLE Prim**　用专家洞见定位参考解的关键一步，在第一次预告方法前截断。人工写一条能完成相同前期工作的竞争路线，注明它先能做到什么、在哪个情形下失效。第 41 行的两种棋盘计数都能按位置对分组，区别在还原棋子排列时两边的方向能否独立选择。
- **HLE Theoria**　获准取得完整日志后，在同一题的实际论证间核对策略与修复。可以从“答案相同、较晚的论证才通过”开始查。

**每轮收口**　先按源题 ID 和题面去重。两项都写可执行的下一阶段方法，反例和结果留在证据里。给每个分叉稳定的 `id`，按已有样例记录 `problem`、`prefix`、`options`、`gold`、来源、字符切点及依据。复核通过后，将 `{"questions": [...]}` 存入新的 `outputs/<批次>/questions.json` 再冻结。每个评测上下文只接收一个题包；同题两种顺序由不同的全新上下文独立作答，造题者和复核者不测自己的题。评测者不打开仓库、不联网查题。复盘双错题时区分“策略本身难判”和“题面有歧义”，修改放入下一版本。

## 本地盲测

Python 3.8+，从仓库根目录运行。下面以 HLE 为例，AoPS 改用 `prompts/eval_variable_choice.md`。准备命令生成匿名题包，以及只给主智能体的冻结文件。默认一包一道，短前缀可用 `--batch-size 5`。同一题的两种顺序始终分在不同包。

```bash
python -X utf8 scripts/blind_batch.py prepare --questions outputs/hle/questions.json --prompt outputs/hle_pilot/eval/prompt.txt --run outputs/hle/eval/local-01
```

主智能体把 `public/packet-XXXX.jsonl` 的内容单独交给评测者，按原提示作答。主智能体将收到的原文保存为 `replies/packet-XXXX.jsonl`，每行格式如 `{"key":"原匿名key","raw":"B"}`。每个题包使用相同模型及设置，无法确认的字段填 `unknown`。收齐后评分。

```bash
python -X utf8 scripts/blind_batch.py score --questions outputs/hle/questions.json --run outputs/hle/eval/local-01 --model MODEL_NAME --effort unknown
```

`results/` 中保存原始响应、逐题配对和汇总。两种顺序都答对才通过，分母为冻结题数。三选一沿用仓库的循环换位规则。

## 本地与服务器同步

首次在本地或服务器克隆私有仓库，需要有该仓库读取权限的 GitHub 登录。

```bash
git clone https://github.com/XIEYEXIN/MathTasteBench-Handoff.git
cd MathTasteBench-Handoff
```

本地将复核冻结的新批次提交并推送，服务器执行 `git pull --ff-only`。服务器运行原有的 Linux 双顺序 API 评测器，使用服务器自己的 `API_BASE` 和 `API_KEY` 环境变量。每个模型和版本指定独立输出目录，将下列 `MODEL_NAME` 替换为服务实际模型名。

```bash
python -m pip install -r requirements.txt
python scripts/evaluate_paired.py --questions outputs/detour/questions.json --prompt prompts/eval_variable_choice.md --model MODEL_NAME --output outputs/detour/eval/MODEL_NAME-run01 --max-passes 3
python scripts/evaluate_paired.py --questions outputs/hle/questions.json --prompt outputs/hle_pilot/eval/prompt.txt --model MODEL_NAME --output outputs/hle/eval/MODEL_NAME-run01 --max-passes 3
```

服务器评测完成后将对应结果目录提交回仓库，本地再拉取。ZIP 可直接解压用于造题和本地盲测；用 Git 同步时从上面的克隆命令开始。
