# Marked hits at one and two times

[Statements](README.md) · [Independent tuples](absence.md) · [Applications](elimination.md)

## 1. Limiting records

Use the notation of [Theorem 2](README.md#2-the-profile-theorem). Always use the original election. For uniform time $`t`$ modulo one, take the finite collection of winning centers $`n/v`$ with $`|N(vt-n)|\le1`$. We also use the union of these collections at times $`t,t+u`$, distinguishing the three types

* $`A`$ for a center hit at both times,
* $`B`$ for a center hit only at the first time,
* $`C`$ for a center hit only at the second time.

Take $`u=\lambda h`$ with deterministic $`0<h=h_N=O(1/N)`$, and $`\lambda`$ uniform on a fixed nondegenerate compact interval of positive reals, independently of $`t`$. Use consistent lifts on the line. For large $`N`$ the union sees at most one lift of each center modulo one. We count an individual center only once, allowing separate centers from one label.

Record the frequencies $`a_v`$, the types and all the marks $`d(S)`$ for subsets of the hits, using the corresponding labels. Use the order by speed with ties by numerator. This order restricts consistently to any subcollection. Include $`\lambda`$ when used. Pass to any subsequential distributional limit, by tightness and compactness at each fixed number of hits. Squares of counts are uniformly integrable by the [uniform square theorem](../cluster-pairs/README.md#1-the-theorems), also for the two times by stationarity of each marginal.

The limiting expected counting measure of the individual marks (frequency and type) is denoted by $`\rho`$, conditional on $`\lambda`$ in the two-time case. At one time this is $`\mu`$. For two times, at fixed $`\lambda`$ the label contributions of the three types at finite $`N`$ are

```math
(2\alpha_v/N-s_v(u),s_v(u),s_v(u)),\qquad
s_v(u)=\alpha_v\min(vu,2/N).
\tag{3}
```

Their sums against any continuous function of the frequency converge along a further subsequence uniformly in $`\lambda`$. Indeed the sums are bounded and equicontinuous, since the relative increase of $`s_v`$ is at most that of its positive argument. Extract on a countable dense family of tests. These weak limits are the stated conditional intensities by uniform integrability. In particular each time marginal has intensity $`\mu`$ for almost every $`\lambda`$.

We may track any fixed finite number of atoms of $`\nu`$ by actual sublists. For each such atom $`b`$ take labels in neighborhoods shrinking sufficiently slowly that normalized size and winning mass converge to $`\nu(\{b\})`$ and $`m_b`$. This follows by diagonal selection at continuity radii. Record membership in these sublists at the same time. In the limit membership coincides almost surely at every hit with having frequency exactly $`b`$. Indeed the tracked hits all have frequency $`b`$ and exhaust its expected count at each endpoint. The same argument permits tracking a point of zero mass.

Almost surely any distinct hits $`i,j`$ in the limiting record have

```math
d(\{i,j\})=a_i a_j,
\tag{4}
```

where $`a_i`$ is the limiting mark. For each ordered pair of speeds, the contribution of distinct centers has probability $`O(N^{-2})`$ after averaging the displacement, also for repeated speeds. Here is the bound. Put $`l=\operatorname{lcm}(v,w)`$, and let $`a\ge b`$ be the two interval lengths. Differences of centers are spaced by $`1/l`$ with multiplicity $`\gcd(v,w)`$. Omit zero. At equal times, or if $`h\le a`$, the overlap is $`O(b)`$ on displacements $`O(a)`$. At different times with $`h>a`$, the averaged overlap is $`O(ab/h)`$ on displacements $`O(h)`$ by integrating the overlap kernel, of integral $`ab`$. The constants can depend on the fixed interval for $`\lambda`$. Both bounds give $`O(vwab)=O(N^{-2})`$ after summation. Now use (2), with the diagonal of repeated speeds negligible. As in the [single-frequency argument](../divisibility-panels/rank.md#1-sampling-divisors), all $`d(S)`$ remain simultaneous intersection probabilities of events $`A_i`$ on an auxiliary probability space.

## 2. Sampling the record

For a positive integer $`s`$, sample $`s`$ independent divisors from the law under consideration. Keep the hits whose speeds are divisible by the lcm $`G`$ of the samples, calling the induced subrecord $`K`$. Conditional on the full record, a subset $`S`$ is kept with probability $`d(S)^s`$. This description passes to the limit by finite inclusion-exclusion on each cardinality stratum. In particular all points of frequency one are kept, and none of frequency zero.

For nonnegative mark weights $`g`$ and nonnegative tests $`F`$ of the induced record, in the limit we have

```math
\mathbb E\left[F(K)\sum_{y\notin K}g(y)\right]
  =\mathbb E F(K)\int g(y)(1-a_y^s)\,d\rho(y).
\tag{5}
```

All identities with two times are conditional on $`\lambda`$ for almost every value. At first take $`g`$ bounded and continuous and $`F`$ bounded and continuous on each cardinality stratum. At fixed sampled divisors and displacement, the outside count has conditional mean given $`Gt\bmod1`$ within $`o(1)`$ in $`L^2`$ of its own time mean. Indeed the [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) applies with divisor-union probability at most $`w(G)=o(1)`$. Use the common intervals relative to the first time, and obtain the other types by subtraction from each full count, using a translate at the second endpoint. All errors are uniform.

For the inside record drop prime factors of $`G`$ from the gcd argument in the election masks, solely for use in the bounded test. This record is measurable in $`Gt\bmod1`$, and it changes with probability at most $`4w(G)`$ by counting hits with a numerator divisible by a prime factor of $`G`$. Indeed shifting by $`j/G`$ adds $`jv/G`$ to each inside numerator and preserves all valuations at other primes as far as the gcd requires. Cauchy–Schwarz allows the replacement and its reversal as in the [projection identity](../divisibility-panels/rank.md#1-sampling-divisors).

The time mean of the weighted inside count concentrates over the divisor draws. Each label has deterministic weight $`O_g(1/N)`$ by (3), multiplied by $`1_{\{G\mid v\}}`$. The covariance sum is $`o(1)`$ uniformly because

```math
|d(\{v,w\})^s-a_v^s a_w^s|
  \le s|d(\{v,w\})-a_v a_w|.
```

Its average tends to $`\int g(y)a_y^s\,d\rho(y)`$. Subtracting gives (5) on passage to the limit, including against continuous tests of $`\lambda`$. Equality of finite measures on a countable generating family gives the identity for all bounded Borel tests, simultaneously for all $`s`$ at almost every $`\lambda`$. Extend by monotone convergence to nonnegative tests, with the usual integral interpretation. No convergence of the original third or higher moments is used.
