# A structural hit against a restricted pair

[Statement](README.md) · [Sparse cubic](cubic.md)

Assume (4) of the statement on $`W=A\sqcup R`$ and the linear pair bound (5) of [the discarded-hit calculation](discarded.md). This chapter does not require its extra separation (6). Use the [mixed test](../grid-blocks/scores.md#1-lists-and-measures). Thus the two sparse roles keep the election of the **whole** list $`W`$ and may use a common fixed positive integer dilation. Each role can be restricted to an arbitrary sublist. The third list is the positive part of a full box from a fixed enlarged layer of a higher-dimensional presentation. Its labels have the form

```math
z(j)=h+\sum_i b_i j_i,\quad |j_i|\le C L_i,\quad
\min_i L_i\to\infty,\qquad \prod_i L_i\asymp N.
```

They are polynomially bounded and the distinctness and absence of relations on fixed enlargements hold as in the cited test. Use any selection from this box, and bounded scaled-error intervals allowed to vary by label and position. Write $`T`$ for the raw selected count, $`Y_{I,J}`$ for the ordered count of two distinct sparse winners with the indicated tests and $`m_I,m_J`$ for the limiting sparse single means. In the limiting law we prove

```math
\mathbb E[Y_{I,J} T]= m_I m_J \mathbb E T. \tag{16}
```

This identity concerns the joint weak limit. We need no convergence of the uncut third moments in the original lists.

## 1. Splitting the sparse roles

Separate the ordered sparse pair into $`A,A`$, $`A,R`$, $`R,A`$ and $`R,R`$. The product on the right splits in exactly the same way, with means for the restricted roles under the same masks. Throughout, pass to further subsequences so the relevant means and joint laws converge.

For $`A,A`$ the [two-grid theorem](../two-grids/README.md#1-the-estimate) supplies the large-pair test on every rectangle. Indeed assign the two sparse positions by their grids, absorbing any common fixed dilation into the indices. Take the fixed enclosing cutoffs of [the mixed score](../grid-blocks/scores.md#1-lists-and-measures), so the total score is bounded. The winning marks are nonincreasing and the third role uses unit marks. The same argument works for $`A,R`$ or $`R,A`$ whenever

```math
M_0/g\le N^{1+o(1)},\qquad
M_0=\max(|h|,\max_i |b_i|L_i),\quad
g=\gcd(h,b_1,\ldots,b_d). \tag{17}
```

Indeed the entire third list is on a grid of step $`g`$ and length $`N^{1+o(1)}`$, providing the second assigned role.

In these cases apply [the three rectangle bounds and the block calculation](../grid-blocks/scores.md#2-one-outside-position). The two tests for an outside position allow arbitrary restrictions, and the block election comparison uses the whole sparse list, then restricts the roles. Thus we obtain the upper product bound on the restricted mixed test, first with the enclosing cutoffs. Shared centers between a sparse label and the third role have probability $`o(1)`$ by [the coincidence estimate](../progressions/coincidence.md). Increasing the cutoffs in the limit gives the upper bound in (16). For an unselected full box with common error interval there is equality by [the conditional pair law](../free-colors/README.md#1-substitution-lemma). Subtract the bound for the complementary selection to give equality on every selection. Inner and outer approximation by fixed meshes gives (16) also for varying intervals, as in [the raw-to-selected argument](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection).

## 2. The other pairs and the early cuts

For $`R,R`$, and for $`A,R`$ or $`R,A`$ when (17) is unavailable, we use [the one-selection proof by numerator levels](../level-pairs/application.md). We detail the changes since these pairs need not lie in a common list on which every pair test in that proof is valid. In the latter two cases we may pass to a subsequence on which $`M_0/g\ge N^{1+\eta}`$ for fixed $`\eta>0`$, since the complementary limit case was just treated.

* On either sparse rectangle in use, all but $`o(N^2)`$ pairs have height above $`N^b`$ by (4). A common dilation does not change this assertion.
* For $`R,R`$, each third label has $`o(N)`$ neighbors in the dilated $`R`$ at height at most $`N^{1.2}`$, uniformly. Two such neighbors have mutual height at most $`N^{2.4}`$, and (4) applies on $`R^2`$.
* In the long-layer case $`M_0/g\ge N^{1+\eta}`$, both types of sparse labels have only $`o(N)`$ neighbors each among the third labels at height below $`N^{1+\eta/2}`$. Apply the proof of [the crossing estimate](../positive-grid/crossing.md#1-active-layers) starting at its bound on $`M/g`$. That proof needs no active selection after this bound. Specifically, outside $`o(N)`$ indices we have $`|z(j)|/g\ge N^{1+3\eta/4}`$ by counting along one coordinate. For each sparse speed $`v`$ the mean over the full box of $`\log_N\gcd(v,z(j)/g)`$ is $`o(1)`$ uniformly, by the prime-power count there.

Use [the compact calculation](../level-pairs/application.md#1-the-compact-calculation-before-marking) with these deletions. Its unmarked identity on each sparse rectangle is given by [the conditional pair law](../free-colors/README.md#1-substitution-lemma), allowing arbitrary sublists under the original masks. The sparse pair counts are uniformly integrable. Indeed for an enclosing constant error interval their expectations converge to the product by (5) and [the marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), while the conditional law gives exactly that expectation in the limit. All restricted counts are dominated by this one. The same unmarked argument allows thresholds and divisibility tests on the structural labels, since the fixed congruence and half-space reductions in the compact calculation are unchanged. At fixed compact and raw-count truncations each ordered pair of labels in any two roles has mass $`O(N^{-2})`$ after the negligible center coincidences are omitted. Thus all the indicated pair deletions cost $`o(1)`$ there. The tails in the successive exhaustion are dominated by the unmarked tails on the full box.

Now [the early upper comparison](../level-pairs/cuts.md#1-setup-and-a-nonnegative-sieve) applies with a fixed positive margin in all three pair heights above $`N`$. On each of our rectangles the [unmarked distribution argument](../level-pairs/application.md#2-the-early-cuts-preserve-the-unmarked-identity) gives equality separately on the early classes and their complement. In that argument every speed and gcd threshold is approximated by a bounded number of sublist and divisibility tests after choosing the truncations. Only the unmarked product on subrectangles and the pair mass bound are used. Hence the marked answer on the early classes is obtained by the same upper bound and complementation. Send the cut exponents to zero sufficiently slowly.

## 3. Short relations on a restricted graph

On the remaining triples the ratio of triple height $`D_*`$ to **each** pair height is subpower, by the two early cuts. All three heights are therefore $`\ge N^{b-o(1)}`$. Use the exponent verification in [the mixed cubic at the pair threshold](../grid-exponent/arbitrary.md#3-the-mixed-cubic), with two fixed exponents strictly between $`b'`$ and $`b`$ in the roles of its lower and upper working exponents. Here it is the height of the sparse pair that gives the lower bound on $`D_*`$. We specify the uses of this verification.

1. The [zero-level deletion](../level-pairs/application.md#3-removing-the-zero-levels) applies on the retained triples. At each fixed raw-count truncation one can thin the third list independently to make its specified active label an elected hit with probability bounded below. For shortest relation height up to a fixed multiple of $`N`$, the central argument needs one sparse position and the three participating heights just verified. The power range uses [the strict pair margin](../return-pairs/threshold.md). Above that relation range the error involving $`N^2/D_*`$ tends to zero.
2. Order the actual sparse speeds $`x\ge y`$. We have $`z\le x N^{o(1)}`$, $`x/\gcd(x,y,z)\ge N^{b-o(1)}`$, and each pair gcd is at most the triple gcd times a subpower. Thus [the representation at short relations](../level-pairs/collapse.md#1-statement) applies for each anchor $`x`$ on its specified family of pairs $`(y,z)`$. This proposition allows any such family. Its modular exponent is updated as in the mixed cubic verification above, using $`\mu-\theta>2.70(1-\theta)`$ for a working exponent $`\mu>b'`$ and $`0\le\theta\le1`$. The errors $`o(N^2)`$ per anchor are uniform by selecting a worst anchor. Draw just the edges of the sparse rectangle in use, forgetting orientation for [the block construction](../level-pairs/separation.md#1-a-partition-of-the-sparse-labels).
3. When the displayed presentation rows span two dimensions, the construction transports each endpoint to a common reference plane using two independent presentation rows. This uses only the edges drawn. The resulting bound on the relation height for any two transported vertices is needed only on the original rectangle, where the height assumptions for the second application of the representation have been verified. If the rows span one dimension, [the cyclic lattice calculation](../level-pairs/separation.md#3-when-the-presentation-spans-one-dimension) puts the whole box in $`g[-N^{1+o(1)},N^{1+o(1)}]`$ with the gcd $`g`$ of (17). Indeed the box contains zero index and the coordinate unit indices, so its gcd is $`g`$. Taking differences and using indices of order $`L_i`$ then gives (17). This excludes that case on the long layer. For $`R,R`$ the cyclic construction applies directly. In particular its vertices represented by a single nonzero term number $`o(N)`$ by (4) on $`R^2`$. No such assertion is required on $`A^2`$.
4. The [separate mass identities on the blocks](../level-pairs/separation.md#4-passing-to-masses) use independent signs on the blocks. On a bipartite rectangle restrict the two signed lists to their respective sides. All resulting tests are subrectangles already covered in §2. Outside the blocks the large-height product estimate gives the marked answer by complementation. Inside, [the two compact cutoffs](../level-pairs/cutoff.md#2-two-cutoffs) use the height bound $`N^{2.70}`$ on the represented triples, with a strict margin here.

The [constant-density argument and broadening of the third interval](../level-pairs/application.md#4-rigidity-on-the-remaining-triples) now give (16). In particular the constant after the level comparison is identified on the whole chosen sparse rectangle, using the same limiting sparse pair mean. The tail bound for broadening uses the third list and integrability of the sparse pair, both unchanged. This proves (16) in every case.

## 4. Returning to the structural count

Sum over the four rectangles. Fixed structural numerator divisibility is allowed by changing time and dilating the sparse speeds by that fixed integer. All of (4), (5), the grid lengths, the joint election and the long-layer test used here persist in this calculation. Thus [the passage to structural winners](../step-separation/moments.md#3-structural-winners) gives the required identity for $`T_f`$ in place of $`T`$, by the fixed line exclusions followed by dominated convergence. This completes the mixed input.
