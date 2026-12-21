# Locating excess in a product of grids

[Main results and proof index](README.md)

## 1. A comparison on rectangles

Use either of the [two kinds of cubic score](../grid-blocks/scores.md#1-lists-and-measures), with all of the hypotheses and cutoffs there. Thus $`\mu`$ is the nonnegative expected score measure on triples of labels and $`\pi`$ the product of the three single means. Fix $`b\ge1`$. Consider the following tests on rectangles $`A=A_1\times A_2\times A_3`$, allowing every subsequence.

* Require $`\mu(A)\le\pi(A)+o(1)`$ whenever all three sets are contained in one grid $`g[N^{b+o(1)}]`$.
* For the case of three sparse winners require the same inequality when $`A_i\subset g_i[N^{b-\delta}]`$ for fixed $`\delta>0`$, with arbitrary positive integer steps in the three roles.

**Theorem 2.** If these tests hold, then for every $`L_N=N^{b+o(1)}`$, uniformly on rectangles $`B`$,

```math
\mu\big(B\cap\{\min_{i<j}H(X_i,X_j)\le L_N\}\big)
  \le\pi(B)+o(1). \tag{14}
```

Moreover, if for each fixed $`\delta>0`$ we also have uniformly

```math
\mu\big(B\cap\{\min_{i<j}H(X_i,X_j)>N^{b+\delta}\}\big)
  \le\pi(B)+o_\delta(1), \tag{15}
```

then $`\mu(B)\le\pi(B)+o(1)`$ on every rectangle. Here $`X_i`$ denotes the $`i`$-th label coordinate. The second assertion uses the product bound only once.

The [bounds on the two kinds of outside rectangle](../grid-blocks/scores.md#2-one-outside-position) are all we need from the earlier score estimates. They give $`\mu(A)\le\pi(A)+o(1)`$ uniformly on rectangles inside any event in (2), with fixed $`\delta`$ for the second line of (2), for a choice of $`M_N`$ as in Theorem 1.

## 2. Extracting the tested grids

Suppose one of the asserted conclusions fails with excess at least $`\epsilon>0`$ on some sequence of rectangles $`B`$. Call a product of three grids admissible if it is of one of the kinds tested for that score in §1, intersected with the role lists. These are sequences of products, with the steps allowed to vary.

On further subsequences choose admissible products $`P_1,P_2,\ldots`$ as follows. At each stage take the supremum over further subsequences and such products of limiting $`\mu`$-mass within $`B`$ outside all the previously selected products. Stop if the supremum is zero. Otherwise take a product on a further subsequence achieving at least half the supremum. The successive suprema tend to zero since their halves are summable by the bounded mass. Diagonalize. On the resulting sequence, for each fixed $`J`$ every further subsequence and every admissible product have upper limiting mass within $`B`$ outside the first $`J`$ bounded by the next supremum. In the finite case use all selected products for larger $`J`$ and the bound zero. No merging of overlapping products is required.

## 3. A residual law

For fixed $`J`$ remove the first $`J`$ products from $`B`$. Next, while possible, remove the part of the current region in an event in (2) carrying remaining $`\mu`$-mass at least $`1/J`$, using $`\delta=1/J`$ for the speed comparison. There are $`O(J)`$ additional removals. Each removed part and the remaining region are disjoint unions of boundedly many rectangles for fixed $`J`$, by recording all the single-label tests. On the removed parts we have an upper bound by their $`\pi`$-mass plus $`o_J(1)`$ in total, by the assumed grid tests and the outside comparisons.

For a failure of (14) at least $`\epsilon/2`$ of the required low-pair mass thus remains for all sufficiently large indices. For failure of the full comparison, use (15) on the rectangles still left, at $`\delta=1/J`$, to conclude that at least $`\epsilon/2`$ of the mass there has some pair of height at most $`N^{b+1/J}`$. In either case select one such index for each successive $`J`$, increasing to infinity. Restrict to this remaining low-pair mass, then to one choice of pair retaining mass at least $`\epsilon/6`$, and normalize. Pass to a subsequence fixing that choice of pair.

The resulting laws satisfy (1) and (2) by construction and the stopping rule. Their pair atoms are $`O_\epsilon(N^{-2})`$ by [the score bounds](../grid-blocks/scores.md#1-lists-and-measures). For three sparse winners they satisfy (3) since the total score at a time is bounded and seen only at actual winning triples. For mixed scores the raw role satisfies the box assumption. By Theorem 1 some admissible product has probability bounded below on a further subsequence. Its $`\mu`$-mass within $`B`$ outside any fixed first $`J`$ products therefore has positive lower limit there, uniformly in fixed $`J`$. This contradicts §2, proving both assertions.
