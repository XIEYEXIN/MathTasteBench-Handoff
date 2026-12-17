# Lean 证明中的策略选择实验

本实验从原题的一段真实证明进度出发，改写成自足的数学状态，再提出一个明确的局部目标。选项承诺怎样继续推演。判优需要证明一条策略足够，并指出每条竞争策略在约定步骤内的具体障碍。人工加强原命题的题单独标记。正式 250 题和旧尝试集都保持冻结。

## 筛选记录

| 批次 | 来源与方法 | 双顺序均对 | 仅一次对 | 均错 |
|---|---|---:|---:|---:|
| [r01](../outputs/lean_strategy/r01) | Goedel 与 Leanstral 各 3 题，二选一和三选一各 3 题 | 6/6 | 0 | 0 |
| [r02](../outputs/lean_strategy/r02) | Leanstral 分析题 6 题，尝试加强局部目标，均为三选一 | 5/6 | 0 | 1 |
| [r03](../outputs/lean_strategy/r03) | Goedel 的离散、代数和分析题，比较递推、压缩和局部引理 | 5/7 | 1 | 1 |
| [r04](../outputs/lean_strategy/r04) | Goedel 的估计、代数证书和数位构造 | 3/7 | 4 | 0 |
| [r05](../outputs/lean_strategy/r05) | Goedel 进位、子集计数、删除统计和追逐策略 | 4/7 | 1 | 2 |
| [r06](../outputs/lean_strategy/r06) | Goedel 分轮删除、排序、铺砌和整数构造 | 7/8 | 0 | 1 |
| [r07](../outputs/lean_strategy/r07) | Leanstral Putnam，考察受限递推、提升和对称作用 | 7/8 | 1 | 0 |
| [r08](../outputs/lean_strategy/r08) | Leanstral FATE-H，群作用、理想、局部基和插值 | 6/8 | 1 | 1 |

前八轮共 57 题，43 题双顺序均对，8 题只对一次，6 题均错。这里的数字均为筛选成绩。每批由未参与起草的评阅者先看打乱的题面再核查证据，主持者也承担部分评阅。每轮冻结后用两个新上下文，各读一个匿名题包。使用 GPT-5.6-Sol medium、`fork_turns="none"` 和[同一提示词](../prompts/eval_lean_detour.md)。二选一交换，三选一循环换位。同题两次都对才通过。模型只接收题面、压缩后的数学进度、局部目标及选项，只回选项字母。下文的错误分析是数学复盘。

- r01 的十数筛法可从奇数间距直接判定。循环不等式的两条竞争界在等号点都正确，取 (2−t,1,t) 并看一阶项就能排除。评测后请一名作答者另给可核验的数学判据，三角平均题的选项虽对，补述的权重却不满足方程。正确率无法衡量推导是否完整。
- r02 的四次多项式题两次都选了原插值节点。单独坐标的界成立，拼成矩形后却越出所需圆盘。选取另一方向可使两个极值都由端点控制。后续优先找单步有效、合并时才分出优劣的策略。额外稳定性结论有时会把问题带离原证明，需要检查它对原题的帮助。
- r03 的带符号二进制题两次都选了统计后续四位跳变次数的规则。对 38，这个分数偏好低块 −10 和高块 3，实际需要四项。取低块 6 和高块 2 只需要三项。穷举 1 至 65,535 时，另一个计数规则首次失败于 114。
- r04 从常见的 Cauchy 和 Hölder 分配出发，先找在等号点、顶点都吻合的替代项，再搜索会使组合界超标的输入。保留确切的有理反例，正面证明展开为非负系数或平方和。四道分歧题的单次成绩为 4/8，未出现两次都错。只有换序重测才能区分可重复的难度与偶然波动。运行 `python -X utf8 scripts/lean_strategy_certificates.py` 可用 SymPy 复核本轮六题正面论证中的代数恒等式和系数。
- r05 的进位题两轮都选了乘数 17。取 r=3 就有一个八步周期。排除周期需要利用延迟位和当前位出现次数相同。删除统计题两轮分别选了两条不同的失败路线，两种线性松弛都容许距离一处的邻居数超过门槛。这类反例只否定给定的松弛。
- r06 只有分轮删除题两轮均错，两次分别只检查最小和最大严格倍数。漏掉一个存活倍数，作为替代的元素就可能无法进入下一轮极大元，已删除元素失去覆盖。其余七道包括表面很难手算的区块排序和数位构造均通过。只增加索引和常数不足以产生稳定难度。
- r07 唯一分歧来自环上四位窗口，串 001011 能排除两条计数规则。幂和题有更短的递推，行翻转题也可按行列直接求和。这类人为限制会拉远与原任务的距离，保留作方法试验。
- r08 正规子群题两次均选了 tᵢtⱼ⁻¹。逆代表元能把基点全部送到同一个点，随后乘 tᵢ 便只查到基点本身。用 tᵢtⱼ 则每行至多遗漏两个点，合并各行后至多有一个非基点未查。即使抽象代数背景较深，仍需逐题检查是否有直接消元或小特征反例。

## 来源和回放

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) 使用 iter2/train 单段记录，行号从零起算。训练分片 SHA-256 为 `94428e3cfd49a97f81c8dd8d6c565d038ae3cb1aa5d6742bf7ed7ef2adab4e2c`。该来源按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 提供，其改编题沿用相同许可，详见[上游署名](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/blob/2205e193110016515f81a5a799e2526910159add/ATTRIBUTION.md)。[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) 使用有编译成功和 PASS 记录的尝试，保留尝试路径、预算和相关文件哈希。

每道题的 `source_record` 和 `anchor` 给出原始轨迹、截点前全文哈希与精确引文。用仓库的 `render` 函数重建，以 Unicode 字符从零计数，右端不含。`state` 为数学进度摘要，`local_goal` 和策略选项由作者设计。对涉及不同目标的人工推演，源记录只能证明该状态的来历。归档中的提交结果不验证人工扩展，判优另见 `preference_evidence`。本实验未重编译 Lean，未要求通读每条完整日志。

从仓库根目录执行以下命令。第一条只用标准库，按冻结清单重建匿名包并核对哈希、每个字母、顺序和汇总。第二条可选，另需 PyArrow 和上游文件，两个数据参数可以分别使用。归档中的 `agent` 是当时分配的上下文名称，脚本可查重，不能单凭文件认证服务端模型身份。

```bash
python -X utf8 scripts/check_lean_strategy.py
python -X utf8 scripts/check_lean_strategy.py --goedel /path/to/iter2/train.parquet --leanstral /path/to/Leanstral-1-5-results
```
