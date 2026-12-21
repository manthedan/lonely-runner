# Removing alternatives at the same finite coordinate

[Main results and proof index](README.md)

Here we use the dilation argument for a nonnegative covariance measure, as in [Predictable §5](../forecast/predictable.md#5-the-covariance-has-no-positive-delay-mass). The covariance now involves two copies of the conditional intensity. We use the positivity on **both** sides established in [Cells §3](cells.md#3-the-possible-exceptional-pairs).

## 1. Vanishing of the covariance

Take first the Pinsker factor on the canonical process itself. By [the power rule](independence.md#1-entropy-conventions), it is preserved by real shifts and all positive rational dilations. Thus $`(X,\Theta)`$ has these joint law invariances, by uniqueness of conditional expectation. By stationarity, the nonnegative measure (4) off equal times equals

```math
ds\,\Delta(dy,dC,dD),\qquad y=t-s\ne0.
```

Here $`\Delta`$ is locally finite on bounded windows by the pair law and conditional Jensen. For $`q>0`$ rational, simultaneous dilation of $`y,C,D`$ scales $`\Delta`$ on images by $`1/q`$, from the factor $`ds`$ already removed.

Let $`v,w`$ be bounded nonnegative functions of the marks supported on finite windows. By exact pair intensity and conditional Jensen,

```math
\operatorname{Var}\!\left(\int_{[0,T]}v(C)\,\Theta(ds,dC)\right)
  \le T\|v\|_{L^2(\tau)}^2.
```

The covariance for $`v,w`$ on this interval has nonnegative contribution at equal times, since the product of mean measures gives that diagonal zero mass. Hence

```math
\int(T-|y|)_+v(C)w(D)\,d\Delta
  \le T\|v\|_{L^2(\tau)}\|w\|_{L^2(\tau)}.
```

Divide by $`T`$ and use monotone convergence. In particular the marginal $`\gamma`$ on $`C`$ of $`\Delta`$ restricted to $`C,D\in U`$ and all nonzero delays has a density in $`L^2(\tau|_U)`$ for each finite window $`U`$.

Suppose for some $`0<a<b<\infty`$,

```math
\Delta\{a\le|y|\le b,\ C,D\in U\}=\delta>0.
```

Use all primes $`r`$ in the following step, independent of the prime $`p`$ used to separate marks. Select one eligible root on $`U=U_{n,d}`$ and let $`B_r(C)`$ indicate divisibility by $`r`$ of $`d`$ times its finite coordinate. Let $`E_r`$ be the subset of $`U`$ on which $`rC`$ gains eligible roots. The [prime estimates](../sparse-prediction/switch.md#1-prime-blocks) give

```math
\sum_{r<2^{J+1}}r^{-1}\gamma(E_r)=o(\log J),\qquad
  \sup_j\sum_{2^j\le r<2^{j+1}} B_r(C)\in L^2(\tau|_U).
```

For the first, use the estimate with $`\tau`$ then truncate the density of $`\gamma`$. For the second, the selected finite coordinate after multiplying by $`d`$ has law bounded by a constant times Haar probability, and the second factorial moments of the prime counts in the successive blocks sum to a finite number. The square of their supremum is bounded by one plus twice the sum of the second factorial counts.

Now $`rU\subset U`$, and for $`C\in U\setminus E_r`$ we have $`B_r(rC)=1`$. Thus

```math
\Delta\{ra\le|y|\le rb,\ C,D\in U,\ B_r(C)=1\}
  \ge \frac{\delta-\gamma(E_r)}r.
```

The sum of the right sides diverges. Since at a fixed delay only a bounded number of dyadic blocks occur, the sum on the left is bounded by a constant times the integral of the displayed supremum against $`\gamma`$. This is finite by Cauchy–Schwarz. Thus $`\Delta=0`$ by exhaustion.

## 2. The conditional law

The vanishing just proved implies that almost surely $`\Theta^{\otimes2}`$ assigns zero mass to equal $`\lambda`$ at different times. The same was already proved for the actual pair measure. Therefore [formula (3)](cells.md#2-independence-over-zero-entropy-observations) gives the conditional ordered factorial measures of $`X`$ on distinct points in the form

```math
\Theta^{\otimes k}\mathbf1_{\{\text{all times distinct}\}}. \tag{5}
```

Indeed in both measures, restricting to distinct times excludes equal $`\lambda`$ almost surely, by the pair assertion and a countable exhaustion. The process is simple in time.

The law specified by (5) consists of independent marked Bernoulli choices at the time atoms of $`\Theta`$ and a Poisson process on the remaining part. At an atom $`s`$ of mass $`b_s`$ take one point with probability $`b_s`$ and conditional mark distribution $`\Theta(\{s\},dC)/b_s`$. Here $`b_s\le1`$ by simplicity under the conditional law. There are at most countably many such times by a finite-window exhaustion. The stated construction has (5) by independence. These factorial measures determine the law since on each finite window $`B`$ the $`k`$-th conditional factorial moment is at most $`\Theta(B)^k`$. Thus the probability generating functions on all finite subdivisions are determined by their absolutely convergent factorial expansions. This proves the conditional law and independence of disjoint real-time restrictions.

If one uses the Pinsker factor of a larger stationary system containing $`X`$, the same conditional law remains valid. In fact [the zero entropy observation lemma](../sparse-prediction/history.md#1-no-new-information-about-the-future) shows the projection of any bounded variable of the larger zero entropy factor onto $`X`$ belongs to the strict past of $`X`$ before every deterministic cutoff. To see directly that such a projection belongs to the Pinsker factor of $`X`$, one may apply the proof of that lemma first to **finite partitions** of the unit blocks of $`X`$. At each finite stage the projection given the whole two-sided finite partition process belongs to its past tail. This is a zero entropy factor by [Lemma 1's proof](independence.md#2-a-finite-collection-of-factors). Increasing the partitions proves the assertion. Consequently conditioning on the larger zero entropy factor adds no information about $`X`$ beyond its own Pinsker factor.
