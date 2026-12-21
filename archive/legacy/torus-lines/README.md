# When a torus is almost covered, one direction suffices

**AI-assisted preprint for independent review, 17 December 2026.** Consider at most $`N`$ integral linear forms with one forbidden arc of length $`2/N`$ apiece. For arcs centered at zero, if all but a small enough fraction of the torus is covered, then **more than $`51\%`$ of $`N`$** forms point along one line, and those forms alone leave at most fifty times as much uncovered. There is no bound on the frequencies or the dimension. We also give results for starting phases that can differ across forms.

[Normalization and angles](normalization.md) · [Convex envelopes and concentration](contacts.md) · [Limit and line arrangement](walls.md) · [Volume lemma](volume.md) · [Packing of rational grids](packing.md)

## 1. The result

On $`X=\mathbb R^d/\Lambda`$ with normalized Haar probability take $`n\le N`$ nonzero covectors $`u_i`$ with $`u_i\cdot\Lambda\subseteq\mathbb Z`$ and arbitrary phases $`\theta_i\in\mathbb R/\mathbb Z`$. Write

```math
Y_i(x)=\mathbf1_{\{\|u_i\cdot x+\theta_i\|<1/N\}},\qquad
D=\{x:Y_i(x)=0\ \text{for all }i\}.
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. All data, including the dimension, may depend on $`N`$.

A direction $`L`$ is a line through zero in the covector space. Write $`m_L`$ for the number of rows in it. In one direction orient all rows positively by changing the corresponding signs of the phases too. Write the rows as $`r_i u`$ for one primitive integral $`u`$ and positive integers $`r_i`$. Call a group of these rows **aligned** if for some $`a\in\mathbb R/\mathbb Z`$ their phases are $`\theta_i=-r_i a`$ modulo one. Let $`k_L`$ be the least number of aligned groups into which the rows in that direction can be partitioned. We allow identical rows. Always $`k_L\le m_L`$.

**Theorem A.** Suppose $`N\to\infty`$ and

```math
\max_L m_L=o(N),\qquad
  \lim_{M\to\infty}\limsup_{N\to\infty}
  \frac1N\sum_{L:k_L>M}m_L=0. \tag{1}
```

Then $`\liminf |D|>0`$.

In particular, no alignment condition is required with a bounded number of rows per direction, or even with a tight distribution of the multiplicity seen by a uniformly sampled row when $`n`$ is comparable to $`N`$. Unshifted strips have $`k_L=1`$ in every occupied direction. For each fixed $`M`$, there are absolute constants $`a_M,c_M>0`$ such that, for sufficiently large $`N`$, if $`k_L\le M`$ and $`m_L\le a_M N`$ in every direction then $`|D|\ge c_M`$. Otherwise a diagonal sequence contradicts the theorem. There is no numerical estimate for these constants here.

A further consequence concerns real speeds in arbitrary starting positions. Group nonzero real relative speeds according to rational ratios. With bounded group sizes, a uniformly positive limiting proportion of times separates them all from a stationary observer by at least $`1/N`$ for large $`N`$. Indeed a rational basis of the span of the speeds, divided by a common denominator, represents them by integral covectors on a torus. The resulting linear flow is equidistributed there by integrating its nonconstant characters. Arc boundaries have measure zero, and the proportionality classes are precisely the indicated groups. With a common start it suffices that the largest rational class have size $`o(N)`$.

## The direction that almost covers

Write $`p=|D|`$ and let $`p_L`$ be the avoidance probability using only the rows on $`L`$. The next statement is for every sequence with the **second** condition in (1), with no restriction on the largest $`m_L`$. In particular $`k_L`$ can be bounded by a fixed constant, or all the rows on each $`L`$ can be aligned with one another.

**Theorem B.** Suppose $`p\to0`$. Eventually there is a unique line $`L`$ with $`m_L>N/2`$. In fact $`m_L>(1/2+c)N`$ for some $`c>0`$ along the sequence, and

```math
(2m_L/N-1)p_L\le p\le p_L. \tag{B}
```

In particular $`p_L\to0`$. If $`k_L\le M`$ in every occupied direction for a fixed $`M`$, the conclusion with some $`c=c(M)>0`$ holds for all sufficiently large $`N`$ and $`p`$ sufficiently small in terms of $`M`$.

**Corollary for a common start.** If each direction is aligned, there are absolute $`\epsilon>0`$ and $`N_0`$ such that $`N\ge N_0`$ and $`p<\epsilon`$ imply

```math
m_L>0.51N,\qquad p_L\le50p
```

for one line $`L`$. The same holds for the rational-ratio classes of real speeds starting together, with $`p,p_L`$ the limiting proportions of time. With the stronger input of the [computational 5.5 percent preprint](../../../gain55-preprint/) the bounds become $`m_L>0.5275N`$ and $`p_L\le p/0.055`$.

This leaves the one-dimensional Lonely Runner problem open. For example, all positive integer speeds lie in a single rational-ratio class. Theorems A and B are written proofs. Only the one-dimensional input for the $`0.51`$ threshold has a [Lean verification](../../../docs/verification.md).

### Proof of Theorem B from Theorem A

Theorem A forces $`\max_L m_L\ge aN`$ eventually for some fixed $`a>0`$, since otherwise there is a subsequence with maximum $`o(N)`$. By (1) the number $`k_L`$ is bounded on any such largest line. One aligned group has size at least $`bN`$ there for some $`0<b\le1`$ fixed. We claim that merging the arcs on this line into disjoint components in the primitive phase saves at least a fixed $`\sigma>0`$ from their total length counted with multiplicity.

To see this, translate the primitive phase so that this group is centered at zero. If fewer than $`bN/2`$ distinct positive multipliers occur in the group, removing exact duplicates saves at least $`b`$. Otherwise take one row per distinct multiplier, say $`s\ge bN/2`$ rows. The [packing theorem](packing.md) at $`\lambda=b`$ saves a fixed positive amount even at full phase width $`b/s\le2/N`$ per row. Excess over the union increases when rows or widths are added, proving the claim.

Merge on every line. The total width is now at most $`2-\sigma`$. For any fixed $`\kappa>0`$, if all $`p_L\ge\kappa`$, each line has merged width at most $`1-\kappa`$. Every subspace of dimension two or higher has width per dimension at most $`1-\sigma/2`$. Apply the [volume lemma](volume.md) to one copy of each primitive covector per component arc, with

```math
\rho=\max(1-\kappa,1-\sigma/2,1/2).
```

Endpoints do not matter for measure. We get $`p\ge (1-\rho)^{2/\rho}`$, a contradiction along any such subsequence. Hence $`\min_L p_L\to0`$.

Choose $`L`$ minimizing $`p_L`$. We have $`2m_L/N\ge1-p_L`$, so $`m_L\ge N/3`$ eventually. The same saving argument on this particular $`L`$ applies with a fixed positive saving $`\sigma'`$ by (1). Thus $`2m_L/N\ge1-p_L+\sigma'`$, giving the claimed strict margin and uniqueness. Every row off this line is uniform in phase independently of its primitive phase, since the two covectors are linearly independent and give a surjective map to the two-torus. Conditional on avoiding the line, the remaining rows therefore cost at most $`2(N-m_L)/N`$ by the union bound. This proves (B), trivially also when $`p_L=0`$. If uniform constants for bounded $`M`$ failed, one could take $`N\to\infty`$, $`p\to0`$ with $`\max_L m_L/N\le1/2+o(1)`$, contradicting what we just proved.

For the common-start corollary, translate the chosen line to zero and discard repeats, leaving $`s`$ distinct positive multipliers. If $`2\le s\le0.51N`$, the radius $`1/N`$ is at most $`0.51/s`$, so the [one-dimensional measure bound](../../../README.md#a-two-percent-gain-in-the-lonely-runner-problem) gives $`p_L>10^{-6}`$. If $`s=1`$ then $`p_L=1-2/N`$. Both are impossible along a sequence with $`p\to0`$. Thus even the number of distinct multipliers exceeds $`0.51N`$ for $`N`$ large and $`p`$ small, and (B) gives the factor fifty. The computational version uses $`0.5275/s`$ and $`10^{-14}`$ in the same argument. The real-speed version follows by the rational basis argument above. $`\square`$

## Proof of Theorem A

The volume and balancing arguments in the appendix use weighted least squares in the spirit of [Alon, Bucić and Davies](https://arxiv.org/pdf/2609.36220#page=6). They reduce the proof to the plane. If the avoidance probability vanishes, the total width must tend to two, and the lengths and directions can be normalized to satisfy compactness and angular dispersion. Sections 2–4 prove this, including the effect of repeated directions.

We then diminish the curvature charged to a fixed group of strips. The convex envelope of the resulting potential carries a positive determinant integral on the contact set. At a contact inside a strip a whole normal segment must cross very little of the other strips. If the expected number of distinct directions seen by a disk grows without bound, even one such segment in a fixed disk is unlikely. The density of the determinant can grow as the perturbation tends to zero, so this argument requires a bound on concentration. We prove it through directional flux and a maximal estimate for the cofactor matrix.

With a bounded count in expectation a stationary limiting arrangement admits a supporting plane with positive probability. A graph of contacts forces every wall intersection to have multiplicity at least three. Euler's formula and stationarity then force a triangular arrangement and an infinite sequence of parallel walls. This contradicts the finiteness of each parallel class in the limiting arrangement.

The [volume and balancing argument](volume.md) and [§§2–4](normalization.md) give the reduction and normalization. [Sections 5–9](contacts.md) prove the concentration estimates. [Sections 10–12](walls.md) give the limiting arrangement and final contradiction. These arguments prove Theorem A without the packing or one-dimensional inputs.
