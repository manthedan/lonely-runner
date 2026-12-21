# Shared centers and return grids above quadratic height

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

When several speeds give the same rational center, any one within a fixed factor of the slowest can earn credit for a return. We locate the resulting return times on a fixed grid with the tolerance of [the height theorem for counts](../height-grid/README.md#1-results). The loss above quadratic height is a power of the logarithm of the excess factor.

## 1. The grid

Take at most $`N`$ distinct positive integers $`V`$, with $`N`$ unchanged on all sublists. Let $`t`$ be uniform on the circle and write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V),
```

using distance to an integer. An almost cover has $`p_N(V)\to0`$.

For a sublist $`S`$ write $`\ell_z(S)`$ for the length $`2/(Nv)`$ at the smallest speed $`v\in S`$ giving the center $`z=n/v`$ modulo one, using zero if absent. Say that $`v`$ wins that center. For a fixed real $`b\ge1`$, use the [shared credit rule](../weighted-returns/README.md#1-which-centers-count)

```math
M(S)=\sum_z \ell_z(S),\qquad
C_b(V,S)=\sum_{z:\, b\ell_z(S)<\ell_z(V)}\ell_z(V),
```

summing distinct centers. Put

```math
S_\rho(\theta)=\{v\in V:\|v\theta\|\le\rho\},\qquad
\mathcal R_\rho=\{\theta:C_b(V,S_\rho(\theta))\le1+\delta\}.
```

With $`m=\lfloor .51N\rfloor+1`$, write $`B`$ for the $`m`$-th smallest speed and $`G`$ for the largest integer dividing at least $`m`$ speeds. Define

```math
H_0=B/G,\qquad F=\max(2,H_0/N^2).
```

**Theorem.** There are absolute $`\delta,\tau>0`$ such that for each fixed $`b\ge1`$ there are $`\eta>0`$ and positive integers $`K,D_*`$ with the following property. For sufficiently large $`N`$, if $`p_N(V)\le\eta`$, then $`B,G`$ exist. With $`g=G/\gcd(G,D_*)`$, simultaneously for

```math
0\le\rho\le\frac1{KN(\log(3F))^K},
```

we have

```math
\boxed{\displaystyle
  \mathcal N_{\rho/(D_* B)}(g^{-1}\mathbb Z)
  \ \subseteq\ \mathcal R_\rho
  \ \subseteq\ \mathcal N_{K\rho/B}((KG)^{-1}\mathbb Z).}
```

Here $`\mathcal N_s`$ denotes the closed neighborhood of radius $`s`$. For $`\theta\in\mathcal R_\rho`$ its nearest grid point $`r`$ in the upper inclusion is unique, and

```math
T(r)=\{v\in V:v r\in\mathbb Z,\ |v(\theta-r)|\le\rho\}
```

satisfies $`M(T(r))\ge\tau/(2b)`$ and $`|T(r)|\ge\tau N/(4b)`$. For positive $`\rho`$ in this range the measure of $`\mathcal R_\rho`$ in a period is comparable to $`\rho/H_0`$, with constants depending only on $`b`$.

Existence of the ranks, the lower inclusion and the measure comparison follow as in [the shared-credit grid at smaller heights](../height-credit/README.md#1-the-grid). There the tolerance can be as large as $`cN/H_0`$ with $`c>0`$ depending on $`b`$. The same two theorems hold with $`M(V)-M(S_\rho(\theta))\le1+\delta/2`$ as the admission test, by the [charge inequalities](../weighted-returns/README.md#1-which-centers-count) with $`b=4/\delta`$ and the count argument for the lower inclusion.

For instance, if $`H_0\le N^2(\log N)^a`$ for any fixed $`a>0`$, a power of $`\log\log N`$ suffices in the denominator in addition to $`N`$. A tolerance $`c/N`$ with fixed $`c>0`$ for all heights remains open.

## 2. Proofs

1. [A base list and one additional direction](cut.md) keeps an almost cover that can be divided down to the height needed for the count theorem. Some additional speeds on a single line can still give credit. These speeds can be too large to include after division.
2. [The cost of a coincident center](projection.md) uses a random divisor projection on time and center together. The projection makes one of the two counts small in mean square and retains each possible witness in the other list with probability at least $`3/4`$.
3. [The two elections](elections.md) use this estimate to control both the cost of recomputing winners separately in different directions and the effect of the additional speeds on the charge.
4. [The comparison and fixed grid](finish.md) apply the two-time argument with the enlarged list for the credit test and only the base list for the outside counts. We use [the earlier grid at general heights](../weighted-returns/README.md#2-a-fixed-grid) in one of the limiting regimes.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_projection.py
```

[The exact diagnostic](check_projection.py) checks 1,012 divisor projections in 217 systems. There are 213 positive overlaps, 69 in systems with additional exterior speeds. The calculation checks the identities on dividing the speeds, the survival probability of each small modulus, invariance of the selected witness union and the Cauchy–Schwarz bound. The asymptotic estimate is proved in the text.
