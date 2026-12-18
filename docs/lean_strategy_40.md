# Lean 证明策略选择题 · 40 题

每题从一段证明进度出发，在三条策略中选出能满足局部目标的一条。题面和选项保留英文原文，顺序与[冻结题库](../outputs/lean_strategy/extension40/questions.jsonl)一致。作答后可以展开解析。模型盲测请按[实验说明](lean_strategy.md)单独生成匿名包。

题目改编自 Goedel 和 Leanstral 轨迹。[数据来源、署名与许可](lean_strategy.md#来源和回放)

**数论**　[Q01](#q01) · [Q04](#q04) · [Q10](#q10) · [Q32](#q32)

**分析**　[Q02](#q02)

**不等式**　[Q03](#q03) · [Q05](#q05) · [Q07](#q07) · [Q11](#q11) · [Q17](#q17) · [Q18](#q18) · [Q19](#q19) · [Q23](#q23) · [Q26](#q26) · [Q27](#q27) · [Q28](#q28) · [Q30](#q30) · [Q31](#q31) · [Q34](#q34) · [Q35](#q35) · [Q38](#q38)

**代数**　[Q06](#q06) · [Q08](#q08) · [Q14](#q14) · [Q39](#q39)

**线性代数**　[Q09](#q09)

**组合**　[Q12](#q12) · [Q15](#q15) · [Q16](#q16) · [Q20](#q20) · [Q22](#q22) · [Q24](#q24) · [Q25](#q25) · [Q29](#q29) · [Q40](#q40)

**几何**　[Q13](#q13) · [Q33](#q33)

**实分析**　[Q21](#q21)

**交换代数**　[Q36](#q36)

**拓扑**　[Q37](#q37)

## Q01

**数论**

Show that there are arbitrarily large integers N for which N,N+1,N+2 are all sums of two integer squares.

**已知进度**　Set N=2m². Then N=m²+m² and N+2=(m−1)²+(m+1)². For N+1 seek a polynomial identity in one integer parameter, with m even so that 2m²+1 is not 3 modulo 4.

**下一步**　Which substitution permits 2m²+1=P(n)²+Q(n)² for two fixed polynomials with integer coefficients and all positive integers n?

**A.** Set m=7n²+11n+2.

**B.** Set m=7n²+11n+6.

**C.** Set m=7n²+11n+12.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Set m=7n²+11n+6.

For constant 6 use P=m+7n+2 and Q=m−7n−9. Their squared sum is 2m²+1 by expansion, and m grows without bound. For necessity, the infinitely many evaluations give a polynomial identity. Center at t=n+11/14 so m=7t²+h with h=c−121/28 for constant c. Write (P,Q)=ut²+vt+w with rational vectors, since higher degrees cannot cancel in a sum of squares. The odd coefficients give u·v=v·w=0, while ‖u‖²=98, ‖w‖²=2h²+1. If v=0 the quadratic coefficient gives u·w=14h, which would require the rational determinant of u,w to have square 98, impossible. Thus v≠0 and w is parallel to u, so 2‖w‖² is a rational square since 2‖u‖²=196. Equivalently (28c−121)²+392 must be a square. At c=2 and 12 the values 4617 and 46617 lie strictly between 67² and 68², and 215² and 216² respectively.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_2000_a2` · `lc_r25_p393_middle_square_polynomials`

</details>

## Q02

**分析**

Fix an integer m&gt;0 and r&gt;0. Prove that for all sufficiently large n every vector in ℂᵐ with coordinates of modulus less than r is of the form (∑ zⱼᵏ)ₖ₌₁ᵐ for n complex numbers zⱼ of modulus one.

**已知进度**　Start with N=2m+1 equally spaced arguments θⱼ=2πj/N. All m power sums vanish. Introduce real controls hⱼ with ∑hⱼ=0. Instead of rotating one vertex per control, change θⱼ by ∑\_{a∈A} hⱼ₋ₐ, counting the listed offsets separately and reading indices modulo N.

**下一步**　Which choice makes the real derivative onto ℂᵐ at h=0 for every m? A neighborhood obtained this way can be added repeatedly, with another regular polygon to adjust the total number of vertices.

**A.** Use the offsets 0, 1, 9, 10, 18, 19.

**B.** Use the offsets 0, 7, 9, 10, 12, 19.

**C.** Use the offsets 0, 6, 7, 12, 13, 19.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use the offsets 0, 7, 9, 10, 12, 19.

With ζ=exp(2πi/N), the kth component is ik P(ζᵏ)∑ⱼ hⱼζ^(jk), P(X)=∑\_{a∈A} Xᵃ. The first m Fourier coordinates of a real mean-zero vector are arbitrary by conjugate symmetry. For the offsets containing 7 and 9, P has no odd-order zero. A primitive odd-order zero of order d requires φ(d)≤19. Any prime divisor p then has p−1≤19, and p^(e−1)(p−1)≤19 for pᵉ dividing d. Multiplying these totient factors leaves d=1,3,5,7,9,11,13,15,17,19,21,27. For each in ascending order form Φ\_d=(Xᵈ−1)/∏\_{e|d,e&lt;d}Φ\_e. The remainders of P by these monic polynomials are all nonzero. For the offsets containing 1 the polynomial is (1+X)(1+X⁹+X¹⁸), vanishing at a primitive 27th root. For those containing 6 it is (1+X⁷)(1+X⁶+X¹²), vanishing at a primitive ninth root. Take N equal to the indicated order to lose the first coordinate.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 337` · `lc_r28_g337_coupled_rotations`

</details>

## Q03

**不等式**

For 0 &lt; u &lt; √2 and v &gt; 0, prove that the minimum of (u−v)² + (√(2−u²)−9/v)² is 8.

**已知进度**　Write A=(u,√(2−u²)), B=(v,9/v) and B₀=(3,3). In the orthonormal frame along (1,1) and (1,−1), write A=√2(1−e,s) and B=3√2(1+h,w). Then 0≤e&lt;1−1/√2, s²=2e−e² and 1+h=√(1+w²). Equality in the proposed minimum occurs at e=w=0.

**下一步**　Seek a stability estimate by minimizing over the hyperbola first and fitting a polynomial lower bound to the remaining circle displacement. Which (a,b,c) permits |A−B|²≥8+|B−B₀|²+12[e/2+e²(a+be+ce²)/200] throughout the domain?

**A.** Fit with (a,b,c)=(87,−11,−60).

**B.** Fit with (a,b,c)=(86,−4,−60).

**C.** Fit with (a,b,c)=(86,−5,−48).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Fit with (a,b,c)=(86,−4,−60).

Subtract 8+|B−B₀|² and divide by 12. The result is (2+e)√(1+w²)−sw−2, whose minimum is √(4+2e+2e²)−2 at w=s/√(4+2e+2e²). Put T=(a+be+ce²)/200. Squaring the positive sides after adding 2 reduces the comparison for e&gt;0 to 7/4−(4+e)T−e²T²≥0. For (86,−4,−60) use 0&lt;T≤0.43. Expansion bounds the expression below by 0.03−0.35e+1.0351e²+0.3e³, positive since the quadratic has negative discriminant. For (87,−11,−60) set e=1/10, and for (86,−5,−48) set e=1/5. Substitution makes the expression strictly negative in each case. Take s=√(2e−e²) and the minimizing w above to obtain feasible counterexamples.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1984_b2` · `lc_r30_p232_diagonal_displacement`

</details>

## Q04

**数论**

Let d(x) be the decimal digit sum. For every k≥1 find an m for which exactly k positive integers solve x+d(x)=m.

**已知进度**　The possible generators lie close to m because the sum of the digits is at most nine times the number of digits. Targets near a large power of ten therefore restrict the search to a short interval. A way to build larger counts is to put two targets a,b on opposite sides of a decimal carry. This needs a+b≡7 modulo 9, making targets of residue 8 particularly useful. We first want to normalize any target a≥1 to that residue without changing its generator count.

**下一步**　Let t be the least nonnegative residue of 7−a modulo 9 and choose p from 1,…,9 with a+2p≡8 modulo 9. Read R from position t in a table indexed from zero, put n=(a+R+2)/9 and replace a by p·10ⁿ+a+p. Which table preserves the count for every a?

**A.** Use (828,793,929,894,760,815,951,916,980).

**B.** Use (918,883,749,984,850,905,771,916,872).

**C.** Use (738,973,839,804,940,905,861,934,962).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use (918,883,749,984,850,905,771,916,872).

All entries have the required residue. Only prefixes p and p−1 can occur, since n≥80, a+p&lt;10ⁿ and 9(n+1)&lt;10ⁿ. The first gives the old generators. In the second write x=p·10ⁿ−1−z. Complementing the n low digits gives z+d(z)=R. All such z give positive x and all three tables have a+2p≡8 by construction. For each R it suffices to test z from R−27 through R. In the table starting with 918 there are no hits. For R=980 take a=8 and z=958. For R=934 take a=9 and z=917. These are extra generators under the displayed substitution.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2075` · `lc_r27_g2075_generator_normalization`

</details>

## Q05

**不等式**

For positive a,b,c with sum 3 prove ∑cyc a√(2a)/(√(2a)+a√(a+b))≤3/2.

**已知进度**　Cancel √(2a) to get a/(1+tₐ) with tₐ=√(a(a+b)/2). At a=b=c all three radicals equal one.

**下一步**　Replace tₐ by the lower bound 2tₐ²Lₐ/(tₐ²+Lₐ²) and rotate. The choices agree at equality. For which choice is the sum after substitution at most 3/2 for all such triples?

**A.** Use Lₐ=(3a+2b+5c)/10.

**B.** Use Lₐ=(2a+5b+c)/8.

**C.** Use Lₐ=(3a+5b+2c)/10.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use Lₐ=(3a+5b+2c)/10.

The lower bound follows from (tₐ−Lₐ)²≥0. Start from arbitrary positive inputs and scale them to sum 3. Write s=∑a, Lₐ=l/d before rescaling. Set A=a(a+b)d²+2l², Dₐ=sA+6a(a+b)ld and Nₐ=aA. The new sum is ∑3Nₐ/Dₐ. For the coefficients (3,5,2) test F=∏Dₐ−2∑NₐD\_bD\_c. In each of the two substitutions (a,b,c)=(i+j+h,j+h,h) or (j+h,i+j+h,h) with i,j,h≥0, expansion gives 52 nonzero coefficients, the least being 24800. Cyclic rotation puts a minimum last, so these two cases suffice. For (2,5,1), F(5,2,3)=−74072002560. For (3,2,5), F(2,1,1)=−178176000. Use the indicated denominators d without cancellation.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1965` · `lc_r24_g1965_reciprocal_radical`

</details>

## Q06

**代数**

For real functions f,g,h on ℝ, suppose 2f(x)=h(x+1)+h(x−1) and 2g(x)=h(x+4)+h(x−4). Find an expression for h(x) in terms of f and g.

**已知进度**　Write hⱼ=h(x+2j). A sample at offset 2j+1 of f averages hⱼ,hⱼ₊₁, while one at offset 2j+4 of g averages hⱼ,hⱼ₊₄. Let F,G list the respective offsets from x.

**下一步**　Seek a linear reconstruction of h₀ that remains available after any one sample is lost. The coefficients may depend on the missing sample. Demand exact recovery on exact data and absolute error at most 9 when each retained sample has error at most 1. Which sampling plan works for every h?

**A.** Use F={−11,−9,−7,−5,−3,−1,5,9,11}, G={−8,−2,0,2,4,6,8}.

**B.** Use F={−13,−11,−7,−1,1,5,7,9,11}, G={−10,−6,−2,0,2,6,8}.

**C.** Use F={−7,−5,−1,3,5,7,9,11,13}, G={−8,−4,−2,2,6,8,10}.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use F={−13,−11,−7,−1,1,5,7,9,11}, G={−10,−6,−2,0,2,6,8}.

Along an odd closed walk from 0, alternately adding and subtracting the edge averages returns h₀, with error bounded by length. For F starting at −13 use the walks (0,−1,3,2,6,5,1,0) and (0,−1,−5,−6,−7,−3,1,0). Their only shared edges correspond to f at −1 and 1. When these respectively are missing use (0,1,5,4,3,2,6,5,1,0) and (0,−1,3,2,6,5,4,3,−1,0). For F starting at −7 omit g at 2 and assign h₋₇ through h₇ the values (0,7,0,−9,7,−7,−11,11,−5,3,−1,−1,3,−3,1). For F starting at −11 omit f at −1 and assign (0,1,1,−3,5,−3,3,13,−7,5,−5,−11,9,−7,0). Extend by zero elsewhere. Every retained average has magnitude at most one, so zero observations are compatible with both this h and its negative. The two possible target values differ by more than 18.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1977_a3` · `lc_r30_p162_missing_sample_noise`

</details>

## Q07

**不等式**

For positive a,b,c put Dₐ=a²+bc, p=a+b+c and C=a³+b³+c³. Prove the lower bound ∑cyc (a²+1)/Dₐ ≥ p(p²+9)/(6C).

**已知进度**　The numerator has two different degrees. Separate the constant part, where Cauchy gives ∑1/Dₐ≥9/∑Dₐ and hence at least 3p/(2C).

**下一步**　For the remaining part use ∑a²/Dₐ≥(∑aLₐ)²/∑DₐLₐ². Which cyclic choice guarantees the required p³/(6C) from this estimate alone?

**A.** Take Lₐ=a²+b²+bc.

**B.** Take Lₐ=a²+b²+2bc.

**C.** Take Lₐ=a²+2c²+bc.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Take Lₐ=a²+b²+bc.

For the constant part, 3C≥p∑a² by rearrangement, and ∑Dₐ≤2∑a². Test F=6C(∑aLₐ)²−p³∑DₐLₐ². With a²+b²+bc, in each of the two substitutions (a,b,c)=(i+j+h,j+h,h) or (j+h,i+j+h,h) with i,j,h≥0, expansion gives 52 nonzero coefficients with minimum 5. Cyclic rotation puts a minimum last, so these two cases suffice. For a²+2c²+bc, F(23,1,14)=−46696816504. For a²+b²+2bc, F(14,11,1)=−1568189416.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 223` · `lc_r24_g223_split_mixed_denominators`

</details>

## Q08

**代数**

Prove that every complex root z of 11z^10 + 10iz^9 + 10iz − 11 = 0 satisfies |z| = 1, where i² = −1.

**已知进度**　The equation reads 11(z¹⁰−1)+10iz(z⁸+1)=0. Put z=−iw and Sⱼ=w^(5+j)+w^(5−j), obtaining H=11S₅−10S₄. A reciprocal polynomial of this form can be tested on the unit circle by replacing Sⱼ/(2w⁵) by cos(jθ).

**下一步**　Seek a uniform root count by moving along a segment H+t∑ⱼ₌₀⁴ aⱼSⱼ, with 0≤t≤1. Each proposed endpoint at t=1 has ten distinct roots on the unit circle and leaves the value at w=1 unchanged. Which coefficient change keeps all roots on the circle throughout the segment?

**A.** Take (a₀,…,a₄)=(−16,−10,−9,16,19).

**B.** Take (a₀,…,a₄)=(−16,−12,−8,17,19).

**C.** Take (a₀,…,a₄)=(−9,−13,−3,8,17).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Take (a₀,…,a₄)=(−9,−13,−3,8,17).

Set X=cos θ and use Tⱼ(X)=cos(jθ). The quintic 11T₅−10T₄+t∑aⱼTⱼ has signs −,+,−,+,−,+ at −1,−3/4,−1/4,1/5,17/20,1 for both t=0 and t=1 with a₀=−9. Linearity preserves these signs, giving five distinct interior roots and hence ten unit roots. At t=1 the other two quintics have the same alternating signs at −1,−7/10,−3/10,0,1/2,1. Yet at t=1/2 twice the quintic has descending coefficients (352,−8,−376,−10,52,−8) for a₁=−10 and (352,−8,−372,−8,47,−9) for a₁=−12. Their discriminants, computed as the Sylvester determinant of the polynomial and its derivative divided by 352, are −720688216040275968 and −2607799492883836928 respectively. A negative discriminant precludes all real roots. A nonreal X yields roots of w²−2Xw+1 off the circle.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1989_a3` · `lc_r30_p282_reciprocal_pencil`

</details>

## Q09

**线性代数**

Show that every normal operator T on a finite-dimensional complex inner product space has a square root.

**已知进度**　In an orthonormal eigenbasis one can assign a square root to each eigenvalue. A uniform choice on each eigenspace gives a polynomial in T by interpolation.

**下一步**　Suppose T³⁰=I and put ζ=exp(2πi/30). For a unitary U let UTU⁻¹=ζ⁴Tʳ. Which choice of r guarantees for every such pair that one can choose a polynomial square root S of T with USU⁻¹=ζ²Sʳ?

**A.** Transport the root choices with r=19.

**B.** Transport the root choices with r=7.

**C.** Transport the root choices with r=13.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Transport the root choices with r=13.

Write η=exp(2πi/60). A polynomial root assigns S=ηˣ on the ζᵏ eigenspace, with x≡k modulo 30. Since USU⁻¹ is the same polynomial in ζ⁴Tʳ, choices must follow F(x)=rx+4 modulo 60 above the permutation F(k) modulo 30. Both lifts return together or both change sign, since r is odd. For r=13 the cycles modulo 30 have representatives 0,1,3,8 with lengths 12,12,3,3. To see this, modulo 6 the map adds 4 and modulo 5 it sends k to 3k+4, fixing 3 and cycling the other four residues. The two parity classes distinguish the representatives. Modulo 4 the map is the identity, so a return modulo 30 is a return modulo 60. Interpolate the resulting choices. To test either other rule, take T diagonal on all 30 distinct eigenvalues and U sending basis index k to F⁻¹(k) modulo 30. For r=19 the orbit of 7 goes through 17,27 back to 7 modulo 30, but F³(7)=37 modulo 60. For r=7 the orbit of 1 goes through 11,21 back to 1, but F³(1)=31 modulo 60. Neither orbit admits the required lift.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_7_11` · `lc_r26_r95_square_root_orbits`

</details>

## Q10

**数论**

Let c₀=1, c₁=0 and cⱼ₊₂=cⱼ₊₁+cⱼ. Let S consist of all finite sums of distinct indexed vectors vⱼ=(cⱼ,cⱼ₋₁), j≥1. Find a linear form whose membership in an open interval characterizes S among nonnegative lattice points.

**已知进度**　With φ=(1+√5)/2, the form y−x/φ maps vⱼ to (−1/φ)^(j−1), placing all sums in the strip −1&lt;y−x/φ&lt;φ. To simplify the converse, seek a smaller language of digits representing the same set S. Write the indicator bits from high index to low, extending by zeros indefinitely on the left and appending a single sentinel zero at index 0 on the right. Three consecutive bits at indices j+2,j+1,j with j≥1 can be exchanged between 100 and 011 without changing the vector.

**下一步**　For each occurrence of either triple, read the immediately preceding and following bits as a two-bit context, in that order. Require the triple to be 100 in one designated context and 011 in all other contexts. Which designation permits every vector of S to be represented with all occurrences simultaneously satisfying the rule?

**A.** Designate the context 01.

**B.** Designate the context 00.

**C.** Designate the context 11.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Designate the context 01.

Each vector has finitely many expansions since the coordinate sum of vⱼ tends to infinity. Maximize the number of transitions between adjacent bits including the boundaries, then maximize the number of ones. In context ab the transition count of 100 minus that of 011 is 2(b−a). A tie favors 011 by the second criterion, proving the rule for 01. For 00 use (6,4). Its complete list of expansions ignoring leading zeros is 11011,11100,100011,100100. Violations in these words including boundary padding are respectively 00110,11000,00110,01001. For 11 use (23,15), whose expansions are 10110111,10111001,11000111,11001001,100000111,100001001. Violations respectively are 10111,10111,11000,01001,01000,01000. Verify completeness by enumerating the 2⁶ and 2⁹ masks and adding their vectors, since v₇=(8,5) and v₁₀=(34,21) already exceed the respective targets.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 457` · `lc_r28_g457_digit_context`

</details>

## Q11

**不等式**

For positive a,b,c prove ∑cyc [a(a+b)/(b²+ca)]^(1/4) ≤ (1/2)∑cyc (a+b)/c.

**已知进度**　Let Uₐ=a(a+b)/(b²+ca). Four-term AM–GM gives Uₐ^(1/4)≤(3tₐ+Uₐ/tₐ³)/4. A cyclic rule for tₐ that sums to three leaves a fixed budget for the reciprocal cubes.

**下一步**　Take tₐ=3(ua+vb+wc)/((u+v+w)(a+b+c)). Which rule keeps the sum of the three upper bounds within the target for every positive triple?

**A.** Take (u,v,w)=(2,3,3).

**B.** Take (u,v,w)=(2,1,3).

**C.** Take (u,v,w)=(2,5,1).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Take (u,v,w)=(2,1,3).

Set s=∑a, q=∑ab, r=abc, L=3(ua+vb+wc), J=(u+v+w)s, E=b²+ca. Write Nₐ=3L⁴E+a(a+b)J⁴ and Dₐ=L³EJ. Thus Nₐ/Dₐ=3tₐ+Uₐ/tₐ³. Test 2(sq−3r)∏Dₐ−r∑NₐD\_bD\_c. Rotate to make c smallest. For (2,1,3), substitute (i+j+h,j+h,h) and also its swap of the first two entries. For nonnegative i,j,h each resulting expansion has 243 nonzero coefficients, with least coefficients 918330048 and 1836660096, respectively. At (1,5000,10) the test polynomial is negative for both (2,3,3) and (2,5,1) by direct integer substitution.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2719` · `lc_r29_g2719_fourth_root_tangents`

</details>

## Q12

**组合**

Prove that every maximal intersecting family of subsets of a finite nonempty set contains half its subsets. Here each member must also intersect itself.

**已知进度**　A maximal family contains one member of every complementary pair. Indeed an omitted nonempty set has a disjoint witness in the family, whose superset, the complement, belongs by maximality. The full set belongs as well. For a constructive version on nine points, choose one side of each pair by a cyclic score.

**下一步**　Label points modulo 9 and let xᵢ be 1 on a set and −1 off it. Select sets with positive score 4∑xᵢ + ∑xᵢxᵢ₊₁xᵢ₊₂ + ∑xᵢxᵢ₊₁xᵢ₊ₖ, summing over all i. Which choice guarantees a maximal intersecting family?

**A.** Use the offset k=5.

**B.** Use the offset k=4.

**C.** Use the offset k=3.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use the offset k=3.

Each cubic sum is 9 minus twice the number of negative products. Those two counts have the same parity since each point occurs three times per sum. Thus the score is 2 modulo 4 and negates under complementation. For k=3, flipping x₀ from −1 to 1 changes the score by 8 plus twice the sum of the six pair products indexed by 12,18,78,13,28,67. On the triangle 1,2,8 at least one product is positive, so the change is nonnegative. Rotation gives upward closure. Two disjoint selected sets would force one and its complement to be selected, impossible. Selecting one per pair also gives maximality. For k=4 start with signs (−,+,−,+,−,+,−,+,−), and for k=5 with (−,+,−,+,+,−,−,+,−). In both cases the score drops from 2 to −2 when x₀ is raised. The original set and the complement of the enlarged set are disjoint selected members.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1964_b2` · `lc_r25_p27_cyclic_completion`

</details>

## Q13

**几何**

Order any finite set of at least three planar points, no three collinear, so that every consecutive triple forms an acute angle at its middle point.

**已知进度**　At an endpoint A consider each unvisited B. Put r=|AB| and let d,e be the two smallest distances from B to the other unvisited points, with d=e if there is only one. Replace e by min(e,2d). Take a B maximizing 100r²+u d²+v e² and allow arbitrary ties. Append a sole remaining point automatically.

**下一步**　Which weights guarantee, at every step from an arbitrary start, that the chosen B forms an acute angle ABC for every possible successor C?

**A.** Use (u,v)=(42,33).

**B.** Use (u,v)=(57,28).

**C.** Use (u,v)=(73,21).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use (u,v)=(57,28).

Use e for the capped distance. If C violates acuteness, set h=|BC|. Then |AC|²≥r²+h². When e≤h the comparison already excludes B since u+v&lt;100. Otherwise C is the unique nearest to B, and every other remaining point except B is at least e−h from C. For e≤2h both neighbor distances at C are thus ≥e−h. With t=e/h, the excess of B's score over C's divided by h² is at most u+vt²−100−(u+v)(t−1)², whose maximum is u+v+v²/u−100&lt;0 for (57,28). For either other choice u+v+v²/u exceeds 100, with t=1+v/u strictly between 1 and 2. Take A=(−R,0), B=(0,0), C=(0,1), D=(−ε,t), E=(−2ε,t+ε), ε=R^(−1/2). As R grows the two distances used at B tend to 1,t and those at C to t−1,t−1. The limiting excess over C is the positive maximum above. D and E each lose an unbounded amount relative to 100R² with bounded neighbor terms. Thus B wins strictly but ABC is right. Perturb D,E generically and sufficiently little to ensure no collinear triple while preserving the strict score comparisons.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 1519` · `lc_r28_t1519_two_neighbor_score`

</details>

## Q14

**代数**

Let f be real-valued on ℤ². At each lattice site its value is the average of its four horizontal and vertical neighbors. Suppose f(2i,2j)=0 for every (i,j)≠(0,0). Prove f(0,0)=0.

**已知进度**　Let g(i,j)=f(2i,2j). Eliminating mixed parities gives a relation K\*g=0 and all its translates. The stencil K has central weight 132, weight −32 on the four unit axial neighbors, 1 on the four axial sites at distance two and −2 on the four unit diagonals. We can therefore use linear combinations of these relations to recover g(0,0) with fewer zero observations.

**下一步**　Use translates centered at |i|+|j|≤2. Withhold g(0,0), all sign variants of (0,2),(2,0),(0,3),(3,0), and all sign variants of two more indicated sites. Which choice still allows a linear combination having a nonzero coefficient at the origin and zero coefficients at all other withheld sites?

**A.** Withhold (0,4) and (3,1).

**B.** Withhold (1,3) and (2,2).

**C.** Withhold (1,3) and (3,1).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Withhold (1,3) and (3,1).

To verify the stencil, with unit shifts x,y set U=x+x⁻¹,V=y+y⁻¹. The product of the four factors 4±U±V kills f by harmonicity and expands to K in shifts x²,y². Sign reflections may be averaged since they preserve the central coefficient and the withheld set. Write the coefficients on the translate centers (0,0),(0,1),(1,0),(0,2),(1,1),(2,0) and their sign variants as c,u,v,A,B,C. Vanishing at the axial sites of distance three forces u=32A, v=32C. Distance two then requires c−892A−4B=c−892C−4B=0, so A=C. At (0,4),(1,3),(2,2),(3,1) the coefficients respectively are A, B−2A, A−2B+C, B−2C. With (1,3),(3,1) choose A=C=1, B=2, c=900. The central coefficient is 132c−64(u+v)+2(A+C)−8B=114692. Either other pair forces all six coefficients zero.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1558` · `lc_r28_g1558_reflection_stencil`

</details>

## Q15

**组合**

Show that among n-digit words over 1,…,9 the number containing 1998 as a subsequence is 1 modulo 8 for every n≥5.

**已知进度**　Greedily track how many of 1998 have been matched. We can prove the claim at large n by partitioning the words into buckets and showing that in each bucket the words failing to finish contribute a multiple of eight. The total number of words is 9ⁿ.

**下一步**　Assign the nine digits distinct weights 1,…,9. A bucket records the sum of weights modulo 8. Which assignment of weights to digits (1,9,8), with the other weights distributed arbitrarily, ensures bucketwise cancellation of the unfinished words for every n≥9?

**A.** Assign (1,3,5).

**B.** Assign (1,3,7).

**C.** Assign (1,5,7).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Assign (1,3,7).

Write w for the four weights in pattern order, repeating the middle one. Start D[0,0]=1 and all other entries zero for prefix states j=0,…,3 and bucket k modulo eight. Update simultaneously modulo eight to ∑\_{s=1}^9 D[j,k−s]−D[j,k−wⱼ]+D[j−1,k−wⱼ₋₁], omitting the last term for j=0. This counts the nonadvancing digits and the unique advancing digit from the preceding state. With (1,3,7) all 32 entries vanish after nine steps and stay zero. With either other assignment the totals over states at step nine are (0,0,0,4,0,0,0,4). For completeness the original unbucketed count of unfinished words is ∑\_{j=0}^3 binom(n,j)8^(n−j), by choosing the advancing positions.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 766` · `lc_r31_t766_subsequence_checksum`

</details>

## Q16

**组合**

Five integers x₀,…,x₄ of positive total are arranged cyclically. At a negative entry xᵢ, replace it by −xᵢ and add its old value to each neighbor. Prove every play terminates.

**已知进度**　Write xᵢ=Hᵢ−Hᵢ₋₁ on the integer line with Hᵢ₊₅=Hᵢ+S, where S=∑xᵢ&gt;0. Firing i swaps Hᵢ₋₁ and Hᵢ and all their translates. Center the periodic values 5Hᵢ−iS by subtracting their mean over five sites, calling the results Yᵢ. Put Q=∑Yᵢ².

**下一步**　Over all 120 permutations π of the five positions, take E=∑π(∑ᵢ wᵢY\_{π(i)})⁴−160000Q². Which weights make E bounded below and strictly decreasing for every legal move?

**A.** Take w=(−8,−6,3,4,7).

**B.** Take w=(−7,−7,2,6,6).

**C.** Take w=(−8,−5,0,6,7).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Take w=(−8,−5,0,6,7).

On ∑Y=0 the symmetric quartic is A Q²+B∑Yᵢ⁴ by the elementary symmetric polynomial theorem. Before subtracting 160000Q² its coefficients for the three vectors in order of increasing absolute value of the second entry are (675684,−553860), (692964,−597060), (736164,−705060). Verify by summing (w\_{π(1)}−w\_{π(2)})⁴ and (w\_{π(1)}+w\_{π(2)}−w\_{π(3)}−w\_{π(4)})⁴ over permutations to obtain 4A+2B and 16A+4B before subtraction. Now subtract 160000 from each first coefficient. A legal move changes the pair t±z into t±(z−S) up to ordering, with 2z&gt;S. The energy as a polynomial in z has quadratic coefficient 4A Q₀+12B t² and quartic coefficient 4A+2B, where Q₀ is Q at z=0 and Q₀≥10t²/3. For second entry −5, A+9B/10&gt;0 and 4A+2B&gt;0. Shrinking |z| strictly lowers energy. Averaging a largest and smallest coordinate repeatedly tends to zero since Q drops by half their squared difference, so E≥0. The centered coordinates have bounded denominator, ensuring termination. For either other vector take S=1 and H₀,…,H₄=(3N+1,3N,−2N,−2N,−2N). Fire 1. Then z=3 shrinks to 2, t=15N+O(1) and Q₀/t² tends to 10/3. Since A+9B/10&lt;0, the quadratic coefficient tends to minus infinity and E increases for all sufficiently large integers N.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 2019` · `lc_r28_t2019_lifted_quartic`

</details>

## Q17

**不等式**

For positive a,b,c prove ∑cyc a/(a+√((a+b)(a+c))) ≤ ∑cyc (2a²+ab)/(b+√(ca)+c)².

**已知进度**　Both sides equal 1 at the symmetric point. To separate them at 1, use √((a+b)(a+c))≥a+√(bc) on the left and √(ca)≤(c+a)/2 on the right.

**下一步**　Set Hₐ=2a²+ab and Dₐ=a+2b+3c. For the right side use Cauchy to give the lower bound 4(∑HₐWₐ)²/∑HₐDₐ²Wₐ². Which cyclic assignment keeps it at least 1?

**A.** Associate Wₐ=b²+bc+c² to the term.

**B.** Associate Wₐ=a²+ac+c² to the term.

**C.** Associate Wₐ=a²+ab+b² to the term.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Associate Wₐ=a²+ab+b² to the term.

For x=√(bc)/a and cyclic y,z, xyz=1. Clearing ∑1/(2+x)≤1 gives xy+yz+zx≥3. For the other side test F=4(∑HₐWₐ)²−∑HₐDₐ²Wₐ². When W uses a,b, in each of the two substitutions (a,b,c)=(i+j+h,j+h,h) or (j+h,i+j+h,h) with i,j,h≥0, expansion gives 42 nonzero coefficients with minimum 14. Cyclic rotation puts a minimum last, so these two cases suffice. For the a,c assignment F(2,1,2)=−48. For b,c it gives F(2,1,1)=−3897.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter1 · row 1170` · `lc_r24_t1170_cyclic_root_bridge`

</details>

## Q18

**不等式**

For triangle sides a,b,c and internal angle bisectors ℓₐ,ℓ\_b,ℓ\_c prove 2(ab+bc+ca)−a²−b²−c² ≥ (4/3)∑cyc ℓ\_bℓ\_c.

**已知进度**　We have ℓₐ²=Nₐ/Dₐ with Dₐ=(b+c)² and Nₐ=bc(Dₐ−a²). For positive cyclic weights U replace each 2ℓ\_bℓ\_c by the upper bound ℓ\_b² U\_c/U\_b + ℓ\_c² U\_b/U\_c.

**下一步**　Which cyclic rule makes the sum of these upper bounds at most (3/2)[2(ab+bc+ca)−a²−b²−c²] on every triangle?

**A.** Use Uₐ=bc(2a+b+c).

**B.** Use Uₐ=bc(3a+b+c).

**C.** Use Uₐ=bc(2a+b+2c).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use Uₐ=bc(2a+b+c).

Let T=2(ab+bc+ca)−a²−b²−c². Test F=3T∏(DₐUₐ)−2∑Nₐ(U\_b+U\_c)D\_bU\_bD\_cU\_c. Substitute (a,b,c)=(y+z,z+x,x+y). For bc(2a+b+c) symmetry allows sorting x,y,z as (i+j+h,j+h,h) with i,j,h≥0. There are 162 nonzero coefficients, the least 48. For bc(3a+b+c) the value is −1358954496 at (x,y,z)=(1,1,3). For bc(2a+b+2c) it is −3005763820506316800 at (1,13,3).

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3031` · `lc_r31_g3031_bisector_product_cost`

</details>

## Q19

**不等式**

For triangle sides a,b,c, prove ∑cyc 1/(a²+bc) ≥ [2(a+b+c)²/(3(a²+b²+c²))]∑cyc 1/(b+c)².

**已知进度**　Write s=a+b+c, S=a²+b²+c² and Dₐ=a²+bc. A direct lower estimate on each reciprocal would have to account for the different missing sides. Instead apply Cauchy once with three weights.

**下一步**　Use (∑wₐ)²/∑Dₐwₐ² as the lower bound on the left, extending wₐ cyclically. Which choice of coefficients in wₐ=u a²+v(b²+c²)+j a(b+c)+k bc suffices on every nondegenerate triangle?

**A.** Take (u,v,j,k)=(1,2,0,−1).

**B.** Take (u,v,j,k)=(1,2,2,1).

**C.** Take (u,v,j,k)=(1,2,−1,−2).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Take (u,v,j,k)=(1,2,0,−1).

Put Eₐ=(b+c)². The test after clearing is F=3S(∑wₐ)²∏Eₐ−2s²(∑Dₐwₐ²)(∑E\_b E\_c). Substitute (a,b,c)=(y+z,z+x,x+y). For (1,2,0,−1) the weights are positive and the gap is symmetric. With (x,y,z)=(i+j+h,j+h,h), i,j,h≥0, expansion gives 87 nonzero coefficients, the least 216. All triangles are covered by permutation. For (1,2,−1,−2) the gap is −393050592 at (x,y,z)=(3,2,3). For (1,2,2,1) it is −145404445558579200 at (15,1,15).

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2851` · `lc_r29_g2851_triangle_reciprocals`

</details>

## Q20

**组合**

Prove that a simple graph on 2004 vertices with maximum degree at most five has a two-coloring cutting at least three fifths of its edges.

**已知进度**　Maximize the number of cut edges and then optimize a second statistic. For degree d and same-color count s write c=d−s. The primary optimum forces c≥s. The desired estimate is ∑(2c−3s)≥0, leaving vertices with c=s as potential deficits.

**下一步**　To use only local comparisons, repeatedly flip any one vertex increasing the lexicographic pair (number of cut edges, ∑ᵥ(sᵥ²−a\_{dᵥ}sᵥ−1\_{dᵥ≥4, sᵥ=0})). Which coefficients guarantee the bound at every stopping point from any start? Here 1 denotes an indicator. The entries are in degree order 1 through 5, and isolates contribute zero.

**A.** Use the vector (1,2,2,3,3).

**B.** Use the vector (1,3,1,3,3).

**C.** Use the vector (1,1,3,3,3).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use the vector (1,2,2,3,3).

Put w(d,s)=2s+1−a\_d+1\_{d≥4, s=0}. Flipping a tie v changes the secondary score by the sum of w(d,s) over opposite neighbors minus the sum of w(d,s−1) over same-color neighbors. With (1,2,2,3,3) the latter summands are nonpositive since s≤⌊d/2⌋. Write R=max(2c−3s,0). For each c&gt;0, w≥1−R/c by substitution for d=1,…,5 and s≤⌊d/2⌋. Hence the cut neighbors of a tie collectively supply at least c(v) if each pays R/c per incident cut edge to a tie. This covers all deficits. For (1,1,3,3,3) take a red 4-cycle and four blue vertices matched into two pairs. Join blue vertex i to red i and i+1 modulo four. Red ties have secondary change zero since w(3,1)=w(4,1)=0. Blue has c&gt;s. Only 8 of 14 edges cross. For (1,3,1,3,3) begin with K₃,₃ colored by sides. Give each of its six vertices two private same-color leaves. Match the six red leaves to the six blue leaves. The old vertices have c=3,s=2, and the leaves are ties with w(2,1)=w(5,1)=0 in the flip test. Only 15 of 27 edges cross. Pad either graph by isolates. Strict lexicographic improvement terminates by finiteness.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 4265` · `lc_r28_g4265_secondary_cut_energy`

</details>

## Q21

**实分析**

Find a discontinuous real function f on ℝ such that f(x+h)−f(x−h) tends to zero as h tends to zero for every real x.

**已知进度**　For an indicator function the two reflected values must eventually agree at every center. A set of isolated spikes accumulating only at zero leaves a single center to check.

**下一步**　Put a spike at each reciprocal of a nonzero integer of the form a²−db² with a,b integers. Which parameter makes the indicator satisfy the required limit everywhere?

**A.** Use the norm form with d=85.

**B.** Use the norm form with d=505.

**C.** Use the norm form with d=305.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use the norm form with d=85.

The points 1/n² force discontinuity at zero since zero is excluded. Away from zero every sufficiently small punctured neighborhood misses the support. For d=85 we have 378²−85·41²=−1. Multiplying a+b√85 by 378+41√85 multiplies its norm by −1, giving exact reflection symmetry. For 305 and 505 the positive units u=489+28√305 and u=809+36√505 respectively have norm 1. If an integral expression z=a+b√d had norm −1, choose its sign positive and multiply by a power of u to place it between 1 and u. Replacing it by u/z if larger than √u gives another integral expression of norm −1 with 1≤z≤√u, since the reciprocals of units are integral in this ring. Its coefficient b=(z+1/z)/(2√d) satisfies 0&lt;b≤(√u+1)/(2√d)&lt;1 in both cases, impossible. Neither form represents −5^(2k) for any k≥1, because divisibility by 25 forces first 5∣a and then 5∣b as d contains exactly one factor of 5, reducing to norm −1 by descent. Thus the positive spikes at 5^(−2k) lack reflected partners arbitrarily near zero.

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_4_1a` · `lc_r26_r24_reflected_norms`

</details>

## Q22

**组合**

On an n×n board modulo m=k+1, a move adds one to a whole row or column. Prove that any board reachable from zero can be returned to zero in at most nk moves.

**已知进度**　A reachable entry is the sum modulo m of its row count and column count. Negating these counts gives a return plan with row counts rᵢ and column counts cⱼ represented in {0,…,m−1}. Let C(t)=∑ᵢ[(rᵢ+t) mod m]+∑ⱼ[(cⱼ−t) mod m]. We can reduce the search to shifts at which a row count vanishes. List these distinct residues tᵢ in cyclic increasing order, with dᵢ the positive distance to the next one, taking dᵢ=m for a singleton list.

**下一步**　To prove the bound by averaging just these plans, weight C(tᵢ) by wᵢ and divide the sum by m. Which choice guarantees an average at most nk for every return plan?

**A.** Use wᵢ=(dᵢ₋₁+dᵢ)/2, splitting each gap equally.

**B.** Use wᵢ=dᵢ₋₁, assigning each gap to its terminal shift.

**C.** Use wᵢ=dᵢ, assigning each gap to its initial shift.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use wᵢ=dᵢ, assigning each gap to its initial shift.

The linear increments of rows and columns cancel. A downward jump requires a row to wrap, so C(tᵢ) is at most every cost from tᵢ through tᵢ+dᵢ−1. The initial weighting is therefore bounded by the full mean n(m−1). Take m=5,n=3 and rows (0,1,2), giving shifts (0,3,4) with gaps (3,1,1). For columns (0,1,2) costs are (6,16,11), so the terminal weighting gives 65/5&gt;12. For columns (1,2,2) costs are (8,18,13), so splitting gives 65/5&gt;12. Both plans return the reachable board with entries −rᵢ−cⱼ modulo five.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1803` · `lc_r27_g1803_wrap_quadrature`

</details>

## Q23

**不等式**

For positive integers m,n and 0≤aᵢⱼ≤1, with 1≤i≤n and 1≤j≤mi, prove (∑ᵢ∑ⱼ aᵢⱼ/i)²≤2m∑ᵢ∑ⱼ aᵢⱼ.

**已知进度**　The average xᵢ of row i lies in [0,1]. Set S=∑xᵢ and I\_d=∑\_{i=1}^{n−d}(1−xᵢ)xᵢ₊d, taking empty sums as zero. Expanding gives 2∑i xᵢ−S²=S+∑xᵢ(1−xᵢ)+2∑\_{d≥1}I\_d. This identifies the loss from placing mass in later rows.

**下一步**　To quantify that loss using only nearby rows, replace 2∑\_{d≥1}I\_d in the identity by a lower bound (1/2)∑\_{d=2}^9 c\_d I\_d. Which weighting works for all n and all row averages?

**A.** Assign (c₂,…,c₉)=(3,2,2,8,4,8,0,3).

**B.** Assign (c₂,…,c₉)=(2,3,0,2,8,4,3,8).

**C.** Assign (c₂,…,c₉)=(2,8,3,2,3,0,8,4).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Assign (c₂,…,c₉)=(2,3,0,2,8,4,3,8).

The difference 4∑I\_d−∑c\_d I\_d is affine in each variable separately, so test binary words. Strip leading ones and trailing zeros for free. If at least eight ones remain, delete the first zero. This loses at least 32 units from 4∑I\_d and at most ∑c\_d=30 on the weighted side, leaving all other pair distances unchanged. Similarly delete the last one if at least eight zeros remain. For (2,3,0,2,8,4,3,8) the minimum on the remaining nonempty trimmed words is nonnegative. Reproduce by looping over a,b from 1 to 7 and all choices of a−1 positions among the a+b−2 interior positions for zeros, with first bit zero, last bit one and other bits one. For each word sum 4−c\_{j−i} over zero-one pairs i&lt;j, extending c by zero, and check all 3431 sums are nonnegative. For (2,8,3,2,3,0,8,4) use the word 0011100011, giving 16 pairs and counts (4,4,2,0,0,1,2,1) at distances 2 through 9. For (3,2,2,8,4,8,0,3) use 0000011111, giving 25 pairs and counts (2,3,4,5,4,3,2,1). The weighted sums are 66 and 103, exceeding 64 and 100.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1978_b6` · `lc_r30_p180_weighted_inversions`

</details>

## Q24

**组合**

On a circle of 1985 signs there are fewer than 662 minus signs. Show there is a starting position from which every nonempty partial sum up to one full turn is positive in both directions, including the starting sign each time.

**已知进度**　Start a cyclic scan just after a minimum of the running sum and pair each minus with the most recent unmatched plus. The T=1985−2m surviving pluses, where m counts minuses, split the circle into blocks +Dⱼ. Each Dⱼ is balanced with nonnegative prefix sums. Every survivor is good forward. To select one good backward too, give each block a charge cⱼ at most the number of pluses in Dⱼ. Since T&gt;m, the cycle lemma gives a survivor i for which ∑(1−cⱼ)&gt;0 over every nonempty sequence of up to T blocks immediately preceding i.

**下一步**　Number positions u in each Dⱼ from zero. Count its plus signs toward cⱼ except when the sign at position u−sᵣ exists in that same word and is minus, where r=u mod 3. Which triple of lags guarantees that every survivor selected by the sum test works?

**A.** Use (s₀,s₁,s₂)=(2,3,1).

**B.** Use (s₀,s₁,s₂)=(2,1,3).

**C.** Use (s₀,s₁,s₂)=(3,1,2).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use (s₀,s₁,s₂)=(2,1,3).

For (2,1,3) the residues r−sᵣ are distinct. Exempted pluses in any prefix therefore have distinct earlier minuses, so every prefix height is at most the charge. In the backward scan one enters D at distance d blocks with sum d. Its suffixes lose at most its maximum prefix height, and the sum test gives c&lt;d there. For (2,3,1) use a single nonempty word D=+−++−− with charge 1 and height 2. For (3,1,2) use D=+++−++−−−− with charge 3 and height 4. Fill the remaining circle with singleton plus blocks, starting the original scan at the leading plus of +D. Choose the survivor c+1 blocks after +D. It passes the sum test because every preceding segment containing the charged block has length at least c+1. Scanning backward through the suffix after maximum height then gives zero.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1654` · `lc_r27_g1654_excursion_charges`

</details>

## Q25

**组合**

Let n be a nonnegative integer. A function f from {0,1}ⁿ to {0,1} satisfies f(1−x)=1−f(x), and replacing any one coordinate of x by f(x) leaves its value unchanged. Prove that f can be built from projections by composing ternary majority operations.

**已知进度**　The update condition is equivalent to monotonicity. If f(x)=1, we can turn any sequence of zero coordinates into ones without changing the answer. Conversely, monotonicity permits each update toward the answer. Thus the class in question consists of the monotone self-dual Boolean functions. For n≥10, write the first nine coordinate indices modulo 9. Form gᵢ by substituting a ternary majority of other coordinates for xᵢ in f. Each gᵢ remains monotone and self-dual and ignores xᵢ, so induction applies to it and to ordinary nine-way majority.

**下一步**　For i with residue r modulo 3, take the majority of coordinates at offsets 1+r, 3+sᵣ and 7 from i. Which (s₀,s₁,s₂) makes the majority of the nine gᵢ equal f on all inputs for every such f?

**A.** Use the offset order (1,3,2).

**B.** Use the offset order (1,2,3).

**C.** Use the offset order (2,3,1).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use the offset order (2,3,1).

When f(x)=0 only an upward substitution can change the answer. Complementation handles f(x)=1. For (2,3,1) the counts of nine-bit strings having 0 through 4 upward substitutions are 27,84,186,164,51, totaling 512. To reproduce, for each mask from 0 to 511 let xᵢ be bit i. For each i=0,…,8 add 1−xᵢ if the sum of bits at the three indicated offsets modulo 9 is at least two. Tally the resulting total. For (1,2,3) use 101100100 in increasing index order, and for (1,3,2) use 011011000. Both strings have exactly four ones and all five zeros move up under their respective substitutions. Taking f to be majority on these coordinates makes the reconstruction return one in place of zero.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1583` · `lc_r27_g1583_majority_substitutions`

</details>

## Q26

**不等式**

Let a,b,c,d be positive with P=(a+b)(b+c)(c+d)(d+a)=1. Prove (abcd)² ∏cyc(2a+b+c)≤1/16.

**已知进度**　By homogeneity the target without normalization is 16(abcd)²∏cyc(2a+b+c)≤P³. Factor the ratio of the two sides into four cyclic rotations of 2(2a+b+c)M/P. Each proposed cubic M has product (abcd)²P over its rotations.

**下一步**　Which factorization allows AM–GM to finish directly, i.e. keeps ∑cyc 2(2a+b+c)M at most 4P for every positive quadruple?

**A.** Use M=cd(a+b).

**B.** Use M=bd(a+b).

**C.** Use M=bc(d+a).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use M=cd(a+b).

Let F=4P−2∑cyc(2a+b+c)M. For cd(a+b), rotate d to be a smallest variable. Set d=h, and assign the remaining entries from X=i+j+k+h, Y=j+k+h, Z=k+h, for nonnegative gaps. In lexicographic order XYZ,XZY,YXZ,YZX,ZXY,ZYX, multiply F by (i+j+k) to powers 0,0,1,0,1,0 respectively. The expansions have 23,27,38,27,38,23 nonzero coefficients with minima 2,4,2,4,2,2. When i+j+k=0 the original gap vanishes. For bc(d+a) the gap is −8 at (1,1,4,3) and for bd(a+b) it is −4 at (1,1,1,2).

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 4342` · `lc_r29_g4342_product_to_cyclic_sum`

</details>

## Q27

**不等式**

For x,y,z&gt;0 with x+y+z=1 and an integer k≥0 prove ∑cyc x^(k+2)/(x^(k+1)+y^k+z^k) ≥ 1/7.

**已知进度**　For k=0 the denominators x+2 sum to 7, so Cauchy suffices. Now take k≥1 and write Uₓ=x^k, Dₓ=xUₓ+Uᵧ+U\_z.

**下一步**　Apply Cauchy to obtain (∑xUₓLₓ)²/∑UₓDₓLₓ². Which cyclic choice of a linear factor guarantees this bound reaches 1/7 for every k≥1?

**A.** Take Lₓ=y+2z.

**B.** Take Lₓ=x+5z.

**C.** Take Lₓ=x+2z.

<details>
<summary>查看优选、证明和反例</summary>

**C**　Take Lₓ=x+2z.

Use an arbitrary triple a,b,c normalized by its sum s, and let A=a^(k−1), B=b^(k−1), C=c^(k−1). Up to common scale take Uₐ=aA and Lₐ=a+2c. Test F=7(∑aUₐLₐ)²−s∑Uₐ[aUₐ+s(U\_b+U\_c)]Lₐ². Rotate to make c smallest. Write (a,b,c)=(i+j+h,j+h,h) and (A,B,C)=(u+v+w,v+w,w) with all parameters nonnegative, or exchange the first two entries in both triples. This covers all cases by monotonicity. Each expansion has 163 nonzero coefficients with minima 5 and 6 respectively. At k=1 with Lₐ=b+2c one gets F(1,1,4)=−27. With Lₐ=a+5c one gets F(1,12,5)=−338567.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3967` · `lc_r24_g3967_power_sorted_projection`

</details>

## Q28

**不等式**

For positive a,b,c prove 15√(abc)(√a+√b+√c)+(a+b+c)²≥18√(3abc(a+b+c)).

**已知进度**　Put x=√a, y=√b, z=√c, s=x+y+z, S=x²+y²+z², q=xy+yz+zx and r=xyz. The left side is 15rs+S². It suffices to majorize √(3S) by (3S/t+t)/2 for some t&gt;0.

**下一步**　Choose t=9[(uS+vq)s+3wr]/[(3u+3v+w)s²]. Which parameters let this AM–GM bound prove the inequality uniformly?

**A.** Use (u,v,w)=(3,−2,1).

**B.** Use (u,v,w)=(2,−1,1).

**C.** Use (u,v,w)=(5,−1,−4).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use (u,v,w)=(2,−1,1).

For (2,−1,1) the numerator L and denominator J of t are positive since S≥q. Expand F=LJ(15rs+S²)−9r(3SJ²+L²) at (x,y,z)=(i+j+h,j+h,h). It is symmetric before substitution, and after substitution all 52 nonzero coefficients are positive, with minimum 72. Nonnegative gaps cover the ordered region. At (x,y,z)=(2,1,1) the positive choices of t given by (5,−1,−4) and (3,−2,1) yield F=−71712 and −17928 respectively.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 853` · `lc_r29_g853_symmetric_root_majorant`

</details>

## Q29

**组合**

A bijection f of the integers satisfies |f(i)−i|≤k for a positive integer k. Prove it is a finite composition of bijections each moving every integer by at most one.

**已知进度**　Sorting the list f(i) into increasing order would leave a translation, which is a composition of unit shifts. In a sweep, visit all twelve residue classes modulo 12 in a fixed order. At class r, simultaneously compare positions i and i+1 for every i≡r, exchanging inverted pairs. Each visit is an allowed bijection on positions.

**下一步**　Which schedule sorts every such list in at most k+1 sweeps for every k≥1? Each sweep uses the same order.

**A.** Visit 5,4,8,0,9,3,10,1,7,6,2,11.

**B.** Visit 2,1,7,5,3,10,9,8,6,4,11,0.

**C.** Visit 11,10,5,4,6,1,0,3,7,2,8,9.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Visit 2,1,7,5,3,10,9,8,6,4,11,0.

Threshold at t, using one for f(i)≥t. Only [t−k,t+k) can be mixed. For a fixed number of ones the slowest arrangement has all ones first, since every comparator preserves domination by counts of ones in each prefix (at its cut the new prefix count is the maximum of the previous left count and the previous right count minus one). For a ones followed by b zeros, label each kind from the interface outward. Crossing (i,j) waits for (i−1,j) and (i,j−1) when present, then takes the next available comparison. The comparison site is the initial interface site plus j−i. The last crossing therefore needs one sweep plus the largest number of drops in visit rank along a dependency path. Such a path walks 2k−2 adjacent steps. For the order starting 2 define heights on residues 0 through 11 by (0,1,2,1,0,1,0,1,0,1,2,1). In either direction a drop raises height by one and a rise lowers it by one. Thus there are at most k drops. All thresholds sort, as required. For the order starting 5 use k=4 with one followed by seven zeros starting at site 2. The seven comparison sites 2 through 8 have five drops. For the order starting 11 use k=5 and one followed by nine zeros starting at 9, with six drops through site 17. Each exceeds the budget. At start s realize these examples by translating all indices by 1−k and rotating the 2k values in the segment right by one. The first displacement is k and the others in the segment are −k. Threshold at s+k.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1620` · `lc_r27_g1620_adjacent_sweeps`

</details>

## Q30

**不等式**

For a,b,c≥0 with q=ab+bc+ca&gt;0 and real k&lt;1 prove ∑cyc (ab+kbc+ca)/(b+c)² ≥ 3/2+3k/4.

**已知进度**　The left side is affine in k, with slope ∑bc/(b+c)²≤3/4. It therefore suffices to prove the endpoint inequality q∑1/(b+c)²≥9/4 at k=1.

**下一步**　Apply Cauchy to replace the endpoint left side by q(∑Wₐ)²/∑(b+c)²Wₐ². At (1,1,1) and (1,1,0) all the cyclic rules are sharp. Which one makes this lower bound at least 9/4 for every allowed triple?

**A.** Use Wₐ=a²+3a(b+c)+bc.

**B.** Use Wₐ=2a²+2a(b+c)+bc.

**C.** Use Wₐ=6a²+a(b+c)+b²+c².

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Wₐ=2a²+2a(b+c)+bc.

Check F=4q(∑Wₐ)²−9∑(b+c)²Wₐ². For the rule beginning with 2a² this is symmetric. At (a,b,c)=(i+j+h,j+h,h) its 22 nonzero coefficients are all at least 16. Taking i,j,h≥0 covers all sorted triples. For the rule beginning with a² the value at (2,1,1) is −112. For the one beginning with 6a² the value at (23,1,1) is −80773792.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3207` · `lc_r24_g3207_nesbitt_endpoint`

</details>

## Q31

**不等式**

For positive a,b,c put q=ab+bc+ca and Vₐ=a⁴/(b²+bc+c²). Prove ∑cyc Vₐ^(1/5)≥(27q)^(1/5).

**已知进度**　Set T=(q/9)^(1/5), so the target is 3T. To eliminate a fifth root from below use Vₐ^(1/5)≥5LₐVₐ/(Lₐ⁵+4Vₐ), by applying AM–GM to Lₐ⁵ and four copies of Vₐ.

**下一步**　Take Lₐ=T(u+v+w)a/(ua+vb+wc) and rotate. Which parameters guarantee that the sum of these three lower bounds reaches 3T?

**A.** Take (u,v,w)=(3,5,3).

**B.** Take (u,v,w)=(3,2,3).

**C.** Take (u,v,w)=(2,5,4).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Take (u,v,w)=(3,2,3).

Write A=(u+v+w)a, B=ua+vb+wc. Dividing each lower bound by T gives Nₐ/Dₐ with Nₐ=45Aa⁴B⁴, Dₐ=A⁵q(b²+bc+c²)+36a⁴B⁵. For (3,2,3), expand ∑NₐD\_bD\_c−3∏Dₐ at (a,b,c)=(i+j+h,j+h,h) and with the first two entries interchanged. Each polynomial has 287 nonzero coefficients and least coefficient 29386561536. Cyclic rotation puts a smallest variable last so nonnegative gaps suffice. For (2,5,4) and (3,5,3) direct substitution of (49,1,44) and (9,1,9), respectively, makes this same polynomial strictly negative.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1418` · `lc_r29_g1418_fifth_root_support`

</details>

## Q32

**数论**

Let p be prime and f map Z/pZ to itself. For a residue of least nonnegative representative v, put D(v)=v if v&lt;⌊p/2⌋ and D(v)=p−v otherwise. Suppose D(f(x+y)−f(x)−f(y))&lt;100 for all x,y. Prove there is a slope m with D(f(x)−mx)&lt;1000 for all x.

**已知进度**　For p≥1999 the defect has a unique integer lift δ(x,y) of absolute value at most 99. Associativity gives the integer cocycle equation, since the discrepancy of four such terms is strictly smaller than p in absolute value. Write P(x)=∑ᵧδ(x,y). Translation modulo p gives p∣P(x), and the cocycle gives pδ(x,y)=P(x)+P(y)−P(x+y). Hence f+P/p is additive. To compute its slope without summing over p arguments, choose an integer lift u₁ of f(1) and put uᵢ₊₁=uᵢ+u₁+δ(i,1), where δ(x,y) lifts f(x+y)−f(x)−f(y).

**下一步**　For triples L,R let Δv denote the sum of vᵢ over L minus the sum over R. Divide Δu by Δi (the corresponding difference of index sums) and round to the nearest integer, breaking ties upward. Which recipe always recovers the slope of the additive map f+P/p modulo p for p≥1999?

**A.** Use L=(368,671,876) and R=(97,294,717).

**B.** Use L=(761,1033,1045) and R=(216,860,946).

**C.** Use L=(21,800,1035) and R=(35,68,921).

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use L=(761,1033,1045) and R=(216,860,946).

Put eᵢ=−P(i)/p. Then |eᵢ|≤99 and eᵢ₊ⱼ−eᵢ−eⱼ=δ(i,j), so uᵢ=i(u₁−e₁)+eᵢ. In the recipe starting at 761, 761+1045=860+946. The four corresponding errors combine to a difference of two defects. Thus |Δe|≤396&lt;817/2. For the other two take p=2203 and f(i)=96−⌊192((ti) mod p)/p⌋ reduced modulo p. The floor addition rule gives defects in {−97,−96,95,96}, so these integer values are legitimate bounded errors around slope zero, as summation of the defects gives P(i)=−p f(i) using the displayed integer lift. With t=713 the recipe starting at 21 sees errors (−56,−80,−91,34,95,81), giving −437 over 832. With t=43 the recipe starting at 368 sees (61,78,78,−75,−45,−95), giving 432 over 807. These round to nonzero slopes. In fact each nonzero m has some mx=1101, so |f(x)|≤96 implies D(f(x)−mx)≥1005 there.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 215` · `lc_r27_g215_lifted_slope_estimator`

</details>

## Q33

**几何**

For an acute triangle with sides a,b,c, medians mₐ, altitudes hₐ, circumradius R and inradius r, show ∑mₐ/hₐ≤1+R/r.

**已知进度**　Write p=a+b+c, H=16Δ² for area Δ, and Tₐ=2b²+2c²−a². Then mₐ/hₐ=a√(Tₐ/H), and R/r=2abcp/H.

**下一步**　Use weighted Cauchy on the ratios. Which assignment makes (∑Wₐ)(∑a²Tₐ/Wₐ)≤(H+2abcp)²/H for every acute triangle?

**A.** Use Wₐ=2a²+a(b+c).

**B.** Use Wₐ=a²+2a(b+c).

**C.** Use Wₐ=3a(b+c)+bc.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Wₐ=a²+2a(b+c).

Define F=(H+2abcp)²∏Wₐ−H(∑Wₐ)∑a²TₐW\_bW\_c with H=p(p−2a)(p−2b)(p−2c). Put (a,b,c)=(y+z,z+x,x+y). By symmetry let (x,y,z)=(i+j+h,j+h,h), i,j,h≥0. For a²+2a(b+c) the expansion has 109 nonzero coefficients, all at least 576. This works even without acuteness. The other two rules fail on acute isosceles triangles. For 2a²+a(b+c), F(3,1,3)=−1436400. For 3a(b+c)+bc, F(11,1,11)=−556825979600.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1956` · `lc_r24_g1956_median_altitude_weights`

</details>

## Q34

**不等式**

For positive a+b+c=3 (all three terms positive) and n∈{1,2,3,4,5}, show that ∑cyc 1/(1+a^(n−1)+abc)≥1.

**已知进度**　For n=1 the product bound abc≤1 is enough. For 1≤p=n−1≤4 the three denominators Dₐ=1+aᵖ+abc can be quite different. Cauchy gives the bound (∑wₐ)²/∑Dₐwₐ².

**下一步**　Which cyclic family of weights makes this lower bound at least one for all four remaining cases?

**A.** Use wₐ=b²+2bc+c².

**B.** Use wₐ=b²+2bc+2c².

**C.** Use wₐ=4bc+c².

<details>
<summary>查看优选、证明和反例</summary>

**A**　Use wₐ=b²+2bc+c².

Replace a,b,c by 3a/s,3b/s,3c/s with s=a+b+c in order to remove the normalization. The required polynomial is s⁴(∑wₐ)²−∑(s⁴+3ᵖaᵖs^(4−p)+27sabc)wₐ². With (b+c)² the polynomial is symmetric. At (a,b,c)=(i+j+h,j+h,h) it has 42 nonzero coefficients with minimum 2 for each p=1,2,3,4, proving nonnegativity by taking nonnegative gaps. At p=4 and the unnormalized triple (2,1,2) the choices b²+2bc+2c² and 4bc+c² give respectively −4784 and −1500.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 1357` · `lc_r29_g1357_fourth_power_cauchy`

</details>

## Q35

**不等式**

For triangle sides a,b,c with median lengths mₐ,m\_b,m\_c prove ∑cyc a/(m\_b m\_c)≥4(a+b+c)/(a²+b²+c²).

**已知进度**　Write Mₐ=4mₐ²=2b²+2c²−a², s=a+b+c, S=a²+b²+c². By Cauchy it suffices that ∑a√(M\_b M\_c)≤sS. To bound each doubled square root use M\_b U\_c/U\_b+M\_c U\_b/U\_c.

**下一步**　All rules below use Uₐ=u a²+v(b²+c²)+j a(b+c)+k bc and its rotations. Which gives positive weights and keeps ∑a(M\_b U\_c/U\_b+M\_c U\_b/U\_c)≤2sS for every triangle?

**A.** Use (u,v,j,k)=(0,4,−1,−2).

**B.** Use (u,v,j,k)=(1,5,−2,−2).

**C.** Use (u,v,j,k)=(2,4,−1,2).

<details>
<summary>查看优选、证明和反例</summary>

**C**　Use (u,v,j,k)=(2,4,−1,2).

For (2,4,−1,2), a(b+c)≤a²+(b²+c²)/2 gives positivity. Use F=2Ss²∏Uₐ−s∑a(M\_b U\_c²+M\_c U\_b²)Uₐ. With (a,b,c)=(y+z,z+x,x+y) this is symmetric, and (x,y,z)=(i+j+h,j+h,h) for nonnegative gaps gives 62 nonzero coefficients with minimum 1000. For (1,5,−2,−2) take (x,y,z)=(2,2,3), yielding F=−16128000. For (0,4,−1,−2) take (1,1,2), yielding −345600. The weights at both examples are positive.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3210` · `lc_r31_g3210_median_comparison`

</details>

## Q36

**交换代数**

In R=K[x₁,…,xₙ] over a field, show that the contraction of tI R[t]+(1−t)J R[t] to R is I∩J.

**已知进度**　The auxiliary variable gives an elimination problem. In the two-ideal formula the weights generate the unit ideal, and each weight vanishes at a point where the other is nonzero.

**下一步**　For three ideals I₁,I₂,I₃ use ∑ fᵢ Iᵢ R[t]. Start with weights Φ₆Φ₁₀, Φ₆Φ₁₅, Φ₁₀Φ₁₅, where Φₘ is the integral cyclotomic polynomial reduced in K[t]. Multiply each weight by one more factor. Which assignment still contracts to I₁∩I₂∩I₃ for every triple of ideals over every field?

**A.** Append Φ₇₀, Φ₁₀₅, Φ₄₂ in that order.

**B.** Append Φ₄₂, Φ₁₀₅, Φ₇₀ in that order.

**C.** Append Φ₁₀₅, Φ₇₀, Φ₄₂ in that order.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Append Φ₄₂, Φ₁₀₅, Φ₇₀ in that order.

Each pair has a common monic factor of positive degree. Reducing a constant in the sum modulo the factor of the other two weights and modulo Iᵢ kills every summand. Constants inject into this monic quotient, giving membership in Iᵢ. For the reverse inclusion it suffices that the three weights have gcd 1 over K, and this is necessary by taking all ideals equal to R. In characteristic p, the roots of Φₘ over the algebraic closure have exact order m with all p-factors removed. Indeed for p∤d, tᵈ−1 is separable and Φ\_{dp^j}=Φ\_d(t^{p^j})/Φ\_d(t^{p^{j−1}}) for j≥1 reduces to a positive power of Φ\_d. In characteristic zero the orders are unchanged. Except at p=7 the six orders stay distinct after stripping, since the ratios of distinct members of {6,10,15} involve two primes and the extras are seven times those members. At p=7 the extras become 6,15,10 for the assignment starting with 42, so none adds an order missing from its own weight. With extras 70,105,42 the third weight gains 6, shared by all three. With extras 105,70,42 the first weight gains 15, shared by all three.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `FATE-H_096` · `lc_r26_h95_cyclotomic_elimination`

</details>

## Q37

**拓扑**

Let p:X→Y be a quotient map onto a connected space with every fiber connected. Prove that X is connected.

**已知进度**　In a separation each fiber lies on one side. For a restriction to p⁻¹(E), connected fibers over E still give a partition of E, but passing openness through the restriction needs justification.

**下一步**　Give Y the upper-set topology on the poset with indices modulo 16 and order generated by Pᵢ&lt;Qᵢ&lt;Rᵢ, Pᵢ&lt;Dᵢ&lt;Rᵢ₊₅ and Pᵢ&lt;Fᵢ&lt;Rᵢ₊₇. For H={0,1,2,3,4,5,6,9}, retain all P,Q,R points and the points Dᵢ for i∈H. Also retain Fᵢ for i∈H+s. Each resulting E is connected by comparability of the P and R points. Which shift forces p⁻¹(E) connected for every p as above?

**A.** Retain the F points using s=3.

**B.** Retain the F points using s=7.

**C.** Retain the F points using s=2.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Retain the F points using s=3.

For any cover y&lt;z with both endpoints in E, their two fibers cannot lie on opposite sides. The two-point interval is locally closed, the intersection of the up-set of y with the down-set of z. A quotient map restricts to a quotient over an open set by openness of its inverse image, and over a closed set by the analogous closed-set test. Thus the restriction over this interval is quotient and the separation would separate the comparable pair. Contract the triples Pᵢ,Qᵢ,Rᵢ to i. The retained cover edges now join i to i+5 for i∈H and i to i+7 for i∈H+s. At s=3 the +5 edges form components {0,5,10}, {1,6,11}, {2,7}, {3,8}, {4,9,14}, {12}, {13}, {15}. The +7 edges starting at 3 through 9 connect all eight. At s=7 the set {3,8,12,15} has no crossing edge, and at s=2 the same holds for {0,3,5,8,10,12,15}. To realize these failures, take a separate two-point chain for every cover of Y, add a minimum in each fiber below all copies of its point, and use the upper-set topology on this poset. Projection is monotone and quotient because open preimages enforce upward closure along every cover. Fibers are connected by their minima. All comparisons across distinct fibers project to covers since separate chains have disjoint endpoints and the added points are minimal. Hence either cut gives a clopen separation upstairs.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `exercise_23_11` · `lc_r26_r155_quotient_bridges`

</details>

## Q38

**不等式**

For a,b,c&gt;0 with a+b+c=3 prove ∑cyc √(a/((2a+b)(2+ab)))≥3/(a²+b²+c²).

**已知进度**　Write s=∑a and S=∑a² for arbitrary positive a,b,c. Normalizing by 3/s gives the equivalent target ∑cyc √(a/Bₐ)≥s/(3S) with Bₐ=(2a+b)(2s²+9ab). Bound √(aBₐ) from above by AM–GM to get √(a/Bₐ)≥2aUₐ/(aBₐ+Uₐ²).

**下一步**　Use Uₐ=9Lₐ/H where H=Lₐ(1,1,1) and the same rule is used cyclically. Which choice makes the three lower bounds sum to at least s/(3S)?

**A.** Use Lₐ=a²+2b²+bc.

**B.** Use Lₐ=a²+c²+ab.

**C.** Use Lₐ=a²+b²+2bc.

<details>
<summary>查看优选、证明和反例</summary>

**B**　Use Lₐ=a²+c²+ab.

Write Aₐ=9Lₐ, Nₐ=2aAₐH, Dₐ=H²aBₐ+Aₐ². For Lₐ=a²+c²+ab test 3S∑NₐD\_bD\_c−s∏Dₐ. With c smallest by rotation, use (a,b,c)=(i+j+h,j+h,h) and its swap of the first two entries, for i,j,h≥0. The expansions have respectively 98 and 101 nonzero coefficients, with least coefficient 65610 in both. The alternative a²+b²+2bc gives −656757288169650365861520 at (38,30,1), while a²+2b²+bc gives −81650565006912 at (4,1,4).

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 2734` · `lc_r29_g2734_square_root_denominator`

</details>

## Q39

**代数**

For real quartics p(x)=a x⁴+b x³+c x²+d x+e with 0 ≤ p(x) ≤ 1 for −1 ≤ x ≤ 1, prove that p₀(x)=4x⁴−4x²+1 is admissible and maximizes a, with maximum 4.

**已知进度**　The candidate p₀=(2x²−1)² takes values 1,0,1,0,1 at the five consecutive nodes −1,−1/√2,0,1/√2,1. Thus q=p₀−p has alternating weak signs at those nodes. Its leading coefficient is 4−a.

**下一步**　Seek a quantitative certificate by interpolating q at the five nodes and controlling two derivative errors together. Which pair (u,v) gives √(q′(u)²+q′(v)²)≤4−a for every admissible p?

**A.** Sample at (−1/20,11/20).

**B.** Sample at (−1/20,10/20).

**C.** Sample at (−1/20,9/20).

<details>
<summary>查看优选、证明和反例</summary>

**A**　Sample at (−1/20,11/20).

For each node r let Lᵣ be the monic product of the factors x−s at the other four nodes. Interpolation expresses q as a sum of Lᵣ with coefficients q(r)/Lᵣ(r)≥0 totaling 4−a. The five Lᵣ are x⁴±(x³−x/2)−x²/2, x⁴±(x³−x)/√2−x², and x⁴−3x²/2+1/2. For the pair ending at 11/20, substitution bounds the five squared derivative norms in this order by 0.470,0.380,0.614,0.780,0.992 respectively (use 1.41421&lt;√2&lt;1.41422). The triangle inequality finishes. For 9/20 the polynomial x⁴+(x³−x)/√2−x² has squared norm greater than 1.023. For 10/20 the central polynomial x⁴−3x²/2+1/2 has squared norm greater than 1.022. Each produces actual counterexamples. Add 1/10000 times the sum of all five Lᵣ to the offending polynomial, obtaining Q with strict signs and derivative norm still greater than its leading coefficient 1.0005 (each added norm is below 2). Then p=p₀−εQ is admissible for all sufficiently small positive ε. Near each contact the strict sign moves p inward, with the opposite constraint slack, and away from these neighborhoods compactness gives a uniform margin. Scaling preserves the violation.

本题比较给定策略族内的保证。原命题还可能有更直接的证法。

[yidannwang/Leanstral-1-5-results](https://huggingface.co/datasets/yidannwang/Leanstral-1-5-results/tree/f2d4b411a7d298bb5ac8f5b189a79a704f1f95ff) · `putnam_1978_b5` · `lc_r30_p179_derivative_pair_stability`

</details>

## Q40

**组合**

Find the smallest m such that any m-element subset of {1,…,2001} contains u,v, possibly equal, with u+v a positive power of two.

**已知进度**　After excluding powers of two, group numbers by their exact power-of-two factor 2ʲ and write b=⌊2001/2ʲ⌋. Any forbidden pair has the same factor and odd parts congruent to 1 and 3 modulo 4 in some order. Taking all odd parts congruent to 3 across the groups gives an avoiding set of size 998.

**下一步**　To prove optimality, in each group process x≡1 modulo 4 from b down to 5 in decreasing order. Match x to an unused y≡3 modulo 4 in [3,b] with x+y a power of two. Which priority always completes the matching? Break ties toward larger y.

**A.** Favor the greatest sum x+y.

**B.** Favor the greatest distance |x−y|.

**C.** Favor the smallest distance |x−y|.

<details>
<summary>查看优选、证明和反例</summary>

**A**　Favor the greatest sum x+y.

The group sizes on the 3 side are 500,250,125,62,31,15,8,4,2,1. For the greatest sum, start each group with an empty used set. For each x test 2ˢ−x in descending s from 11 to 3 and mark the first unused value in [3,b]. The numbers of marks for j=0 through 8 are 500,249,124,62,31,15,7,3,1, accounting for every x. For instance j=0 uses sums 2048,64,32,16 respectively 489,7,1,3 times. The last groups have no x. For both distance rules take b=250. At x=5 the possible mates 3,11,27,59,123 have all been taken. The last four went to 245,229,197,133 respectively, and 3 went to 125 under greatest distance or 61 under smallest distance. Thus the matching bound, one per pair plus any unpaired elements, is certified by the greatest sum rule.

[PrincetonPLI/Goedel-Prover-V3-train](https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train/tree/2205e193110016515f81a5a799e2526910159add) · `iter2 · row 3105` · `lc_r27_g3105_dyadic_matching`

</details>
