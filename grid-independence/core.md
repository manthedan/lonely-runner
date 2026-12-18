# Conditioning on a common divisor

[Main results and proof index](README.md)

## 1. The projection

Use a fixed finite family of marked grid tests as in [the separation theorem](separate.md), with positive integral steps $`g_i=g_{i,N}`$ and phases $`\tau_i=\tau_{i,N}`$ satisfying [the separation condition](separate.md#1-phases-and-observations) with $`\alpha_i=\tau_i`$.
Let $`G=G_N`$ be a positive integer and suppose

```math
Q_i=\frac{G}{\gcd(G,g_i)}\longrightarrow\infty
  \qquad\text{for every }i. \tag{1}
```

There is no restriction on the prime factors or the size of $`G`$. Write $`m`$ for a fixed common period of the individual tests in their own phases. With $`t`$ uniform modulo $`m`$ and the given initial phases $`\tau_i=\tau_{i,N}`$ put

```math
A_N(t)=\prod_i F_{i,N}(g_i t+\tau_i),\qquad
a_N=\prod_i \mathbb E_\theta F_{i,N}(\theta).
```

Here $`\theta`$ is also uniform modulo $`m`$. Then

```math
\|\mathbb E(A_N\mid Gt\bmod m)-a_N\|_2=o(1). \tag{2}
```

Consequently

```math
\mathbb E_t A_N(t)\Omega_N(Gt)=a_N\mathbb E_\theta\Omega_N(\theta)+o(1)
```

uniformly in arbitrary $`m`$-periodic tests $`\Omega_N`$ of $`L^2`$ norm at most one. In particular this includes the indicator of any event observed at multiples of $`G`$ on the circle. For hit and miss indicators one may take $`m=1`$.

To prove (2) use the projection

```math
P A_N(t)=\frac1G\sum_{h=0}^{G-1} A_N(t+mh/G)
  =\mathbb E(A_N\mid Gt\bmod m).
```

The second equality holds by the uniform distribution of the $`G`$ preimages. The squared norm of the projection is

```math
\mathbb E_h\,\mathbb E_t A_N(t)\overline{A_N(t+mh/G)}, \tag{3}
```

where $`h`$ is uniform modulo $`G`$.

The two copies of the $`i`$th step in this integral have phase difference $`m g_i h/G`$. For each fixed integer $`l\ge1`$ and $`R>0`$,

```math
\Pr_h\left(N^2\|l m g_i h/G\|\le R\right)
  \le \frac{2R}{N^2}+\frac{\gcd(lm,Q_i)}{Q_i}
  \longrightarrow0. \tag{4}
```

Indeed the argument modulo one is uniform on the cyclic subgroup of order $`Q_i/\gcd(lm,Q_i)`$. There is also the comparison of an unshifted grid $`i`$ with a shifted grid $`j\ne i`$. Write $`a,b`$ as in the separation condition. If $`\max(a,b)>R`$ there is nothing to check at threshold $`R`$. Otherwise the phase comparison uses

```math
l(b\tau_i-a\tau_j-a m g_j h/G).
```

The probability of this being within $`R/N^2`$ of an integer is at most $`2R/N^2+lmR/Q_j`$ by the same subgroup count, now in a translated interval. Within either copy the original separation condition is unchanged.

Thus the inner expectations in (3) differ from $`|a_N|^2`$ by $`o(1)`$ in probability over $`h`$. Otherwise on a subsequence the absolute difference exceeds a fixed positive constant for a fixed positive proportion of shifts. By (4), one can select a shift in that set for each index in a further subsequence so that

```math
N^2\|l m g_i h/G\|\longrightarrow\infty
  \quad\text{for every fixed }i,l.
```

For instance at the $`r`$th selection impose the lower bound $`r`$ for all pairs in the doubled separation condition and $`1\le l\le r`$. The separation theorem on the doubled family, with these deterministic phases, now contradicts the selection. Boundedness proves that (3) equals $`|a_N|^2+o(1)`$. The one-copy separation theorem gives $`\mathbb E A_N=a_N+o(1)`$, proving (2). The assertion for $`\Omega_N`$ follows by Cauchy–Schwarz.

This includes prime $`G\to\infty`$ under (1). The one-sided condition (1) matters for arbitrary core tests. For example, if $`G\mid g_i`$ then a hit event at $`g_i`$ is itself a test of $`Gt`$.

## 2. A countable family and a core

For the hit application use $`p_N(S)=\Pr(\|vt\|>1/N\text{ for all }v\in S)`$, with uniform $`t`$ on the circle. Let the speeds be partitioned as

```math
V=G U\ \cup\ \bigcup_{i\ge1} g_i S_i\ \cup\ E,
  \qquad
S_i\subseteq [1,C_i N]\cap\mathbb N,\qquad |E|=o(N),
```

where $`U=U_N`$ is an arbitrary finite set of positive integers, $`C_i`$ is fixed for each $`i`$, and all other parameters may depend on $`N`$. Assume the conditions in §1 with zero phases on every finite subfamily and the tight tail

```math
\lim_{K\to\infty}\limsup_N \sum_{i>K}|S_i|/N=0.
```

Then

```math
p_N(V)=p_N(U)\prod_i p_N(S_i)+o(1). \tag{5}
```

Indeed apply §1 to the miss indicators with $`\Omega_N`$ the event of missing $`U`$. Omitting any speed costs at most $`2/N`$ in either the original probability or the product. First keep a finite prefix and then use tightness. The same proof applies to a finite family, with the product taken over its members.

Suppose further that $`|V|\le N`$ and $`p_N(V)\to0`$. Choose a largest block among $`GU,g_1S_1,g_2S_2,\ldots`$. Then the block alone almost covers and the lower limit of its size divided by $`N`$ is strictly above $`1/2`$. For the proof take $`\kappa>0`$ from [the simultaneous restriction theorem](../uniform-turnover/README.md#1-simultaneous-restrictions). Every list of at most $`(1/2+\kappa)N`$ speeds has miss probability bounded below uniformly for large $`N`$. Otherwise along a failing sequence use that theorem with $`B=1`$, $`Q=1`$ and $`R_N=\sqrt N`$. The restricted list would almost cover with only $`O(\sqrt N)`$ speeds, contrary to the union bound.

All blocks except the largest have at most $`N/2`$ speeds. The product of their miss probabilities is bounded below, using the uniform bound on the core and a fixed prefix and the union bound on the remaining product with $`2\sum_{i>K}|S_i|/N<1/2`$. Thus (5) forces the miss probability of the largest block to vanish. The uniform bound forces its size eventually above $`(1/2+\kappa)N`$, as required.
