# Separation of sparse speeds by small real changes of time

[Main results and proof index](README.md)

This note uses [the affine cell theorem](../valuation-profiles/README.md#2-a-first-moment-with-a-mark) and the hypotheses of [the conditional pair problem](../valuation-profiles/README.md#3-a-necessary-divisibility-pattern), with no condition on common prime factors. Use a finite observation system. In each [presentation](../pair-incidence/README.md#1-presentations-and-observations) write the speed as $`a_N x+h_N^T k`$ in physical horizontal coordinates. Take

```math
B_N=\max_{\mathrm{factors}}(1,\|a_N\|,\|h_N\|).
```

If the conditional pair identity fails then one may pass to a subsequence and restrict the two interval tests to one of the following two types of sublist, retaining failure.

1. Both tests are supported on speeds $`v\le C B_N`$ for a fixed $`C`$.
2. For some $`M_N/B_N\to\infty`$ both tests are supported on $`M_N/C\le v\le C M_N`$ with fixed $`C`$.

The full original list still decides the election. In particular a tail of speeds growing faster than the observation scale with no positive-density group in a bounded multiplicative range can be omitted from this pair problem. The conclusion can be combined with the [valuation profiles](../valuation-profiles/profiles.md#1-a-compact-witness). In the second case we also obtain real translation invariance and a Fourier representation at almost every real frequency.

## 1. An averaged count

Use the counts $`X_f`$ and centered counts $`B_f=X_f-\mathbb E X_f`$ of [the shift calculation](../valuation-profiles/shifts.md#1-distinct-pulled-centers), for bounded label weights and intervals in $`[-K,K]`$ with fixed $`K`$. Let $`A_\delta`$ average time translations by a uniform real parameter in $`[0,\delta]`$, $`0<\delta\le1/4`$. We have

```math
\|A_\delta B_f\|_2^2
  \ll_K \frac1N\sum_{v\in W}|f(v)|^2
\min(1,(Nv\delta)^{-1})+o(1). \tag{1}
```

Here the error is uniform in $`\delta`$. The centers in the proof are the original centers before the real translations. For two labels $`v,w`$ the overlap as a function of the difference of the centers is convolved with the difference law of two independent translations. This preserves the integral and bounds the variation by the original $`O_K(1/(N\max(v,w)))`$. The new supremum is at most

```math
O_K\left(\min\left(\frac1{N\max(v,w)},
  \frac1{N^2 vw\delta}\right)\right),
```

using the integral of the overlap and the density bound $`1/\delta`$. Its support has circular distance to zero $`O_K(\delta+1/(N\min(v,w)))`$.

For pairs of large height the same grid variation estimate and divisor inversion as in the cited calculation give the desired product of the two means, with distinct centers only and total error $`o(1)`$. For smaller heights drop the election and count nonzero grid differences of mesh $`1/\operatorname{lcm}(v,w)`$ on this support. Their total mass is at most
$`O_K(vw(\delta+1/(N\min(v,w))))`$. Multiplying by the new supremum gives $`O_K(1/N^2)`$, so these pairs cost $`o(1)`$ in total. At equal centers the winning label is unique, giving the displayed sum by using the new supremum at $`w=v`$ and at most $`v`$ centers per unit period. This proves (1).

## 2. Separated tests

Use the compact incidence tests $`G_N(t)`$ of [the operator construction](../valuation-profiles/profiles.md#1-a-compact-witness), with continuous ordinary weights and a common fixed level. In each compact chart of the required primary data we can use continuous inner cutoffs, so no boundary decisions enter the test.

Suppose that $`L_N\ge B_N`$, all labels supporting $`g`$ are at most $`L_N`$, and all those supporting $`f`$ are at least $`R_N L_N`$ with $`R_N\to\infty`$. Then

```math
\mathbb E[G_N B_f\overline{B_g}]=o(1). \tag{2}
```

Take $`\delta=1/(N L_N\sqrt{R_N})`$. For $`0\le u\le\delta`$, each ordinary factor changes by a real shear tending uniformly to the identity. The vertical coordinate changes by $`Nu(a_N x+h_N^T k)`$ and the original integral indices stay fixed. This is convergence on compact charts also with the coefficient data, since these use the original horizontal indices in a continuous choice of frame. Arbitrary column marks are unchanged when the same columns are followed in the chart. Thus $`G_N(t+u)-G_N(t)`$ tends to zero in probability uniformly in $`u`$, by compact exhaustion. In fact one may use compact supports for the entire ordinary test as well when proving separation for cylinder weights.

On the slower test the change in each interval has length at most $`2/\sqrt{R_N}`$, supported in a fixed enlarged window. The [second moment calculation](../valuation-profiles/shifts.md#1-distinct-pulled-centers) gives an $`o(1)`$ difference in $`L^2`$ uniformly in these translations, by splitting a symmetric difference into at most two intervals and using their lengths in the diagonal term. On the fast test (1) gives $`\|A_\delta B_f\|_2=o(1)`$. Insert the shift on the entire expectation. Replacing the slower test by its value before shifting costs $`o(1)`$ by Cauchy–Schwarz. The bounded change of $`G_N`$ costs $`o(1)`$ by uniform integrability of the squared counts, which follows from convergence of second moments in the affine cell theorem, or by using compact supports as above. The remaining average of the fast centered count gives (2).

This applies to finite sums of the channels in that construction. The unweighted term of the discrepancy vanishes as well, by taking a constant test.

## 3. The limiting label space

Use the finite system and nonzero discrepancy with two interval channels in the cited operator construction. Include among the label coordinates the normalized rank of a speed in the increasing list $`W`$. Write $`m`$ for the limit of $`|W|/N`$, which must be positive. Rank in each channel has Lebesgue measure on $`(0,m)`$ when normalized by $`N`$. For each rational $`q`$ in this interval, let $`v_N(q)`$ be the speed of rank $`\lceil qN\rceil`$. Put $`u_N(q)=\max(B_N,v_N(q))`$, and use the endpoint $`u_N(0)=B_N`$ also. Pass to a common subsequence on which every ratio $`u_N(q')/u_N(q)`$ for $`q'>q`$ has a limit in $`[1,\infty]`$.

By the bounded-kernel property, the discrepancy operator has no contribution from the set of equal ranks in its product label space. When $`q<q'`$ have infinite limiting ratio, it vanishes across the two regions of ranks below $`q`$ and above $`q'`$ by (2), including after arbitrary further cylinder restrictions. Thus we may choose $`0<q<q'<m`$ with bounded limiting ratio such that the restriction to ranks strictly between them in both entries still has a nonzero kernel.

Here are details of this last selection. Represent the kernel in the two copies of the limiting label space with their finite measures. At almost every pair in its nonzero set of ordered ranks $`x<y`$, all rational ranks in $`(x,y)`$ have mutually bounded limiting ratios. Declare two rationals equivalent if their ratio is bounded. Each equivalence class is an interval in the rational order. Consequently $`x,y`$ lie in the closure of one class. There are countably many classes and their endpoints have zero rank measure. Thus almost every such pair lies in the interior of a single class, and the countably many intervals with rational endpoints in one class cover these pairs. The case $`y<x`$ is identical. The selection follows.

If $`u_N(q)/B_N`$ stays bounded, the first alternative holds. Otherwise take $`M_N=u_N(q)`$ and use the second alternative. Rectangular cylinder tests inside the selected interval detect a nonzero entry, so that ordinary indicator sublists suffice by approximation. One can now apply the valuation profile argument to the operator compressed to this interval, since (2) and every prime shift estimate allow further restrictions. If using a minimal system, choose it first.

## 4. Real translations on the fast band

In the second case fix $`M_N`$ as selected above and write $`x=N M_N(t-a)`$ at a real center $`a`$. Use bounded intervals for $`x`$ and the winner labels in this band. At clock $`q t+\sigma`$ these are admissible intervals for the usual errors, with scale factor $`qv/M_N`$ on a selected label $`v`$. Thus any bounded interval in either variable can be used, and each ordinary test of the original errors is approximable by finitely many such $`x`$ intervals with label restrictions. Indeed its converted endpoints lie in a fixed compact interval at the clock in question. Rounding to a mesh gives arbitrarily small total single mass on the symmetric differences. The centered count norm is the square root of that mass in the limit.

At any finite set of [admissible clocks](../valuation-profiles/README.md#2-a-first-moment-with-a-mark), use center tests $`D`$ independent of $`x`$ made from the label and numerator conditions there and their Boolean combinations, vanishing unless some clock has a selected winner. The limiting measure of $`D`$ is the limiting mean with $`x\in[0,1]`$. This is consistent because the volume for $`x`$ is exactly Lebesgue measure by time integration. One may use countably many such tests by diagonal extraction. Work in their measure space or in the Hilbert completion of their span using the intersection masses. Write $`\mathcal H`$ for its $`L^2`$ space. Rectangles with a bounded $`x`$ interval give exactly the product norm on $`L^2(\mathbb R;\mathcal H)`$.

On the ordinary incidence let $`r`$ be a bounded test of the mark and subtract its conditional mean given the ordinary data and chosen column. The conditional covariance of this centered mark with two centered counts defines the operator $`C_\omega`$ of [the frame argument](../tilt-frame/proof.md#1-the-covariance-at-an-incidence). Its norm is at most twice the supremum of the mark test by conditional Cauchy–Schwarz and the affine cell theorem. On this fast band,

```math
C_\omega T_u=T_u C_\omega,\qquad
T_u f(x)=f(x+u),\qquad u\in\mathbb R. \tag{3}
```

Indeed apply a simultaneous change $`t\mapsto t+u/(NM_N)`$ to both centered counts and to the marked incidence test. The latter is unchanged in the limit exactly as in §2. Both centered counts undergo $`T_u`$ at fixed centers, with no change to their means. Their product is uniformly integrable by the conditional Gram law and its moment convergence. Use countably many rational $`u`$ and a dense set of tests, and approximate the ordinary tests by compact continuous ones as in §2. The same invariance with the unmarked product follows from the Gram identity. This proves (3) by strong continuity.

In particular for almost every $`\omega`$ there is an essentially bounded measurable field of operators $`C_{\omega,\lambda}`$ on $`\mathcal H`$ such that

```math
\langle C_\omega f,g\rangle
  =\int_{\mathbb R}
\langle C_{\omega,\lambda}\widehat f(\lambda),
\widehat g(\lambda)\rangle\,d\lambda.
```

Indeed Fourier transformation in $`x`$ turns all translations into multiplication by characters. A scalar operator commuting with all these characters commutes with multiplication by interval indicators by Fourier approximation, so it is multiplication by a bounded function. Apply this to the entries in a fixed countable orthonormal basis, and use the operator norm bound on rational finite linear combinations to get the stated representation with the same bound.
