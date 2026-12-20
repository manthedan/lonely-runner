# Fractions and large frequencies

[Statements](README.md) · [Scalar actions](actions.md)

Suppose (3) fails. Passing to a sequence, there is a set $`C\subseteq R_q^\times`$ of size at least $`q^\delta`$ on which $`S_q(c)\ge q^{-o(1)}`$. Here and below $`\lesssim`$ allows factors $`q^{o(1)}`$, and $`\asymp_*`$ means both inequalities. Both full domains must have sizes $`\asymp_* A,\asymp_* B`$, respectively.

## 1. Collision estimates on every divisor

Draw $`a,b`$ independently and uniformly in the full domains. Put $`X_a=r_a\bar a,\ Y_b=s_b\bar b`$ in $`R_q`$. Let $`U,V`$ be sums of $`k,l`$ independent copies of these variables respectively, where

```math
k=\left\lceil\frac{\log q}{2\log A}\right\rceil,\qquad
l=\left\lceil\frac{\log q}{2\log B}\right\rceil.
```

Both orders are positive and bounded. Write primes on variables for independent copies. For every $`d\mid q`$ we have

```math
\Pr(U=U'\bmod d),\ \Pr(V=V'\bmod d)\lesssim d^{-1/2}. \tag{4}
```

Here is the proof for $`U`$ and $`d>1`$. We can keep just $`j=\lceil\log d/(2\log A)\rceil`$ of the summands, since adding independent terms decreases the squared norm of a probability mass function. For a residue $`t\bmod d`$, tuples contributing to the shorter sum at $`t`$ give

```math
u=\prod_{i=1}^j a_i,\qquad
v=\sum_{i=1}^j r_{a_i}\prod_{h\ne i}a_h,\qquad
v\equiv t u\bmod d.
```

Their integer vectors lie in the parallelogram

```math
|u|\le A^j,\qquad |v-j\theta u|\le j E A^{j-1},
  \qquad E=\max(1,\max_a|r_a-\theta a|).
```

The area is $`\lesssim A^{2j-1}`$. This is the geometry-of-numbers step of [Bourgain–Garaev, Theorem 1](https://arxiv.org/pdf/1309.1124#page=7), with a sheared box.

If the vectors span the plane, triangulate their convex hull together with zero using every distinct vector as a vertex, splitting triangles and edges on insertion as needed. Each triangle has area at least $`d/2`$, by the congruence and the determinant. The number of vertices is at most three times the number of triangles. For each product $`u`$ the divisor bound permits only $`q^{o(1)}`$ tuples, so at most $`\lesssim A^{2j-1}/d`$ tuples contribute to this residue. The sum of their squared counts over all such residues is $`\lesssim A^{3j-1}/d`$.

In any remaining nonempty residue the fractions $`v/u`$ are all equal over the rationals. For any two tuples giving equal rational sums, in the list of $`2j`$ denominators each divides the product of the others. Indeed clear the denominators and use (1) on its own numerator. Thus every prime appearing in the total product appears at least twice. The number of such products up to $`A^{2j}`$ is $`O(A^j)`$ by writing them as $`s^2 t^3`$ with $`t`$ squarefree and summing $`A^j/t^{3/2}`$. Another divisor bound gives $`\lesssim A^j`$ ordered pairs of tuples.

Dividing the two bounds by the square of the domain size to power $`j`$ yields

```math
\Pr(U=U'\bmod d)\lesssim A^{-j}+A^{j-1}/d\le 2d^{-1/2}.
```

This argument allows every slope in (1), without a bound on the height of a numerator. It applies to $`V`$ as well.

## 2. A common set

For each $`c\in C`$ take maximizing weights. Replace the two normalizations in the sum by probability averages on the full domains. Apply Jensen first in $`a`$ with exponent $`2l`$, dropping $`\lambda_a`$ in absolute value. After expansion the remaining expectation is

```math
\mathbb E_{\mathbf b,\mathbf b'}\left[
  \left(\prod_{j=1}^l\mu_{b_j}\overline{\mu_{b'_j}}\right)
\mathbb E_a e_q(c X_a(V-V'))\right]\gtrsim1.
```

Drop the weights by the triangle inequality and apply Jensen to the outer average with exponent $`2k`$. We get

```math
\mathbb E\,e_q(c(U-U')(V-V'))\gtrsim1.
```

Thus there exists one set $`F\subset R_q`$ with $`|F|\lesssim M=\sqrt q`$ and

```math
\Pr(c(V-V')\in F)\gtrsim1\qquad(c\in C).
```

Take the set of $`t`$ with $`|\mathbb E e_q(tU)|^2`$ above half a common lower bound for the last expectations. The size bound follows from (4) at $`d=q`$ by Parseval.

There is a single set $`W`$ of values of $`V`$ with $`|W|\asymp_* M`$ and

```math
\#\{(v,v')\in W^2:c(v-v')\in F\}\gtrsim M^2\quad(c\in C). \tag{5}
```

First discard atoms heavier than $`L/M`$ for a sufficiently large $`L=q^{o(1)}`$, since their total mass is bounded by $`(M/L)\Pr(V=V')`$. Also discard atoms lighter than $`1/(ML')`$ with $`L'=q^{o(1)}`$ sufficiently large. In the event being counted, once one endpoint is fixed there are only $`|F|`$ choices for the other. Thus these two deletions can retain at least half of each lower bound with the same cutoffs throughout. Counting the remaining pairs proves (5). Finally any $`W_0\subseteq W`$ of size $`\gtrsim M`$ has probability $`\gtrsim1`$ under $`V`$, so for the projection $`\pi_d:R_q\to R_d`$ we have

```math
|\pi_d W_0|\gtrsim\sqrt d\qquad(d\mid q) \tag{6}
```

by (4) and Cauchy–Schwarz.
