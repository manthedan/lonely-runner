# A single restricted factor in the third moment

[Main results and proof index](README.md)

We prove [Theorem 4](README.md#3-a-mixed-moment-with-two-full-counts).

## 1. The contribution of one label

Use $`R_v=1/\max(1/N,\max_i|A_{i,v}|)`$, so $`N^{1+o(1)}=R_v\le N`$ uniformly and $`\sum_v R_v^{-1}=O(1)`$. On the circle let $`W_{i,v}`$ be the nonzero passing part of the Fourier series of $`f_{i,v}`$, using $`I_{i,v}`$, divided by $`s_{i,v}`$. Write $`R=R_v`$.

On this single-label circle,

```math
R\int |W_{i,v}-f_{i,v}|^3\,dt=o(1) \tag{7}
```

uniformly. To prove this truncate both series to $`|k|\le C R`$ with $`C\ge1`$ fixed. Their difference tends to zero uniformly in the argument $`t`$. Indeed the contribution of an interval starting at $`\theta`$ of length $`b/R`$ uses coefficients

```math
R^{-1}e^{-2\pi i k\theta}F_b(k/R),\qquad
F_b(u)=\int_0^b e^{-2\pi i u y}\,dy.
```

Pass to subsequences with $`b`$ convergent. If $`R\|t-\theta\|\to\infty`$, both truncated sums tend to zero by [the phase cancellation](cost.md#1-passing-frequencies). Otherwise pass to a finite limit of the signed displacement in these scaled units. Then the two sums have the same limit by the frequency densities and the normalization. This subsequence test gives uniformity since $`b`$ is bounded and the number of intervals is bounded.

The truncated difference has squared $`L^2`$ norm $`O(1/R)`$ by Parseval. Hence its contribution in (7) tends to zero. Both tails have $`L^3`$ norm $`O((C R)^{-1/3})`$ by Hausdorff–Young and the $`O(1/|k|)`$ coefficient bound. Let $`C`$ tend to infinity to get (7). The same conclusion holds after subtracting the mean from $`f_{i,v}`$. Thus in a product of three terms from one label, each centered count term and each projected term can be replaced by its indicator with error $`o(1/R)`$ after integration, by Hölder's inequality.

For the pair formula with two projected terms use the intersection of the passing frequencies in Parseval, that is, forbid $`I_{i,v}\cup I_{j,v}`$. The [same-label quadratic calculation](../smooth-cert/restriction.md#2-separated-sets-of-arcs) and [the frequency densities](cost.md#1-passing-frequencies) apply to this union of boundedly many intervals in the exponent variable. For overlapping targets partition into disjoint pieces. This gives the numerator in Theorem 4 times $`m_{ij,v}`$, before the two normalizations, with error $`o(1/R)`$. A single projected term gives numerator $`s_{i,v}`$ for that term, canceled by its normalization. Centering the full counts changes the same-label answer by $`O(1/R^2)`$. All errors just obtained tend to zero on summation.

## 2. Distinct labels

With exactly two labels, [the pair tail estimates](tails.md#3-exactly-two-labels) give a negligible total. We are left with the case of three distinct labels, at least one factor restricted. Let $`U`$ be a fixed open neighborhood of $`\mathcal P`$ in $`[\alpha,1]`$ contained in every forbidden set. It can be chosen open also relative to $`[0,1]`$ since $`\mathcal P\subset(\alpha,1]`$.

For some $`\delta>0`$, there are at most $`N^{3-\delta}`$ records on distinct labels with height $`H\le N^{1+\delta}`$ and $`u(a)\notin U`$. Otherwise take a sequence of failures as $`\delta`$ decreases to zero and $`N`$ tends to infinity. The argument of [Corollary 3](README.md#2-simultaneously-active-ranges) gives a critical family with limiting largest prime exponent outside $`U`$, impossible by definition of $`\mathcal P`$.

Permute the positions so the first one is restricted. Every term satisfies the bounds (5) of [the absolute tail estimate](tails.md). Thus the records up to $`N^{1+\delta}`$ cost at most $`N^{-\delta+o(1)}`$ and all larger heights cost $`O(N^{-\xi})`$ by that estimate. This argument applies to arbitrary Fourier truncations of the three fields, with the bound on the entire absolute sum independent of the truncations. Passing to the $`L^3`$ limits on each finite list proves Theorem 4.
