# Removing the condition on the second sparse list

[Main results and proof index](README.md)

Suppose (2) of [the theorem](README.md#1-theorem) holds. Take the primes $`\mathcal E`$ from [the high-label proposition](high.md#1-statement-and-notation). They have divergent reciprocal sum by (2). For the second list record the profiles $`a=(1_{\{p\mid w\}})_{p\in\mathcal E}`$, with mass $`1/N`$ per label. Write $`\nu`$ for their limiting measure on the compact product. For $`B`$ along the given sequence tending to infinity put

```math
b_B(a)=\frac1{\log\log B}
\sum_{p\le B,\ p\in\mathcal E}\frac{a_p}p.
```

These functions are uniformly bounded. Take a subsequence along which $`b_B`$ tends weakly in $`L^2(\nu)`$ to a nonnegative $`b`$.

## 1. Where the discrepancy may occur

Restrict the second list to any profile cylinder, retaining its original election. Write $`\Delta`$ for the discrepancy in (3) after that restriction. The absolute discrepancy is bounded by a constant times the label mass of the cylinder, by the unmarked conditional pair mean against the ordinary full marker count. It is additive on these cylinders. Consequently it is the integral of a bounded function $`K`$ of the profile against $`\nu`$, by extending the functional from cylinder functions in $`L^1(\nu)`$.

By [the proposition](high.md#1-statement-and-notation) the restriction of the second list further to multiples of $`p`$ gives discrepancy tending to zero as $`p\to\infty`$ on $`\mathcal E`$. Thus for every profile cylinder $`A`$,

```math
\int_A K b\,d\nu
  =\lim_B\int_A K b_B\,d\nu=0.
```

Indeed the latter integral is the weighted sum of the further restricted discrepancies. It follows that $`K=0`$ almost everywhere off $`A_0=\{b=0\}`$.

## 2. A single restriction in the sequence of lists

Approximate $`A_0`$ in $`\nu`$ measure by cylinders $`A_j`$ with error tending to zero. Restrict $`V`$ at finite size to $`A_{j(N)}`$ with $`j(N)`$ tending to infinity sufficiently slowly and keep its original masks. By diagonal extraction the profile measure of the new list tends to $`\nu`$ restricted to $`A_0`$, using convergence on every fixed cylinder. In particular the limiting masses $`\mu_p`$ of the new list satisfy

```math
\frac1{\log\log B}\sum_{p\le B,\ p\in\mathcal E}\frac{\mu_p}p
  =\int_{A_0} b_B\,d\nu\longrightarrow0
```

on the chosen subsequence. The remaining primes are covered by (2) and the finitely many divisors of $`m`$. Thus (4) holds for the new list. The [spectral comparison](comparison.md#4-off-the-diagonal) gives zero discrepancy there.

This discrepancy equals the integral of $`K`$ on $`A_0`$. To see it, include joint limits with the slowly varying restriction and all fixed cylinders. For each $`j`$ the symmetric difference with the fixed restriction $`A_j`$ has limiting label mass $`\nu(A_0\mathbin{\triangle}A_j)`$, by the same diagonal convergence. Since the election is unchanged, the discrepancy difference is at most a constant times that mass by the conditional pair bound. Sending $`j\to\infty`$ proves the equality. As $`K`$ vanishes off $`A_0`$, the original discrepancy is zero as well.
