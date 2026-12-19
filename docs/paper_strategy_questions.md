# 论文证明中的策略选择 · Q01–Q24 与 Q97–Q100

根据题面中的已知进度和局部目标选出一条策略。展开解析可查看证据、论文位置和改编范围。选项由本项目设计，不能据此推断作者实际尝试过哪些方法。

[试验与复盘](paper_strategy.md) · [Q01–Q20 主题库](../outputs/paper_strategy/paper20/questions.jsonl) · [Q21–Q24 补充试验](../outputs/paper_strategy/paper06/questions.jsonl) · [Q25–Q96 三条件题册](paper_strategy_switches.md) · [Q97–Q100](../outputs/paper_strategy/paper12/questions.jsonl)

**组合**　[Q01](#q01) · [Q07](#q07) · [Q22](#q22)

**图论**　[Q02](#q02) · [Q15](#q15)

**概率**　[Q03](#q03) · [Q04](#q04) · [Q06](#q06) · [Q09](#q09) · [Q18](#q18) · [Q24](#q24)

**调和分析**　[Q05](#q05) · [Q23](#q23)

**几何**　[Q08](#q08) · [Q20](#q20)

**分析**　[Q10](#q10) · [Q11](#q11) · [Q17](#q17)

**极值组合**　[Q12](#q12)

**代数组合**　[Q13](#q13)

**概率组合**　[Q14](#q14)

**线性代数**　[Q16](#q16)

**实分析**　[Q19](#q19)

**交换代数**　[Q21](#q21)

**群论**　[Q97](#q97)

**表示论**　[Q98](#q98)

**谱图论**　[Q99](#q99)

**数值分析**　[Q100](#q100)

## Q01

**组合**

List every spanning tree oriented away from r on vertices r,z,v,a,b exactly once, changing just one parent per step. In the order z,v,a,b the allowed parent sets are {b,r,v}, {r,z}, {r,v}, {a,v}. Every vertex must be reachable from r.

**已知进度**　Encode a tree by its four parents in that order and start at rzva. Reserve for the last phase exactly those trees in which v has parent r and z is a descendant of v, at any positive distance. All other trees must come first.

**下一步**　Which single crossing from the first phase into the last can be extended to a complete listing with the required start?

**A.** Cross from rrrv to vrrv.

**B.** Cross from rrra to vrra.

**C.** Cross from brra to vrra.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Cross from brra to vrra.

A listing is rzva, rzvv, rzrv, rrrv, rrvv, rrva, rrra, rzra, bzra, brra | vrra, vrva, brva, brvv, brrv, vrrv, vrvv. Filtering the 24 parent assignments by absence of cycles gives exactly these trees. Within each phase each parent slot takes at most two values. Each allowed step flips Hamming parity relative to a fixed tuple of those values. Relative to rrra in the first phase there are five even and five odd tuples, so starting at the even rzva precludes finishing at rrra. The final phase consists of {b,v}×{r}×{r,v}×{a,v} minus brra. Relative to brra it has four odd and three even tuples. A spanning path must start at an odd tuple, ruling out vrrv.

**原文明示障碍**　A legal crossing from the all-root tree traps the old traversal in a three-state segment. The paper gives an alternative spanning listing.

**本题改编**　Construct a five-vertex test with a prescribed starting tree. All three bridges are legal. The two failed listings are obstructed on opposite sides.

[Knuth's Arborescence Problem: Listing Trees One Arc Change at a Time](https://arxiv.org/pdf/2612.28753v1#page=4) · Xiangle Chen

arXiv `2612.28753v1` · PDF pp. 4, 5 · Four-vertex example before the recursive construction · `pc_paper04_seam_feasibility`

</details>

## Q02

**图论**

A graph on 83 vertices has endpoint degree sum at most five along every edge. We seek independent classes of sizes 21,18,17,13,11,3. We may equitably color any induced subgraph with any k≥3 colors, getting classes whose sizes differ by at most one.

**已知进度**　To start the recoloring proof, replace just one target t by t−1 and a disposable singleton. At each stage equitably color the remaining vertices, extract one or more complete remaining target parts, and discard the coloring on all other vertices. Each extracted part must fit inside one color class. Several parts may use disjoint subsets of the same class. Keep all extracted parts fixed. Finally erase the singleton.

**下一步**　Which initial choice permits all augmented parts to be extracted by this procedure?

**A.** Split the part of size 18.

**B.** Split the part of size 13.

**C.** Split the part of size 17.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Split the part of size 18.

For 18 the capacities 28,28,27 allow removing 21 and 1 from one class and 11 from another. On the 50 remaining vertices use capacities 17,17,16 to take 17,17 and the pair 13,3. For 17 or 13 consider the last stage that extracts any nonsingleton. Only the disposable singleton could remain, and it too could be taken in that stage using the one spare place. Thus all remaining entries would have to fit simultaneously. Here is a finite check. For each subset T containing a nonsingleton of the seven augmented entries, let N be its sum and M its largest member. Loop over k from 3 to |T|. Skip if M&gt;ceil(N/k). Start the k capacities at floor(N/k), add one to the first N mod k, then recursively place the entries in descending order into any bin with enough capacity, subtracting their sizes. Neither list has a successful subset among its 126 relevant subsets. More than |T| nonempty bins cannot be filled by whole positive parts, and an equitable coloring with more than N colors cannot contain a part larger than one. The last nonsingleton stage therefore cannot occur.

**原文明示障碍**　Repeated equitable colorings can leave prescribed parts too large to extract. The proof splits off a singleton before applying induction.

**本题改编**　Return to the failed equitable procedure with a new size list and allow one singleton split. Only one of three near-coloring choices admits a complete extraction schedule.

[Prescribing color class sizes under an Ore-type degree condition](https://arxiv.org/pdf/2612.29071v1#page=3) · Jaehoon Kim, Zimu Xiang

arXiv `2612.29071v1` · PDF pp. 3 · Theorem 2.1 and the preceding equitable splitting example · `pc_paper04_equitable_schedule`

</details>

## Q03

**概率**

To compare first occurrences of 00010001 and 00001000 at finite horizons, a remaining test requires nonnegative partial sums of X/E at r=128/253. Partial sums of a formal series mean ∑\_{j=0}^n cⱼrʲ, n≥0.

**已知进度**　The positive self-overlap shifts give a=z⁴ and b=z⁵+z⁶+z⁷. Write g=b/z⁴, X=1−g and E=(1+a)(1+b). Every partial sum of 1/E is in [0,1]. For X/E=P+(X−PE)/E use only the minimum partial sum of P, minus the sum of |cⱼ|rʲ over negative coefficients of the expanded polynomial X−PE.

**下一步**　Use P=(1−zⁱ−zʲ)(1−zᵏ) with {i,j,k}={1,2,4}. Which placement makes this particular certificate nonnegative?

**A.** Extract with k=2.

**B.** Extract with k=1.

**C.** Extract with k=4.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Extract with k=4.

The bounds on partial sums of 1/E follow inductively by writing 1/E=1−(E−1)/E, since (E−1)(r)&lt;1 and E−1 has nonnegative coefficients. Every negative residual coefficient then costs at most its weighted mass. For k=4,1,2 respectively the certificate lies in (0.0087,0.0088), (−0.0575,−0.0573), (−0.0221,−0.0219). To reproduce with integers, set pₘ equal to the coefficient of zᵐ in 1−zⁱ−zʲ−zᵏ+zⁱ⁺ᵏ+zʲ⁺ᵏ, zero outside its support. Let cₘ=Xₘ−∑\_{s∈{0,4,5,6,7,9,10,11}}p\_{m−s}. For m=0,…,17 weight each coefficient by 128ᵐ253^(17−m), take the smallest running sum for p and add the sum for min(0,cₘ). Divide by 253¹⁷.

**原文明示障碍**　One crude bound charges the same periods twice. The proof extracts a polynomial so a negative part cancels before the remaining coefficient loss is estimated.

**本题改编**　Retain the given words and loss estimate, but compare factored polynomial corrections using three placements of the overlap shifts.

[Finite-horizon win probabilities in Litt's game](https://arxiv.org/pdf/2612.29309v1#page=14) · Vaios Laschos

arXiv `2612.29309v1` · PDF pp. 14, 15, 16 · Section 7.2, length-eight example and Lemma 18 · `pc_paper04_overlap_preconditioning`

</details>

## Q04

**概率**

In a q-ary Hamming cube (q≥2), start with a subcube free on b given coordinates and fixed elsewhere at a vector v of length 2m. Add m vertices successively, each differing from v in exactly two of the still fixed coordinates. The b free and all previously freed coordinates are unrestricted. Free those two coordinates after each addition. Count distinct final sets of added vertices together with the distinguished seed v, as v varies.

**已知进度**　A lemma bounds the number of pairs (v,S) in the last 2m coordinates, where S is an unordered set of m restrictions admitting such an order, between c Hₘ and C Hₘ with Hₘ=(2m)! γᵐ q^(m²). Here c,C,γ&gt;0 are fixed. Encoding ordered histories instead gives only the estimate λᵐ Hₘ there, with λ&gt;1 fixed.

**下一步**　Which procedure covers every outcome and gives an upper bound O(Hₘ q^(bm)), uniformly in m, using the stated bounds?

**A.** Choose (v,S) once and count independent assignments of b-coordinate strings indexed by S.

**B.** Require newly freed pairs to occur by increasing least coordinate, then use the set bound with b-coordinate strings.

**C.** Count ordered histories with b-coordinate strings and divide that estimate by m! for the forgotten ordering.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Choose (v,S) once and count independent assignments of b-coordinate strings indexed by S.

Each new restriction differs from every earlier one on its newly freed pair. Thus restrictions are distinct labels for the b-coordinate strings, giving between c Hₘ q^(bm) and C Hₘ q^(bm) outcomes. Each assignment is attainable and recoverable, so dividing the history estimate by m! fails even numerically for large m since λᵐ/m! tends to zero. A fixed order of pairs can lose outcomes. With v=0000 the restrictions 0011 and 1111 have to be added in that order since the latter starts at distance four. This also defeats the proposed division by all permutations as a counting argument. Indeed with v all zero and nested supports of sizes 2,4,…,2m there is only one order for every m. No lower bound of m! histories per outcome is available.

**原文明示障碍**　Iterating the one-vertex estimate loses a factor greater than one per step. Restoring the whole sequence using a distinguished seed and an unordered set keeps the normalized coefficient bounded.

**本题改编**　Fix the old coordinate set and isolate the counting lemma. Introduce a canonical sorting attempt.

[Bootstrap percolation on Hamming graphs](https://arxiv.org/pdf/2612.28216v1#page=14) · Wanfang Chen, Jiabao Yang

arXiv `2612.28216v1` · PDF pp. 14, 15, 9 · After (3.1), removal and restoration of the terminal distance-two mergers, and Lemma 2.3 · `pc_paper01_merger_count`

</details>

## Q05

**调和分析**

To control a sum over nearly rectangular frequency configurations in the plane, the error per term must be O(1/D), independent of the shorter side. For a nonzero vector u let S(u) be reflection in the line it spans.

**已知进度**　Actual frequencies a,b,c,d obey a−b=c−d=h, a−c=b−d=v and |‖a‖²−‖b‖²−‖c‖²+‖d‖²|≤2. Write D=‖h‖≥‖v‖≥10. The observed centers A,B,C,E are respectively within distance one of a,b,c,d. Set H=(A−B+C−E)/2 and V=(A−C+B−E)/2.

**下一步**　The two pairings give access to the actual differences as well. Which expression has operator norm O(1/D) uniformly under the stated assumptions?

**A.** Combine S(H)+S(V).

**B.** Combine S(h)+S(V).

**C.** Combine S(H)+S(v).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Combine S(H)+S(v).

The alternating sum is 2h·v. The norm of S(u)+S(w) equals 2|u·w|/(‖u‖‖w‖), by diagonalizing the two-dimensional sum or using the double-angle matrix. Since ‖H−h‖≤2, S(H)+S(v) is at most 2(1+2‖v‖)/((D−2)‖v‖). For the others take a=(D,10), b=(0,10), c=(D,0), d=(0,0) and shift only the first two centers by (1,0). Then H=h and V=(1,10), giving norm 2/√101 for both.

**原文明示障碍**　The angle inferred from neighboring cap centers loses the short scale. Pairing in frequency space yields actual differences for the canceling reflections.

**本题改编**　Reduce the integral argument to a pointwise estimate. Compare two one-side replacements with center averaging.

[Sharp endpoint decoupling for the paraboloid in three dimensions](https://arxiv.org/pdf/2612.26385v1#page=4) · Xudong Lai, Shixiang Xu

arXiv `2612.26385v1` · PDF pp. 4, 14 · Introduction, reflection comparison, and Lemma 3.3 · `pc_paper01_reflection_pairing`

</details>

## Q06

**概率**

For a graph recurrence at p=21/100 a sufficient condition is to assign a number x&lt;1, x≥0 to each walk state, at least p times the product of 1/(1−y) over all its continuations, where y is the assigned child number. A repeated child type contributes repeatedly.

**已知进度**　Replace each edge of a simple cubic graph by a path of ten edges. Walks may never immediately reverse. After a step, the state i counts edges to the next degree-three junction going forward, with i=0 at a junction. From i&gt;0 there is one child i−1. From 0 there are two children 9. A root can start at any vertex with all outgoing steps allowed and gets its own number.

**下一步**　Pool the ten nonroot states into five classes, assigning one common number per class. A string gives the class digits for i=0 through 9. Which pooling still admits such bounds for every state and every root?

**A.** Pool by 0123420314.

**B.** Pool by 0123421034.

**C.** Pool by 0123420134.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Pool by 0123420134.

For 0123420134 give classes 0,…,4 the values (460,390,345,345,321)/1000. Substitution verifies all ten inequalities. A root at a junction needs p/(1−0.321)³&lt;0.7 and every other root at most p/(1−0.460)²&lt;0.73. Use 0.74. To disprove either alternative start five integers X at zero with scale L=100000. Each round set Y to five zeros. For each i in 0,…,9 put h=2 if i=0 and 1 otherwise, set j to the digit at i, k to the digit at i−1 cyclically, and replace Yⱼ by max(Yⱼ,⌊21L^(h+1)/(100(L−Xₖ)^h)⌋). Replace X by Y simultaneously. Monotonicity makes X/L a lower bound on any certificate. In both cases round 33 first crosses one, with X=(199638,290255,118090,290255,118090).

**证明节点改编**　The calculation bounds all nodes of a walk state by a common number. Every continuation counts, including repeats.

**本题改编**　Construct a subdivided cubic graph and compare three ways of pooling its one-step memory states. The certificates and counteriterations are new.

[A Complete Hierarchy of Local Lemmas](https://arxiv.org/pdf/2612.28048v1#page=4) · Dimitris Achlioptas, Konstantinos Kritahridis, Kostas Zampetakis

arXiv `2612.28048v1` · PDF pp. 4, 5 · Sections 1.1–1.2, equation (1.4) · `pc_paper02_pooled_walk_states`

</details>

## Q07

**组合**

Construct a hypergraph on eight indexed edges, each of size 102, for which no subset of vertices meets each edge in exactly 51 vertices. A vertex is represented by its eight incidence bits.

**已知进度**　The first seven columns of a binary matrix C have rows 1001010, 0011110, 0111110, 1100110, 1101000, 1010100, 0110011, 1001011. Append an eighth column. Each proposal gives an invertible C and a primitive positive integer vector v with Cv=d·1. Here primitive means the entries have gcd one.

**下一步**　Use vᵢ copies of column i as one block. Take as many whole blocks as possible without exceeding 102 in any row, then pad to 102 by all-one columns. Which last column makes the construction work?

**A.** Append 11001010.

**B.** Append 11001100.

**C.** Append 11001000.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Append 11001010.

The three choices 11001010, 11001000, 11001100 have absolute determinants 12,10,8. Direct multiplication gives respectively (d,v)=(6,(3,1,2,1,1,1,1,1)), (10,(5,2,4,1,1,2,2,2)), (8,(3,2,2,1,1,2,2,2)). After removing any chosen padding columns, equal row sums force the selection counts to be a scalar multiple of v by invertibility. Primitivity forces an integral scalar. At d=6 no padding is needed and 6 does not divide 51. At d=10 use five blocks and one of the two pads. At d=8 use six blocks and three of the six pads.

**证明节点改编**　A primitive positive solution controls the possible regular subblocks. Padding by all-one columns adjusts the target degree.

**本题改编**　Choose a last column of a new matrix with a fixed row sum target. The determinant and primitive denominator can differ.

[Positive discrepancy and the denominators of binary matrices](https://arxiv.org/pdf/2612.28495v1#page=2) · Jitendra Prajapati

arXiv `2612.28495v1` · PDF pp. 2, 3 · Definition of a block and Lemma 2.2 · `pc_paper02_padded_binary_block`

</details>

## Q08

**几何**

When excluding covers of [0,1]³ by rotated cubes of side strictly less than one, we need to prune impossible assignments of edge segments to a single smaller cube. The smaller cube may have any orientation and translation.

**已知进度**　One proposed cube must contain (1,1,t) for 0≤t≤u and (0,0,t) for 0≤t≤v. In its orthonormal frame every coordinate difference between covered points must have absolute value below one. The extreme cross differences are (1,1,u) and (1,1,−v).

**下一步**　Which assignment can be discarded on the basis of these segments alone, even with a free choice of side length below one?

**A.** Discard (u,v)=(0.62,0.22).

**B.** Discard (u,v)=(0.54,0.30).

**C.** Discard (u,v)=(0.69,0.17).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Discard (u,v)=(0.54,0.30).

For the extreme differences X,Y in that frame we have ‖X‖²=2+u², ‖Y‖²=2+v², X·Y=2−uv. Thus |Xᵢ|&gt;u, |Yᵢ|&gt;v. Any opposite signs give X·Y&lt;2−uv. With signs matching, ∑(1−|Xᵢ|)&lt;(1−u²)/(1+u)=1−u, and likewise for Y. Hence 2−uv&gt;1+u+v, or (1+u)(1+v)&lt;2, violated by (0.54,0.30). For both remaining pairs the product is smaller than two. Choose θ with v&lt;tan(θ/2)&lt;(1−u)/(1+u). Map (1,1,0) to (α sin θ,α cos θ,β) and (0,0,1) to (cos θ,−sin θ,0), with β just below one and α=√(2−β²), preserving their Gram matrix. At α=1, sin θ+u cos θ&lt;1 and cos θ+v sin θ&lt;1 by the chosen interval, and the other ends of the coordinate ranges exceed −1. These strict inequalities persist. The third components are β, and differences on each separate segment are shorter than one. Hence all three coordinate widths are below one, giving a containing cube.

**证明节点改编**　Edge coverage alone does not certify a solid cover. In the contact analysis a smaller cube obeys a strict product constraint for two segments on opposite edges.

**本题改编**　Use three new contact patterns. Prove realizability of the rival pairs by constructing orientations, in addition to the source obstruction.

[Four Smaller Cubes Are Necessary and Sufficient to Cover a Unit Cube](https://arxiv.org/pdf/2612.26604v1#page=3) · Wentao Long

arXiv `2612.26604v1` · PDF pp. 3, 4 · Section 3.1 and Lemma 3(3), inequality (1) · `pc_paper02_opposite_edges`

</details>

## Q09

**概率**

In a planar radial tail problem let Q(t) be the quantile of the squared radius at probability t. In the following relaxation Q is any finite nonnegative nondecreasing convex function on [0,1] satisfying Q(1/2)=1 and Q(4/5)=5. Find the sharp lower bound on the second moment ∫₀¹ Q(t)dt.

**已知进度**　Choose one supporting line through each marked point and bound Q from below by their maximum with zero. For slopes s,u this envelope is E(t)=max(0,1+s(t−1/2),5+u(t−4/5)). Each proposed envelope itself satisfies both constraints and is an admissible Q.

**下一步**　Which choice of slopes realizes the sharp lower bound, so integrating that envelope gives the minimum among all admissible Q?

**A.** Use (s,u)=(10,15).

**B.** Use (s,u)=(9,14).

**C.** Use (s,u)=(8,16).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use (s,u)=(10,15).

On [2/5,3/5] convexity gives integral at least 1/5 by the midpoint bound. On [3/5,1] it gives at least 2. The rest contributes a nonnegative amount. With (10,15) the pieces switch at 2/5 and 3/5 and reach 11/5 in total. For either competing pair the first tilted line is already positive at 2/5, so a positive amount is lost on the initial interval.

**证明节点改编**　An upper support of the radial distribution gives a lower support for the quantile. Integrating its square controls the second moment.

**本题改编**　In the planar case use squared radii. Introduce a second prescribed quantile and ask which pair of slopes minimizes the induced moment bound.

[Gauss Inequality for Star-Unimodal Random Vectors: A Direct Proof and Sharpness](https://arxiv.org/pdf/2612.28432v1#page=12) · Dmitrii Bedin

arXiv `2612.28432v1` · PDF pp. 12, 13, 14 · Theorem 3.1, equations (19)–(21) · `pc_paper02_quantile_supports`

</details>

## Q10

**分析**

For h=1/n and fixed A&gt;0 consider the Euler grid x₀=0, xⱼ₊₁=xⱼ+hF(xⱼ) with F(x)=A+x^(1−h)/(h(1−h))−x/h. In a convergence-rate argument the corrected time defect is eⱼ=∫\_{xⱼ}^{xⱼ₊₁} dx/F(x)+(h/2)log(F(xⱼ₊₁)/F(xⱼ))−h.

**已知进度**　The derivative F′ is unbounded at zero, so the early steps need an endpoint correction. On bounded t≥0, F(Aht)/A=1+h t(1−log(Ah)−log t)+O(h²log² h) uniformly, with t log t taken as zero at zero.

**下一步**　Subtract a model defect −(h²/2)∫₀¹ K(t)/(j+t)dt. Which kernel makes the remainder o(h²) for every fixed integer j≥0 as n→∞? Each proposed kernel integrates to 1/6.

**A.** Take K(t)=t(1−t).

**B.** Take K(t)=2t(1−t)².

**C.** Take K(t)=2t²(1−t).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Take K(t)=t(1−t).

Set y=x/(Ah), f(t)=t(1−log(Ah)−log t). For fixed j, yⱼ=j+O(h|log h|) and yⱼ₊₁−yⱼ=1+hf(yⱼ)+o(h). Expand the reciprocal and log to first order. Dividing eⱼ by h² leaves [f(j)+f(j+1)]/2−∫₀¹f(j+t)dt+o(1). Replacing the endpoints by integers here costs o(1), by the given bounds and continuity of t log t on a compact interval. The affine part cancels. Two integrations by parts give half the integral of t(1−t)f″(j+t), where f″(x)=−1/x. The boundary term at j=0 is valid by t log t→0. For j=0 the correct coefficient is −1/4, whereas 2t²(1−t) gives −1/6 and 2t(1−t)² gives −1/3.

**原文明示障碍**　The Euler field has singular derivatives at zero. Trapezoidal cancellation controls the first few step errors.

**本题改编**　Instead of merely bounding the sum, identify the precise first nonzero correction at fixed index. Compare three quadrature kernels that agree to first order far from the endpoint.

[Sharp 1/n Convergence Rates in Prophet Inequalities](https://arxiv.org/pdf/2612.28096v1#page=14) · Dongchen Li

arXiv `2612.28096v1` · PDF pp. 14, 15 · Proposition 2.5, (31)–(35), first range of steps · `pc_paper02_singular_grid`

</details>

## Q11

**分析**

For a transport estimate with small parameter 0&lt;δ&lt;1, the contribution of shell j≥1 is bounded by δ·4ʲ/λ²+4^(−j)λ for 0&lt;λ≤2ʲ/4, or trivially by 2^(−j). The goal is a total bound O(δ^(1/3)).

**已知进度**　Use one smoothing radius per block. Start at m=64 and let the next block start at m′=⌊θm⌋. Cover indices m,…,m′−1 with λ=δ^(1/3) 2^(κm). If λ exceeds 2ᵐ/4 use only the trivial bound for the whole block, otherwise sum the displayed smoothing estimates. Handle j&lt;64 individually.

**下一步**　Which parameters make this particular sum of bounds O(δ^(1/3)), uniformly as δ decreases?

**A.** Take θ=7/4 and κ=11/6.

**B.** Take θ=7/4 and κ=2.

**C.** Take θ=11/6 and κ=7/4.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Take θ=7/4 and κ=11/6.

Relative to δ^(1/3), the two parts of a smoothed block are comparable by geometric summation to 4^((θ−κ)m) and 2^((κ−2)m). At θ=7/4, κ=11/6 both are summable. If capped, the block costs at most 2·2^(−m)&lt;8λ4^(−m), absorbed by the second sum. The finitely many initial shells accept λ=δ^(1/3) for small δ. In each other case one of the relative costs is at least a fixed positive constant per smoothed block. Arbitrarily many initial blocks are smoothed for sufficiently small δ, defeating the claimed order for this sum.

**原文明示障碍**　Using one cutoff for all scales loses the desired exponent. Local smoothing and a trivial bound past the scale cap avoid that loss.

**本题改编**　Specialize to dimension three and second moment control. Interpolate between global and individual smoothing by grouping entire blocks of shells, with explicit costs.

[Sliced and classical Wasserstein distances: Explicit Hölder bounds under moment assumptions](https://arxiv.org/pdf/2612.28384v1#page=9) · Gerardo Barrera, Michael A. Högele

arXiv `2612.28384v1` · PDF pp. 9, 19 · Equations (1.17)–(1.18) and Remark 5.2 · `pc_paper02_shell_grouping`

</details>

## Q12

**极值组合**

To construct a 3-uniform hypergraph H with no independent six-set, start with a block V and three further blocks B,D,E. We can redirect some triples without changing their expected count when B and D have equal weight. We need a split V=A∪C that makes the redirection safe.

**已知进度**　V has seven disjoint classes X₁,X₂,X₃,Y,P,Q,Z. Colour all pairs inside V. Make X₁∪X₂∪X₃, Y and Q red cliques. The pairs across X₁–Y, X₂–Z, P–Q, and (P∪Q)–(X₂∪X₃∪Z) are also red. Each Y–Q pair is free to take either colour. Everything else is blue. Inside V the edges of H are the monochromatic triples except for triples meeting all three X classes. You may use that every five vertices in V contain an edge of H.

Include every triple within any one of B,D,E. Include every triple with two vertices in B and one in C, two in D and one in E, or two in E and one in A. Complete each blue pair within A to an edge with every vertex of B, and each red pair within A with every vertex of D. For pairs within C exchange B and D in this rule. There are no further edges.

**下一步**　Which choice of C, taking A=V∖C, ensures that every six vertices contain an edge for all class sizes and all choices of the free colours?

**A.** Send the pairs from B to C=X₁∪Y∪P.

**B.** Send the pairs from B to C=X₁∪Y∪Z.

**C.** Send the pairs from B to C=X₁∪X₂∪P.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Send the pairs from B to C=X₁∪Y∪P.

Take C=X₁∪Y∪P. In an independent set a triple in either side A or C has both colours and therefore excludes both B and D. Also two vertices in each side must have like-coloured within-side pairs. Indeed, if the C pair is blue it meets P, which sees all of A in red, forcing the A pair blue. If the C pair is red but the A pair blue, no triple of the four is exceptional. Avoiding monochromatic triples forces the red cross-pairs to be a perfect matching. Two X₁ vertices cannot distinguish the A vertices. Thus some Y vertex is matched, necessarily into Q. Its partner in Q is red-adjacent to every possible other match in Q,X₂,X₃, contradicting the blue A pair. Hence two pairs also exclude B and D. If the independent set meets B or D, each of the five parts has at most two representatives and at most one of A,C is doubled. Each doubled part then forces a different empty part, giving size at most five. If both B,D are empty, at most four lie in V. Two in E would exclude A, and any four in C include three from the red clique X₁∪Y or two from P forming a blue triple with a third. This finishes the bound. For C=X₁∪Y∪Z take one each in X₁,Z,X₃,P,B,E. The four in V have red path X₁–X₃–P–Z and both internal pairs point to D. For C=X₁∪X₂∪P use Y,X₁,X₂,Z,D,E. The red path is Y–X₁–X₂–Z and both pairs point to B. Both six-sets are independent.

**证明节点改编**　The construction puts X₁,Y₁,P on the side hit by the B arrow. To control independent sets after redirecting the pairs, Lemma 3.2 studies independent quadruples split evenly across the two sides. Lemma 3.1 also needs the case in which both destinations are absent.

**本题改编**　Keep X₁,X₂,X₃,Y₁,P,Q,U₂, rename Y₁ and U₂ as Y and Z and set the other classes empty. The two alternative splits and their witnesses are constructed here. The local goal isolates the independence bound from the density calculation.

[Turán's conjecture for complete $3$-uniform hypergraphs is false](https://arxiv.org/pdf/2612.29241v1#page=7) · Jie Ma, Ziyuan Zhao

arXiv `2612.29241v1` · PDF pp. 7, 8, 3, 4 · Section 3.1, destination table and Lemmas 3.1–3.2, Figure 2. The colouring is in Section 2.1 and Figure 1. · `pc_paper03_redirected_pairs`

</details>

## Q13

**代数组合**

For a simple graph H on vertices 0,…,8 with every degree even, let N(H) count the binary diagonals one can add to its adjacency matrix to make it invertible over the field with two elements. We have proved that N(H) is odd and at most 171, with equality exactly for a single 9-cycle. We seek an upper bound of 170 on a conditional average.

**已知进度**　Start with any such graph G. A binary vector y has one coordinate for each of the triples 036, 045, 347, 024, 125, 257, 156. A triple denotes its three indicated vertices. For every selected coordinate (bit 1), toggle all three pairs of its triple, with repeated toggles cancelling, to obtain H(y). This preserves even degrees. Average N(H(y)) over the vectors of even weight.

**下一步**　Which involution proves the bound pair by pair, meaning that the two counts in every matched pair sum to at most 340 for every initial G?

**A.** Leave the bit for 024 fixed and reverse all six other bits.

**B.** Leave the bit for 257 fixed and reverse all six other bits.

**C.** Leave the bit for 045 fixed and reverse all six other bits.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Leave the bit for 024 fixed and reverse all six other bits.

Two counts can exceed 340 in sum only if both are 171. Their graphs would be two 9-cycles with symmetric difference D equal to the XOR of the six toggled triangles. With 024 fixed, the edges of D are 03,04,05,06,12,16,27,34,36,37,45,47,56,57. At each vertex the common degree of the two cycles must be 2−deg\_D/2. This gives degree two at 8, degree one at 1 and 2, and zero elsewhere. The shared edges are forced to be 18 and 28. One cycle also uses 12, closing a triangle and preventing a 9-cycle. With 045 fixed, the cyclic words 021856374 and 034275816 give two 9-cycles whose XOR is exactly the prescribed difference. With 257 fixed use 021873456 and 036187425. In each counterexample choose G to be the first cycle and y=0. Its partner gives the second cycle, so the sum is 342.

**证明节点改编**　A binary parameter selects a sum of odd-support rank-one updates. The paper bounds the average number of nonsingular diagonal completions by pairing parameters whose graphs cannot both be cycles. Each nonmaximizer loses at least two by parity.

**本题改编**　Restrict to even-weight parameters at rank nine and use translations changing six coordinates. The seven supports, competing directions and cycle witnesses are new. The original argument uses a single coordinate on the whole cube.

[A proof of the Arratia-Bollobás-Sorkin conjecture on the interlace polynomial](https://arxiv.org/pdf/2612.28130v1#page=8) · Dongxu Li, Qi Yan

arXiv `2612.28130v1` · PDF pp. 8, 7, 5, 6 · Proposition 10, pairing argument on p. 8. See Lemma 9, Lemma 6 equations (5)–(6), and Proposition 7. · `pc_paper03_completion_slices`

</details>

## Q14

**概率组合**

In a tournament, build a set U to supply many incoming neighbours to every remaining vertex. For x outside U put w(x)=2^(−|{u∈U : u→x}|) and W=∑w(x) over outside vertices. Adding v to U removes w(v) and halves the weights of all remaining x with v→x. We want a rule guaranteeing expected decrease at least W/4 at every stage with W&gt;0.

**已知进度**　Draw five vertices X₁,…,X₅ independently with replacement from the outside vertices using probabilities w(x)/W. Put s(x,y)=1 if x→y, −1 if y→x and 0 for x=y. Accept the tuple with probability (1+∏\_{i=1}^4 s(Xᵢ,Xᵢ₊₁))/2 and otherwise draw a fresh tuple until one is accepted.

**下一步**　Which rule for using the accepted tuple gives the required conditional expectation for every tournament and every current set U?

**A.** Add the vertex in position 3 to U.

**B.** Add the vertex in position 2 to U.

**C.** Add the vertex in position 1 to U.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Add the vertex in position 1 to U.

Write μ=w/W. On functions with inner product weighted by μ, Kf(x)=∑ᵧ μ(y)s(x,y)f(y) is skew-adjoint. Put d=K1, p=K²1 and q=K³1. The decrease divided by W for a chosen v is (1+d(v)+3μ(v))/4. The three accepted marginals have densities relative to μ proportional respectively to 1+K⁴1, 1−d q, 1+p², by conditioning on the chosen position and reversing the preceding edges. All normalizers equal Z=1+⟨p,p⟩≤2. For position 1 the mean of d is zero since ⟨1,d⟩=0 and ⟨d,K⁴1⟩=−⟨1,K⁵1⟩=0. For both other positions take U empty and three groups of sizes 5m,3m,m for m=301, each internally a regular tournament (use cyclic orientation), all cross-arcs going from earlier to later groups. Then μ is uniform on 9m vertices. On group-constant functions K has entries s(i,j)μ(group j) off the diagonal and zero on it. Thus d=(4,−4,−8)/9, p=(−20,−28,−8)/81 and q=(−92,92,184)/729. For positions 2 and 3 the respective means of d multiplied by Z are −2944/177147 and −640/177147. Even after division by Z≤2 both means are below −3/(9m), so neither gives the promised decrease.

**证明节点改编**　To find a small set supplying directed neighbours for later path attachments, the authors weight each outside vertex by two to the negative number of available neighbours. They sample proportionally to this weight and use the unique orientation of each pair to bound the expected decrease by W/4 from below.

**本题改编**　Keep the same potential and orientation convention, but select among three positions under a common rejection sampler. The skew-adjoint argument and the two failures on a finite tournament are constructed for this question.

[A linear threshold for embedding trees with few leaves in tournaments](https://arxiv.org/pdf/2612.28847v1#page=10) · Gengtao Liu, Yunshu Gao

arXiv `2612.28847v1` · PDF pp. 10, 11 · Section 4.1, Lemma 4.2, first paragraph of the proof on p. 10, displayed expected decrease in W following (4.3). · `pc_paper03_tournament_sampling`

</details>

## Q15

**图论**

Build a Hamilton cycle of C₅ □ T by starting with one copy of C₅ over each tree vertex. Number cycle vertices modulo 5. For each tree edge uv choose a colour j, delete edge {j,j+1} in the copies at u and v, and insert the two links across uv at coordinates j and j+1. At every tree vertex the incident colours must be distinct. Such switches merge the cycles along T.

**已知进度**　The root has type A. Every vertex at depth less than h has exactly three children, of types A,B,C respectively, and depth h consists of leaves. Here the root has depth 0. A row (a,b,c) at a parent prescribes a compulsory link at coordinate a across its edge to the A child, at b to the B child and at c to the C child. Parents of type B use (4,0,3) and those of type C use (4,4,1).

**下一步**　Which row for all parents of type A permits the switch construction with every compulsory link for every positive height h?

**A.** Use row (2,3,0) at type A.

**B.** Use row (3,2,0) at type A.

**C.** Use row (0,3,2) at type A.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use row (3,2,0) at type A.

Let S\_X(t) be the possible incoming colours for a height-t subtree rooted at type X, before imposing the prescription from its parent. Start all sets at U={0,1,2,3,4}. For row (a,b,c), intersect the three old child sets respectively with {a−1,a},{b−1,b},{c−1,c} modulo 5. For each choice of distinct representatives, include in the new parent set every unused colour. Take the union over choices. This is exact by independence of the subtrees. The root works precisely when its set is nonempty because three child colours leave two unused colours. Write digit strings for sets. For (3,2,0), the successive triples of sets are (U,U,012), (1234,0134,012), (234,0134,012), and the last triple repeats. For (2,3,0) the first two triples agree with these, then come (124,0134,012) and (124,13,012). For (0,3,2) they are (U,U,012), (U,0134,012), (0124,0134,012), (0124,13,012). In either rival at step five a B parent can use only 4 or 0 on the link to its B child, whose set is 13. Thus the new B set is empty. At height six the root therefore fails.

**证明节点改编**　The paper indexes the colours of tree edges by edges of a cycle and switches the two copies of the selected edge across each tree link. Properness prevents conflicts and the colour of one tree edge can be chosen to force a given vertical edge.

**本题改编**　Require one prescribed vertical edge at every tree link simultaneously. The recursive three-type family, the three prescriptions and the extension computation are new.

[Cartesian products of high dimension are Hamiltonian](https://arxiv.org/pdf/2612.28690v1#page=5) · Anna Geisler

arXiv `2612.28690v1` · PDF pp. 5, 4, 6 · Section 3.1, Lemma 3.1, alternative proof by edge-colouring and merging cycles on p. 5. Lemma 3.3 on p. 6 uses prescribed edges. · `pc_paper03_prescribed_splices`

</details>

## Q16

**线性代数**

Minimize tr((I−√L)²) over real symmetric 3 by 3 matrices with 0 ≼ L ≼ Pᵢ for every i. We want a dual certificate at L₀=I/4.

**已知进度**　Put Pᵢ=L₀+I−vᵢvᵢᵀ/(vᵢᵀvᵢ). The first five directions are (1,−1,2), (1,−1,−2), (1,2,0), (2,−1,0), (0,1,−2). At L₀ the objective has gradient −I. A certificate consists of positive semidefinite Yᵢ with ∑Yᵢ=I and tr(Yᵢ(Pᵢ−L₀))=0 for every i.

**下一步**　Which sixth constraint lets the proposed certificate go through?

**A.** Take the slack with kernel spanned by (1,0,−2).

**B.** Take the slack with kernel spanned by (2,1,1).

**C.** Take the slack with kernel spanned by (1,−2,1).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Take the slack with kernel spanned by (2,1,1).

Each slack is the orthogonal projection onto vᵢ⊥. Its trace pairing with Yᵢ vanishes only when Yᵢ=wᵢvᵢvᵢᵀ with wᵢ≥0, by positivity. Vectorize in the order 11,12,13,22,23,33. With last directions (2,1,1), (1,−2,1), (1,0,−2) the six-column determinants are 2280, −1880, 640. For the first direction the unique weights are (1/19,2/19,14/95,23/190,3/38,1/19). For the second the last weight is −3/47, and for the third the fifth is −3/16, by solving the same linear system.

**证明节点改编**　The deterministic step optimizes the squared distance of a square root from the identity under several semidefinite upper bounds. Its dual uses a sum of positive multipliers.

**本题改编**　Construct three six-constraint instances in dimension three. Test the geometry of the active slack kernels at a fixed candidate. The directions and the certificate calculations are new.

[Convex-order Minorants and an Entropic Gaussian Correlation Inequality](https://arxiv.org/pdf/2612.29273v1#page=3) · Thomas A. Courtade

arXiv `2612.29273v1` · PDF pp. 3, 4 · §3, Lemma 6, common matrix minorant and its dual · `pc_paper05_active_slacks`

</details>

## Q17

**分析**

Let X,Y be independent uniform signs. For positive densities g with E g=1 put B(s,u)=1+sX+uY, k(s,u)=E[1/B(s,u)] and L(s,u;g)=k(s,u) E[g² B(s,u)]. We need a trial density controlling three losses simultaneously.

**已知进度**　Take a=1/2, sₜ=a+3t² and K=k(a,0). Use the pairs (a,0), (−a,0), (sₜ,t) and the benchmark Hₜ=2/(1/K+1/k(sₜ,t)). Try g=1−htY+jtXY+zt²X for fixed real coefficients and small t&gt;0.

**下一步**　Which tilt makes the maximum of the three losses at most Hₜ−ct² for some fixed c&gt;0 and all sufficiently small t?

**A.** Use (h,j,z)=(3/5,1/4,−31/12).

**B.** Use (h,j,z)=(2/3,−1/4,−13/4).

**C.** Use (h,j,z)=(3/5,−1/3,−37/12).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use (h,j,z)=(3/5,−1/3,−37/12).

All trials have mean one and stay positive for small t. Averaging the four reciprocals gives K=4/3 and k(sₜ,t)=K+(256/27)t²+o(t²), so Hₜ/K=1+(32/9)t²+o(t²). Put x=z−hj and b=h²+j². The moments E g², E Xg² and E Yg² start with 1+bt², 2xt² and −2ht. Since x&lt;0 throughout, the two potentially largest losses minus Hₜ, divided by Kt², tend to b−x−32/9 and b+x−2h+32/9. In order of z=−37/12,−13/4,−31/12 the pairs are (−181/900,−17/300), (5/144,−17/48), (−1439/3600,161/3600). Only the first has both limits negative.

**证明节点改编**　In a four-point sharpness construction, eliminating a moment produces a harmonic benchmark. A small tilt has to beat it simultaneously for several losses.

**本题改编**　Specialize to the quadratic loss, set the third perturbation explicitly, allow an interaction between the signs and use the equal-weight harmonic benchmark. The latter agrees with the weighted one through second order.

[Sharp stability of optimal common averages in weighted sequence spaces](https://arxiv.org/pdf/2612.25907v1#page=4) · Abdul Rab

arXiv `2612.25907v1` · PDF pp. 4 · §4, Theorem 4.1, second-order trial density · `pc_paper05_trial_density`

</details>

## Q18

**概率**

Suppose X and Y take values in [0,1] with equal means. For t&lt;1/2 we have Pr(X≥t)≥Pr(Y≥t), and for t&gt;1/2 the inequality is reversed.

**已知进度**　For a set S of counts, let Fₛ(x) be the probability that 11 independent trials with success probability x give a count in S. We want to pass the comparison through this randomized test, using only the given tail information.

**下一步**　Which choice guarantees E Fₛ(X) ≤ E Fₛ(Y) for every admissible pair?

**A.** Accept counts in {0,3,4,7,8,11}.

**B.** Accept counts in {0,2,4,7,9,11}.

**C.** Accept counts in {0,2,3,8,9,11}.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Accept counts in {0,2,4,7,9,11}.

For {0,2,4,7,9,11}, Fₛ is symmetric about 1/2. At x=(1+2u)/(2+2u), its derivative with respect to x, multiplied by 128(1+u)¹⁰/11, equals 128u¹⁰+1008u⁵+1680u⁴+1080u³+315u²+35u. Thus the derivative is nonnegative on the right and nonpositive on the left. Integrate it against the tail difference. For each other S use X uniform on {b,1−b} and Y uniform on {a,1−a}. Take (a,b)=(1/10,2/10) for {0,2,3,8,9,11} and (2/10,3/10) for {0,3,4,7,8,11}. These pairs satisfy the hypotheses, yet 10¹¹(Fₛ(b)−Fₛ(a)) is respectively 495170830 and 9773676000.

**证明节点改编**　The proof integrates the signed difference of two tail functions on either side of a crossing to compare expectations.

**本题改编**　Fix the crossing and construct symmetric binomial tests. One can exploit the known crossing directly. The two counterexamples use equal means and two atoms apiece.

[Extremal properties of circular cones](https://arxiv.org/pdf/2612.27645v1#page=11) · Zakhar Kabluchko

arXiv `2612.27645v1` · PDF pp. 11, 12 · §2.2, Lemma 2.5, single crossing and convex order · `pc_paper05_crossing_test`

</details>

## Q19

**实分析**

Let φ(x)=2|x|^(3/2)/3, M(x)=sgn(x)|x|^(3/4) with M(0)=0, and D(b,a)=φ(b)−φ(a)−φ′(a)(b−a). We need a scalar estimate before integrating over coordinates that may have different signs.

**已知进度**　For real a≠0 and b set r=|b/a|^(1/4). Seek |M(b)−M(a)|² ≤ K(r)D(b,a). Work with K(r)=(3+hr+(3d/2)r²)/(1+cr+dr²), so K(0)=3 and the limit of K at infinity is 3/2.

**下一步**　Which majorant can be used uniformly for both signs of b/a and also for b=0?

**A.** Use (h,c,d)=(121/10,3,3).

**B.** Use (h,c,d)=(104/25,1,1).

**C.** Use (h,c,d)=(243/25,2,4).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use (h,c,d)=(121/10,3,3).

Scale to a=1 and write b=σr⁴, σ=±1. The residual after clearing positive factors is P=(3+hr+3dr²/2)(1+2r⁶−3σr⁴)−3(1+cr+dr²)(1−σr³)². For c=3 and σ=1 this is r(r−1)²(152r⁴+199r³+63r²+17r+31)/10. For σ=−1, substitute r=u/(2+2u) on the lower half up to 1/2. The numerator over 640(1+u)⁷ is u(39u⁶+249u⁵+4086u⁴+10360u³+10800u²+5232u+992). For r=u+1/2 the numerator over 640 is (2u+1)(4864u⁶+19872u⁵+37296u⁴+34192u³+13704u²−30u+39), nonnegative since the last quadratic has negative discriminant. For c=1, σ=−1, r=7/15 the residual is −26923631/4271484375. For c=2, σ=−1, r=8/15 it is −6685576/1423828125.

**证明节点改编**　A scalar Bregman divergence controls the squared increment of a signed fractional power. The proof separates equal and opposite signs.

**本题改编**　Specialize the power and replace the paper's uniform constant by three proposed scale-dependent bounds. Equal signs alone do not decide the comparison.

[Sharp convergence rates for Chebyshev greedy algorithm in Sobolev spaces](https://arxiv.org/pdf/2612.28766v1#page=5) · Yuwen Li, Guozhi Zhang

arXiv `2612.28766v1` · PDF pp. 5, 6 · §2.2, Lemma 2.1, estimate (2.14) · `pc_paper05_signed_scalar`

</details>

## Q20

**几何**

For a convex body K in ℝ³ write Ψ(K)=inf over ξ∈ℝ³ of ∫\_K exp(ξ·p) dp. We want the unweighted volume to realize this infimum without a translation.

**已知进度**　Use K={(x,y,z): −3≤x≤3, |y|≤h(x), |z|≤k(x)}. Both widths are piecewise linear between consecutive integer knots from −3 to 3. The seven values of h in order are (1,7,10,11,11,10,4). Each proposed k is positive and concave, and they all have the same integral.

**下一步**　Which section profile permits the substitution Ψ(K)=vol(K)?

**A.** Set k to (4,10,12,13,11,7,2) at the knots.

**B.** Set k to (4,10,13,12,11,7,2) at the knots.

**C.** Set k to (4,10,13,13,10,7,2) at the knots.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Set k to (4,10,13,12,11,7,2) at the knots.

The transform is convex and differentiable, so its value at zero is minimal exactly when its gradient there vanishes. Reflection removes two components. The remaining one is 4∫x h(x)k(x)dx. On [i,i+1] write h(i+t)k(i+t)=A+Bt+Ct². The contribution to 12∫xhk is i(12A+6B+4C)+6A+4B+3C. The three sums in order of the central triples (13,12,11), (13,13,10), (12,13,11) are 0, −128, 113. A nonzero gradient gives a strictly decreasing direction.

**证明节点改编**　The gradient of the log Laplace transform is the barycenter under the tilted law. Vanishing of this moment identifies the minimizing tilt.

**本题改编**　Use convex bodies with rectangular slices and vary one concave width. Equal integrals of that width do not settle the mixed first moment.

[A solution to Dar's conjecture](https://arxiv.org/pdf/2612.29265v1#page=4) · Yude Liu, Xinbao Lu, Qiang Sun, Kaiwen Yang

arXiv `2612.29265v1` · PDF pp. 4 · §2, minimizing tilt preceding (2.2) · `pc_paper05_centered_body`

</details>

## 补充试验 · 四篇独立来源

## Q21

**交换代数**

While removing denominators from an auxiliary system, let M be free of finite rank over k[x,y], k a field. A polynomial matrix D on M satisfies D²=0 and Dc=xy z. We want to subtract a boundary Db from c before dividing by xy, so the resulting vector maps to z after division.

**已知进度**　On the x-axis and y-axis separately we have polynomial solutions bₓ,bᵧ of Db=c after restriction. These particular inputs are fixed for the test. A global solution need not restrict to these same local solutions. Let Hₓ and Hᵧ be the subspaces of values at the origin of polynomial homogeneous solutions along the respective axes. Before making any adjustments, compute d=bₓ(0)−bᵧ(0).

**下一步**　For every system and every initial pair of local solutions, which condition on this fixed d holds exactly when some polynomial b makes c−Db divisible by xy?

**A.** Test d for membership in Hₓ∩Hᵧ.

**B.** Test d for membership in ker D(0,0).

**C.** Test d for membership in Hₓ+Hᵧ.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Test d for membership in Hₓ+Hᵧ.

Any global b gives local homogeneous corrections whose values make the two restrictions agree at the origin. Their difference realizes d in the sum. Conversely the sum condition permits changing the two solutions to have common value v. The polynomial bₓ(x)+bᵧ(y)−v then works, since vanishing on both axes implies divisibility by xy. For the other tests let M have basis e₁,e₂ and De₁=0. With De₂=xe₁ and c=0 one may take bₓ=0,bᵧ=e₂. A global solution exists but d is outside the intersection. With De₂=(x+y)e₁ and c=xe₁ take bₓ=e₂,bᵧ=0. Then D(0,0)=0 but both H spaces are spanned by e₁. In both examples z=0.

**原文明示障碍**　A rational solution need not specialize to a polynomial one. For a linear denominator factor the paper corrects a pair by a boundary before cancelling that factor.

**本题改编**　Ask when two chosen local corrections can be glued to remove two factors at once. The module example, two-axis test and counterexamples are constructed here.

[A proof of the Additive Basis Conjecture](https://arxiv.org/pdf/2612.28575v1#page=9) · Peter Keevash

arXiv `2612.28575v1` · PDF pp. 9, 10, 4 · Example 2.5 and the lifting step (18) in §2.4 · `ps_paper06_axis_corrections`

</details>

## Q22

**组合**

An iterative cycle-merging argument spends a fraction proportional to 1/tᵢ at stage i and records a number of vertices proportional to aᵢtᵢ⁸. Here aᵢ is the fraction of cycles still active. We no longer know that the active count decays geometrically.

**已知进度**　Consider any family of finite nonincreasing profiles 1≥a₁≥⋯≥aₙ&gt;0, extended by zero. Each profile can have its own real schedule tᵢ≥1 for 1≤i≤n. We need both ∑1/tᵢ and ∑aᵢtᵢ⁸ bounded by one constant over the family. Put Iⱼ={2ʲ,…,2^(j+1)−1}, j≥0.

**下一步**　Uniform boundedness of which quantity exactly characterizes the existence of such schedules?

**A.** Bound the exit sum ∑ᵢ i(aᵢ−aᵢ₊₁)^(1/9).

**B.** Bound the exposure moment (∑ᵢ i⁸aᵢ)^(1/9).

**C.** Bound the block sum ∑ⱼ 2^(8j/9)(∑\_{i∈Iⱼ} aᵢ)^(1/9).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Bound the block sum ∑ⱼ 2^(8j/9)(∑\_{i∈Iⱼ} aᵢ)^(1/9).

Hölder bounds ∑aᵢ^(1/9) by (∑1/tᵢ)^(8/9)(∑aᵢtᵢ⁸)^(1/9). Taking tᵢ=aᵢ^(−1/9) suffices. The dyadic expression dominates this sum by Hölder on each block. Its j-th term is at most 2ʲ a\_{2ʲ}^(1/9), at most twice the preceding block's sum of ninth roots for j≥1. The exit condition is too strong on aᵢ=(n+i)^(−9), 1≤i≤n. The desired sum is at most one, but for n/2≤i&lt;n the drop is at least 9/(2n)^10, so the exit sum grows at least on the order of n^(8/9). The exposure condition is too weak on prefixes of aᵢ=i^(−9)(1+log i)^(−2), whose exposure stays bounded while the sum of ninth roots diverges.

**证明节点改编**　A cycle-merging argument has a reciprocal loss and an eighth-power cost of recording vertices. Geometric decay of the active count allows a polynomial schedule.

**本题改编**　Remove geometric decay. Ask for an exact criterion for the same two budgets across arbitrary finite profiles, with a schedule allowed to see the whole profile.

[Cycles with many chords: an inverse Ackermann bound](https://arxiv.org/pdf/2612.28629v1#page=13) · Xiaolin Wang

arXiv `2612.28629v1` · PDF pp. 13, 12, 3 · §4.2, Lemma 4.4 and proof of Lemma 3.2 · `ps_paper06_merger_budgets`

</details>

## Q23

**调和分析**

Let f≥0 on ℝ² have integral one. At each pair j,k≥0 of integer scales partition the plane into half-open rectangles R of side lengths 2ʲ,2ᵏ on the corresponding grid based at zero. Write m\_R for the mean and D\_R for the integral of f with signs +,−,−,+ on the four equal quadrants in row order, divided by |R|.

**已知进度**　We need ∑\_{j,k} ∑\_R |R| D\_R²/(m\_R+dⱼₖ) bounded independently of f. Add a floor dⱼₖ=[(1+j)(1+k)Lⱼₖ]^(3/4)/2^(j+k). The scales in each coordinate range independently to infinity.

**下一步**　Which choice makes the sum uniformly finite?

**A.** Use scale separation, Lⱼₖ=1+|j−k|.

**B.** Use the shorter scale, Lⱼₖ=1+min(j,k).

**C.** Use the common divisor, Lⱼₖ=gcd(1+j,1+k).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use scale separation, Lⱼₖ=1+|j−k|.

Write W=2^(j+k)dⱼₖ. For rectangle mass m the term is at most m²/(m+W)≤m/(1+W), so each pair costs at most 1/(1+W). Equality holds for the unit square indicator at every j,k≥1. For separation, sum on j≤k. Splitting at k/2 shows ∑\_{j=0}^k [(1+j)(1+k−j)]^(−3/4)=O((1+k)^(−1/2)). The outer sum then has exponent −5/4. For both rivals fix j=1 and send k to infinity. L is bounded by two and the unit square forces a divergent sum of order ∑ k^(−3/4).

**原文明示障碍**　Without a positive offset a unit square gives a nondecaying contribution at each pair of large scales. The proof controls the mixed difference with a positive floor.

**本题改编**　Replace the continuous averages by dyadic quadrant contrasts. Let the denominator floor decrease with area, and compare three policies for retaining scale information.

[Maximal operators over convex bases in the plane](https://arxiv.org/pdf/2612.28006v1#page=26) · Alexey Solyanik

arXiv `2612.28006v1` · PDF pp. 26, 24, 23 · After inequality (3.6), large rectangles and the positive denominator offset · `ps_paper06_dyadic_floor`

</details>

## Q24

**概率**

An infection hierarchy is a finite rooted tree with two children per internal vertex. A leaf has positive integer dimensions with a side of length one. At each merge, in each coordinate independently, the parent length is the sum of the child lengths minus an integer overlap in [0,min(child lengths)) plus a nonnegative integer growth margin. Both parent dimensions must be at least two.

**已知进度**　Keep the root dimensions, number of leaves, sum of all leaf perimeters and total overlap in both directions combined. Write Γ for the sum of leaf widths and A,B for total horizontal and vertical overlaps. Each unit of horizontal growth costs two and each unit of vertical growth costs three. We want the total growth cost before estimating any probabilities.

**下一步**　Which extra statistic lets us recover the exact cost for every hierarchy?

**A.** Retain Γ+A in the summary.

**B.** Retain Γ+B in the summary.

**C.** Retain A−B in the summary.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Retain Γ+B in the summary.

Write (a,b) for the root and Δ for the sum of leaf heights. Telescoping gives total margins X=a+A−Γ and Y=b+B−Δ. Their sum is known, and Γ+B determines X=a+(A+B)−(Γ+B). For failures use two 6 by 6 children of a 15 by 18 root, each child initially merging leaves (1,3),(3,1) with zero overlaps. A variant replaces the first pair by (1,2),(4,1), changing Γ from 8 to 9 while preserving the sum of leaf perimeters. Choose all margins to realize the stated dimensions, which needs only nonnegative growth. For Γ+A use root overlaps (1,0) initially and (0,1) in the variant. For A−B use (1,0) in both. In either comparison X changes while X+Y stays fixed, so 2X+3Y changes.

**证明节点改编**　The cost of a rectangle hierarchy uses leaf dimensions, overlaps and growth. The proof keeps the two coordinates separately in the type.

**本题改编**　Seek the smallest extra scalar among three proposed summaries for retaining an anisotropic margin charge. Use an explicit pair of finite hierarchies for each information loss.

[Locality for modified two-neighbour bootstrap percolation](https://arxiv.org/pdf/2612.27602v1#page=18) · Ivailo Hartarsky, Christian Maura, Augusto Teixeira

arXiv `2612.27602v1` · PDF pp. 18, 19, 20, 17 · §3.3.2, Definitions 3.14–3.16 and Lemma 3.18 · `ps_paper06_hierarchy_summary`

</details>

[Q25–Q96 三条件题册](paper_strategy_switches.md)

## 末批四题 · 四个独立证明节点

## Q97

**群论**

To obtain a faithful action by a virtual-endomorphism construction on G=ℤ², we need a family of maps H→G with no nonzero subgroup K⊆H carried into itself by every map. Here H=12ℤ². The construction also requires injectivity and equality of the domain and image indices in G.

**已知进度**　One map is fixed, P=[[2,4],[−3/4,−2]]. The second has the form Q=[[a,b],[c,−a]]. Each proposed matrix, like P, squares to I and sends H into G with the required index. Each map separately preserves some nonzero subgroup inside H. Products may be formed on the rational vector space, even though the maps on H need not take values in H.

**下一步**　Which second map rules out a common nonzero invariant subgroup inside H?

**A.** Use (a,b,c)=(7/3,4/3,−10/3).

**B.** Use (a,b,c)=(13/3,10/3,−16/3).

**C.** Use (a,b,c)=(11/3,8/3,−14/3).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use (a,b,c)=(13/3,10/3,−16/3).

Put T=PQ. Its determinant is 1 and the three traces 4a+4c−3b/4 are −5, −13/2, −6. On an invariant subgroup both involutions act bijectively. Rank two would force integral trace in a lattice basis. In rank one the product acts by ±1, hence has trace ±2. This excludes both ranks for the middle map. For either integral trace, the lattice L=G+TG is stable under T and its inverse by Cayley–Hamilton. Then L+PL is stable under P and T since PTP=T⁻¹, hence under Q. Scaling by a common denominator times 12 puts it inside H.

**证明节点改编**　The construction uses injective virtual endomorphisms with equal domain and image indices. Faithfulness is obtained from simplicity of the whole family.

**本题改编**　Replace the general group by a rank-two lattice and choose between explicit rational involutions on a common domain. Only the simplicity test is requested.

[Exact factorizations of groups](https://arxiv.org/pdf/2612.25561v1#page=3) · Dessislava H. Kochloukova

arXiv `2612.25561v1` · PDF pp. 3, 4 · Definition of a simple family and Proposition 0.4 · `ps_paper12_lattice`

</details>

## Q98

**表示论**

A principal-minor search has reduced the sign problem to an invertible real matrix N commuting with the specified S₃ action by coordinate permutations on 106 indices. These are 15 free S₃-orbits, five natural three-point orbits and one fixed point. We want a smaller space W on which the sign of det(N restricted to W) certifies the sign of det N for every such N, with no positivity or symmetry assumption on N.

**已知进度**　Let R act by a three-cycle and S by a transposition, with SRS=R⁻¹. We can cheaply build W as the kernel of (I−R)[aI+bR+(cI+dR)S]. All these kernels are N-invariant. On the real standard plane we may identify R with multiplication by exp(2πi/3) and S with complex conjugation.

**下一步**　Which compression can we use without any further determinant-sign check?

**A.** Take (a,b,c,d)=(16,3,17,8).

**B.** Take (a,b,c,d)=(17,3,18,7).

**C.** Take (a,b,c,d)=(19,4,20,8).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Take (a,b,c,d)=(19,4,20,8).

All copies of the trivial and sign representations survive. On a standard plane I−R is invertible and the bracket is z↦αz+βz̄ with determinant |α|²−|β|². The two squared norms are (217,217), (247,247), (301,304). Only the last choice removes the entire standard part. On that part N acts by a real multiplicity matrix tensored with I₂, contributing a positive square. The first two choices keep a line in each standard copy. Acting by −I on just one standard copy and by I elsewhere then gives positive full determinant and negative restricted determinant.

**证明节点改编**　Positive column scaling transfers the sign of a Bernstein principal minor to an integer determinant. The index set is a union of complete coordinate-permutation orbits.

**本题改编**　Keep the real permutation representation on the 106 indices. Ask for a universal sign certificate under equivariant changes to the matrix. The three compression operators are new.

[The bivariate Bernstein collocation matrix of degree $24$ is not a P-matrix](https://arxiv.org/pdf/2612.17718v1#page=2) · Jan Grošelj

arXiv `2612.17718v1` · PDF pp. 2 · Section 2, equation (1), permutation orbits in (2) and Theorem 2.1 · `ps_paper12_orbit`

</details>

## Q99

**谱图论**

A tensor product of two connected bipartite graphs with positive degrees has two connected components. Let D and L be its degree matrix and Laplacian before edits. We add distinct labelled edges e=(u,v), f=(s,t) of weights x,y from the first component to the second, so u,s are in the first. Parallel edges are allowed. Let τ be the weighted spanning-tree polynomial. We need [xy]τ divided by [x]τ, where brackets extract exact monomials.

**已知进度**　Set M=D⁻¹ᐟ² L D⁻¹ᐟ² and let J be the inverse of M on its range, zero on its kernel. For a vector h use E(h)=hᵀJh. With oriented incidence vectors bₑ=δᵤ−δᵥ and b\_f=δₛ−δₜ, put a=D⁻¹ᐟ²bₑ and b=D⁻¹ᐟ²b\_f. Their projections onto ker M agree. We have already computed J, and adding either edge alone has the same linear coefficient.

**下一步**　Which reduction gives the required ratio for all such graphs and endpoint choices?

**A.** Evaluate E(a)+E(b)−2aᵀJb.

**B.** Evaluate E(a)+E(b)+2aᵀJb.

**C.** Evaluate E(a)+E(b)−2√(E(a)E(b)).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Evaluate E(a)+E(b)−2aᵀJb.

Contract e in trees using e. The coefficient ratio is the effective resistance between the endpoints of f after contraction with f absent, by the tree/forest identity. The components are joined at a single vertex, so the resistances u to s and v to t add. Their combined demand bₑ−b\_f has zero sum in each component. Solving the normalized equations yields E(a−b), giving the first expression. For K₂ tensor K₂, label its two disjoint unit edges us and vt. Then a=−b modulo ker M and E(a)=E(b)=1/2. The correct ratio is 2, while both alternatives give 0.

**原文明示障碍**　The normalized congruence gives a cofactor formula with one null direction. For a tensor product of two connected bipartite graphs a second zero appears and the tree count vanishes.

**本题改编**　Resolve the two-component case with two new labelled bridges. Compare mixed coefficients under three normalizations. This weighted extension is not claimed in the paper.

[A Unified Spectral Approach to Spanning Trees of Tensor, Cartesian, and Strong Graph Products](https://arxiv.org/pdf/2612.25510v1#page=5) · M. A. Morsy

arXiv `2612.25510v1` · PDF pp. 5, 7, 1 · Equation (4.1), Lemma 4.1 and the bipartite exception for the tensor product · `ps_paper12_bridges`

</details>

## Q100

**数值分析**

An initialization for a vector transport scheme has a free stencil P(z)=Σⱼ₌₀⁵ aⱼzʲ with real coefficients. Matching the physical amplitude at z=1 and suppressing a parasitic amplitude at z=−1 both matter. The local projector expansions have already reduced the order conditions to two Taylor matches.

**已知进度**　A particular matching stencil has coefficients (2,1,5,4,1,3)/16 in increasing powers. The admissible P must agree with this stencil through derivative order two at 1 and through derivative order one at −1. An implementation choice fixes taps a₁ and a₄ now. The remaining four taps may be chosen freely afterwards. Each offered pair can be completed at either contact considered alone.

**下一步**　Which commitment still permits one common completion meeting both contact conditions?

**A.** Commit to (16a₁,16a₄)=(2,−3).

**B.** Commit to (16a₁,16a₄)=(3,−1).

**C.** Commit to (16a₁,16a₄)=(5,−2).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Commit to (16a₁,16a₄)=(3,−1).

After scaling by 16, subtract the given particular stencil. The difference must be divisible by (z−1)³(z+1)², whose coefficients in ascending order are (−1,1,2,−2,−1,1). The degree cap allows only a scalar multiple. Thus the two committed numerators must sum to 2, and conversely a sum of 2 suffices. Only the middle pair qualifies, with multiplier 2. Each contact alone leaves enough freedom because the constant, quadratic and cubic monomials have independent jets through order two at 1 and the first two of them already have independent jets through order one at −1.

**证明节点改编**　Local Fourier projectors determine leading amplitudes, and initialization must be compatible with the physical mode. A bound on eigenvalues alone does not specify the amplitudes.

**本题改编**　Use two synthetic scalar contact conditions and a finite stencil. All required Taylor data are supplied. We ask only about completing the starter, without claiming stability of a new scheme.

[A Lax convergence theorem and $\ell^p$ stability for linear explicit vectorial schemes](https://arxiv.org/pdf/2612.26976v1#page=12) · Thomas Bellotti

arXiv `2612.26976v1` · PDF pp. 12, 1 · Projector expansion (38) and the initialization discussion in the abstract · `ps_paper12_starter`

</details>
