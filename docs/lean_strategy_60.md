# Lean 证明策略选择题 · 60 题

每题从一段证明进度出发，在三条策略中选出能满足局部目标的一条。题面和选项保留英文原文，顺序与[冻结题库](../outputs/lean_strategy/challenge60/questions.jsonl)一致。作答后可以展开解析。模型盲测请按[实验说明](lean_strategy.md)单独生成匿名包。

题目改编自 Goedel 和 Leanstral 轨迹。[数据来源、署名与许可](lean_strategy.md#来源和回放)

**不等式**　[Q01](#q01) · [Q02](#q02) · [Q03](#q03) · [Q05](#q05) · [Q06](#q06) · [Q07](#q07) · [Q08](#q08) · [Q09](#q09) · [Q11](#q11) · [Q12](#q12) · [Q16](#q16) · [Q17](#q17) · [Q18](#q18) · [Q19](#q19) · [Q22](#q22) · [Q23](#q23) · [Q24](#q24) · [Q26](#q26) · [Q29](#q29) · [Q30](#q30) · [Q35](#q35) · [Q36](#q36) · [Q40](#q40) · [Q41](#q41) · [Q43](#q43) · [Q47](#q47) · [Q48](#q48) · [Q50](#q50)

**组合**　[Q04](#q04) · [Q25](#q25) · [Q28](#q28) · [Q32](#q32) · [Q34](#q34) · [Q38](#q38) · [Q44](#q44) · [Q46](#q46) · [Q51](#q51) · [Q55](#q55)

**拓扑**　[Q10](#q10) · [Q58](#q58)

**分析**　[Q13](#q13) · [Q54](#q54)

**代数**　[Q14](#q14) · [Q27](#q27) · [Q31](#q31) · [Q37](#q37) · [Q39](#q39) · [Q52](#q52) · [Q59](#q59) · [Q60](#q60)

**数论**　[Q15](#q15) · [Q21](#q21) · [Q33](#q33) · [Q42](#q42) · [Q45](#q45) · [Q49](#q49)

**交换代数**　[Q20](#q20) · [Q57](#q57)

**线性代数**　[Q53](#q53)

**群论**　[Q56](#q56)

## Q01

**不等式**

For positive a,b,c prove ∑cyc [8/((b+c)²+4abc)+a²]≥∑cyc 8/(a+3).

**已知进度**　All denominators are positive. Clearing the full product at once gives a polynomial, but the two families of denominators can also be treated separately.

**下一步**　Use 8/(a+3)≤2−(a−1)/2+(a−1)²/6 on the right. On the left use Cauchy with cyclic weights wₐ for Dₐ=(b+c)²+4abc. Among sums of two quadratic monomials that give equality at a=b=c=1, which of the following rules ensures the two bounds meet, i.e. 48(∑wₐ)²≥(48−5∑a−5∑a²)∑Dₐwₐ²?

**A.** Use wₐ=a²+b².

**B.** Use wₐ=b²+ac.

**C.** Use wₐ=b²+c².

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use wₐ=a²+b².

The exact quadratic remainder in the reciprocal is (a−1)²/[2(a+3)], and ∑8/Dₐ≥8(∑wₐ)²/∑Dₐwₐ². Homogenize the test with h so its gap is F=48h⁵(∑wₐ)²−(48h²−5h∑a−5∑a²)∑[h(b+c)²+4abc]wₐ². For a²+b² take the list (i+j+k+l,j+k+l,k+l,l) with nonnegative gaps. Use its first, second, third or fourth entry as h, respectively, and the three others in order as a,b,c or b,a,c. These charts suffice by cyclic symmetry. Multiply F in the four cases by (i+j+k) to the powers 0,6,5,0 respectively. The expansions in either order have 196,695,581,205 nonzero coefficients and least coefficients 154,5,5,5. When i+j+k=0 the gap vanishes directly. Use h=1 for the target. For b²+c² one gets F=−220059440 at (a,b,c,h)=(8,3,3,5). For b²+ac one gets F=−307664640 at (9,1,1,5). Divide the coordinates by h to recover the triples.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1092` · `lc_r13_g1092_reciprocal_cost`

</details>

## Q02

**不等式**

For x,y,z&gt;0 prove ∑cyc (y+z)/√(2x) ≥ 2(x²+y²+z²+xy+yz+zx)/√[(x+y)(y+z)(z+x)].

**已知进度**　Introduce the three pair sums. Label them a=y+z, b=z+x, c=x+y, so 2x=b+c−a and likewise cyclically. The right side is (a²+b²+c²)/√(abc).

**下一步**　Apply Cauchy twice to bound the square of the left side from below by (∑cyc aUₓ)⁴/[2(∑cyc aUₓ²)(∑cyc axUₓ²)]. Which cyclic quadratic weight makes this bound sufficient to prove the inequality?

**A.** Use Uₓ=x(y+z)+2(y²+z²)+2yz.

**B.** Use Uₓ=2x(y+z)+(y²+z²)+2yz.

**C.** Use Uₓ=2x(y+z)+2(y²+z²)+yz.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use Uₓ=2x(y+z)+2(y²+z²)+yz.

First (∑cyc aUₓ)²≤(∑cyc a/√(2x))(∑cyc aUₓ²√(2x)). Squaring and applying Cauchy to the last sum gives the stated bound. Set F=abc(∑cyc aUₓ)⁴−2(a²+b²+c²)²(∑cyc aUₓ²)(∑cyc axUₓ²). For Uₓ=2x(y+z)+2(y²+z²)+yz, expand at (x,y,z)=(i+j+k,j+k,k), i,j,k≥0. Symmetry covers all orders. There are 123 nonzero coefficients, the least being 64. At (x,y,z)=(1,1,2), F=−7484800 with the single x(y+z) term and −13706496 with the single y²+z² term.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 457` · `lc_r17_t457_pair_sum_moments`

</details>

## Q03

**不等式**

Let a,b,c≥0 have sum 3. Prove ∑cyc ab/(3+bc)≤3/4.

**已知进度**　With ab,bc,ca as the three numerator products, their cyclic successors occur in the denominators. Write p=a+b+c, q=ab+bc+ca and r=abc.

**下一步**　Homogenize by replacing 3 in each denominator by p²/3. Expanding once gives the sum 3q/p²−(9r/p²)∑cyc b/(p²+3bc). For r&gt;0, use Cauchy to bound the latter sum below by M²/N, where M=∑cyc bU and N=∑cyc b(p²+3bc)U². Which cyclic weighting still proves the required upper bound?

**A.** Use U=2ab+bc, emphasizing the numerator product.

**B.** Use U=2ca+ab, emphasizing the remaining product.

**C.** Use U=2bc+ca, emphasizing the denominator product.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use U=2ab+bc, emphasizing the numerator product.

The sufficient test is F=12rM²−(4q−p²)N≥0. If r=0 then 4q≤p² gives the claim directly. For U=2ab+bc substitute (a,b,c)=(i+2j+k,j+k,k), (2i+j+k,i+j+k,k), (j+k,i+j+k,k) with i,j,k≥0. After cycling a minimum into c these cover a−b≥b−c, 0≤a−b≤b−c and b≥a, respectively. Expanding F gives 49, 50 and 47 nonzero coefficients with respective minima 1, 15 and 4. For U=2bc+ca at (1,2,2) one gets F=−4512. For U=2ca+ab at (1,6,6) one gets F=−949500. Rescale these triples to sum 3 by homogeneity.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3593` · `lc_r21_g3593_reciprocal_deficit`

</details>

## Q04

**组合**

Find the minimum and maximum sum of absolute neighboring differences in a cyclic permutation of 1,…,N for N≥2 (count the closing step).

**已知进度**　The minimum follows by considering the two arcs between 1 and N. For the maximum, a difference can be counted once for each threshold between consecutive integers that it crosses. At threshold j there are at most 2 min(j,N−j) crossings, giving a total bound ⌊N²/2⌋.

**下一步**　From any starting cycle repeatedly take a strictly improving move, stopping when none is available. Which move set guarantees attainment of the upper bound?

**A.** Exchange any two entries while keeping every other entry in place.

**B.** Reverse any contiguous cyclic block containing an even number of entries.

**C.** Reverse a cyclic block when the two boundary steps, read in cyclic order before the move, are both rising or both falling.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Reverse any contiguous cyclic block containing an even number of entries.

An unsaturated threshold has an edge wholly below and one wholly above the cut. Reversing the block between these edges replaces both by crossing edges and gains twice the gap between the two disjoint intervals of values. For odd N one of the two complementary blocks is even. For even N use the middle threshold. If it is saturated, alternation saturates all thresholds. Otherwise take a low-low edge and the alternating perfect matching of cycle edges containing it. Since there are equally many lows and highs, the matching also contains a high-high edge. The two edge positions have equal parity, giving an even block. For arbitrary exchanges consider (1,4,6,2,5,7,3,8), of value 30. Values are even since the signed steps sum to zero, so improvement would require 32 and hence alternation. Each positional parity contains two lows, which one exchange cannot fix. For the direction test take (1,4,6,2,7,3,8,5), also of value 30. Alternation would require cutting the only low-low and high-high edges, namely 1→4 and 8→5. Their directions disagree.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3779` · `lc_r10_g3779_cyclic_reversal_search`

</details>

## Q05

**不等式**

For a,b,c≥0 of sum 2 prove ∑cyc bc/(3a²+4)^(1/4) ≤ 2·3^(1/4)/3.

**已知进度**　Hölder with exponents 4 and 4/3 can move the fourth roots out of the sum. At the equal triple the target is tight.

**下一步**　Normalize (x,y,z)=3(a,b,c)/2. The target is ∑yz(4/(x²+3))^(1/4)≤3. Split each term using (yzWₓ)^(3/4) as one factor. Which cyclic allocation gives (∑yzWₓ)³ ∑4yz/[(x²+3)Wₓ³]≤81 in the resulting Hölder estimate?

**A.** In the term indexed by x use Wₓ=x+4y+z.

**B.** In the term indexed by x use Wₓ=4x+2y+z.

**C.** In the term indexed by x use Wₓ=3x+y+z.

<details>
<summary>查看优选、证明和反例</summary>

**A**　In the term indexed by x use Wₓ=x+4y+z.

Write H=x+y+z, Dₓ=(3x²+H²)Wₓ³ and B=∑yzWₓ. The fourth-power test after homogenizing is H⁶∏Dₓ−108B³∑yz D\_yD\_z≥0. For x+4y+z put z=r, (x,y)=(r+s+t,r+s) and repeat with x,y exchanged. Both expansions have 250 nonzero coefficients, all positive (least 256). This covers all triples after cyclic rotation. At (x,y,z)=(3/5,6/5,6/5) the ratio 108B³∑(yz/Dₓ)/H⁶ exceeds 1.023 for 3x+y+z and 1.001 for 4x+2y+z. The failure concerns the estimate, not Hölder itself.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 459` · `lc_r04_g459_holder-split`

</details>

## Q06

**不等式**

Let f(t)=t²/(1+t²)². Prove that f(a)+f(b)+f(c)+f(d)≤16/25 for positive arguments summing to 2.

**已知进度**　The equal point is sharp. The tangent at 1/2 has slope 48/125 and lies below f near zero, so a termwise bound by that tangent would not suffice.

**下一步**　Maximize on the closed simplex. For any two unequal positive coordinates x,y put s=x+y. Use a test to decide between replacing them by (s/2,s/2) when it passes and by (s,0) otherwise. Which test guarantees a strict gain for every such pair?

**A.** Average if s²+xy/2≥3/4.

**B.** Average if s²+xy≥4/5.

**C.** Average if s²+3xy/2≥5/7.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Average if s²+xy≥4/5.

Let t=s²≤4 and r=xy/t∈(0,1/4). Set A=(1−2r)(1+r²t²)+4r²t and B=[1+(1−2r)t+r²t²]². The old sum is tA/B. The averaging and concentration gains have the respective signs of U=[8B−A(4+t)²]/(1−4r) and V=[B−A(1+t)²]/r. Expand U=−(2r³+r²)t⁴+4r²t³+(7−8r²−2r)t²+(16r+8)t−8. It increases in t since 4(2r³+r²)t²≤6 and the quadratic coefficient is at least 6. In V the constant is 2 and the coefficients from t through t⁴ are −4r,2r²−3r−2,−4r,r³+2r²−r, all negative. At t=4/[5(1+r)] set z=4r/(1−4r). Multiplying U and V by 625(5z+4)⁴ gives coefficients in ascending order 8·(57600,268800,470848,366480,106807) and 2·(57600,187648,204000,74768,841). Hence the rule using xy works. At a maximum the positive coordinates must all be equal. With one through four such coordinates the totals are 4/25,1/2,108/169,16/25. At (5/11,3/11) the test with 3xy/2 prescribes averaging but 2f(4/11)&lt;f(5/11)+f(3/11). At (6/11,3/11) the test with xy/2 prescribes concentration but f(9/11)&lt;f(6/11)+f(3/11).

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2545` · `lc_r13_g2545_pair_concentration`

</details>

## Q07

**不等式**

For real a,b,c show (a²+b²−c²)(b²+c²−a²)(c²+a²−b²) ≤ [(a+b−c)(b+c−a)(c+a−b)]².

**已知进度**　Consider the three factors a+b−c, b+c−a and c+a−b on the right. In the nontrivial case the three squared lengths on the left satisfy the strict triangle inequalities.

**下一步**　Take a≥b≥c&gt;0 with a²&lt;b²+c² after passing to absolute values. Write G for the right side minus the left side. Two equal entries give G(t,t,s)=2s⁴(t−s)². Which pair can always be replaced by its arithmetic mean in both positions without increasing G?

**A.** Average the two extremes, holding b fixed.

**B.** Average the two largest entries, holding c fixed.

**C.** Average the two smallest entries, holding a fixed.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Average the two largest entries, holding c fixed.

At most one left factor can be negative. A positive product forces all three positive, so the absolute lengths form a triangle. Flipping one sign replaces one absolute triangle factor by the perimeter and preserves the other two up to permutation. Thus absolute values suffice. For a pair x,y and remaining entry z form F=64G(x,y,z)−G(x+y,x+y,2z). Homogeneity makes F≥0 the required comparison. For (x,y,z)=(a,b,c), substituting (a,b,c)=(i+j+k,j+k,k) gives 15 nonzero coefficients, all at least 96. The displayed isosceles formula finishes the proof. For the pair b,c at (a,b,c)=(6,5,4) one gets F=−56448. For the pair c,a at (12,11,5) one gets F=−1243424. Both triples satisfy a²&lt;b²+c².

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2922` · `lc_r21_g2922_isosceles_gap`

</details>

## Q08

**不等式**

For nonzero real a,b,c with a⁴+b⁴+c⁴=3 prove ∑cyc (4a−3b)²/[b²(5−2c²)]≥1.

**已知进度**　The denominators are positive since c²≤√3, and likewise for a,b. Cauchy can combine the three fractions, but the linear numerators need not have the same sign.

**下一步**　Pass to absolute values, writing x=|a|, y=|b|, z=|c|. This can only decrease the left side. Pair (4x−3y)/(y√(5−2z²)) with y√(5−2z²)Lₓ and rotate. Which choice guarantees (∑cyc (4x−3y)Lₓ)²≥∑cyc y²(5−2z²)Lₓ²?

**A.** Use Lₓ=z(4x+2y+z).

**B.** Use Lₓ=z(3x+y+2z).

**C.** Use Lₓ=z(2x+y+3z).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Lₓ=z(3x+y+2z).

Take arbitrary positive x,y,z before normalizing by the factor (3/K)^(1/4), where K=∑x⁴. Put T=∑x², A=[∑(4x−3y)Lₓ]²−5∑y²Lₓ² and B=2∑y²z²Lₓ². The requested gap after removing the sixth power of the scale is A+B√(3/K). By AM–GM, √(3/K)≥6T/(T²+3K). For 3x+y+2z expand (T²+3K)A+6TB at (x,y,z)=(i+j+k,j+k,k) and (j+k,i+j+k,k) with i,j,k≥0. Both expansions have 60 nonzero coefficients, with minima 80 and 112. Cyclic shifts cover all orders. For 4x+2y+z at (7,2,1) the triple (A,B,K) is (−73704,2023690,2418). For 2x+y+3z at (7,1,3) it is (−1022704,29333768,2483). Each has A&lt;0 and A²K&gt;3B², so the actual projected inequality fails after normalization.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3884` · `lc_r19_g3884_signed_projection`

</details>

## Q09

**不等式**

For a,b,c&gt;0 prove that ∑cyc (a+b²+c³)/(ab+c²)≥9/2.

**已知进度**　Put Dₐ=ab+c², D\_b=bc+a² and D\_c=ca+b². Separate the three degrees in the numerator. Each variable occurs once to each power, and the three denominators agree at (1,1,1).

**下一步**　Pair a/Dₐ with a³/D\_b to get 2a²/√(DₐD\_b) as a lower bound. Replace the geometric mean by (DₐU/V+D\_bV/U)/2, with V=U(b,c,a), and keep b²/Dₐ unchanged. Which cyclic choice leaves a lower bound of at least 9/2 for the full sum?

**A.** Use U=3a+b, tilting toward the linear term.

**B.** Use U=a+3b, tilting toward the quadratic term.

**C.** Use U=a+3c, tilting toward the cubic term.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use U=3a+b, tilting toward the linear term.

Both estimates follow from AM–GM. Put Hₐ=DₐU²+D\_bV², Pₐ=4a²UVDₐ+b²Hₐ and Qₐ=HₐDₐ, so the bound is ∑cyc Pₐ/Qₐ. Form F=2∑cyc PₐQ\_bQ\_c−9QₐQ\_bQ\_c. For U=3a+b use (a,b,c)=(i+j+k,j+k,k) and (j+k,i+j+k,k), covering cyclic orders for i,j,k≥0. Expanding F gives 176 and 174 nonzero coefficients with minima 162 and 18. For U=a+3c at (1,3,2) one gets F=−55555988222. For U=a+3b at (6,1,6) one gets F=−24181640760614400.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3158` · `lc_r21_g3158_paired_denominator_means`

</details>

## Q10

**拓扑**

Show that a distance-preserving map f from a compact metric space X to itself is bijective.

**已知进度**　Injectivity follows from the distance identity. The image is compact and closed, so it suffices to establish density.

**下一步**　For infinite X and N≥2, maximize a dispersion score over sets of N distinct points, whenever a maximum exists. Their images have the same score. Which choice guarantees that the covering radius of every maximizing configuration tends to zero as N tends to infinity? Write rᵢ for the nearest-neighbor distance of point i.

**A.** Maximize the geometric mean of all pairwise distances.

**B.** Maximize the arithmetic mean of the rᵢ.

**C.** Maximize the geometric mean of the rᵢ.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Maximize the geometric mean of the rᵢ.

The product of the rᵢ attains a positive maximum by compactness, allowing coincidences with score zero. The smallest rᵢ tends to zero uniformly over configurations by finite packing. If a point is at distance at least ε&gt;0 from every selected point, replace one endpoint of a closest pair by it. The replaced factor increases from min rᵢ to at least ε. Only old factors above ε can decrease, and then to at least ε. Such points are ε-separated, hence bounded in number independently of N, and their factors were at most diam X. Thus the product increases for large N. Taking images gives arbitrarily fine nets in f(X). Finite X is immediate. For the arithmetic mean take three leaves and a copy of [0,1/4], with all distances between different pieces equal to 2, and adjoin a center at distance 1 from everything. For N≥5 choosing the leaves and N−3 interval points gives sum at least 6. Configurations including the center have sum at most 5 if only one interval point occurs, and otherwise at most 4+1/2 since interval nearest distances sum to at most twice its length. For existence of maxima, among q≥2 interval points the sharp bound is (1+1/(q−1))/4, attained by equal spacing with endpoints. Charge nearest distances toward a smallest gap, so it alone is counted twice. For q=0 or 1 the scores only depend on the occupied pieces. For the all-pairs product take the unit circle together with its center in the Euclidean plane. Fix all but the center. The product of its distances to the others is the modulus of a nonconstant polynomial, with a larger value somewhere on the circle by the maximum modulus principle. Thus every maximizer omits the isolated center.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_28_6` · `lc_r18_r160_packing_objective`

</details>

## Q11

**不等式**

For any n≥1 positive real numbers xᵢ prove that signs aᵢ∈{−1,1} can be chosen with ∑aᵢxᵢ²≥(∑aᵢxᵢ)².

**已知进度**　For independent fair signs the expected difference between the two sides is −∑xᵢ². A way to introduce dependence is to work with pairs.

**下一步**　In the even case take a perfect matching of minimum total cost, and within each pair u≤v assign the plus sign to v and the minus sign to u. Which choice guarantees the desired inequality for every minimizing matching?

**A.** Charge (v−u)/u per pair.

**B.** Charge (v−u)/v per pair.

**C.** Charge (v−u)/(v+u) per pair.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Charge (v−u)/u per pair.

For cost v/u−1, any two intervals with overlapping interiors can be improved. With endpoints a≤b&lt;c≤d the separated pairing costs less than the crossing pairing by (c−b)/a+d(1/b−1/c)&gt;0, and the nested pairing costs at least the crossing cost since (d−c)(1/a−1/b)≥0. Thus the intervals have disjoint interiors. A zero-length interval inside another is immaterial. The signed linear sum is the length L of their union and the signed quadratic sum is the integral of 2t over that union, at least its integral from 0 to L. For the cost normalized by v use (1,5,7,12). The separated, crossing and nested costs are 73/60,121/84,101/84 respectively. The nested signs give 167&lt;169. For normalization by v+u use (1,6,8,15). The costs in that order are 164/161,76/63,57/56 and the nested signs give 252&lt;256.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 1723` · `lc_r20_t1723_relative_pair_cost`

</details>

## Q12

**不等式**

For a triangle of sides a,b,c and semiperimeter p prove ∑cyc a²√[(p−b)(p−c)/(bc)] ≥ 2√[3p(p−a)(p−b)(p−c)].

**已知进度**　The positive variables x=p−a, y=p−b, z=p−c give a=y+z, b=z+x, c=x+y and p=x+y+z. The first summand becomes (y+z)²√[yz/((x+z)(x+y))].

**下一步**　Multiply through by √[abc/(xyz)] so the left side becomes ∑cyc a²√(a/x). Take Lₓ=x+2y and use AM–GM to replace √(a/x) by 2√2 aLₓMₓ/(aLₓ²+2xMₓ²). Which cyclic choice of Mₓ makes the resulting sum at least 2√(3pabc) for every triangle?

**A.** Use Mₓ=x+2z.

**B.** Use Mₓ=y+2z.

**C.** Use Mₓ=2x+z.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Mₓ=y+2z.

Write Dₓ=aLₓ²+2xMₓ². AM–GM gives Dₓ≥2√(2ax)LₓMₓ for each choice. After summing the lower bounds and squaring, the test is F=2(∑cyc a³LₓMₓDᵧD\_z)²−3pabc(DₓDᵧD\_z)²≥0. For Mₓ=y+2z, expansion in (x,y,z)=(i+j+k,j+k,k) and (j+k,i+j+k,k) gives 263 nonzero coefficients in each case, with respective minima 1152 and 512. These two orders and cyclic shifts cover all positive triples. For 2x+z at (x,y,z)=(1,3,2), F=−65575446980547168. For x+2z at (1,5,2), F=−3155429244139020288.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 434` · `lc_r17_t434_triangle_root_ratio`

</details>

## Q13

**分析**

Suppose f:ℝ→ℝ satisfies |f(u)−f(v)|≤|u−v|² for every u,v. Show f is constant.

**已知进度**　Between x&lt;y insert intermediate points and use the triangle inequality. A partition with interval lengths hᵢ gives the upper bound ∑hᵢ². It would suffice to make this tend to zero.

**下一步**　Starting with any partition into at least four intervals, score each interval of length h using the lengths l,r of its two neighbors, taking the order cyclically for scoring. Bisect one highest-scoring interval and recompute. Which score drives the bound to zero for every tie choice?

**A.** Use h min(l,r) to favor intervals with room on both sides.

**B.** Use h max(l,r) to favor intervals involved in a large adjacent product.

**C.** Use h |l−r| to favor intervals between different local scales.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use h min(l,r) to favor intervals with room on both sides.

For the minimum rule the winning score tends to zero. Indeed only finitely many nodes of the original binary subdivision trees have length above any positive threshold, and a bisected node never recurs. If the mesh fails to tend to zero, some interval of length H persists forever. Its shorter adjacent length m must tend to zero. Each adjacent length that tends to zero does so through successive bisections, and the outside neighbor of such an adjacent interval tends to zero too: after each bisection it is the other child or a piece of that child. Eventually a new decrease of m would have to bisect a neighbor of length h&lt;2m whose outside neighbor is shorter than H/2. Its score would be below Hm, impossible. Thus the mesh tends to zero, bounding the sum by mesh times y−x. For the maximum rule an interval can be left untouched forever: whenever it wins, the neighbor giving the product wins too. For the difference rule begin cyclically with lengths 4,1,1,1. The neighbors of the 4 stay equal or in ratio two. Indeed writing M for the larger length, its score is at least 3M, the 4 scores at most 2M, and in the unequal case the smaller neighbor scores at most 2M. Bisecting the larger or either equal neighbor preserves the ratio condition. Other bisections do not change those two lengths. Hence the 4 is never split.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_3_1` · `lc_r18_r65_local_mesh_refinement`

</details>

## Q14

**代数**

For positive a,b,c with ab+bc+ca≥3, prove ∑cyc a/√(a+b) ≥ 3/√2.

**已知进度**　With S=a+b+c, Cauchy gives (∑cyc a/√(a+b)) U ≥ S², where U=∑cyc a√(a+b).

**下一步**　To bound U from above, replace each √(a+b) by its tangent estimate ((a+b)/L+2L)/(2√2), using cyclic shifts of a linear form L. Which choice leaves an upper bound that is always at most √2 S²/3?

**A.** Use L=(7a+4b+c)/12 and rotate.

**B.** Use L=(5a+5b+2c)/12 and rotate.

**C.** Use L=(3a+6b+3c)/12 and rotate.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use L=(5a+5b+2c)/12 and rotate.

Write q=ab+bc+ca, so S≥3. Compare V=∑cyc a((a+b)/L+2L) to 4S²/3. For L=(a+b)/2 one gets V=2S+S²−q, leaving margin at least (S−3)²/3. For L=S/3 one gets V=3(S²−q)/S+2S²/3, leaving margin at least (S−3)²(2S+3)/(3S). Convexity in the positive denominator proves the bound for their midpoint (5a+5b+2c)/12. With weights (3,6,3), substituting (5/7,5/7,61/35) gives q=3 and V−4S²/3=24/4165&gt;0. With weights (7,4,1), substituting (1/3,1/3,13/3) gives q=3 and excess 11/60.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `algebra_abpbcpcageq3_sumaonsqrtapbgeq3onsqrt2` · `lc_r09_i80_cyclic_tangent_scales`

</details>

## Q15

**数论**

Positive integers a&gt;b&gt;c&gt;d satisfy ac+bd=(b+d+a−c)(b+d+c−a). Prove P=ab+cd is composite.

**已知进度**　Expanding the difference of squares and collecting terms gives N=a²−ac+c²=b²+bd+d². Thus (a,c) and (−d,b) have the same value of the quadratic form X²−XY+Y².

**下一步**　For an integral linear form L put U=L(a,c) and V=L(−d,b). Use the common quadratic form to make P divide N(U−V)(U+V). Which projection lets us finish by showing all three factors are nonzero and strictly smaller than P in magnitude under the given hypotheses?

**A.** Project by L(X,Y)=3X+2Y.

**B.** Project by L(X,Y)=2X+3Y.

**C.** Project by L(X,Y)=3X−2Y.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Project by L(X,Y)=3X+2Y.

Expand N(U²−V²) as Q(−d,b)U²−Q(a,c)V² for Q=X²−XY+Y². For vectors (x,y),(z,w), the cross differences of the monomials X²,XY,Y² are xz(xw−yz), (xw+yz)(xw−yz) and yw(xw−yz). Thus the expansion is divisible by the determinant P. At a=b+d the first norm falls short of the second by (b−c)(c−d)&gt;0, hence a=b+d+h with h≥1. Thus P−N=bh+d(c−d)&gt;0. Also (b−1)²/4≥(b−c)(c−d)=h(2b+2d−c+h)≥b+4, so b≥8. For 3X+2Y we have |V|=|2b−3d|&lt;2b&lt;U and U+|V|&lt;7a&lt;P. The product therefore rules out prime P. For 2X+3Y, (29,26,6,1) has equal norms 703 and U=V=76. For 3X−2Y, (11,9,6,1) has equal norms 91 and U=−V=21. Both tuples meet the strict ordering.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `imo_2001_p6` · `lc_r09_i126_equal_norm_projections`

</details>

## Q16

**不等式**

For x,y,z&gt;0 with √x+√y+√z=1 prove ∑cyc (x²+yz)/√[2x²(y+z)]≥1.

**已知进度**　Put a=√x, b=√y, c=√z and Rₐ=√(2(b²+c²)). The summand splits as a²/Rₐ+b²c²/(a²Rₐ). By homogeneity the target is p=a+b+c.

**下一步**　Apply Cauchy to the six squares with weights U,V in each cyclic pair. Write M=∑cyc(a²U+bcV) and Wₐ=a²(U²+V²), giving a lower bound M²/∑cyc WₐRₐ. Bound the denominator by √[(∑cyc Wₐ)(∑cyc WₐRₐ²)]. With V=a+2b+3c, which choice still reaches p?

**A.** Use U=2a+b+3c, exchanging a and b in the weights.

**B.** Use U=a+3b+2c, exchanging b and c in the weights.

**C.** Use U=a+2b+3c, matching the weights of both squares.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use U=a+3b+2c, exchanging b and c in the weights.

Use the vectors with pairs (a²,bc)/(a√Rₐ) and a(√Rₐ)(U,V), then use Cauchy on √Wₐ and (√Wₐ)Rₐ. Squaring the final comparison gives F=M⁴−2p²(∑cyc Wₐ)(∑cyc Wₐ(b²+c²))≥0. For U=a+3b+2c expand with (a,b,c)=(i+j+k,j+k,k) or (j+k,i+j+k,k), i,j,k≥0, which covers both orders up to cyclic rotation. Both polynomials have 88 nonzero coefficients with minimum 1. For U=a+2b+3c at (7,1,12), F=−19536855799664. For U=2a+b+3c at (1,14,10), F=−77856621810024. Divide each triple by its sum and square the coordinates to return to the original domain.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1622` · `lc_r21_g1622_two_stage_radical_projection`

</details>

## Q17

**不等式**

For a,b,c&gt;0 prove ∑cyc a/(b+c)+8abc/[(a+b)(b+c)(c+a)]≥1+∑cyc bc/(a²+bc).

**已知进度**　With D=(a+b)(b+c)(c+a)=∑cyc ab(a+b)+2abc, the left side minus one simplifies to (∑a³+9abc)/D. The three denominators on the right still differ.

**下一步**　Pass to complements a²/(a²+bc) and apply Cauchy to their sum. Take wₐ equal to a times a quadratic symmetric in b,c. Which of the following cyclic rules makes (∑awₐ)²/∑(a²+bc)wₐ²≥3−(∑a³+9abc)/D on the entire positive cone?

**A.** Use wₐ=a[a(b+c)+(b+c)²+bc].

**B.** Use wₐ=a[3a(b+c)+2(b+c)²+3bc].

**C.** Use wₐ=a[2a(b+c)+(b+c)²+4bc].

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use wₐ=a[2a(b+c)+(b+c)²+4bc].

The sum of the three complements is at least the proposed quotient by Cauchy, so the local goal suffices. Put F=D(∑awₐ)²+(∑a³+9abc−3D)∑(a²+bc)wₐ². For the weights with correction 4bc, F is symmetric. Substitute a=x+y+z,b=y+z,c=z for x,y,z≥0. Expanding the displayed products gives 63 nonzero coefficients of total degree eleven, with minimum 4. For the correction bc one gets F(11,10,10)=−288987600. With correction 3bc one gets F(6,5,5)=−2984100.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2589` · `lc_r13_g2589_projected_complements`

</details>

## Q18

**不等式**

Let a,b,c&gt;0 with abc=1. Prove ∑cyc √(2a/(b²+c²))≥9/(ab+bc+ca).

**已知进度**　Writing the summand as a√(2bc/(b²+c²)) shows that b²+c²≥2bc gives an upper bound. We need a lower bound.

**下一步**　For a lower estimate put Dₐ=2bcMₐ²+(b²+c²)Nₐ², so the summand is at least 4MₐNₐ/Dₐ. Fix Mₐ=2a+b. Which cyclic choice of Nₐ makes the three lower bounds add to at least 9/(ab+bc+ca)?

**A.** Use Nₐ=a+2b.

**B.** Use Nₐ=2a+c.

**C.** Use Nₐ=2b+c.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use Nₐ=a+2b.

AM–GM gives Dₐ≥2MₐNₐ√(2bc(b²+c²)), as required since abc=1. The new comparison is homogeneous, so work with arbitrary positive triples and rescale by (abc)^(−1/3) when necessary. After clearing denominators test F=4(ab+bc+ca)∑cyc MₐNₐD\_bD\_c−9DₐD\_bD\_c. For a+2b expand at (a,b,c)=(i+j+k,j+k,k) and (j+k,i+j+k,k) with i,j,k≥0. Each expansion has 82 nonzero coefficients, with respective minima 32 and 128. The charts cover all orders by cyclic permutation. For 2a+c at (2,1,2) one gets F=−51200, and for 2b+c at (2,1,1) one gets F=−600608.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 1505` · `lc_r19_t1505_radical_amgm_orientation`

</details>

## Q19

**不等式**

For positive a,b,c with min(ab,bc,ca)≥1 prove (a²+1)(b²+1)(c²+1)≤[1+((a+b+c)/3)²]³.

**已知进度**　With S=a+b+c, Q=ab+bc+ca and R=abc the left side is (R−S)²+(Q−1)². In particular Q≥3, but controlling the two squares independently can be wasteful.

**下一步**　Sort a≥b≥c. Which weighted average would suffice for the polynomial inequality? Assume only a≥b≥c&gt;0 and the selected weighted inequality, even if bc&lt;1.

**A.** Keep ab+2ac+5bc≥8.

**B.** Keep ab+3ac+5bc≥9.

**C.** Keep ab+6ac+2bc≥9.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Keep ab+3ac+5bc≥9.

Write H for the weighted sum and h for its weight total. On each ray compare [(S/3)²+t]³−∏(a²+t) for 0≤t≤H/h. It is concave since its cubic terms cancel and the quadratic coefficient is S²/3−∑a²≤0. Its value at zero is nonnegative by AM–GM. At H/h multiply by 729h³ to obtain F=(hS²+9H)³−729∏(ha²+H). With H=ab+3ac+5bc set (a,b,c)=(p+q+r,q+r,r) for nonnegative p,q,r. The product formula expands into 21 nonzero coefficients with minimum 729. Thus t=1 works whenever H≥h. With H=ab+2ac+5bc at (5,5,4) we get F=−30448. With H=ab+6ac+2bc at (23,22,18) we get F=−19085949. Scaling each input by √(h/H) gives a triple meeting its proposed bound at equality but violating the conclusion.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2302` · `lc_r11_g2302_single_pair_statistic`

</details>

## Q20

**交换代数**

Let f,g be nonzero polynomials over a commutative ring with identity, with fg=0. Prove that af=0 for some nonzero scalar a.

**已知进度**　The top convolution equation says the leading coefficient of g kills the leading coefficient of f. We need one nonzero scalar killing all coefficients of f.

**下一步**　Put P(X)=X²+X. Starting at h=g, use the coefficients u of f(P(X))−f(Q(X)) as possible multipliers. Whenever some uh is nonzero, replace h by any such uh. Which choice of Q guarantees that every run stops with the leading coefficient of h annihilating f?

**A.** Use Q(X)=X².

**B.** Use Q(X)=X²+3X+2.

**C.** Use Q(X)=2X²+2X+1.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use Q(X)=X².

Write f=∑fᵢXⁱ. Suppose some coefficient has no power killing g, and let i be the largest such index. Choose a product H of higher coefficients times g, allowing an empty product, with fᵢⁿH nonzero for all n≥0 and with as many factors as possible. This is finite since each higher coefficient has a power killing g. By maximality, for some large n every higher coefficient kills h₀=fᵢⁿH. Since f also kills h₀, its truncation through i kills h₀. Thus multiplication by fᵢ strictly lowers the degree of h₀ whenever the result is nonzero, by the top coefficient equation. The same applies repeatedly, a contradiction. So each coefficient has a power killing g. A sufficiently long product of them repeats some coefficient that many times, and the same vanishing holds for products of their linear combinations. This proves termination. For Q=X² at termination put L(T)=h(X)f(T) and use a fresh variable Y. Then L(Y²+Y)=L(Y²). A lowest nonconstant term of degree j would contribute to degree j on the left but not on the right. Hence L is constant, necessarily zero by T=X. For the other rules use R=𝔽ₚ[a,b]/(a²,b²), f=a+bU, g=a−bU. Their product vanishes but the leading coefficient of g does not kill a since ab≠0. For Q=P(X+1) take p=2 and U(T)=T. For Q=2P+1 take p=3 and U(T)=(T+1)². In each case U(P)=U(Q), so the run stops immediately.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `FATE-M_146` · `lc_r23_m145_annihilator_substitution_steps`

</details>

## Q21

**数论**

For an integer n&gt;0, prove that the least positive integer not expressible as a sum of exactly n terms of the form ±2ᵇ, with arbitrary nonnegative integer exponents and repetitions allowed, is 1+2(4ⁿ−1)/3.

**已知进度**　The proposed threshold has an expansion with n+1 terms, using exponents 0,1,3,…,2n−1. Signed expansions can be quite different from ordinary binary expansions. The quantity of interest is the minimum number of terms needed.

**下一步**　Develop a minimum-length algorithm for all positive inputs d. At each step write d=r+16q with −15≤r≤15 and q≥0. Pay c(r), the smallest number of nonzero digits representing r in positions 0 through 3 with digits in {−1,0,1}, then recurse on q until zero. Minimize c(r) plus a local score for q, breaking ties by smaller c(r), then smaller |r|. Writing qᵢ for bit i of q, starting at bit 0, which score supports an induction proving optimality?

**A.** Charge q₀ for an occupied position at the boundary of the block.

**B.** Charge |q₀−q₁|+|q₁−q₂|+|q₂−q₃| for the transitions between successive bits.

**C.** Charge q₀+q₁+q₂ for the occupied positions in the next three bits.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Charge q₀ for an occupied position at the boundary of the block.

Write W for the true minimum. Opposite equal powers cancel and like powers merge, so an optimum has at most one digit at each position. Thus W(d)=min(c(r)+W(q)), W(2t)=W(t), and W(2t+1)=1+min(W(t),W(t+1)). Adjacent W values differ by at most one by adding ±1. Consequently an odd quotient costs either the same as its even neighbor or one more. When there are two possible quotients, they are consecutive. Charging the low bit is therefore safe with ties favoring smaller c. For d=114 the choices (r,q)=(2,7),(−14,8) have c=1,3. Counting three bits favors the latter 3 to 4, but its actual total is 4 against 3. For d=38 the choices (6,2),(−10,3) both have c=2. Counting transitions favors the latter 3 to 4, but its actual total is 4 against 3. Here 14 requires three low digits because even 8+4 falls short.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 541` · `lc_r03_g541_signed_block_carry`

</details>

## Q22

**不等式**

Let a,b,c&gt;0 with a+b+c=3. Prove ∑cyc a/(b²+c)≥3/2.

**已知进度**　Using the Engel form of Cauchy on a²/[a(b²+c)] and its cyclic shifts gives the bound 9/∑cyc a(b²+c). The denominator contains both a cyclic cubic and a symmetric quadratic.

**下一步**　Write S=a+b+c and Dₐ=3b²+cS, so the homogeneous version has summands aS/Dₐ. Insert a cyclic linear form Lₐ into Cauchy to get S(∑cyc aLₐ)²/∑cyc aDₐLₐ². Which way of splitting the weight between b and c leaves this lower bound at least 3/2?

**A.** Use Lₐ=3a+3b+6c.

**B.** Use Lₐ=3a+b+8c.

**C.** Use Lₐ=3a+4b+5c.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use Lₐ=3a+3b+6c.

The weighted bound follows by applying Cauchy to √(a/Dₐ) and √(aDₐ)Lₐ and their shifts. Test F=2S(∑cyc aLₐ)²−3∑cyc aDₐLₐ². For 3a+3b+6c rotate to place c last as the minimum. Substitute (a,b,c)=(p+q+r,q+r,r) or (q+r,p+q+r,r), p,q,r≥0. In each case the expansion of F has 18 nonzero coefficients and the minimum is 18. For 3a+b+8c, F(5,3,1)=−6192. For 3a+4b+5c, F(580,1,282)=−3249149820. Multiplying each triple by 3/S preserves the sign.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2693` · `lc_r15_g2693_cyclic_engel_weights`

</details>

## Q23

**不等式**

Let a,b,c≥0 with sum 1. Show ∑cyc √(a²+2bc)+√(a²+b²+c²) ≤ √6.

**已知进度**　Put A₁=a²+2bc and take its cyclic shifts A₂,A₃. Set B=a²+b²+c². As ∑Aᵢ=1, unweighted Cauchy proves the result for B≤1/2.

**下一步**　For B&gt;1/2 use Cauchy with a common additive shift. For U=(A₁,A₂,A₃,B), the squared upper bound is (∑(Uᵢ+t))∑Uᵢ/(Uᵢ+t). Which rule keeps this at most 6 throughout the remaining region?

**A.** Use the mean of all four radicands to set t=(1+B)/4.

**B.** Use the three mixed radicands to set t=2(A₁²+A₂²+A₃²)/3.

**C.** Use the root mean square of the mixed radicands to set t=√((A₁²+A₂²+A₃²)/3).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use the three mixed radicands to set t=2(A₁²+A₂²+A₃²)/3.

One has ∑Aᵢ²=1/3+3(B−1/3)²/2 by expansion and Aᵢ≤B. At fixed B the chosen shift t=B²−2B/3+1/3 is fixed. With d=(1−B)/2, interpolate g(u)=u/(u+t) by a quadratic at d (twice) and B. It majorizes g on [0,B] since the error g minus the quadratic has sign (u−d)²(u−B) by g‴&gt;0. Thus ∑g(Aᵢ)≤g(B)+2g(d) by matching the first two moments. The remaining slack 6−4(B+d+2t)(g(B)+g(d)) equals 2(2−B)(3B−2)²(4B²−B+1)/[(3B²+B+1)(6B²−7B+5)]. At a=(1+√2)/3 and b=c=(1−a)/2 the four values are 2/3,1/6,1/6,2/3. The original bound is tight, so equality in Cauchy requires t=1/3. The other shifts are 5/12 and √(1/6).

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 321` · `lc_r04_g321_radical-shift`

</details>

## Q24

**不等式**

Partition any set of 2020 real numbers into two classes and assign a center to each so that the sum of squared distances to the assigned centers is at most 1009/1010 of the original sum of squares.

**已知进度**　Using the mean of a class as its center saves the square of the class sum divided by its size, relative to using zero. Subtract the overall mean μ. For the centered values y and Q=∑y² it suffices to gain at least 2Q/2020 over using μ everywhere.

**下一步**　Cut off a tail by placing a threshold halfway from a reference point to a chosen endpoint. Use the points strictly beyond the threshold toward that endpoint as one class, the remaining points as the other. Fit each class by its own mean. Which rule always achieves the stated gain, breaking ties arbitrarily? Take the median to be the average of the two middle values.

**A.** Use the overall mean as reference and move toward the endpoint farther from that mean.

**B.** Use the overall mean as reference and move toward the endpoint on the side with fewer observations strictly on that side of the mean.

**C.** Use the median as reference and move toward the endpoint farther from the overall mean.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use the overall mean as reference and move toward the endpoint farther from that mean.

With n=2020, reflect and scale the centered data so that the larger absolute endpoint is 1 and all values lie in [−1,1]. If k values exceed 1/2 with sum z, then z≥(k+1)/2. The gain is nz²/[k(n−k)]. The chord bounds for t² on [−1,1/2] and [1/2,1] give Q≤2z+n/2−k. Thus compare n²z² with 2k(n−k)(2z+n/2−k). The difference increases for z≥1 and at z=(k+1)/2 equals n²(k−1)²/4+nk(k−2)+2k², positive for k≥2. If k=1, the other 2019 values sum to −1 in [−1,1/2]. The maximum sum of squares has all but at most one entry at endpoints by transferring mass between any two interior points. The counts are 673 copies of −1, 1345 of 1/2 and one −1/2. Thus Q≤1010.5 and 2Q/2020≤2021/2020&lt;2020/2019, the gain for this singleton. For a median reference take 1, 1153 copies of 3/4 and 866 copies of −3463/3464. They sum to zero, only 1 is cut off and Q&gt;1500. For the less populated side use 1, 1019 copies of ε=10⁻⁶, −1/100 and 999 copies of −(99/100+1019ε)/999. Only −1/100 is cut off and the gain is less than 1/1010 despite Q&gt;1. Both failures persist under distinct small centered perturbations of the repeated entries.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3553` · `lc_r22_g3553_tail_bisection`

</details>

## Q25

**组合**

A union-closed family of finite sets contains more than C(n,k) distinct k-sets, where 0≤k≤n. Show that three distinct members have size at least n.

**已知进度**　Fix a collection T of exactly C(n,k)+1 such k-sets. Its union U has at least n+1 points. Write Tₓ for the subcollection omitting x and Uₓ for its union. A large Uₓ supplies a second member since nonempty finite unions stay in the family.

**下一步**　Take x of minimum frequency in T among points of U. We want to use U, Uₓ and Uᵧ. Which rule for y guarantees success with arbitrary tie breaking? Form Uᵧ using all of T.

**A.** Minimize frequency in T among points of U other than x.

**B.** Minimize frequency in Tₓ among points of Uₓ.

**C.** Minimize frequency in T among points of Uₓ.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Minimize frequency in T among points of Uₓ.

The case k=0 is impossible. If k=n&gt;0 then T consists of two distinct n-sets. A least frequent x lies in just one of them. Thus Uₓ is the other set and contains a point absent from the first. Its least frequent y under the full counts also has frequency one, so Uᵧ is exactly the first set. These two sets and their union are distinct. Now assume 1≤k&lt;n. Put D=C(n−1,k−1). There cannot be n points of frequency at least D+1 since the total frequency is nD+k&lt;n(D+1). Thus x has frequency at most D. More than C(n−1,k) sets omit x, so |Uₓ|≥n. The same count of high-frequency points applies inside Uₓ when frequencies are measured in T. Its least frequent y therefore gives |Uᵧ|≥n, and y∈Uₓ separates the two proper unions. For frequencies recomputed in Tₓ take n=3,k=2 and edges 01,12,13,23 on four points. Choose x=0. Every point of the remaining triangle has frequency two there. Taking y=1 leaves only 23 in Tᵧ. For the unrestricted second minimum take n=4,k=2 and the six edges of a complete graph on four vertices together with one disjoint edge. Its two endpoints are the two least frequent points and give identical unions.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3679` · `lc_r10_g3679_second_omission`

</details>

## Q26

**不等式**

For positive a,b,c with a+b+c=3 prove ∑cyc a/(2+b³) ≥ (5+abc)/6.

**已知进度**　Equality holds at a=b=c=1. The direct comparison b³≤b works for b≤1 but fails for b&gt;1, so a uniform comparison would have to account for the other variables.

**下一步**　Take Lₐ=uab+vbc+wca and rotate cyclically. Cauchy gives the lower bound (∑cyc aLₐ)²/∑cyc a(2+b³)Lₐ². Which arithmetic progression of weights makes this bound at least (5+abc)/6 for all allowed triples?

**A.** Take (u,v,w)=(1,2,3).

**B.** Take (u,v,w)=(1,3,5).

**C.** Take (u,v,w)=(2,3,4).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Take (u,v,w)=(1,2,3).

Write a=3x/s,b=3y/s,c=3z/s with s=x+y+z. Let Wₓ=uxy+vyz+wzx and rotate. Canceling the common scale in Cauchy and clearing the positive denominators gives the test F=18s⁵(∑cyc xWₓ)²−(5s³+27xyz)∑cyc x(2s³+27y³)Wₓ²≥0. For (1,2,3) expand at (x,y,z)=(i+j+k,j+k,k) and (j+k,i+j+k,k) with i,j,k≥0. Each polynomial has 72 nonzero coefficients, with respective minima 8 and 72. These charts suffice by cyclic rotation. For (1,3,5) at (4,1,0) the value is −680000, still negative for small positive z by continuity. For (2,3,4) at (3,5,2) it is −701570020.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 1489` · `lc_r19_t1489_pair_product_progression`

</details>

## Q27

**代数**

For the sides a,b,c of a nondegenerate triangle prove a²(b+c−a)+b²(c+a−b)+c²(a+b−c) ≤ 3abc.

**已知进度**　Writing x=b+c−a, y=c+a−b and z=a+b−c gives three positive variables, with a=(y+z)/2 and similarly for the other sides. The transformed inequality is 2∑cyc x(y+z)² ≤ 3(x+y)(y+z)(z+x).

**下一步**　Try equalizing y and z while keeping a fixed and allowing x to change, so b and c both become M. With m=(b+c)/2 and d=(b−c)/2, which update always gives another triangle and can only decrease the original right side minus left side, reducing the proof to the isosceles case?

**A.** Use M=2m−√(m²−d²).

**B.** Use M=m+2d²/(3m).

**C.** Use M=√(m²+2d²).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use M=2m−√(m²−d²).

The original difference is F=a(a−m)²+(8m−5a)d² and becomes a(a−M)². All three updates have M≥m&gt;a/2. Put g=√(m²−d²). With M=2m−g we have M−m=d²/(m+g). Subtracting the new difference from the old one gives 2d²(2m−a)(2m−a+2g)/(m+g)≥0. For the other rules take b=99, c=1 and let a approach 100 from below. At the limit F=9900. The root of m²+2d² is √7302&lt;86, and m+2d²/(3m)=50+4802/150&lt;83. In both cases the limiting new difference exceeds 100·14², so strict violations persist within the triangle domain.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `imo_1964_p2` · `lc_r09_i198_isosceles_smoothing`

</details>

## Q28

**组合**

At a finite party with both boys and girls, each girl danced with at least one boy and no boy danced with every girl. Prove there are girls g,h and boys b,c with dances gb,hc and no dances gc,hb.

**已知进度**　Think of the dances as a bipartite graph. For a girl g write S(g) for her nonempty neighborhood. The desired girls each have a neighbor outside the other’s neighborhood.

**下一步**　Choose two distinct girls by minimizing a sampling probability over all pairs. Which rule guarantees that every minimizing pair can be used for the two required dances? All choices within the indicated sets are uniform.

**A.** Draw a girl, one of her partners, then two of his partners with replacement. Minimize the chance the final draws give the proposed pair in either order.

**B.** For each proposed pair, draw one of the two girls and then one of her partners. Minimize the probability that he also danced with the other girl.

**C.** For each proposed pair, independently draw one partner of each girl. Minimize the probability that the two draws name the same boy.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Draw a girl, one of her partners, then two of his partners with replacement. Minimize the chance the final draws give the proposed pair in either order.

The experiment starting with a random girl assigns every active boy b a fixed positive probability p\_b. Its pair probability is the sum of 2p\_b/deg(b)² over common neighbors. If S(g)⊆S(h), choose b in S(g) and a girl k missing b. The pair g,k has strictly fewer common neighbors by inclusion, so g,h cannot minimize. There are at least two girls since every active boy misses one. For both other rules take ten boys and five girls. One girl danced with all ten and the others have as neighborhoods the four triples in {1,2,3,4}. Two triple girls have scores 2/9 for the independent draws and 2/3 for the random direction. The all-ten girl paired with any triple girl scores 1/10 and 13/20 respectively. Both minima therefore force nesting.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1965_a4` · `lc_r14_p35_partner_sampling`

</details>

## Q29

**不等式**

Suppose a,b,c&gt;0 and 1/a²+1/b²+1/c²=27/4. Prove ∑cyc (a³+b²)/(a²+b²)≥5/2.

**已知进度**　Passing to reciprocals turns the constraint into a fixed sum of squares. For X=1/a, Y=1/b the first summand is (Y²+X³)/[X(X²+Y²)].

**下一步**　Scale to x=2/(3a), y=2/(3b), z=2/(3c), so S=x+y+z≤3. Put Dₓ=x²+y². Keep x²/Dₓ and replace the factor 2/3 in the remaining term 2y²/(3xDₓ) by 2S/9. With Lₓ=yz Aₓ cyclically, which Cauchy bound ∑cyc x²/Dₓ+(2S/9)(∑cyc yLₓ)²/∑cyc xDₓLₓ² still reaches 5/2 everywhere?

**A.** Use Aₓ=7x+3y+2z.

**B.** Use Aₓ=5x+2y+3z.

**C.** Use Aₓ=5x+3y+z.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Aₓ=5x+2y+3z.

Cauchy applies to the remaining sum of y²/(xDₓ) with test vector √(xDₓ)Lₓ. Put P=DₓDᵧD\_z, B=∑cyc yLₓ, C=∑cyc xDₓLₓ². The sign to check is F=4SB²P−(45P−18∑cyc x²DᵧD\_z)C. With 5x+2y+3z rotate to make z minimal and expand using (x,y,z)=(p+q+r,q+r,r) and (q+r,p+q+r,r), for p,q,r≥0. The products give 123 and 120 nonzero coefficients respectively, both with minimum 16. For 7x+3y+2z, F(5,2,3)=−7445125000. For 5x+3y+z, F(5,1,2)=−422885600. The bound is scale invariant, so normalize these triples to Euclidean norm √3, then invert the substitution.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2805` · `lc_r15_g2805_reciprocal_projection`

</details>

## Q30

**不等式**

Prove that for five real numbers xᵢ one has ∑ᵢ ∏ⱼ≠ᵢ(xᵢ−xⱼ)≥0.

**已知进度**　Translate the variables to mean zero and write pⱼ=∑xᵢʲ. Expanding the derivatives of the polynomial with these roots gives (30p₄−7p₂²)/8. We need p₄≥7p₂²/30.

**下一步**　Consider the sign split (u₁,u₂,−v₁,−v₂,−v₃) with both nonnegative lists normalized to sum one. Write A=∑uᵢ², B=∑vᵢ². Keep the exact fourth moment for the pair. For the triple use a lower bound ∑vᵢ⁴≥1/27+(B−1/3)L(B). Which line both gives a valid bound and suffices after addition to reach 7(A+B)²/30 for every such split?

**A.** Use L(B)=3B/4+1/7.

**B.** Use L(B)=5B/8+2/9.

**C.** Use L(B)=4B/5+1/9.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use L(B)=3B/4+1/7.

Put e=A−1/2, d=B−1/3. The pair gives 1/8+3e/2+e²/2. With zᵢ=vᵢ−1/3, ∑zᵢ²=d and ∑zᵢ⁴=d²/2 by zero sum. Thus ∑vᵢ⁴=1/27+2d/3+d²/2+4T/3 for T=∑zᵢ³. If d≤1/6, Cauchy on ∑zᵢ(zᵢ²−d/3) gives |T|≤d√(d/6)≤d/6. Hence the gain over 1/27 is at least 4d/9+d²/2≥11d/28+3d²/4. For 1/6≤d≤2/3 use T=3v₁v₂v₃+d/2−1/9. The surplus over the same target is at least 79d/84−d²/4−4/27, positive at both endpoints and concave. This proves the line with slope 3/4. The combined constants match, the needed linear coefficient is 7/18 on both e and d, and (e+d)²≤2(e²+d²) handles the rest. The line with slope 4/5 gives only 17/45&lt;7/18 at B=1/3, so taking u=(1/2,1/2), v=(3,4,5)/12 gives d=1/72 and the combined estimate misses the target by 7/155520. At (1/2,1/2,0) the triple requires L(1/2)≤19/36, violated by the slope 5/8. The other sign split, one against four, is immediate after normalization since p₄≥1 and p₂≤2.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 272` · `lc_r13_g272_fourth_moment_split`

</details>

## Q31

**代数**

Let H have finite index n in a group G. Prove that H contains a normal subgroup of G of index at most n!.

**已知进度**　Consider intersecting conjugates of H. Taking all conjugates gives the normal core, and one can try to recover it from a set of coset representatives.

**下一步**　In the case n ≥ 4 write the left cosets as H, t₁H, …, tₙ₋₁H, with arbitrary representatives. Start with H and intersect it with wHw⁻¹ for all ordered pairs of distinct indices i,j from 1 to n−1. Which rule for w always produces a normal subgroup?

**A.** Use the two successive inverse representatives, w = tᵢ⁻¹tⱼ⁻¹.

**B.** Use the change of representative, w = tᵢtⱼ⁻¹.

**C.** Use the two successive representatives, w = tᵢtⱼ.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use the two successive representatives, w = tᵢtⱼ.

Write 0 for H and i for tᵢH. Conjugation by w imposes the condition of fixing w(0). For w = tᵢtⱼ with i fixed, the tested points are the images under tᵢ of all points except 0 and i. Hence any point missed in this row must be i or tᵢ(i). If two nonzero points were missed altogether, choose a nonzero i different from both. They would both have to equal tᵢ(i). Since H already fixes 0 and a permutation fixing all but one point is trivial, the intersection is the kernel of the action on G/H. Its index equals the order of the permutation image, at most n!. For both rules with tⱼ⁻¹ on the right take G = S₅ on 0,…,4 with H the stabilizer of 0. Choose t₁ = (0 1) and for i ≥ 2 choose tᵢ sending 0 to i, 1 to 0 and 2 to 1, extending these assignments to permutations. Now every tⱼ⁻¹ sends 0 to 1. The words tᵢtⱼ⁻¹ test only 0, and tᵢ⁻¹tⱼ⁻¹ test only 0 and 2. Both intersections contain (3 4). A normal subgroup fixing 0 would fix every point by transitivity.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `FATE-H_001` · `lc_r08_h0_transversal_products`

</details>

## Q32

**组合**

Given a finite set A of positive integers, find a subset B whose distinct elements are incomparable under divisibility both before and after adding one. Every a in A must have some b in B with a dividing b or b+1 dividing a+1.

**已知进度**　Write x→y when y+1 properly divides x+1. Coverage can use either a multiple or a target of this arrow. Ordinary maximality of an independent set only provides a conflict, which may point the wrong way.

**下一步**　In the current set S take its divisibility-maximal elements Y. Let D consist of elements of Y pointing to another element of Y. If D is empty return Y. Otherwise mark M consisting of D and everyone pointing to D. Select witnesses w outside M∪Y by one of the following tests. Delete M and everyone pointing to any selected witness simultaneously, then repeat. Which witness test guarantees the required output?

**A.** Select w if every divisibility-minimal strict multiple of w in S belongs to M.

**B.** Select w if every divisibility-maximal multiple of w in S belongs to M.

**C.** Select w if every strict multiple of w in S belongs to M.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Select w if every strict multiple of w in S belongs to M.

With the test on all strict multiples, a surviving witness becomes divisibility-maximal. Also any survivor from Y stays maximal. Every deletion in M points, possibly via a chain within D, to an old maximal element outside D. Every extra deletion points to a witness. If these targets are also deleted in the round, each in turn points to another such target. Arrows strictly decrease and compose, so every deleted element points to a surviving maximal element. A surviving maximal target stays maximal in every later round until removed, when the same arrow argument applies. Thus final coverage follows. When D is empty, maximality gives ordinary divisibility coverage and absence of arrows gives shifted incomparability. For the maximal-multiple test start with {9,10,19,27,28,54,57}. D=M={54,57}, and 9 is selected even though 27 survives. This deletes 19 since 10 divides 20. The returned {10,27,28} does not cover 19. For the minimal-strict-multiple test start with {3,7,10,21,87,174}. D={21}, M={21,87}. The eligible witness 3 deletes 7, but 174 survives above 87. The returned {10,174} does not cover 7.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2978` · `lc_r06_g2978_divisibility_batch_pruning`

</details>

## Q33

**数论**

Let a,d&gt;1 be coprime integers. Start at 1 and repeatedly divide the current integer by a if possible, otherwise add d. Prove that the greatest n such that aⁿ divides a visited integer is L=⌈logₐd⌉.

**已知进度**　Group the walk into runs y→P→z. Begin with a value y indivisible by a, add d until the first multiple P of a, then carry out all consecutive divisions to reach z. If this takes r divisions, then z≡a⁻ʳy modulo d. The addition phase takes at most a−1 steps since d is invertible modulo a.

**下一步**　To show attainment, seek a cycle of complete runs from 1 back to 1. Which way of singling out a run in that cycle always locates a peak P divisible by aᴸ?

**A.** Maximize the growth factor P/y and compare it with the multiplicative fall along the following divisions of that run.

**B.** Minimize the value z after the divisions and trace the run backward from that endpoint.

**C.** Maximize the drop P−z and compare it with the largest drop possible in fewer than L divisions.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Minimize the value z after the divisions and trace the run backward from that endpoint.

Every single post-division value lies in [1,d), by induction. Indeed from such a value, or initially 1, at most a−1 additions lead to a multiple below ad. Recording after each division therefore gives precisely the representatives of a⁻ʲ modulo d in [1,d), so the walk returns to 1 and all peaks are below ad&lt;aᴸ⁺¹. The smallest z is 1. The peak of its run is aʳ and exceeds d since that run included an addition. As d&gt;aᴸ⁻¹ we obtain r=L. For a=2,d=13 the triples (y,P,z) through one cycle are (1,14,7),(7,20,5),(5,18,9),(9,22,11),(11,24,3),(3,16,1). The greatest drop occurs at 24 and the greatest growth factor at 14. Their division counts are three and one, both short of four.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 306` · `lc_r12_g306_division_runs`

</details>

## Q34

**组合**

Call a subset of {1,…,6798} admissible if it has 3399 elements and no distinct members divide one another. Show that exactly 1982 integers occur in every admissible set.

**已知进度**　Each chain u·2^j with u odd contributes exactly one representative. Taking the top member of every chain gives the upper half, an admissible set. If u divides a larger odd v then the chosen exponent for u must exceed that for v.

**下一步**　Seek a second admissible set whose intersection with the upper half has exactly 1982 elements, all forced. For each odd u use the exponent counting thresholds tᵢ≤6798/u. Start with t₁=3 and t₂=9. Which continuation gives the required witness?

**A.** Generate thresholds by tᵢ₊₁=2tᵢ+tᵢ₋₁.

**B.** Generate thresholds by tᵢ₊₁=4tᵢ−2tᵢ₋₁.

**C.** Generate thresholds by tᵢ₊₁=tᵢ+2tᵢ₋₁.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Generate thresholds by tᵢ₊₁=2tᵢ+tᵢ₋₁.

For twice the latest plus the previous threshold, successive ratios are at most three. Thus every proper odd multiple loses at least one level. Also tᵢ≥2^{i+1} for i≥2 by induction, so the representatives fit, and exponents at least two never reach the chain top. Exponent zero reaches the top for odd u&gt;3399, giving 1699 forced singletons. Exponent one reaches the top for odd 6798/4&lt;u≤6798/3, giving 283 more. These are forced since 3u has its own chain and u has only two choices. For the latest plus twice the previous threshold, t₃=15. At u=431 the exponent is three and gives the top. This top is avoidable using the thresholds generated by 2tᵢ+tᵢ₋₁, so the intersection is too large if the set is admissible. For four times the latest minus twice the previous, t₃=30. Both u=241 and v=723 receive exponent two, creating divisibility.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3874` · `lc_r10_g3874_odd_chain_thresholds`

</details>

## Q35

**不等式**

Let a,b,c≥0, q=ab+bc+ca&gt;0 and s=a+b+c. Prove ∑cyc a²/(b+c)² + 27abc/(4s³) ≥ (a²+b²+c²)/q.

**已知进度**　The squared ratios form a squared Euclidean norm. A first Cauchy projection uses the vector with coordinates b+c and its cyclic shifts.

**下一步**　Replace that vector by cyclic weights wₐ. Use only the projected lower bound (∑wₐ a/(b+c))²/∑wₐ² for the sum of squared ratios. Which choice suffices for every permitted triple?

**A.** Scale the pair sum by the squared opposite variable, taking wₐ=a²(b+c).

**B.** Use the third power of the opposite variable, taking wₐ=a³.

**C.** Weight the pair product a(b+c) by a second linear factor, taking wₐ=a(b+c)(a+2b+2c).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Scale the pair sum by the squared opposite variable, taking wₐ=a²(b+c).

Let R=4s³(a²+b²+c²)−27abc q and V=∑wₐ a/(b+c). We need 4qs³ V²−R∑wₐ²≥0. For a²(b+c) substitute V=∑a³, order a≥b≥c and put (a,b,c)=(x+y+z,y+z,z). Expansion has 72 nonzero coefficients, all positive. For a³ the projected bound fails at (3,3,4). For a(b+c)(a+2b+2c) it fails at (1,2,2). In each case substitute in the displayed condition, whose left side is strictly negative. A local way to screen the directions is to put (a,b,c)=(1,1,1+h). In the projected bound plus 27abc/(4s³) minus (a²+b²+c²)/q, the constant and linear terms vanish. The h² coefficients for a²(b+c), a³ and a(b+c)(a+2b+2c) are respectively 5/24, −1/6 and −19/600. Thus the latter two fail arbitrarily close to equality.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1779` · `lc_r04_g1779_projection`

</details>

## Q36

**不等式**

For x,y,z&gt;0 with xy+yz+zx=x+y+z prove ∑cyc 1/(x²+y+1)≤1, with equality only at (1,1,1).

**已知进度**　Write A=x²+y+1 and B,C for its cyclic shifts. Clearing denominators gives ABC≥AB+BC+CA. Each reciprocal can also be bounded before the denominators are cleared.

**下一步**　View A as the squared length of (x,√y,1). Use (T,√y,1) as a test vector in Cauchy to majorize 1/A by (T²+y+1)/(xT+y+1)². Which cyclic choice keeps the sum of the three majorants at most 1?

**A.** Average x and the linear variable, taking T=(x+y)/2.

**B.** Weight the linear variable more heavily, taking T=(x+3y)/4.

**C.** Average x and the absent variable, taking T=(x+z)/2.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Average x and the linear variable, taking T=(x+y)/2.

The Cauchy estimate is strict unless T=x. For positive a,b,c set p=a+b+c, q=ab+bc+ca and (x,y,z)=(p/q)(a,b,c), which parametrizes the constraint since an admissible triple itself has p=q. Write T=(p/q)U/d and put H=q²+pqb, N=q²(d²H+p²U²), D=(dH+p²aU)². The majorant is N/D. Denote cyclic shifts by subscripts b,c and expand F=DD\_bD\_c−∑cyc ND\_bD\_c. For U=a+b and d=2, substituting (a,b,c)=(i+j+k,j+k,k) and (j+k,i+j+k,k) gives 301 nonzero coefficients in each case, with minima 7 and 47. These cover both orders with c minimal. Equality requires x=y=z, hence all are 1. For U=a+c,d=2 at (1,1,7) one gets F=−9775470613966700544. For U=a+3b,d=4 at (1,5,4) one gets F=−860321152211569001472.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3217` · `lc_r21_g3217_reciprocal_norm_split`

</details>

## Q37

**代数**

Let A,B,C,D be n by n matrices over a field, n≥1. Suppose ABᵀ and CDᵀ are symmetric and ADᵀ−BCᵀ=I. Prove AᵀD−CᵀB=I.

**已知进度**　Transposing the mixed identity gives DAᵀ−CBᵀ=I. The identity sought instead pairs the columns of the blocks.

**下一步**　Replace A,C by A+BT,C+DT for a symmetric matrix T. To reduce to invertible A, which restriction on T always allows A+BT to be invertible, permitting extension of the field?

**A.** Require all rows to have the same sum of their entries.

**B.** Require entries to agree whenever their row and column indices have the same sum.

**C.** Require entries to agree whenever their row and column indices have the same difference.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Require entries to agree whenever their row and column indices have the same sum.

The hypotheses survive any symmetric shear by expansion. Work over an infinite extension. Whenever the current A is singular choose nonzero u,v with uᵀA=0 and Av=0. Then uᵀB≠0 by the mixed identity. For w=(1,t,…,t^(n−1))ᵀ both uᵀBw and wᵀv are nonzero polynomials, so choose t avoiding their roots. Adding Bwwᵀ raises rank by one. Indeed Bw is outside the image and the new kernel is ker A intersected with ker wᵀ. The sum of these symmetric matrices wwᵀ is constant on index sums. With A invertible, X=A⁻¹B is symmetric and Dᵀ=A⁻¹+XCᵀ. Symmetry of CDᵀ makes CA⁻¹ symmetric, so AᵀC=CᵀA and substitution gives the goal. Scaling the successful T by a variable preserves invertibility over the rational function field. The resulting identity is polynomial, so specialize the variable to zero. For both other rules take dimension four in characteristic two and v the all-ones column. Let P have first column v and be invertible. With F=diag(1,0,0,0), E=I−F, put A=EP⁻¹, B=FPᵀ, C=−FP⁻¹, D=EPᵀ. These satisfy the hypotheses by multiplication. The determinant of (A+BT)P=E+FPᵀTP is vᵀTv. For constant index differences the diagonal is constant and off-diagonal contributions cancel in pairs. For equal row sums the total is four times one row sum. Both give zero even after extending the field.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1986_b6` · `lc_r23_p256_structured_symmetric_pencil`

</details>

## Q38

**组合**

Given 100 distinct increasing strings of five digits from 0 through 9, prove that one digit can be deleted from each so that all resulting four-digit strings are distinct. Leading zeroes are allowed.

**已知进度**　View the strings as five-element sets and apply Hall's theorem to their four-element subsets. We need enough distinct deletions for every nonempty subfamily F.

**下一步**　Write m=|F| and xⱼ for the mean over U∈F of the number of V∈F with |U∖V|=j. For a test (r,t), pick r ordered digit pairs and t further digits, all distinct. Score U by multiplying the r differences of its membership indicators within the pairs and the t indicators of the further digits. Sum the scores over F, square, then sum over all choices. Which two tests, using just their nonnegativity and x₀=1, 0≤xⱼ≤binom(5,j)², Σxⱼ=m≤100 as real constraints, imply x₁≤20? This is the second-moment target for Hall.

**A.** Use tests (2,3) and (4,0).

**B.** Use tests (3,0) and (4,1).

**C.** Use tests (3,1) and (4,0).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use tests (3,0) and (4,1).

For each test its sum of squares divided by m is a positive multiple of a row dotted with x. Write [a]ᵦ for falling factorial, zero if a&lt;b, with [a]₀=1. The coefficient at j, up to common factors, is [5−j]ₜ Σₛ (−1)ˢ binom(r,s)[j]ₛ²[5−j−t]ᵣ₋ₛ[5−j]ᵣ₋ₛ. Indeed s pairs join the two differences of the sets and the others join their intersection to the outside. After rescaling, (3,0) gives (25,1,−2,2,−1,−25) and (4,1) gives (50,−8,3,−2,2,0). Five times the former plus four times the latter yields 27x₁≤325+2x₂+2x₃+3x₄−125x₅≤325+2(99−x₁)+25, sufficient. Deletion multiplicities have sum 5m and sum of squares m(5+x₁), so Cauchy gives at least m distinct deletions. The rows for (3,1), (2,3), (4,0) are respectively (100,−4,−3,5,−8,0), (100,−8,1,0,0,0), (50,−6,1,1,−6,50). With (3,1) and (4,0) the constraints admit x=(1,25,0,50,0,1). With (2,3) and (4,0) use (1,22,76,0,0,1). These are witnesses for the real constraints only.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 318` · `lc_r05_g318_deletion_pair_statistics`

</details>

## Q39

**代数**

Let 0&lt;λ&lt;1 be real and n≥1 an integer. Show that every complex zero of Pₙ(z)=∑\_{k=0}^n binom(n,k) λ^{k(n−k)} zᵏ has modulus one.

**已知进度**　The coefficients read the same in both directions. Thus Pₙ(z)=zⁿPₙ(1/z) away from zero, so off-circle zeros would come in reciprocal pairs. Symmetry alone does not exclude such pairs.

**下一步**　For n≥3, develop a root-location test for use in an induction. Work in the larger class of real monic palindromic polynomials P of degree n with strictly positive coefficients and linear coefficient less than n. Write DₐP=nP+(a−z)P′. Which test is equivalent in this class to all roots of P lying on the unit circle?

**A.** Require all roots of both D₁P and D₋₁P to lie in the closed unit disk.

**B.** Require all roots of P″ to lie in the closed unit disk.

**C.** Require all roots of D₂P to lie in the closed unit disk.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Require all roots of D₂P to lie in the closed unit disk.

Write Q=P′ and R\*(z)=zⁿ⁻¹R(1/z) for reversal at degree n−1. Then nP=zQ+Q\* and DₐP=aQ+Q\*. For a real degree n−1 polynomial R with all roots in the closed disk we have |R\*|≤|R| outside the disk, by comparing |1−conj(w)z| with |z−w| for each root w. Thus if every root of P has modulus one, Gauss–Lucas gives the disk condition for Q, hence for T=2Q+Q\*. Conversely the condition for T implies it for 3Q=2T−T\*, and then zQ+Q\* has no exterior zero. Reciprocity finishes the argument. For the original induction, Pₙ′(z)=nλ^(n−1)Pₙ₋₁(z/λ), so the smaller-degree hypothesis gives disk control for Q. The double derivative and the boundary polar derivatives also meet their tests for unit-root P, by Gauss–Lucas and by taking a→±1 from |a|&gt;1. But take P=(z²+z+1)²+z²/2. It has no unit root since P(z)/z²=(z+1/z+1)²+1/2 there. Yet P″=12z²+12z+7 has roots of modulus √(7/12), D₁P=(z+1)(6z²+7z+6), and D₋₁P=(1−z)(2z²+z+2). Both quadratics in the polar tests have conjugate unit roots.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 980` · `lc_r03_g980_polar_derivative_tests`

</details>

## Q40

**不等式**

For positive a,b,c with a+b+c=1 prove ∑cyc a³/[a³+(a+b)³]≤(a⁴+b⁴+c⁴)/(81a²b²c²).

**已知进度**　Put Dₐ=a³+(a+b)³. At a=b=c the bound is sharp. Comparing the terms individually with a⁴/(81a²b²c²) would require 81ab²c²≤Dₐ. This compares different powers, so write S=a+b+c and restore homogeneity before estimating the sum.

**下一步**　Insert a cyclic sum E of simpler ratios. Which choice makes both inequalities 9∑cyc a³/Dₐ≤E≤S²(a⁴+b⁴+c⁴)/(9a²b²c²) hold throughout the positive cone?

**A.** Use E=∑cyc ab/c², comparing each adjacent product with the opposite square.

**B.** Use E=∑cyc a/c, orienting each quotient toward the preceding variable.

**C.** Use E=∑cyc a/b, orienting each quotient along the denominator shift.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use E=∑cyc a/c, orienting each quotient toward the preceding variable.

Let H=abc, M=H²E and clear denominators. The two gaps are F=M DₐD\_bD\_c−9H²∑cyc a³D\_bD\_c and G=S²∑a⁴−9M. For the preceding-variable choice M=H∑a²b. Rotate to make c smallest, then expand in the two charts (a,b,c)=(p+q+r,q+r,r) and (q+r,p+q+r,r), where p,q,r≥0. In F the counts of nonzero coefficients are 102 and 101, and the smallest are 4 and 2. In G both expansions have 25 nonzero coefficients with minimum 1. This verifies the chain. For E=∑a/b we have F(4,3,2)=−16066560. For E=∑ab/c² we have G(8,8,1)=−735. Rescaling does not change the signs.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 4341` · `lc_r11_g4341_quotient_orientation`

</details>

## Q41

**不等式**

For positive x,y,z prove ∑cyc (2x²+xy)/(y+√(xz)+z)²≥1.

**已知进度**　The expression is homogeneous. Each denominator is a square, and x=a², y=b², z=c² with positive roots turns the mixed radical into ac.

**下一步**　Put Dₓ=y+√(xz)+z and split the numerator into squares with roots √2 x and √(xy). Use Cauchy with coefficients √2 UₓDₓ and VₓDₓ respectively. For Uₓ=3x+y+2z and cyclic shifts, which cyclic choice gives [∑cyc (2xUₓ+√(xy)Vₓ)]²≥∑cyc Dₓ²(2Uₓ²+Vₓ²) on the full domain?

**A.** Use Vₓ=2x+y+3z.

**B.** Use Vₓ=2x+3y+z.

**C.** Use Vₓ=x+3y+2z.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Vₓ=2x+3y+z.

Write F for the left side of the requested bound minus the right side, after substitution. The Cauchy bound is sufficient because its denominator is the strictly positive right side. For 2x+3y+z put (a,b,c)=(p+q+r,q+r,r) or (q+r,p+q+r,r), with nonnegative gaps, covering all triples up to cyclic shift. Expand F=[∑(2a²Uₓ+abVₓ)]²−∑(b²+c²+ac)²(2Uₓ²+Vₓ²). Both charts have 42 nonzero coefficients and in each the minimum is 16. For x+3y+2z at (a,b,c)=(4,3,0) one gets F=−46115. For 2x+y+3z at that same point F=−725552. Both failures remain strict for sufficiently small positive c.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1973` · `lc_r13_g1973_paired_square_weights`

</details>

## Q42

**数论**

For an integer a≥0 use the base-four digits −1, 0, 1 and b=4a+2. Show that arbitrarily large a allow every integer to have a finite expansion, and arbitrarily large a fail to do so.

**已知进度**　There is one digit per residue. Starting at an integer z we have to replace it by (z−d)/4, where d is the matching digit. An expansion exists exactly when this iteration reaches zero.

**下一步**　For the positive half of the problem, which family can be proved to work for every integer r≥1 by excluding nonzero periodic orbits?

**A.** Take b=17·4ʳ+6 and follow the carries produced by the shifted term 17·4ʳ.

**B.** Take b=11·4ʳ+6 and follow the carries produced by the shifted term 11·4ʳ.

**C.** Take b=19·4ʳ+6 and follow the carries produced by the shifted term 19·4ʳ.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Take b=11·4ʳ+6 and follow the carries produced by the shifted term 11·4ʳ.

Every orbit eventually stays in a finite interval since |z′|≤(|z|+b)/4. For multiplier 11, write the periodic digits as dᵢ=sᵢ+11·4ʳeᵢ, with (sᵢ,eᵢ) among (−1,0),(0,0),(1,0),(6,1). Negate the periodic orbit so 4mᵢ₊₁=mᵢ+dᵢ. Subtract 11 times Σⱼ₌₁…ᵣ 4^(r−j)eᵢ₋ⱼ from mᵢ to get integral qᵢ satisfying 4qᵢ₊₁=qᵢ+sᵢ+11eᵢ₋ᵣ. Taking extrema gives 0≤q≤5. In order of current q=0,…,5 the next states for delayed bit 0 are (0,0,2,1,1,1), and for bit 1 they are (3,3,3,5,4,4). State 2 can only follow itself with delayed bit zero, incompatible with the required s=6 around the cycle. Thus every digit with eᵢ=1 needs delayed bit 1 and transition 3→5. The two bit sequences have the same weight, so all delayed ones must give that transition. But reaching 3 also requires a delayed one. Hence all bits vanish and the only cycle is zero. For multiplier 17 at r=3, b=1094, a cycle on negated inputs is 74,292,73,18,278,343,86,295. For multiplier 19 at r=4, b=4870, use 82,1238,1527,382,1313,328. In each list the next value, wrapping round, is (m+d)/4 with d≡−m mod 4.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 473` · `lc_r05_g473_shifted_digit_cycles`

</details>

## Q43

**不等式**

For x,y,z&gt;0 with √x+√y+√z=1 prove ∑cyc (x⁴+y²z²)/[x^(5/2)(y+z)]≥1.

**已知进度**　Putting a=√x, b=√y, c=√z gives (a⁸+b⁴c⁴)/[a⁵(b²+c²)] for the first term. We can aim for a sum at least S=a+b+c by homogeneity.

**下一步**　Use Cauchy once on the six squares in the three numerators. Give the two squares over Dₐ=a⁵(b²+c²) a common weight Lₐ, cyclically. Which choice makes [∑cyc (a⁴+b²c²)Lₐ]²/[2∑cyc DₐLₐ²] at least S?

**A.** Use Lₐ=7a+6b+10c.

**B.** Use Lₐ=3a+b+8c.

**C.** Use Lₐ=4a+3b+8c.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use Lₐ=4a+3b+8c.

The two entries a⁴/√Dₐ and b²c²/√Dₐ are tested against two copies of Lₐ√Dₐ. Put F=[∑cyc (a⁴+b²c²)Lₐ]²−2S∑cyc DₐLₐ². For 4a+3b+8c rotate to make c minimal. Substitute (a,b,c)=(p+q+r,q+r,r) or (q+r,p+q+r,r) for p,q,r≥0. Expansion yields 63 nonzero terms in each case with least coefficient 16. For 3a+b+8c one gets F(13,12,5)=−24545203020. For 7a+6b+10c one gets F(3,2,3)=−376160. Divide the triples by S and square the coordinates for the original variables.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3499` · `lc_r15_g3499_eighth_power_pairing`

</details>

## Q44

**组合**

For n=2t with t positive, number an n by n board in row order from 1 to n². Color half the cells of every row and every column red and the rest black. Show the two colors have equal sums.

**已知进度**　The row and column constraints each give t red cells per line. The desired red sum is n²(n²+1)/4.

**下一步**　Flip rectangles with alternating corner colors to reach a board red exactly in the top left and bottom right t by t blocks. Choose a free row, correct it and lock it. To correct it, repeatedly pick any two misplaced cells of opposite colors in it and complete a flip with any other free row. A row’s error count is its number of misplaced red cells. Ignore halves without free rows. Which rule for choosing the next row guarantees completion for every choice, including ties?

**A.** Choose the half with the larger maximum error count among its free rows, then any free row attaining that maximum.

**B.** Choose the half with the smaller mean error count among its free rows, then any free row there.

**C.** Choose the half with the smaller minimum error count among its free rows, then any free row attaining that minimum.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Choose the half with the smaller mean error count among its free rows, then any free row there.

The two halves always have the same total error count, by counting red cells in the left half of the columns. While this total is positive, a smaller mean selects a half with at least as many free rows as the other. In the chosen half call the target columns L and the others R. There are no more locked rows in this half than across from it. Thus each column in L has at least as many free reds as each column in R. If the chosen row has black in L and red in R, another free row has the reverse pattern in these columns. Each flip corrects one error in the chosen row. Once the total is zero we are done. Flips preserve the sum because opposite corners have equal sums, and rotating the target by 180 degrees pairs each red entry with its complement to n²+1. For the minimum rule write red as 1 and number rows and columns from 1. On 010101,111000,101001,010011,001110,100110 lock row 2, then pick row 3, tied at one error. Columns 2 and 6 have no free reverse witness. For the maximum rule start at 0110,1001,1010,0101. Pick row 2 and flip against row 1 in columns 2 and 4. Lock row 2. Row 1 is now 0011, with two errors, and again columns 2 and 4 have no free reverse witness.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_2001_b1` · `lc_r23_p405_locking_board_rows`

</details>

## Q45

**数论**

Let n≥4 and let A,B be subsets of {1,…,n} such that ab+1 is a square for every a∈A and b∈B. Prove min(|A|,|B|)≤log₂ n.

**已知进度**　Taking a&lt;a′ in A and b&lt;b′ in B gives a rectangle of four square conditions. Nothing in the hypotheses requires aa′+1 or bb′+1 to be a square.

**下一步**　Pair the two increasing lists by rank up to their common length. Seek a scale F(a,b) between 1 and n such that F(a′,b′)&gt;3F(a,b) follows from the four cross conditions alone. Which choice supports this growth argument?

**A.** Use the harmonic mean 2ab/(a+b), comparing the decay of 1/a+1/b with the increase of the four roots.

**B.** Use the arithmetic mean (a+b)/2, comparing the combined increments a′−a and b′−b with the current sum.

**C.** Use the geometric mean √(ab), comparing the two diagonal products of square roots in the rectangle.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use the geometric mean √(ab), comparing the two diagonal products of square roots in the rectangle.

Write U=√((ab+1)(a′b′+1)) and V=√((ab′+1)(a′b+1)). Then U²−V²=(a′−a)(b′−b)&gt;0. The two roots are integers, so the difference of squares is at least U+V&gt;2√(aba′b′). Put R=a′/a, S=b′/b, z=√(RS)&gt;1. Dividing by ab gives 2z&lt;(R−1)(S−1)≤(z−1)². Hence z&gt;2+√3&gt;3. With t paired ranks, t≤2 already suffices and otherwise n&gt;3^(t−1)≥2^t. For arithmetic means use (a,a′,b,b′)=(399,483,1,440). The four roots in row order are 20,419,22,461 and the sum grows from 400 to 923. For harmonic means use (3,5,16,1008), with roots 7,55,9,71. The ratio of harmonic means is (5·1008·19)/(3·16·1013)&lt;2.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 176` · `lc_r12_g176_rectangle_growth`

</details>

## Q46

**组合**

A finite family of axis-aligned rectangles with widths and heights in [0,1] has total area three. Show that translations of these rectangles can cover the unit square.

**已知进度**　A row of rectangles placed side by side on a common baseline covers a strip up to its shortest height whenever its widths sum to at least one. Sorting by width is a possible starting point, but both the height paid for a row and the width beyond one affect the area accounting.

**下一步**　Ignore zero-area pieces. Process rectangles in descending priority, closing each row as soon as its width reaches one. Stack the resulting strips and discard any incomplete final row. Which priority guarantees total strip height at least one for any tie order?

**A.** Rank by h(1+w), giving extra weight to a wide closing piece.

**B.** Rank by h/(1+w), discounting the possible width overshoot.

**C.** Rank by the height h, using the available vertical extent.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Rank by the height h, using the available vertical extent.

For decreasing height let hⱼ be the last height in row j, with h₀=1. The pieces before its last have area below hⱼ₋₁, and the last contributes at most hⱼ. After r rows any remainder has area below hᵣ. Thus 3&lt;1+2∑hⱼ. For the quotient priority take two successive copies of widths (.01,.98,1), giving each piece height .49(1+w). All priorities tie. Each copy forms one row with height .4949 and area greater than 1.9. For the product priority use height .99/(1+w) throughout. Make two rows each consisting of 99 pieces of width .01 followed by one of width 1, then another 99 narrow pieces. Again all priorities tie. The two strips have total height .99, and the total area is 297·.01·.99/1.01+2·.495&gt;3. In each counterexample scale all heights by three divided by the total area. This preserves ties and row boundaries and further decreases strip height.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3898` · `lc_r10_g3898_shelf_order`

</details>

## Q47

**不等式**

Let x,y,z≥0 with x²+y²+z²=3. Prove ∑cyc x/√(x²+y+z)≤√3.

**已知进度**　The direct Cauchy estimate would need ∑cyc x²/(x²+y+z)≤1. This fails at x=y=√(3/2), z=0. All denominators are positive, so by continuity we may prove the claim for strictly positive variables.

**下一步**　Write S=x+y+z. Since S≤3, first replace x²+y+z by Dₓ=x²+(y+z)S/3, cyclically. Then use Cauchy with weights xLₓ. Which cyclic choice keeps the squared bound (∑xLₓ)∑x/(LₓDₓ) at most 3?

**A.** Set Lₓ=8x+y+2z.

**B.** Set Lₓ=2x+y+5z.

**C.** Set Lₓ=3x+y+7z.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Set Lₓ=2x+y+5z.

Since x²+y+z≥Dₓ, the original squared sum is at most (∑x/√Dₓ)²≤(∑xLₓ)∑x/(LₓDₓ). The bound is scale invariant. With Tₓ=3LₓDₓ, we need F=TₓTᵧT\_z−(∑xLₓ)∑xTᵧT\_z≥0. For Lₓ=2x+y+5z rotate to put the minimum last. Substitute (x,y,z)=(p+q+r,q+r,r) or (q+r,p+q+r,r) with p,q,r nonnegative. Expanding the displayed products gives 52 nonzero monomials in each chart, all positive, with least coefficient 20 in each. For Lₓ=3x+y+7z, F(24,1,17)=−204469764480. For Lₓ=8x+y+2z, F(2,1,1)=−62100. Scale the triples to norm √3.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3209` · `lc_r11_g3209_tilted_cauchy`

</details>

## Q48

**不等式**

For a triangle with sides a,b,c, corresponding medians mₐ,m\_b,m\_c, semiperimeter p, circumradius R and inradius r, prove ∑cyc m\_b m\_c/a ≤ p(1+R/(4r)).

**已知进度**　Writing x=p−a, y=p−b and z=p−c gives p=x+y+z and a=y+z cyclically. Heron’s formula and the radius formulas give R/(4r)=abc/(16xyz). Each median satisfies 4mₐ²=2b²+2c²−a².

**下一步**　Bound 2m\_b m\_c above by m\_b²L\_c/L\_b+m\_c²L\_b/L\_c and repeat cyclically. For Lₐ=p²+Uₓ, which cyclic quadratic correction keeps the resulting upper bound for the sum within p(1+abc/(16xyz)) for every triangle?

**A.** Set Uₓ=2x²+x(y+z)+2(y−z)².

**B.** Set Uₓ=2x²+2x(y+z)+3(y−z)².

**C.** Set Uₓ=x²+2x(y+z)+2(y−z)².

<details>
<summary>查看优选、证明和反例</summary>

**A**　Set Uₓ=2x²+x(y+z)+2(y−z)².

All weights are positive, so each replacement follows from AM–GM. Write Mₐ=2b²+2c²−a² and Q=abc. Multiplying the target minus the new upper bound by 16xyz Q LₐL\_bL\_c gives F=p(16xyz+Q)Q LₐL\_bL\_c−2xyz∑cyc bcLₐ(M\_b L\_c²+M\_c L\_b²). With Uₓ=2x²+x(y+z)+2(y−z)² this is symmetric. At (x,y,z)=(i+j+k,j+k,k), i,j,k≥0, its expansion has 95 nonzero coefficients, minimum 27. For x²+2x(y+z)+2(y−z)² at (1,1,6), F=−947066400. For 2x²+2x(y+z)+3(y−z)² at (1,1,8), F=−1676717280.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 680` · `lc_r17_t680_median_pair_scaling`

</details>

## Q49

**数论**

Let n be positive and even. Given n positive integers totaling 2n, each at most the sum of the others, prove the indices admit a partition into two parts of equal sum.

**已知进度**　Each entry is at most n. The complement of a subset of sum n also has sum n, so it suffices to find one such subset.

**下一步**　Number positions from 1. Sort the entries into nondecreasing order and place them on a circle in a prescribed rearrangement. Which rearrangement guarantees a consecutive arc summing to n, allowing wraparound?

**A.** Read the odd positions in increasing order, then the even positions in decreasing order.

**B.** Read the odd positions in increasing order, then the even positions in increasing order.

**C.** Read alternately from the lower and upper halves, advancing through both halves in increasing order.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Read the odd positions in increasing order, then the even positions in increasing order.

Mark the partial sums modulo 2n, including zero. There are n marks. If the desired arc is missing, translation by n exchanges marked and unmarked positions. In particular the runs of at least two consecutive marks and those of at least two consecutive blanks correspond. The former come from groups of consecutive entries 1 and the latter from single entries ≥3. If all entries are 2 the result follows from evenness. Otherwise the odd-then-even increasing order gives at most two groups of ones, hence there are at most two large entries. If there is just one large entry L, the list has L−2 ones and at least one two since L≤n. For L≥4 the ones split between the two halves, each ending in a non-one, contradicting the run count. For L=3 the sole one and the three are adjacent around the circle, with n−2 consecutive twos, enough for sum n since n≥4. With two large entries there are at least two ones, and each half starts with ones and ends in a large entry. The four long runs alternate marked and blank. A half-turn permutes these four in cyclic order without fixed points and has order two, so it moves each by two positions, preserving its type, a contradiction. Reversing the even positions on (1,2,2,3) gives (1,2,3,2) with no sum 4. Interleaving halves of (1,1,1,3,3,3) gives alternating 1 and 3, whose even-length arcs sum to multiples of four and odd-length arcs to odd numbers.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 1541` · `lc_r20_t1541_half_circle_partition`

</details>

## Q50

**不等式**

For real a,b,c with q=ab+bc+ca&gt;0 prove 8∑cyc a/(a+b)+(a²+b²+c²)/q≥13.

**已知进度**　The common denominator of the cyclic sum is D=(a+b)(b+c)(c+a)=(a+b+c)q−abc. The numerator depends on the cyclic orientation.

**下一步**　Negate all variables if necessary to make the sum positive. Sort the pair sums as x≥y≥z&gt;0, and handle the worse orientation. Write (x,y,z)=(w+u+v,w+u,w). Clearing denominators reduces the problem to F=xyz(u²+uv+v²)−[4yz−(w−v)²]uv(u+v)≥0. To use a root count, regard F as a univariate polynomial with the other two parameters fixed positive. Which choice guarantees that whenever any coefficient is negative, the discriminant is nonpositive?

**A.** Vary the smaller pair sums’ gap u.

**B.** Vary the larger pair sums’ gap v.

**C.** Vary the common offset w.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Vary the common offset w.

For s=a+b+c&gt;0 each s−a is positive since s²−a²=b²+c²+2q. Clearing the fractions gives twice their sum as 3±uv(u+v)/D, while 4q=4yz−(w−v)² and s²−3q=u²+uv+v². As a cubic in w, F has descending coefficients H=u²+uv+v², 2u³+v³, u(u+v)(u²−3uv−v²), uv³(u+v). Its discriminant factors as 4uv(u+v)H(u³−3u²v−6uv²−v³)(u³+u²v−2uv²−v³)². If the linear coefficient is negative then the first cubic factor is strictly negative, since it equals u(u²−3uv−v²)−5uv²−v³. Away from the isolated vanishing ratios the unique real root is negative, so F≥0 on w≥0. Continuity covers the vanishing ratios and zero gaps. As a polynomial in u at (v,w)=(2,3), F=3u⁴+6u³−13u²+46u+180 has discriminant 559054704. In v at (u,w)=(1,1), F=v⁴+v³−3v²−v+4 has discriminant 788. Both have a negative coefficient.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3877` · `lc_r22_g3877_gap_discriminant`

</details>

## Q51

**组合**

Disprove the assertion that for any 20 students choosing subsets of six courses, some five students all take both of two distinct courses or all omit both.

**已知进度**　We need a family of 20 subsets in which neither of the two counts reaches five for any course pair.

**下一步**　Try a compact counterexample using ten distinct triples, each assigned to two students. Label the courses 0 through 5. Take a union of whole orbits of triples under a group generated by two permutations. Which symmetry should we impose to construct such a family?

**A.** Combine (01)(23) with (02)(13) and assemble the family from their joint orbits.

**B.** Combine (01)(23) with (03)(14) and assemble the family from their joint orbits.

**C.** Combine (01)(23) with (01)(24) and assemble the family from their joint orbits.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Combine (01)(23) with (03)(14) and assemble the family from their joint orbits.

There are 30 pair incidences in ten triples and every pair can appear at most twice, so each must appear twice. This gives five occurrences of each course and hence two omissions of each pair too. With (03)(14), take 014 015 023 024 035 123 125 134 245 345. Both generators preserve this set. For every proposed symmetry the point 5 is fixed. The triples containing 5 give edges ij of a simple graph on the other five labels. Each vertex has degree two, so this graph is a pentagon. With (02)(13) the two distinct generators fix vertex 4, impossible since only one nonidentity pentagon symmetry fixes it. With (01)(24) the product is a 3-cycle, also impossible for a pentagon.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1996_a3` · `lc_r01_p353_course-orbits`

</details>

## Q52

**代数**

Let p be prime, n positive, and f,g,h,r,s integer polynomials with rf+sg≡1 and fg≡h modulo p coefficientwise. Prove there exist F≡f and G≡g modulo p with FG≡h modulo pⁿ.

**已知进度**　The first lift writes F=f+pF₁ and G=g+pG₁. Modulo p² the correction equation is linear in F₁,G₁, so the Bézout relation supplies a way to split the product error between the factors.

**下一步**　Start (F,G,R,S)=(f,g,r,s). At each step compute e=h−FG and d=1−RF−SG. Step P replaces (F,G) by (F+Se,G+Re), and step B replaces (R,S) by ((1+d)R,(1+d)S). Which schedule, read left to right, guarantees the lift for n=35 for all allowed inputs?

**A.** Apply P B P P B B P B P P.

**B.** Apply P P B P B P B P B P.

**C.** Apply P B P P B P B P B P.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Apply P B P P B B P B P P.

Under P the new errors are e(d−RSe) and d−2RSe. Under B they are e and d². Thus lower bounds (i,j) for the p-adic orders evolve from (1,1) by P giving (i+min(i,j),min(i,j)) and B giving (i,2j). All updates preserve the required residues. The common prefix PBPP gives (6,2). Following it with BB gives (6,8), then P,B,P,P give (12,6),(12,12),(24,12),(36,12). For sharp failures take p=11, f=g=1, h=12, r=2, s=−12. Initially e=d=11 and RS≡−2. After P the leading residues of e/11² and d/11 are 3 and 5. After PB they are 3 and 3 at order 2, so the next P gives exact orders (4,2) since 3+2·3 and 3+4·3 are both nonzero modulo 11. Thereafter the schedule with prefix PBPPBP has i&gt;j before each P, giving exact successive product orders 6,10,18,34. With prefix PP the orders are exactly (3,1) after PP, then product orders 5,9,17,33 for the same reason. In general repeated P alone increases the product order by at least one per step.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1986_b3` · `lc_r07_p253_interleaved_bezout_updates`

</details>

## Q53

**线性代数**

For real square matrices A and B of the same size, does ABAB = 0 imply BABA = 0?

**已知进度**　A negative answer calls for (AB)² = 0 with (BA)² ≠ 0. The size is free, so one can start by selecting the ranks and polynomial relations to impose on A and B.

**下一步**　Which small matrix family can supply a counterexample by a suitable choice of relative bases?

**A.** Take two rank-two nilpotent operators in dimension four, each with two Jordan chains of length two.

**B.** Take two rank-two nilpotent operators in dimension three, each with a single Jordan chain.

**C.** Take two rank-two projections in dimension three, allowing oblique projections with different kernels.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Take two rank-two nilpotent operators in dimension three, each with a single Jordan chain.

In a basis e₁,e₂,e₃ use the chains e₃→e₂→e₁→0 for A and e₂→e₁→e₃→0 for B. Then AB sends only e₁ to a nonzero vector, namely e₂. The product BA sends e₃ to e₁ and e₂ to e₃, giving (BA)²e₂=e₁. For the two-chain family each operator has image equal to kernel. If the two images intersect in dimension d, both products have rank 2−d. At rank two, B maps im A bijectively onto im B and A maps im B bijectively onto im A. Then AB is invertible on im A, ruling out (AB)²=0. At rank at most one, tr(BA)=tr(AB)=0 forces (BA)²=0 since a rank-one matrix squares to its trace times itself. Two rank-two projections in dimension three fix a common nonzero vector, ruling out (AB)²=0.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1990_a5` · `lc_r14_p292_nilpotent_images`

</details>

## Q54

**分析**

Prove that each real solution of y″+eˣy=0 stays bounded as x tends to +∞.

**已知进度**　The energy y′²+eˣy² has derivative eˣy², so its monotonicity has the wrong direction for the proposed bound.

**下一步**　Set t=2e^(x/2), u(t)=y(x) and v=du/dt. Which modified energy controls u² for large t and is nonincreasing there for every solution?

**A.** Shift the velocity and discount the velocity term, using t[u²+(v+u/(2t))²]−v²/(4t).

**B.** Shift the displacement and add a displacement term, using t[(u+v/(2t))²+v²]+3u²/(4t).

**C.** Shift the velocity and add a velocity term, using t[u²+(v+u/(2t))²]+3v²/(4t).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Shift the displacement and add a displacement term, using t[(u+v/(2t))²+v²]+3u²/(4t).

The equation becomes v′=−u−v/t. Expanding the three proposals gives t(u²+v²)+uv+(c u²+d v²)/t. Its derivative is (2c−2d−1)uv/t−(c u²+3d v²)/t². For the shifted displacement (c,d)=(3/4,1/4) this is nonpositive. The energy is at least (t−1/2)(u²+v²), which gives boundedness. For the velocity shift with addition, (c,d)=(1/4,3/4), so the derivative is positive at u=1,v=−1 for t&gt;5/4. For the discount, (c,d)=(1/4,−1/4), so the derivative is positive at u=0,v=1. Such data are possible at arbitrarily late times. In fact any nonzero solution takes these directions repeatedly since the polar angle of (u,v) has derivative −1−uv/[t(u²+v²)]≤−1/2 for t≥1.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1966_b6` · `lc_r14_p55_oscillator_action`

</details>

## Q55

**组合**

What is the largest size of a subset of {1,…,16} containing no three pairwise coprime integers?

**已知进度**　The proposed maximum is 11. In graph terms the forbidden triples are independent triples in the graph joining distinct integers with gcd greater than one.

**下一步**　Delete vertices incident to edges until the remaining set is independent. Seven survivors give the desired upper bound since at most two can be included. Recompute degrees d after each deletion. Compare scores only on nonisolated vertices. Which rule guarantees enough survivors for every tie choice?

**A.** Delete a vertex v maximizing the arithmetic mean of its neighbors’ degrees.

**B.** Delete a vertex v maximizing the sum of the reciprocals of its neighbors’ degrees.

**C.** Delete a vertex v maximizing the sum of its neighbors’ degrees.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Delete a vertex v maximizing the sum of the reciprocals of its neighbors’ degrees.

With reciprocal weights, no prime p≤16 can lose its last remaining pure power x. At such a deletion x must have a neighbor y divisible by p and by another prime q. By considering the first loss of any prime, a pure q-power is still present. Every neighbor of x other than y is a neighbor of y, and the q-power is an extra neighbor of y. Hence d(y)&gt;d(x) and the score of y strictly exceeds that of x, including the comparison 1/d(x)&gt;1/d(y) for their mutual edge. The six primes and the isolated 1 therefore account for at least seven survivors. Multiples of 2 or 3 attain 11. For the degree sum, valid successive maximizing deletions are 6,12,10,2,4,3,8,5 with scores 69,50,32,17,10,5,5,2. For the mean the deletions 2,4,8,16 have maximal scores 58/7,45/6,34/5,25/4. These paths exhaust the pure powers of 5 or of 2, respectively. Seven pairwise coprime survivors would require 1 and six numbers each using its own single prime, now impossible.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1974_a1` · `lc_r14_p130_coprime_conflict_peeling`

</details>

## Q56

**群论**

Let n&gt;1 be an integer and suppose (ab)ⁿ=aⁿbⁿ for every a,b in a group G. Show that every commutator is killed by N=n(n−1).

**已知进度**　The nth power map is an endomorphism. Factoring (ab)ⁿ as a(ba)ⁿ⁻¹b also gives (ba)ⁿ⁻¹=aⁿ⁻¹bⁿ⁻¹. Thus P(x)=xⁿ and Q(x)=x^(1−n) are both endomorphisms.

**下一步**　Set R=QP and D=[G,G]. Since R(x)=x^(−N), we want R(D)=1. Which intermediate claim can always be used?

**A.** Prove that the powers x^(N/2) are central.

**B.** Prove that the common part P(G)∩Q(G) is central.

**C.** Prove that the image R(G) intersects D trivially.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Prove that the common part P(G)∩Q(G) is central.

Apply P to xyx⁻¹ in two ways. Conjugation by x agrees with conjugation by P(x) on P(G), so Q(x)=P(x)⁻¹x centralizes P(G). Since P(x)Q(x)=x, the two images generate G and their intersection is central. The power maps commute, so R has central image and kills D. For the trivial-intersection route take n=3 and G consisting of (a,b,c) in 𝔽₃²×ℤ/9 with product (a+a′,b+b′,c+c′+3ab′). The last cross term is well defined and bilinear, giving associativity, with identity zero and inverses (−a,−b,−c+3ab). Cubing gives (0,0,3c), a homomorphism. The value (0,0,3) is both R(0,0,1) and the commutator of the first two coordinate generators. For the half-power claim take G=A₅ and n=30. The possible element orders 1,2,3,5 divide 30, yet N/2=435 is odd and leaves (12)(34) unchanged. This element does not commute with (345).

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_2_2_6c` · `lc_r18_r40_commutator_power_image`

</details>

## Q57

**交换代数**

Let A be an ideal in a commutative ring with identity and P₁,…,Pₘ a nonempty finite list of prime ideals. If A is contained in their union, prove that A is contained in one of them.

**已知进度**　Induct on m. If A lies in the union of the first m−1 primes, invoke induction. Otherwise some a∈A avoids them all. It remains to handle a∈Pₘ when some b∈A avoids Pₘ.

**下一步**　Seek a way to combine a and b while avoiding cancellation in the earlier residue domains. For any primes and a,b with the stated avoidance properties, even without assuming a cover, put u=a^(12ʳ), v=b^(12ʳ). Which expression can always be made to avoid every prime by choosing a common integer r≥0?

**A.** Use u⁴−u²v²+v⁴.

**B.** Use u⁴+u²v²−v⁴.

**C.** Use u⁴−uv³+v⁴.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use u⁴−u²v²+v⁴.

Where one input vanishes modulo a prime, the other survives. Otherwise pass to the fraction field and put t=a/b. A zero of z⁴−z²+1 has z⁶=−1 and hence z¹²=1, while z=1 is never a zero. Thus if t^(12ʳ) hits a zero at any stage, all later stages at that prime are safe. Finitely many primes give a common safe stage and the resulting element of A contradicts the cover. For both alternatives take the product of five copies of 𝔽₁₁ with the coordinate kernels as primes and A the whole ring. Use b=(1,1,1,1,1) and a=(3,4,5,9,0). The first four entries are the nonidentity fifth roots of unity, so raising them to 12ʳ permutes them. At every stage 5 is a zero of z⁴+z²−1 and 4 is a zero of z⁴−z+1 in this field. Each alternative consequently belongs to some prime at every stage, even though the obstructing coordinate can move.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `FATE-M_025` · `lc_r18_m24_prime_avoidance_fold`

</details>

## Q58

**拓扑**

Prove that a countable product of spaces with countable dense subsets has a countable dense subset.

**已知进度**　Choose a countable dense subset Dᵢ of each factor. We can assume the factors are nonempty and enumerate Dᵢ as dᵢ(0),dᵢ(1),… with repetitions allowed.

**下一步**　Index factors and binary positions from 1. For each nonnegative integer N take the point whose ith coordinate is dᵢ(cᵢ), where cᵢ counts the set bits of N at positions m divisible by i for which m/i lies in a fixed set S. Which choice makes this countable family dense for every such enumeration?

**A.** Take S to consist of positive squarefree integers.

**B.** Take S to consist of positive perfect squares.

**C.** Take S to consist of positive powers of primes.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Take S to consist of positive powers of primes.

For any finite list of coordinates prescribe nonnegative indices in their enumerations. For each requested unit at i set a bit at ip, using a new prime p larger than every listed coordinate. If another listed j divides ip, then j divides i, so ip/j has p and a distinct prime factor. Thus for prime powers each bit contributes exactly where intended. This realizes the prescribed indices, enough to meet every nonempty basic open box. For both other choices take all factors discrete with dᵢ(k)=k. For squarefree quotients, every bit counted at 2 is at 2s with s squarefree. It is counted at 1 if s is odd, and at 4 if s is even. Hence c₂=1,c₁=c₄=0 is impossible. For squares every bit counted at 4 is also counted at 1, ruling out c₄=1,c₁=0.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_30_10` · `lc_r23_r162_binary_coordinate_counts`

</details>

## Q59

**代数**

Let f map the positive integers to themselves and satisfy f(f(n))&lt;f(n+1) for every positive integer n. Prove that f(n)=n for all n.

**已知进度**　The range has a minimum. If this minimum occurs at k&gt;1, then f(f(k−1)) is an even smaller value. One can also try minimizing over just the bad indices i with f(i)&lt;i.

**下一步**　To prove f(i)≥i by descent, start from any bad i and look for a bad j among i−1 and f(i−1). Which positive integer score must strictly decrease at some such j using just positivity and the inequalities f(f(h−1))&lt;f(h) at h=i and at the bad candidates? For this step treat the values as a local assignment, without assuming extension to a global solution.

**A.** Minimize f(i)+f(i−1) over bad indices.

**B.** Minimize f(i)+f(f(i)) over bad indices.

**C.** Minimize f(i)+f(f(i−1)) over bad indices.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Minimize f(i)+f(f(i−1)) over bad indices.

Put m=f(i−1), t=f(m), u=f(i), so t&lt;u&lt;i. If m&gt;t, then j=m is bad with f(j)=t. If m≤t, then j=i−1 is bad with f(j)=m≤t. Either way j≥2 and f(f(j−1))&lt;f(j)≤t. The sum f(j)+f(f(j−1)) is therefore below u+t. For the competing scores take i=6 and assign f(5)=12, f(6)=4, f(12)=3, f(11)=20, f(20)=2, f(4)=8, f(3)=18. The only bad candidate is 12 and the required comparisons are 3&lt;4 and 2&lt;3. The score using the preceding value rises from 16 to 23, and the one using the next iterate rises from 12 to 21. This tests precisely the local inference. After descent proves f≥id, the original inequality implies strict increase and then f(n)&lt;n+1 by order reflection.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `imo_1977_p6` · `lc_r09_i16_functional_descent`

</details>

## Q60

**代数**

Let R ⊆ S be integral domains and f,g ∈ S[X] monic with fg ∈ R[X]. Prove that the coefficients of f and g are integral over R.

**已知进度**　The target is coefficientwise integrality. Write h = fg, a monic polynomial over R, and focus on f by symmetry.

**下一步**　Work in an algebraic closure Ω of the fraction field of S. One route obtains integral values f(ζ) at roots of unity from the companion matrix of h, then interpolates. In the degree-19 case for f, which three sets of evaluation points suffice for the interpolation lemma over arbitrary R? The lemma should deduce integrality of the coefficients of any monic degree-19 polynomial over Ω solely from integrality of its values at all roots of Xⁿ−1 for the indicated n.

**A.** Use the three orders n = 10, 12, 21.

**B.** Use the three orders n = 6, 16, 21.

**C.** Use the three orders n = 9, 10, 24.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use the three orders n = 6, 16, 21.

For the application, f(ζ) is a product of 19 eigenvalues of ζI − C, where C is the companion matrix of h and multiplicities count. Triangularization shows it is an eigenvalue of the 19th exterior power. This matrix is over R[ζ], so the value is integral over R. Now let A be the integral closure of R in Ω. At each maximal ideal of A, the reduced evaluation points include all roots of the reduced polynomials by reduction of their split factorizations. In residue characteristic p remove the p-parts of the three orders to get a,b,c, leaving them unchanged in characteristic zero. The number of distinct reduced points is a+b+c−gcd(a,b)−gcd(a,c)−gcd(b,c)+gcd(a,b,c), by inclusion-exclusion. For 6,16,21 this gives 21,22,20 in characteristics 2,3,7 and 38 otherwise. Subtract the known leading term and interpolate at 19 points with distinct reductions. The Vandermonde determinant is a local unit, so all coefficients lie in each localization of A, hence in A. The orders 9,10,24 give only 13 points in characteristic 2, and 10,12,21 give only 18 in characteristic 3. In each case take R = k[t] with k algebraically closed of that characteristic and let B be the monic product of the distinct linear factors for those points. Then X¹⁹ + B(X)/t takes integral values there but has the nonintegral coefficient 1/t, disproving that interpolation lemma.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `FATE-H_080` · `lc_r08_h79_integral_interpolation`

</details>
