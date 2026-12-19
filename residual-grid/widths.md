# Centered intervals of varying widths on short grids

Use [Relative grid §2](../relative-grid/README.md#2-bounds-under-a-pair-hypothesis). In particular $`W`$ is a sparse set of $`O(N)`$ positive integer labels satisfying

```math
\#\{(v,w)\in W^2:H(v,w)\le JN\}=o_J(N^2)
  \qquad(J>0\ \text{fixed})
```

and its maximum is at most $`N^{4/3+o(1)}`$. Use the same $`N`$ on sublists. The estimate also applies when $`W`$ lies on a common grid of length $`N^{1+o(1)}`$ with arbitrary positive integer step. Indeed divide the common step out of all labels and rescale time, preserving the reduced heights, sparsity and comparisons of centers. At the divided labels use the internal election, which dominates the restrictions of any containing election. With extra data used in the scores one can average over the lifts of divided time, preserving score bounds.

In each of three roles take any $`W_i\subseteq W`$ with the election retained from $`W`$, and centered tests

```math
|N(vt-n)|\le a_{i,v},\qquad 0\le a_{i,v}\le C
```

for fixed $`C`$. Give ordered triples of winning hits at three different centers measurable scores in $`[0,1]`$ satisfying a fixed pair cap. For any two fixed label positions and labels, this cap bounds the sum of scores over the remaining label at each time. Then the total score $`Z`$ satisfies

```math
\mathbb E Z\le \prod_{i=1}^3 \left(\frac{2}{N}
  \sum_{v\in W_i} a_{i,v}\right)+o(1).
\tag{1}
```

Here the product denotes the product of all three raw means.

**Proof.** Use [Descent](../relative-grid/descent.md#1-three-excesses) with its first excess replaced by the left side minus the main term of (1). Keep the fixed bounds on sizes, windows and pair caps. Under restriction retain only the original scores on surviving triples and elect again. These scores are still admissible since all surviving original winners still win. The raw means are additive on disjoint sublists. In particular a comparison on omitted products by any winning means implies the comparison by the raw means immediately. Thus both splits in Descent §2 hold with the same errors, directly using [Outer §4](../relative-grid/outer.md#4-elections-and-scored-triples) and [Lifts §4](../relative-grid/lifts.md#4-a-large-denominator-in-a-scored-triple). Both estimates allow varying intervals. The small-size bound on the excess in Descent §3 is still $`O((|W|/N)^2)`$ by the pair cap. Its extremal sequence proof applies unchanged once the local hypothesis holds.

For this hypothesis use [Aggregation §§1–3](../relative-grid/aggregate.md#1-products-with-grid-positions) in the first centered problem. The pairwise deletions and child restrictions just used apply there as well. [Class moments](../relative-grid/class-moments.md) and [Exterior](../relative-grid/exterior.md) compare with the winning products using the varying intervals of [Lifts](../relative-grid/lifts.md). Bound all such products by raw ones.

In Aggregation §4 the products left in common planes have at least two shifted positions. On each product round each radius up to the next positive multiple of $`1/J`$ with $`J`$ fixed. Split each position by the rounded value. Apply [Planes (2)](../relative-grid/planes.md#1-data-and-conclusions) on the resulting finitely many products. Its three fixed radii may differ. The scores remain admissible under enlargement. The total extra cost in raw products is $`O_C(1/J)`$ at the fixed size bounds. Let $`J\to\infty`$ after the upper limit.

On each child cube the restricted problem itself applies with the internal election. This proves the local hypothesis and hence (1).

When all roles use $`W`$ and the same widths $`a_v`$, let $`X`$ count these winning hits. Giving every ordered triple at $`X\ge3`$ score $`\min(1,k/(X-2))`$ proves

```math
\mathbb E (X)_2\min((X-2)_+,k)
  \le \left(\frac2N\sum_{v\in W}a_v\right)^3+o(1)
```

for fixed $`k\ge1`$, hence the third factorial bound in every limiting law by monotone convergence. If $`a_v/v`$ is nonincreasing in $`v`$, the interval from the least label at each center contains all others there. Thus $`X`$ with the internal election counts exactly the distinct active centers. This includes $`a_v=(1-\lambda v)_+`$ for any $`\lambda=\lambda_N\ge0`$.
