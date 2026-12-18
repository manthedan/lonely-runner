# One grid for all sufficiently small multiples of the radius

[Main results and proof index](README.md)

We derive [Theorem 1](README.md#1-results) by the [fixed grid argument](../period-grid/grid.md). Here the transfer input at arbitrary $`X\to\infty`$ permits the larger tolerance.

## 1. Two simultaneous restrictions

Every almost-covering sublist has at least $`m`$ speeds for large $`N`$, by [the common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers) in general and [the retained mass bound](../scale-mass/README.md#6-one-scale-must-carry-a-majority) in the second setting. In particular $`B,G`$ exist, and

```math
B/G\ge2m-N\ge N/50
```

by counting multiples of $`G`$ among the first $`m`$ speeds.

In either setting use the following facts from [the uniform simultaneous restrictions](../uniform-turnover/simultaneous.md#1-combining-the-conditions) and [the explicit version under the progression hypothesis](../near-half/simultaneous.md#2-all-divisors).

* If at most $`bN`$ speeds in an almost cover exceed $`B'>0`$ and at most $`bN`$ fail divisibility by $`s`$, the sublist with

```math
v\le R B',\qquad (s/\gcd(s,L))\mid v
```

still almost covers for any $`R\to\infty`$ and any integer $`L`$ eventually divisible by every fixed positive integer. We may omit the size cutoff.
* If $`Q`$ is the lcm of all divisors occurring on at least $`m`$ speeds of $`V`$, then $`Q/G`$ is a bounded integer. See [the general ratio bound](../tight-divisor/strength.md#3-bounded-ratios-at-fixed-quantiles) and [the second setting](../near-half/simultaneous.md#3-bounded-ratios), where a possibly larger lcm is used.

Apply the first fact with $`s=G`$ and $`B'=B`$. There is a fixed integer $`D`$ such that at least $`m`$ labels have $`v\le DB`$ and $`h=G/\gcd(G,D)`$ dividing $`v`$. Otherwise take failures along $`D=i!`$ for $`i\to\infty`$, contrary to the fact just stated with $`R=L=i!`$. This proves the lower inclusion of (2). The middle one follows from $`N-m\le bN`$.

## 2. The upper inclusion

If the upper inclusion and count at the rounded point fail for every fixed choice of constants, take failures at $`K=i!`$, $`c=1/i`$, $`N>K^3`$ with $`i\to\infty`$. At the offending $`\theta\in\mathcal R_\rho`$ apply Theorem 2 with $`X=i`$. The resulting $`W,r`$ satisfy

```math
\#\{v\in W:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}
  \ge |W|-bN\ge m-bN,
```

since every label of $`W`$ returning within $`\rho`$ is near.

Let $`s`$ be the reduced denominator of $`r`$. Use the first fact in §1 on $`W`$ with $`L=\lfloor\sqrt i\rfloor!`$, $`R=i`$ and $`B'=\rho/|\theta-r|`$ if $`\theta\ne r`$. In that case $`\rho>0`$ by the positive count. If $`\theta=r`$, omit the size cutoff. In either case at least $`m`$ speeds in $`V`$ are divisible by $`s/\gcd(s,L)`$ and satisfy $`v|\theta-r|\le i\rho`$. Hence

```math
s\mid L Q\mid K G,\qquad B|\theta-r|\le i\rho.
```

Indeed $`K/L`$ is eventually divisible by every bounded positive integer. By $`B/G\ge N/50`$, the distance bound $`K\rho/B`$ is less than half the grid spacing, so $`r`$ is the unique nearest grid point, a contradiction.

For the resulting fixed constants the same spacing bound holds for large $`N`$. The intervals at the lower grid are disjoint as well. Measuring both inclusions over one period gives

```math
\frac{2\rho G}{D^2B}\le|\mathcal M_\rho|
  \le|\mathcal R_\rho|\le\frac{2K^2\rho G}B,
```

as asserted.

As in [the original grid result](../period-grid/grid.md#3-further-consequences), integer relations are preserved whenever the errors are small enough. If $`\theta_j\in\mathcal R_{\rho_j}`$, $`0\le\rho_j\le c/N`$ and $`n_j\in\mathbb Z`$ satisfy

```math
\sum_j n_j\theta_j\in\mathbb Z,\qquad
\sum_j |n_j|\rho_j<B/(K^2G),
```

then their nearest grid points $`r_j`$ satisfy $`\sum_j n_j r_j=\sum_j n_j\theta_j`$. Indeed $`KG`$ times the difference is an integer of magnitude less than one.
