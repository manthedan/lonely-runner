# Selecting one class

[Main results and proof index](README.md)

We use the [setup and notation](README.md#1-setup-and-the-small-speeds). The measures and the progression systems below are chosen along a subsequence satisfying (1) and (2) of the main text.

## 1. A structural lower bound under linear tests

At every rational center in $`W`$ keep the least speed there as winner. Write $`\omega_v`$ for the fraction of numerators won at $`v`$ within this list. Set $`u_v=v/B`$ and extract the weak limit

```math
\nu=\lim_N \frac2N\sum_{v\in W}\omega_v\delta_{u_v}
```

on $`[0,\infty)`$, using tightness in (2). As in [the sparse line reduction](../central-layers/offsets.md#2-the-two-lists), the mass $`m`$ satisfies

```math
m<13/9,\qquad \nu(\{0\})\le47/50.
```

The first inequality follows from [the two-shift bound](../coupled-mass/README.md#2-the-mass-bound). For the second, at least $`53N/100`$ labels are in $`[B,C_0B]`$.

Use time $`\theta`$ uniform modulo $`N!`$. A linear test means weighting this law by a nonnegative bounded continuous function of finitely many linear progression observations at fixed congruence levels, divided by its actual expectation tending to a positive constant. Denote the resulting probability by $`\Pr_*`$. Let $`\mathcal S_N(s)`$ be the event of at least one structural hit at $`\theta+s/(NB)`$.

There are fixed $`R\ge1`$, $`\epsilon>0`$ such that no linear test, even on a further subsequence, gives

```math
\limsup_N\frac1{2R}\int_{-R}^R
\Pr_*(\mathcal S_N(s))\,ds\le\epsilon. \tag{1}
```

Indeed if such tests were available for every $`R,\epsilon`$, the [sparse line argument](../central-layers/line.md) would give $`m\ge3/2`$. To check this use [its moment and hole estimates](../central-layers/offsets.md#4-the-consequence-on-bounded-velocities). On each fixed velocity range, the sparse first and ordered factorial second moment limits under the test hold by conditional moments. These use no restriction on the offset layers of $`S`$. All fixed observed systems meet the polynomial bounds by the fixed-window argument in [the setup](README.md#2-a-stronger-bound-in-every-direction). The probability that truncated sparse winners miss a displacement is at most the structural hit probability plus the high-velocity omission cost and the original avoidance cost. The last two costs vanish in the indicated successive limits by (2), almost coverage and the fixed bound on the weight. Both parts of the sparse line argument use only averages of the hole probabilities on fixed intervals. Any fixed subinterval of $`[-R,R]`$ thus has arbitrarily small average error by taking $`\epsilon`$ sufficiently small for this $`R`$. All those inequalities are on the same limiting $`\nu`$, so further subsequences for the individual tests do not affect the contradiction.

## 2. Fixing the classes before choosing directions

Fix $`R,\epsilon`$ as above, allowing all finite merged presentations in the linear tests. Choose a finite prefix of the progression parts leaving total limiting density less than $`\epsilon/1000`$. In each represented class merge this prefix with integral indices. Process later comparable parts in a common system with their bounded rational denominators as in [classes and rational layers](../progressions/horizontal.md#1-classes-and-rational-layers). The index bounds and denominators need be fixed only for each individual part. Take the horizontal coefficient limits, index densities and further finite-system limits along one subsequence. Thus the bases, centered densities and velocity rows for the finitely many chosen classes are all fixed. In dimension one every centered part has density zero by the exclusion of short grids from (1) of the main text.

Let $`K\ge1`$ bound all prefix horizontal positions and scaled speeds, increasing it to bound the fixed windows. Let $`J`$ be the number of selected classes and let $`M`$ count all the nonzero prefix layers. Choose $`C\ge8K`$ so large that

```math
8KM/C<\epsilon/10.
```

Suppose none of the selected classes with $`d\ge2`$ satisfies the [slab bound](README.md#2-a-stronger-bound-in-every-direction). In each such class separately, for arbitrarily small $`t>0`$ there is a unit $`e`$ with

```math
\int_{|e\cdot y|\le t(1+u)}
  \frac{f(y,w)}{Q(w)(1+u)}\,dy\,dw
  <\frac{\epsilon t}{100 C R (J+1)}.
```

There is no need for the choices of $`t`$ or $`e`$ to agree between classes. With $`0<t<1`$, set $`A=R/t`$, $`H=C A`$ and use [the local test](kernel.md#1-test-and-estimate). The second term of (1) there is less than $`\epsilon/(25(J+1))`$ in this class. Choose the shear perturbations sufficiently small and then the prime cutoffs sufficiently large so the combined bound for centered counts over all the selected classes is at most

```math
8\epsilon/1000+\epsilon/10.
```

This applies to arbitrary finite sums of the fixed parts by the nonnegative majorants in the proof of the estimate.

For each selected class of dimension one use the [short-vector test](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one) to make the combined hit probability from their prefixes less than $`\epsilon/10`$ even for the full segment. A hit in that segment requires a point with original scaled error of size at most $`1+RK`$ in one of finitely many nonzero layers. In the remaining selected classes the combined probability of any nonzero prefix layer contributing is below $`\epsilon/10`$ by [the offset calculation](kernel.md#4-offset-layers). In all selected classes the remaining nonzero layers cost at most twice their density at each fixed displacement. For each unselected class all its parts have their original expected counts, again twice the density by the joint conditional count formula and independence of the class observations. We use the product of the selected linear test laws, leaving all offsets in their original conditional Haar law.

## 3. Returning to bounded continuous tests

The preceding estimates give upper bound $`\epsilon/2`$ for the structural hit probability averaged in $`s`$ in the limiting laws, for any finite collection of parts. The density used so far is measurable in finitely many linear observations at fixed levels and absolutely continuous with respect to their joint Haar law. Approximate it in $`L^1`$ by a nonnegative bounded continuous density of integral one to within $`\epsilon/10`$, and use the corresponding linear test at finite $`N`$.

For precision, at any fixed $`s`$ and for any fixed finite collection of parts, take a joint limit including the hit counts and observations. These counts are tight by their original means. Under the bounded continuous change of probability the chance of any hit converges to the chance in this joint limit, since the counts are integer valued. The difference from the measurable test in that limit is at most $`\epsilon/10`$ for this event, using the density approximation only on the unmarked observations. Every joint limit obeys the preceding bounds before averaging in $`s`$. In the centered estimate these are the integrals in [the local calculation](kernel.md#2-unfolding-and-the-nonzero-modes), with the height shift for this particular $`s`$. They give common measurable upper bounds, so reverse Fatou for probabilities gives an upper limit at most $`\epsilon/2+\epsilon/10`$ after averaging over $`s`$. The finite collection and $`s`$ may use further extractions to realize their upper limits.

Finally exhaust the parts after fixing this bounded weight. At finite $`N`$ the probability of a hit from the unexhausted remainder is at most twice its density times the fixed bound on the normalized weight, uniformly in $`s`$ by uniform translation in the original law. This vanishes in the iterated limit by the exhaustion. We have obtained (1), a contradiction. Therefore at least one of the fixed classes satisfies (4) of the main text, as claimed.
