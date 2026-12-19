# Estimates of the conditional laws

[Main results and proof index](README.md)

Fix the rules of [the preceding construction](rules.md#2-retaining-the-detectable-points) and any slow observation. We prove each upper limit of [Theorem 1](README.md#3-the-finite-theorem) by passing to a further subsequence of any subsequence. Write $`R=S(U)`$ and use $`Z,K,a,\sigma`$ as in (10) and (12).

## 1. Testing conditional quantities

A positive part of a conditional difference can be read in expectation by multiplying the difference by a $`\mathcal B_N`$-measurable bit. An absolute value can similarly be read by a measurable sign. For a total variation distance of two conditional count laws use a $`\mathcal B_N`$-measurable set of integers $`J_N`$, taking all integers on which the first law assigns larger mass. Encode all bits, signs and indicators of individual integers needed in one estimate as a compact sequence $`\zeta_N`$. It is a measurable function of $`B_N`$. The chosen tests may vary with $`N`$.

Pass to a further subsequence as in [the limit with a slow environment](mixture.md#2-including-a-slow-environment), with joint convergence also for the scores and estimates by [the scoring argument](rules.md#3-scoring-the-original-winner). The test of membership of an integer $`n`$ in $`J_N`$ is continuous as a function of the encoded test and the discrete integer. Integrals against Poisson laws with parameter in $`[0,2C]`$ pass by the uniform tail bound, or by continuity in total variation in the parameter. For unbounded scores use uniform integrability. Thus we can pass these chosen tests jointly, using (10) for the conditional law of $`Z`$ given the limiting $`\zeta`$. We do not assume convergence of conditional expectations with changing conditioning fields.

## 2. The inequalities

For the first bound of (3) let $`b`$ be the resulting limiting bit. By (11) and (12),

```math
\mathbb E[b(\mathbf1_{\{K=0\}}-e^m\mathbf1_{\{Z=0\}})]
  \le\mathbb E(R-K)_+\le\delta.
```

For the second bound, writing $`J`$ for the resulting test subset, the limiting expression is at most

```math
\begin{aligned}
  &\mathbb E[b(\mathbf1_{\{Z\in J\}}-
    \operatorname{Pois}(m)(J)-2K)]\\
  &\qquad\le 2\mathbb E[b(R-K)]
    \le2\delta.
\end{aligned}
```

Indeed both $`J`$ and $`b`$ are determined by $`\zeta`$. This proves (3).

For the first line of (4) let $`b`$ now be the sign. Use the second line of (10) to obtain

```math
\mathbb E[b(K-a)]
  \le \mathbb E|K-R|+\mathbb E|\sigma-a|
  \le 2\delta+Lr(M).
```

For the other line of (4), in the limiting test by $`J`$, replace the conditional law of $`Z`$ by the right side of (10). Compare the resulting shifted Poisson law with shift $`R`$ and mean $`m-\sigma`$ to the shifted Poisson law with shift $`K`$ and mean $`m-a`$. Their probabilities on $`J`$ differ by at most

```math
\mathbf1_{\{R\ne K\}}+|\sigma-a|.
```

Indeed for equal shifts couple the Poisson counts by adding an independent increment to the smaller mean. Taking expectation costs at most $`2\delta+Lr(M)`$ by (12). Since $`\delta=\epsilon/10`$, this proves all the assertions.
