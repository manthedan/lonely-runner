# Strictness by a second observation

[Main results and proof index](README.md)

Under the hypotheses of [the sparse dilation theorem](mean.md), the following strict form of its mean lower bound holds.

```math
\liminf_N \mathbb E X>1. \tag{1}
```

As there, it holds also for the globally elected hits of $`W`$. The positive margin may depend on the sequence. We use [the first mixed identity in a translated layer](../level-pairs/two.md#2-the-mixed-input-in-a-translated-layer), which requires no high-pair hypothesis on $`S`$.

## 1. A tight scale

Suppose the internal mean tends to one after extraction. Among speed prefixes still almost covering along further subsequences take one with minimum limiting number of labels divided by $`N`$, keeping $`N`$ unchanged. Such a prefix exists by the [diagonal minimum argument](../conditional-gap/README.md#1-statement). All the hypotheses are hereditary. The winning masks within a speed prefix are unchanged because a smaller rival of a retained label remains in the prefix. The sparse mean in the prefix is therefore at most one in upper limit, hence tends to one by the dilation theorem. Relabel the prefix as $`V=S\sqcup W`$. We have

```math
m=\lim\mathbb E X=1,\qquad
\sigma=\lim |S|/N\le1/2
```

after extraction.

By [the scale-mass theorem](../scale-mass/README.md) there are a fixed $`C>1`$ and a scale $`B=B_N`$ such that $`[B,CB]`$ carries more than $`53/50`$ of the globally elected mass. Since the entire structural contribution is at most $`1+o(1)`$, the sparse internal winners in this band have total mean at least $`1/20`$ for all large $`N`$.

The scale is tight in the sense that

```math
\lim_{L\to\infty}\limsup_N
N^{-1}\#\{v\in V:v> LB\}=0. \tag{2}
```

Otherwise we could choose $`a_N,b_N\to\infty`$, $`a_N/b_N\to0`$ on a subsequence with positive limiting proportion above $`b_N B`$ and only $`o(N)`$ labels between $`a_N B`$ and $`b_N B`$. Take limits on $`[0,\infty]`$ then successive continuity thresholds. The fast labels above the latter cutoff have global winning mass at most $`2-53/50<1`$. Use [the slow-set averaging argument](../translated-colors/outside.md#2-a-general-lemma-with-a-pair-condition-on-w-alone) on the set avoiding the slow labels up to $`a_NB`$. Its boundary size is $`O(Na_NB)`$ and the largest fast interval has length at most $`2/(Nb_NB)`$. The mean count of fast global winners on that set equals its measure times their winning mass, up to $`o(1)`$. Almost coverage would therefore force the measure to tend to zero, contradicting prefix minimality.

## 2. Two different prefix sizes

Use the structural partition of [the common absence argument](mean.md#3-a-common-absence-event-in-the-structural-list). First choose a finite collection $`\mathcal H`$ of its positive-density parts, discarding parts and layers of zero limiting density, leaving total omitted density less than $`1/100`$. On each of these finitely many retained layers $`v/B`$ is bounded. Indeed a positive proportion of its labels lie below a fixed multiple of $`B`$ by (2). If the horizontal norm of the affine speed form divided by $`B`$ were unbounded, those labels would be in a slab of vanishing width in a bounded horizontal ball, contrary to the shrinking mesh. A single label in the bounded range then bounds the constant coefficient as well. This argument also works on each fixed later part with a bound depending on that part. We need no uniform bound across parts.

Take a small fixed $`c>0`$ and the shift $`h=c/(NB)`$. Choose $`c`$ so that $`Nvh<1/400`$ for all labels in $`\mathcal H`$ and the limiting sparse departure mean satisfies

```math
0<D=\lim\frac1N\sum_{v\in W}\omega_v\min(2,Nvh)<1/10,
```

where $`\omega_v`$ is the internal winning fraction. Here and below we pass to further subsequences. Tightness (2) permits the upper bound and the mass on $`[B,CB]`$ gives the lower bound.

Now choose $`k`$ arbitrarily large and $`\epsilon>0`$ arbitrarily small. Use the dilations of [the conditional estimate (3)](mean.md#2-a-sparse-average-at-fixed-prime-dilations), simultaneously for the full sparse interval and the departures. Write $`X_i=X(p_i t)`$. Write $`U_i`$ for the number of departures, testing the old errors in

```math
[-1,1]\setminus[-1-Nvh,\,1-Nvh],
```

and $`V_i`$ for the number of arrivals, using the opposite set difference. These are intervals up to endpoints. In particular $`X(p_i t+h)=X_i-U_i+V_i`$ up to null sets.

Only now enlarge the integral structural prefix to $`\mathcal H'`$ containing $`\mathcal H`$ and leaving density less than $`1/(1000k)`$. Use the same ordinary observations $`Z`$ and absolutely continuous tests as in the common absence argument for $`\mathcal H'`$. All choices concerning the shift, the number of dilations and the primes have already been made. Use fixed $`\delta=1/100`$ in the real horizontal law, so $`1+1/100<h_0<1+2/100`$ for its vertical spacing $`h_0`$. We claim that the test can ensure both

```math
\begin{aligned}
  \Pr_{\mathrm{test}}(F)&\ge 2/5,\\
  \mathbb E_{\mathrm{test}} T_i&\le1/10\qquad(1\le i\le k),
\end{aligned} \tag{3}
```

where $`F`$ requires no hit from $`S`$ at **any** $`p_i t`$ and no hit from $`\mathcal H`$ at any $`p_i t+h`$. The count $`T_i`$ uses all raw hits at the shifted time $`p_i t+h`$ from the parts outside $`\mathcal H`$.

For the first condition the unshifted estimate already gives at least $`1-\sigma`$ minus at most $`.02`$ from the vertical spacing, arbitrarily small further test errors and at most $`3k`$ times the density outside $`\mathcal H'`$. In the higher-dimensional classes, on the smaller prefix $`\mathcal H`$ any shifted hit is also an unshifted one on this test. Indeed the divided rational column has vertical error at most $`(1+1/400)/p_i`$. A nonzero local vertical coordinate would instead give error at least $`(1+1/200)/p_i`$ using the shear bound there. Thus the same finite-prime argument forces an integral column on the horizontal level and hence an unshifted hit. In horizontal dimension one include the finitely many shifted tests in the short-vector exclusion. For this it suffices to enlarge the unshifted error window to radius two. These bounds give the first inequality of (3).

For the second condition multiply the omitted labels by $`p_i`$ as in the unshifted tail estimate. Partition each fixed part further by the integer part $`l`$ of $`Nvh`$, so its shifted hits are bounded by hits with the error of the multiplied label in $`[-2-l,1-l]`$. We may use the [incidence intensity](../progressions/incidence.md#1-conditional-counts) on each of these fixed error bands. This follows from its window argument with a translated vertical interval, using the same primitive-incidence argument with the vertical indicator supported on the new compact interval. Apply the [horizontal tail estimate](../progressions/horizontal.md#5-bounding-all-tails-with-one-test) with vertical interval of length three and arbitrary translation. On the integral or rational spacing with $`D'=1`$ in (13) there, a length $`3q/h_0`$ interval contains at most $`3q`$ integers. In the $`D'>1`$ estimate, translation has no effect on the integral or the variation of the smoothed interval indicator. The integral is now three. The final error is bounded exactly as there since after the partition the **summed** horizontal densities are still bounded by one. This also applies to those omitted parts that belong to $`\mathcal H'`$, by using the estimate for general layers regardless of the prefix. Extra offsets and one-dimensional layers still have the uniform translation bound. We thus obtain an upper bound of four times the density outside $`\mathcal H`$, plus arbitrarily small test errors, which suffices for (3). There is no loss from signed counting since the reflected labels use reflected bands. Choose the finite-prime bound large and the one-dimensional short-vector neighborhoods small enough to realize (3) for the finitely many primes.

## 3. Comparing the departures

In the joint limit with the ordinary observations,

```math
\mathbb E[U_i V_i\mid Z]=D^2,\qquad
\mathbb E[U_i T_i\mid Z]=D\,\mathbb E[T_i\mid Z]. \tag{4}
```

For the first identity restrict both sparse roles to $`v/B\le L`$ for a fixed large $`L`$. Their intervals are bounded scaled errors for the list $`p_i W`$ and disjoint at each label. Use the [conditional second moments](../joint-moments/README.md#1-statement) with [the improved height exponent](../fourth-stage/applications.md#2-conditional-moments). Increase $`L`$ through continuity values of a subsequential limiting speed law. The discarded probabilities tend to zero by (2) at both times. Monotone convergence in the limiting law gives the assertion. For the second identity use [the mixed identity](../level-pairs/two.md#2-the-mixed-input-in-a-translated-layer) separately at each fixed omitted structural part, on the multiplied labels for both roles. Its shifted interval is bounded on that fixed part by §2. It may be approximated from both sides by a fixed mesh of endpoints. The sparse interval is bounded already. Sum by monotone convergence. These arguments need convergence of the relevant expectations only in the limiting law. All full counts there are the increasing limits of their truncations since the probabilities of any omitted hits tend to zero in the original law. This persists under the test.

On $`F`$ almost coverage gives $`X_i\ge1`$ and $`X_i-U_i+V_i+T_i\ge1`$ for every $`i`$. Thus

```math
U_i\le X_i-1+U_i(V_i+T_i).
```

Indeed if $`U_i<X_i`$ this is immediate, and in the remaining case $`V_i+T_i\ge1`$. Average in $`i`$ and integrate on $`F`$ in the test law. The conditional absolute deviation estimate of [the dilation argument](mean.md#2-a-sparse-average-at-fixed-prime-dilations) applies in this law since the density depends on $`Z`$ only. It applies before restricting to $`F`$ and hence bounds the deviation on $`F`$ as well. Drop the restriction on the two nonnegative products and use (4) and (3). The result is

```math
\frac25 D\le D^2+\frac1{10}D+
  \sqrt{D/k}+\sqrt{1/k}+2\epsilon.
```

This is impossible for sufficiently large $`k`$ and small $`\epsilon`$ since $`0<D<1/10`$ was fixed before those choices. It proves (1).
