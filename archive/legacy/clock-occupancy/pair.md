# The conditional pair comparison

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#3-the-finite-comparison). The first assertion is [the single-bit case of the joint approximation](void.md#4-two-consequences-for-the-comparison). We now verify all changes to the proof of the upper comparison in [prime exchange](../prime-exchange/pairs.md).

## 1. Choosing a sequence of unit rotations

Suppose the second assertion of (4) fails. On a subsequence there are $`\delta>0`$ and sets of $`\kappa`$ of probability at least $`\delta`$ on which the supremum is greater than $`\delta`$. Indeed all the unconditioned means of the nonnegative pair counts have a common bound $`C_0`$, using [the unfiltered distinct-center estimate](../diffuse-speeds/void.md#1-three-estimates) in an enclosing centered box. Make the [cut on effective shifts](influence.md#1-a-cut-on-the-effective-shifts) with $`2C_0\epsilon<\delta/4`$. This only increases $`F^\kappa`$, and the mean $`m`$ can decrease by at most $`2\epsilon`$. Thus a positive discrepancy remains for the reduced rows, still on the indicated sets. Continue with this reduced list, denoting its miss, shifted at the units in use, by $`F`$ and its mean number of hitting centers by $`m`$.

We may select deterministic $`\kappa=\kappa_N`$ from the bad sets so that the following properties hold.

1. For each fixed finite tuple of integral multipliers, the [first approximation of voids](void.md#4-two-consequences-for-the-comparison) holds with error $`o(1)`$ in total variation, uniformly over the sublists. We take the Poisson law at the current $`N`$.
2. For a countable collection of prescribed sequences of additional shifted tests, the [second approximation there](void.md#4-two-consequences-for-the-comparison) holds with error $`o(1)`$. These tests use an extra prime outside $`P`$, an exponent possibly changing with $`N`$, and rows supported on labels with smaller valuation. The needed sequences will be specified in §2.

Indeed each error tends to zero in expectation over $`\kappa`$ and the bad sets have a fixed lower probability. Use Markov's inequality and diagonal selection, satisfying successively larger finite families to vanishing tolerance. The collection in item 2 depends only on deterministic list data.

## 2. Projecting the slow test

Use the [prime-exchange projections](../prime-exchange/projections.md#1-a-single-prime) at primes outside $`P`$ and the factors of the observed level $`D`$. For a subfamily of rows supported on labels with $`\nu_p(h)<a`$, use $`p`$ translates by independent shifts $`j/p^a`$, one in each class of $`j`$ modulo $`p`$. For a sequence as in item 2, the exponential bound of Projections (1) follows with its own merged mean. Indeed their sample mean conditional on $`t`$ averages the miss over the subgroup of order $`p^a`$, and their joint law is approximated by the specified Bernoulli product. The maximal bound uses only conditional expectation over nested subgroups.

Here are all the sequences required in item 2. At a fixed exchange parameter $`k`$ there are finitely many primes in the exchange bands. For each such prime, approximate both kinds of threshold families $`\nu_p(h)\ge a`$ and $`\nu_p(h)<a`$ from inside by grouping the possible **row** counts in bins of width $`N/k^4`$ and taking the smallest member in each nonempty bin. For each of the finitely many sequences of at most one prime from each band, form all intersections of such approximating families as in [the proof with many cuts](../prime-exchange/projections.md#2-many-cuts). For any nonempty intersection to be used as the low part at $`p`$, take $`a`$ one more than its largest $`p`$ valuation. There are boundedly many of these tests in terms of $`k,C,b`$, hence they give only countably many sequences over all $`k`$. Order them deterministically at each $`N`$, padding by empty tests. No arrays, unit choices or observed assignments enter them.

Deleting a row changes its subfamily mean by at most $`2/N`$. Rows with $`p^a\mid h`$ have unchanged miss under any shift by $`j/p^a`$, irrespective of the original translate in (2). The approximation and iteration in that projection proof therefore give its final bound (3), uniformly in the products and all exponents outside the stated exceptional event. In particular we did not require the approximation in item 2 to be uniform over all varying exponents before taking the rotations.

## 3. The averaged miss after projection

Take the full schedules, prime subblocks and arrays $`0\le w_Q\le1`$ of [the rectangle estimate](../prime-exchange/rectangles.md#1-statement). Let $`F_Q`$ be the miss on the rows retained at the thresholds $`a_p`$ for $`p\mid Q`$, requiring $`\nu_p(h)\ge a_p`$ at each such prime. Let $`m_Q`$ be the corresponding merged mean. For each fixed target tolerance $`\zeta>0`$ the conclusion is

```math
\mathbb E_{Q\in\mathcal Q'} w_Q
(e^{m_Q} F_Q(Qt)-1)
\ \le\ \zeta+C_1 b_*+
  C_1(\mathbb E_{Q\in\mathcal Q'} w_Q)J_w(t). \tag{10}
```

Here $`b_*`$ is the volume loss of [the envelope deletion](influence.md#2-deleting-from-the-envelope), $`C_1`$ depends only on $`C,b`$, and $`J_w`$ is an average of indicators with $`O_{k,\zeta,C,b}(N\max L)`$ boundary points and

```math
\limsup_N\int J_w\le\exp(-e^{15k})
```

for large $`k`$, uniformly over the arrays.

Indeed [the influence calculation](influence.md#3-reading-through-two-different-kinds-of-gates) gives the concentration input (5) of the rectangle estimate. Apply [the sampling proof](../prime-exchange/rectangles.md#4-sampling-the-threshold-tests) using rows for all the samples. The expected fraction of rows lost from a threshold intersection by the sample of size $`n`$ is at most $`k/(n+1)`$ by the same exchangeability test, since a newly lost survivor must be a unique strict minimum at a tested prime. This bounds the deterministic mean error by $`2Cb k/(n+1)`$. Shrinking the list still increases its miss indicator.

The sample bad event before deletion concerns only a bounded number of shifted miss bits at the fixed products at this $`k`$. Its probability transfers from the Poisson law by item 1, uniformly in all sample choices, arrays and varying subsets of that finite cube. The union of the boundaries of the bits gives the asserted boundary bound, independently of the shifts. Bounding a bad sample by a constant times the subblock mean of $`w_Q`$ yields the last term of (10). The estimates for $`b_*`$ averaged over schedules hold uniformly along the reduced subsequence, with $`b_*`$ itself bounded for the fixed cut $`K`$.

## 4. Assembly

Apply the [observed pair transport](../prime-exchange/transport.md) with its [fixed-period version](../prime-exchange/residues.md#2-the-transport) to the labels in $`W`$. This uses only their height condition and the assignment rules (3). The factors of $`D`$ and the fixed set $`P`$ of primes can all be avoided in the exchange bands. The input for the averaging after transport is exactly the projected slow miss of §2 at $`Qt`$ and the thresholds $`\nu_p(\gcd(v,w))`$ for a given pair. Failures of the final projection bound can be charged to the target pair counts as in [the projection step of the pair proof](../prime-exchange/pairs.md#2-projecting-the-slow-test). Their uniform integrability follows from [the distinct-center theorem](../cluster-pairs/README.md#1-the-theorems) applied to the two assignments separately.

Use (10) in [the final comparison of product averages](../prime-exchange/pairs.md#3-comparing-the-product-averages). The term $`b_*`$ still costs $`o(1)`$ by the [averaging over schedules](../prime-exchange/transport.md#1-a-schedule-for-each-ordered-pair). For each schedule, type and product, recover the source array from the one target label and its prescribed marks. The [exceptional function estimate](../prime-exchange/exception.md#2-all-arrays-needed-at-the-target) applies with the boundary scale $`\max L`$ by the speed gap. The sum over the array partition uses the summed means of the counts. No union bound over arrays is required.

The transport proof thus gives

```math
\mathbb E[F R]\le e^{-m}\mathbb E R+o(1)
```

on taking $`N\to\infty`$ first, then $`k\to\infty`$ and finally $`\zeta\downarrow0`$. As there, use nonnegative equicontinuous tests for the transport, then outer continuous approximations for rectangles. The unconditioned error tends to zero with the mesh by [the fixed-level pair means](../poisson-rows/levels.md#2-pair-means), applicable under the height condition on $`W`$. This argument allows any sequence of the observed tests at the chosen rotations. Selecting a test witnessing the discrepancy of §1 is now impossible. This proves Theorem 2.
