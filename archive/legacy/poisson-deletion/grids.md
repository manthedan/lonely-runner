# Integer grids when the speeds are comparable

[Main results and proof index](README.md)

## 1. Deleting the rational parts

Suppose $`V`$ has at most $`N`$ positive integer labels, all polynomially bounded, and is tight at a speed scale $`B`$,

```math
\lim_{K\to\infty}\limsup_N N^{-1}
\#\{v\in V:v/B\notin[1/K,K]\}=0.
```

Suppose also that for every positive integer step $`g`$ and length $`J_N=N^{1+o(1)}`$, both allowed to vary with $`N`$,

```math
|V\cap g[1,J_N]|=o(N).
\tag{1}
```

Here $`g[1,J_N]`$ consists of the products of $`g`$ with positive integers up to $`J_N`$.

**Proposition.** If $`p_N(V)\to0`$, then along a further subsequence of every subsequence there is an almost cover $`R\subseteq V`$ such that for every $`J_N=N^{1+o(1)}`$,

```math
\#\{(v,w)\in R^2:\max(v,w)/\gcd(v,w)\le J_N\}=o(N^2). \tag{2}
```

Use [the extraction by maximal parts](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations), with parts $`A_i`$ at steps $`G_i`$ and nested remainders $`R_j`$ after $`j`$ parts. Each step is polynomially bounded, and on $`A_i`$ we have $`G_i/\gcd(G_i,v)\le N^{o(1)}`$ and $`v/G_i\le N^{1+o(1)}`$. If $`D=N^{o(1)}`$, the labels whose denominators divide $`D`$ are on the grid of step $`G_i/\gcd(G_i,D)`$ and length $`N^{1+o(1)}`$. Thus (1) gives both denominator hypotheses of [Theorem 1](README.md#1-statement).


The real scale assumption holds on every sublist. Thus for each fixed $`j`$ the successive applications telescope to

```math
p_N(V)=p_N(R_j)\exp\!\big(-[m_N(V)-m_N(R_j)]\big)+o_j(1).
\tag{3}
```

For a finite extraction use its final remainder. Otherwise take $`j_N\to\infty`$ sufficiently slowly that (3) still holds with error tending to zero and set $`R=R_{j_N}`$. By nesting, $`R\subseteq R_j`$ eventually for every fixed $`j`$. For any chosen $`J_N`$ the upper limiting normalized count in (2) is therefore bounded by the corresponding upper limit on $`R_j^2`$ for every fixed $`j`$. These bounds tend to zero by the last property of the cited extraction. This avoids any need to choose one near-linear cutoff dominating all possible such cutoffs. Since the exponential is at least $`e^{-2}`$, the proposition follows.

## 2. Reduced height

**Corollary.** Suppose the sets $`V`$ of at most $`N`$ distinct positive integers are tight at a speed scale, $`p_N(V)\to0`$ and

```math
\max V/\gcd V\le N^{4/3+o(1)}.
```

Along a further subsequence of every subsequence there are a positive constant $`c`$, positive integral steps $`g_N`$ and lengths $`J_N=N^{1+o(1)}`$ such that

```math
|V\cap g_N[1,J_N]|\ge cN.
```

Divide by the common gcd, also dividing the speed scale. Uniform time preserves the missed measure. If no such subsequence exists, the divided sets satisfy (1), since a grid lifts by multiplying its step back. Apply the proposition. The resulting $`R`$ has reduced maximum at most $`N^{4/3+o(1)}`$. The [near-linear pair theorem](../near-linear-pairs/README.md#1-statement) forces a positive fraction of pairs below some near-linear threshold on a further subsequence, contradicting (2).
