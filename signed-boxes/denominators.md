# Choice of a denominator

[Main results and proof index](README.md)

Use $`d,\delta,\sigma,\gamma`$ from [the pair bounds](ratio.md). In this chapter and the [kernel argument](kernel.md) assume

```math
P_0(d)\le P\le N^{\sigma/(100d^2)},\qquad
L_i\ge N^\delta,\qquad
B=\prod_i L_i\le P N.
```

The vectors under consideration form a set $`U`$ of at most $`N`$ nonzero integral vectors $`b`$ with $`|b_i|\le L_i`$, with no two opposite. Put

```math
\kappa=P^{-3d},\qquad\Delta=P^{-4d},\qquad T=P^{100d^2}.
```

Directions are positive rational rays. Write $`g_b=\gcd(b_1,\ldots,b_d)`$ for the content.

## 1. A small prime or fewer directions

If $`U`$ occupies at most $`(1-\kappa)N`$ directions, put $`p=1`$. Form $`U_*`$ by replacing every $`b`$ with $`g_b\le T`$ by $`b/g_b`$, retaining the others unchanged, then removing repetitions. We have

```math
|U_*|\le (1-\kappa/2)N.
```

Indeed at most $`O_d(B/N^\delta)`$ vectors of the box have a zero coordinate. For full support the number with $`g_b>T`$ is at most

```math
\sum_{j>T} 2^d B/j^d\ll_d B/T^{d-1}.
```

The combined error is below $`\kappa N/2`$.

Otherwise there is a prime $`p\le P^2`$ such that

```math
p^d\#\{b\in U:p\mid g_b\}\le N/8. \tag{1}
```

Keep $`U_*=U`$ in this case.

To prove (1), retain one representative per direction temporarily. The omitted vectors add at most $`P^{2d}\kappa N=o_P(N)`$ to the left side, uniformly in $`p`$. Among the representatives with all coordinates nonzero the number with $`g_b\ge R`$ is $`O_d(B/R^d)`$ since their primitive directions are distinct and lie in the divided box. Thus $`g_b>P^4`$ adds $`o_P(N)`$ uniformly, as do all vectors with zero coordinates. For the remaining representatives sum over primes $`p\le P^2`$. Each representative contributes at most $`g_b^d`$ by factoring $`g_b`$. The total is therefore $`O_d(B\log P)`$ by dyadic summation. There are $`\gg P^2/\log P`$ primes in this range. Indeed in $`\binom{2m}m`$ each prime contributes a power at most $`2m`$ by the factorial formula, and this binomial coefficient is at least $`4^m/(2m+1)`$. The average contribution is $`O_d(N(\log P)^2/P)`$ as required. Here $`o_P`$ denotes a relative error tending to zero as $`P`$ grows. We only use that such errors are small enough by choice of $`P_0`$.

## 2. Rough numbers

Use the set of integers

```math
\mathcal Q=\{q=pr:(1-4\Delta)N\le q\le(1-3\Delta)N,\quad
\text{all prime factors of }r\text{ exceed }T\}.
```

We need

```math
|\mathcal Q|\gg_d \frac{\Delta N}{p\log P}\ge N P^{-5d-2}
\tag{2}
```

for large $`P_0`$ (the final weaker bound may absorb constants). Here is a short elementary sieve. The interval of $`r`$ has length $`X=\Delta N/p`$. Our exponents give $`T^{10}=o(X)`$.

First $`\sum_{\ell\le y}(\log\ell)/\ell=\log y+O(1)`$ for primes $`\ell`$. In fact $`\sum_{\ell\le y}\log\ell\ll y`$ by dyadic use of the divisibility of $`\binom{2m}m`$ by all primes in $`(m,2m]`$. Thus in $`\log(\lfloor y\rfloor!)`$ the prime contributions of exponent one total $`y\sum_{\ell\le y}(\log\ell)/\ell+O(y)`$, and all higher powers contribute $`O(y)`$ by convergence of $`\sum_{j\ge2}(\log j)/(j(j-1))`$. Integration of $`\log x`$ proves the estimate. Partial summation gives $`\prod_{\ell\le T}(1-1/\ell)\gg1/\log T`$.

For $`j=0,1,\ldots`$ take blocks of primes $`(\sqrt y,y]`$ with $`y=T^{2^{-j}}`$, stopping when $`y`$ falls below a fixed large constant. Sieve the remaining smaller primes exactly. In each block used, the estimate just proved gives

```math
\sum_\ell 1/\ell\le1.01,\qquad
\prod_\ell(1-1/\ell)^{-1}\le3.
```

For the first bound use $`\log\ell\ge(\log y)/2`$. Let $`n_j`$ count the divisors from block $`j`$, and put

```math
m_j=2+2j,\quad U_j=\sum_{a=0}^{m_j}(-1)^a\binom{n_j}a,
  \qquad E_j=\binom{n_j}{m_j+1}.
```

Since $`0\le U_j-\mathbf1_{n_j=0}\le E_j`$, the indicator that no block prime divides $`r`$ is at least $`\prod_j U_j-\sum_i E_i\prod_{j\ne i}U_j`$ by telescoping. Multiply by the exact indicator for the remaining primes.

In the model with independent prime divisibility of probability $`1/\ell`$, the resulting lower bound has expectation at least

```math
\prod_{\ell\le T}(1-1/\ell)\left(1-\sum_{j\ge0}
  \frac{3(1.01)^{3+2j}}{(3+2j)!}\right)
  \gg 1/\log T.
```

This uses $`\mathbb E U_j\ge1/3`$ and the factorial estimate on $`\mathbb E E_j`$ from the sum of reciprocals. The series is below $`2/3`$ by comparison of successive terms. Expanding into squarefree divisibility tests, each product contributes $`O(T^9)`$ divisors with coefficients of absolute value one, since $`1+\sum_{j\ge0}(2+2j)2^{-j}=9`$. The leading one covers the extra prime in a single error factor, and the finite small primes give only a constant. For each divisor $`e`$ the number of multiples in the interval is $`X/e+O(1)`$. The combined error $`O((1+\log\log T)T^9)`$ is $`o(X/\log T)`$, proving (2).
