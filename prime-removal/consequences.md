# Attainment and a uniform numerical consequence

[Overview](README.md) · [Removal argument](transfer.md)

## 1. A minimizing process

Suppose the class of processes in [the theorem](README.md#1-result) is nonempty. Take a minimizing sequence. Since $`E`$ is compact inside $`(0,\infty)`$, bounded mean coverage bounds the point rates. Pass to a subsequence on which the speed measures converge weakly to a finite measure $`\alpha_*`$ supported on $`E`$, with $`\int(2/x)\,\alpha_*(dx)=m_*(E)`$. Take a further subsequence giving a weak limit of the laws of the point measures as in [the removal proof](transfer.md#3-the-removal-argument). Coverage, stationarity and all projection laws again persist. The first intensity is at most $`ds\,\alpha_*(dx)\,d\lambda`$, and on unequal real times the second factorial measure is at most the square of this measure by the same truncation argument, now without an exceptional part.

Apply [both projection facts](transfer.md#1-two-facts-about-projection-laws). We obtain admissible laws with average mean at most $`m_*(E)`$, so almost every law obtained attains the infimum. By (1) of [the theorem](README.md#1-result), every minimizing law has $`\sum_C W(C)=0`$ almost surely. Thus the [class square identity](../prime-atoms/classes.md#2-detecting-the-weight-in-ordered-pairs) excludes all pairs with recurring displacement, by exhausting bounded gap intervals and using positivity of the lengths.

## 2. An endpoint inequality

We include a numerical consequence using [the quantitative packing argument](../grid-bessel/packing.md). Write $`\nu`$ for the intensity measure of interval lengths $`\ell=2/x`$. Forget the finite marks and translate the center of each interval to its left endpoint. These starts still have intensity $`ds\,\nu(d\ell)`$ and factorial intensity its square. Endpoints at different points are distinct, almost surely, by the pair law. Write

```math
B(t)=\int\min(\ell,t)\,d\nu(\ell),
  \qquad m=\int \ell\,d\nu(\ell).
```

For $`T\ge0`$ let $`e_T`$ be the expected excess $`(X_T-1)_+`$ at zero for the count $`X_T`$ of intervals shortened **at the right** to lengths $`(\ell-T)_+`$, discarding zero lengths. We claim

```math
m-1\ge B(T)-B(T)^2/2+e_T
  \qquad(B(T)\le1). \tag{14}
```

Indeed, at each time count covering intervals for which some earlier start also covers. This counts the excess exactly by omitting the earliest covering interval. For each start separately use as parameter the elapsed time $`t`$ after that start, from zero up to its length. The part with $`t>T`$ accounts exactly for the excess of the shortened intervals by using elapsed time $`t-T`$ instead, since both right endpoints are moved left by $`T`$. Expected lengths per unit start time and occupation at a fixed time agree by stationarity and integration.

For $`0<t<T`$ a start of length greater than $`t`$ has an interval starting earlier that covers at least up to its start, by coverage and local finiteness. If no earlier interval covers through elapsed time $`t`$, there must be one whose remaining duration at the start is in $`[0,t]`$. Given that earlier length $`\ell'`$, the possible earlier start times lie in a range of length $`\min(\ell',t)`$. Counting all such pairs by the product intensity gives an upper bound $`\nu((t,\infty)) B(t)`$ per unit start time. Hence the expected excess from this range is at least

```math
\int_0^T \nu((t,\infty))(1-B(t))\,dt
  =B(T)-B(T)^2/2,
```

which proves (14). This gives $`m\ge3/2`$ by taking $`B(T)=1`$, possible since $`m\ge1`$ by coverage.
## 3. The packing input

Suppose $`m\le1.504`$. Choose $`T`$ so that the shortened mean is $`53/100`$, giving $`0.970\le B(T)\le0.974`$. By (14),

```math
e_T\le m-3/2+(1-B(T))^2/2\le0.00445. \tag{15}
```

Here the proof of [the packing estimate](../grid-bessel/packing.md#1-statement) gives

```math
e_T>0.00461.
```

We specify why that proof applies directly to the stationary process. Use the shortened intervals as the family there, with total mean $`\mu=53/100`$, and take $`h`$ there to leave mean $`2\mu/5`$ after further shortening by $`h`$. Such $`h`$ exists by continuity. Use the **fixed** displacement $`u=h`$ throughout. Any two observations counting measurable pieces of these intervals, with translations allowed to depend on the length, have covariance equal to the expected common-point count by the exact factorial product formula. Thus the [two orthogonal lists](../grid-bessel/packing.md#2-counts-at-a-sequence-of-displacements) there have the stated means, variances and orthogonality exactly since single-interval pieces in each list are disjoint up to endpoints. The common count $`K`$ at two times separated by $`h`$ is the count of intervals further shortened by $`h`$. Its moments and products with either endpoint count are exactly those used in [§3](../grid-bessel/packing.md#3-a-small-change-in-the-excess) there by the same covariance formula. The remaining identities, integer inequality, Bessel estimates and [numerical contradiction](../grid-bessel/packing.md#5-the-numerical-gap) use only these moments, stationarity and the inclusions and differences between pieces. They hold with all limiting quantities replaced by the expectations themselves, including when the argument is used first for $`K`$ of mean $`53/250`$.

The contradiction with (15) proves $`m_*(E)>1.504`$ by §1. In particular at mean two the [class square identity](../prime-atoms/classes.md#2-detecting-the-weight-in-ordered-pairs) and (1) give a proportion below

```math
(2-1.504)^2/4=0.061504
```

for pairs at recurring displacements in any positive finite measure range of gaps, weighting by the two lengths.
