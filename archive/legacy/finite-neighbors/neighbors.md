# Two tests on intervals

[Results](README.md) · [Transfer](transfer.md)

## 1. Root counts

Write $`B=B_{\delta}`$ and $`\nu=\nu_{\delta}`$. Recall $`\gamma=a/(16b)`$ and $`J_H=[\gamma H/2,2H]`$. Take $`0<\epsilon<\gamma`$. Let $`R_\epsilon`$ count roots $`x`$ with $`|s_x|\le b`$ having a distinct partner $`y`$ with

```math
|s_y-s_x-(\ell_x+\ell_y)/2|\le b\epsilon. \tag{14}
```

As in [Transfer](transfer.md), both points have labels in $`K`$. Choose the earliest such partner for each counted root. Times are distinct almost surely by pair domination. The second count $`R_*`$ uses the same root window, now requiring a distinct partner with $`|s_y-s_x|\le a/2`$.

We prove

```math
\left\langle 1_{\{H\le h\le2H\}}1_B R_\epsilon\right\rangle
  \ll \epsilon\nu+
  \left\langle1_{\{h\in J_H\}}1_B R_*\sum_i M_i\right\rangle. \tag{15}
```

The constant here and below can depend on $`a,b,C,e`$ and the ranks. It is independent of $`H,\epsilon`$ and the thresholds. In particular the inequality works also if further restrictions are imposed on the left alone.

Use (10) for the first experiment with the root test on the left in (15), requiring also that $`q`$ divide the label difference with its chosen partner. By (11)–(12) the right side in (10) bounds the left of (15) from below with factor $`1/4`$ and additive error $`o_T(1)`$. Here and throughout this section send $`T\to\infty`$ first at fixed thresholds, $`H`$ and $`\epsilon`$.

Pulling the test back, a counted root in the source must have $`|s_x|\le b`$, $`H/2\le h\le2H`$ and some partner satisfying

```math
p\mid z_y-z_x,\qquad 0<s_y-s_x\le2b,\qquad
|s_y-s_x-(\ell_x+\ell_y)/2|\le2b\epsilon. \tag{16}
```

This follows from $`1\le t\le1+\epsilon`$ and rescaling (14). For each $`p`$ let $`R(p)`$ count such source roots once each, including the source width condition. For every $`q,j'`$ the pulled test costs at most $`R(p)1_{B'}`$ with $`B'`$ the target short-vector event, because only one partner is used. In the sum weighted by $`1/A`$ over $`p`$ we may remove the exceptional set in [Transfer §2](transfer.md#2-restricting-the-tests) at cost $`o_T(1)`$. Indeed each $`R(p)`$ is bounded by counting all ordered pairs satisfying (16) in the indicated windows.

## 2. The two possibilities at the source

Where no factor is old at $`p`$, the empirical upper bound in [Lines §2](lines.md#2-estimates-on-the-actual-frame-sample) supplies a factor $`O(\nu)`$ in the $`q`$ average. Extending the source count to all ordered pairs satisfying (16) gives cost

```math
\ll\frac{\nu}A\sum_p \frac{\epsilon}p
  =\epsilon\nu.
```

Indeed the time strip for the partner at each given pair of lengths has thickness $`4b\epsilon`$. The label agreement costs $`1/p`$ under the dominating product intensity. Here the restriction $`E`$ can again cost at most a factor $`1/e`$.

Suppose instead that $`i`$ is the unique old factor at $`p`$, on the same good source set. Put $`\nu_{-i}=\prod_{j\ne i}\delta_j^{r_j}`$. The source count after the first $`q`$ average is at most $`C_1\nu_{-i}R(p)`$.

On this very sample and for the same $`p`$ use the second choice of $`q`$ in (8). All roots counted by $`R(p)`$ have a partner in (16) whose time difference now contracts to at most $`4b\gamma<a/2`$, and whose label stays in $`K`$ by the agreement. This holds for every $`j'`$. The new roots have $`|s_{x'}|\le b`$ and $`h'\in J_H`$. The fraction with $`B'`$ among these new $`q`$ choices is at least $`c_1\nu_{-i}`$. The target has $`M'_i(q)\ge1`$ throughout by persistence of the old vector.

Consequently the first average here is bounded by a constant times the second average of the pulled test counting roots in $`R_*`$ on $`\{h\in J_H\}\cap B`$, with weight $`M_i(q)`$. Extend this bound to the integral of that nonnegative test over all source samples. Sum over $`p`$ with weight $`1/A`$ and apply (10) in the second experiment. The resulting cost by (11), (13) is

```math
\ll \left\langle1_{\{h\in J_H\}}1_B R_* M_i\right\rangle
  +o_T(1).
```

The replacement in (13) uses only a first intensity at the root, even if many different partners collide after the compression. Summing over $`i`$ and letting $`T\to\infty`$ proves (15).

## 3. The uncovered length

Set $`I=[-5b,5b]`$ and

```math
U=\int_I1_{\{N=0\}},\qquad V=\int_I(N-1)_+,\qquad
L_0=\langle1_{\{h\in J_H\}}1_B U\rangle.
```

By the first intensity $`\mathbb E[N(s)\mid\mathcal I_F]=z`$. Since $`V-U=\int_I(N-1)`$, if $`z\le1+\eta`$ on $`E`$ with $`0<\eta\le1`$, then

```math
\langle1_{\{h\in J_H\}}1_B V\rangle\le L_0+O(\eta\nu). \tag{17}
```

Whenever $`U+V<b\epsilon/4`$, there is a root counted by $`R_\epsilon`$. Indeed choose an interval covering some point in $`[0,b\epsilon/2]`$. It has center in $`[-b,b]`$. With $`d`$ its right endpoint, some interval covers a point of $`[d+b\epsilon/4,d+3b\epsilon/4]`$. Its left endpoint must exceed $`d-b\epsilon`$ or the overlap would be at least $`b\epsilon`$. This gives (14). Also $`R_*\le 4V/a`$, since each interval counted there overlaps another in length at least $`a/2`$ within $`I`$, and $`N1_{\{N\ge2\}}\le2(N-1)_+`$.

For $`L\ge2`$, truncate each $`M_i`$ at $`L`$ on the right of (15). The tail costs $`O(\nu\sum_i (L^{1-r_i}+\delta_i^{r_i}))`$ by (4), since given $`(\mathcal I_F,h)`$ the expected number of all roots in $`[-b,b]`$ is at most $`2bC`$. Apply (17) to the retained terms. The left side of (15) is bounded below using the lower probability for $`B`$ from (4) and Markov's inequality for $`U+V`$ with (17). Thus

```math
\nu\ll \epsilon\nu
  +(\epsilon^{-1}+L)(L_0+\eta\nu)
  +\nu\sum_i (L^{1-r_i}+\delta_i^{r_i}). \tag{18}
```

First take $`\epsilon`$ small and $`L`$ large, then all $`\delta_i`$ sufficiently small. Finally choose $`\eta`$ small enough that (18) forces $`L_0\ge\eta\nu`$. This proves Theorem 1.

## 4. Points from the selected blocks

For [Corollary 2](README.md#1-conditional-gaps) choose $`H`$ with $`\gamma H/2>20b`$. Let $`Y`$ be the entire list of points from the selected finite blocks, including all cosets there. We claim that for $`W=[-6b,6b]\times K`$

```math
\left\langle1_{\{h\in J_H\}}1_B 1_{\{Y(W)>0\}}\right\rangle
  =o(\nu) \qquad(\max_i\delta_i\to0). \tag{19}
```

Here we use the actual recurrent cosets of Finite Frames.

Indeed apply the [common short-vector comparison](../finite-frames/windows.md#2-simultaneous-short-vectors) and the [candidate count](../finite-frames/windows.md#3-conditional-probability-of-seeing-a-member). We spell out how to use their increasing cuts. Given $`\rho>0`$, on a restriction losing at most $`\rho`$ of normalized probability retain a fixed finite initial list of cosets of $`Y`$ with remaining rate below $`\rho/(2H)`$. Impose also bounded ranks and upper and positive lower bounds on $`h\Delta_i`$ for retained cosets, with $`\Delta_i`$ their original covolumes. One can accommodate shorter lists by splitting according to the number retained. For each retained coset bound the integer and operator norm in the short-vector comparison with its own block representative. All these restrictions are invariant under (1) and exhaust by increasing the bounds.

Use the hidden-position cuts in the candidate count with omitted expected count at most $`\rho`$ in the whole centered interval of width $`h`$ and labels in $`K`$. These too are increasing invariant cuts by bounding the radius for differences in the real hidden metric and the common denominator for finite hidden coordinates. All the cuts together can be taken with loss at most $`\rho`$. On them each retained coset on $`B`$ has a nonzero vector in its ordinary lattice with unnormalized real norm $`O(\max_i\delta_i)`$, uniformly on $`J_H`$ by the comparison. For any fixed integer $`J`$, at small enough thresholds this norm is below $`1/J`$.

Each actual point in the retained hidden box gives $`J`$ distinct translated lattice candidates in a box enlarged by one in real radius, by adding the first $`J`$ multiples starting at zero. The expected count there given the finite component is bounded by a constant depending on the cuts, by the covolume formula in the candidate count. Thus the conditional probability of any point in $`W`$ is at most $`2\rho+O_{\mathrm{cuts}}(1/J)`$ on the retained part of $`B`$.

Finally the discarded part costs $`O(\rho\nu)`$ in (19), since [Finite Frames, Theorem 1](../finite-frames/README.md#1-a-product-law) gives the same Haar probability of $`B`$ on every invariant restriction of positive probability. Let $`J`$ tend to infinity and $`\rho`$ to zero after taking the upper limit in (19). This proves the claim. As the missing length of the first list is at most $`10b\,1_{\{Y(W)>0\}}`$ in a cover, (19) contradicts (2), proving the corollary.
