# Low Fourier frequencies and arithmetic projections of rational centers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We study a list $`V`$ of at most $`N`$ distinct positive integers with no upper bound on their sizes. For a fixed constant $`C>0`$ and $`N>8C`$, place an interval $`m/v+I_v`$ at each center $`m/v`$ of speed $`v`$, where $`I_v\subset[-C/(Nv),C/(Nv)]`$. Give it a weight between zero and one depending only on $`v`$ and $`\gcd(m,v)`$. Assume each center in $`\mathbb T=\mathbb R/\mathbb Z`$ has at most one positive weight. This includes the rule that keeps the widest of the centered intervals at each point, breaking ties by a fixed order of speeds.

Let $`X`$ count these weighted intervals at uniform time $`t`$ on $`\mathbb T`$, and write $`r=|V|/N`$.

## 1. Frequency and projection estimates

**Low frequencies.** If all $`v\ge B>0`$, for $`K\ge1`$ and $`0<\beta<1`$ we have

```math
\sum_{0<|k|\le K}|\widehat X(k)|^2
  \ll_{C,\beta} r\min\{1,(K/(NB))^\beta\}.
```

The [frequency proof](frequency.md) uses joint laws of gcds on pairs of numerators, a weighted GCD graph bound and smoothing at scale $`1/K`$. It also controls the discrepancy against an event with few boundary points.

**Arithmetic projections.** Fix a positive integer $`Q`$, set $`b_v=Q/\gcd(Q,v)`$ and write $`Y(y)=\mathbb E[X(t)\mid Qt=y]`$. For uniform $`j\bmod Q`$ put

```math
\tau=\Pr(\text{some } b_v\mid j).
```

If $`D`$ divides every $`b_v`$, then for $`0<\beta<1`$ we have

```math
\operatorname{Var}(Y)=\sum_{k\ne0}|\widehat X(Qk)|^2
  \ll_{C,\beta} r/D+r^{2-\beta}/D^\beta.
```

For arbitrary $`Q`$ and $`0<\epsilon<1/2`$,

```math
\operatorname{Var}(Y)\ll_{C,\epsilon}
r\,\tau^{1/2-\epsilon}.
```

The [common-divisor proof](adic-frequency.md) works by counting displacements after projection. The [general proof](support.md) uses a variance theorem of Koukoulopoulos, Maynard and Yang together with frequency estimates at each dyadic speed scale. Its [average version](support.md#4-an-average-over-projected-centers) replaces $`\tau`$ by the normalized square sum of the projected weights at individual centers.

A [family of examples](projection-example.md) shows that requiring $`\min_v b_v\to\infty`$ does not ensure concentration. One can take the $`b_v`$ prime and the speeds comparable, even with additive energy $`o(N^3)`$ and maximum speed bounded by $`N`$ times an arbitrarily slowly growing factor.

## 2. Applications to the least hitting speed and divisibility

For ordinary hits $`\|vt\|\le1/N`$ let $`p(S)`$ denote the probability of missing every speed in $`S`$. For some absolute constants $`\kappa,c>0`$, sufficiently large $`N`$ and all $`R\ge2`$, we have

```math
p(S)\ll p(V)+\exp\!\left(-c\sqrt{\log R\log(2+\log R)}\right)
```

in each of two settings.

* If at most $`(1/2+\kappa)N`$ speeds exceed $`B`$, use $`S=V\cap [1,RB]`$.
* If at most $`(1/2+\kappa)N`$ speeds fail divisibility by a prime power $`Q=p^a`$, use $`S=V\cap p^{(a-\lfloor\log_pR\rfloor)_+}\mathbb Z`$.

See the [speed cutoff](quantitative-scales.md) and [prime-power cutoff](adic-frequency.md#3-arithmetic-cuts). The extension of the permitted count beyond $`N/2`$ uses [uniform turnover](../uniform-turnover/README.md). These are conditional comparisons of uncovered measures. They leave the Lonely Runner conjecture open.

## 3. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_frequency.py
python3 -IB check_projection.py
```

[The frequency check](check_frequency.py) verifies the local CRT laws, signed difference bounds and every prefix over a full period for all ordered speed pairs through 48. [The projection check](check_projection.py) verifies the effective scales and compares direct lift counts with the projected formula on all endpoints and open cells of finite examples. It also checks the common-divisor, support and projected square-sum bounds used in the proofs. Both checks use the standard library and exact arithmetic.
