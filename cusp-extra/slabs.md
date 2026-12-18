# A family of thin-box criteria for sparse pairs

[Main results and proof index](README.md)

Use the hypotheses and notation of [the tail criterion](../cusp-pairs/README.md), except for (T). At any single observed linear factor $`L`$ of horizontal dimension $`d\ge2`$, ignoring offsets and congruence levels, set

```math
E_{r,R}(L)=\{\text{some nonzero } (x,z)\in L
\text{ has } |x|\le r,\ |z|\le R\},
  \qquad 0<r\le R\le1.
```

The probability of this event is $`O_d(r^d R)`$ by Siegel. Write

```math
B_L(r,R)=\mathbb E[A^2 1_{E_{r,R}(L)}].
```

**Proposition.** The conditional pair conclusions in the tail criterion hold if at each linear factor one has

```math
\liminf_{r\downarrow0}\inf_{r\le R\le1}
  \frac{B_L(r,R)}{r^d(1+\log(R/r))}=0. \tag{1}
```

The sequences at different factors may differ. Consequently a failure implies that at one factor, simultaneously for all sufficiently small $`r`$ and all $`r\le R\le1`$,

```math
B_L(r,R)\gg r^d(1+\log(R/r)). \tag{2}
```

For $`R=1`$ this forces a logarithmically diverging second moment conditional on the thin horizontal window. For $`R=r`$ the original local condition is recovered. The logarithm in (2) comes from the cancellation of a signed count on every real slope separately.

## 1. Two bounds at a primitive point

Keep the construction of [the single-factor witness](../cusp-pairs/witness.md), with $`k=0`$, $`D=d+1`$, and its [conditional second-moment identity](../cusp-pairs/finish.md#1-conditional-laws-of-the-pairs). Write $`h[f,g]`$ for the integrable even density counting both signs in the primitive sum $`S`$. The error tests are even continuous functions supported in $`(-1,1)`$, also allowing $`\psi=1_{[-1,1]}`$. Thus $`A=A(\psi)`$. Put $`h_*=h[\psi,\psi]\ge0`$. We have $`|h[f,g]|\le\|f\|_\infty\|g\|_\infty h_*`$.

First,

```math
\int_{|x|\le r,\ |z|\le R}h_*(x,z)\,dx\,dz
  \ll B_L(r,R)+r^dR. \tag{3}
```

Indeed on this event $`\mathbb E[A^2\mid L]`$ equals $`S(h_*)`$ plus a constant, and off this event the restricted primitive sum vanishes. Use Siegel for this restricted sum.

Second, almost everywhere in $`y=(x,z)`$ the matrix with entries

```math
\mathbb E[A(f)A(g)]+2 h[f,g] (y) \tag{4}
```

is positive semidefinite on each fixed finite list of tests. To see this, condition the Haar lattice on a primitive point at $`y`$ in the sense of the primitive incidence measure. In $`S(h)`$ the points $`\pm y`$ contribute $`2h(y)`$. All other primitive points have conditional mean giving $`\mathbb E S(h)`$ by the independent second intensity in dimension $`D\ge3`$. This follows by integrating against bounded compactly supported tests of $`y`$ and applying the independent primitive pair formula, first to nonnegative functions and then by integrability. The conditional moment identity gives exactly (4). In particular $`h[f,f]\ge-C_f`$ pointwise almost everywhere.

## 2. Resolving the vertical slopes

Fix an even $`f`$ with $`\int f=0`$, and put $`h=h[f,f]`$. We claim that almost everywhere in $`x`$,

```math
\int_0^R\left|\int_{-u}^u h(x,z)\,dz\right|\frac{du}{u}
  \ll_f \int_{-R}^R h_*(x,z)\,dz. \tag{5}
```

Disintegrate the witness as in [the integrated weight calculation](../cusp-pairs/witness.md#4-integrated-weights) over $`x`$ and its velocity mark. The error pair is denoted by $`s=(s_1,s_2)`$. The direction $`v=(\xi_1,\xi_2)`$ is nonzero on almost every fiber. With $`e=v/|v|`$, use the coordinates

```math
a=e\cdot s,\qquad b=e^\perp\cdot s,\qquad
z'=z-\lambda a,
```

where $`\lambda`$ is the velocity of the structural point divided by $`|v|`$. The fiber is invariant under translations in $`a`$ and homogeneous of degree two under common positive dilations. Thus it is Lebesgue in $`a`$ times a measure in $`(b,z')`$ homogeneous of degree one. The latter measure has finite mass in every bounded $`b`$-range even with $`z'`$ unrestricted. In particular $`b=0`$ has no mass by homogeneity.

Change from $`(b,z')`$ to $`(b,c=z'/b)`$. On either sign of $`b`$ the resulting measure is Lebesgue measure in $`b`$ times a finite measure in $`c`$. Indeed for each Borel set of slopes the mass for $`0<\pm b\le t`$ is exactly $`t`$ times that at $`t=1`$. Thus the fibers are positive mixtures of measures of the form

```math
1_{\{\pm e^\perp\cdot s>0\}}\,ds,\qquad z=\ell\cdot s,\qquad
\ell=\lambda e+c e^\perp. \tag{6}
```

In a component (6), the test $`f(s_1)f(s_2)`$ has zero total integral by joint inversion and the zero integral of $`f`$. Its integral over $`|z|\le u`$ therefore vanishes for $`u\ge2|\ell|`$. For $`\ell\ne0`$ it is at most $`C_f u/|\ell|`$ in absolute value by the strip area in $`[-1,1]^2`$. Integrating these bounds against $`du/u`$ over $`(0,R]`$ costs at most $`C'_f\min(1,R/|\ell|)`$. This is bounded by a constant times the mass of $`|z|\le R`$ with test $`\psi(s_1)\psi(s_2)`$, by restricting to the unit disk and taking half the symmetric strip. When $`\ell=0`$ the signed integral is always zero. Integration over the mixture proves (5), with the same normalization on the two sides from the witness densities.

## 3. The logarithmic bound

By the lower bound in (4), for every $`u\ge r`$,

```math
\int_{-r}^r |h(x,z)|\,dz
  \le \left|\int_{-u}^u h(x,z)\,dz\right|+4C_f u.
```

Integrate from $`r`$ to $`R`$ with $`du/u`$, and also use the bound by $`h_*`$ once with no logarithmic integration. By (3) and (5),

```math
(1+\log(R/r))\int_{|x|\le r,\ |z|\le r}|h(x,z)|\,dx\,dz
  \ll_f B_L(r,R)+r^d R. \tag{7}
```

Choose a sequence from (1). The ratio $`R/(1+\log(R/r))`$ tends uniformly to zero as $`r\downarrow0`$ for $`r\le R\le1`$, by monotonicity in $`R`$. The integral in (7) is therefore $`o(r^d)`$. This is the origin condition in [the linear positivity test](../cusp-pairs/cusp.md#1-two-transforms) with $`T_0=1/r`$. That test applies since $`S(h)`$ is bounded below, and $`\int h=0`$ by cancellation in (6). Integrating its nonnegative line sum in the transverse variable gives zero, so the sum vanishes. The contraction and Fourier argument at the end of that chapter now give $`h[f,f]=0`$.

## 4. Mixed tests

The last conclusion holds for every zero-integral $`f`$. We still need $`h[f,g]=0`$ for an arbitrary $`g`$ with this same $`f`$. In particular we cannot assume (7) for $`g`$ of nonzero integral.

Write $`T_0=1/r`$ along the chosen sequence. By (3),

```math
\int_{|y|\le r} h_*(y)\,dy
  \ll r^d(1+\log(1/r)).
```

The matrix (4), now using $`h[f,f]=0`$, implies
$`|h[f,g]|\ll_{f,g} 1+\sqrt{h_*}`$.
Consequently the integral of $`|h[f,g]|`$ on this ball is
$`O_{f,g}(r^{d+1/2}\sqrt{1+\log(1/r)})=o(r^d)`$.

Use the random lattices in [the proof of the linear positivity test](../cusp-pairs/cusp.md#2-linear-setting), with $`T_0\le T\le2T_0`$. The argument there for the mixed sum $`S(h[f,g])/T`$ gives convergence in probability to twice its weighted line sum. The origin contribution vanishes by the preceding estimate, and the other contributions have the same $`L^1`$ approximation proof as before. For $`S(h[g,g])/T^2`$ the limit in probability is zero. Indeed the terms other than the origin pair divided by $`T`$ already have tight laws by that same proof. The absolute origin contribution after division by $`T^2`$ has mean at most

```math
C_g T_0^{D-2}\int_{|y|\le r} h_*(y)\,dy
  \ll_g r(1+\log(1/r))\to0
```

by averaging in direction and $`T`$.

The conditional second moment of $`A(f)`$ is constant since $`h[f,f]=0`$. Conditional Cauchy–Schwarz therefore makes the conditional mixed moment divided by $`T`$ tend to zero in probability on these lattices. Their laws are absolutely continuous relative to Haar at each finite $`T_0`$. The mixed line sum is thus zero, and the same contraction and Fourier argument gives $`h[f,g]=0`$.

We may now apply the homogeneity argument of [the final chapter](../cusp-pairs/finish.md#3-homogeneity-eliminates-all-masses) to prove that the whole linear witness measure is zero. The affine, product and level arguments there are unchanged. This proves (1) and its contrapositive (2).
