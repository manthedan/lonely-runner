# Charging the product once

[Main results and proof index](README.md)

Use the notation of [the interval estimate](README.md#1-the-interval-estimate). Let $`\mu`$ be the expectation of each score and let $`\pi`$ be the product measure giving mass $`8r_xr_yr_z/N^3`$ to the ordered triple. The heights of labels are unrestricted.

## 1. Two charges on individual triples

Choose a shortest nonzero integer relation $`a\cdot(x,y,z)=0`$ in the maximum norm, with any fixed tie rule. It is primitive. Write $`h=\max |a_i|`$.

**Long relation.** At any fixed $`\delta>0`$ sufficiently small, if $`h>L_\delta N`$ then

```math
\mu(x,y,z)\le \pi(x,y,z)+O_K(\delta/N^3). \tag{1}
```

Indeed majorize each of the three raw interval indicators by the Fejér convolution of the enlarged interval of half-width $`(r_v+\delta)/N`$, divided by $`1-\delta`$. Use a kernel of degree at most $`\lfloor L_\delta N\rfloor`$, putting mass at least $`1-\delta`$ within $`\delta/N`$ of zero, as in [the Fourier majorant](../short-relations/README.md#2-the-contribution-of-a-triple). Only the zero mode survives the product average.

**Other relations.** Suppose $`h\le L_\delta N`$ and $`D\ge N^{b-o(1)}`$. Split the score according as $`a\cdot(n_x,n_y,n_z)`$ is zero or nonzero, with a common real lift of time. The nonzero part has expectation at most

```math
\pi(x,y,z)+O_{K,\delta}(1/(ND)). \tag{2}
```

To see this divide the speeds by their triple gcd and use [the slice estimate](../triple-heights/central.md#1-a-slice-estimate). The change of time is valid for the raw upper bound, since the level is invariant under adding the primitive speed vector to the numerators.
 As in [the varying-width argument](../positive-grid/widths.md#3-the-other-triples), use the box $`\prod_v[-r_v,r_v]`$ over the three positions. Its sections along the speed direction have parameter lengths bounded by $`2K`$, unimodal along each line in the determinant plane. The summation along such a line has bounded error, and only $`O_{K,\delta}(1)`$ levels occur. The areas of sections at parallel levels are even and nonincreasing outwards, so nonzero levels cost at most the integral. This replaces the cube volume by $`8r_xr_yr_z`$ and proves (2), including relations with a zero coordinate. A zero width has zero integrated score.

The remaining scores are central. They must have three nonzero coefficients as a relation with just two nonzero entries at level zero would identify two centers. Before handling the general case, observe that for $`D>N^{d_7+\xi}`$ with fixed $`\xi>0`$ and $`d_7=82418/29689`$, the central score totals $`o(1)`$ by [the seven-row cutoff](shorter.md). To use central estimates stated for at most $`N`$ labels per role, one may partition into boundedly many sublists of size at most $`N`$, retaining the original normalization. This implication requires only the fixed pair cap and one sparse role. Summing (1) and (2) over any set of triples of these heights, the errors are $`O_K(\delta)+o(1)`$ since there are $`O(N^3)`$ ordered triples. Sending $`\delta`$ to zero gives the unrestricted raw assertion of [Theorem 2](README.md#2-a-raw-estimate).

## 2. Locating the remaining excess

Keep the hypothesis $`D\ge N^{b-o(1)}`$, with one sparse list. Suppose the total score exceeds the total product by at least $`\rho>0`$ along a sequence. Fix $`\delta`$ sufficiently small that the aggregate error in (1) and (2) on any subfamily is at most $`\rho/8`$ for all sufficiently large $`N`$. This uses $`b>2`$. On $`D>N^4`$ the total remaining central score is $`o(1)`$.

For some fixed sufficiently small $`\epsilon>0`$, the total central score on the family satisfying both

```math
\frac{\text{largest speed}}{\text{second largest speed}}\le N^\epsilon,
  \qquad \max(u_x,u_y,u_z)\le N^\epsilon
```

is less than $`\rho/8`$ eventually, where $`u_x=\gcd(y,z)/\gcd(x,y,z)`$ and similarly in the other positions. Otherwise, taking $`\epsilon\downarrow0`$ and $`N\to\infty`$ along a diagonal gives a contradiction to [the central estimate with a common scale](anchored.md#2-application-to-central-scores). All these restrictions can be imposed by zeroing scores on the other triples, keeping a single primitive normal for each.

Let $`\nu\le\mu`$ count the central part with $`D\le N^4`$ failing at least one of the last two inequalities. We have shown for every set $`E`$ of ordered triples

```math
\mu(E)\le\pi(E)+\rho/3+\nu(E) \tag{3}
```

eventually, uniformly. The issue is to remove the rectangles carrying $`\nu`$ without repeating the charge.

## 3. Removing whole rectangles

For any remaining region $`E`$ with $`\nu(E)\ge\rho/3`$, there is a rectangle $`R`$ with

```math
\nu(E\cap R)\ge c,\qquad
  \sup_{R'\subseteq R\ \mathrm{rectangle}}
(\mu(R')-\pi(R'))\le o(1) \tag{4}
```

for a fixed $`c>0`$. Indeed at least one of the six violations defining $`\nu`$ carries mass at least $`\rho/18`$ there. Use the corresponding part of $`\nu`$ restricted to $`E`$ in [the one-fast lemma](fast.md) or [the arithmetic rectangle lemma](cuts.md), with roles permuted.
 The same upper estimates apply on every subrectangle. Speed separation, the projection and its denominator conditions, and the bound on discarded pairs persist under passage to sublists. New comparison counts may be formed on those sublists while the original scores stay fixed. The positive lower constants for the mass in the two constructions use only the indicated lower bound, list-size and score bounds, $`K`$ and $`\epsilon`$. All estimates with error tending to zero can be applied along any sequence of these choices.

Start with the whole product. Whenever $`\nu(E)\ge\rho/3`$, remove $`E\cap R`$ using (4). The number of steps is bounded by a constant, since the total mass is bounded by the pair cap. Each removed piece is a disjoint union of boundedly many subrectangles of its own $`R`$, obtained by partitioning each role by the membership bits of the earlier rectangles. Thus the total cost in $`\mu`$ on all removed pieces is bounded by their product charge plus $`o(1)`$. On the last region (3) gives a cost of at most its product charge plus $`2\rho/3`$. The charges are on disjoint regions, contradicting the supposed excess. This proves the interval estimate.
