# Sampling in broad windows

[Proof guide](README.md#3-proof-for-the-prime-field)

Use the single-assignment prime-field setting there. The argument follows [Panel Lines, scaling §§1–3](../panel-lines/scaling.md) and [Panel Fourier, samples](../panel-fourier/samples.md). We need to justify the arithmetic comparisons when there may be many pairs of small height and the only triple test is the equation of the tags.

## 1. Limits and the scaling law

Suppose some fixed window has elected triangles with probability bounded below. Take limits on a further subsequence in all of a countable family of fixed radii, including that window, all positive integers and their quotients by primes. Use the elected count, an enumeration of the hits, the truth value of (2) for each ordered triple, and the displacement records of [Common Factors](../common-factors/limits.md#1-sampling-and-the-dichotomy). Use the discrete topology on each finite test and the one-point compactification on positive integers recording $`k`$. Counts are tight by first moments, and their squares are uniformly integrable at each fixed radius by [the distinct-center tail](../ratio-root/unequal.md#1-statement).

At any fixed radius $`R`$ write $`X_R`$ for the limiting hit count and $`\Theta_R`$ for the ordered triangle count in this law. There are almost surely no equal tags at distinct hits by the pair estimate and (1). In particular the finite relation table in the limit is realizable by an injective assignment in a finite vector space over $`\mathbb F_\ell`$. Indeed at fixed cardinality each table is a discrete test, so every table of positive limiting probability is realized at some finite stage without tag collisions. Each pair in specified roles then has at most one completion. Thus $`\Theta_R\le X_R^2`$, even though we make no claim of convergence of finite triangle means.

We prove

```math
\mathbb E\Theta_R=\tau R^2 \tag{8}
```

with one $`\tau>0`$. First, [the lifting result](lift.md) puts every triangle on the infinite side of the Common Factors dichotomy, by testing each fixed bound on $`k`$. Consequently at each pair in a limiting triangle, all but $`O(U(P)^{9/10})`$ of the recorded displacement primes through $`P`$ belong to all three pairs, where $`U(P)=\sum_{p\le P}1/p`$.

Here is the precise use of large pair heights. At finite $`N`$ each triangle has

```math
H(v_i,v_j)/N\ge k/(2R)
```

at every pair. Thus along the chosen subsequence we may insert a lower cutoff $`H(v_i,v_j)/N\ge L_N\to\infty`$ on the pairs of the triangles we test at fixed radii, with probability loss tending to zero, taking $`L_N`$ slowly enough. We use this when the count of triangles is already truncated by an upper bound on the total hits. For estimates in a limiting configuration at finite cardinality it has no effect.

On those pairs the [arithmetic replacement in the pair integral](../sparse-pairs/mixed.md#arithmetic-in-a-pair-integral) assigns weight $`4R^2/N^2`$ per ordered label pair, with independent Haar integer numerators for the tests of gcds and fixed residues. The error after summation is $`o(1)`$. Only distinct centers are used. The replacement is valid restricted to these pairs even though the rest of the list can have many small pairs. Indeed the [proof in Scale Mass §3](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) discards bounded height ratios by the large-pair assumption. Here they are already excluded. The exceptional large-prime count (5) there applies on the whole list without restrictions, with summable error over dyadic height ratios tending to infinity. The remaining replacement, including the fixed congruence version, has uniform error tending to zero per pair in units of $`1/N^2`$. We use time on a period divisible by every fixed modulus under test, for instance $`N!`$.

For finite families $`F`$ of primes put $`H_F=\sum_{p\in F}1/p`$ and let $`\Theta_R(p)`$ count only the triangles having $`p`$ common. For families with $`H_F\to\infty`$ and $`H_F\gg U(\max F)`$,

```math
H_F^{-1}\sum_{p\in F}\Theta_R(p)
  \longrightarrow\Theta_R\quad\text{in }L^1. \tag{9}
```

Indeed the expected sum over triangles of the square of the first pair's prime count in $`F`$ minus $`H_F`$, with the difference taken before squaring, is at most $`4R^2H_F`$. First bound at a fixed hit cutoff and require no tag collisions. Charge once per first pair, use the large-height cutoff and drop election for the upper bound. The determinant in the replacement has the divisibility law of a Haar integer by coprimality of its two coefficients. Take the limit at fixed $`F`$ and then remove the hit cutoff. This gives (9) for the first-pair count by Cauchy–Schwarz. The missing primes cost $`o(H_F)`$ per limiting triangle almost surely by the dichotomy. The normalized first-pair sums converge in $`L^1`$, so also dominate this last error uniformly integrably.

For a prime $`q`$ take simultaneous limits

```math
\delta_q=\lim_N\frac1N\sum_v
\mathbb E_{n\bmod v}\big(r_v(n)-r_v(qn)\big)\ge0.
```

At Haar integer $`n`$ the law of $`qn`$ is the law of $`n`$ given $`q\mid n`$. Cauchy–Schwarz and independence of the prime coordinates give

```math
\sum_{q\in F}\delta_q/q\le\sqrt{H_F}. \tag{10}
```

For distinct fixed primes $`p,q`$ with $`qR/p\le S`$, [the prime exchange](../panel-lines/scaling.md#2-trading-one-prime-for-another) yields at fixed positive integer $`A`$

```math
(1-3/p-3/q)\mathbb E[\Theta_R(p)\mathbf1_{\{X_R\le A\}}]
  \le (p/q)\mathbb E\Theta_S(q)+O_{R,A}(p^{-2}+\delta_q/p). \tag{11}
```

We detail the hypotheses behind that application.

* At the finite source impose the large-height cutoff just described on every pair. Discard squareful determinants at $`p`$ and hits failing the election test $`r_v^{(p)}(qn)`$, where the superscript removes the prime $`p`$ from the gcd test. The former cost is $`O_{R,A}(1/p^2)`$ by the pair calculation. Charge the latter at a pair with $`p\mid D`$ using the test $`r_v^{(p)}(n)-r_v^{(p)}(qn)=1`$. This test ignores $`p`$, so the joint probability in the replacement is $`1/p`$ times a loss probability bounded by the ordinary loss divided by $`1-1/p`$. Sum over labels to get the second error in (11).
* Divide by $`p`$ and multiply by $`q`$ with the minimum-valuation shifts of the cited exchange. The labels and hence the ordered relation are unchanged. The branch calculation gives success probability at least $`1-3/p-3/q`$ and image density at most $`p/q`$ per ordered target triple. It uses only the gcd masks and divisibilities. To pass to the limit at fixed primes, truncate the target count at $`B`$. The omitted charge is at most an absolute constant times $`(p/q)A`$ times the finite target second moment above $`B`$, by using a pair containing both minima as in that exchange. This tends to zero uniformly as $`B\to\infty`$. At fixed cutoffs the discrete relation tests pass to the limit.

Match distinct primes with $`l<q/p<S/R`$ for fixed $`0<l<S/R`$, using [the matched families](../panel-lines/scaling.md#3-the-election-cost-and-the-limit) with both reciprocal sums divergent and comparable to $`U`$ at their endpoints. Sum (11) and divide by the reciprocal sum over $`p`$. By (9) and (10) the errors vanish and

```math
\mathbb E[\Theta_R\mathbf1_{\{X_R\le A\}}]
  \le l^{-2}\mathbb E\Theta_S.
```

Indeed $`p/q\le1/l`$ and the reciprocal sum over $`q`$ is at most $`1/l`$ times that over $`p`$. Send $`A\to\infty`$ and $`l\uparrow S/R`$. Interchanging the radii gives (8), with positivity from the original event.

## 2. Divisor subsets without pair sparsity

Pass to limits also for the bits of divisibility of each numerator by fixed primes on the lift $`[0,N!)`$. For each fixed squarefree $`d`$ let $`U_d`$ select the hits with $`d\mid n`$, and take $`U_1`$ to be the full set. Dividing the lift by $`d`$, the finite count has the law of the count at radius $`R/d`$ with masks $`r_v(dn)`$. These are periodic functions of the gcd with $`v`$, and they are bounded by $`r_v(n)`$. Consequently the count has total weight at most one at each center. In the limit,

```math
\mathbb E|U_d|=\mu_d R,\qquad
\operatorname{Var}|U_d|\ll R(1+R)^{1/2},\qquad
\mu_d=\lim_N\frac2{Nd}\sum_v\mathbb E_{n\bmod v}r_v(dn). \tag{12}
```

Indeed apply [Projection Cuts, scales (3)](../projection-cuts/scales.md#1-symmetric-intervals-and-triangles) to the rows at each reduced denominator, which have a common radius per speed and weight independent of reduced numerator. Use the estimate with interval $`[-1,1]`$ and physical radius $`R/(Ndv)`$. The mean is at most $`2R/d`$, and squares are uniformly integrable at each fixed radius. This replaces the variance argument based on large pair heights in [Panel Fourier, samples §2](../panel-fourier/samples.md#2-removing-the-bias-in-divisibility).

Put $`\mu=\mu_1`$. It follows that $`X_R/R\to\mu`$ in $`L^2`$ as $`R\to\infty`$ through the integers. At each fixed prime $`p`$, compare the subset $`U_p`$ at radius $`R`$ with the full count at $`s=R/p`$ after division. The former is a subset of the latter with expected number lost $`2s\delta_p`$. This comparison passes to a further joint limit at fixed $`R,p`$, including the triangle relation on all retained labels. Writing $`B`$ for the number lost there, the number of missing triangles is at most $`3 B X_s`$ by the completion cap in each orientation. Now

```math
\mathbb E[B X_s]
  \le 2\mu s^2\delta_p+
  (\mathbb E X_s^2)^{1/2}(\operatorname{Var} X_s)^{1/2}.
```

Thus with $`\Theta_R(U_p)`$ counting triangles on the subset, (8) and (12) give

```math
\liminf_{R\to\infty}p^2 R^{-2}\mathbb E\Theta_R(U_p)
  \ge\tau-6\mu\delta_p. \tag{13}
```

We can enlarge the subsets to $`Z_p\supseteq U_p`$ with

```math
|Z_p|/R\to\mu/p,\qquad
|Z_p\cap Z_q|/R\to\mu/(pq)\quad(p\ne q) \tag{14}
```

in probability for each fixed pair. Use the coupling of [Panel Fourier, samples §2](../panel-fourier/samples.md#2-removing-the-bias-in-divisibility). At finite $`N`$ and one label the Haar numerator conditioned on winning has divisibility bits dominated by independent bits of means $`1/p`$. After exposing earlier bits, winning is still decreasing in the next prime valuation. Couple successively using independent uniforms, mixing over labels with masses $`2\mathbb E r_v(n)/N`$. In a limit the upper-bit marginal is $`\mu`$ times the independent law. At each fixed initial segment, empirical lower-bit counts divided by $`R`$ converge in probability to the corresponding lower marginal masses by (12) and inclusion-exclusion. At each hit independently sample upper bits given the lower ones from this coupling. Any pattern of lower mass zero occurs almost surely nowhere in the limiting configuration by its zero mean. Conditional variances of the upper counts are bounded by $`X_R`$. Using increasingly long initial segments sufficiently slowly as $`R\to\infty`$ gives (14), keeping $`Z_p=U_p`$ at unused primes.

## 3. Additive sampling

Choose a realization of each finite limiting relation table by distinct vectors over $`\mathbb F_\ell`$, using the same vectors for its restrictions. There are only countably many tables, so we can fix such choices in advance. Write $`D`$ for the set of vectors and $`D_p`$ for the subset corresponding to $`Z_p`$. For $`T(D)`$ counting all ordered solutions of $`x+y=z`$ in $`D`$,

```math
T(D)=\Theta_R+O(X_R),\qquad
T(D_p)=\Theta_R(Z_p)+O(X_R).
```

Indeed at most $`3|D|`$ solutions repeat an entry, also in characteristic two.

Use the primes $`\mathcal P`$ of [the index obstruction](../panel-fourier/primes.md#1-divergence), with divergent reciprocal sum. Pass to a further joint distributional limit as $`R\to\infty`$ of

```math
T(D)/R^2,\qquad p^2 T(D_p)/R^2
```

and the sizes in (14) and $`|D|/R`$, for all these fixed primes and pairs. Tightness and convergence of expectations at fixed primes follow from $`T(D_p)\le T(D)\le X_R^2`$ and $`L^2`$ convergence of $`X_R/R`$. Write $`b,b_p`$ for the limiting triangle coordinates. Then

```math
\mathbb E b=\tau,\qquad
\mathbb E b_p\ge\tau-6\mu\delta_p,\qquad
0\le b_p\le\mu^2.
```

The last bound uses $`T(D_p)\le|D_p|^2`$ and (14), and holds almost surely simultaneously.

Apply [the additive sampling theorem](../panel-fourier/fourier.md#1-a-sampling-theorem) with $`L=R`$ and limiting density $`\mu`$. Almost surely,

```math
\limsup_{Y\to\infty}
  \frac{\sum_{p\in\mathcal P,\ p\le Y} b_p/p}
{\sum_{p\in\mathcal P,\ p\le Y} 1/p}
  \le (1-\epsilon)b
```

for a fixed $`\epsilon>0`$. Indeed at any support point with the prescribed size coordinates, take nested open neighborhoods fixing increasing finite sets of coordinates with decreasing tolerances. The neighborhoods have positive probability along sufficiently late indices, giving a deterministic sequence realizing those limits. This works on a full measure set by the countable base. The upper Fatou inequality and (10) now give $`\tau\le(1-\epsilon)\tau`$, impossible.

The prime field is fixed in the color projection and in the cited additive sampling result. The latter uses [small subspaces](../panel-fourier/subspaces.md#1-a-large-subset-in-a-small-subspace) at fixed exponent, Fourier analysis on products of the field, and the strict estimate at indices separated from its powers. Neither the common-factor proof nor the prime exchange requires any field structure once (3) and the completion cap are available. This finishes Theorem 1.
