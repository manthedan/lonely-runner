# Reciprocal sums, energy and clustering

[Main results and proof index](README.md)

## 1. Comparison of the series

Let $`B_n`$ denote the independent inclusion bits of the [theorem](README.md#1-results). The sequence is infinite almost surely by independence and $`\sum p_n=\infty`$. If $`\sum p_n/n`$ converges then $`\sum B_n/n`$ is almost surely finite by expectation. In the other direction the variance of the partial sums of $`\sum B_n/n`$ is bounded by $`\sum n^{-2}`$. If the expectations tend to infinity, Chebyshev's inequality gives divergence in probability and hence almost surely by monotonicity.

For any increasing sequence, all differences of $`W_N`$ lie between $`-a_N`$ and $`a_N`$, so $`E(W_N)\ge N^4/(2a_N+1)`$ by Cauchy–Schwarz. It remains to prove sufficiency of condition 1 for the energy series.

Write $`M_X=\sum_{n\le X}p_n`$ and $`A_X=\{n\le X:B_n=1\}`$. For $`M_X\ge1`$,

```math
\mathbb E E(A_X)\ll M_X^2\left(1+\sum_{n\le X}p_n^2\right).
```

Indeed a sum equality on four distinct entries has expected weight the product of their probabilities. With $`p`$ truncated to $`[1,X]`$ and extended by zero, the sum of these weights is bounded by $`\|p*p\|_2^2\le M_X^2\|p\|_2^2`$ by the triangle inequality over translates. If two entries agree, after specifying their positions we can either choose at most two free entries, or we have an equation $`2x=y+z`$ with the third entry determined by the other two. In either case the contribution is $`O(M_X^2)`$ including coincidences.

Let $`X_j`$ be the least $`X`$ with $`M_X\ge 2^{j+1}`$ for $`j\ge1`$. Since $`M_{X_j}<2^{j+1}+1`$ and $`\operatorname{Var}(|A_{X_j}|)\le M_{X_j}`$, almost surely $`A_{X_j}`$ contains $`W_{2^j}`$ for all large $`j`$ by Chebyshev and Borel–Cantelli. Also

```math
\sum_{j\ge1}2^{-3j}\mathbb E E(A_{X_j})
  \ll 1+\sum_n p_n^2\sum_{j:X_j\ge n}2^{-j}
  \ll 1+\sum_n p_n^2/M_n
  \le 1+\sum_n p_n/n,
```

using $`2^{j+1}+1\ge M_n`$ in the inner sum and $`M_n\ge np_n`$. This proves condition 3 almost surely when the last series converges, by grouping the terms of the energy series into $`2^{j-1}<N\le2^j`$ and using monotonicity of energy.

## 2. A deterministic obstruction

Suppose now that $`(a_N)`$ is any increasing sequence of positive integers with $`\sum_N1/a_N=\infty`$. Fix an integer $`K\ge2`$. There are infinitely many integers $`q`$ for almost every $`t`$ satisfying

```math
\|qt\|\le\frac{1}{K^2 a_{Kq}}. \tag{1}
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. This is the monotone divergence statement of Khintchine's theorem. For completeness we give the short argument needed here.

Take every arc centered at $`b/q`$ of radius $`u_q/q`$, where $`0\le b<q`$ and $`u_q=1/(K^2a_{Kq})`$. Then $`\sum u_q=\infty`$ by monotonicity and grouping into blocks of $`K`$. Over $`q\le Q`$, the total length counting multiplicities is $`2\sum_{q\le Q}u_q`$. Restricting to $`\gcd(b,q)=1`$ retains at least a fixed positive fraction. Indeed at least $`(1-\sum_{d\ge2}d^{-2})Q^2`$ pairs in $`[1,Q]^2`$ are coprime. Hence $`\sum_{q\le Q}\varphi(q)/q\gg Q`$, and partial summation gives the assertion.

For any fixed starting index, take all denominators from that index to $`Q`$. If $`Z`$ counts the restricted arcs at $`t`$, then

```math
\int Z^2\le \int Z+\left(2\sum_{q\le Q}u_q\right)^2.
```

All different restricted arcs have distinct centers. At each pair of denominators the sum of overlaps at distinct centers is at most the product of the two unrestricted lengths, by the [grid intersection calculation](../pair-counterexample/sequence.md#2-excess-pairs-infinitely-often). The support condition in that calculation holds here since every radius is at most $`1/K^3`$. Letting $`Q`$ increase and applying Cauchy–Schwarz shows that the limsup has positive measure. The [same density and doubling argument](../pair-counterexample/sequence.md#2-excess-pairs-infinitely-often) applied to the unrestricted arcs gives full measure. Indeed doubling all radii does not change the limsup up to null sets by the density theorem, and doubling $`t`$ sends the unrestricted limsup into the enlarged one. This proves (1).

Simultaneously for $`K=2,3,\ldots`$ choose such $`q`$ with $`N=Kq`$ strictly increasing. On this prefix all points lie within $`1/(K^2q)=1/(KN)`$ of the $`q`$-grid by comparing $`t`$ with its approximant of denominator $`q`$. At most $`q`$ gaps can exceed $`2/(KN)`$, so in any fixed string length $`d`$ at most the proportion $`d/K`$ of starting positions see a larger gap.

At least half the points lie in grid neighborhoods containing at least $`K/2`$ points, by counting the others over at most $`q`$ neighborhoods. Each of these points can anchor at least $`(K/2-k)^{k-1}`$ ordered choices of $`k-1`$ other points there for large $`K`$. This proves the claimed divergence of correlations as well as the gap obstruction.
