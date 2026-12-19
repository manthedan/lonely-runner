# Mixed terms with one auxiliary role

[Main results and proof index](README.md)

Use [Filter](../filtered-winners/filter-transfer.md), [Local](../filtered-winners/filter-local.md), and the notation of their cubic estimates. We call the two ordinary roles $`W_1,W_2`$, with the hypotheses of Local in its main range, both with the same centered rank-two gap exponent $`0<\kappa<.01`$. Use a retained ordinary prime window for each of these roles as in those papers. Call the auxiliary third role $`U`$. It is a smooth slice satisfying [the window estimate](windows.md#2-smooth-estimates-on-the-other-slices), possibly restricted by divisibility, with no prime weight and $`H^{-o(1)}\le h_U\le H`$. We take

```math
3\le\nu=\lim\log_H N\le C_*.
```

A finite sum over $`H^{o(1)}`$ such estimates with uniform constants is permitted. The two ordinary roles have arbitrary subpower label weights. The heights are ordered only when a scale comparison needs it. Keep all definitions of $`\mathcal E`$, $`\mathcal T`$, $`B_i,R_i,Z_i`$ as in Filter on one tensor piece, using only two ordinary prime bands and using $`\pi=1`$ in role $`U`$. The real offset strip of $`U`$ can have its own sufficiently small positive exponent $`\eta_0`$.

## 1. One central factor

We give the changes to Filter §6. At a center in an ordinary role that proof gives power savings in (16) for either residual, including $`U`$ with no rank gap, apart from the small-offset constant calculation using the gap of the residual. In that calculation without the residual gap the bound is at most $`H^{3\eta+o(1)}`$, since $`\beta'=0`$ there. Thus one can already combine the two estimates by Cauchy if $`\eta`$ is sufficiently small compared with the saving for the other residual. We give a stronger direct check. Throughout this section use $`\epsilon,\eta`$ for common upper bounds on all smoothing and strip exponents, also those in role $`U`$. Take both and the largest ordinary prime exponent below $`\kappa/10^5`$.

Use the notations $`T=h/k`$, $`y=kr/h'`$, $`\lambda=Q'h/(Qh')`$, $`m_0=-[\mu_k]`$, $`t=[T]`$, $`C=[rU_0]`$, $`d_y=[y]`$, $`b=-[\max b'_{kr}]`$ from Filter §6 with $`U_0`$ denoting the offset range of the residual. If the residual is $`U`$, the center is ordinary. For its small-offset constant use

```math
\lesssim H^{3\eta}\sum_{k,d} b'_{kd}
  \frac{\min(1,\lambda)}{TQ'}\mu_k^2.
```

If $`d_y<-\kappa/8`$ use $`\lambda/(TQ')=y/Q`$ since $`r=1`$, and the sum of $`b'_{kd}`$ is subpower. Otherwise $`\sum_d b'_{kd}\lesssim b'_k\lesssim H^{-\kappa/8}`$ in this range by Filter (17), so use $`\mu_k\lesssim T`$ and $`\sum_k\mu_k\lesssim1`$. Both estimates save a fixed power. All other conductor estimates of Filter §6 use the gap of the center only.

Suppose instead that $`U`$ is the center. The ordinary residual has the small-offset constant saving of Filter §6. In particular by (1) of Local and $`\mu_k\lesssim\min(1,T)`$ we have

```math
t+2m_0\ge\kappa. \tag{1}
```

Indeed either $`t\ge\kappa`$, or $`T\le N^{\kappa/2}`$ eventually and $`m_0\ge\kappa`$ while $`t\ge-m_0`$. The latter case also covers a subpower factor in the first-norm estimates. The envelope bounds (17) still hold except for the last implication there.

For nonconstant or large-offset projections the large-spacing-loss case $`kr^2U_0 H^\epsilon/(Nh)>1`$ gives the same saving as in Filter §6. Otherwise the two square bounds displayed at the end of that section apply with $`b\ge\max(0,d_y)`$. If $`d_y<-\kappa/100`$ or $`b\ge\kappa/100`$ they give a contradiction exactly as there, using this smaller cutoff. It remains to treat

```math
-\kappa/100\le d_y\le b<\kappa/100.
```

If $`C\le\kappa/4`$, use the first bound of [Mixed (5)](../prime-window/mixed.md#3-the-other-projections) together with $`\mathcal P\lesssim H^\epsilon \mu_k^2 rU_0/T`$. The total exponent is at most

```math
\beta'+\eta+\epsilon+4C/3-t-2m_0<0
```

by (1). If $`C>\kappa/4`$ the last two terms in Mixed (6) already save powers. We treat its first term, coming from $`\mathcal P`$.

The physical smoothing, before the orthogonal projection, takes mass at most $`H^{o(1)}/N`$ per label $`v=kw`$ on the real coordinate $`w/(NT)`$ in its residue modulo $`r`$, and smooths on width $`H^{-\epsilon}/U_0`$. It has first norm at most subpower. In any fixed residue only labels in a translated progression of length

```math
O(1+NT/(rU_0))
```

and step $`kr`$ can occur in the bump at a given coordinate. If $`C-t\ge-\kappa/4`$ this length is at most $`N^{1+\kappa/2}`$ eventually, so its occupancy is $`<N^{1-\kappa}`$ by including the translation as a second step. Thus the density has supremum at most $`H^{\epsilon+o(1)}U_0 N^{-\kappa}`$. This gives

```math
\mathcal P\lesssim H^\epsilon N^{-\kappa} rU_0/T.
```

Multiplying by $`\min(1,\lambda/U_0)/Q'`$ replaces $`rU_0/T`$ by at most $`y/Q`$, so summing against the central envelope costs a fixed negative power even with $`H^\eta`$. If $`C-t<-\kappa/4`$, the original $`\mathcal P\lesssim H^\epsilon\mu_k^2 rU_0/T`$ suffices. This proves the weighted square bound (16) of Filter in every case. As in that proof, the sum over $`E`$ can be taken after squaring since each shortened operator of unit permutation $`B_0`$ has the same input statistics and costs only a further $`1/B_0`$ after the change of length. The estimates also apply to the differentiated operator at bounded offset by the bounded multiplier $`n/L`$ and bounded physical real coordinate.

## 2. Three residual factors

We claim a power saving for

```math
\mathcal I(|\mathcal T(R_1,R_2,R_U)|). \tag{2}
```

We may work one smooth slice and one divisibility term at a time, since $`\mathcal T`$ is trilinear. Let $`0<\tau<\kappa/10^4`$ be fixed, with the common divisor cutoff $`J=H^{1-\tau+o(1)}`$ and indices as in Filter, using $`u=2\tau`$. Run the high-multiplier exclusion of Filter §5 for the lists of tests (2) of Local on the ordinary roles and the single Fourier sum $`F_U`$ on the smooth role. All label weights are subpower. Lists of size $`O(N)`$ are permitted in paired peaks by splitting into boundedly many lists with unchanged normalization. Choose $`\zeta>0`$ as in Filter, decreasing it if necessary. Outside an exceptional set of normalized measure $`O(H^{3-c_3})`$ for fixed $`c_3>0`$, all high multipliers have size at least $`H^{1-\tau/20}`$ and satisfy Filter (13) pairwise. We count both signs as in Filter. The extra Fourier sum uses no prime tests.

Write $`\|\cdot\|`$ for the Euclidean norm on $`\mathcal E`$ extended by zero outside support as in Filter. Fix $`0<\alpha<\min(c_3,\zeta)/100`$. By Local (3) on either ordinary residual the total normalized cube is subpower and the part on $`\|R_i\|\ge H^{-1+\alpha}`$ saves a fixed power. Also the low part $`R_i^L`$ of Filter §5, at nonexceptional angles, has cube saving a fixed power, by the very same argument. These statements only concern the ordinary roles. Choose a fixed $`a>0`$ below one tenth of all these power savings. The [smooth estimate](smooth.md#1-modified-hypotheses) gives

```math
\mathcal I(\|R_U\|^3)\ll H^a
```

by choosing the smoothing and strip exponents of $`U`$ sufficiently small. These choices are made after the ordinary roles and are independent of the data on the dyadic ranges.

Where either ordinary residual reaches $`H^{-1+\alpha}`$, (2) has a power saving by Hölder and Filter (12). On the remaining set replace $`R_U`$ by $`B_U`$ at a power cost by §1. This uses the envelope on each central coefficient and Cauchy over the two residuals, with the subpower multiplicities of Filter (8). By Parseval and the product divisor bound,

```math
\mathcal I(\|B_U\|^2)\lesssim Hm,
```

where $`m\lesssim1`$ counts the labels in the slice satisfying the prescribed divisibility, divided by $`N`$, as in [the window estimate](windows.md#2-smooth-estimates-on-the-other-slices). Consequently the exceptional angles cost at most

```math
\lesssim H^{-2+2\alpha} H^{(3-c_3)/2} H^{1/2},
```

a power saving. If $`m\le H^{-\zeta/4}`$ all remaining angles can already be handled by Cauchy. Indeed

```math
\mathcal I(\|R_i\|^4\mathbf1_{\|R_i\|<H^{-1+\alpha}})
  \lesssim H^{-1+\alpha}
```

by the full cubic bound, giving total cost $`\lesssim H^{\alpha/2}m^{1/2}`$.

Thus let $`m\ge H^{-\zeta/4}`$. On the remaining nonexceptional angles write $`R_i=R_i^C+R_i^L`$ as in Filter §5, using the common high list. For terms with any $`R_i^L`$ replace $`B_U`$ back by $`R_U`$ using §1. This is legitimate since both divisor maps have norm at most subpower pointwise, and the mixed estimate for a central coefficient uses precisely the two Euclidean norms. The terms now save a power by Hölder as above.

For $`\mathcal T(R_1^C,R_2^C,B_U)`$ make the same split $`B_U=B_U^C+B_U^L`$. Filter (15) gives $`\mathcal T(R_1^C,R_2^C,B_U^C)=0`$ pointwise. On the multiplier expansion of $`B_U^L`$ only multipliers outside the common cluster remain. For every such multiplier $`r`$ in use,

```math
|F_U(r\theta)|<H^{-\zeta}.
```

Here the test uses the sign chosen in the phase. The triangle inequality on the divisor vector associated to a single multiplier costs a subpower by the divisor bound. Thus, extending by zero outside the angles in use,

```math
\begin{aligned}
  \mathcal I(\|B_U^L\|)
  &\lesssim \frac{NH^2}H\sum_{1\le r\le C H}
    \int_{\mathbb R/\mathbb Z}
    |F_U(r\theta)|\mathbf1_{|F_U(r\theta)|<H^{-\zeta}}\,d\theta\\
  &\lesssim H^2 H^{-\zeta/2}m^{-1/2}
    \le H^{2-3\zeta/8}
\end{aligned}
```

by (1) of the window estimate. The two ordinary factors have norms at most $`\lesssim H^{-1+\alpha}`$ here, giving the last power saving needed for (2).
