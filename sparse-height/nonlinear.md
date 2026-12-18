# Compatible branches on twenty-eight positions

[Main results and proof index](README.md)

Use the [ten-position calculation](../dense-endpoint/conjugates.md) with six free values. We need tests local to at most twenty-eight labels, although the block on which they are used can be arbitrarily long.

## 1. The equations and the joint branches

Work on the long ordered block of [the recovery proof](forcing.md#3-at-the-first-prime). Every seven positions have a chosen rational irreducible homogeneous equation involving all seven, with the same ordered list of individual degrees. On each ten there are the rational polynomials in [the cited calculation](../dense-endpoint/conjugates.md#1-hypotheses-on-a-long-block) with distinct leading monomials at each order and common sets $`E_q`$ of leading exponents. Their coordinate widths are at most a fixed even $`D`$ and their total degrees $`5D`$. Write $`n`$ for the number of monomials subject to these restrictions. We have

```math
J=\sum_{q=1}^{5D}|E_q|>(0.859+\eta)Dn
```

for some fixed $`\eta>0`$ and sufficiently large $`D`$.

Assume there is no success in the sense of [the recovery proof](forcing.md#2-equations-on-the-variable-block). All the following tests use at most twenty-eight labels of this block and the fixed exterior labels of that proof. We claim that the seven-position equations are multiaffine.

First the common ordered individual degrees are all equal to some $`a`$. Indeed on any eight positions impose the chosen seven-position equations. The [specialization test](../tangent-rank/local.md#3-a-specialization-fact) on six of them gives an algebraically independent choice of these six extending to a simultaneous complex solution, since the alternative is a success. Every six in this solution are algebraically independent by [single replacement](../dense-endpoint/triples.md#3-equations-on-seven-coordinates). The [field degree argument](../dense-endpoint/conjugates.md#1-hypotheses-on-a-long-block) applies. To compare two consecutive degrees it uses just five positions with three more inserted in the corresponding gap. The ratio of the extension degrees of six-sets completing the five by one of the inserted positions is the same for the three ordered pairs by irreducibility. Transitivity makes this ratio one. Suppose $`a\ge2`$.

Choose six free positions with at least twelve others in every gap including the end gaps. Call all these others extras. For one extra position $`i`$, let $`F_i(Y,U_i)`$ be its individual equation on these six and $`i`$, where $`Y`$ denotes the six free coordinates. For each set of at most twenty-two extras choose a joint branch of their roots. Use [the separating-sum construction](../four-branches/local.md#2-compatible-roots), which works without change for this larger fixed size. Specifically, take the first positive integral $`c`$ for which the combination with weights $`1,c,\ldots,c^{l-1}`$ separates the tuples of roots of the $`l`$ individual equations over $`\mathbb Q(Y)`$. Its size is bounded since each pair of different tuples excludes at most $`l-1`$ values. Eliminate by resultants and choose an irreducible factor for the sum vanishing at the actual column. A factor involving only $`Y`$ gives success. The individual equations and the condition on this sum give one conjugacy orbit of root tuples over $`\mathbb Q(Y)`$ at algebraically independent values of $`Y`$. All lists use bounded degree and polynomial height.

For any set of at most twenty-two extras impose their individual equations, all chosen joint branches on contained subsets, and all good derivative equations on the free positions with any four of the extras. These systems are satisfied at the actual column. By specialization and absence of success, at any algebraically independent complex $`Y`$ they have a simultaneous solution on each such set. Moreover **a root assignment on a subset satisfying its branch extends to any such larger system**. Transport one solution by conjugacy on that subset, extending the embedding over the remaining algebraic values. In particular a restriction of a solution to a smaller set of extras can be extended in turn, with the total number of positions bounded separately in each extension.

## 2. Attainable signs

Use the [specialization and signs](../dense-endpoint/conjugates.md#2-sign-choices) for the six free values. With rapidly increasing rationally independent weights $`b_i`$ put $`Y_i=\epsilon^{b_i}(1+o(1))`$ in those positions and use the magnitude of $`U_i/\epsilon^{b_i}`$ elsewhere. As $`\epsilon\downarrow0`$ each extra tends in normalized magnitude to zero or to infinity, called bit zero or one, after subsequences. Indeed a magnitude bounded above and away from zero would contradict dominance of the least-weight term of its individual equation. The last gap always has bit one since the term independent of $`U_i`$ has smaller leading weight than any term involving $`U_i`$ there. Take weight growth larger than all degree bounds and the determinant width. We may pass to subsequences fixing the attainable sign patterns and the bounded choices made below.

A bit is available in a gap if four positions of that gap can have this bit simultaneously in the system on those four extras. At least one bit is available, by solving on any seven extras there. A gap with both bits available is called flexible. In any solution on twelve positions of a nonflexible gap, at least nine have the available bit. Otherwise a restriction to four would make the opposite bit available.

We construct a family of seven-bit words, one bit for each gap, with both choices represented at every flexible gap. For each such word, **every placement of four extras** among the six free positions can be realized with the assigned bits and the good derivative equations. A placement may repeat a gap.

Prescribe any available bit in one of the first six gaps and take four witnessing positions there. Keep the assigned roots at three of them. For each of the other five nonfinal gaps in turn extend the roots retained so far by seven new positions there. Choose four having the same bit and retain the roots at three of the four. Every extension uses at most $`3\cdot5+7=22`$ extras. Append bit one at the final gap, extending to four positions there as well, on at most $`3\cdot6+4=22`$ extras. Any placement using at most three positions per nonfinal gap is now realized by restriction. Four positions in a single nonfinal gap are realized at the step when those four were chosen. This proves the assertion.

## 3. A collision on the same four positions

If at least two gaps are flexible, some pair of these words differs in at least two bits. Indeed a set of binary words of diameter at most one varies on at most one bit. In this case we need only the ordinary clipping inequalities from these two words.

In the remaining cases take a placement avoiding the flexible gap if it exists. We exhibit two solutions on the **same four selected positions** with the indicated bits and with different values in at least one position.

Start with any occupied gap and a solution on twelve positions there. At least nine have the available bit. Let a second solution range uniformly over the conjugates of this solution over the free field. Each coordinate assumes each of its $`a`$ distinct values equally often by irreducibility, separability and the tower law. Thus on average at least $`9/2`$ of the nine values differ, so at least five differ for some conjugate. At most three of these can have changed bit. The two solutions also share at least six positions with the available bit. Select the required number of positions, including one where the value differs and the bit is shared.

Keep the two assignments on just these positions. For each further occupied gap extend the two assignments separately to the same twelve positions there. Each extension uses at most fifteen extras. The two solutions share at least six positions with the available bit in that gap, so again choose the required number and retain the roots there. The final restrictions have the desired properties.

For each placement the [limiting monomial estimate](../dense-endpoint/conjugates.md#3-two-estimates-for-leading-exponents) gives the ordinary clipping inequality. On the placements of the preceding paragraph the two distinct points also give the half discount in one fixed direction depending on the placement. Indeed they are solutions for the same four extras and satisfy the same good derivative system. After the inversions prescribed by their common bits, choose a coordinate of largest absolute difference and take a subsequence fixing this choice. The collision estimate then applies simultaneously to all leading exponents. Different placements may use different extra positions since $`E_q`$ is common to all tens.

In summary we have two words differing in at least two bits, or one word with a discount at every placement, or two words differing in one bit with a discount on every placement avoiding that bit. In all three cases the [central slice and finite count](../dense-endpoint/conjugates.md#4-the-central-slice) give

```math
J/(Dn)\le0.859+o_{D\to\infty}(1).
```

This contradiction proves the assertion.
