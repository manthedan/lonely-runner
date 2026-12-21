# Returns with shared credit up to the quadratic height threshold

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At every rational center of a Lonely Runner list, give full credit for a return by any speed within a fixed factor of the least speed there. We prove a fixed rational grid for these returns at a tolerance depending on normalized height. For lists of normalized height $`O(N^2)`$ this allows tolerance $`c/N`$, and for height $`O(N)`$ it allows a fixed positive tolerance.

## 1. The grid

Take at most $`N`$ distinct positive integers $`V`$, with $`N`$ unchanged on sublists. Write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V)
```

using uniform time on the circle and distance to an integer. An almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$.

For any $`S\subseteq V`$ write $`\ell_z(S)`$ for the longest length $`2/(Nv)`$ over speeds $`v\in S`$ giving the center $`z=n/v`$ modulo one. Use zero if there is no such speed. Write

```math
M(S)=\sum_z\ell_z(S),\qquad
C_b(V,S)=\sum_{z:\ b\ell_z(S)<\ell_z(V)}\ell_z(V)
```

for fixed $`b\ge1`$, summing each distinct center once. Thus if $`v`$ wins a center in $`V`$ by being the least speed giving it, the center is free of charge if any $`w\in S`$ gives it with $`w\le b v`$.

Put $`m=\lfloor .51N\rfloor+1`$, $`B`$ the $`m`$-th smallest speed of $`V`$, $`G`$ the largest positive integer dividing at least $`m`$ speeds, and $`H=B/G`$. Define

```math
S_\rho(\theta)=\{v\in V:\|v\theta\|\le\rho\},\qquad
\mathcal R_\rho=\{\theta:C_b(V,S_\rho(\theta))\le1+\delta\}.
```

Use $`\mathcal N_s`$ for the closed neighborhood of radius $`s`$.

**Theorem.** There are absolute $`\delta,\tau>0`$ such that for each fixed $`b\ge1`$ there are $`c,\eta>0`$ and positive integers $`D,K`$ with the following property. For all sufficiently large $`N`$, if $`p_N(V)\le\eta`$, then $`B,G`$ exist. With $`q=G/\gcd(G,D)`$, simultaneously for

```math
0\le\rho\le cN/H
```

we have

```math
\boxed{\displaystyle
  \mathcal N_{\rho/(DB)}(q^{-1}\mathbb Z)
  \ \subseteq\ \mathcal R_\rho
  \ \subseteq\ \mathcal N_{K\rho/B}((KG)^{-1}\mathbb Z).}
```

For each $`\theta\in\mathcal R_\rho`$, its nearest point $`r`$ on the last grid is unique and

```math
T(r)=\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}
  \quad\text{satisfies}\quad
M(T(r))\ge\tau/(2b),\qquad |T(r)|\ge\tau N/(4b).
```

For positive $`\rho`$ in this range the measure of $`\mathcal R_\rho`$ in a period is comparable to $`\rho/H`$, with constants depending only on $`b`$.

Indeed $`H>N/50`$ by counting multiples of $`G`$ among the first $`m`$ speeds, and we may take $`c<1/100`$. For the lower inclusion, [the reverse grid bound](../uniform-turnover/grid.md#3-the-reverse-inclusion) supplies $`D`$ and an avoidance threshold for which at least $`m`$ speeds are multiples of $`q`$ at most $`DB`$. They all return throughout the indicated neighborhood. Hence $`C_b\le2(N-m)/N<.98`$. The measure bounds follow from the two inclusions by counting arcs. The proof of the upper inclusion occupies the next two chapters.

## 2. Scope and proof

The [earlier grid with this charge](../weighted-returns/README.md#2-a-fixed-grid) allows tolerance $`1/(N(\log N)^{K'})`$ at all heights. One can use either range by increasing $`K`$ to a common multiple, decreasing $`\delta,\tau,\eta`$ as needed and using the same lower inclusion. Uniqueness on the enlarged grid follows since $`H>N/50`$. The [rank bound for a count of returns](../return-rank/lattice.md#2-an-elementary-rank-bound) at height-dependent tolerance counts speeds on a common sublist. With shared credit, a returning speed outside the sublist can make a center inside it free of charge.

* [A divisor estimate in a strip](strip.md) bounds coincidences with outside returning speeds away from one rational direction. The coordinates in a shortest-vector basis let us average the primes dividing the first coordinate even when the strip is very thin.
* [Preserving the credit](grid.md) adjoins all returning speeds on that one direction to an almost-covering sublist. The remaining loss at shared centers is negligible. The [simultaneous restriction theorem](../weighted-returns/README.md#3-simultaneous-restrictions) then gives the fixed grid.

By [the charge inequalities](../weighted-returns/README.md#1-which-centers-count), the theorem also holds with $`M(V)-M(S_\rho(\theta))\le1+\delta/2`$ as the admission criterion, using constants for $`b=4/\delta`$. The lower inclusion uses $`M(V)-M(S)\le C_1(V,S)`$. In particular the upper conclusions apply if $`M(S_\rho(\theta))\ge1-\delta/2`$.

The general fixed grid at tolerance $`c/N`$ for arbitrary heights remains open.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_credit.py
```

[The exact check](check_credit.py) covers 2,088 strips with 146,033 vectors, 507 divisibility products with 261,274 lattice pairs, and 864 enlarged elections with 1,974,384 centers. The three estimates for newly charged centers apply to 4,720, 922 and 42 centers respectively. The code checks the finite identities and inequalities used in the argument. The limiting estimates are proved in the text.
