# Limits and exact recovery of the pair law

[Overview](README.md)

## 1. Two facts about projection laws

Use real-stationary, locally finite point measures on $`\mathbb R\times E\times K`$ with finite first intensity per unit time and all the [projection laws](README.md#1-result). These laws hold for every positive integer modulus by successive projections.

First, **coincidences at a real time** have only one finite mark there almost surely. Indeed let $`a`$ be the expected number of distinct occupied times in $`[0,1)`$. For a fixed modulus $`d`$, times used by residue $`j`$ have expected count $`a/d`$ in that interval, by projection and stationarity. Summing gives $`a`$, so almost surely each occupied time there uses just one residue. Exhaust intervals and moduli. Consequently retaining just one point of maximum interval length at each time preserves coverage and commutes with every projection. Ties have identical coordinates. The resulting simple process has distinct real times.

Second, suppose the process has distinct times and factorial pair measure dominated by

```math
(ds\,\alpha_0(dx)\,d\lambda)^{\otimes 2} \tag{13}
```

for some finite speed measure $`\alpha_0`$. Its counts on compact time windows have second moments. After averaging over a common Haar translation of the finite marks and conditioning on the real component speed intensities, we obtain for almost every such intensity measure a law with the first and second intensities of the [original problem](README.md#1-result). Here and below, real stationarity, the projections and any almost sure coverage are preserved. Indeed the common translation preserves (13), and in a projection, conditional on the original residue being used, the induced translation after projection is again uniform on $`K`$. The translation leaves all speeds and times unchanged.

For the proof write $`\eta`$ for the random speed intensity measure in the real ergodic component, read from the time averages. For any $`d`$ the analogous measures $`\eta_j`$ in the projected samples have the same law, with $`\eta=d^{-1}\sum_j\eta_j`$. For each continuous speed test these variables are square integrable, so equality in the second moment inequality gives $`\eta_j=\eta`$ almost surely by countable determination. Thus the component first intensity is $`ds\,\eta(dx)\,d\lambda`$, since this gives exactly the rates on all residue classes. Conditioning on $`\eta`$ preserves the projection laws.
For the pair assertion test by bounded nonnegative functions $`g(\eta)`$ and $`f_1,f_2`$ of the two respective speeds. The resulting measure of difference $`h=(s,a)`$ with $`s>0`$, counting pairs per unit root time, has a bounded density $`F(s,a)`$ against $`ds\,da`$ by (13). For any positive integer $`d`$, its restriction to $`a\in dK`$ maps to the full measure by $`h\mapsto h/d`$. Indeed sum over the $`d`$ possible common residues and use the projection identity with $`\eta`$ unchanged, as the projected root interval has length $`1/d`$. The reference measure has the same rule. Thus the density is invariant under all positive rational dilations wherever the input and output finite coordinates are integral. To see this for $`q/p`$ in lowest terms use the common image under division by $`p`$ and by $`q`$, respectively. Extend to finite adèles by clearing denominators. The [one-variable ergodicity argument](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) shows that $`F`$ is constant almost everywhere.

The constant is

```math
\mathbb E\,g(\eta)\eta(f_1)\eta(f_2).
```

Indeed use counts weighted by $`f_1,f_2`$ on unit intervals at positive separations exceeding one, and average their correlation over increasing real separations with the indicated weight. The mean ergodic theorem gives this expression. The common finite translation ensures that the root finite mark is uniform independently of the finite difference in these integrals, also with $`g`$ inserted. This proves the full pair assertion by disintegration, countable determination and reversal for negative gaps.

## 2. A sequence of complementary laws

Return to a chosen tuple of positive-weight classes and almost every fixed choice of speed measures in [the preliminary data](vectors.md#1-working-at-fixed-class-intensities). For $`k\to\infty`$ set $`\gamma=1/k`$ and choose the preliminary data with this parameter. For all primes $`\ell\le k`$ let $`e_\ell`$ be independent uniform integers in $`[k,2k]`$ and put

```math
D=\prod_{\ell\le k}\ell^{e_\ell}.
```

Use the average of [the short-vector laws](partners.md#1-a-family-of-averages) over these choices. Observe **only the complement points**, forgetting all the other data.
For each $`k`$ choose $`\epsilon<1/k`$ with $`\sqrt2\epsilon<\epsilon_0`$, then $`\sigma`$, then $`J`$, so the following hold before forgetting the data.

* In $`[-k,k]`$ the probability of any selected pair with gap at least $`1/k`$ is at most $`1/k`$, by [the window lemma](shells.md).
* In (8) of [the other-pair estimate](other.md#4-pair-domination) with $`T=2k`$, the upper error per unit root time is at most $`1/k^3`$.

This is possible by the order of the limits and finiteness of the list of $`D`$ at fixed $`k`$. Use the same parameters and the same prime blocks for all those $`D`$, the blocks avoiding all primes through $`k`$. These laws of the complement are stationary with first intensity $`ds\,\beta_0(dx)\,d\lambda`$. The probability they cover the origin is at least $`1-1/k`$.

For each fixed prime $`\ell`$, their distance in total variation from their projections to any residue modulo $`\ell`$ tends to zero. Indeed by (3) of [the fixed modulus projection](vectors.md#3-fixed-modulus-projections), for all large $`k`$ this projection simply changes $`D`$ to $`D/\ell`$ and the physical width $`\beta`$ to $`\beta/\ell`$. The two uniform intervals, for $`e_\ell`$ and $`\log\beta`$, have lengths tending to infinity, so shifting by one and $`\log\ell`$ respectively changes their laws by vanishing amounts.

## 3. The removal argument

The resulting laws are tight for vague convergence of locally finite point measures, allowing multiplicities. Indeed the first intensity bounds counts on each fixed compact window in probability. Taking bounds with summable exceptional probabilities on an exhaustion gives tightness by local compactness and the compactness of the marks. Take a weak limit. Real translations and fixed projections act continuously, since the residue classes are clopen and a compactly supported continuous test pulls back to one of the same type. Thus the limit is stationary and has all the projection laws.
For each fixed time, coverage there is a closed event since eligible points form a compact set. Hence the limit covers every rational time almost surely. The locally finite family with uniformly bounded interval lengths covers the whole line by closedness of its union. By truncating nonnegative continuous tests the limit first intensity is at most $`ds\,\beta_0(dx)\,d\lambda`$.

On distinct real times the factorial pair measure of the limit is bounded by (13) with $`\alpha_0=\beta_0`$. To check this take a continuous compactly supported test with values in $`[0,1]`$ on pairs with strictly increasing times, supported away from the equal-time diagonal. Its integral against the product of the point measure with itself is continuous for vague convergence, by approximation by products on a compact neighborhood and local bounds along any convergent sequence. Truncate this integral at a fixed constant. For all sufficiently large $`k`$ the support is within the range in §2. The selected pairs affect this truncated test in expectation by at most the truncation constant divided by $`k`$. The others contribute at most the product integral plus $`2k/k^3`$, using stationarity to integrate the per-unit-time bound over the root times. Pass to the limit and then remove truncation. Reversal gives the other order, proving the claim.

Apply §1 to retain a maximum length at each time. This cannot increase either the first or the distinct-time second measure. The second bound now applies on the entire space. The mean coverage is at most $`m_0`$. Applying the second part of §1 gives processes satisfying all three conditions of [the problem](README.md#1-result) whose average mean is at most $`m_0`$. Thus $`m_*(E)\le m_0`$.

Since the marked law counts all tuples above a fixed threshold, countable exhaustion of tuple sizes and thresholds proves

```math
\sum_{C\in\mathcal F}W(C)\le m-m_*(E)
```

almost surely for every finite collection $`\mathcal F`$ of positive-weight classes. The nonnegative sum over all classes follows by increasing exhaustion.
