# A covering inequality on distinct rational lines

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

An arbitrary selection of indices can produce dependent events on different lattice lines, even after one fixes the lattice and every congruence level. We show that countably many such events of finite total conditional probability can cover almost surely only if one is certain or the sum of the conditional probabilities is at least two. The inequality is quantitative and independent of the number of lines. It applies in particular to almost covers on a single tight grid of arbitrary height, allowing bounded denominators at each fixed truncation.

## 1. Statement

Use one or countably many presentations satisfying [the hypotheses on colored factors](../colored-factors/README.md#1-presentations) on every finite subfamily, in any limiting observation law. This includes a single linear grid of arbitrary nonzero integer step. Use $`Z`$ for the **ordinary** frames with all principal levels. In particular no nilmanifold coefficients or horizontal colors are included in $`Z`$.

A line is a rational line through the origin in the space of column coordinates of a local chart, including offset coordinates. Choose finitely or countably many distinct lines from the ordinary data, each in its own specified factor. Lines in different factors count as distinct. For each $`i`$ let $`A_i`$ be any event measurable from $`Z`$ and the colors at positions on line $`i`$. Positions here are nonzero rational columns. Thus several multiples on a single line may be combined in one event. Put

```math
w_i=\Pr(A_i\mid Z),\qquad
P=\Pr\Big(\bigcap_i A_i^c\ \Big|\ Z\Big).
```

**Theorem.** Almost surely

```math
P\ \ge\ \Phi(w)=(1-b)_+(1-s+b)_+,\qquad
s=\sum_i w_i,\qquad b=\max\{\sup_i w_i,s/2\}.
\tag{1}
```

Here $`\Phi`$ denotes the right side, with $`\Phi=0`$ for a divergent sum, the empty supremum is zero and $`x_+=\max(x,0)`$. In particular,

```math
P=0\quad\Longrightarrow\quad
w_i=1\ \text{for some }i\quad\text{or}\quad \sum_i w_i\ge2.
\tag{2}
```

Indeed, if the sum is below two a supremum of one must be attained.

The proof combines a [finite plane estimate](finite.md) with [a sampling argument on polynomial coefficients](fibers.md).

## 2. Applying the coefficient law

Work first in finitely many factors with finitely many lines, using relatively compact ordinary charts and fixed primitive integral representatives $`c_i`$ for the lines. Take events specified by a bit at each representative. This bit can be a finite pattern of horizontal bits at fixed rational multiples, since the layer is fixed and we may incorporate all corresponding horizontal readings into one function of the original horizontal index. Additional original congruences can be fixed at a sufficiently fine ordinary level. Use a countable atlas and further extractions as needed. The argument estimates conditional expectations of the initial limiting observations, so it is enough to prove the assertion on one extension of that law.

We detail the input from [the proof of colored independence](../colored-factors/merge.md#5-conclusion). For each bit there are $`[0,1]`$-valued functions $`G_i`$ on an extension with structured marks such that

```math
w_i=\mathbb E[G_i\mid Z],\qquad
P=\mathbb E\Big[\prod_i(1-G_i)\ \Big|\ Z\Big]. \tag{3}
```

These are the limiting horizontal approximations in that proof. Moreover $`G_i`$ is a limit in $`L^1`$ on the chart of $`[0,1]`$-valued $`G_{i,j}`$ obtained from fixed-complexity polynomial nilmanifold tests on the same line. Indeed the [single-restriction approximation](../colored-factors/one.md#1-splitting-a-horizontal-test) is in box $`L^2`$ and applies in the actual time law at the fixed layer. The [joint argument](../colored-factors/merge.md#1-a-single-residual) replaces each bit by that same approximation at its original index, with ordinary weights at every fixed level. Take a joint extraction for the countably many tests and levels. The equalities (3) follow by density in the ordinary information. All approximations may be localized using ordinary cutoffs equal to one on a smaller compact set, then exhausting the chart.

Fix $`j`$ and collect all these nilmanifold tests in each factor into one map by [the reduction of polynomial marks](../nil-marks/reduction.md). Use [the coefficient law and its observation formula (3)](../nil-marks/coefficients.md#2-the-observation) at a sufficiently divisible level in each factor. Its hypotheses hold since bounded scaled relations are excluded in every presentation in use. The physical polynomial coefficients in the outside factor have limits and the rational coset tables are read from $`Z`$. Given the ordinary frame $`M`$, write the remaining group variable $`u`$ in frame coordinates as $`z=\pi(M)^{-1}u`$. In particular on the column $`a c_i`$ its contribution is $`z(a c_i)`$. Therefore each $`G_{i,j}`$ is given, for fixed ordinary data, by a measurable function of $`R_{c_i}z`$ in the notation of [the restriction calculation](fibers.md#1-restricting-a-polynomial-to-a-line). Indeed every representative change on the target restriction lattice lifts to one in the full coefficient lattice, which preserves the recovered marks.

Conditionally on **all** of $`Z`$, the variable $`z`$ at this level has Haar distribution on the fixed coefficient quotient, jointly a product across the factors. To see this first condition on any finer ordinary level. Use the coefficient law at that finer level and project its coefficient Haar measure to the chosen level. On overlaps a change of integral ordinary coordinates acts by a lattice automorphism preserving Haar. Increasing through a cofinal tower proves the assertion by conditional expectation. This reasoning needs only the marginal law of the finite family at $`j`$ with the ordinary levels, even when the approximation at a different $`j`$ uses a different coefficient group.

Write $`w_{i,j},P_j`$ for the right sides of (3) with $`G_{i,j}`$ substituted. By [avoidance on the coefficient fibers](fibers.md#4-avoidance), $`P_j\ge\Phi((w_{i,j})_i)`$. As $`j`$ increases these conditional expectations converge in $`L^1`$ to $`P,w_i`$ by contraction and the product difference bound. Along an almost surely convergent subsequence, continuity of the finite function $`\Phi`$ gives (1).

For compact metrizable colors choose a countable generating algebra of marginal continuity sets at each column, using balls with null boundary. Their bits are obtained as limits of bits on the original indices. Finite Boolean combinations on a line with ordinary events are covered by the preceding result on each cell of the corresponding ordinary partition. Such combinations approximate any of the stated events in probability. Their conditional probabilities and joint avoidance again converge in $`L^1`$, proving (1) in this generality. Extra ordinary factors can be included freely, since the colored observations are independent across factors. Finite ordinary partitions in the extra data suffice by approximation. Use countable partition for ordinary-measurable line positions, chart choices and choices of factors.

Finally apply the result to increasing finite prefixes of any countable list, using zero probabilities for absent lines. The conditional avoidance probabilities decrease to $`P`$ and the right sides decrease to the displayed expression. This proves (1). The number of directions is held fixed in the finite plane argument for each prefix, so there is no joint choice of a prime and a tail cutoff.

## 3. Application to a tight grid

Take at most $`N`$ distinct positive integer speeds $`V_N`$, with positive integer steps $`g_N`$. For a positive integer $`C`$ put

```math
D_N(C)=\{v\in\mathbb N:v\le C N g_N,\ g_N/\gcd(g_N,v)\le C\}.
```

Suppose

```math
\lim_{C\to\infty}\limsup_N |V_N\setminus D_N(C)|/N=0.
\tag{4}
```

In particular this allows any selections from $`g_N[CN]`$ at fixed $`C`$.

A hit at uniform time means $`\|vt\|\le1/N`$ for some speed $`v`$. Use the two-dimensional frame of columns

```math
\left(\frac{j}{N},N(g_N j t+n)\right)
```

with horizontal bit $`1_{\{g_N j\in V_N\}}`$ at rational indices $`j`$. This is a presentation with $`d=1`$ and no offsets. At cutoff $`C`$ look for columns of $`(0,C]\times[-1,1]`$ with original vertical integer $`n`$, original $`j`$ of reduced denominator at most $`C`$, and horizontal bit one. This is exactly the hit test restricted to $`V_N\cap D_N(C)`$, since the denominator of $`v/g_N`$ is $`g_N/\gcd(g_N,v)`$. Both integrality restrictions can be imposed by using columns with a common denominator $`C!`$ and reading residues at that level.

In a limiting law group these eligible columns by rational line, using all cutoffs. Let $`A_i`$ denote a hit on line $`i`$, and $`H=\sum_i1_{A_i}`$. The ordinary lattice and levels specify all candidate positions, and at each fixed cutoff only finitely many occur almost surely. Apart from the origin all the stated window boundaries have ordinary probability zero. The zero column is always omitted. Thus at each fixed $`C`$ the number of hit lines converges in distribution to the restricted count in this law, by working in compact charts and exhausting. These counts increase to $`H`$.

Suppose the hit probability for $`V_N`$ tends to one. Omitting speeds costs at most twice their fraction of $`N`$ in hit probability. Thus (4) implies $`H\ge1`$ almost surely. Write $`B`$ for the ordinary event that some $`w_i=1`$. By (2),

```math
\mathbb E[H\mid Z]\ge 2-1_B,\qquad
\Pr(B)\ge 2-\mathbb E H. \tag{5}
```

Hit lines at finite $`N`$ group hits with a common rational center in real time. Indeed for $`j=v/g_N`$ the center is $`-n/v`$, and equality of centers is equivalent to proportionality of the columns. Elect at each center the smallest speed in $`V_N`$ having that center, and write $`\omega_v`$ for the proportion of centers of $`v`$ it wins. The elected interval contains the others there by nesting. The number of hit lines at any cutoff is therefore at most the number of winning hits of the full list. The latter has mean $`2\sum_v\omega_v/N`$ by periodicity. Convergence at fixed cutoff after bounding the count, followed by monotone convergence in the bound and the cutoff, gives

```math
\mathbb E H
\ \le\ \liminf_N \frac2N\sum_{v\in V_N}\omega_v
\ \le\ \liminf_N \frac{2|V_N|}{N},
```

along the subsequence defining the law. In particular for budget at most $`3N/4`$, a line is conditionally certain on at least half the ordinary data.

## 4. Finite checks

Run the [diagnostics](check_blocking.py) with assertions enabled.

```sh
python3 -IB check_blocking.py
```

The script enumerates 954,322 families of proper strips in sample directions modulo three and five. It also checks a two-step Heisenberg example, with 903,855 right shifts on finite meshes of a logarithm cube, 12,428 plane samples and 2,612 paired block evaluations. The limit and the uniform positive bound use the proofs above.
