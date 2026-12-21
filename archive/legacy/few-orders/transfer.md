# Transfer with fewer distinct residue classes

[Main results and proof index](README.md)

Use the [grid theorem](../grid-orders/README.md) on exact divisibility in almost covers. We prove all its conclusions, including simultaneous divisibility, when the admissibility test is replaced by

```math
\boxed{\displaystyle
  r_v\le N\exp\!\left(-A_\xi(\log\log N)^2\right),
  \qquad
  d_v>N^\xi\max\{N^2/r_v,(N/r_v)^\beta\}.
  }\tag{1}
```

Here $`A_\xi`$ is sufficiently large depending on the fixed $`\xi>0`$ and $`\beta=2.7139795787\ldots`$ as before.

## 1. Harmonic estimate

First take polynomially bounded speeds and modulus as in [the grid proof](../grid-orders/upgrade.md#1-the-new-harmonic-estimate), with height exponent $`C`$. Use test (1) with a constant $`A_{\xi,C}`$ to be chosen. Take

```math
1\le K\le \log N.
```

We count the solutions

```math
av-bw=kg,\qquad 0<|a|,|b|\le KN
```

by their harmonics $`k\ne0`$. After discarding $`o(N^2)`$ ordered pairs we again claim that the resulting counts $`F(k)`$ satisfy

```math
\sum_{k\ne0}F(k)^2=o(N^4).
```

As before, pairs with two independent solutions to the congruence are already covered without discarding pairs by [the lattice and grid argument](../grid-orders/grid-harmonic.md#3-two-independent-solutions).

Ignore pairs without solutions and consider the remaining pairs, with all solutions collinear through zero. Use dyadic bands for the residue class sizes of the two labels and the height of their shortest solution with positive first coefficient. Write $`m,n,H`$ for the three lower endpoints and put

```math
U=N/m,\quad V=N/n,\quad T=\max(U,V),\qquad R=(1+\log(TH))^{10}.
```

In every band we can discard at most $`N^2/R`$ ordered pairs so that the remaining harmonic counts $`f(k)`$ there satisfy

```math
\sum_{k\ne0} f(k)^2<N^4/R. \tag{2}
```

Otherwise take $`A_{\xi,C}=i`$ for each positive integer $`i`$, with failures for some arbitrarily large and successively increasing $`N_i`$. The number of ordered pairs in each failed band exceeds $`N^2/R`$. In particular

```math
\frac{\log T}{(\log\log N)^2}\longrightarrow\infty
```

by the multiplicity bound (1). We may pass to limiting exponents for $`T,H`$ to base $`N`$.

If the limit for $`T`$ is positive, use [the earlier argument at a single large harmonic](../grid-orders/upgrade.md#1-the-new-harmonic-estimate). Indeed even without discarding any pair we would have

```math
\sum_{k\ne0} f(k)^2\ge N^4/R,\qquad
\sum_{k\ne0} f(k)\le 2KN^3/H
```

by failure and collinearity. Thus $`(N/H)\max f(k)\ge N^{2-o(1)}`$ using $`K,R=N^{o(1)}`$. For positive limiting exponent of $`T`$ this is ruled out in that argument with the same order hypothesis. The upper multiplicity restriction was only used for the case $`T=N^{o(1)}`$.

We are left with $`T=N^{o(1)}`$. The two displayed estimates still hold and imply $`H=N^{o(1)}`$. Indeed at fixed nonzero $`k`$, first label $`v`$ and second class, the shortest solution is determined by the classes. Its signed integer multiplier must divide $`k`$, and each such choice determines $`w`$. As $`|k|`$ is polynomially bounded there are $`N^{o(1)}`$ choices by the divisor bound. There are at most $`V\le T`$ second classes, so $`\max f(k)\le N^{1+o(1)}`$, proving the assertion about $`H`$.

Also $`H\ge T^{1/3-o(1)}`$. The band has at least $`UV/(4R)`$ class pairs since each supplies fewer than $`4mn`$ label pairs. At a fixed first class there are $`O(H^2)`$ possible shortest coefficient pairs $`(a_*,b_*)`$, each giving at most $`|b_*|`$ second classes by solving the congruence. Reverse the roles as well. For $`H\le T`$ we have $`R=T^{o(1)}`$, and if $`H>T`$ the desired bound already holds.

Now $`h=\log H`$ satisfies $`h/(\log\log N)^2\to\infty`$. Every additive order exceeds $`N^{1+\xi}`$. We can apply [the estimate for shortest solutions](harmonic-divisors.md#1-conditions), since

```math
W=\exp(\sqrt h),\qquad R\le (1+5h)^{10}
```

and the signed multipliers of those solutions are bounded by $`KN/H`$ with $`K\le\log N\le W`$. That estimate works directly on the graph of labels in this band. Discard at most $`N^2\exp(-h^{1/3})`$ pairs to obtain a sum of squares $`O(N^4/W^2)`$, contradicting failure of (2).

This proves (2) with a suitable constant. To sum the estimates, group bands by $`j=\lfloor\log(TH)\rfloor`$. There are $`O((1+j)^3)`$ band triples for each $`j`$, by the dyadic choices and $`U,V,H\ge1`$. Also the smallest possible $`j`$ tends to infinity by the multiplicity bound. Thus even $`\sum R^{-1/2}=o(1)`$ over all bands. Discard the allowed pairs in each band and sum the norms of the remaining counts by the triangle inequality. This gives the harmonic estimate.

## 2. Transfer

Apply [the same transfer](../grid-orders/upgrade.md#2-exact-multiples) with $`A_\xi`$ at least the constant $`A_{\xi/2,C}`$ just obtained for the absolute polynomial height exponent there. The multiplicity upper bound still holds after deleting labels, and the order bound used in that transfer has not changed. Thus all conditional estimates, comparisons of nearby times and the simultaneous divisibility argument hold with (1).
