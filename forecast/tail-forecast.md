# Certain returns recovered from a sparse sublist on both sides

[Main results and proof index](README.md)

Use [Partial disclosure](disclosure.md) and the arithmetic limit of [Finite forecasts](forecast.md) §3. This variant permits observations on both sides of a forecast and gives high confidence from an arbitrarily small deterministic sublist.

## 1. The process consequence

Write $`\Theta=\mathbb E[X\mid\mathcal T]`$ for the intensity conditional on the spatial tail. For any deterministic finite-intensity window $`B`$ let

```math
a_s=\Theta(\{s\}\times B_s).
```

If $`X(B)\ge1`$ almost surely on $`E\in\mathcal T`$, then almost surely on $`E`$ there is at least one time with $`a_s=1`$. Indeed by [Partial disclosure](disclosure.md) the conditional void probability is

```math
\exp(-\Theta^c(B))\prod_{s:\ a_s>0}(1-a_s),
```

where $`\Theta^c`$ omits the time atoms. The sum of the $`a_s`$ and the diffuse mass are finite almost surely since their total expectation is finite. The displayed probability is zero exactly when some factor vanishes. Such a time is certain to have a point in $`B`$, by the conditional law.

The real-shift invariant field is contained modulo null sets in $`\mathcal T`$. Approximate an invariant event in probability by bounded-window events and translate them outside each fixed window, preserving the errors. Thus this assertion applies to the invariant coverage event of [Finite forecasts](forecast.md). By stationarity and Fubini it also works simultaneously for almost every translate of an ordinary hit window on that event. The certain hits alone cover in this conditional sense.

## 2. Finite statement

For every $`0<t\le1`$, $`0<\epsilon<1`$, $`\delta>0`$ and $`H_0>0`$, there is a finite $`K`$ giving the grid alternative of [Finite forecasts](forecast.md) or the following experiment, under the same assumptions $`|V|\le N`$, $`N\ge K`$ and $`p_N(V)<1/K`$.

Use the points, scale $`B\ge H_0N`$, binned marks and bounded complexity of [Finite forecasts](forecast.md). Fix one deterministic sublist $`U\subseteq V`$ with $`|U|\le tN`$. The rule sees only observations from $`U`$ in a finite collection of bounded rational intervals. Observations on both sides are allowed. It may issue one rational forecast $`q`$ from a fixed finite list or abstain. A successful forecast requires an ordinary center of a speed $`v\in V\setminus U`$ with

```math
x=v/B,\qquad |s|\le1/x,\qquad 0<s-q<\delta/x.
```

We can require also that $`s`$ belongs to none of the observed time intervals. The probability of issue exceeds $`1/20`$ and the probability of success given issue exceeds $`1-\epsilon`$. In an independent control the latter probability is at most $`\delta`$ by the usual first moment estimate.

The intervals and output offsets are all fixed before drawing $`T`$. The permitted use of information from either side is the difference from the strict chronological rules of [Finite forecasts](forecast.md). Here we require the target center itself to lie outside every observation interval. The size of a time gap around it is not prescribed.

## 3. Independent selections

Suppose the finite conclusion fails along a sequence as $`K\to\infty`$. Use the process $`X`$ and the canonical shift-invariant event $`E`$ of probability greater than $`1/12`$ in [Finite forecasts](forecast.md) §3. Use the ordinary hit window $`B_*`$ there. For an arbitrarily small error $`\zeta>0`$ choose $`D`$ so large that on $`E`$ except for probability $`\zeta`$, there is a time in $`[-D,D]`$ with $`a_s=1`$ for $`B_*`$. Select the first such time $`S`$, issuing only on $`E`$ and only when such a time exists. This is a $`\mathcal T`$-measurable choice since $`\Theta(B_*)<\infty`$ and these times are atoms of its time projection. The point at $`S`$ has an ordinary hit almost surely when issue occurs.

Fix a compact rational speed interval $`J_0`$ for which the ordinary root at a successful time can be witnessed with $`x\in J_0`$ up to probability $`\zeta`$. This follows by exhausting the ordinary window and ignoring the zero-intensity boundary. Choose a finite grid of rational output offsets on the bounded range, rounding $`S`$ strictly down by a positive amount less than $`\delta/\max J_0`$. The resulting ideal decision, including abstention, is $`\mathcal T`$-measurable. The unconditional probability of its issue is at least $`1/12-\zeta`$ and that of issue with failure at most $`\zeta`$.

Independently retain each root with probability $`u\le t/2`$ chosen positive and so small that $`2u<\zeta`$. Also retain each cluster independently with probability $`0<\lambda<\zeta`$, independently of the root coins. Observe only retained roots in retained clusters. The ideal decision remains measurable in this sample. To verify this, first retain clusters, obtaining $`X'`$. This process still satisfies the assumptions of [Partial disclosure](disclosure.md) by independent thinning, with its new intensity. Moreover $`\mathcal T_X\subseteq\mathcal T_{X'}`$ modulo null sets. Indeed the whole-cluster version of [Partial disclosure](disclosure.md) §6 recovers each tail event of $`X`$ from an arbitrarily small fraction of clusters, omitting any fixed compact cluster window. Simulate these further selections from $`X'`$ and average out the extra coins. Then apply root disclosure to $`X'`$ and the fraction $`u`$.

The original point at $`S`$ lies in a retained cluster with probability at most $`\lambda`$ since it was selected from $`X`$ before these coins. The probability that any ordinary witnessing root of $`X`$ anywhere in $`B_*`$ was selected by the root coins is at most $`2u`$ by the raw intensity bound. Thus with at most $`2\zeta`$ additional error, the ideal success uses an unretained root and its cluster was discarded by the whole-cluster coin.

## 4. Fixing the observations

Approximate the ideal decision by a finite partition of observations of the doubly selected process with total error below $`\zeta`$. Use increasing compact speed windows containing $`J_0`$, fixed rational time boundaries, refining bins, increasing moduli by divisibility and count caps, as in [Finite forecasts](forecast.md). These generate the observed process. Keep the finite experiment now fixed.

We may realize the independent cluster choices on these finite windows by a random selection of a deterministic finite set of time cells. Subdivide the bounded observation range into a sufficiently fine rational partition, refining the endpoints of the test intervals. On every realization there are only finitely many distinct relevant times of the original process before either selection. Include the ideal time $`S`$ among the times considered when it exists. For sufficiently small mesh, with probability at least $`1-\zeta`$ no cell contains two distinct such times. Independently choose each cell with probability $`\lambda`$ and record the observations only on chosen cells. Conditional on the original configuration and root coins, on the separation event these choices have exactly the law of independent cluster coins on the relevant times. Include the coin at $`S`$ in this coupling. In particular the witnessing time is outside every chosen cell whenever it lies in this range and its cluster was discarded. The tests on the original intervals are computed from the selected subintervals, using sufficiently large finite count caps for sums.

With these choices the probability of issue is at least $`1/12-3\zeta`$ and the probability of issue with failure at most $`5\zeta`$, where failure includes the extra location restriction. These bounds allow arbitrary additional slack by decreasing $`\zeta`$.

Pass to the original lists using one independent coin of probability $`u`$ per speed and one independent coin of probability $`\lambda`$ per fixed time cell. As in [Sampling the strict past](strict-sparse.md) §6, the separation $`N/(d\max J)`$ of centers at one speed shows that in the bounded test and scoring windows independent root coins are exactly independent speed coins for large $`N`$. The grouped observations converge, and the deterministic cell boundaries in the extra location restriction have zero intensity. The coupling of the finitely many cells and roots, and the disposal of the removed speeds in the construction of [Return history](../return-history/README.md), therefore give convergence of the two indicated probabilities. The ideal time $`S`$ is only used to estimate those probabilities in the limit.

Finally average over the choices of the speed sublist and cells. For a given choice put $`p=\Pr(\text{issue})`$, $`e=\Pr(\text{issue and failure})`$. For $`\zeta`$ sufficiently small relative to $`\epsilon`$, the average of $`p-e/\epsilon`$ exceeds $`1/16`$ for all sufficiently large indices. Choices with $`|U|>tN`$ have probability tending to zero by the Bernoulli variance bound. Some remaining deterministic choice therefore has $`p-e/\epsilon>1/20`$, which gives both strict conclusions. The total complexity is fixed, contradicting the sequence. This proves the finite statement.
