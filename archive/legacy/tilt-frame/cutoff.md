# Real-frequency cutoffs in a critical prime product

[Main results and proof index](README.md)

Let $`P`$ be any set of primes with summable reciprocal complement, $`G`$ its positive rational group and $`\theta=(\theta_p)_{p\in P}\in\widehat G`$ written in unit complex coordinates. For $`B\ge2`$ put

```math
H=H_B=\sum_{\substack{p\le B\\p\in P}}\frac1p,\qquad
\lambda=\frac c{\sqrt H},\qquad
A_B(\theta,t)=
  \prod_{\substack{p\le B\\p\in P}}
  \frac{1+\lambda\theta_p p^{-1/2-it}}{1+\lambda/p}.
```

The parameter $`c>0`$ is fixed. Use sufficiently large $`B`$ throughout.

## 1. An estimate on Haar measure

Let $`B_j`$ be least with $`H_{B_j}\ge 2^j`$. On Haar measure,

```math
M_B=\sup_{t\in\mathbb R}\frac{|A_B(\theta,t)|}{1+|t|}
```

has bounded moments of every fixed positive order, and

```math
\limsup_{j\to\infty} M_{B_j}\le1
  \quad\text{almost surely}. \tag{1}
```

Also $`\sup_{|t|\le R}|A_{B_j}(\theta,t)|`$ has upper limit at most one almost surely for every fixed $`R`$.

To see this put

```math
S_B(t)=2\operatorname{Re}
\sum_{p\le B,\ p\in P}\theta_p p^{-1/2-it}.
```

By independence of the uniform phases and the [critical maximum calculation](../dilation-groups/spectral.md#2-recovering-the-real-frequency), on every interval $`I`$ of length one

```math
\mathbb E\sup_{t\in I} e^{S_B(t)} \ll e^{2H}.
```

Indeed $`\mathbb E e^{S_B(t)}\ll e^H`$ by Taylor expansion. Under exponential tilting the derivative has mean and standard deviation $`O(\log B)`$ by the prime harmonic estimates there. Integrate the derivative of the exponential and use $`\log B\ll e^H`$.

Uniformly in $`t`$,

```math
\log |A_B|=
  \lambda(S_B(t)/2-H)
  -\frac{\lambda^2}2\operatorname{Re}
\sum_{p\le B,\ p\in P}\theta_p^2 p^{-1-2it}
  +O(\lambda^2).
```

The displayed quadratic term is bounded by $`c^2/2`$. On every compact interval it tends to zero almost surely along $`B_j`$. Indeed the sum and its derivative have bounded second moments, uniformly in $`t,B`$, since $`\sum_p(1+\log^2p)/p^2<\infty`$. The fundamental theorem of calculus and Cauchy–Schwarz give the same estimate for the supremum on any fixed compact interval. The first term has upper limit at most zero there by the exponential estimate and Borel–Cantelli.

For any fixed $`r\ge1`$ and all sufficiently large $`B`$, Jensen's inequality and $`r\lambda/2\le1`$ give

```math
\mathbb E\sup_{t\in I}|A_B(\theta,t)|^r\ll_r1
```

uniformly over the unit intervals. Taking $`r>1`$ and summing with the denominator in $`M_B`$ proves the moment assertion. For (1), an exceedance of one outside a large fixed interval in the quotient defining $`M_B`$ requires on some unit interval near an integer $`n`$ that

```math
\sup_{t\in I}(S_B(t)-2H)>\lambda^{-1}\log(1+|n|),
```

where the fixed interval is chosen large enough depending on $`c`$. The sum of the exponential tail bounds is finite over those integers and over $`j`$. This proves (1).

## 2. Applying the maximum estimate

Let $`\mathcal R`$ be a unitary representation of $`G`$, commuting with a strongly continuous real unitary group $`D_u`$. Use their joint spectral variables $`\theta,t`$ with $`D_u`$ acting by $`e^{itu}`$. Use $`A_B`$ also to denote the corresponding bounded operator at each fixed $`B`$. Suppose the spectral measure of $`h`$ for $`\mathcal R`$ has density in $`L^{1+\epsilon}(\widehat G)`$ for some $`\epsilon>0`$. For any smooth compactly supported $`w`$ on the real line set

```math
h_w=\int w(u)D_u h\,du.
```

Then

```math
\limsup_{j\to\infty}
\|A_{B_j}h_w\|\le\|h_w\| \tag{2}
```

and likewise for the adjoint. Indeed the joint spectral measure is weighted by the squared modulus of the Fourier transform of $`w`$ with positive sign. This decays faster than $`(1+|t|)^{-2}`$. By (1) and the compact supremum estimate the positive excess in the squared norm integrand tends to zero almost everywhere. It is bounded by a constant times $`M_{B_j}^2`$ and is uniformly integrable by Hölder and the moment bounds. This proves (2).

For example $`D_u`$ can be simultaneous normalized real dilation in a sparse error variable and translation in a logarithmic marker coordinate. Compact support in $`u`$ then preserves any physical sup norm bound on the original function. If additionally $`A_{B_j}^* h_w\rightharpoonup h_w`$ weakly, (2) gives strong convergence. Normality of the multipliers gives the same strong convergence for $`A_{B_j}h_w`$.
