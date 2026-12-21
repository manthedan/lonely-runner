# Earlier lists without a common normalization of the speeds

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A fixed prime can split a speed list into many valuation ranges, with arbitrarily large gaps between them. Requiring one simultaneous choice of finite-prime coordinates for all the speeds can then fail. We give an extension of [the earlier list theorem](../prior-coordinates/README.md) at the cost of allowing additional translated observations of the finite coordinates. All observations still use earlier real times.

## 1. Finite theorem

Take sets $`V=V_N`$ of at most $`N`$ distinct positive integers. For $`B=B_N\ge1`$ assume the following conditions as $`N\to\infty`$.

* The values $`x_v=v/B`$ are tight in $`(0,\infty)`$. This means that for every $`\epsilon>0`$ some compact interval contains them except for at most $`\epsilon N`$ speeds, for all sufficiently large $`N`$.
* For every fixed $`J>0`$,

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2).
```

* The speeds almost cover, meaning that for $`t`$ uniform in $`[0,1)`$,

```math
\Pr\{\|vt\|>1/N\text{ for every }v\in V\}\to0.
```

Use also an independent Haar sample $`\beta`$ in $`\widehat{\mathbb Z}=\prod_p\mathbb Z_p`$. An ordinary hit is a speed $`v\in V`$ and rational center $`z`$ with $`vz\in\mathbb Z`$ and $`|t-z|\le1/(Nv)`$. Its time coordinate is $`s=NB(t-z)`$.

**Theorem 1.** Along a subsequence there are deterministic data as follows.

1. A sublist $`W_N\subseteq V_N`$ still almost covers.
2. For each prime $`p`$ there is a nonempty finite or countable set $`J_p\subseteq\mathbb N`$ of indices, and a centering integer $`m_{p,j,N}\ge0`$ for each $`j\in J_p`$. Different centerings at the same prime are separated by gaps tending to infinity.
3. Each $`v\in W_N`$ is assigned an index $`j_p(v)\in J_p`$ at every prime. For each fixed $`p`$, the pairs

```math
(j_p(v),\nu_p(v)-m_{p,j_p(v),N})
```

   are tight on the discrete set $`J_p\times\mathbb Z`$ in the same sense, with at most $`\epsilon N`$ exceptions to a fixed finite set.

For every $`0<\epsilon<1`$ there is a fixed $`T>0`$ such that for each fixed lead $`H>0`$ there is a finite $`L(H,\epsilon)`$ with the following property. For **every** positive integer $`M\ge2`$ one can output a list of length at most $`L(H,\epsilon)`$ of elements of

```math
\prod_{p\mid M}(J_p\times \mathbb Q_p/M\mathbb Z_p)
```

using only the bounded observations in §2 at times $`s<-T-H`$. With probability greater than $`1-\epsilon`$ at all sufficiently large indices on the subsequence, some ordinary hit from $`W_N`$ with $`|s|\le T`$ has its tuple

```math
\left(j_p(v),\ p^{m_{p,j_p(v),N}}(\beta_p-z)
\bmod M\mathbb Z_p\right)_{p\mid M}
```

on the list. In particular the list length is independent of the number of target primes and digits.

## 2. Observations and proof

Let $`\Gamma`$ be the countable group of finitely supported rational arrays $`\gamma=(\gamma_{p,j})`$ on pairs $`(p,j)`$ with $`p`$ prime and $`j\in J_p`$. A clock $`\gamma`$ records for each $`v\in W_N,z\in\mathbb Q`$ the real time $`s`$ above, the label of $`v`$, and the finite coordinate

```math
a^\gamma=v(\beta+c_N^\gamma-z),\qquad
(c_N^\gamma)_p=\sum_{j\in J_p}\gamma_{p,j}p^{-m_{p,j,N}}.
```

Thus only the finite coordinate is translated. Clock zero is the original return observation.

For each $`\epsilon,H,M`$ a single rule on the subsequence suffices. It uses finitely many capped counts in bounded earlier time intervals and compact speed ranges, using finitely many clocks. One may inspect $`a^\gamma\in d^{-1}\widehat{\mathbb Z}`$ and $`d\cdot a^\gamma`$ modulo a fixed integer, for fixed $`d\ge1`$. Label bins may use intervals of $`x_v`$, tests of $`j_p(v)`$, and compact open tests and their complements on

```math
u_{v,p}=v p^{-m_{p,j_p(v),N}}
```

at finitely many primes. The output menu is finite. The bounds on observations and menu can depend on the subsequence, $`\epsilon,H`$ and $`M`$. The centering powers in the translations may grow with $`N`$.

[Valuation classes](classes.md) constructs the sublist and deterministic data. [The clocks](clocks.md) gives the limiting symmetries. [Prediction by profiles](profiles.md) proves detection of the full tuple using all the clocks. [The diffuse part](diffuse.md) and [independence](independence.md) show that the actual points at time atoms of the enlarged compensator still cover almost surely, which allows arbitrarily high success probability. Finally [transfer](transfer.md) gives the finite conclusion. See also [the finite checks](checks.md). This is a necessary condition for an almost cover. It leaves open whether the additional observations can be discarded, and does not prove the lonely runner conjecture.
