# 项目文件管理

项目任务默认只生成用户明确要求的交付物。不要主动创建 report、audit、logs、debug、statistics、charts、CSV、多个 per-source 文件或重复数据目录。研究报告默认集中写入 `docs/` 下一个 Markdown 文件。结构化结果只有在后续程序确实需要时才保留，并尽量合并为一个文件。优先修改现有代码与数据结构，避免为每个小步骤建立新模块或新文件。临时分析留在运行环境，不要变成永久项目文件。

# 造题方法依据

开始造题前先阅读 `docs/benchmark.md`，以其中的策略定义、候选标准及四种构造流程（含Detour与Parallel）为统一依据。

方法文档只写核心想法、定义和主流程，保持简短直白。涉及用户意图的关键选择拿不准时，用简短选择题确认。

挖掘或修订证明轨迹Detour时，同时遵循 `skills/proof-detour/SKILL.md`。

# 交接工作流

接手时先读根目录 README.md 的“Antigravity 的职责”。HLE 开始新批次前读 docs/hle_adaptive.md。Revision 的选题与复核遵循 skills/hle-revision/SKILL.md，消融结果见 docs/hle_revision_study.md。主智能体分配挖掘与独立复核，冻结后用未参与对应题目的新子智能体进行双顺序盲测。
