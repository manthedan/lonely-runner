# An integral over changes of radius

[Main results and proof index](README.md)

Write $`U`$ for any set of at most $`N`$ distinct positive integers. We count all intervals of the speeds in $`U`$, including those centered at the same point. Write

```math
\ell_v=\frac{2}{Nv},\qquad a_v=\min(\ell_v,L),\qquad
x_v=v a_v,\qquad z_v=\frac{\ell_v-a_v}{2},\qquad
m=\sum_{v\in U}v\ell_v,\qquad b=\sum_{v\in U}x_v
```

for any $`L\ge0`$. Let $`H(v,w)=\max(v,w)/\gcd(v,w)`$ and use ordered pairs throughout.

**Lemma.** For $`1<T\le2`$, $`J\ge1`$ and $`N>8`$, put

```math
I_T=\frac{1-T^{-2}}2,\qquad P_J=\sum_{\substack{v,w\in U\\ H(v,w)\le JN}}x_vx_w.
```

Then

```math
\boxed{\displaystyle
  I_T-p_N(U)
  \le (m-b)(1-T^{-1})
  +\tfrac12 b^2\log T
  +\tfrac12(1-\log T)P_J+O(1/J).} \tag{1}
```

The implicit constant is absolute. This bound is uniform in all the speed ratios. It needs no assumption on the multiplicities of rational centers.

## 1. Overlapping spans

We use the [clipping argument](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion), changing the integration in the radius parameter to count small determinants individually. Let $`D(s)`$ be the uncovered length at radii $`s/(Nv)`$ for $`1\le s\le T`$. This is piecewise linear with $`D(1)=p_N(U)`$. Multiply $`1-D(s)+sD'(s)`$ by $`s^{-3}`$ and integrate to get

```math
I_T+\int_1^T \frac{D(s)}{s^3}\,ds+\frac{D(T)}{T^2}-D(1)
\ \ge\ I_T-D(1).
```

For almost every $`s`$, discard all intervals contained in others. On the periodic lift to the line the surviving intervals have left endpoints, centers and right endpoints in the same order. On a span between consecutive surviving centers, either the intervals overlap or they leave a gap. In the latter case the two covered portions have total length $`s(\ell_v+\ell_w)/2`$, canceled by the contribution from $`sD'(s)`$. Thus $`1-D(s)+sD'(s)`$ equals the sum of the lengths of the overlapping spans per period. This includes a single surviving center by using its next copy, and for $`U`$ empty the lemma holds directly.

On such a span of length $`y`$ the two intervals are incomparable. Write

```math
A=\max(\ell_v,\ell_w),\quad h=\min(\ell_v,\ell_w),\quad
d=(A-h)/2,\quad e=(A+h)/2,\quad Z=z_v+z_w.
```

Then $`sd\le y\le se`$. Charge up to $`sz_v`$ and $`sz_w`$ at the left and right ends to the respective centers. A center is charged at most once on either side, so the full charge per period is at most $`s(m-b)`$. This gives the first term on the right of (1) upon integration. The remaining cost is at most the sum over all pairs of centers with positive forward distance $`y`$ modulo one of

```math
K(y)=\int_1^T (y-sZ)_+\mathbf1_{sd\le y\le se}\frac{ds}{s^3}
  =\int_d^e (u-Z)_+\mathbf1_{u\le y\le Tu}\frac{du}{y},
```

where $`u=y/s`$. All unused pairs cost a nonnegative amount.

## 2. The harmonic sum

Set $`P=\operatorname{lcm}(v,w)`$. Each distance $`k/P`$ for $`1\le k<P`$ occurs $`vw/P`$ times among the centers of the two labels by the homomorphism counting their differences. Since $`Te<1`$, the total from the ordered pair $`v,w`$ is

```math
vw\int_d^e (u-Z)_+\,\mathcal H_T(Pu)\,du,\qquad
\mathcal H_T(t)=\sum_{1\le k,\ t\le k\le Tt}\frac1k. \tag{2}
```

For almost every $`t>0`$ this harmonic sum is at most one. Indeed, writing $`n=\lceil t\rceil`$, the summation runs inside $`[n,2n-1]`$ for nonintegral $`t`$. Moreover

```math
\mathcal H_T(t)\le\log T+1/t
```

by keeping the first term and bounding the rest by the integral starting at the first index.

The integral without the harmonic factor is exactly $`a_va_w/2`$. Indeed $`e-Z=(a_v+a_w)/2`$ and $`(d-Z)_+=|a_v-a_w|/2`$ by the common clipping rule. Thus (2) is at most $`x_vx_w/2`$ at every pair. For $`H(v,w)>JN`$ we instead use the logarithmic bound. Its error term costs at most

```math
\frac{vw}{P}\int_d^e\frac{(u-Z)_+}{u}\,du
  \le\frac{vw h}{P}=\frac{2}{N H(v,w)}<\frac{2}{JN^2}.
```

Summing proves (1) with error at most $`2/J`$. In particular one may use the same estimate for a sequence of lists with no control on their largest speeds.
