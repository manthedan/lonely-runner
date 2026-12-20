# LEM_ADELIC_SIEVE

[LEM_ADELIC_SIEVE](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ADELIC_ROW].** For $`m,H\in\mathbb N`$, let $`G=\gcd(H,z)`$ with $`z`$ uniform modulo $`H`$, and $`C_m(u)=\#\{1\le k\le u:(k,m)=1\}`$. For each $`R_0>0`$, uniformly in $`m,H`$ and $`R\ge R_0`$,

```math
\mathbb E\left[\frac{G}{\varphi(m)}C_m(mR/G)\right]\ll_{R_0} R.
```

The same holds for $`G=\prod_p p^{\min(\nu_p(z),b_p)}`$ with Haar $`z\in K`$, any fixed nonnegative integer exponents $`b_p`$ making the product almost surely finite, by truncation and Fatou.
2. **Step 2 [uses 1].** For $`u\ge2`$, $`\Pr(G\in[u,2u])\ll 1/\log u`$. Expand $`\log G`$ as $`\sum_{p^j\mid G}\log p`$. The terms $`j\ge2`$ cost $`O(1)`$ in expectation. For $`p\mid H`$, the first power contributes at most

```math
\frac{\log p}{p}\left(\Pr\{pG\in[u,2u]\}+1/p\right).
```

Indeed conditional on $`p\mid z`$, $`G`$ has law $`p\gcd(H/p,z')`$ for uniform $`z'`$ modulo $`H`$, and the inner gcd differs from $`\gcd(H,z')`$ only if $`p\mid z'`$. Sum by $`\sum_{v\le p\le2v}\log(p)/p\ll1`$ uniformly in $`v`$, by the binomial coefficient bound on primes.
3. **Step 3 [uses 2].** Put $`Q=mR/G`$. When $`Q\ge\tau(m)^2`$, inclusion-exclusion gives $`C_m(Q)\le Q\varphi(m)/m+\tau(m)\le 2Q\varphi(m)/m`$ by $`m/\varphi(m)\le\tau(m)`$. For large $`m`$, $`1\le Q<\tau(m)^2`$ implies $`G\ge\sqrt m`$. Its probability is $`O(\log(2\tau(m))/\log m)`$ by Step 2. Use $`C_m(Q)\le Q`$ there, with

```math
m/\varphi(m)\ll\log\log m,\qquad
\log\tau(m)\ll\log(m)/\log\log m.
```

For the first estimate put $`Y=\log m`$. Primes above $`Y`$ dividing $`m`$ contribute boundedly to the Euler product. Below $`Y`$, replacing $`p^{-1}`$ by $`p^{-1-1/\log Y}`$ costs a bounded factor by the dyadic prime bound of Step 2. The enlarged zeta sum is $`O(\log Y)`$. For the second estimate primes up to $`\sqrt Y`$ contribute $`O(\sqrt Y\log Y)`$ to the logarithm, and the sum of exponents above $`\sqrt Y`$ is $`O(Y/\log Y)`$. Bounded $`m`$ are immediate from $`C_m(Q)\le Q`$. This proves Step 1.
