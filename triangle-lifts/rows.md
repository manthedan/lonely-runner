# Orthogonality across long-interval rows

## 1. Setup

Use fixed $`0<\delta<.1`$, $`N^\delta\le H\le N^{1-\delta}`$, $`V=N/H`$. Let $`A,B`$ be coprime positive integers, both $`H N^{o(1)}`$, and $`Q=A B`$. Use $`\lesssim`$ for subpower losses. Take arbitrary weights $`|f_u|\lesssim1`$ supported on positive integers $`u\le Nh`$, $`h^{\pm1}\lesssim1`$. For Dirichlet characters $`\chi\bmod A`$, $`\rho\bmod B`$, use the matrix

```math
F_{\chi,\rho}=\frac1N\sum_u f_u\chi(u)\rho(u).
```

**Lemma.** For any set $`S`$ of characters modulo $`A`$ we have

```math
\sum_{\chi\in S,\rho}|F_{\chi,\rho}|^2
  \lesssim 1+|S|/\sqrt V. \tag{1}
```

There is a symmetric statement for any set of columns. In particular for fixed $`\zeta<\delta/2`$, at most $`\lesssim N^\zeta`$ rows and at most $`\lesssim N^\zeta`$ columns have squared norm exceeding $`N^{-\zeta}`$.

## 2. Average over starts

First take a nonprincipal character $`\xi\bmod A`$ and an integer $`K\ge1`$. We claim

```math
\frac1A\sum_{r\bmod A}
  \left|\frac1K\sum_{0\le k<K}\xi(r+B k)\right|^2
  \lesssim 1/K. \tag{2}
```

Write $`q>1`$ for its primitive conductor and $`\xi^*`$ for the inducing primitive character. By Möbius inversion it suffices to handle

```math
\mathbf1_{s\mid n}\xi^*(n/s),\qquad s\mid A/q,\quad(s,q)=1,
```

up to the constant $`\xi^*(s)`$ on that summand. Indeed the extra primes of $`A`$ outside $`q`$ are all in $`A/q`$. There are subpower many such terms.

The displayed function is periodic modulo $`s q`$. Its normalized finite additive Fourier coefficient at zero vanishes. At any other frequency its magnitude is at most $`1/(s\sqrt q)`$ by the primitive Gauss sum identity. As $`B`$ is a unit modulo $`s q`$, Parseval bounds the corresponding left side of (2) by

```math
\frac1{s^2 q}\sum_{j=1}^{s q-1}
\min\left(1,\frac1{K^2\|j/(s q)\|^2}\right)
  \ll \frac1{s K}.
```

Here $`\|\cdot\|`$ is distance to an integer, and we split the sum at distance $`1/K`$. This argument also covers $`K>s q`$, when the zero frequency must be absent. Triangle inequality proves (2).

## 3. Proof of the row bound

Set $`K=\lceil Nh/B\rceil`$, so $`K=V N^{o(1)}`$. For each $`r\in[1,B]`$ the character vectors on $`r+B k`$, $`0\le k<K`$, have the Gram matrix

```math
T_{\chi,\chi'}(r)=\frac1K\sum_{0\le k<K}
(\chi\bar\chi')(r+B k),
  \qquad \chi,\chi'\in S.
```

For $`\chi\ne\chi'`$ the product is nonprincipal, so the average of $`|T_{\chi,\chi'}|^2`$ over these $`r`$ is $`\lesssim1/K`$ by (2), enlarging to complete periods at cost $`O(1+A/B)\lesssim1`$. The diagonal entries are at most one. Bound the off-diagonal operator norm by the square root of the sum of the squared entries. Cauchy gives

```math
\frac1B\sum_{r=1}^B\|T(r)\|_{\mathrm{op}}
  \lesssim 1+|S|/\sqrt V. \tag{3}
```

Orthogonality on the second character coordinate gives

```math
\sum_{\chi\in S,\rho}|F_{\chi,\rho}|^2
  = \frac{\varphi(B)K^2}{N^2}
\sum_{\substack{1\le r\le B\\(r,B)=1}}\sum_{\chi\in S}
  \left|\frac1K\sum_{0\le k<K} f_{r+B k}\chi(r+B k)\right|^2.
```

For each $`r`$ the sum over $`\chi`$ is at most $`\|T(r)\|_{\mathrm{op}}`$ times the mean square of the corresponding weights, by the Gram matrix identity. Since $`BK/N\lesssim1`$, (3) proves (1).

## 4. Entrywise multiplier

Take $`P=N^{p+o(1)}`$ with $`0<p<\delta/1000`$ and $`M=(H/P) N^{o(1)}`$. For a smooth test $`\phi`$ supported on a fixed compact subset of $`(0,\infty)`$ with subpower bounds on its fixed derivatives, and positive integer $`E\lesssim1`$, define

```math
\lambda_{\chi,\rho}=\frac1M\sum_{(m,E)=1}
\phi(m/M)\chi(m)\rho(m).
```

The squared norm of every row and column is $`\lesssim P`$. Indeed for fixed $`\chi`$ use orthogonality in $`\rho`$ and note that the number of multipliers per residue modulo $`B`$ is bounded since $`M/B`$ is small by a power. This yields $`\lesssim B/M\lesssim P`$. The argument in the other direction is identical.

Unless both characters are principal the product character modulo $`Q`$ is nonprincipal. Then

```math
|\lambda_{\chi,\rho}|\lesssim
M^{-1/2}Q^{3/16}\lesssim P^{1/2}H^{-1/8}. \tag{4}
```

Use the [ordinary Burgess bound, parameter two in (1)](https://arxiv.org/pdf/2010.09530#page=1) on intervals for the primitive inducing character of conductor $`q\mid Q`$. It gives $`\lesssim R^{1/2}q^{3/16}`$ at length $`R`$ by taking an arbitrarily small fixed conductor loss. This parameter is available for every conductor. The extra unit and coprimality conditions are removed by Möbius inversion at subpower cost and reduce to sums on multiples of divisors, where multiplicativity applies. Partial summation gives (4) since the weight has subpower variation.

**Proposition.** Form the matrix

```math
C_{\chi,\rho}=F_{\chi,\rho}\lambda_{\chi,\rho}
```

and set its entry at the two principal characters to zero. Then

```math
\|C\|_{\mathrm{op}}\ll N^{-\delta/100}. \tag{5}
```

This is the operator norm between the two ordinary counting $`\ell^2`$ spaces.

Indeed put $`\zeta=\delta/16`$. Call a row or column large if its squared norm in $`F`$ is greater than $`N^{-\zeta}`$. All squared norms in $`F`$ are $`\lesssim1`$ by (1) at a singleton. By Cauchy, each absolute row or column sum of $`C`$ is $`\lesssim P^{1/2}`$, improved to $`\lesssim P^{1/2}N^{-\zeta/2}`$ for those that are not large. The submatrix on all small rows, and the one on large rows but small columns, each have operator norm

```math
\lesssim P^{1/2}N^{-\zeta/4}
```

by the Schur bound. There are $`\lesssim N^\zeta`$ large rows and likewise columns by (1). Their remaining block has operator norm $`\lesssim N^\zeta P^{1/2}H^{-1/8}`$ by (4) and the trivial bound on $`F`$. Both estimates imply (5).
