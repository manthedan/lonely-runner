# A bound on the distribution of coefficient sizes

[Results](README.md) · [Returns](returns.md)

## 1. Two large factors

Use (3) and (4) from Theorem 2. For any fixed $`0<\delta<\epsilon/3`$, the weight of the records with

```math
f=ij,\qquad i,j\ge N^\delta \tag{5}
```

saves a fixed power of $`N`$. The power may depend on all fixed parameters.

We detail the reduction to [Two reciprocal factors](../reciprocal-factors/README.md#1-a-counting-theorem), since here $`(X,b)`$ may be large. Write $`e=(X,f)`$ and take $`0<\omega<\min(\delta,\rho)/2`$. The total weight with $`e>N^\omega`$ is at most $`N^{-\omega+o(1)}`$ by (4) and the divisor bound for $`X`$. For every remaining $`e`$ take all decompositions $`e=e_1e_2`$ with $`e_1\mid i,e_2\mid j`$. At least one exists by allocation of prime powers. Set $`i'=i/e_1,\ j'=j/e_2,\ q=X/e`$. Both new indices are units modulo $`q`$. Hence

```math
b\,\overline{i'j'}\equiv -e\bar Y (z/G)\pmod q. \tag{6}
```

The right side lies in one of $`N^{o(1)}`$ sets of size $`N^{1+o(1)}`$ or smaller and doubling constant at most $`N^{o(1)}`$. Indeed use [both facts about the label set](../reciprocal-factors/records.md#2-two-facts-about-the-set-of-labels). First $`u`$ is the reduced denominator of $`z/g`$, so there are only $`N^{o(1)}`$ choices of $`u`$ and thus of $`G`$. Then apply the image bound on $`G\mathbb Z`$ to the map in (6).

For fixed $`b`$ and dyadic bands $`I/2<i'\le I,\ J/2<j'\le J`$, use [the counting theorem with a scalar](../reciprocal-factors/README.md#3-deduction-of-theorem-1) on each set. Indeed $`q/(q,b)\ge N^{1+\rho-\omega}`$, $`q\le N^A`$ and the two band bounds are between $`N^{\delta-\omega}`$ and $`2N^B`$. This gives at most $`IJ N^{-\tau}`$ successful pairs for some fixed $`\tau>0`$. Each corresponding $`f`$ carries at most $`C_1/f\le 4C_1/(eIJ)`$ weight by (4), counting even repeated records. All choices of $`b,e,e_1,e_2`$, sets and dyadic bands cost only subpower factors. This proves the saving.

## 2. The remaining primes

If $`f\ge N^\epsilon`$ fails (5), it has a prime factor $`p`$ with $`f/p<N^\delta`$. Indeed if any prime factor reaches $`N^\delta`$ it works, and otherwise the first partial product of prime factors reaching $`N^\delta`$ is less than $`N^{2\delta}`$, leaving another factor above $`N^\delta`$.

Let $`\varphi`$ be continuous and nonnegative on $`[\epsilon,B]`$. Define $`\varphi_\delta(t)`$ on $`[\epsilon-\delta,B]`$ as the largest value of $`\varphi`$ within distance $`\delta`$ of $`t`$ in its domain. By (4) on primes and §1,

```math
\sum w\varphi(\log_N f)
  \le o_\delta(1)+ C_1\sum_{N^{\epsilon-\delta}\le p\le N^B}
  \frac{\varphi_\delta(\log_N p)}p.
```

For fixed $`\delta`$ the prime sum tends to the integral of $`\varphi_\delta(t)\,dt/t`$ over its domain by Mertens' theorem and approximation by step functions. Let $`\delta`$ decrease to zero to obtain Theorem 2. In particular there are no atoms in any limiting distribution in the stated positive range.
