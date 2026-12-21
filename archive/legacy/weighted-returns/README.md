# Simultaneous returns with credit for shared centers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

If the bad intervals of a Lonely Runner list cover almost all times, the times when many speeds nearly return to zero have a common rational grid. We strengthen [the count criterion](../uniform-turnover/README.md#2-simultaneous-returns) for these returns. At a center shared by several speeds, a return by **any** speed within a fixed factor of the slowest one can give full credit for that center. We also prove simultaneous speed and divisibility restrictions with this criterion.

## 1. Which centers count

Take at most $`N`$ distinct positive integer speeds $`V`$, with no size restriction. Use uniform time $`t`$ on the circle and distance $`\|\cdot\|`$ to an integer. Write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V).
```

An almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$. Use the same $`N`$ on all sublists.

At each center $`z=n/v`$ modulo one elect the least speed $`v`$ giving that center. Its interval of length $`2/(Nv)`$ is the widest there. Denote this length by $`\ell_z(V)`$, using zero when no speed gives the center. For $`S\subset V`$ and a fixed real $`b\ge1`$ put

```math
M(V)=\sum_z\ell_z(V),\qquad
C_b(V,S)=\sum_{z:\, b\ell_z(S)<\ell_z(V)}\ell_z(V).
```

The sums use distinct centers. In the second sum a center with winner $`v`$ is free whenever some speed $`w\in S`$ has $`wz\in\mathbb Z`$ and $`w\le bv`$. At $`b=1`$ the charge is just the length won by speeds outside $`S`$ in the original election. In general

```math
C_b(V,S)\le C_1(V,S)\le 2|V\setminus S|/N,\qquad
C_b(V,S)\le M(V)-M(S)+2/b.
```

See [the accounting](cuts.md) for the second bound.

## 2. A fixed grid

Write $`m=\lfloor .51N\rfloor+1`$. Let $`B_*`$ be the $`m`$-th smallest speed and $`g_*`$ the largest positive integer dividing at least $`m`$ speeds. Set

```math
\begin{aligned}
  S_\rho(\theta)&=\{v\in V:\|v\theta\|\le\rho\},\\
  \mathcal R_\rho&=\{\theta:C_b(V,S_\rho(\theta))\le1+\delta\}.
\end{aligned}
```

Let $`\mathcal N_s`$ denote a closed neighborhood of radius $`s`$ and $`g:D=g/\gcd(g,D)`$.

**Theorem 1.** There are absolute $`\delta,\tau>0`$ such that for every fixed $`b\ge1`$ there exist positive integers $`K,D`$ and $`\eta>0`$ with the following property. For sufficiently large $`N`$, if $`p_N(V)\le\eta`$, the ranks $`B_*,g_*`$ exist. Simultaneously for $`0\le\rho\le1/(N(\log N)^K)`$,

```math
\mathcal N_{\rho/(D B_*)}\big((g_*:D)^{-1}\mathbb Z\big)
\subseteq \mathcal R_\rho
\subseteq\mathcal N_{K\rho/B_*}\big((K g_*)^{-1}\mathbb Z\big).
```

For $`\theta\in\mathcal R_\rho`$ the nearest point $`r`$ of the last grid is unique. The set

```math
T=\{v\in V: vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}
```

satisfies $`M(T)\ge\tau/(2b)`$ and $`|T|\ge\tau N/(4b)`$. The election in $`M(T)`$ is within $`T`$. For positive $`\rho`$ in the stated range the measure of $`\mathcal R_\rho`$ in one period is comparable to $`\rho g_*/B_*`$ with constants depending only on $`b`$.

The reverse direction uses [the earlier lower inclusion](../uniform-turnover/grid.md#3-the-reverse-inclusion). On that neighborhood at least $`m`$ speeds return, so $`C_b\le .98`$. The measure estimates follow by counting the intervals, since $`B_*/g_*>N/50`$ by counting the multiples of $`g_*`$ at most $`B_*`$. The new work is the upper inclusion.

## 3. Simultaneous restrictions

**Theorem 2.** Use the same absolute $`\delta`$ and fixed $`b`$ as in Theorem 1. Suppose $`V`$ almost covers, and choose $`B>0`$ and any finite family of positive integers $`q`$ for which

```math
C_b(V,\{v\in V:v\le B\})\le1+\delta,\qquad
C_b(V,\{v\in V:q\mid v\})\le1+\delta\quad\text{for each }q.
```

Let $`Q`$ be their lcm, taken to be one for the empty family. For every $`R_N\to\infty`$ and every $`L_N`$ eventually divisible by each fixed positive integer,

```math
p_N\big(\{v\in V:v\le R_N B,\ (Q:L_N)\mid v\}\big)
  \longrightarrow0.
```

The [proof](cuts.md) reduces to the two-time estimate for [cuts with the original winners](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) by treating each prime power separately.

**Corollary.** Both theorems also hold with $`M(V)-M(S)\le1+\delta/2`$ as the admission test for any sublist $`S`$ in place of $`C_b(V,S)\le1+\delta`$. For the upper conclusions take $`b\ge4/\delta`$ fixed in the second bound of §1. The lower inclusion still follows from the count bound since $`M(V)-M(S)\le C_1(V,S)`$. Thus, for example, $`M(S_\rho(\theta))\ge1-\delta/2`$ suffices to give a grid approximation, since $`M(V)\le2`$.

## 4. Proof of the upper inclusion

The main intermediate assertion gives a single rational direction. Suppose $`W`$ almost covers, $`X\to\infty`$, $`X=N^{o(1)}`$, $`\log J+\log\log N=o(\log X)`$ with $`J\ge1`$, and all speeds of $`W`$ have the form

```math
v=S\,a_v/d_v,\qquad a_v\le N^C,\quad d_v\le J,
  \qquad \log S\ll J
```

for positive integers $`S,a_v,d_v`$, $`\gcd(a_v,d_v)=1`$ and fixed $`C`$. If

```math
C_b(W,\{v\in W:\|v\alpha\|\le1/(NX)\})\le1+\delta_0
```

for a sufficiently small absolute $`\delta_0>0`$, then there is a rational $`r'`$ and a positive integer $`D'=N^{o(1)}`$ with

```math
v D' r'\in\mathbb Z,\qquad
|vD'(\alpha-r')|\le1/N
```

on at least $`m`$ speeds of $`W`$.

* [Reducing the heights](normalization.md) passes to this representation without significant increase in the charge for **any** sublist. The last two sections there use the line assertion and Theorem 2 to obtain Theorem 1 with fixed constants.
* [The far estimate](far.md) extends the earlier rational frequency estimate to this representation. It handles speeds for which $`v\alpha`$ does not have a sufficiently close approximation with small denominator.
* [The resonant speeds](resonant.md) treats the complementary part. After a shift, several speeds at one projected center can request different congruences. We compute the mean of their union by using the original winning intervals.
* [Conditioning on avoided residues](towers.md) bounds the probability of this union even after avoiding other centers. An independent thinning argument keeps one witness to the union with high probability.
* [The comparison at two times](comparison.md) imposes the same avoidance at both times. The price of removing a winning interval when a nearby speed shares its center is small on the remaining event. The comparison gives an almost cover by resonant core speeds and proves the line assertion.

## 5. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_credit.py
python3 -IB check_cut.py
python3 -IB check_towers.py
```

The [credit check](check_credit.py) tests 65,536 restrictions and 224 prime-power inequalities. The [height check](check_cut.py) tests the repeated election, denominator counts and rational lift. The [residue check](check_towers.py) uses four credit factors and four displacements for the profile identities, and tests 400 systems of avoided residues. These are finite checks of the proof ingredients. The grid at tolerance $`c/N`$ for fixed $`c>0`$ remains open.
