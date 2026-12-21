# Two determinants on the same eleven positions

[Main results and proof index](README.md)

Use the [local construction with four compatible roots](../four-branches/local.md) at $`d=6`$, $`p=8`$, $`m=11`$ positions. We replace the threshold there by

```math
f_8=\frac{27183}{10000}.
```

Suppose $`f_8\alpha<x_*<3\alpha`$, where $`x_*=\mu+[P]`$ includes the exponent of the earlier projective modulus. We prove the same conclusion. Either the direct preliminary support rules apply or we obtain an active equation on at most six slots from a bounded list using at most eleven labels. In the latter case, if no such equation is obtained on nine labels, we also have a full-support active irreducible equation on every seven of each nine.

## 1. Two sizes of system

Use the [preliminary argument](../three-omissions/branches.md#1-a-preliminary-rank-calculation) on eight and nine positions, since $`f_8>\rho_8=2416/893`$. After the direct cases and the case of success on nine labels we have the asserted irreducible equations. Suppose there is no success on any eleven positions, including success on fewer positions by padding.

Use both $`k=9`$ and $`k=10`$. For each $`k`$ fix a large even width $`D_k`$ and a positive cutoff exponent $`\delta_k<\alpha/(k-6)`$ close to this upper endpoint, as specified below. Use [the normal procedure](../branches/normals.md#2-good-columns-and-short-vectors) on all $`k`$-subsets. Prepare every bounded list and exclusion required for both choices, taking the block sufficiently long to make the finite colors homogeneous simultaneously.

The [consistency and packing proof](../three-omissions/branches.md#2-consistency-and-packing) applies to both systems. Here are the details concerning size.

* The irreducible equations on seven positions are independent up to scaling of the two completing positions. The resultant test uses at most eleven labels. Normalize the representatives.
* On each set of nine through eleven positions use these equations on every seven, and all contained normal systems applying at the actual column. Their transformed gradients have rank equal to the number of positions minus six. Indeed six initial positions together with each one remaining give that many independent gradients. Any higher rank would yield a nonzero combination supported on at most six, hence success by [gradient projection](../branches/normals.md#1-a-criterion-for-a-projected-equation). The diagonal transformations are the same for both sizes.
* The seven-position gradients therefore determine a common matrix with six columns, every six rows independent, annihilated on the left by these gradients. This follows as in the cited consistency proof, since on each eight positions these gradients have rank two by restriction inside a containing nine. Its column span contains the product labels by homogeneity and the entries have polynomial height independently of the length of the block. A removed $`k`$-tuple supplies a short dependence on those $`k`$ rows, since its transformed gradient span lies in the span of the seven-position gradients there. A homogeneous removed block is excluded by [packing](../branches/packing.md#1-the-estimate) at rank six and length $`k`$, as $`(k-6)\delta_k<\alpha`$.

We are left with a long ordered block on which every nine and every ten positions are good. In each size we have common leading exponent sets for the spaces of polynomials vanishing to each order.

## 2. Forced and flexible gaps

Choose six free positions with at least seven further positions in every gap, including the outer gaps. Use the [individual equations and joint branches](../four-branches/local.md#2-compatible-roots) on sets of one through four extra positions. For any three through five extras impose the same simultaneous systems there, now including the good derivative systems on the free positions with **any four** of the extras as well as with any three. This costs at most eleven labels, and all the equations are satisfied at the actual column. The proof by specialization and conjugacy is unchanged. Every algebraically independent complex choice of the free slopes extends to each such system. Any prescribed tuple of at most four extra roots in its chosen joint branch can be extended to a solution on that same system.

Use the same [weighted specialization and signs](../three-omissions/branches.md#4-one-representative-per-gap), choosing the base larger than both widths plus one and all equation degrees plus one. Each sign is zero for normalized magnitude at most one and one otherwise. The last gap has sign one. Fix all attainable sign sets along a subsequence. A gap is flexible if some extra position there allows both signs among its individual roots. In each other gap choose four positions with the same forced sign by pigeonhole.

A placement of $`h`$ extras among $`k=6+h`$ slots, numbered from zero, has indices $`i_0<\cdots<i_{h-1}`$. Its gap indices are $`i_j-j`$. We call a placement realized for a word $`s`$ of seven bits if extra positions in those gaps can be chosen with the specified signs $`s_{i_j-j}`$ simultaneously in a solution with the corresponding good system. We have the following alternatives.

1. If there is **no flexible gap**, there is one word with every placement of **four** extras realized. Use the forced signs on the four positions in each gap and any solution with the chosen extras.
2. If there is **one flexible gap**, a word $`s`$ realizes every placement of **three** extras. A second word differing only in the flexible gap realizes all such placements using that gap at most once. Indeed take a solution on five positions in that gap and keep three assigned roots of the same sign. Any nonempty subset of these roots can be used with forced positions elsewhere by joint extension. To use the opposite sign once, choose a position allowing both signs and prescribe its root by individual extension.
3. If there are **at least two flexible gaps**, use the [six-representative construction](../four-branches/local.md#3-signs-for-triples). This gives a set $`\mathcal W`$ of words, varying on exactly the flexible bits. For every word it realizes all placements of **three** extras in distinct gaps. We choose each representative in a forced gap among the positions fixed above. We may also repeat any forced gap. If a gap is repeated, at most one other position is used. Prescribe its root when necessary, using individual extension, and take the repeated positions among the four of the forced sign.

In the last alternative $`\mathcal W`$ contains at least one pair at distance two or more, since any family of binary words of diameter one varies on at most one bit.

## 3. The order comparison

Take $`k=10`$ in alternative 1, $`k=9`$ in alternatives 2 and 3. Use the central monomials $`\mathcal E`$ of width $`D=D_k`$ and their number $`n`$. Let $`J`$ be the sum of dimensions of the spaces of vanishing to positive orders at the good columns on these $`k`$ positions. For every common leading exponent $`e`$ at order $`q`$ and every realized placement the [limiting monomial argument](../three-omissions/branches.md#4-one-representative-per-gap) gives

```math
q\le D\sum_{j=0}^{k-7}|e_{i_j}/D-s_{i_j-j}|.
```

Indeed after scaling and inverting the sign-one coordinates the corresponding monomial still vanishes to order at least $`q`$, and the six free coordinates tend to one. Sum the resulting minimum over $`e`$. By Riemann approximation and [the section estimates](placements.md) this gives

```math
J/(Dn)\le M_k+o_{D\to\infty}(1),\qquad
M_9=6013/10000,\quad M_{10}=9261/10000.
```

Here the finite word and placement families make the approximation uniform.

Write $`W_k=(k-1/b_k)/2`$ with $`b_k`$ the central density of the sum of $`k`$ independent uniform variables on $`[0,1]`$. The normal inequality is

```math
x_*\big(W_k+o_{D\to\infty}(1)\big)
  \le k\alpha+(x_*-2\alpha-\delta_k) J/(Dn).
```

For both choices of $`k`$ the [rational check](check_score.py) gives

```math
W_k>M_k,\qquad
  \frac{k-(2+1/(k-6))M_k}{W_k-M_k}<f_8.
```

Since $`x_*>f_8\alpha`$, choosing the cutoffs sufficiently near their upper endpoints and both widths sufficiently large contradicts the normal inequality in all alternatives. This proves the assertion.
