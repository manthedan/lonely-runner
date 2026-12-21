# Return moments and the number of speeds on a common grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Simultaneous returns of several integer speeds may come from the same rational time or from several nearby rational times. We estimate the two contributions separately. At radius $`1/N`$, the latter contribute at most $`N^{1/2+o(1)}`$ to the third moment. A bound for products with short integers then improves the error for the full third moment. These estimates require no height restriction on the speeds.

## 1. The third moment

Let $`V`$ be a set of at most $`N`$ distinct positive integers as $`N\to\infty`$. For real $`T>2`$ take $`t`$ uniform modulo one and write

```math
X_T=\#\{v\in V:\|vt\|\le1/T\}.
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. For positive integers $`d,L`$ put

```math
d[L]=\{d,2d,\ldots,Ld\},\qquad
m_d(L)=|V\cap d[L]|,\qquad R_r=\max_{d,L}\frac{m_d(L)^r}{L}.
```

We prove

```math
\boxed{\displaystyle
  \frac2N\max_{d,L}\frac{m_d(L)^3}{L}
  \le\mathbb E X_N^3
  \le (R_2+N^{4/9})N^{o(1)}.}
```

Indeed all $`m_d(L)`$ speeds hit when $`\|dt\|\le1/(NL)`$, giving the first inequality. The upper bound is [equation (12)](applications.md#4-a-second-application-at-the-third-moment).

Consequently, if $`\mathbb E X_N^3\ge N^{1-\eta-o(1)}`$ with $`0\le\eta<5/9`$, there is a grid containing $`m`$ speeds with

```math
m\ge N^{1-\eta-o(1)},\qquad
L\le m^2 N^{\eta-1+o(1)}\le N^{1+\eta+o(1)}.
```

At $`\eta=0`$ this recovers the [third-moment equivalence](../grid-inverse/README.md#the-equivalence) by a different proof. A translated interval $`V=\lceil N^{1+\eta}\rceil+[N]`$ shows the loss in the last length bound can be necessary for grids containing $`N^{1-o(1)}`$ speeds. The present results do not show that almost covering the circle, meaning $`\Pr(X_N=0)\to0`$, forces such a grid.

## 2. Other orders and radii

Let $`T=N^{\lambda+o(1)}`$ with fixed $`\lambda>0`$. For fixed real $`p>2`$ and any fixed integer $`k\ge p`$ with $`\lambda>1/(k-1)`$ put

```math
\delta=\frac{p-2}{k-2}\left(\lambda-\frac1{k-1}\right).
```

The [moment estimates](applications.md) give

```math
\begin{aligned}
  \mathbb E X_T^p
  &\le N^{o(1)}
    \left((N/T)^p+\frac{N^{p-1}}T
    (R_{p-1}/N^{p-2}+N^{-\delta})\right),\\
  \mathbb E\Big|\sum_{v\in V}\sum_{1\le a\le T}
    e^{2\pi i av t}\Big|^p
  &\le (NT)^{p-1}N^{o(1)}
    (R_{p-1}/N^{p-2}+N^{-\delta}).
\end{aligned}
```

The second estimate includes additive energy at $`p=4`$ and applies also to signed multipliers. For example, if $`T=N`$ and that energy is at least $`(NT)^3N^{-\eta-o(1)}`$ with $`0\le\eta<2/3`$, take $`k=4`$. We obtain a grid of occupancy at least $`N^{1-\eta/2-o(1)}`$ and length at most $`N^{1+\eta+o(1)}`$. See [Section 2 of the applications](applications.md#2-a-grid-from-a-moment) for weighted versions and short integer relations.

Also, if $`\Pr(X_T\ge N^{1-o(1)})\ge (NT)^{-1}N^{-\eta-o(1)}`$ with $`0\le\eta<\lambda`$, then there is a grid of length at most $`N^{1+\eta+o(1)}`$ containing $`N^{1-o(1)}`$ speeds. Conditional on this event, with probability tending to one, a single rational center accounts for all but a vanishing fraction of the hits.

## 3. Proof map and finite checks

1. [Counting grids](grids.md) controls hits at one rational center through a weighted gcd sum. A reversible walk gives the incidence bound when the speeds are arbitrarily large.
2. [Hits with distinct centers](mixed.md) gives a bound for all integer moments of the contribution involving two or more centers. A matrix count controls the number of tuples with prescribed sizes of independent short relations.
3. [Applications](applications.md) combines these bounds by summing geometric series and interpolating moments. A second application to three-term relations gives the exponent $`4/9`$.

The proofs above are independent of the following finite checks. Run with Python 3.10 or later.

```sh
python3 -IB check_centers.py
python3 -IB check_normal.py
```

The first script uses exact rational intervals to check 29,748 tuple contributions in aggregate and 101,574 mixed cases for the frequency-rank restriction. The second checks 37,790 choices of minors, 213,527 projected columns and 6,915 shifted sums by integer arithmetic.
