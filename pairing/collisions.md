# Prime coincidences

[Main results and proof index](README.md)

We now use the [pairing and transfer estimates](transfer.md). Let

```math
L=\frac1{20}\log\log N,\qquad
\mathcal P=\{q\text{ prime}:L\le\log\log q<2L\}.
```

The primes in this set are all larger than any fixed power of $`\log N`$ and smaller than $`B=N^\epsilon`$, for large $`N`$. Their reciprocal sum is $`L+o(1)`$ by Mertens' estimate.

## 1. Lower bound in the independently paired measure

At each state, call a prime $`q\in\mathcal P`$ available for $`i`$ when

```math
q\nmid xyS z_i a_i b_i c_i.
```

Uniformly, the sum of $`1/q`$ over unavailable primes is $`o(1)`$, by polynomial size of the integer being tested. Take for $`M_{ij}(s)`$ the number of primes available for both $`i,j`$ with

```math
a_i/b_i=a_j/b_j\pmod q.
```

For a fixed $`q`$ write $`A_q`$ for the sum in (10) restricted to available extensions. Cauchy over the at most $`q`$ residues gives, before deleting (12),

```math
\sum_{i,j}\frac{w_i w_j}{d'_i d'_j} M_{ij}
  \ge\sum_{q\in\mathcal P}\frac{A_q^2}q
  \ge (L-o(1)) A^2.
```

For the last step use $`A^2-A_q^2\le 2A(A-A_q)`$ and sum the unavailable prime estimate with each individual weight. Since $`\#\mathcal P=N^{o(1)}`$, deleting (12) costs $`o(1)`$ per state even with these factors. By (11), the sum integrated over the states and summed over $`x,y`$ is $`\gg N^2 L`$. By (15), on the transferred times,

```math
\int \sum_{\mathrm{outputs}} w_i w_j M_{ij}\,dt\gg L. \tag{17}
```

No score is required to be independent of the prime tests. The independence used in Cauchy is the product of the two conditional weights at the same state.

## 2. An upper bound at actual hits

Use the signed displacement

```math
D_{uv}=(u n_v-v n_u)/(u,v)
```

at two hits with distinct centers. For every output the additional prime $`p`$ in (13) divides all three displacements among $`x,z_i,z_j`$, by (14) and the exclusion of prime divisors of the labels and coefficients. We have $`\log\log p\ge16L`$ for large $`N`$.

Every prime counted by $`M_{ij}`$ divides $`D_{z_i z_j}`$ but does not divide $`D_{x z_i}`$. Indeed $`q\nmid J`$ since $`q\le B`$ and $`q\nmid S`$, so (14) and availability give both claims. Thus $`M_{ij}`$ counts only noncommon prime factors of one displacement. By [Common prime factors, Theorem 1](../common-factors/README.md#1-the-estimates) there is a common event of probability $`O(L^{-1/4})`$ outside which

```math
M_{ij}\le 2L^{9/10}
```

on all outputs. The theorem applies directly to the three distinct centers and the given radius $`T/N`$.

For completeness put $`M(t)`$ equal to the largest number of prime factors from $`\mathcal P`$ of a displacement of any two hits at distinct centers, or zero if there are none. For each fixed positive integer $`j`$ we have

```math
\int M(t)^j\,dt\ll_j L^j.
```

Indeed bound the maximum by a sum of the powers over label pairs. For a given pair, the probability with a prescribed positive integer $`b`$ dividing the nonzero displacement is $`O(1/(N^2 b))`$, by counting multiples in the range of §1 of [Coordinates](state.md) and using the interval bound there. Expanding the power and grouping repeated primes, the sum over the reciprocals of the products of distinct primes is $`O_j(\sum_{k=1}^j(L+1)^k)`$, as needed.

By [the distinct-center estimate, Theorem 1](../distinct-tails/README.md#1-the-bound), $`\int Z^{5/2}=O(1)`$. On the exceptional event of probability $`O(L^{-1/4})`$, (16) and Hölder with exponents $`5/4,10,10`$ bound its contribution to (17) by $`O(L^{1-1/40})`$, using $`M_{ij}\le M(t)`$. Off that event the contribution is $`O(L^{9/10})`$. This contradicts (17) and proves Theorem 1.
