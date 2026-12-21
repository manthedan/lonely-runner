# A restriction to comparable speeds

[Main results and proof index](README.md)

Use [the dual test](application.md), without any tail condition. For a linear factor $`L`$ set $`H_N=\|a_N\|`$ in the original horizontal basis coordinates. The speed of the horizontal vector $`x`$ is $`a_N x`$.

**Proposition.** If the full conditional pair formula fails then on a subsequence one linear factor has the following property. There is $`C<\infty`$ and a sequence $`M_N\ge H_N`$ such that the speeds of $`W_N`$ lying between $`M_N/C`$ and $`CM_N`$ have total limiting winning mass bounded away from zero. Moreover the conditional pair formula at level one of this factor already fails for that sublist with the original election and the common error interval $`[-1,1]`$.

## 1. Positivity for a finite family of counts

Choose finitely many sublists, preserving the original election. For each take a real bounded step function $`f_i`$ of the errors, supported in a bounded interval. Let $`X_i`$ count with this weight. Joint limits can be used at all positive rational broadenings, replacing $`f_i(s)`$ by $`f_i(s/T)`$. The unconditional covariance matrix at this radius is $`T C`$ where

```math
C_{ij}=m_{ij}\int f_i f_j
```

and $`m_{ij}`$ is half the limiting winning mean of the intersection at $`[-1,1]`$. This uses the pair law for all sublists, including the off-diagonal part of a product. First moments are independent of the observation even for the intersections.

The witness construction can include all these sublists and tests at once. Include both orientations in the finite family, with the same restriction on ordered pairs. The restriction is symmetric as it is built from pair gcds. Define the even signed integrable primitive densities $`h_{ij}`$ by symmetrization as in the single-factor formula. Then the conditional covariance divided by $`T`$ is

```math
C_{ij}+\sum_{(x,z)\in L_{\mathrm{prim}}}h_{ij}(x,z/T)
  -cT\int h_{ij}. \tag{1}
```

There is a common nonnegative $`h_*`$ for the full list at a sufficiently large fixed radius with $`|h_{ij}|\ll h_*`$ for every entry, by the construction from the positive witness.

Let $`g_{ij}=\mathcal D h_{ij}-c\int h_{ij}`$. These functions are integrable. Indeed for a nonnegative linear combination of counts with nonnegative inputs the primitive self-density is nonnegative, and the dual lemma applies to (1). Taking positive and negative parts separately as counts and then polarizing proves the assertion. Thus (7) of [the dual lemma](dual.md) holds absolutely by domination, and (8) there recovers $`h_{ij}`$ from $`g_{ij}`$ by linearity.

In particular for every finite family we have

```math
(g_{ij}(w))_{ij}\succeq0\quad\text{a.e.},\qquad
\int |g_{ij}|\le 2c^{-1}\sqrt{C_{ii}C_{jj}}. \tag{2}
```

To see this, apply the signed version of the dual lemma to the quadratic form of (1) at every rational vector. All the resulting $`g`$ are nonnegative and have integral at most $`2/c`$ times the corresponding diagonal covariance. Continuity gives positivity for real vectors and Cauchy–Schwarz gives the integral bound.

When the diagonal density for any one count vanishes, all the mixed densities involving that count vanish by (2) and inversion.

## 2. The axes of the velocity marks

Use the single linear witness measure $`K`$ with marks $`(\xi_1,\xi_2,b)`$ in [the witness notation](../cusp-pairs/witness.md#2-construction-and-absolute-continuity). Include the sublists $`V_j=\{w\in W_N:w\le H_N/j\}`$ for $`j\ge1`$ in the countable diagonalization. We show

```math
K\{\min(\xi_1,\xi_2)=0\}=0. \tag{3}
```

First consider $`\xi_2=0`$, $`b\ne0`$. With the two fixed interval tests $`1_{[-1,1]}`$ write $`h_{jj}`$ for the density of $`V_j`$ against itself and $`h_{0j}`$ for the mixed density with the full list. They decrease as $`j`$ increases. All marks for the self-density satisfy $`\xi_i\le1/j`$ for both indices. Thus $`h_{jj}`$ decreases to zero in $`L^1`$, since there is no mass with both sparse velocities zero by [the integrated weight argument](../cusp-pairs/witness.md#4-integrated-weights). Write $`\tilde h`$ for the decreasing limit of $`h_{0j}`$. By monotone domination under $`\mathcal D`$ the corresponding dual densities $`g_{jj}`$ tend to zero almost everywhere and $`g_{0j}`$ tend to $`\mathcal D\tilde h-c\int\tilde h`$. Indeed $`\mathcal D h_{00}`$ is locally integrable, and $`\mathcal D`$ maps null functions to null functions by symmetry. Positivity in (2) forces the last limit to vanish. Since $`0\le\tilde h\le h_{00}`$ the signed inversion formula gives $`\tilde h=0`$. Now $`\xi_2=0`$, $`b\ne0`$ lies inside every open restriction $`\xi_2<\|b\|/j`$. All finite pairs there have their second label in $`V_j`$. Consequently there is no such mass in the stated errors, and by homogeneity there is none anywhere.

In the remaining case $`\xi_2=0`$, $`b=0`$ we have $`\xi_1=1`$. In fact on each bounded window $`|s|,|s'|\le1`$, $`|y|\le R`$ one has

```math
K\{\xi_1=1,\ \xi_2+\|b\|\le\epsilon\}
  \ll_{D,R}\epsilon^{(D-1)/(2D)}
  \quad(0<\epsilon<1/2). \tag{4}
```

Take the mixed full-list density $`h_B`$ for the two tests $`1_{[-B,B]}`$, $`1_{[-2,2]}`$ with integer $`B\ge2`$. Then $`\int h_B\ll B`$ by the error-marginal bound. For its dual density (2) gives $`\int |g_B|\ll\sqrt B`$. Thus the continuous function $`f_B`$ obtained by Möbius inversion in [the dual lemma](dual.md#4-fourier-inversion) satisfies

```math
\|f_B\|_1\ll B,\quad \|f_B\|_\infty\ll\sqrt B,\quad
h_B(y)=\sum_{n\ge1} f_B(ny).
```

Splitting at $`n=B^{1/(2D)}`$ gives

```math
\int_{|y|\le 2R+1} h_B(y)\,dy
  \ll_{D,R} B^{1/2+1/(2D)}. \tag{5}
```

Use [translation invariance](../cusp-pairs/witness.md#3-two-symmetries) for the set in (4), taking $`u=0,3,6,\ldots`$ up to $`1/\epsilon`$. These images are disjoint in $`s`$ and satisfy $`|s'|\le 2`$, $`|y|\le 2R+1`$. Their total measure is bounded by a constant times (5) for $`B=\lceil 1/\epsilon\rceil+1`$. This proves (4). Exchanging the labels proves (3).

## 3. Selecting a band

Before making the witness diagonalization, partition the original list above $`H_N`$ into intervals $`[2^\ell H_N,2^{\ell+1}H_N)`$ for integers $`\ell\ge0`$. Order these by decreasing cardinality, breaking ties by the index. Include as sublists all bands

```math
M_N/2^r\le v\le 2^r M_N,\qquad r=1,2,\ldots,
```

where $`M_N=H_N`$ or $`M_N`$ is the left endpoint of the interval of any fixed rank in this order. Keep these choices also on passing to the sparse deletion of [the lift](../cusp-pairs/lift.md#1-setting). The deletion has negligible effect on all original counts with their original election at every fixed radius.

By [the dual test](application.md), if the full pair formula fails one factor must have a nonzero linear witness for the common test $`1_{[-1,1]}`$. In fact if those self-count formulas all hold at level one, the conditional variances at radius one are constant. In (1) a constant sum for an integrable nonnegative even $`h`$ implies $`h=0`$. To see this, integrate the sum against the primitive count in an arbitrary bounded box. The independent second intensity gives the product of the means for nonproportional points, leaving $`2c`$ times the integral of $`h`$ over the box from equal and opposite points. Homogeneity and the last two sections of [the elimination argument](../cusp-pairs/finish.md#3-homogeneity-eliminates-all-masses) then give the full formula. In particular we can test for failure with all the preceding sublists included.

By (3) there is positive mass in the common window with $`\xi_1,\xi_2>2^{-k}`$ for a fixed positive integer $`k`$. For finite labels this requires both speeds above $`2^{-k}H_N`$ and their ratio and reciprocal below $`2^k`$. If the first speed is below $`H_N`$ both are covered by the band at $`H_N`$ with $`r=k+1`$. Otherwise, the band with $`r=k+1`$ around the first speed's interval covers both. Apart from the first $`J`$ ranked intervals the number of such ordered pairs is at most

```math
(2k+3)N^2/J.
```

Indeed for each second speed there are at most $`2k+3`$ eligible intervals for the first, each with at most $`N/J`$ elements. At any prime $`p`$ each ordered label pair in the common centered error window costs $`O(1/(p^2N^2))`$ before the $`p^2`$ factor by [the distinct-center bound](../short-relations/moments.md#1-two-nearby-times). Thus these omitted pairs cost $`O_k(1/J)`$ even in the witness average.

Restrict to a bounded witness window retaining positive mass and take $`J`$ large. The open restriction on the marks passes by vague convergence inside the error window, whose boundary has zero mass. Domination by the finite sum of the associated band measures plus the omitted bound shows one such band has nonzero self-density. Its limiting winning mean is positive by the pair estimate, and the preceding incidence calculation gives failure for its common test. This proves the proposition.
