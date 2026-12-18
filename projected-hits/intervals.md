# Weighted counts at reduced fractions

[Main results and proof index](README.md)

For each $`q\ge1`$ use finitely many weights $`w_{qj}\ge0`$, positive scales $`r_{qj}`$ and intervals $`I_{qj}\subset[-R,R]`$. Only finitely many $`q`$ occur at each $`N`$, and $`R`$ is fixed. Put

```math
L(x)=\sum_{q,j} w_{qj}\sum_{a\in\mathbb Z,\ \gcd(a,q)=1}
1_{I_{qj}}\big((x-a/q)/r_{qj}\big),
  \qquad M=\sum_{q,j} w_{qj}\varphi(q)r_{qj}=O(1).
```

Here $`\varphi`$ is Euler's totient. Write $`w=\max_q\sum_j w_{qj}`$. We give two sufficient conditions for $`\|L-\mathbb E L\|_2=o(1)`$ on the circle.

## 1. The symmetric input

For centered intervals of physical radius at most $`1/(2q)`$, the variance satisfies

```math
\operatorname{Var} L\ll w M_0 + w^{1/2}M_0^{3/2},
  \qquad M_0=\mathbb E L. \tag{6}
```

There is no restriction on $`M_0`$ in this estimate. This is [the weighted interval bound](../fixed-height/scales.md), obtained from [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628#page=3) by independently sampling at most one radius per denominator and applying Jensen's inequality. For a signed linear combination the positive and negative parts can be estimated separately.

## 2. Polynomial scales

Suppose

```math
w\le N^{-1/2+o(1)},\qquad N^{-C-1}\le r_{qj}\le N^{1/8},
  \qquad q r_{qj}\le N^{1/8} \tag{7}
```

for fixed $`C`$. Then $`L`$ has variance $`o(1)`$.

Group the scales into dyadic ranges $`r_0\le r_{qj}<2r_0`$. Fix $`0<\delta<1/8`$ and in each range round the two endpoints of the physical interval $`r_{qj} I_{qj}`$ to multiples of $`\delta r_0`$, once outwards and once inwards. Use the empty set for a collapsed inner interval. There are $`O_{R,C,\delta}(\log N)`$ groups with identical rounded intervals and dyadic ranges.

For an outer interval enlarge it by $`h=\delta r_0 N^{-1/8}`$ at each end and convolve with the probability density on $`[-h,h]`$. This gives an upper bound. For an inner interval shrink by $`h`$, again allowing the empty set, and use the same convolution for a lower bound. These operations on the line respect the inequalities on periodizing. The difference in integrals between the upper and lower sums is $`O(\delta M)`$.

Within a group with modified interval $`J`$ of positive length, the resulting count is a convolution of the uniform probability on $`J`$ with the sum of centered radius-$`h`$ intervals, carrying weights

```math
w_{qj}|J|/(2h).
```

The weights per center are at most $`O_{R,\delta}(N^{1/8} w)`$ and $`qh\le\delta`$. The group mean is $`O_R(M)`$. Thus (6) and contraction under convolution give a centered $`L^2`$ norm at most $`N^{-3/32+o(1)}`$ at fixed $`\delta`$. The triangle inequality suffices over all groups. The two bounds now give $`\limsup\|L-\mathbb E L\|_2\ll \delta`$ by their pointwise order and the mean difference. Send $`\delta`$ to zero.

## 3. Short intervals

Suppose

```math
w=o(1),\qquad \max_{q,j} q r_{qj}=o(1). \tag{8}
```

Then $`L`$ has variance $`o(1)`$, with no relation between the two rates.

Replace every $`I_{qj}`$ by $`[-R,R]`$ to obtain $`L_0`$. By (6),

```math
0\le L\le L_0,\qquad \|L_0-\mathbb E L_0\|_2=o(1),\qquad
\mathbb E L_0=O_R(1).
```

Thus it suffices to show $`\|L-\mathbb E L\|_1=o(1)`$. Indeed the centered difference in absolute value is bounded by a constant plus $`|L_0-\mathbb E L_0|`$. Multiply by the absolute difference and integrate, using Cauchy–Schwarz and the bounded $`L^2`$ norm.

For the $`L^1`$ statement, the interval indicators can first be replaced by a finite family of smooth compactly supported functions, to any fixed tolerance $`\delta`$ in $`L^1(\mathbb R)`$. Round endpoints to a fixed mesh then smooth the finitely many possibilities. The error after summation is at most $`\delta M`$ by periodization and scaling. Work with one such smooth function at a time, keeping the corresponding rows.

For a common even smooth compactly supported function $`h`$, the centered sum tends to zero in $`L^2`$. Indeed write

```math
h(u)=-\int_0^\infty h'(v)1_{\{|u|\le v\}}\,dv.
```

All physical radii $`v r_{qj}`$ in this integral meet the hypothesis of (6) eventually, by (8) and the fixed support. The mean for the interval sum is at most $`2vM`$. Apply (6) and the integral triangle inequality.

For the odd part $`f`$, use the Hilbert transform $`\mathcal H`$ on the line, defined by the Fourier multiplier $`-i\operatorname{sgn}\xi`$. The analogous transform on the circle has multiplier $`-i\operatorname{sgn}n`$ on the $`n`$th Fourier coefficient, zero at $`n=0`$. Both have $`L^2`$ norm at most one by Plancherel.

We claim that $`f`$ is an $`L^1(\mathbb R)`$ limit of transforms $`\mathcal H h`$ with $`h`$ even, smooth, compactly supported and of integral zero. To see this, put $`g=-\mathcal H f`$. It is even. Since $`\widehat f(0)=0`$, the function $`\widehat g`$ is continuous with value zero at zero. Both it and its weak derivative are square integrable by rapid decay and smoothness of $`\widehat f`$ on each half-line. Thus

```math
\int (1+x^2)|g(x)|^2\,dx<\infty.
```

In particular $`g`$ is integrable of integral zero. It is smooth by integrability of every polynomial multiple of $`\widehat g`$. Truncate $`g`$ smoothly by even cutoffs, restoring zero integral with multiples tending to zero of one fixed even smooth compactly supported bump of integral one. This approximates $`g`$ in the displayed weighted norm.

For each difference $`u=g-h`$, the same Fourier argument shows

```math
\|\mathcal H u\|_1
  \le\sqrt{\pi}\left(\int(1+x^2)|\mathcal H u(x)|^2\,dx\right)^{1/2}
  =\sqrt{\pi}\left(\int(1+x^2)|u(x)|^2\,dx\right)^{1/2}.
```

Indeed differentiation of the multiplier product creates no jump term since $`\widehat u(0)=0`$. Now $`\mathcal H g=f`$ in $`L^2`$, proving the claim.

Use one such $`h`$ with $`\|f-\mathcal H h\|_1`$ arbitrarily small. The sum for $`\mathcal H h`$ is exactly the circle transform of the sum for $`h`$. Indeed the periodization of $`h((x-z)/r)`$ has coefficient at integer $`n`$ given by

```math
r e^{-2\pi inz}\widehat h(rn).
```

Transforming $`h`$ on the line multiplies this by $`-i\operatorname{sgn}n`$, since $`r>0`$. The formula is valid at zero as well by the zero integral of $`h`$ and continuity. Both periodizations are integrable, so uniqueness of Fourier coefficients applies. The $`L^2`$ norm for the sum of $`\mathcal H h`$ therefore tends to zero by the even case. The error in $`L^1`$ is bounded by $`M\|f-\mathcal H h\|_1`$. Letting the errors in the approximations go to zero proves the $`L^1`$ statement, and hence the assertion under (8).
