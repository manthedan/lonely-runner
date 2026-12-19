# Retaining the required harmonics

[Statement](README.md) · [Dilations](divisors.md) · [Labels](labels.md)

## 1. Spectrum

Keep the choices of [Labels](labels.md). Let $`\mathcal A`$ be all the suitable dilations of [the divisor estimate](divisors.md) for $`h`$ in $`[T,2T)`$ with

```math
T=\lfloor N/(100D)\rfloor.
```

Thus $`T\ge h^{11}`$ for large $`N`$, and $`|\mathcal A|\ge T(\log h)^{-C}`$ for an absolute $`C`$.

Use the nonnegative polynomial

```math
F(t)=\frac1{m^2}\left|\sum_{i,j=0}^{m-1}
\exp(2\pi i Q(Mi+Aj)t)\right|^2,
  \qquad F(0)=m^2,\qquad \int F=1.
```

Indeed the projection is injective on the box. Every nonconstant term arises from a difference $`\pm r\alpha`$ for a primitive direction $`\alpha`$ and $`1\le r\le R_\alpha=\lfloor(m-1)/J_\alpha\rfloor`$. Its frequency is $`\pm Q r w_\alpha`$, with coefficient between zero and one.

Given a sublist $`W`$ with at most $`s`$ deletions, call a direction removed if it had no label or if any of its labels was deleted. Average $`F(at)`$ over $`a\in\mathcal A`$ and let $`E`$ be the part of the average from removed directions. Put

```math
P(t)=\frac1{|\mathcal A|}\sum_{a\in\mathcal A}F(at)-E(t).
```

For $`u_\alpha\ge1`$ on a direction still used, the positive frequency $`a Q r w_\alpha`$ is $`a r d_\alpha`$ times its label. The multiplier is less than $`L`$ since $`r d_\alpha\le (m/J_\alpha)u_\alpha\le3D`$. For $`1/h\le u_\alpha<1`$ on such a direction, choose $`q`$ from (5) dividing $`a`$ by suitability. Then the same frequency is $`a r/q`$ times a label, and $`r/q\le r u_\alpha\le3D`$. This proves the required spectral restriction. The mean remains one.

## 2. Size of the removed part

For each direction the squared norm of its contribution to the average is at most

```math
O\left(\frac{(\log h)^{2C}}T R_\alpha\log(2R_\alpha)\right).
\tag{6}
```

Indeed bound the numerator in the squared norm by counting coincidences over **all** dilations in $`[T,2T)`$ and divide by $`|\mathcal A|^2`$. The [coincidence estimate](../turan-box/averages.md#2-coincidences-along-a-direction) gives (6) and orthogonality across distinct directions, since $`T\le N`$.

For the at most $`s`$ directions meeting deletions, the [weighted direction bound](../turan-box/averages.md#3-combining-the-scales) gives

```math
\sum R_\alpha\log(2R_\alpha)
  \ll m\sqrt{s+1}\log(2m/\sqrt{s+1}).
```

For the directions with $`u_\alpha<1/h`$, put $`Y=m/(Dh)`$. For each dyadic $`J\le m`$ the range $`J\le J_\alpha<2J`$ contributes

```math
O\left(m\min(J,Y)\log(2m/J)\right)
```

by (4), the trivial count $`O(J^2)`$ and $`R_\alpha\le m/J`$. Sum first up to $`Y`$ by geometric decay and then over the $`O(\log(2Dh))`$ remaining scales. This gives

```math
\sum_{u_\alpha<1/h} R_\alpha\log(2R_\alpha)
  \ll \frac{m^2}{Dh}\log^2(2Dh).
```

Thus the combined sum over the removed directions is $`o(N)`$, giving $`E(0)=o(N)`$ by the coefficient bound.

In (6) write $`B=N/(s+1)`$. Orthogonality and the two sums give

```math
\|E\|_2^2\ll (\log h)^{2C}
  \left(\frac{D\log(2B)}{\sqrt B}
  +\frac{\log^2(2Dh)}h\right)=o(1)
```

since $`D=h^2`$ and $`h\le B^{1/20}`$. The starting average was nonnegative, hence (2) follows.
