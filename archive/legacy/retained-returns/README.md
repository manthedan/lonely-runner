# A fixed return grid for retained intervals

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We extend the [return criterion using shared centers](../weighted-returns/README.md) to [general retained centers](../uniform-turnover/weighted.md). We make no assumption about the maximum speed.

## 1. Result

Let $`V`$ consist of at most $`N`$ distinct positive integers. At a center $`n/v`$ use the interval of radius $`1/(Nv)`$ if $`f_v(n)=1`$ and omit it otherwise. We require

* each $`f_v`$ is a function of $`\gcd(n,v)`$ with values in $`\{0,1\}`$ and is nonincreasing under divisibility of that gcd,
* at most one speed is retained at each real center.

The missed measure is the probability that a uniform time modulo one belongs to none of the retained intervals. Write

```math
M_f(E)=\frac2N\sum_{v\in E}\frac1v\sum_{0\le n<v}f_v(n).
```

For a rational center $`z`$ modulo one let $`\ell_z(f)=2/(Nv)`$ if the speed $`v`$ is retained there and zero if none is. For $`T\subset V`$ let $`\ell_z(T)`$ be the widest length $`2/(Nw)`$ with $`w\in T`$ and $`w z`$ integral, or zero if none. Use the original $`N`$ throughout. Put

```math
M(T)=\sum_z\ell_z(T),\qquad
C_b(f,T)=\sum_{z:b\ell_z(T)<\ell_z(f)}\ell_z(f)\qquad(b\ge1).
```

Thus a speed retained at $`z`$ pays nothing if any speed in $`T`$ of at most $`b`$ times its size has the same center. That substitute may itself have an empty mask.

For $`\rho\ge0`$ write $`T_\rho(\theta)=\{v\in V:\|v\theta\|\le\rho\}`$, with $`\|\cdot\|`$ the distance to the nearest integer. Put

```math
\mathcal R_\rho(f,b)=\{\theta:C_b(f,T_\rho(\theta))\le1+\delta\},
  \qquad
\mathcal M_\rho=\{\theta:|T_\rho(\theta)|\ge m\},
  \qquad m=\lfloor .51N\rfloor+1.
```

Use $`B_*`$ for the $`m`$-th smallest speed and $`g_*`$ for the largest positive integer dividing at least $`m`$ speeds. Denote a closed $`r`$-neighborhood by $`\mathcal N_r`$.

**Theorem.** There are positive absolute constants $`\delta,\tau`$ such that for every fixed $`b\ge1`$ there exist $`\eta>0`$ and positive integers $`K,D`$ with the following property. For all sufficiently large $`N`$, if the missed measure is at most $`\eta`$, then $`B_*,g_*`$ exist. With $`h_*=g_*/\gcd(g_*,D)`$ and $`0\le\rho\le1/(N(\log N)^K)`$ we have

```math
\mathcal N_{\rho/(DB_*)}(h_*^{-1}\mathbb Z)
\ \subseteq\ \mathcal M_\rho
\ \subseteq\ \mathcal R_\rho(f,b)
\ \subseteq\ \mathcal N_{K\rho/B_*}((K g_*)^{-1}\mathbb Z).
```

For each $`\theta\in\mathcal R_\rho(f,b)`$ the nearest point $`r`$ on the last grid is unique, and

```math
E_\theta=\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}
  \quad\text{satisfies}\quad
M(E_\theta)\ge\tau/(2b),\qquad |E_\theta|\ge\tau N/(4b).
```

For positive $`\rho`$ in the indicated range the measures of both return sets in one period are comparable with $`\rho g_*/B_*`$ by counting the disjoint grid intervals. Indeed $`B_*/g_*>N/50`$ by the number of multiples of $`g_*`$ up to $`B_*`$.

## 2. Consequences

There are two simpler tests for the same upper inclusion.

* If $`M_f(V\setminus T_\rho(\theta))\le1+\delta`$, one may use $`b=1`$. In this case the proof also gives $`M_f(E_\theta)\ge\tau/2`$ with the original masks, and hence at least $`\tau N/4`$ successful speeds.
* If $`\sum_z(\ell_z(f)-\ell_z(T_\rho(\theta)))_+\le1+\delta/2`$, take $`b\ge4/\delta`$. Indeed the full charge on a charged center exceeds its contribution to this sum by at most $`\ell_z(f)/b`$, and $`M_f(V)\le2`$.

The usual smallest-speed election is one choice of the masks. More generally, one may take any priority order on $`V`$ and retain the first available speed at each center, then further thin by nonincreasing functions of the gcd as above. The missed-measure hypothesis refers to the resulting intervals.

## 3. Proof map

* [Averaging over prime coordinates](frequency.md) bounds the Fourier energy of the retained miss event at large orders and the complementary energy of an ordinary union majorant.
* [Preserving the retained centers](remainder.md) gives a smaller list of controlled height that still almost covers with the original masks. The proof first treats very large denominators by a sieve. It then bounds the cost of changing prime coordinates using pairs of centers at the original time.
* [The shared-center charge](credit.md) gives simultaneous speed and divisor restrictions and shows how to apply the charge on the smaller list.
* [Numerator masks at resonant hits](masks.md) averages over the lifts in the height reduction. The resulting fractional masks can be used in the far estimate. At a light projected center we bound their covariance with the avoided congruences by a second replacement of prime coordinates.
* [The two-time comparison](comparison.md) uses the original masks for counting changes. It then obtains one rational direction and the fixed grid by [the final argument for winning masses](../weighted-returns/normalization.md#3-using-one-rational-direction).

## 4. Finite checks

Run the checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_credit.py
python3 -IB check_masks.py
python3 -IB check_replacements.py
```

The [credit check](check_credit.py) tests 3,072 restrictions, 132 prime-power bounds and 8,208 projected deletion decisions. The [mask check](check_masks.py) tests the averaging on lifts and the denominator rule on 138,339 projected centers. Of its 23,308 conditional covariance tests, 626 have positive excess over the product of means. The [replacement check](check_replacements.py) verifies 44,520 conditional variance identities and 980 coordinate replacements, including the witnesses used to bound positive changes. These tests illustrate finite steps in the argument.
