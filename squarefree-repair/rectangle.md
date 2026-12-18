# A congruence count away from an axis

[Main results and proof index](README.md)

All logarithms are to base two. Let $`j\to\infty`$. Take a modulus $`r=r_0 R\le 2^{8j}`$, with $`(r_0,R)=1`$ and $`\log r_0=o(j)`$. Modulo $`r_0`$ use any fixed primitive row. Independently at each $`p^t\Vert R`$, take a uniformly random primitive row modulo $`p^t`$, conditioned to avoid at most $`C(1+\log p)^2`$ projective directions modulo $`p`$. The primes of $`R`$ are assumed sufficiently large in terms of $`C`$. Use the Chinese remainder theorem to obtain a row $`\beta`$ modulo $`r`$.

**Lemma.** For real bounds $`A\ge2^{j/3}`$ and $`B>0`$, the expected number of integer points

```math
|i|\le A,\qquad 0<|b|\le B,\qquad
\beta(i,b)=0\bmod r
```

is $`O(AB/r)`$. The exclusion of $`b=0`$ is important. Fixed congruences can leave the entire horizontal row available.

## 1. Counting at fixed height

Write the fixed congruence as $`a_0 i+b_0 b=0\bmod r_0`$ and set $`k=(a_0,r_0)`$. We need $`k\mid b`$, and then $`i`$ lies in one class modulo $`r_0/k`$. Fix a nonzero $`b`$ satisfying that condition.

For the remaining primes consider the function of $`i`$

```math
W(i)=R\,\Pr\big(\beta(i,b)=0\bmod R\big).
```

Let $`g=(i,b,R)`$. For each possible $`g\mid (b,R)`$ put $`i=gI`$. For $`p\mid R/g`$ we need the column $`(I,b/g)`$ to be nonzero modulo $`p`$ and its direction must avoid the $`s_p\le C(1+\log p)^2`$ lines annihilated by the excluded row directions. If $`p\mid b/g`$, either every $`I`$ is impossible or only $`I=0\bmod p`$ is forbidden. If $`p\nmid b/g`$, at most $`s_p`$ residues of $`I`$ are forbidden. Once these exclusions hold,

```math
W(gI)=g\prod_{p\mid R/g}\frac{p}{p+1-s_p}. \tag{1}
```

Indeed the first digit of a primitive annihilator fixes one projective direction and each further digit costs $`1/p`$. Primes where $`g`$ uses the entire prime power require no tests. The nonzero conditions impose the exact gcd requested.

For $`g\le2^{j/10}`$ the range of $`I`$, after imposing the fixed congruence on $`i`$, is an arithmetic progression with at least $`2^{j/6}`$ terms for large $`j`$. In this progression the proportion passing the exclusions is at most a constant times the product of their residue densities. Here are the details. Omit all primes $`p>j^4`$ in the count, whose omitted product is $`1-o(1)`$ since there are at most $`8j`$ primes and each omits a fraction $`O((1+\log p)^2/p)`$. For the remaining primes let $`\lambda_p`$ be the excluded fraction, discarding impossible cases. Each $`\lambda_p\le1/2`$ and $`L=\sum\lambda_p=O((1+\log j)^3)`$ even by summing over integers. Use inclusion-exclusion through the first even integer $`m\ge(1+\log j)^5`$. This gives an upper bound, by the alternating binomial identity applied to the number of failures. Under the independent law the difference from the exact product is at most

```math
L^{m+1}/(m+1)!=o\left(\prod_{p}(1-\lambda_p)\right)
```

by the next odd truncation and $`\prod_p(1-\lambda_p)\ge\exp(-2L)`$. In the actual progression the step is coprime to these primes. For a subset of size at most $`m`$ the deviation of its count from length times the product probability is at most $`j^{4m}`$ by complete periods. Summing this error over at most $`(1+j^4)^m`$ subsets still gives $`2^{o(j)}`$, negligible compared with the required count.

Thus the contribution to $`\sum_i W(i)`$ of each such $`g`$ is bounded by a constant times $`Ak/r_0`$ times its contribution to the exact mean of $`W`$ in $`i\bmod R`$. In fact both use the factor in (1) multiplied by $`1/g`$ and the same product of residue densities.

## 2. Averaging over the height

The exact mean just mentioned has a simple expression. Taking the row $`(u,v)`$ first modulo $`R`$ and writing $`h=(u,R)`$, the mean in $`i`$ equals the row average of $`h1_{h\mid b}`$. Consequently the sum over $`0<|b|\le B`$, $`k\mid b`$ of these means is at most $`2B/k`$, since $`(h,k)=1`$. This proves the bound $`O(AB/r)`$ for the part already considered, after dividing by $`R`$.

For $`g>2^{j/10}`$ ignore all residue exclusions. Formula (1) is at most $`g\,2^{o(j)}`$, uniformly since the number of distinct prime factors of $`R\le2^{8j}`$ is $`o(j)`$. Count at most $`2B/g`$ nonzero multiples of $`g`$ for $`b`$ and at most $`1+2A/g`$ multiples for $`i`$. Their total contribution before dividing by $`R`$ is

```math
\ll B\,2^{o(j)}(1+A\,2^{-j/10})
  =o(AB/r_0),
```

using the elementary divisor bound $`\tau(R)=2^{o(j)}`$. To see that bound, for any fixed $`\eta>0`$ use $`t+1\le p^{\eta t}`$ for all sufficiently large primes, absorbing the finite supremum of $`(t+1)/p^{\eta t}`$ for each smaller prime in a constant. This proves the lemma.
