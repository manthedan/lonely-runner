# Three return directions measured by the original winners

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For at most $`N`$ distinct positive integer speeds $`V`$ put

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for every }v\in V),
```

with uniform time and distance to the nearest integer. Call a sequence almost covering if $`p_N(V)\to0`$. At each actual center $`n/v`$ modulo one elect the smallest speed giving it, and count the winning length $`2/(Nv)`$. For $`E\subseteq V`$ let $`M_V(E)`$ be the sum of these lengths on centers won by a speed in $`E`$, and $`M(V)=M_V(V)`$.

We strengthen [the three-direction theorem](../three-half/README.md) by allowing $`M_V(E)\le1+\delta`$ on the exceptions. The earlier bound $`M(E)\le1+\delta`$ repeats the election on the exceptions alone. That can cost more, for instance if the speeds $`2v`$ are exceptions and many of the original $`v`$ remain in the core.

The [difference between two elections](difference.md) further allows $`M(V)-M(V\setminus E)\le1+\delta`$. The same fixed-grid conclusion follows, using [a lower bound after adding competitors](elections.md). This admits some absolute factor of shared credit strictly above one.

## 1. One winning direction

**Theorem.** For every $`\epsilon>0`$ there is a $`\delta>0`$ with the following property. Suppose $`V`$ almost covers, $`X\to\infty`$, $`\theta`$ is real and at most three distinct rationals $`r_i`$ are given. Let $`U_i\subseteq V`$ be disjoint with

```math
v r_i\in\mathbb Z,\qquad |v(\theta-r_i)|\le1/(NX)
  \quad(v\in U_i),\qquad
M_V\left(V\setminus\bigcup_i U_i\right)\le1+\delta. \tag{A}
```

There are an almost-covering $`W\subseteq V`$ and one of the given indices $`i`$, allowed to vary with $`N`$, such that eventually

```math
M_W(W\setminus U_i)\le1+\epsilon,\qquad M(W)-M_V(W)=o(1). \tag{B}
```

There is no height bound or minimum rate of growth for $`X`$.

In particular for an absolute positive allowance in (A) some almost-covering sublist satisfies

```math
v r_i=\operatorname{round}(v\theta)
  \quad\text{whenever }\|v\theta\|\le1/(NX). \tag{C}
```

Take $`\epsilon`$ sufficiently small. By [the consecutive-count theorem](../uniform-turnover/README.md#3-the-number-of-occupied-intervals) there is an absolute $`\tau>0`$ with $`M(W)\ge1+\tau`$ eventually. Thus $`W\cap U_i`$ is nonempty. Write $`B=\max(W\cap U_i)`$ and $`s=\operatorname{den}(r_i)`$. Apply [simultaneous restrictions by winning mass](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) on $`W`$ with divisor $`s`$ and cutoff $`B`$. Both exceptional masses there are at most $`1+\epsilon`$ by (B). With $`L`$ a factorial tending to infinity and $`L^2\le X`$, the speeds at most $`LB`$ divisible by $`s/\gcd(s,L)`$ still almost cover. On such a near speed the denominator of $`v r_i`$ divides $`L`$, while its distance to the nearest integer to $`v\theta`$ is at most $`(1+L)/(NX)<1/L`$. This proves (C).

One can replace integrality in (A) by $`D_N v r_i\in\mathbb Z`$ for one positive integer $`D_N=o(X)`$ common to the list. Apply the result at angle $`D_N\theta`$, rationals $`D_N r_i`$ and scale $`X/D_N`$. For (C), the nearest integer at every original near speed is then multiplied by $`D_N`$.

## 2. Reducing heights

We prove (B) for fixed $`\epsilon`$, by induction on the maximum number of directions. With no directions (A) is impossible for $`\delta<\tau`$. With one direction take $`W=V`$ and $`\delta\le\epsilon`$. Suppose the assertion fails for $`k=2`$ or $`3`$. Take failed sequences with $`\delta\downarrow0`$. In each one pass to a subsequence on which $`p_N(W)+M(W)-M_V(W)`$ is bounded below by a positive constant for every choice satisfying the inequality in (B). This is possible by minimizing this nonnegative sum at each $`N`$, treating an empty choice set as failure. The lower bound can depend on the sequence. We may assume the number of directions is $`k`$ by induction.

Apply [the reduction preserving winning mass](../weighted-returns/normalization.md#1-the-reduced-list) with auxiliary parameter $`\exp((\log\log N)^4)`$ independent of $`X`$. It supplies an almost-covering sublist divided by a common integer $`c`$, with

```math
v=S a_v/e_v,\quad a_v\le N^C,\quad e_v\le J,\quad
\log S\ll J,\quad 2\le J\le\exp((\log\log N)^4)
```

in positive integers. Multiply $`\theta,r_i`$ by $`c`$ on this divided list. The assigned conditions in (A) persist, and the new exceptional mass increases by at most $`o(1)`$ by the cited reduction. On pulling any sublist back by multiplication of speeds by $`c`$, its internal winning lengths in aggregate and its miss probability are unchanged. The discrepancy between those lengths and its mass in the full list increases by at most $`o(1)`$ by the same reduction, uniformly. Thus the positive lower bound persists, possibly halved. Use the original notation for the divided list from now on.

As in [the earlier reduction](../three-half/README.md#2-reductions), each surviving core must have at least $`c_0 N`$ speeds eventually, with $`c_0>0`$ independent of the failed sequence for all sufficiently small $`\delta`$. Indeed moving a smaller core to the exceptions adds at most $`2c_0`$ to their winning mass and would give (B) by induction. If the cores total more than $`\lfloor N/2\rfloor`$, move speeds to the exceptions until equality, keeping at least $`c_0 N/2`$ per core by decreasing $`c_0`$ if necessary. The new exceptions have winning mass at most $`1+1/N`$ by cardinality. A solution with the smaller cores still suffices.

## 3. The comparison and contradiction

Use [the groups and exterior comparison](comparison.md) within each sequence. It gives the same estimates as the [earlier argument](../three-half/comparison.md), with the stronger budget

```math
\int Z+\sum_i\int(R_i-C_i)
  \le M(V_0)+\sum_i M_{W_i}(W_i\setminus U_i)
  \le 1+\delta+o(1). \tag{D}
```

The inputs replacing polynomial height are [mixed estimates](mixed.md) via positive small-divisor bounds and [a strip comparison](strips.md) using a translated prime grid.

In particular for $`\delta<\epsilon/2`$ each expanded group $`W_i`$ itself satisfies the inequality in (B) eventually. The deletion and shared-center estimates in [the proof of (7)](comparison.md#2-the-winning-lengths) also give $`M(W_i)-M_V(W_i)=o(1)`$ by summing over all its new wins. Thus $`2|W_i|/N\le1-\kappa`$ eventually, with $`\kappa>0`$ the same absolute constant as in [the earlier limit argument](../three-half/README.md#3-limits). Otherwise [the separated group theorem](../period-many/individual.md#2-a-separated-group), which allows arbitrary heights, gives an almost cover by $`W_i`$ on a subsequence, contradicting failure.

The remainder is exactly the [three-direction limit argument](../three-half/README.md#3-limits). To specify the substitution, take the diagonal in the failed sequences after establishing the group size bounds. Use (D) in place of the earlier inequality (14), and [the uniform comparison (8)](comparison.md#4-core-events) in place of (15). The mixed identities, factorial moment bounds and all limiting inequalities (C) there are unchanged, including $`\sum_i\ell_i+\beta\le1`$ from (D). The endpoint $`\beta=1`$ is excluded by [the comparison](comparison.md#4-core-events). For $`\beta<1`$ the [three-group contradiction](../three-half/README.md#4-three-groups) or the [two-group contradiction](../three-half/README.md#5-two-groups) applies using only those hypotheses. This proves the theorem.

## 4. A fixed grid

For $`U_r(\theta,\rho)=\{v\in V: vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}`$ put

```math
\mathcal R_\rho=
  \left\{\theta:\ \exists r_1,\ldots,r_k\in\mathbb Q,\ k\le3,\quad
M_V\left(V\setminus\bigcup_i U_{r_i}(\theta,\rho)\right)
  \le1+\delta\right\}.
```

The [fixed-grid corollary](../three-half/grid.md) holds for this larger set with suitable absolute constants. In fact the nearest grid point $`r`$ has $`M_V(U_r(\theta,\rho))`$ bounded below by an absolute positive constant.

Explicitly take $`m=\lfloor .51N\rfloor+1`$, $`B`$ the $`m`$-th smallest speed and $`g`$ the largest integer dividing at least $`m`$ speeds. For suitable absolute constants $`\delta,\eta,c,\lambda>0`$ and positive integers $`D,K`$, for all sufficiently large $`N`$ and all $`V`$ with $`p_N(V)\le\eta`$, these quantities exist and for every $`0\le\rho\le c/N`$,

```math
\mathcal N_{\rho/(DB)}\big((g')^{-1}\mathbb Z\big)
\subseteq \mathcal R_\rho
\subseteq \mathcal N_{K\rho/B}\big((Kg)^{-1}\mathbb Z\big),
  \qquad g'=g/\gcd(g,D)
```

where $`\mathcal N_a`$ denotes the closed $`a`$-neighborhood. For every $`\theta\in\mathcal R_\rho`$ the nearest point $`r`$ of the last grid is unique, belongs to every witnessing set of rationals, and satisfies $`M_V(U_r(\theta,\rho))\ge\lambda`$, hence $`|U_r(\theta,\rho)|\ge\lambda N/2`$. For positive $`\rho`$ the measure per period is comparable to $`\rho g/B`$ by absolute factors.

Use the [proof of the fixed-grid corollary](../three-half/grid.md), choosing $`\epsilon<\tau/4`$ within the allowance of simultaneous restrictions and taking $`\delta`$ as in (A). In the upper inclusion argument there, along the counterexamples with $`K=i!`$ and $`c=\eta=1/i`$, use (B) with $`X=i`$ on the witnessing cores at the original radius $`\rho`$, assigning any ties arbitrarily. We obtain $`W`$ and a witnessing rational $`r`$ with

```math
M_W(W\setminus U_r(\theta,\rho))\le1+\epsilon,\qquad
M_V(U_r(\theta,\rho))\ge M(W)-1-\epsilon-o(1)\ge\tau/2
```

eventually. The second bound uses that every winner in $`V`$ lying in $`W`$ remains a winner in $`W`$, so the total discrepancy in (B) bounds that on any subset. Use $`\lambda=\tau/2`$. The two restriction costs on $`W`$ are bounded by the first inequality, for the denominator of $`r`$ and the cutoff $`\rho/|\theta-r|`$ when $`\theta\ne r`$. The rest of the grid argument, including the case $`\rho=0`$, uses no further information on the election. The lower inclusion follows directly from $`M_V(E)\le M(E)`$ and the earlier result.

## 5. Finite checks

Run [the exact checks](check_credit.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_credit.py
```

They test the pointwise majorants on Boolean divisor masks, the lcm coefficients of the positive error, and the charge after deletions and splitting in (7). The asymptotic bounds use the arguments above.
