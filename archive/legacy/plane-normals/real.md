# Radii and directions

[Results and notation](README.md) · [Previous chapter](finite.md)

Use the real coordinates of each row divided by $`I,J`$ respectively. Let $`R_i`$ be log Euclidean radius in these coordinates and write the direction modulo sign as a point on the circle $`\mathbb R/\mathbb Z`$ via angle divided by $`\pi`$. The radii are at most $`\sqrt2`$ and at least $`N^{-1-o(1)}`$. For every pair in the event the distance of the directions is at least $`N^{-1-o(1)}`$ by the nonzero rational determinant and the subpower denominators.

Take a common shift of the nested dyadic partitions of this circle. Let $`t_{jk}`$ be the number of initial levels in the same cell times $`\log 2`$, now at the real place. One can choose the shift so that

```math
\mathbb E\log\Delta=
  \mathbb E\max_{ijk}(R_j+R_k-t_{jk})+O(1). \tag{12}
```

Indeed for distance $`d\le1/2`$, at level $`k`$ a uniform shift separates with probability at most $`2^kd`$, and separation is certain if $`2^{-k}<d`$. The mean absolute difference of $`t_{jk}`$ from $`\log(1/d)`$ is bounded by summing the geometric bound. The sine of the angle difference has absolute value comparable to $`d`$. Average this error over all triples and all three pairs and select a shift.

Let $`r`$ be a median of the mixture of the three $`R_i`$ laws and $`t`$ a median of the mixture of the three pair laws of $`t_{jk}`$. At each row set $`b_i`$ equal to the greatest depth $`k\log 2\le10\log N`$ for which its direction cell in role $`i`$ has mass at least

```math
(2+|k\log 2-t|)^{-2}. \tag{13}
```

Depth zero is always available and the cap exceeds every agreement depth. Write $`t'_{jk}=\min(t_{jk},b_j,b_k)`$. The total expected loss in this truncation is bounded. For a lost level of a pair, one endpoint fails (13) in the cell specified by the other, and the thresholds sum to $`O(1)`$ by product domination.

Set

```math
\mathcal J=3\mathbb E\max_{ijk}(R_j+R_k-t'_{jk})
  -\sum_i\mathbb E(2R_i-b_i).
```

Then $`\mathcal J\ge0`$ and

```math
\sum_i\mathbb E(|R_i-r|+|b_i-t|)
  +\sum_{j<k}\mathbb E|t_{jk}-t|\ll 1+\mathcal J. \tag{14}
```

Indeed $`\mathcal J`$ is the expectation of the sum of two nonnegative quantities. The first is $`\sum_i b_i-\sum_{j<k}t'_{jk}`$, controlling all differences among the $`b_i,t'_{jk}`$ by the argument for (11). The second is the sum of excesses of $`R_i+t'_{jk}`$ above their minimum, so together these quantities also control all differences among the radii in log units. Apply [Lattice (6)](lattice.md#1-a-connected-part) separately to $`R_i`$ and $`b_i`$. For a median of the mixed $`b_i`$ laws, its total expected distance from the three $`t_{jk}`$ is $`O(1+\mathcal J)`$ by the preceding controls and truncation loss. The median $`t`$ only decreases that total distance. This proves (14).

## Negligible tails

For every fixed $`0<\tau\le \sigma`$ with $`\sigma`$ as in [Finite §2](finite.md#2-retained-congruences),

```math
\Pr(|R_i|>\tau\log N\text{ or } b_i>\tau\log N)
  \ll_\tau N^{-\tau/2}. \tag{15}
```

For small radius the possible rows lie in a centered rectangle of area $`O(V_0 N^{-2\tau})`$. For the direction condition take all eligible cells at depths exceeding $`\tau\log N`$. There are $`O((\log N)^3)`$ such cells by (13). Each lies, within the normalized radius bound, in a centered parallelogram of ordinary area $`O(V_0 N^{-\tau})`$. Use [the lattice count](lattice.md#2-thin-regions-and-common-factors) at each original denominator and the upper bound on each marginal point. The same area estimate for one angular cell specified by a different row gives $`\Pr(t_{jk}>\tau\log N)\ll_\tau N^{-\tau/2}`$. Thus $`|r|,t=o(\log N)`$.
