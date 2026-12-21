# Translated records and their extension rule

[Results](README.md) · [Mixed circuits and the Poisson law](mixture.md)

Use the hypotheses of [the shifted theorem](README.md#1-several-observations). In this chapter all shifts are deterministic. They can vary with the lists.

## 1. Limits and sampling

Track the points in the observations separately, even when they use the same speed or center. Order first by observation and then by speed. Give each point its observation and color, its frequency $`a_v`$, and its weight $`\beta_{j,v}`$ from the statement. Denote the individual mark by $`l`$. Record also every subset probability $`d(S)`$, using the labels of all the points in the subset. We do not identify any points at this stage.

Restrict to a subsequence with a limit law for these records and write $`\mu`$ for the intensity on individual marks. Indeed the counts are tight by their means, the marks lie in a compact space at each cardinality, and the squares of the counts are uniformly integrable by [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems) at each translate, since the enclosing uncolored count is periodic modulo one. In particular the weight is almost surely positive and the frequency strictly interior at every point. Weights at most $`\epsilon`$ have total intensity at most $`b\epsilon`$ when there are $`b`$ observations. Conditional on the record the numbers $`d(S)`$ are the intersection probabilities of events $`A_i`$ on an auxiliary probability space. This property passes to the limit since at fixed cardinality the possible numbers form the image of a compact simplex.

Within **one observation**, any two distinct points satisfy

```math
d(\{i,j\})=a_i a_j. \tag{3}
```

Indeed, first keep weights above a fixed positive threshold. The mean absolute error hypothesis for pairs then holds without weights on the retained labels. At a fixed pair of speeds the probability of hitting at distinct centers is $`O_R(N^{-2})`$ by [the displacement estimate](../divisibility-panels/rank.md#1-sampling-divisors), using enclosing uncolored intervals. Exhaust the positive weights. We impose no such comparison on different observations.

For a fixed positive integer $`s`$ sample $`s`$ independent divisors of the given law and use their lcm $`G`$. Retain the points at multiples of $`G`$, keeping the induced record $`K`$. The inclusion probability of a subset $`S`$ given the record is $`d(S)^s`$. This determines the sampling in the limit by inclusion-exclusion at each cardinality. For nonnegative measurable tests $`F,h`$ the limiting law satisfies

```math
\mathbb E\left[F(K)\sum_{y\notin K}h(l_y)\right]
  =\mathbb E[F(K)]\int (1-a^s)h\,d\mu. \tag{4}
```

Here is the verification using [fixed-period sampling](../panel-deletion/periods.md#1-sampling-identity). First take bounded continuous tests on each cardinality stratum, uniformly bounded. At each translate separately, the conditional expectation of the weighted outside count given $`Gt\bmod M`$ is within $`o(1)`$ of its time mean in $`L^2`$, uniformly over the fixed draws. Translations commute with this conditional average, so the same estimate from [residue projection](../residue-variance/README.md#1-conditional-first-moments) applies. Indeed $`(G,M)=1`$ eventually and $`\sum_{p\mid G}1/p=o(1)`$ uniformly. In an inside test one can replace the electing and marking gcd by its part coprime to $`G`$, using that part also in the reduced numerator test. As in the fixed-period argument this makes the inside record measurable in $`Gt\bmod M`$. The total probability cost over the translates is at most $`2Rb\sum_{p\mid G}1/p`$ by counting raw hits. Cauchy–Schwarz controls the cost against the outside count.

The time mean of the weighted inside count concentrates over the draws. In **each** observation its variance is bounded by

```math
s\|h\|_\infty^2 N^{-2}\sum_{v,w}\beta_{j,v}\beta_{j,w}
|d(\{v,w\})-a_va_w|
  =o(1).
```

Adding a fixed number of terms preserves concentration by the triangle inequality in $`L^2`$. The mean over the draws uses inclusion probability $`a_v^s`$ for each label. Subtracting from the whole mean gives (4) on passing to the limit. Equality of finite measures and monotone convergence give the stated generality.

## 2. A matroid allowing parallel elements

For a tuple $`S`$ of different points write $`d(S+y)`$ for the probability on adjoining $`y`$. It is unchanged by repetitions. Almost surely $`d(S)>0`$ for all tuples and the ratios $`d(S+y)/d(S)`$ are either $`a_y`$ or one. We give the argument because (3) need not hold across observations.

Work first with points of frequencies in $`[\epsilon,1-\epsilon]`$. Induct on the length $`k`$ of the tuple, assuming $`d(S)\ge\epsilon^k`$ and finite expected tuple count, starting at the empty tuple. Use in (4) a sum over tuples in $`K`$ of weights $`f(S)/d(S)^s`$, where $`f`$ is a bounded nonnegative test of the tuple and its induced data. For $`h`$ supported on the same frequency range we obtain

```math
\mathbb E\sum_S f(S)\sum_{y\notin S}h(l_y)(1-c(S,y)^s)
  =\left(\mathbb E\sum_S f(S)\right)\int (1-a^s)h\,d\mu,
  \qquad c(S,y)=d(S+y)/d(S).
```

Send $`s`$ to infinity. This counts exactly the extensions with $`c(S,y)<1`$. Subtraction and the cases $`s=1,2`$ give zero expected sum of $`(c(S,y)-a_y)^2`$ on these extensions, by using weights $`a_y`$ and one and also the limiting identity with weight $`a_y^2`$.

If $`c(S,y)=1`$, the event $`A_y`$ contains the intersection on $`S`$ up to null sets. Apply the [Bessel bound](../divisor-profiles/absence.md#1-a-direct-sum-over-frequencies) separately in each observation using (3). In each, the sum of $`(1-a_y)/a_y`$ over such points is at most $`(1-d(S))/d(S)`$. This bounds the number of remaining extensions and completes the induction. Exhaust by countably many frequency ranges.

Closure is given by $`d(S+y)=d(S)`$. The [exchange argument](../divisor-profiles/absence.md#1-a-direct-sum-over-frequencies) now gives a matroid, possibly with parallel elements. It has no loops. Two points are parallel precisely when their events agree almost surely. Each parallel class uses at most one point in each observation. Every circuit has a common frequency, since deleting any member of a circuit gives the same product of the other frequencies. On a fixed frequency $`a`$, the subset probabilities are $`a^{r(S)}`$ with $`r`$ the matroid rank. We have also proved

```math
\mathbb E\sum_S f(S)
\sum_{y\notin\operatorname{cl}(S)}h(l_y)
  =\left(\mathbb E\sum_S f(S)\right)\int h\,d\mu. \tag{5}
```

This follows by the limit in $`s`$ and exhaustion. The tuple tests can be nonnegative measurable by monotone convergence.

## 3. The individual observations

Ordered independent pairs have individual mark intensity $`\mu\otimes\mu`$ by (5). A circuit of size at least three contains only independent pairs, so its common frequency must be an atom of the frequency marginal, almost surely.

In any one observation there are no circuits. To check this at an atom $`a`$, track a sufficiently slowly shrinking band around $`a`$ and retain labels with weight above a positive continuity threshold. The tracking can be done by taking successively smaller fixed continuity neighborhoods and then increasing the sample size sufficiently far for convergence on each of them. Thus membership in the band in the limiting record agrees with frequency $`a`$ on the retained weights. These labels obey the homogeneous panel hypotheses without weights by the pair assumption and the shrinking band. Each original winner remains elected after restriction. A circuit of size $`r\ge3`$ would give a limiting subset probability $`a^{r-1}`$, contradicting [the exclusion at every interior frequency](../panel-geometry/README.md#1-the-theorem) since $`a^{r-1}>(a^{r-1}+a^r)/2`$. Exhausting the positive weights and the countably many atoms and sizes proves the claim, with size two already excluded by (3).

Each individual observation consequently has independent Poisson color counts by (5) and the [factorial moment argument](../panel-poisson/README.md#3-counts-and-colors). In particular the limiting total count over all observations has every finite exponential moment, by Hölder. All higher moments used below are in this limiting law.
