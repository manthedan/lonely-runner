# Conditional deviations on prime dilates

[Main results and proof index](README.md)

Take the sparse list $`W`$ and observations $`Z`$ of [the theorem](README.md). For a prime $`p`$ let

```math
D_p=\frac1N\sum_{v\in C_0}\frac1v
\sum_{n\bmod v}\big(R_v(n)-R_v(pn)\big)\ge0.
```

Pass to limits $`D_p^*`$ for each fixed prime. Use the [prime dilation argument](../dilation-mean/mean.md#2-a-sparse-average-at-fixed-prime-dilations), with the following choice and refinement.

## 1. Removing a set of primes of finite reciprocal sum

For any finite prime set with reciprocal sum $`H`$ and any fixed $`C_1`$ with $`|C_0|\le C_1 N`$ one has

```math
\sum_p D_p^*/p\le C_1\sqrt H.
```

Indeed the weighted sum for a single label $`v`$ is

```math
\mathbb E_{n\bmod v}R_v(n)
\sum_{p\mid v}(1/p-1_{p\mid n}),
```

where the prime sum uses the given set. This is at most $`\sqrt H`$ by Cauchy–Schwarz and independent divisibility tests. Sum in $`v`$ and pass to limits. Thus for every fixed $`\delta>0`$ the primes with $`D_p^*>\delta`$ have reciprocal sum at most $`C_1^2\delta^{-2}`$. We may omit them and all $`p<C_1/\delta`$ from our progression, still leaving divergent reciprocal sum.

One also has the square bound

```math
\sum_p\frac{(D_p^*)^2}{p-1}\le C_1^2/4.
```

At each $`v`$ use the orthonormal functions $`(1-p1_{p\mid n})/\sqrt{p-1}`$ for $`p\mid v`$. The coefficients of the centered winner mask are the corresponding mean losses divided by $`\sqrt{p-1}`$. Bessel's inequality and the variance bound $`1/4`$, followed by Cauchy–Schwarz in $`v`$, give the result.

## 2. Batches of dilates

For any $`k`$ distinct remaining primes, let $`X_p=X_{U_p}(pt)`$ be the count in $`pW`$ elected in the dilated list $`pC_0`$, retaining only a prescribed sublist $`pU_p`$ with the corresponding intervals $`I_v`$. Thus the masks are $`R_v(n)`$ at $`p v`$. Each $`U_p`$ can be chosen separately, and the underlying list used for the election is always $`pC_0`$. Denote by $`m_p`$ the limiting mean of $`X_p`$. For arbitrary coefficients $`c_p`$ of modulus at most one measurable in $`Z`$, in the joint limit we have

```math
\mathbb E\left[\left|\sum_p c_p(X_p-m_p)\right|
  \,\middle|\,Z\right]
  \ll_K \sqrt k+k^2\delta. \tag{5}
```

This holds also for batches of size at most $`k`$.

Here are details. For distinct $`p,q`$, the expected number of simultaneous winning hits from $`pC_0,qC_0`$ at a common center in the $`t`$ variable in the full window $`[-K,K]`$ has upper limit at most

```math
2K(D_p^*+D_q^*+C_1/p).
```

Indeed $`n/(p v)=l/(q w)`$ modulo one implies $`q n/v=p l/w`$ modulo one. If $`v>w`$, then $`R_v(q n)=0`$, so the first hit uses a numerator charged to $`D_q`$. It can have at most one such partner in the other copy by the internal election. The reverse order charges $`D_p`$. When $`v=w`$, necessarily $`p\mid n`$, of cost at most $`2K C_1/p`$ after summing over labels since $`n`$ ranges modulo $`pv`$.

Elect a single winner in the union of all the $`pC_0`$, assigning a repeated speed to its first copy. Write $`B_p`$ for the resulting count assigned to $`p`$, retaining the restrictions used in $`X_p`$. Then $`B_p\le X_p`$. Every lost hit has a rival in another copy in the full window because the winning speed at the same center is no larger. The total limiting mean loss is $`O_K(k^2\delta)`$ by the preceding bound summed over pairs. The tested union $`\bigcup_p pW`$ inside this containing election satisfies the sparse hypotheses, with fixed size factor at most $`k`$. Its additive energy is at most $`k^4 E_+(W)`$ by the Fourier $`L^4`$ triangle inequality, and pair heights change by fixed factors at most, for each fixed batch.

By the [conditional first and second moments](residues.md), each $`X_p`$ and $`B_p`$ has its own limiting mean and variance conditionally on $`Z`$. Thus the conditional total mean loss is the same $`O_K(k^2\delta)`$ almost surely. Distinct $`B_p`$ have zero conditional covariance since they use disjoint parts of one elected list. Conditional Cauchy–Schwarz gives $`O_K(\sqrt k)`$ for the sum with the $`B_p`$ centered at their individual means. Restoring the original counts and means proves (5). The conditional assertion follows for all deterministic coefficient tuples simultaneously by continuity, or directly by conditioning with the $`c_p`$ fixed.
