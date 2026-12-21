# THM_POSTERIOR_COPIES

[THM_POSTERIOR_COPIES](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_CHART_INPUTS, THM_SPARSE_POSTERIOR].** Use the setting and the extraction of [Sparse Posterior](THM_SPARSE_POSTERIOR.md) Steps 1–4. Write $`p>0,\gamma>0`$ for the limiting miss probabilities of the chart and its complement. The joint miss tends to zero. Use the chart step $`g=g_N`$ and the enlarged countable clock group there. Put $`D=1`$ on a complement miss in the limit. Remove the slow labels of the complement, leaving $`R_N`$.

   **Theorem.** For any fixed number $`d`$ of observers and Lebesgue-almost every $`0<\theta<1/d`$, there are deterministic disjoint sublists $`U_{1,N},\ldots,U_{d,N}`$ of $`R_N`$, each of size $`\theta|R_N|+o(N)`$, with the following properties on a further extraction.
   * Each observer sees only **ordinary binary misses on its one list** at every clock. In the joint limit, the conditional laws of the chart sign class $`\bar A`$ given these separate observations agree almost surely. On $`D=1`$ this common posterior has the actual $`\bar A`$ as an atom.
   * On every strict past with any fixed lead the common law remains recoverable. Any two limiting past observations have joint law with singular mass at least $`\gamma`$ relative to the product of their marginals.
   * The common Fourier obstruction (1)–(2) of [Posterior Spectrum](THM_POSTERIOR_SPECTRUM.md) holds with scores from the single lists and constants allowed to depend on the experiment. The probes are as there, but the lists may contain labels approaching the slow cutoff.

   The lists can have arbitrarily small positive sampling rate. We do not claim recovery from a vanishing rate or individual knowledge that $`D=1`$.

2. **Step 2 [uses 1]. The uncolored data.** Take joint limits of the marked chart, the slow misses and all counts of distinct labels in $`R_N`$ having each nonempty hit pattern on each finite group of clocks. Include all clock translates and denote these data by $`U`$. The means on a fixed group of $`k`$ clocks are bounded in total by $`2k`$, so the count laws are tight. Use countable extraction and discrete convergence for these variables. All incidence counts satisfy the usual restriction identities in the limit. In particular $`U`$ contains the array $`Y_1`$ of miss bits of $`R_N`$.

   For a finite clock set $`J`$ put $`J_i=J`$ composed on the right with real shear $`iL\tau`$ as in Sparse Posterior Step 4. Say a pair of blocks shares a label when the corresponding joint counts see a hit at both. For every $`\epsilon>0`$ one may choose a positive integer $`L`$ such that

```math
\Pr(J_0\text{ shares a label with any }J_i,\ i<0)<\epsilon. \tag{1}
```

Indeed remove fewer than $`\epsilon N/(4|J|)`$ labels by that step. For any finite set of negative indices the probability of a shared hit by a retained label tends to zero. The probability of a deleted label hitting $`J_0`$ is at most $`\epsilon/2`$, paid just once. Pass to the limit and increase the index sets. The estimate concerns the original untrimmed counts.

3. **Step 3 [uses 2].** Give each label independently color $`j`$ with probability $`\theta`$ for each $`j\le d`$, leaving it uncolored otherwise. Write $`Y^j_\theta`$ for its color's miss array. Given $`U`$ the finite-dimensional color experiments use the original random counts and independent coloring of those labels, with one color per label across all occurrences. This holds by conditioning before taking limits, first on bounded counts, then exhausting the tight count distributions. The laws are consistent and equivariant. In particular

```math
\Pr(Y^j_\theta\text{ misses throughout }J\mid U)
  =(1-\theta)^{R_J}, \tag{2}
```

where $`R_J`$ counts the distinct labels hitting somewhere in $`J`$. The same formula at $`\theta=1`$ applies to $`Y_1`$, with $`0^0=1`$. Use only $`U`$ and the colored miss arrays in the extended probability space, omitting any unused randomization.

4. **Step 4 [uses 2,3]. No new zero-entropy information.** If a finite variable $`Z`$ in this extension has entropy rate zero along the shear by $`\tau`$, it is measurable in $`U`$. Indeed let $`B_i`$ be the finite vector of all colored bits on $`J_i`$ and $`Z_i`$ the translates of $`Z`$ under the block shift by $`L\tau`$. The entropy rate of $`Z_i`$ is still zero by subsampling. With conditional entropy in bits, the chain rule gives

```math
H(B_0\mid U)\ \ge\ H(B_0\mid U,Z)\ \ge\
H(B_0\mid U,(B_i)_{i<0}).
```

For the last inequality bound the entropy of $`n`$ successive $`B_i`$ given $`U`$ by the entropy of the corresponding $`n`$ symbols $`Z_i`$ plus $`nH(B_0\mid U,Z)`$, and take rates. The outer difference is at most $`\epsilon d|J|`$, since off the $`U`$-measurable event in (1) the current and previous colors are conditionally independent given $`U`$. The first two quantities are independent of $`L`$. Let $`\epsilon\downarrow0`$. We obtain conditional independence of $`Z`$ and every finite group of color bits given $`U`$, proving measurability.

5. **Step 5 [uses 4, THM_ADELIC_POSTERIOR].** The full clock-invariant sigma field is therefore the invariant field $`\mathcal I`$ of $`U`$. Also

```math
P^j_\theta=\mathcal L(\bar A\mid Y^j_\theta)
```

is $`U`$-measurable, since all its finite partitions have zero rate along $`\tau`$ by [Adelic Posterior](THM_ADELIC_POSTERIOR.md) Step 7. The joint distribution with $`U`$ is the same for each $`j`$, hence all these probability-valued variables agree almost surely. Write $`P_\theta`$ for their common value, with $`P_1`$ the analogous posterior given $`Y_1`$.

6. **Step 6 [uses 5, THM_ADELIC_POSTERIOR]. Detecting actual atoms.** Put $`E_\theta=\{P_\theta(\{\bar A\})>0\}`$. This event is in $`\mathcal I`$ by equivariance. Use countably many indicators of a generating algebra on sign classes, each centered by the original law, as functions $`f`$. For any fixed allowed rate including $`1`$, we have up to null sets

```math
E_\theta=\bigcup_{f,J}
\big\{\mathbb E[f(\bar A)(1-\theta)^{R_J}\mid\mathcal I]\ne0\big\}. \tag{3}
```

For either inclusion note that on any positive invariant event the chart has the original law by shear ergodicity. Off $`E_\theta`$, after further restriction to any such event there, the sign-class conditional law given the first observer is atomless by domination of unnormalized restrictions. Hence it is independent of the observation by Adelic Posterior Step 1. Testing all-miss cylinders and using (2) and Step 5 proves the right side is contained in $`E_\theta`$.

   Conversely if the right side failed on a positive invariant subset of $`E_\theta`$, the sign class there would again be independent of the observation by all the indicated tests and inclusion-exclusion. This is impossible since on $`E_\theta`$ it belongs to the countable list of original atoms computed from that observation, and its marginal is atomless. This proves (3).

7. **Step 7 [uses 6, THM_SPARSE_POSTERIOR].** The conditional expectations on the right in (3) all live on the same uncolored law. Use the power series in $`1-\theta`$, with coefficients $`\mathbb E[f(\bar A)1_{R_J=m}\mid\mathcal I]`$ for $`m\ge0`$. Their absolute sum is bounded by one. Wherever at least one series is nonzero at $`\theta=1`$, it has only countably many zeros in $`0<\theta<1/d`$. By Fubini and (3), for Lebesgue-almost every such rate,

```math
E_1\subseteq E_\theta\quad\text{a.s.}
```

By Sparse Posterior Step 7 the actual sign class belongs on $`D=1`$ to atoms of the subprobability there, which is dominated by $`P_1`$. Consequently $`D=1`$ implies $`E_\theta`$ almost surely at each of these rates.

8. **Step 8 [uses 5,7, THM_ADELIC_POSTERIOR].** Adelic Posterior Step 8 makes each $`P^j_\theta`$ measurable also from any strict integer-shear past on all tracks of the enlarged clocks. For probes with lead $`>H`$, choose one representative per track with $`0\le s/q<1`$ and take sufficiently negative indices. Under a product of two marginal past laws the probability of a shared atom of the two posterior outputs is zero. Indeed the mean of each posterior is the atomless sign-class law, and one may first fix the countable atom list on one side. Under the actual joint law Steps 5 and 7 give probability at least $`\gamma`$, proving singular mass at least $`\gamma`$.

9. **Step 9 [uses 3].** The limit experiment is realized by deterministic disjoint sublists. For any $`[0,1]`$-valued cylinder test on the uncolored variables and colors at $`k`$ clocks, average over time at fixed coloring. Altering one label's color can change this average by at most $`2k/N`$, the union bound for its hits. Independence across labels thus gives variance at most $`2k^2/N`$ by the resampling inequality. This follows also by summing the conditional variances of successive martingale increments, each bounded by half the expected squared resampling difference. The list sizes satisfy the required approximations in probability. Use a countable convergence-determining family, take a sufficiently slow diagonal and choose deterministic colorings. The limiting joint law, and thus the conclusions of Steps 5–8, are preserved.

10. **Step 10 [uses 5,7–9, THM_POSTERIOR_SPECTRUM].** Take $`F`$ of [Chart Spectrum](LEM_CHART_SPECTRUM.md) and $`f=F/\max(1,\|F\|_\infty)`$. Then $`Z=P_\theta f`$ has positive correlation with $`F`$ by Adelic Posterior (1), since Step 7 gives positive probability of atoms. For each observer approximate this **same** $`Z`$ arbitrarily well in $`L^2`$ by a bounded score on a finite binary past. Use one of these scores for the comparison variable in Posterior Spectrum (4), choosing all errors sufficiently small. The joint limit from Step 9 transfers the comparisons, since $`F`$ is bounded continuous on the ordinary lattice. Now Posterior Spectrum Steps 6–7 apply unchanged. The common correlation can depend on the rate and the limiting law.
