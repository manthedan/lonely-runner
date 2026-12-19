# Three sparse positions

[Theorems](README.md) · [Mixed moment](mixed.md) · [Local bound for varying widths](widths.md)

Assume the partition $`W=A\sqcup R`$ of the limit lemma. Take **any** centered widths $`0\le a_v\le1`$ with the election of $`W`$ fixed before applying the widths. Write

```math
x=\#\{(v,n):v\in W,\ n/v\text{ wins},\ |N(vt-n)|\le a_v\},
  \qquad q(U)=\frac2N\sum_{v\in U}a_v.
```

Here a winning pair means that $`v`$ wins at that center. We prove in every limiting law, with convergent raw means,

```math
\mathbb E (x)_3\le\big(\lim q(W)\big)^3. \tag{6}
```

This includes the common midpoint bound needed in [the displacement criterion](../raw-common/README.md#1-criterion).

## 1. Products meeting the remainder

Fix $`K`$. Give unit score to each ordered triple counted by $`(x)_3`$ at times when the enclosing count $`X`$ of winners in $`W`$ at full radius $`1/N`$ is at most $`K`$, zero score otherwise. Split by the membership of each label in $`A,R`$. The scores have a fixed pair cap, are bounded in total, and their pair projections in expectation have atoms $`O_K(N^{-2})`$ by the [distinct-center bound](../divisibility-panels/rank.md#1-sampling-divisors).

For any product $`U_1\times U_2\times U_3`$ with at least one position in $`R`$, its expected score is at most

```math
\prod_{j=1}^3 q(U_j)+o(1)
```

by [the centered estimate at the grid exponent](../grid-exponent/arbitrary.md#1-centered-triples-with-the-new-grid-hypothesis). Indeed all three positions are sparse and one has the required grid bound. The election on each restricted list keeps every participating winner. The full-radius distinct-center count on the union of those lists is at most $`X`$ since every full-radius hit there has a winning interval in $`W`$ containing it. Thus the score bound by $`K`$ divided by the union count holds wherever the score is positive.

## 2. The product within the assigned grids

On $`A^3`$ use the [localization on rectangles](../grid-blocks/local.md#2-three-tests-on-rectangles) with $`\mu`$ the expected score measure and $`\pi`$ the product of the **raw** single measures $`2a_v/N`$. The larger comparison measure simplifies the internal blocks. We verify the three tests.

1. On private rectangles use [the private rectangle argument](../grid-exponent/arbitrary.md#1-centered-triples-with-the-new-grid-hypothesis) with its $`M_N`$. Each role can elect internally after restriction. The two inside configurations are then invariant under the required translation, and clipping the inside pair count at $`K^2`$ suffices to majorize the score in combination with the outside count. The cost is at most the product of the raw means up to $`o(1)`$.
2. For a single fast role use [the outside-position estimate](../grid-blocks/scores.md#2-one-outside-position). Its sparse argument applies to the varying intervals. In detail, for the inside pair at different centers the marked pair estimate sums the signed overlap errors in absolute value to $`o(1)`$ by the linear pair cutoff. The overlap function has variation at most twice the shorter enclosing length, with support in the sum of the two enclosing lengths. The clipped inside count has the same $`O(NL)`$ boundary bound for inside speeds at most $`L`$. The fast estimate therefore applies with the unchanged winning masks and gives the winning product, bounded by the raw one.
3. For all three pair heights above $`N^{1+\delta}`$ with any fixed $`\delta>0`$, use [the two-grid estimate](../two-grids/README.md#1-the-estimate). Assign each label in two positions to one of its grids and take the resulting disjoint products after restricting to the rectangle. Their number is subpower. The winner masks are nonincreasing in the divisibility order, all scaled intervals are bounded, and the cutoff gives uniform integrability. Again the winning product is at most the raw one.

For each fixed block of the localization the labels in the block are on one grid of length $`N^{1+o(1)}`$. Its internal scores are admissible after electing within the block and averaging over lifts of the divided time. Apply [the varying-width estimate](widths.md) to bound the expected score by the product of the **same raw masses** on that block, up to $`o(1)`$. No comparison of winning fractions between the block and the whole list is required here. Sum over a fixed number of blocks, use (5) of the localization on the remainder and let the number of blocks tend to infinity. This proves the upper bound $`q(A)^3+o(1)`$ on this product.

Adding all eight bounds gives $`\mathbb E[1_{\{X\le K\}}(x)_3]\le q(W)^3+o(1)`$. Take joint limits of the integer counts and then let $`K\to\infty`$ by monotone convergence. This proves (6).
