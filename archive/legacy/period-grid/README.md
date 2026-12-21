# A fixed grid and the measure of simultaneous returns

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals of the Lonely Runner problem cover nearly the whole circle. How often can a majority of the speeds come back close to zero at the same time? We show that just two integers from the list determine the order of this probability at all sufficiently fine tolerances. The same rational grid works for every tolerance and every choice of the returning speeds.

Let $`V`$ consist of at most $`N`$ distinct positive integers, with no upper bound on their sizes. For uniform time on the circle put

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V).
```

Here the norm denotes distance to the nearest integer. An almost cover is a sequence with $`p_N(V)\to0`$. A return with tolerance $`\rho`$ for speed $`v`$ means $`\|v\theta\|\le\rho`$.

## 1. The two integers and the grid

Put $`m=\lfloor .51N\rfloor+1`$. Take $`B`$ to be the $`m`$-th smallest speed and $`g`$ the largest integer dividing at least $`m`$ speeds. For fixed $`0<\epsilon\le .01`$ consider two sets of times

```math
\begin{aligned}
  \mathcal M_\rho&=\{\theta:\text{at least }m\text{ speeds return}\},\\
  \mathcal R_\rho&=\{\theta:\text{at most }(1/2-\epsilon)N\text{ speeds fail to return}\}.
\end{aligned}
```

The second definition counts failures even for lists shorter than $`N`$. Write $`\mathcal N_\delta(S)`$ for the closed $`\delta`$-neighborhood of $`S`$ in $`\mathbb R`$. All the sets of times are periodic with period one.

**Theorem 1.** There are positive integers $`K,D`$ and a constant $`\eta>0`$ depending only on $`\epsilon`$ such that for all sufficiently large $`N`$ with $`p_N(V)\le\eta`$, the integers $`B,g`$ exist. Put $`h=g/\gcd(g,D)`$. For every

```math
0\le \rho\le \frac1{N(\log N)^K}
```

we have

```math
\mathcal N_{\rho/(DB)}(h^{-1}\mathbb Z)
\ \subseteq\ \mathcal M_\rho
\ \subseteq\ \mathcal R_\rho
\ \subseteq\ \mathcal N_{K\rho/B}((K g)^{-1}\mathbb Z).
```

In particular, for positive $`\rho`$ in this range the measures in one period satisfy

```math
\boxed{\displaystyle
  |\mathcal M_\rho|\asymp_\epsilon|\mathcal R_\rho|
  \asymp_\epsilon\frac{\rho g}{B}\ll_\epsilon\frac{\rho}{N}.}
```

For each $`\theta\in\mathcal R_\rho`$ there is a unique nearest point $`r`$ on the final grid. More than $`(.01+\epsilon)N`$ of the speeds have $`v r\in\mathbb Z`$ and $`|v(\theta-r)|\le\rho`$. The [proof](grid.md) also gives one sublist working for all the rounded points, and a range of integer relations preserved by the rounding.

For example $`V=\{1,\ldots,N\}`$ covers at radius $`1/N`$ by the pigeonhole principle. It has $`g=1`$ and $`B=m`$. Thus the order $`\rho/N`$ is attained. Among almost covers, attaining this order at even one positive tolerance per list in the indicated range implies that for **every** $`W_N\to\infty`$ there are sublists still almost covering of normalized height at most $`N W_N`$. Normalized height means the maximum divided by the gcd.

## 2. More exceptions without a short progression

**Theorem 2.** There are absolute constants $`K,D,\eta`$ for which the same inclusions and measure bounds hold with the following changes.

* In addition to $`p_N(V)\le\eta`$, assume that for every positive integer $`a`$ at most $`\eta N`$ speeds are in $`a\{1,\ldots,\lfloor KN\rfloor\}`$.
* Use $`m=\lceil .749 N\rceil`$ throughout, including in $`B,g`$. Allow at most $`.50023N`$ failures in $`\mathcal R_\rho`$.

The [proof with seventeen times](sparse.md) gives more than $`.2497N`$ speeds satisfying the exact rounding conclusion for each such return. The extra hypothesis holds eventually for every fixed $`K,\eta>0`$ if the additive energy of $`V`$ is $`o(N^3)`$, by Cauchy–Schwarz on sums in the progression.

The constants in these theorems are ineffective. We do not prove the same estimate for all tolerances $`o(1/N)`$ or settle the clearance conjecture.

## 3. Proof map

For tolerance $`1/(NX)`$ the [earlier approximate period theorem](../common-periods/README.md) required $`\log X/((\log\log N)^3\log\log\log N)\to\infty`$ and allowed the multiplier in the grid denominator to grow. We first prove a transfer when $`\log X/\log\log N\to\infty`$. Then we use [divisor tightness](../tight-divisor/README.md) to get fixed constants in the grid and the power of the logarithm.

1. [One grid at all tolerances](grid.md) deduces Theorem 1 from the [transfer to a line](transfer.md). The latter averages translates indexed by an integer $`m`$. Some speeds give tests on $`m`$ modulo small integers. The others are called far.
2. [The sieve](sieve.md) approximates decisions about the small moduli by functions of $`m`$ with low-denominator rational frequencies. Thus we can use one [sum of squared correlations](far.md) for all these frequencies in the far count.
3. The proof of that estimate expands a square and compares pairs of centers at two different translates. [Short heights](short.md) and [a power bound](power.md) control the terms away from a shared rational approximation. [Replacing rational shifts by uniform residues](ideal.md) gives the comparison in the remaining case.
4. [The frequency estimate](frame.md) bounds exact coincidences of the translated centers before summing over frequencies. [The cyclic orbit estimate](exposure.md) uses a random divisor to keep each low-order character with high probability while changing the denominators of the hits. Both arguments control rare large gcds.
5. [The sparse case](sparse.md) combines these ingredients with the [earlier comparison at seventeen times](../near-half/divisor.md) to prove Theorem 2.

## 4. Finite checks

Use Python 3.10 or newer with assertions enabled.

```sh
python3 -IB check_pairs.py
python3 -IB check_projection.py
python3 -IB check_sieve.py
```

* [Pairs](check_pairs.py) checks 800 triangular integrals, 500 lifted pair identities, 17,575 affine progressions, 9,000 averaged nonzero grids and 90 signed projections.
* [Projection](check_projection.py) checks 27,932 exposure configurations, 1,960 variance identities, the dependence of numerator marks on 119,314 projected centers and 99,608 frequency restrictions.
* [Sieve](check_sieve.py) checks 972 decisions and truncation levels, including the exact expansion on the 482 states without overflow.

The scripts test finite parts of the argument. They do not verify the limiting theorems.
