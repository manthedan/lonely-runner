# Valuation bands with the original intervals

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For an almost cover, *every* prime has a bounded band of valuations carrying more than one unit of the original winning mass. For every sufficiently large prime a single level suffices. We prove this without any exclusion of short progressions. We can also impose many lower valuation bounds simultaneously while keeping only intervals that originally won.

Let $`V`$ be a set of at most $`N`$ distinct positive integers. With time uniform on $`\mathbb R/\mathbb Z`$ use intervals of radius $`1/(Nv)`$ centered at $`n/v`$ for $`n\bmod v`$. Retain at most one interval at each center. For each $`v`$ require that retention depend only on $`\gcd(n,v)`$ and be nonincreasing under divisibility of this gcd. The main example elects the smallest speed at each center in the entire list, thereby retaining the widest interval. A win persists under decreasing the gcd since the reduced denominator can only increase under divisibility.

For each $`v`$ write $`\alpha_v`$ for the fraction of its intervals retained. For $`W\subseteq V`$ put

```math
M(W)=\frac2N\sum_{v\in W}\alpha_v,\qquad
d(W)=\Pr(\text{no retained interval on } W\text{ covers the time}).
```

We never repeat the election in these quantities. Call $`V`$ an almost cover if $`d(V)\to0`$. With the original smallest-speed election this is ordinary almost coverage.

Take medians of the speeds and their valuations weighted by retained mass,

```math
B=\operatorname{med}(v),\qquad m_p=\operatorname{med}(\nu_p(v)),\qquad
G=\prod_p p^{m_p}.
```

Use medians in the respective supports, so each strict side has mass at most one and $`G`$ is finite.

## 1. Single bands

**Theorem 1.** There are absolute $`C>1`$, $`\epsilon>0`$ and $`N_0`$ such that if $`N\ge N_0`$ and $`d(V)<\epsilon`$, then

```math
M(V\cap[B/C,CB])>1+\epsilon,\qquad
\inf_p M\{v\in V:p^{|\nu_p(v)-m_p|}\le C\}>1+\epsilon. \tag{1}
```

In particular each band contains more than $`(1+\epsilon)N/2`$ labels. For any two bands their intersection has mass greater than $`2\epsilon`$.

## 2. Many primes at once

**Theorem 2.** Suppose $`V`$ is an almost cover. Let $`P_N`$ be any finite sets of primes with

```math
\lim_{K\to\infty}\limsup_N\sum_{\substack{p\in P_N\\p>K}}\frac1p=0. \tag{2}
```

Put $`G_P=\prod_{p\in P_N}p^{m_p}`$. For every $`R_N\to\infty`$,

```math
d\{v\in V:v\le R_N B,\quad G_P/\gcd(G_P,v)\le R_N\}\to0. \tag{3}
```

If $`\sum_{p\in P_N}1/p=o(1)`$, we may replace the denominator restriction in (3) by exact divisibility by $`G_P`$. More generally the same conclusions hold for any positive $`B`$ and nonnegative $`m_p`$ with

```math
M\{v:v>B\}\le1+o(1),\qquad
  \sup_{p\in P_N} M\{v:\nu_p(v)<m_p\}\le1+o(1).
```

The [earlier simultaneous theorem](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) works for arbitrary prime sets and a larger allowance in the input masses. Its conclusion concerns ordinary coverage on the restricted list. Formula (3) uses only the originally retained intervals on that list. We prove [the comparison](comparison.md), [the single bands](bands.md) and [the simultaneous assertion](joint.md).

## 3. One sublist controlling all prime powers

For every $`\eta>0`$, if $`d(V)`$ is sufficiently small and $`N`$ sufficiently large, there are $`C=C_\eta<\infty`$, $`\gamma=\gamma_\eta>0`$ and a single $`W\subseteq V`$ with $`d(W)<\eta`$ such that, writing $`b_v=G/\gcd(G,v)`$,

```math
\sum_{v\in W:\,p\mid b_v}\exp(\gamma\nu_p(b_v))\le CN/p
  \qquad\text{at every prime }p.
```

The same $`W`$ has $`M(W)>1+\epsilon`$ for an absolute $`\epsilon>0`$ and $`v\le CB`$, $`\log b_v\le C(1+\sum_{p\mid G}\log p/p)`$ throughout. The proof uses [random exponent cuts and finite minimax](weights.md). See [Theorem 3](rational.md) for the precise finite statement and [ordinary coverage](rational.md#3-ordinary-coverage-at-bounded-denominator) for the distinction when repeating the election is allowed.

For every $`F\ge1`$ all positive integer outputs $`z`$ occurring at least $`N^2/F`$ times as $`y+w-x`$ with $`x,y,w\in W`$ have the denominators of $`z/G`$ dividing one integer of size $`\exp(O_\eta(F))`$. See [additive consequences](energy.md) and [finite checks](checks.md).
