# Odd paths with a divisor recorded at either endpoint

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-theorems). Use a large family on which $`G_y,G_z`$ attain the indicated maxima. After taking most productive choices they are functions of $`x,y,F_y`$ and $`x,z,F_z`$, respectively. Use

```math
r_y=b/(F_z G_y),\qquad r_z=c/(F_y G_z)
```

for the two signed residuals, with exponents $`e_y,e_z`$.

## 1. A coloring and a stationary path

First restrict so that every $`b`$ on the family has subpower gcd with **every** $`c`$ on the family. Color primes independently red and blue. On a given edge require each prime dividing $`bc`$ to be red when its exponent in $`b`$ is greater than or equal to that in $`c`$, and blue otherwise. A polynomially bounded integer has $`o(\log N)`$ distinct prime factors, as the product of $`j`$ distinct primes is at least $`j!`$. The expected retained weight is large. Fix a coloring giving a large family. On it the blue part of every $`b`$ and the red part of every $`c`$ each divide the within-edge gcd, which gives the claim.

Form a weighted bipartite graph with components indexed by $`x,G`$. The two vertex types are $`(y,F_y)`$ and $`(z,F_z)`$ inside their components. Denote by $`D(v)`$ the sum of original weights on edges at a vertex, and by $`W=N^{2-o(1)}`$ the total weight. Take a path of length $`\ell=2k+1`$ starting on the $`y`$ side, with fixed $`k\ge1`$. Give the first edge probability $`w/W`$. At each further step take an independent choice of incident edge with probability $`w/D(v)`$ given the current vertex $`v`$. Every step has marginal edge law $`w/W`$. The reversed path has the analogous law starting on the $`z`$ side, since the probability of any path is the product of the edge weights divided by $`W`$ and by the degrees of all interior vertices.

Write $`F_i,G_i,L_i`$ for the tag, specified factor and divided label $`Y`$ or $`Z`$ at vertex $`i`$, where $`0\le i\le\ell`$. Here $`G_i`$ is the corresponding $`G_y`$ or $`G_z`$, distinct in notation from the common divisor $`G`$. At step $`i`$ with $`1\le i\le\ell`$ write $`u_i`$ for its departing residual and $`v_i`$ for its arriving residual. Define

```math
P=G_0 F_\ell\prod_{i=1}^{\ell}u_i,\qquad
Q=G_\ell F_0\prod_{i=1}^{\ell}v_i.
```

The two exponents are equal,

```math
[P]=[Q]=\alpha+k(e_y+e_z)=:\tau, \tag{3}
```

since on this odd path there is one more departure from the $`y`$ side and one more arrival on the $`z`$ side.

## 2. Coprimality along the path

We may assume throughout, outside probability $`o(1)`$, that

```math
D(\text{vertex }i)\ge N^{-o(1)}/F_i
  \quad(0\le i\le\ell),\qquad (P,Q)=N^{o(1)}. \tag{4}
```

All losses here can be taken uniform for the retained paths. For the degree bound fix $`\epsilon>0`$. The sum of $`1/F_i`$ over all vertices of one side is at most $`N^{2+o(1)}`$ by the choices of the two labels, the subpower number of possible $`G`$ dividing $`x`$, and the harmonic sum over polynomially bounded tags. Since vertex probabilities are $`D/W`$, discarding degrees below $`N^{-\epsilon}/F_i`$ costs $`o(1)`$. Send $`\epsilon`$ down to zero sufficiently slowly.

Given the path up to vertex $`i-1`$, consider a list of subpower size of candidate divisors above $`N^\epsilon`$ determined by that history. Each candidate $`n`$ dividing $`v_i`$ costs conditional probability at most

```math
\frac{N^{o(1)}}{F_{i-1} n D(\text{vertex }i-1)}
```

by the opposite bound with divisor $`F_{i-1}n`$. Thus the probability of any such hit on $`v_i`$ tends to zero, using (4) for degrees.

For $`u_i`$ the same vanishing conclusion follows by maximality. Otherwise, on a subsequence with positive probability, a listed $`n>N^\epsilon`$ divides $`u_i`$. Given the current vertex the transition law is independent of the earlier history, so we may use one history list per vertex maximizing that probability. The list is now specified by the appropriate data in Theorem 2, since allowing all $`G\mid x`$ costs only a subpower. By stationarity the corresponding edge family is large. The product of the specified factor there and $`n`$ is then a specified divisor of $`B`$ or $`C`$ with strictly larger exponent on a further large restriction, a contradiction.

Use the two conclusions with the divisors of

```math
G_0 F_0\prod_{j<i}|u_j v_j|.
```

There are only subpower many such divisors. Thus all cross gcds of a residual with earlier residuals or either initial factor are subpower in probability. Reverse the path for the terminal factors. Within an edge the two residuals have subpower gcd by hypothesis. Finally each of $`G_0,F_\ell`$ divides a $`b`$, and each of $`G_\ell,F_0`$ divides a $`c`$. The prime coloring controls every remaining gcd. This proves (4), again by letting the fixed tolerance decrease slowly.

## 3. The slope between two labels

Step $`i`$ gives

```math
u_i F_iG_{i-1}L_{i-1}
  +v_i F_{i-1}G_iL_i=-a_iX.
```

Multiply the congruences modulo $`X`$ along the path. Every interior factor $`F_iG_iL_i`$ occurs on both sides and has subpower gcd with $`X`$. Thus

```math
P L_0+ Q L_\ell\equiv0\pmod{X/d}
```

for some subpower $`d\mid X`$, by cancellation and odd length.

Fix $`x,G`$ and the original labels at the two ends, leaving their tags free. For fixed $`d`$ above, the cross determinant for two slopes $`P/Q`$ is divisible by $`X`$ up to a subpower divisor, using $`(X,L_0)=N^{o(1)}`$. Distinct slopes are separated by at least $`X N^{-2\tau-o(1)}`$. The range has length at most $`N^{o(1)} x/M`$. Indeed this follows from (3) for $`[x/M]=0`$. If $`[x/M]<0`$ all $`L_i`$ have size $`(M/G)N^{o(1)}`$. In the exact step equation the right side divided by the magnitude of either left term is at most $`N^{o(1)} x/M`$. Multiplication gives $`P/Q`$ within $`N^{o(1)} x/M`$ of $`-L_\ell/L_0`$.

By the second part of (4) each such slope gives at most subpower many possibilities for $`P,Q`$. Summing over $`d\mid X`$, the number of possible pairs $`P,Q`$ is at most

```math
N^{o(1)}(1+N^{2\tau-\mu}). \tag{5}
```

## 4. Charging the arriving product

A prescribed $`Q`$ specifies $`F_0,G_\ell`$ and the signed $`v_i`$ up to subpower choices by factorization. With these factors given, bound the path probability at the fixed starting labels $`x,y`$. At step 1 use the opposite bound on $`c`$ for $`F_0 |v_1|`$ and the first-edge normalization $`1/W`$. This costs

```math
N^{-2+o(1)}/(F_0|v_1|).
```

For each $`1<i<\ell`$, condition on the history and use the opposite bound for $`F_{i-1}|v_i|`$. By the degree part of (4) the conditional cost is at most $`N^{o(1)}/|v_i|`$ on admissible histories. At step $`\ell`$ use $`F_{\ell-1}G_\ell|v_\ell|`$, an actual divisor of the opposite coefficient at that step. The conditional cost is at most $`N^{o(1)}/(G_\ell |v_\ell|)`$. This last bound can ignore the terminal label. Altogether the probability for each prescribed $`Q`$ at $`x,y`$ is bounded by

```math
N^{-2+o(1)}/|Q|=N^{-2-\tau+o(1)}.
```

There are at most $`N^{3+o(1)}`$ settings of $`x,G`$ and the two label endpoints. By (5) and the probability $`1-o(1)`$ retained in (4),

```math
\tau\le 1+(2\tau-\mu)_+.
```

This gives (2) for $`k\ge1`$. At $`k=0`$ it follows from $`\alpha\le1`$. If $`S>0`$, the first term $`\alpha+kS`$ above one is at least $`\mu-1`$, so the step is at least $`\mu-2`$.
