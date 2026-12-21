# Counting relations after deleting atypical harmonics

[Main results and proof index](README.md)

Use the notation of Theorem 2 and fix $`s=2`$ or $`3`$. Write $`\rho=\rho_s`$. For a positive integer $`u`$, let $`\omega(u)`$ count its distinct prime factors. We use

```math
\sum_{p\le x}1/p=\log\log x+O(1)\qquad(x\ge 3)
```

with $`p`$ prime. To recall an elementary proof, the product of the primes in $`(n,2n]`$ divides $`\binom{2n}{n}`$, so dyadic summation gives $`\sum_{p\le x}(\log p)/p=O(\log x)`$. Thus replacing $`1/p`$ by $`p^{-1-1/\log x}`$ costs $`O(1)`$. The corresponding infinite Euler product is at most $`1+\log x`$ by integral comparison. The product of $`(1-1/p)^{-1}`$ through $`x`$ is at least $`\sum_{n\le x}1/n`$. Taking logarithms gives the estimate.

## 1. Deletion and a sieve estimate

For any fixed $`B`$ and $`u_N\to\infty`$, all but $`o(N)`$ positive integers $`n\le BN`$ satisfy

```math
\omega(n)\le L+u_N\sqrt L. \tag{2}
```

Indeed, primes through $`N^{1/4}`$ contribute mean $`L+O(1)`$ and variance $`O(L)`$ by counting single and double divisibility with individual probability errors $`O_B(1/N)`$. Only a bounded number of larger primes can divide the same $`n`$. Delete from the first $`s`$ positions the harmonics whose absolute coefficient violates (2).

Write $`D_2(a,b)=ab`$ and $`D_3(a,b)=ab(a-b)`$. For an integer $`g\ge1`$ let $`\omega_g(n)`$ count just the prime factors not dividing $`g`$, on nonzero $`n`$ of either sign. Use the following two bounds for $`1\le T\le 2BN`$, $`1\le g\le BN`$.

```math
\begin{aligned}
  \sum_{1\le n\le T}\rho^{s\omega(n)}
  &\ll T L^{O(1)}(\log(2T))^{\rho^s-1},\\
  \sum_{\substack{|a|,|b|\le T\\ D_s(a,b)\ne0}}
    \rho^{\omega_g(D_s(a,b))}
  &\ll T^2 L^{O(1)}(\log(2T))^{s(\rho-1)}.
\end{aligned} \tag{3}
```

For $`T\le\exp(L^5)`$ use trivial estimates. Otherwise keep only the primes $`p\le T^{1/L^3}`$ in the weights, omitting those dividing $`g`$ in the second case. Each product then has factors $`1-\lambda 1_{E_p}`$ with $`\lambda=1-\rho^s`$ or $`1-\rho`$ respectively. Over residues modulo $`p`$ the bad fraction $`\beta_p`$ for $`E_p`$ is $`1/p`$ in the first case and $`s/p-(s-1)/p^2`$ in the second. The latter counts the union of $`s`$ distinct lines through zero.

Expand the product up to the least even order at least $`100L`$ to bound it above, by inclusion-exclusion or by retaining each bad event independently with probability $`\lambda`$. Average over the full box, including zeroes. For a tuple with product $`d`$ the probability of joint occurrence is $`\prod_{p\mid d}\beta_p+O(d/T)`$ by the Chinese remainder theorem and uniformity to this accuracy in the box. Both $`d`$ and the number of terms are at most $`T^{O(1/L^2)}`$. Replacing the truncated main expression by the full independent product costs at most

```math
\sum_{j\ge100L}\frac{(4L)^j}{j!}\le e^{-100L}
```

for large $`N`$, by the prime reciprocal sum. The discarded primes dividing $`g`$ have reciprocal sum $`O(\log L)`$ uniformly, by splitting at $`(\log N)^2`$. Therefore the products have the upper bounds in (3) after dividing by the box sizes, with the cutoff costing another factor polynomial in $`L`$. This proves (3).

## 2. Common factors of all sizes

Write $`v=M+x,v'=M+y,w=M+z`$. Since $`M>3BNK`$ eventually, the equation forces $`h=k-k'`$ and $`k(x-z)=k'(y-z)`$. Let $`g=\gcd(k,k')`$, $`k=ga,k'=gb`$, and $`t=\max(|a|,|b|)`$. Now $`a,b,a-b`$ are all nonzero and

```math
x=z+b d,\qquad y=z+a d
```

for an integer $`d\ne0`$. There are at most $`2K^2/t`$ choices of $`z,d`$. Each of these triples of distinct offsets belongs to the list with probability at most $`(N/K)^3`$.

The surviving condition (2) in $`s`$ positions allows the upper weight

```math
\rho^{-s(L+u_N\sqrt L)}\,
\rho^{s\omega(g)}\,\rho^{\omega_g(D_s(a,b))}.
```

In fact the sum of the distinct-prime counts in those positions is at least $`s\omega(g)+\omega_g(D_s(a,b))`$. We can now drop coprimality and the restriction on $`|h|`$.

For clarity, on dyadic ranges $`G\le g<2G`$, $`T\le t<2T`$ with $`GT\le BN`$, the sum of the last two factors divided by $`t`$ is at most

```math
L^{O(1)}GT(\log(2G))^{\rho^s-1}
(\log(2T))^{s(\rho-1)}
```

by (3). Both logarithmic exponents exceed $`-1`$, since $`\rho_s>1-1/s`$ for $`s=2,3`$. At fixed $`GT=2^j`$ summing over the two dyadic indices gives a bound

```math
L^{O(1)}2^j(1+j)^{\rho^s+s(\rho-1)}
```

by splitting the convolution at $`j/2`$. Summing geometrically up to $`BN`$ includes even those common factors for which $`a,b`$ remain bounded.

Consequently the expected number of surviving relations is at most

```math
O_B(N^3)\exp\big(
\tau_s L-s u_N\sqrt L\log\rho-\log\ell+O(\log L)
\big).
```

Under the second hypothesis of Theorem 2, choose $`u_N\to\infty`$ sufficiently slowly to make this $`o(N^3)`$. Markov's inequality and the cap on the deleted harmonics prove the desired upper bound.
