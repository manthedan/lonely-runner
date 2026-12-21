# Adding a progression to a list with an energy saving

[Statements](README.md) · [Criterion](../raw-common/README.md#1-criterion)

We prove Corollary 3. We also allow the following relaxation on $`W`$. In place of fixed lower and upper comparisons with $`NH`$ it suffices that

```math
\lim_{C\to\infty}\limsup_N N^{-1}
\#\{v\in W:v/(NH)\notin[1/C,C]\}=0.
```

One can delete $`o(N)`$ exceptions to achieve a polynomial height bound, by taking cutoffs growing sufficiently slowly. We use the energy saving at the original $`N`$ throughout. The proof is given to explain how the mixed estimate for arbitrary first and second labels enters the almost-cover problem.

## 1. Reduction and pairs

Suppose the conclusion fails. Pass to a subsequence on which avoidance tends to zero, omit any $`o(N)`$ exceptional labels at cost $`o(1)`$, and divide out any common dilation by invariance of uniform time. Remove overlap from $`W`$ so that the two lists are disjoint. Pass to a minimal almost-covering prefix in increasing order of speed, as in [the polynomial reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights), retaining the original parameter $`N`$. The two remaining sublists still satisfy our assumptions. Pass to limits of their size ratios.

All but $`o(N^2)`$ pairs have reduced height greater than $`JN`$, for each fixed $`J`$. Indeed when one label is in $`W`$, fix the other label and then one of its subpower many divisors $`r`$, the pair gcd. If $`n`$ labels of $`W`$ are divisible by $`r`$ with quotient at most $`JN`$, Cauchy–Schwarz on the divided pair sums gives

```math
n^4\le 2JN\,N^{3-\kappa}.
```

When both labels are structural, apply the box count in [Pairs §2](pairs.md#2-preliminary-exclusions) since the gcd would have to be $`\gg_J H`$. Thus the pair condition holds without further pruning. In particular every grid of length $`JN`$ has $`o(N)`$ labels uniformly in its step, since all pairs in a grid have reduced height at most its length.

Use the [criterion with the raw sparse mean](../raw-common/README.md#1-criterion). Take the sparse part to be $`W`$. For $`Z`$ use the single presentation on horizontal lattice of steps $`1/L_i`$, covolume $`1/N`$, with speed functional $`(s_i L_i)_i`$ and no offsets, as in [the integral box application](../box-mesh/cover.md#1-the-list-reduction). In every fixed enlargement the kernel has no nonzero horizontal relation eventually, since its shortest scaled length is comparable to $`H`$. If the structural part has vanishing size ratio we can omit it. There are no one-dimensional classes. We verify the two inputs of the criterion.

## 2. The sparse count

Count hits at the least-speed winning centers in $`W`$ with arbitrary radii $`a_v/N`$ for $`0\le a_v\le1`$. Write $`x`$ for the count. For every fixed positive integer $`k`$ we need

```math
\mathbb E\left[(x)_2\min(k,(x-2)_+)\right]\le
  \left(\frac2N\sum_{v\in W}a_v\right)^3+o(1).
\tag{32}
```

Here $`(x)_2=x(x-1)`$. At $`x\ge3`$ give each ordered triple of distinct winners score $`\min(1,k/(x-2))`$. This has cap $`k`$ through each pair. For fixed $`C`$ we can first keep only the labels with $`1/C\le v/(NH)\le C`$ in all three positions. The loss is bounded by a constant times the omitted proportion by the cap and the $`O(1/N^2)`$ distinct-pair bound. For arbitrary positive labels the latter follows by using the larger speed for both the displacement bound and the intersection length, as in [the pair count](pairs.md#1-costs-at-a-fixed-pair).

Bound the retained score by the full raw count at three different centers. Use [the third moment below four elevenths](../four-elevenths/README.md#1-result) on this comparable range, rounding the radii up on a fixed mesh. We detail the interval extension. One can choose the exponent parameter of that theorem strictly between $`4/11-\epsilon`$ and $`4/11`$, to allow the fixed factor $`C`$, decreasing the energy saving parameter if needed. Split the three positions into fixed sublists for the rounded radii. In [the determinant formula and tensor approximation](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd) used by [the transfer to hits](../double-angles/transfer.md#3-the-distinct-center-moment), take the indicator of the rectangular product of the three centered intervals in place of the cube. Its smooth majorant has integral at most the product of lengths plus an arbitrarily small fixed error. The formula for the kernel and its plane integral hold for this majorant with the same compact support bounds. All three sublists inherit the energy bound. The common upper counts for multiples in that argument can still be taken on the full sparse list, and [the mixed integral estimates](../wiener-cubics/mixed.md) use separate bounded coefficients at the three roles. Thus the same transfer gives the product of the three raw means as an upper bound up to $`o(1)`$ for the rounded intervals, by letting the smoothing error decrease to zero. Sum over the fixed choices, refine the mesh and then let $`C`$ increase. This proves (32), in particular for all required shortenings.

## 3. The mixed input

Take two sparse winner roles with any bounded scaled intervals and take a raw count $`T`$ on any selection in a fixed enlargement of the structural window. In a joint limiting law let $`Y`$ count the ordered sparse pairs at distinct centers in the two roles, with limiting single means $`m_1,m_2`$. We claim

```math
\mathbb E[Y T]\le m_1 m_2\,\mathbb E T.
```

Use [the cutoff argument for two sparse hits](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection). At fixed cutoffs on the enclosing sparse and full structural counts, omit common centers between the roles by [the coincidence estimate](../progressions/coincidence.md). Here the pair of sparse centers is already distinct. Each resulting triple has score at most one and the two cutoffs give a fixed pair cap. For the structural enlargement the labels below $`c NH`$ cost $`O(c)N+o(N)`$ by the area of a strip in the scaled box and the shrinking mesh. Labels above a sufficiently large fixed multiple of $`NH`$ are absent. Thus use Corollary 2 with the original sparse winner masks, first on comparable speed ranges and then exhausting as in §2. Pass to the limiting law and remove the cutoffs by monotone convergence as in the cited argument. The single means converge by the sparse second moment and the full-window intensity. This proves the claim.

For the full window with common interval there is equality by [the conditional pair law](../free-colors/README.md#1-substitution-lemma), since that window is an ordinary observation. Apply the inequality also to the complement of each selection to get equality for every selection. As in the cutoff argument, rounding extends the conclusion to varying intervals. A fixed divisibility test $`b\mid n`$ on the structural numerator uses time $`t/b`$ in place of $`t`$, dividing the structural interval by $`b`$ and multiplying both sparse lists by $`b`$. Time taken modulo $`N!`$ gives uniform transformed time modulo one. This preserves the sparse winner conditions and all bounds used above. [Passing to the structural winners](../step-separation/moments.md#3-structural-winners) now gives the mixed input of the criterion.

The criterion yields an almost-covering sublist on one grid of length $`N H_N`$ for every prescribed $`H_N\to\infty`$. By §1 one can take $`H_N`$ growing sufficiently slowly that all such grids contain only $`o(N)`$ labels. The hit probability of any such sublist tends to zero, a contradiction.
