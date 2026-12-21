# Two separated groups and a nearly linear grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose an almost cover is made up of two groups of speeds on approximate grids, and a remainder of winning length at most slightly above one. If the two groups are separated and neither is large enough to almost cover alone, we find $`N^{1-o(1)}`$ speeds in the remainder on one grid of length $`N^{1+o(1)}`$. This gives [the sharp raw moment exponents](../grid-inverse/README.md) for the remainder. In fact $`N^{o(1)}`$ such grids capture a positive fraction of the original winning length. The argument does not assume bounds on the speeds or a common return time.

## 1. Statement

Let $`V`$ be a set of at most $`N`$ distinct positive integers with

```math
p_N(V)=\Pr_t\big(\|vt\|>1/N\ \text{for every }v\in V\big)
  \longrightarrow0,
```

where $`t`$ is uniform modulo one. At each rational center $`z`$ taken modulo one, elect the smallest $`v\in V`$ with $`vz`$ integral, if there is one. The length won is $`2/(Nv)`$. For $`E\subseteq V`$ let $`M_V(E)`$ be the total length won by members of $`E`$ using this election. Write $`g[1,H]`$ for the multiples $`g j`$ with $`1\le j\le H`$ integral.

Take $`R=N^\eta`$ with $`\eta\to0`$ and $`\eta\ge1/\log\log\log N`$ eventually. Take two positive integers $`s_i`$ and two positive real numbers $`B_i`$. Put

```math
D_i(v)=\max\{s_i/\gcd(s_i,v),v/B_i\}.
```

Suppose that $`V`$ is partitioned into $`W_1,W_2,E`$ and $`o(N)`$ discarded labels, with

```math
\begin{aligned}
  D_i(v)&\le R^{o(1)} &&(v\in W_i),\\
  D_i(w)&\ge R^{1-o(1)} &&(w\in E),\\
  \operatorname{lcm}(s_1,s_2)
  &\ge N\min(B_1,B_2)R^{-o(1)}.
\end{aligned} \tag{A}
```

Every condition uses uniform losses. The last condition need only hold when both groups are nonempty.

**Theorem.** There are absolute $`\kappa,\delta,\lambda>0`$ with the following properties.

1. If $`|W_i|\ge(1/2-\kappa)N`$, then $`p_N(W_i)\to0`$ along those indices.
2. On the remaining indices, where both groups have size below $`(1/2-\kappa)N`$, suppose

```math
M_V(E)\le1+\delta.
```

Then there exist positive integers $`a,L`$ and $`g_1,\ldots,g_a`$ depending on $`N`$ such that eventually

```math
a\le R^{o(1)},\qquad L\le N R^{o(1)},\qquad
M_V\left(E\cap\bigcup_{\ell=1}^a g_\ell[1,L]\right)
  \ge\lambda. \tag{B}
```

In particular some one of these grids contains at least $`N R^{-o(1)}`$ elements of $`E`$. With $`X_E(t)=\#\{w\in E:\|wt\|\le1/N\}`$ we have $`\mathbb E X_E^3\ge N^{1-o(1)}`$, by taking $`\|g_\ell t\|\le1/(NL)`$ for this grid.

In the [application to two nearby rationals](angles.md), one can start with any fixed factor of shared credit on their original cores. The conclusion either recovers one direction or forces (B) among speeds outside the two enlarged groups. This leaves open whether one direction must always suffice at such a credit factor.

The new ingredient is [an inverse theorem for absolute Fourier matches](resonance.md). When a product of two tests supported on the frequency sets in (A) has substantial correlation with the exterior count, many matches must have the form

```math
\delta' r+\alpha s=k z,\quad
|r|\asymp\alpha,\quad |s|\asymp\delta' T,\quad
|k|,z\asymp N,\quad \alpha\delta'T\asymp N^2
```

up to $`R^{o(1)}`$ losses. The original speeds of these matches are proportional to the integers $`z`$. A rank-two lattice estimate controls collisions unless many pairs lie on the same rational lines. Counting the possible small slopes on these lines forces the displayed length bound.

## 2. Preserving the groups under height reduction

For a nonempty $`W_i`$, $`i\ne j`$ and $`w\in W_j`$, (A) implies $`D_i(w)\ge N^{1/2}R^{-o(1)}`$. Indeed

```math
\operatorname{lcm}(s_i,s_j)\le w D_i(w)D_j(w)
```

and $`w\le \min(B_i D_i(w),B_j D_j(w))`$. Thus every label outside $`W_i`$, except possibly discarded labels, has $`D_i(w)\ge R^{1-o(1)}`$. Taking $`\kappa`$ strictly below the gain in [the separated group theorem](../period-many/individual.md#2-a-separated-group) proves part 1, using an upper bound $`Q=R^{o(1)}\to\infty`$ on the group and lower cutoff $`\sqrt R`$ outside.

For part 2 use [the reduction preserving the original winners](../weighted-returns/normalization.md#1-the-reduced-list) with parameter $`\exp((\log\log N)^4)`$. It gives a list $`V'`$ still almost covering and a positive integer $`c`$ with $`cV'\subseteq V`$,

```math
0\le M_{V'}(T)-M_V(cT)\le o(1)
  \qquad(T\subseteq V')
```

uniformly. This list satisfies [the height representation (5)](comparison.md#1-setup). Use the partition induced on $`V'`$. Replace $`s_i`$ by $`s_i/\gcd(s_i,c)`$ and $`B_i`$ by $`B_i/c`$. The values of $`D_i`$ on every surviving label are unchanged, and the new lcm is the original lcm divided by its gcd with $`c`$. Hence (A) persists. Both size bounds persist, and the exterior winning length is at most $`1+\delta+o(1)`$. Any grids in the divided list pull back by multiplying their steps by $`c`$, losing only $`o(1)`$ of their total winning length. We use the original notation from now on.

## 3. The two-time test

Let $`F`$ be the ordinary miss event of $`W_1\cup W_2`$, and $`F_u=F\cap(F-u)`$. Then

```math
\Pr(F)\ge 4\kappa^2-o(1).
```

In fact each separate miss has probability at least $`2\kappa`$ by the union bound. Against the first miss, the count of winners on the second group has mean at most $`1-2\kappa`$ conditionally up to $`o(1)`$ by [the single-test identity (8)](comparison.md#1-setup). This count dominates the corresponding hit indicator.

Fix $`\epsilon>0`$. Repeatedly choose a grid $`g[1,NR^\epsilon]`$ with at least $`N R^{-\epsilon}`$ of the remaining exterior labels and remove those labels from consideration. At most $`R^\epsilon`$ choices are needed. Denote the removed labels by $`A`$. In all interval counts on the exterior use the original masks from $`V`$, including the discarded labels among competitors. Suppose along a subsequence $`M_V(A)\le 2\lambda`$, for a small absolute $`\lambda>0`$ to be chosen.

Write $`\alpha_w`$ for the fraction of centers won by $`w`$, $`m=M_V(E)`$, and put

```math
S(u)=\sum_{w\in E}\alpha_w\min(wu,2/N).
```

Let $`Z_u`$ count the retained exterior intervals containing both $`t`$ and $`t+u`$ with a single real center. Thus $`\mathbb E Z_u=m-S(u)`$. On the part $`E\setminus A`$, [the two-time comparison (7)](comparison.md#1-setup) applies. On $`A`$ bound the first moment by $`2\lambda`$. Therefore uniformly in $`u\ge0`$,

```math
\mathbb E[1_{F_u} Z_u]\le
  (m-S(u))\Pr(F_u)+2\lambda+o(1). \tag{C}
```

This is the only use of the grid assumption after the greedy removal.

## 4. The cost of the additive error

We record the modification of [the retained two-time argument](../projection-cuts/turnover.md#1-a-comparison). On $`F`$ there is a retained exterior hit except on a set of measure $`o(1)`$. Indeed the list almost covers, discarded labels have total hit probability $`o(1)`$ and any active interval is contained in the winning interval at its center. Thus $`m\ge 3\kappa^2`$ eventually. Let $`K_u`$ count the retained exterior intervals containing exactly one of the two times. When both times have such hits but $`Z_u=0`$, there must be two different intervals contributing to $`K_u`$. By (C),

```math
(S(u)-\delta)\Pr(F_u)
  \le\tfrac12\mathbb E[K_u(K_u-1)]+2\lambda+o(1).
```

The [product estimate for changes](../uniform-turnover/product.md) applies to the restricted original masks, with $`\gamma=1/10000`$. For $`b>0`$ it gives

```math
\mathbb E_{u\in[b,2b]}\mathbb E K_u(K_u-1)
  \ll S(b)(S(b)^\gamma+N^{-\gamma}).
```

Fix an integer $`J>1/\kappa^2`$. Choose $`0<\delta<\kappa^2`$ and $`h>0`$ with $`S(h)=2\delta`$ by continuity and eventual saturation at $`m`$. For $`1\le j<J`$ we have $`2\delta\le S(jh)\le 2J\delta`$ by monotonicity and concavity. For $`u`$ uniform in $`[h,2h]`$ it follows that

```math
\mathbb E_u\Pr(F_{ju})
  \ll (2J\delta)^\gamma+\lambda/\delta+o(1).
```

But for $`L_0=\sum_{j=0}^{J-1}1_F(t+ju)`$ we have $`L_0(L_0-1)\ge 2(L_0-1)`$. Thus

```math
2(3J\kappa^2-1)
  \le 2\sum_{j=1}^{J-1}(J-j)\mathbb E_u\Pr(F_{ju})
  \ll J^2\big((2J\delta)^\gamma+\lambda/\delta+o(1)\big).
```

First fix $`\delta`$ sufficiently small and then $`\lambda`$ sufficiently small for a contradiction. Both are absolute. We have proved $`M_V(A)>2\lambda`$ eventually, and before dividing the speeds the mass of these labels is at least $`\lambda`$ eventually. This holds for every fixed $`\epsilon>0`$, with the same $`\lambda`$. Take $`\epsilon`$ tending to zero sufficiently slowly to obtain (B).

## 5. Finite checks

Run the [standalone checks](check_resonance.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_resonance.py
```

They exercise the frequency transformation including zero summands, the rank and area bounds with narrow strips, the common scale changes and the cost of splitting an election with shared credit. These checks illustrate the finite calculations. The asymptotic conclusions use the proofs above.
