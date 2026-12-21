# Overlapping intervals at reduced fractions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

An arbitrary number of intervals may use each reduced fraction, at radii extending across arbitrarily many scales. A bound on the total weight at each denominator in each factor-two range of radii gives a cubic tail up to an arbitrarily small exponent loss, plus an exponential term. The latter is necessary when the total mass is very small.

## 1. Results

Use finitely many positive denominators $`q_i`$, weights $`a_i\ge0`$ and radii $`r_i>0`$. Put

```math
w=\sup_{q,s>0}\sum_{i:q_i=q,\ s\le r_i<2s}a_i,\qquad
M=2\sum_i a_i\varphi(q_i)r_i.
```

Assume $`0<w<\infty`$. A row of denominator $`q_i`$ uses a measurable function $`f_i`$ with $`|f_i|\le1`$ supported in $`[-1,1]`$. At uniform time $`t\in[0,1)`$ use

```math
Y(t)=\sum_i a_i
\sum_{\substack{b\in\mathbb Z\\(b,q_i)=1}}
f_i\left(\frac{t-b/q_i}{r_i}\right).
```

The sum includes all real translates. For the tail bound one may even choose different functions at different numerators.

**Theorem 1.** For each $`\epsilon>0`$ and $`K\ge64\max(w,M)`$,

```math
\Pr(|Y|\ge K)
  \ll_\epsilon \frac Mw 2^{-K/w}
  +\left(1+\log^+\frac wM\right)
  \left(\frac Mw\right)^2
  \left(\frac wK\right)^{3-\epsilon}. \tag{1}
```

**Corollary 2.** If each $`f_i`$ is the indicator of an interval, the same at every numerator of that row, then for $`2\le p<3`$ and $`\epsilon>0`$,

```math
\mathbb E|Y-\mathbb EY|^p
  \ll_{p,\epsilon} w^{p-1}M(1+M/w)^{p-2+\epsilon}. \tag{2}
```

In particular for bounded $`M`$ and $`w\to0`$ we have convergence to the mean in every such $`L^p`$. The same holds for uniformly bounded variation in each row, with the constant depending also on the variation bound. The exponent restriction is necessary for a bound uniform over systems, even with one centered interval per denominator.

## 2. Proofs and checks

* [A mixed pair bound](pairs.md) treats two systems of different masses and retains weights on the prime factors of their displacements.
* [The level decomposition](levels.md) separates the contribution of a single fraction at many scales from that of many distinct fractions. It derives (1) from [Weighted Rows](../weighted-rows/README.md) and gives examples requiring both terms in the estimate.
* [Centered moments](moments.md) combines (1) with [the variance theorem](../projection-cuts/scales.md). The conclusion for intervals applies directly to projected hits before rounding their lengths. It also gives a [power saving for an untruncated mixed third moment](moments.md#4-a-product-with-no-truncation) when the projected weights are polynomially small.
* [Three sparse lists](example.md) show that mere convergence of the projected weights to zero allows even a divergent mixed third moment, at distinct centers with large pair heights.
* [Checks](checks.md) tests finite versions of the decomposition.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
