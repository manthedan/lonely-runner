# Passage to a stationary covering law

[Main results and proof index](README.md)

## 1. Finite windows

Use the laws $`\mu_n`$ of [the conditional averages](averages.md#2-averaging-over-the-symmetries). The mark space of individual roots is locally compact and second countable, using the compact product of the auxiliary label spaces, the normalized speed in $`(0,\infty)`$ and the finite adeles. Each $`\mu_n`$ has the same raw intensity as $`X`$ because it has the same cluster intensity. Therefore the expected counts on compact windows are bounded uniformly. This gives tightness in the vague topology of counting measures, by bounding counts on a compact exhaustion with summable failure probabilities. Pass to a weak limit $`\widetilde\mu`$, denoting the process by $`\widetilde X`$. Its law gives full measure to the closed support of the law of $`X`$, since every $`\mu_n`$ does by (8).

The raw intensity of $`\widetilde X`$ is bounded by the same reference $`ds\,\sigma(d\ell)\,da`$ by truncating integrals of nonnegative continuous functions of compact support. Use finite windows with bounded time, compact speed intervals of null boundary measure, compact open finite-coordinate cuts and continuity bins of auxiliary labels. In particular the limiting process has no roots with infinite tags on the indicated primes.

We justify grouping by time in this limit. Let $`U`$ be the cluster marks meeting one fixed compact root-mark window and put $`u=\tau(U)<\infty`$. On an interval of length $`t`$ the count $`C_t`$ of these times under every $`\mu_n`$ has

```math
\mathbb E C_t=t u,\qquad
\mathbb E C_t(C_t-1)=t^2u^2. \tag{10}
```

By covering any bounded time range by $`O(1/\delta)`$ intervals of length $`3\delta`$, the probability of two distinct such times at distance below $`\delta`$ is $`O(\delta)`$. Thus finite-window tests grouping roots at equal times converge jointly in law along the subsequence. For instance realize the vague convergence almost surely. In a finite window with the stated boundaries the roots converge with multiplicity. Distinct limit times stay separate, and roots converging to a common time can be split at the approximating stage only on the small-distance event just bounded, up to a probability tending to zero for fixed $`\delta`$. Then decrease $`\delta`$.

Equation (10) gives uniform integrability of the time counts. Thus bounded tests of each cluster obtained by finite counts on these windows, vanishing when the window is empty, retain their first moments. Refining to a countable generating family proves that the cluster intensity of $`\widetilde X`$ is $`\eta`$ on the full marked space.

For two disjoint time intervals, first truncate products of these counts and then remove the truncation. The expected product under $`\widetilde\mu`$ is at most the corresponding product of the intensities by the pair measure under $`\mu_n`$. This holds for any pair of finite-window mark tests with values zero or one, using a common refinement. By measure uniqueness on a generating algebra and exhaustion of the off-diagonal time pairs, the ordered factorial pair measure of $`\widetilde X`$ is at most $`\eta\otimes\eta`$. At this stage second-moment convergence is not being assumed.

## 2. Invariance and the second moment

Real translations and fixed positive rational dilations act continuously on the counting measures. Hence $`\widetilde\mu`$ is invariant under them by the exact real stationarity and (9). Equation (9) also gives invariance under each rational shear. To check this, restrict the read roots at the active primes to tags in compact open balls. The action preserves the restriction and is continuous there, with compact inverse images of compact sets. Pass to the limit on these restricted tests, then exhaust the finite tags. Invariance under parameters in $`\mathbb Q_p`$ now follows by approximating them by rationals. On any fixed tag cut and any fixed compact open residue test all sufficiently close parameters act identically on the test. The compact cuts can again be exhausted.

By [cluster rigidity](../cluster-rigidity/README.md#1-statement), stationarity, dilation invariance and the upper pair bound in §1 force the exact factorial measure

```math
\eta\otimes\eta.
```

In particular the second moments in (10) pass without loss.

## 3. Passing the coverage

Every law $`\mu_n`$ gives probability one to a hit at zero. The hit on a compact speed range bounded away from zero is a finite-window test with null boundaries, so passes to the limit. The cost of excluding a set $`E`$ of speeds is at most

```math
2\int_{\{x\in E\}} x^{-1}\,\sigma(d\ell)
```

under every $`\mu_n`$ by the first moment bound. This tends to zero outside increasing compact ranges since $`x^{-1}\sigma(d\ell)`$ is finite. Thus $`\widetilde X`$ hits at zero almost surely.

Apply a shear, a translation by $`-t`$ in the real coordinate, and a dilation by $`q`$. Invariance proves that at every fixed real $`t`$ almost surely there is a root satisfying (3) with $`t`$ in (4). Fubini and countability of the required parameters give the almost-everywhere version simultaneously.

If the speed coordinate is in a fixed compact interval in $`(0,\infty)`$, almost surely only finitely many intervals of each family touch any bounded real interval. Indeed after transforming the process this uses only the expected number of roots at bounded times with integral finite coordinate in the compact range. The union of these closed intervals is then closed, and full measure implies coverage everywhere. This proves [Theorem 1](README.md#2-a-covering-law).
