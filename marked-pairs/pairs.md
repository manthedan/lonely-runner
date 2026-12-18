# Assembling the conditional estimate

[Main results and proof index](README.md)

Use the hypotheses of the [theorem](README.md) and the notation of [Prime averages for two sparse hits](../joint-moments/prime.md), including its [interval extension](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists). For a radius parameter $`q`$ the intervals are $`I_v/q,J_v/q`$. The corresponding pair count is bounded by $`(A_{q/K})_2`$ for $`A_{q/K}`$ the count of winners with scaled errors of absolute value at most $`K/q`$. In particular our counts are [uniformly integrable](../joint-moments/triples.md#2-uniform-integrability) at fixed $`q`$.

Apply the [reduction to coefficient groups](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) along a further subsequence. As in the [conditional first moment](../nil-marks/prime.md), the original marks are readable from these augmented observations and fixed levels in joint limits. We prove the conditional identity on the resulting spaces, at every fixed level $`m`$. We allow arbitrary systems of the indicated independent coefficients and their lower central quotients, including trivial ones. It is enough to show for every bounded continuous mean-zero test $`b`$ of these observations that

```math
\mathbb E[Y b(t)]=o(1), \tag{1}
```

where $`b(t)`$ denotes evaluation at the actual observations. Indeed the unweighted mean of $`Y`$ is $`\mu_I\mu_J+o(1)`$ by the interval estimate. Continuous tests can be approximated in $`L^1`$ of the limiting observation law by bounded continuous tests of compact support, subtracting their means, with uniformly bounded norms. Such approximations suffice by uniform integrability and convergence of the unweighted laws. The same principle applies below to sums of Fourier modes using uniformly bounded approximations.

We induct on the number of presentations plus the total number of offsets. No presentations is the ordinary mean estimate. The induction statement allows arbitrary intervals at the labels and hence arbitrary restrictions to sublists in either position without changing the elections.

## 1. Common prime divisors

For primes $`p\equiv1\bmod m`$ put

```math
e_p=\min_i\nu_p(\gcd(a_i B_i,h_i^T)),
  \qquad J_p=\{(v,w):p^{e_p+1}\mid v,w\},
```

using every entry of each integral speed row. In this section $`Y(\mathcal R)`$ denotes the pair count with the labels restricted to $`\mathcal R`$. We claim, for any fixed $`D_0`$, that

```math
\lim_{p\to\infty}\limsup_N
  \sup_{\mathcal R}|\mathbb E[Y(J_p\cap\mathcal R)b(t)]|=0, \tag{2}
```

where $`\mathcal R`$ ranges over Boolean combinations of at most $`D_0`$ rectangles of labels. This suffices for the deletion procedure below.

Use the shifts $`t\mapsto t+s m/p^{e_p+1}`$, $`0\le s<p`$. As in the [large common divisor calculation](../joint-moments/prime.md#1-pairs-with-greater-common-divisibility), we can replace $`b`$ in this expectation by its shift average with error $`O_{K,b}(1/p)`$. To recall why, discard the winner exclusions involving a divisor tested at $`p`$, always requiring distinct centers. The relaxed product is invariant under these shifts on $`J_p`$. Each extra pair has at least one numerator divisible by $`p`$, of cost $`O_K(1/(pN^2))`$ by applying the distinct-center estimate with the corresponding speed divided by $`p`$.

At a presentation the shifted observation has exactly the form of the [shift lemma](shifts.md), with row

```math
\alpha=p^{-e_p}(a_iB_i,0,h_i^T).
```

The coefficient in physical coordinates is unchanged, since it is a polynomial in horizontal variables alone. For any sequence of primes take subsequences in $`N`$ at each fixed prime realizing the upper limits with all these rows fixed modulo $`p`$. Then take a further subsequence in $`p`$ as in §2 of the lemma, simultaneously at all factors.

The shift average can be replaced by $`P b`$ in the expectation with vanishing error in this order of limits. In fact after truncating the count at any fixed threshold, this follows by Cauchy–Schwarz, the finer-level Haar laws and the shift lemma. Then remove the truncation by uniform integrability. We can first use a constant plus a compactly supported continuous test, so that $`P b`$ is continuous as explained in the lemma.

At least one factor loses a presentation or an offset because some row is nonzero modulo $`p`$. The surviving observation is fixed along the subsequence in $`p`$, in the sense of a fixed change and restriction of the layer variables and a fixed retained set of presentations. Its hypotheses persist. Every newly retained offset is a fixed integer combination of the original offsets, and a bounded window for the new presentation is contained in a fixed bounded window for the original. Restricting the coefficient polynomials in physical coordinates keeps the same original horizontal maps. The reduced projection has mean zero. By induction (1) applies to this smaller system for $`P b`$. For each fixed prime the restricted pairs are a disjoint union of a bounded number of rectangles depending only on $`D_0`$, by refining the sublists on each side. The induction hypothesis applies to each independently even with varying sublists. This proves (2).

## 2. The lift and the centered terms

Use the procedure in [§§2–4 of Prime averages](../joint-moments/prime.md#2-one-common-restriction-for-all-the-primes). We give the details of which bounds are required. Scale $`b`$ to sup norm at most one. Fix $`0<\delta<1`$, take $`D_0=\lceil 1/\delta\rceil+1`$ in (2), and restrict to primes large enough for its inner upper limit to be at most $`\delta^2`$. After extraction, all finite Boolean combinations of the $`J_p`$ have limiting sizes divided by $`N^2`$. Delete the remaining pairs in $`J_p`$ whenever this removes a limiting proportion greater than $`\delta`$. There are at most $`1/\delta`$ deletions, each using a fixed prime. Since $`J_p`$ is a rectangle on the labels, (2) bounds the aggregate effect on (1) by $`\delta`$ in upper limit.

For the fixed set of remaining pairs let $`D_q`$ be their count with the scaled intervals divided by $`q`$. Write $`H_P`$ for the reciprocal sum up to $`P`$ over the primes still under consideration. The [simultaneous lift](../joint-moments/prime.md#3-simultaneous-prime-lifts) gives

```math
\limsup_{P\to\infty}\limsup_N
  \left|\mathbb E D_1(t)b(t)-H_P^{-1}
\sum_{p\le P}p\,\mathbb E D_p(t)b(pt)\right|\ll_K\delta. \tag{3}
```

Indeed the calculation only uses invariance of the test under the further translations at a pair with $`p`$-adic gcd valuation $`\le e_p`$. These change each ordinary frame by right multiplication by an integral shear trivial modulo $`m`$, and keep the physical coefficient unchanged. The terms of large common divisibility on the remaining set cost $`O_K(\delta)`$ in the normalized average. All the mask and interval estimates are as for ordinary tests.

It suffices now to use a single nonzero central mode in any coefficient group, supported over a compact ordinary frame chart, with frequency index fixed there. As in the [coefficient argument](../nil-marks/prime.md#3-a-central-fourier-mode), use the last nonzero lower central term in the product of the current coefficient groups. The zero mode descends to the next quotient, until the unmarked case follows from [the ordinary pair theorem](../joint-moments/prime.md). We need (2) at each quotient, which is allowed there.

For fixed $`p`$ subtract from $`b(pt)`$ the conditional Haar average $`T_p b`$ given the old observations, over the [additional lines and coefficient lifts](../nil-marks/prime.md#2-changing-time-by-a-prime). The evaluation after the transformation uses precisely these data. The remainders in the limiting Haar model are bounded, centered and conditionally independent at distinct primes, so the expectation of the sixth power of their maximum absolute partial sum on $`[Q,2Q)`$ is $`O(Q^3)`$. This follows by the martingale maximal inequality and expansion of the terminal moment. Every finite block passes to this model for these moments.

Thus the [dyadic remainder estimate](../joint-moments/prime.md#4-the-centered-prime-terms) applies. On the block, each pair of possible hits in $`(A_{Q/K})_2`$ contributes for an interval of primes. Summation by parts gives a bound by a constant times $`Q(A_{Q/K})_2`$ times the maximal partial sum. After a fixed truncation on $`A_{Q/K}`$ the $`6/5`$ norm of this factorial pair count in upper limit is $`O_K(Q^{-5/3})`$, uniformly in the truncation, by the cited proof. Remove the truncation on each fixed block by uniform integrability. Hölder gives $`O_K(Q^{1+1/2-5/3})`$ in upper limit for the remainder contribution to the unnormalized sum. This is summable over dyadic $`Q`$, whereas $`H_P\to\infty`$.

## 3. The prime means

The [central mode calculation](../nil-marks/prime.md#3-a-central-fourier-mode) makes $`T_p b`$ zero unless in some factor there is a nonzero extended lattice point with bounded horizontal and layer coordinates and vertical coordinate $`O_b(1/p)`$. Indeed a nonzero bounded frequency in the dual polynomial lattice on the vertically expanded source forces bounded shortest length there. This is precisely the event in the [additional window bound](../joint-moments/triples.md#3-an-additional-lattice-window), summed over finitely many presentations and layers. Using $`D_p\le(A_{p/K})_2`$ and enlarging the fixed window there if necessary gives

```math
\limsup_N\mathbb E D_p\,|T_p b|
  \ll_{K,b}p^{-3}.
```

After multiplication by $`p`$ these bounds are summable. It follows from (3) and the pair deletions that the upper limit in (1) in absolute value is $`O_K(\delta)`$. Letting $`\delta`$ tend to zero proves the result. Increasing finite observations and levels proves the countable version by the characterization of conditional expectation.
