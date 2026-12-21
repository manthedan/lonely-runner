# Reduction to three remaining factors

[Main theorem](README.md#1-the-result) · [Expansion](expansion.md)

Keep the notation of Expansion. For the next estimates treat each $`\ell`$ separately, with the separate weights fixed. We use

```math
\|G_i\|_2^2+\|Z_i\|_2^2+\|R_i\|_2^2\lesssim \rho_i D/N,\qquad
\rho_i=|V_i|/N. \tag{8}
```

For $`G_i`$ this follows by Parseval and the divisor bound at nonzero frequencies. For $`Z_i`$ use (6), integrating over $`s`$ and summing over reduced numerators and denominators, with

```math
\sum_q q\nu_{i,q}^2\lesssim H\rho_i.
```

Throughout we may work with sublists, using their own sizes for $`\rho_i`$.

## 1. The high levels

For $`D\ge H^\gamma`$ let $`W`$ be any of the four products in (7). Write $`\Lambda`$ for the largest absolute value among its three factors. For each fixed $`\beta>0`$ there is a fixed $`\delta>0`$ such that

```math
\int_{\Lambda\ge H^\beta}|W|\,du
  \ll H^{-\delta}D/N. \tag{9}
```

Indeed [Cluster Planes Corollary 4](../cluster-planes/residual.md#2-products-of-three-residuals) applies to three residuals. For two residuals and one central factor use [Axial Counts Corollary 2](../axial-counts/products.md#1-setting-and-conclusion). In either case failure would force a common progression (1) with volume $`\lesssim N`$ carrying $`\gtrsim N`$ labels from each scaled list, impossible by [Expansion §1](expansion.md#1-the-scales).

We detail the scale convention in this use and below. Choose a common $`H'\ge H`$ with $`H'\asymp_*H`$ bounding all the $`M_i`$ and $`Y_i/N`$. Then $`N\ge(H')^{1/\alpha}`$ eventually by the strict margin in $`\alpha_0`$. The upper bound on $`N`$ by a fixed power of $`H'`$ persists. Take $`\max_i M_i\asymp_*D`$ as the upper multiplier bound in those results and a lower exponent at most $`\gamma/2`$. The upper cutoff in (5) uses $`H^\eta`$ instead of $`(H')^\eta`$. One may directly keep $`H^\eta`$ in the cited proofs. The residual cube uses that the cutoff covers all centers seen at subpower offsets with denominator $`\lesssim (Y_i/N)M_i`$, and that the arcs are disjoint. The central square and residue bound only need the power savings from the inequalities $`q>(Y_i/N)M_i H^\eta`$ or $`|s|>H^\eta`$ for the omitted zero differences. All these estimates hold with the present cutoff. The exponent on the high levels may be decreased by any fixed factor to meet the cited conventions.

We also use (9) for $`W=R_1R_2 G_3`$, with $`\Lambda`$ defined from these three factors. Indeed split the last factor into $`R_3,Z_3`$. If either first factor is high, (9) applies directly. Otherwise use twice the larger of $`|R_3|,|Z_3|`$, which is at least $`H^\beta/2`$ on the remaining event.

## 2. Short scales

When $`D<H^\gamma`$ the only product is $`G_1G_2G_3`$. This also satisfies (9) with the corresponding maximum. Otherwise, passing to a subsequence with $`[D]=\lim\log_H D`$, necessarily $`[D]\ge\beta`$ by the pointwise bounds $`|G_i|\lesssim D`$.

On this subsequence temporarily make the subtraction (5) in each role with an auxiliary fixed exponent $`0<\eta'<\min(\gamma,\beta/20)`$, writing $`R_i', Z_i'`$ for its parts. The argument of §1 gives (9) for $`R_1'R_2'G_3`$. Moreover for $`i=1,2`$,

```math
\|Z_i'\|_2^2\lesssim H^{-\lambda} D/N,\qquad
\lambda=\min(1/100,\kappa/10).
```

Indeed for $`q\le H^{1-\lambda}`$ use $`q\nu_{i,q}\le H^{1-\lambda}`$. For larger denominators within the cutoff use $`\nu_{i,q}\le H^{-\kappa/2}`$ and $`q\lesssim H^{1+2\gamma}`$. This improves the estimate of (8) by the indicated power. As $`\gamma<\kappa/100`$ this argument works for all fixed $`\kappa`$.

The absolute integral of each product containing $`Z_i'`$ in either of the first two positions and with remaining factors of type $`G,R',Z'`$ is thus

```math
\lesssim H^{\gamma-\lambda/2}D/N.
```

Here we use (8) on one remaining factor and the pointwise bound $`\lesssim D`$ on the other. Here $`\gamma<\lambda/4`$. In the high part of $`G_1G_2G_3`$, bound each of the first two factors by twice the larger of its two parts. The largest among these chosen factors and $`G_3`$ is at least $`H^\beta/2`$, so the preceding estimates give a power saving. This proves (9) on the short scales.

## 3. A bounded central term and a residual

Suppose role $`j`$ satisfies the first exclusion in the Main Theorem, allowing also a smaller fixed exponent than $`\kappa`$. We claim for any other role $`i`$,

```math
\Pr\{\min(|Z_j|,|R_i|)\ge H^{-c}\}\ll H^{-c} D/N \tag{10}
```

for some fixed $`c>0`$.

It suffices to treat $`D\ge H^\gamma`$. Otherwise there is no central term. If the assertion failed, we would have $`|Z_j|,|R_i|\gtrsim1`$ on a set $`S`$ of measure $`\gtrsim D/N`$. By (6), the times in $`S`$ are within $`\lesssim1/(N H D)`$ of reduced fractions of denominator

```math
q\lesssim H D,\qquad \nu_{j,q}\gtrsim1/D.
```

There are $`\lesssim D`$ such denominators, giving total cost $`\lesssim D/N`$ when each radius is multiplied by its denominator and the results summed. Thus $`S`$ has assignment ratio $`\gtrsim1`$ in the sense of [Common Steps](../common-steps/README.md#1-statements).

Apply Theorem 1 there to the single residual in role $`i`$. The scale change to $`H'`$ from §1 causes no issue. Indeed enlarging the cutoff of (5) from $`H^\eta`$ to $`(H')^\eta`$ changes the central sum pointwise by $`O(H^{-\eta+o(1)})`$ by (6) at every newly covered point, and $`M_i\ge(H')^{\gamma/2}`$ eventually.

Consequently on a subset of measure $`\gtrsim D/N`$ we have a second reduced fraction of denominator $`q'\asymp_* gD`$ divisible by a fixed $`g\lesssim H`$, at distance $`\asymp_*1/(N q')`$. The two fractions must agree since the sum of the distance bounds times $`qq'`$ is $`\lesssim H D/N=o(1)`$. Thus $`q=q'\asymp_* H D`$ by the two distance comparisons, and $`g\asymp_*H`$. Each such denominator accounts for measure $`\lesssim1/N`$, so there are $`\gtrsim D`$ of them. Counting the labels divisible by these denominators, each with at most subpower multiplicity, gives $`\gtrsim N`$ labels of role $`j`$ divisible by $`g`$. This contradicts the grid exclusion and proves (10).

It follows that any product in (7) with this $`Z_j`$ has absolute integral $`\ll H^{-\delta}D/N`$ for some fixed $`\delta>0`$. Use (9) at $`\beta<c/5`$. Below that level, bound the product by $`H^{3\beta}`$ on the event of (10), and outside use the small factor and (8) on the other two.

## 4. What remains

By (3), to prove (2) it now suffices to show

```math
\left|\sum_\ell \frac{\alpha_\ell}d\,\frac N D
\int_{\mathbb T} R_1 R_2 G_3\,du\right|\ll H^{-\delta} \tag{11}
```

for some fixed $`\delta>0`$, uniformly in the separate weights. When the third role also has a grid exclusion with some fixed positive exponent, we may replace $`G_3`$ here by $`R_3`$. This is the case for [recombination](recombine.md).
