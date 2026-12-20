# Averaging random matchings with arbitrary vertex colors

[Statement](README.md) · [Use in the frame](frames.md)

## 1. A uniform estimate

Use $`s`$ disjoint copies of a vertex set of size $`O(P)`$, for fixed $`s\ge1`$. A matching is a collection of disjoint edges, each using one vertex in each copy. Allow edge weights $`|w_e|\le1`$. For colors $`|x_i|\le1`$, set

```math
F_H(x)=\frac1P\sum_{e\in H} w_e \prod_{i\in e} x_i.
```

Let $`H_1,\ldots,H_m`$ be independent random weighted matchings, with arbitrary distributions. If $`m\asymp P/\log P`$, then

```math
\mathbb E\sup_x \left|\frac1m\sum_{j=1}^m
( F_{H_j}(x)-\overline F_j(x))\right|=o(1),\qquad
\overline F_j(x)=\mathbb E F_{H_j}(x). \tag{3}
```

In the latter expectation $`x`$ is fixed. The bound depends only on $`s`$ and the implicit constants. We can use real variables and weights by expanding real and imaginary parts.

This is a special case of the method for bounding widths of images of Boolean cubes in [Briët and Gopi](https://arxiv.org/abs/1711.05624). We include a proof with matrices on subsets for the precise uniformity we need.

## 2. Encoding one matching

First reduce (3) by independent copies, random swaps with those copies and the triangle inequality to twice the bound for

```math
\mathbb E_{\varepsilon}\sup_{x_i=\pm1}
  \left|\frac1m\sum_{j=1}^m\varepsilon_j F_{H_j}(x)\right|, \tag{4}
```

uniformly for deterministic matchings and with independent uniform signs $`\varepsilon_j`$. Extreme colors suffice by separate affinity.

Make the edge size even, $`2a`$, by adding a copy of the vertices of the first slot if needed. In each edge add the vertex corresponding to its first slot. Assigning the new colors all one recovers the old polynomial. We may add isolated vertices so the total number $`n`$ satisfies $`n\asymp P`$. Put

```math
l=\lceil 2a n^{1-1/a}\rceil,\quad
M=\binom nl.
```

Use $`n`$ large. For a uniform $`l`$-subset $`S`$ and fixed edge $`e`$, the event $`|S\cap e|=a`$ has probability

```math
\rho=\binom{2a}a \binom{n-2a}{l-a}/M\asymp_a 1/n.
```

Call this an eligible edge of $`S`$. Given this event, the expected number of eligible edges of its matching is bounded by a constant depending only on $`a`$. Indeed each other edge is disjoint, and its conditional probability is $`O_a((l/n)^a)`$ by the uniform choice of $`l-a`$ vertices outside $`e`$. For some fixed $`C_a`$, the probability $`\rho_e`$ of eligibility of $`e`$ and at most $`C_a`$ eligible edges is therefore at least $`\rho/2`$. Flipping $`S`$ to $`S\triangle e`$ preserves both properties by disjointness.

Define a symmetric matrix $`A_H`$ on $`l`$-subsets with entries

```math
A_H(S,S\triangle e)=w_e/(P\rho_e)
```

on these retained pairs and zero elsewhere. Each row has absolute sum $`O_a(n/P)`$, so $`\|A_H\|\ll1`$. For the unit vector $`u_x(S)=M^{-1/2}\prod_{i\in S}x_i`$,

```math
u_x^T A_H u_x= F_H(x).
```

## 3. Trace estimate

Write $`A_j=A_{H_j}`$ and take any positive integer $`b`$. In the expansion of $`\mathbb E\operatorname{tr}(\sum_j\varepsilon_j A_j)^{2b}`$ every surviving word admits a pairing of equal letters. There are at most $`(2b)^b m^b`$ such words, by choosing a pairing and the letters on it. Each trace has modulus at most $`M(\max_j\|A_j\|)^{2b}`$. Hence (4) is

```math
\ll M^{1/(2b)}\sqrt{b/m}.
```

Take $`b=\lceil\log(2M)\rceil\ll_a n^{1-1/a}\log n`$. This bounds (4) by $`O(P^{-1/(2a)}\log P)`$ and proves (3).
