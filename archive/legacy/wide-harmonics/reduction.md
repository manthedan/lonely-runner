# Two upper scales in the expansion

[Theorem](README.md#1-the-result) · [Projection](projection.md)

## 1. Central terms

Use the [expansion and notation of Cut Harmonics](../cut-harmonics/expansion.md#1-the-scales), including $`d,\ell,e_i`$, $`D=H/d`$, $`M_i=U_i/(d e_i)`$, $`w_i=e_i v_i`$, $`Y_i=e_i N h_i`$, $`G_i`$, $`Z_i`$ and $`R_i=G_i-Z_i`$. Each of (3)–(6) there holds, with the useful refinement

```math
q\nu_{i,q}\lesssim h_i,\qquad
\nu_{i,q}=N^{-1}\#\{v_i\in V_i:q\mid w_i\}.
```

The arcs remain disjoint unless centered at the same fraction. Indeed the denominator cutoff is $`(Y_i/N)M_i H^\eta`$ and the half-length is $`H^\eta/(Y_i M_i)`$, so multiplying either half-length by the two allowed denominators gives at most $`\lesssim H^{2+3\eta}/N`$. As before, subtraction is made only for $`D\ge H^\gamma`$, where $`0<\gamma<\min(1/500,\kappa/100)`$ will be sufficiently small and $`0<\eta<\gamma/20`$.

The terms with three central factors give the main term of (1) with the same power error as [Expansion §2](../cut-harmonics/expansion.md#2-three-central-factors). Use any one upper-scale factor $`h_i\asymp_*H`$ to integrate in the real offset over a length $`\lesssim1/(N H D)`$ with rapid decay. At $`\ell=1`$ the intersection of the central windows still contains $`|s|\le H^{\eta/2}`$ in the common coordinate $`s/(NH^2)`$. The one upper-scale transform suffices for the extension to the real line.
For the terms with two central factors and one residual use [Expansion §3](../cut-harmonics/expansion.md#3-two-central-factors), naming an upper scale among the two central factors for the integration in the offset. Such a scale always exists. At $`q\ge H^{1-\lambda}`$ apply the grid exclusion to a central role among 1 and 2. It need not be the role used to integrate. The reduced numerator sum is $`\lesssim D`$ since $`(q,w_i)\lesssim1`$ on the remaining role. At $`q<H^{1-\lambda}`$ the cost $`\lesssim q`$ uses [Wiener Cubics (3)](../wiener-cubics/mixed.md#2-a-residue-sum-with-the-origin-removed), whose estimate for the nonzero differences holds with any ratio of the label scales. A zero difference requires $`q\mid w_i`$, hence $`q\lesssim1`$. Its contribution outside the subtraction window is negligible by Poisson summation there, also at the smaller label scale since $`M_i\gtrsim H^\gamma`$. The bounds after integration and summation are unchanged.

## 2. Residual terms

Use [the remaining estimates (8)–(11)](../cut-harmonics/residual.md) with the following changes. From now on fix the separate weights in each list, so the pair gcd condition on the average will no longer be needed.

* In (8) use $`\sum_q q\nu_{i,q}^2\lesssim h_i\rho_i`$ for $`\rho_i=|V_i|/N`$, and integrate the squared central envelope on the scale $`1/(Y_i M_i)`$. It gives

```math
\|G_i\|_2^2+\|Z_i\|_2^2+\|R_i\|_2^2
  \lesssim \rho_i D/N. \tag{3}
```

* For $`D\ge H^\gamma`$ the same (9) applies to the products with at least two residuals. Indeed both [Cluster Planes Corollary 4](../cluster-planes/residual.md#2-products-of-three-residuals) and [Axial Counts Corollary 2](../axial-counts/products.md#1-setting-and-conclusion) allow different $`h_i\ge1`$. For the shorter scales use the auxiliary subtraction in [§2 there](../cut-harmonics/residual.md#2-short-scales), splitting its squared envelope for $`i=1,2`$ at $`q=h_i H^{-\lambda}`$ instead of $`H^{1-\lambda}`$. Below the split $`q\nu_{i,q}\le h_i H^{-\lambda}`$. At and above it the length of the grid of multiples is $`\lesssim N H^\lambda`$, and the exclusion gives $`\nu_{i,q}\le H^{-\kappa/2}`$. Since $`q\lesssim h_i H^{2\gamma}`$ this gives the same saving. In particular for each fixed $`\beta>0`$ we have some $`\delta>0`$ with

```math
\int_{\max(|R_1|,|R_2|,|G_3|)\ge H^\beta}
|R_1R_2G_3|\ll H^{-\delta}D/N \tag{4}
```

at every scale. This estimate applies also replacing $`G_3`$ by $`R_3`$ or $`Z_3`$.

* In [the bounded central estimate (10)](../cut-harmonics/residual.md#3-a-bounded-central-term-and-a-residual) use the scale $`h_j`$ of the central label list. The denominators and distances satisfy $`q\lesssim h_j D`$ and $`|\theta|\lesssim1/(N h_j D)`$. Thus a nonnegligible simultaneous event still has assignment ratio $`\gtrsim1`$.
  The second fraction from [Common Steps Theorem 1](../common-steps/README.md#1-statements), with denominator $`q'\asymp_*gD`$ and $`g\lesssim H`$, must agree with the first. Indeed $`q q'`$ times the sum of the two distance bounds is $`\lesssim H D/N`$. Its distance $`\asymp_*1/(N q')`$ forces $`q=q'\asymp_*h_jD`$ and $`g\asymp_* h_j`$. The count of $`\gtrsim N`$ labels divisible by $`g`$ again violates the grid exclusion in role $`j`$.

Thus it remains to show that for some fixed $`\delta>0`$,

```math
\left|\sum_\ell\frac{\alpha_\ell}d\frac ND
\int R_1 R_2 G_3\right|\ll H^{-\delta}. \tag{5}
```

## 3. The individual cutoffs

Use [Cut Harmonics (12)–(13)](../cut-harmonics/cutoffs.md#1-a-simultaneous-estimate) in any role with a short grid exclusion. The only scale change needed for that proof is the bound on central terms for a translated piece as in its display (A). It becomes

```math
q\nu_q\lesssim e_i (b,g) H^\lambda+q/N
  \lesssim h_i H^{-\kappa/3}.
```

Indeed $`(b,g)\le h_i H^{-\kappa/2}`$ and $`q\lesssim h_i D H^\eta`$. The improvement over (3) follows, using the real integration scale $`1/(Y_i M_i)`$ as before. The estimates on a single progression and on the remainder in that proof already have $`1\le h_i\lesssim H`$ and the comparison $`h_i M_i\le N^{1-\epsilon'}`$ for some fixed $`\epsilon'>0`$. Thus the full statement with its order of parameters holds here.
If all three roles have grid exclusions with a common positive exponent, replace $`G_3`$ in (5) by $`R_3`$ using §2. Now [recombination](../cut-harmonics/recombine.md) proves (5) without further changes. The individual cutoffs are on fixed partitions, unaltered by the divisor index. The exceptional pairs use only the common upper bound on the original multiplier scales. The Sobolev estimate in each $`d`$ band on $`G_1`$ still uses (3) with the profile and its scale derivative, and the corresponding bound on the central part uses the square estimate above with $`Y_1`$ unchanged across the band. This proves (1) in that case.

It remains to treat the grid case (2), for which we will bound each integral in (5) by $`\ll H^{-\delta}D/N`$ in absolute value before summing using $`\sum_\ell|\alpha_\ell|/d\lesssim1`$.
