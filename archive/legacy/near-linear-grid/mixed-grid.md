# Two ordinary roles and an observed grid

[Main results and proof index](README.md)

Take two ordinary roles $`W_i`$ as in [central-grid §1](central-grid.md), each with a grid exclusion of exponent $`\kappa`$. Use a third role U with no prime test as there, supported in $`a[1,N^{1+o(1)}]`$ for an integer $`1\le a\le N^{1/3+o(1)}`$. In addition U uses one smooth slice as in [Windows §2](../centered-rank-two/windows.md#2-smooth-estimates-on-the-other-slices), so

```math
F_U(t)=N^{-1}\sum_{u\in U}f(u)e(ut),\qquad
\int |F_U|^{1/2}\lesssim N^{-1} m^{-1/2},\quad m=|U|/N.
\tag{1}
```

Here the list size includes all allowed indices in the support box, with zero coefficients permitted. Take $`m>0`$, since empty slices have zero contribution. Use subpower coefficients and the smooth tests from Local, with the same arc cutoff as in [Transfer](../centered-rank-two/transfer.md). A prime window is taken only at ordinary roles.

## 1. The mixed assertion

Let $`0<\tau<\kappa/10^4`$, $`u_*=2\tau`$, common cutoff $`J=H^{1-\tau+o(1)}`$, and use the divisor sets of Local at $`u_*`$ and the filter $`\mathcal T`$ from Transfer. We claim a power saving in

```math
\mathcal I(|\mathcal T(R_1,R_2,B_U)|). \tag{2}
```

The cases claimed are those of items 2 and 3 of central-grid §1.

* Some ordinary role has a fixed rank-two exclusion with arbitrary exponent $`\epsilon>0`$. No upper bound on the grid length or on a is needed in this case.
* Both ordinary roles lie in given centered rank-two boxes of volume $`N^{1+o(1)}`$. For a fixed $`\rho>0`$, either the boxes are incompatible at distortion $`N^\rho`$ or the axis $`a[1,N]`$ has no lift into at least one box at the tolerance $`N^\rho`$ of [geometry §5](geometry.md#5-adding-an-axis).

Choose the upper bound on ordinary prime exponents sufficiently small after $`\kappa,\rho,\tau`$ and the fixed height range. In the second case the saving is uniform when all three size upper bounds on box volumes and grid length are raised to $`N^{1+\epsilon_*}`$ for a sufficiently small fixed $`\epsilon_*>0`$. The exponent of this saving in the second case is independent of $`\epsilon`$ in the first case. The other terms with one center in an ordinary role have power savings by [the earlier mixed estimate §1](../centered-rank-two/residual.md#1-one-central-factor), since that part of its proof uses only the grid exclusion of the center. This leaves the same terms with at least two centers as in Transfer §4. The smooth central strip exponent can be fixed positive sufficiently small for these later estimates.

## 2. Endpoint region

Use the high multiplier and exceptional set of [Filter §5](../filtered-winners/filter-transfer.md#5-three-residual-factors) for the two ordinary lists of Local tests and the single smooth test $`F_U`$, exactly as in [the earlier mixed estimate §2](../centered-rank-two/residual.md#2-three-residual-factors). Let $`\zeta>0`$ be its small threshold exponent and $`c_3>0`$ the saving in exceptional measure. They can be chosen independently of the ordinary prime exponents at fixed $`\tau`$ and height range. Take

```math
0<\alpha<\min(\zeta,c_3)/100
```

before the prime choice, using this $`\alpha`$ in central-grid.

On the complement of $`\mathcal D`$ of central-grid §1 the ordinary norms are at most $`H^{-1+\alpha}`$. The exceptional set costs

```math
\lesssim H^{-2+2\alpha}H^{(3-c_3)/2} H^{1/2}
```

since $`\mathcal I(\|B_U\|_2^2)\lesssim Hm`$ by Parseval. When $`m\le H^{-\zeta/4}`$ the entire complement of $`\mathcal D`$ costs $`\lesssim H^{\alpha/2}m^{1/2}`$, using that the fourth powers of either ordinary norm on that region cost at most $`H^{-1+\alpha+o(1)}`$ by [residual (1)](residual.md#1-conclusion).

Else assume $`m>H^{-\zeta/4}`$ and use the decomposition into C and L parts of Filter §5 on all three vectors at nonexceptional angles. Each operator has subpower norm, and all-C terms vanish identically by Filter (15). Terms containing an ordinary $`R_i^L`$ may have either $`B_U`$, $`B_U^L`$ or $`B_U^C`$, but by the filter and operator bounds each such term is bounded by a subpower times

```math
\|R_i^L\|_2\|R_j\|_2(\|R_U\|_2+\|Z_U\|_2).
```

For the central term one needs a little more detail instead of using this last vector norm. Every individual **entry** of $`Z_U`$ or its C or L transform is bounded by $`H^{o(1)}b'_q/Q'`$ on its strip by the divisor formula for the transform. Thus the central part costs at most a subpower times

```math
\mathcal C(\|R_i^L\|_2)^{1/2}
\mathcal C(\|R_j\|_2)^{1/2},
```

by Cauchy over D and angle, restricting to the set being treated. The same argument works whether j carries a C or L transform.

Taking the normalized conjugate of $`R_i^L`$ and expanding back into $`R_i`$ gives a linear combination with the small-value condition by Filter §5. Its magnitude is at most $`H^{-1+\alpha+o(1)}`$ here. Item 1 of central-grid bounds the first weighted square by a fixed power saving and the second with arbitrarily small loss, by choosing the strip exponent $`\eta_0`$ sufficiently small. For the part with $`R_U`$, apply Hölder. Use [residual §7](residual.md#7-full-small-value-conclusion) on the same linear combination, residual (1) on the other ordinary factor and the [smooth cubic estimate](../centered-rank-two/smooth.md) with arbitrarily small fixed loss on $`R_U`$. Choose the auxiliary smoothing and $`\eta_0`$ after these savings.

Finally on $`\mathcal T(R_1^C,R_2^C,B_U^L)`$ use

```math
\mathcal I(\|B_U^L\|_2)
  \lesssim H^{2-\zeta/2}m^{-1/2}\le H^{2-3\zeta/8}
```

as in the earlier mixed estimate by (1) and the absence of high multipliers from the L part. The two ordinary norms cost at most $`H^{-2+2\alpha+o(1)}`$. This proves the power saving throughout the endpoint region.

## 3. A scalar return in the grid

Let $`p\le1-\alpha`$ with $`p\ge0`$. Use $`B=H^p`$ and $`L=H^{1-p}`$. We show that a point with

```math
\|R_U\|_2\gtrsim H^{-p}
```

has some positive $`b'\le B H^{o(1)}`$ with

```math
\|b'a\theta\|\lesssim1/(NL). \tag{3}
```

Here take $`\eta_0\downarrow0`$ and any size excess exponent in the length of the grid to zero, using successive limits as in central-grid §1.

If $`\|Z_U\|_2\gtrsim H^{-p}`$ use $`d_*=q/(q,a)`$. By counting multiples in the grid,

```math
\|Z_U\|_2\lesssim\frac{h'}{a Q'}\sum_{E'\le C_1 H}
  \frac{(E',d_*)}{E' d_*}
  \lesssim\frac{h'}{a Q' d_*}.
```

Since $`h'/a\lesssim1`$, take $`b'=d_*\lesssim B h'/(aQ')\lesssim B`$. The strip condition $`|\theta-c/q|\le Q' H^{\eta_0}/(Nh'H)`$ gives (3).

Otherwise $`\|B_U\|_2\gtrsim H^{-p}`$. Write $`F_U(t)=\Phi(at)`$ with $`\Phi`$ of degree at most $`N^{1+o(1)}`$. By the triangle inequality over multipliers and the subpower divisor bound there are at least $`L H^{r-o(1)}`$ distinct $`n\le C_1 H`$ with $`|\Phi(n a\theta)|\ge H^{-r-o(1)}`$, for some $`r\ge-[m]`$ obtained by dyadic selection. This last inequality follows from the supremum $`\lesssim m`$.

There are at most $`H^{r/2+o(1)}m^{-1/2}\le H^{r+o(1)}`$ bins of length $`1/N`$ containing any point where $`|\Phi|`$ reaches this level. Indeed $`\int|\Phi|^{1/2}=\int|F_U|^{1/2}`$, and for a trigonometric polynomial P of degree at most $`Y\ge N`$ one has

```math
\sum_j |P(t_j)|^{1/2}\ll Y\int|P|^{1/2}
```

on any $`1/N`$-separated set. To see this multiply P on the unit circle by the degree-Y monomial (taking Y integral) to get an analytic polynomial of degree $`\le2Y`$.

Use the submean inequality for the square root of its modulus on disjoint disks of radii $`1/(10Y)`$ about the sample points. Each radial circle in their annulus has average of this function bounded by a constant times its average on the unit circle, by subharmonicity inward and the reversed polynomial outward. Integration on the annulus proves the inequality. Splitting the bins into a bounded number of separated colors gives the count using (1).

Thus one bin contains $`L H^{-o(1)}`$ multiplier values, counting the multipliers themselves. Apply the [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) on this set of multipliers. We get $`b'\lesssim H/L=B`$ with

```math
\|j b'a\theta\|\lesssim B/N\qquad(1\le j\le C_1 H).
```

The consecutive-integer argument gives (3) since $`B/N=o(1)`$.

## 4. Above the endpoint region

On $`\mathcal D`$ write $`B_U=R_U+Z_U`$. The $`Z_U`$ term is exactly central-grid (1), with the conclusions of that note. It remains to bound the term with all three residuals. The two ordinary prime ranges are now fixed. Suppose there is no uniform power saving on sufficiently small smoothing and strip parameters in U and sufficiently small tolerances in the size exponents when needed. Use the [smooth estimate](../centered-rank-two/smooth.md) with loss exponent tending to zero, taking $`\eta_0`$ sufficiently small. A diagonal sequence would give an unsaved integral with the three cubics all subpower in the successive limits, and size tolerances tending to zero. The smooth estimate is uniform once its smoothing and strip parameters are sufficiently small for each fixed loss, in the sense of its exponent comparison. These auxiliary choices have no effect on (2), since its third entry is $`B_U`$.

Arguing as in [shorter §2](shorter.md#2-a-common-residual-argument), an angular set of normalized measure $`H^{3p+o(1)}`$ has all three norms $`H^{-p+o(1)}`$ for some common $`0\le p\le1-\alpha`$. The ordinary estimates of [residual §§1,6](residual.md) apply on the diagonal sequence because **their parameters are fixed**, and only the two ordinary norms with the original strip exponent enter those estimates. Thus neither list can have a rank-two exclusion at a fixed exponent. In the second case of §1 the boxes are occupied, and on at least half the set both have simultaneous angular witnesses in the sense of geometry (2), with $`B=H^p,L=H^{1-p}`$. The grid has its additional witness by (3). Now [geometry §5](geometry.md#5-adding-an-axis) applies, since the ordinary measure is $`H^{3p+o(1)}/(NH^2)`$. Both compatibility and a rational lift of the grid into each assigned box follow, a contradiction. This proves (2).
