# Prescribing a second prime

[Main results and proof index](README.md)

We finish [Theorem 2](README.md#3-a-consequence-for-high-row-multiplicities). Use an extremal family. We will transfer large multiplicities into a particular pattern of prime factors.

## 1. One projection

Pair the completions in a row $`x,y,c`$ as in (15) of [Minimal §1](minimal.md#1-a-divisor-fixed-by-a-row). We can force the coefficient of $`x`$ in the resulting family to have a prime factor of exponent $`r`$.

For this use [the auxiliary prime argument](../raw-relations/forced.md#1-pairing-with-an-auxiliary-prime) at any fixed $`0<l<r`$. Pair at each row with a common ratio $`a_i/b_i\bmod p`$ for $`p\in[N^l,2N^l]`$ prime not dividing $`b_1b_2 c`$. This produces a set of pairs with exponent $`2+h+r`$, since the congruence costs $`l`$ by Cauchy–Schwarz, the primes restore it and the nonzero determinant has subpower many prime factors. For $`l`$ tending to $`r`$ sufficiently slowly from below, the set of pairs still has this exponent. Thus we may use primes of limiting exponent exactly $`r`$.

By the [projection rule](minimal.md#2-the-multiplicity-after-division) we obtain another extremal family with a subpower loss at primitive normalization. The determinant coefficient $`a'`$ is divisible by $`p`$, which is retained since $`r>0`$. The other two coefficients retain every positive-exponent prime of their respective source coefficients $`b_2,b_1`$.

Since $`r\le h-A<1/4`$ and each coefficient requires a prime of exponent at least $`A>3/4`$ by the [smooth estimate](../raw-relations/README.md#1-statements), the forced prime is in the cofactor after removing the largest prime. Apply (A) in the resulting family. That cofactor has exponent at most $`r`$, so the forced prime carries the whole cofactor exponent. The largest prime then has exponent $`h-r`$.

## 2. All three coefficients

After the first projection rename the positions, making the coefficient with the forced prime the new $`b`$. Use §1 again. Both $`b_1`$ and $`b_2`$ have the forced-prime pattern and their two prime exponents are retained. A fresh prime of exponent $`r`$ is forced in the first coefficient as well, giving the desired family.

Take (A) simultaneously in every position by successive full restrictions. At each $`x,y,P_c`$ there are at most $`N^{r+o(1)}`$ records, giving the claimed lower bound for the number of these settings, even on any further full restriction. The reverse bound follows from $`[P_c]=h-r`$.

Finally assign the large primes to the labels they multiply by using

```math
b_L=P_b,\qquad c_R=P_c,\qquad b_R=c_L=1.
```

The unassigned factors are $`s_b,s_c`$ of combined exponent $`2r<1/2<\mu-2`$. By Theorem 1, $`s_c`$ is a product of factors specified by $`x,y,P_b`$ and $`x,z,P_c`$ respectively. The second largest prime of $`|c|`$ must divide one of those factors. List the divisors and take one case on a full restriction. This is (B). The exclusion at $`x,z,P_b`$ follows from the exclusion at $`x,z,b`$ in [Minimal §2](minimal.md#2-the-multiplicity-after-division).
