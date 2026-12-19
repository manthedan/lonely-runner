# Independence by prime-time contraction

[Main results and proof index](README.md)

Write $`f=dK/dR`$ from the [absolute continuity proof](absolute.md). We aim to show that $`f=1`$ almost everywhere. One distinction from [contraction in real time](../poisson-separation/independence.md#1-shift-invariance) is the change of real interval by $`q`$. We take primes with this change arbitrarily small now that we have absolute continuity.

## 1. A family of nearly equal real windows

Fix $`0<\delta<1/2`$. Use only the primes $`\ell\le e^L`$ of [the division argument](marks.md) with $`1-\delta\le q_\ell<1`$. Write $`T_\delta=\sum_\ell1/\ell`$ on this subfamily. We have $`T_\delta\to\infty`$ for fixed $`\delta`$, by the prime number theorem on the intervals $`[(1-\delta)p^k,p^k)`$, which each contribute $`\gg_\delta1/k`$ for large $`k`$.

The estimate (6) and the product form of the red mark intensity imply that for $`|b|\le1`$,

```math
\left|\sum_\ell\int_{qU}b\,dR - T_\delta\int b\,dR\right|
  \le \delta T_\delta\,\tau(U)+O_U(\sqrt{T_\delta}). \tag{14}
```

Indeed the ordinary comparison replaces the indicator of $`qU`$ by $`\mathbf1_{qI}(s)/\ell`$, and the lost real interval has relative measure $`1-q\le\delta`$. The estimate is uniform in the bounded test, which may depend on the ordinary observation. Also

```math
(1-\delta)T_\delta\le \sum_\ell\gamma_\ell\le T_\delta.
```

## 2. Shift invariance of the density

On $`qU`$ use the map $`T_q(z,\xi)=(z/q,\Psi_q\xi)`$. By (9) for $`K,R`$,

```math
\int_{qU}(f-f\circ T_q)b\circ T_q\,dR=0
```

for bounded $`b`$. Fix $`M>0`$, put $`g=f\wedge M`$, and apply

```math
e^{-x}-e^{-y}+e^{-y}(x-y)
  \ge\tfrac12 e^{-M}|(x\wedge M)-(y\wedge M)|^2
```

at $`x=f`$, $`y=f\circ T_q`$ on $`qU`$. This follows by integrating the second derivative on the portion below $`M`$. The linear term integrates to zero. Use (14) for $`e^{-f}`$ and (9) for its composition to obtain

```math
\limsup_{L\to\infty}\frac1{T_\delta}
\sum_\ell\int_{qU}|g-g\circ T_q|^2\,dR
  \ll_{U,M}\delta. \tag{15}
```

For each $`h\in\mathbb Q_p`$ write $`g_h(z,\xi)=g(z,\theta_h\xi)`$. The measure $`R`$ is invariant under these shifts. Also $`g_h\to g`$ in mean square as $`h\to0`$. For example the finite tests in [the rare event argument](absolute.md#1-a-finite-test-and-its-rounding) are unchanged by all sufficiently small shifts and generate the observation field. Since $`h/q`$ tends to zero in $`\mathbb Q_p`$ as $`\ell\to\infty`$, we have for fixed $`h`$

```math
\int_{qU}|g\circ T_q-(g\circ T_q)_h|^2\,dR
  =\gamma_\ell\int |g-g_{h/q}|^2\,dR=o(1/\ell).
```

Use (15) and its translate with the triangle inequality. Apply (14) once more to the bounded function $`|g-g_h|^2`$, rescaled if needed. This gives

```math
\int|g-g_h|^2\,dR\ll_{U,M}\delta.
```

Let $`\delta`$ decrease to zero. Increasing $`M`$ shows $`f=f_h`$ almost surely for each fixed $`h`$.

## 3. The ordinary intensity and removal of colors

By stationarity the time-resolved measure of recentered red candidates in the gate is $`dt\,K(dz,d\xi)`$. Indeed on any fixed test of the recentered mark and observation it is translation invariant in $`t`$ and its mass on $`D`$ fixes the factor. Undoing the recentering and using shift invariance of $`f`$ with Fubini shows

```math
\mathbb E[Z_r(dt,dz)\mid\xi]
  =dt\,\tau(dz) f(z,\xi)\qquad (z\in U).
```

For any mark cell $`E\subseteq U`$, the red count in $`p^{-n}D`$ with mark in $`E`$ divided by $`p^n`$ tends in mean square to $`\tau(E)`$ by the Poisson law. Its conditional expectation is $`\int_E f(z,\xi)\,d\tau(z)`$ independently of $`n`$. Thus this equals $`\tau(E)`$ almost surely. Use a countable generating algebra to obtain $`f=1`$ almost surely.

Exhausting all the gates gives

```math
\mathbb E[Z_r(dt,dz)\mid Y_1,\ldots,Y_b,F,J,Z_g]
  =dt\,\tau(dz).
```

Write $`\eta`$ for the full intensity of $`Z`$ and $`X=(Y_1,\ldots,Y_b,F,J)`$. For points $`w=(t,z)`$ apply this identity to bounded tests $`H(w,X,Z_g)`$ supported on a finite-$`\eta`$ set for $`w`$ and using $`Z_g`$ in a finite-$`\eta`$ window. Average over the colors and divide by $`\alpha`$. Given that the point $`w`$ is red, the remaining green process is an independent thinning of $`Z-\delta_w`$. On the intensity side $`dt\,\tau(dz)=\alpha\,d\eta(w)`$. Letting $`\alpha\downarrow0`$ by dominated convergence proves

```math
\mathbb E\sum_{w\in Z}H(w,X,Z-\delta_w)
  =\int\mathbb E H(w,X,Z)\,d\eta(w).
```

For disjoint sets $`E_1,\ldots,E_d`$ of finite measure, the conditional count probabilities given $`X`$ therefore satisfy $`(k_i+1)P_{\mathbf k+\mathbf e_i}=\eta(E_i)P_{\mathbf k}`$. Indeed take $`w\in E_i`$ and prescribe the other counts in the test, multiplying by arbitrary bounded functions of $`X`$. Normalization gives the original independent Poisson counts, proving [Theorem 2](README.md#2-a-process-with-prime-time).
