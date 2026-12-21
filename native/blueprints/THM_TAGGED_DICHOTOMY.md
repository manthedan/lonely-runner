# THM_TAGGED_DICHOTOMY

AI-assisted proof for independent review.

[Card](../claims.jsonl) · [Rational Products, notation and assertion](../../archive/legacy/rational-products/README.md#1-statement)

1. **[THM_TAGGED_ENDPOINT_INPUT]** Use $`\alpha,\beta,\omega`$ of the card. Set

```math
\Delta=1-\alpha-\beta,\quad e=\Delta/8,\quad
0<u_0<\min(\omega,\Delta/1000,\alpha/10,(1-2\alpha)/10),\\
v=1+\beta-\alpha+2u_0,\quad t_*=1-\alpha-u_0,\quad g_*=\beta+\Delta/10.
```

Write $`\lesssim`$ for $`N^{o(1)}`$ losses. All prime exponents are fixed with sum $`0<u\le u_0`$ before the diagonal in Step 6. The key parameters obey $`2t_*>v,\ v-g_*<t_*,\ g_*<t_*`$.

2. **[1]** In [Product Branches](../../archive/legacy/product-branches/README.md#1-branches-and-points) use $`u_0,t_*,v,g_*`$ in place of $`.001,.62,1.003,.4`$ throughout. [Moments](../../archive/legacy/product-branches/moments.md) (6) still applies by its identical dyadic estimate $`R^2+N^{v-2\gamma}`$ at content exponent $`\gamma\le g_*`$. For any subset of total exponent $`s>0`$, use greatest even $`\ell\le(v-2\gamma)/(2s)`$. For population $`\ge N^{t_*+o(1)}`$, replace $`.77`$ by $`1-2e`$ in (7)–(8), since

```math
v-\gamma-t_* \le (1-2e)((v-2\gamma)/2-2s) < (1-2e)\ell s.
```

Indeed $`t_*-v/2-2s\ge\Delta/2-4u_0`$ and $`v<2`$. The independent-symbol estimate (9) is unchanged.

3. **[2]** In [Counting](../../archive/legacy/product-branches/count.md), (10) holds since the line bound $`N^{g_*+o(1)}`$ is negligible. In the notation there with block exponent $`s`$ and growth $`b`$, (11) becomes

```math
2\rho\le 2b+(1-2e)s+\max(0,\rho-s,2b-s-d_*).
```

If there are at least two positions then $`b\ge s/2`$, giving $`\rho\le2b-es`$ in each case. For a single position and $`\rho>b`$ the distinct-prime estimate (12) gives $`\rho\le2b-2es`$. Inducting as in §4 gives $`\rho_S\le(2-e)\theta_S`$, improved to $`\rho_S\le\theta_S`$ if $`\theta_S\le e\min_{i\in S}d_i`$.

4. **[3]** The incompatibility of Product Branches (4) remains valid. [Freezing](../../archive/legacy/product-branches/freeze.md) gives $`a\le(1-e/4)u_C`$. In §2 use $`E_J\ge e\theta_J`$; in §3 the new (7) forces $`[U'/T]\ge e u_J`$, contradicting $`\theta_C<(e/4)u_C`$ when $`u_J\ge a>(1-e/4)u_C`$. In [Intervals](../../archive/legacy/product-branches/intervals.md) §1 target $`ed/4<u_S-a<ed/2`$, with $`d`$ the minimum scale in $`S`$. The improved estimate of Step 3 forces $`a_S>0`$ by $`\rho_S>u_S-a`$. Hence $`a_S\ge2e\theta_S>e^2d/2`$. Reserve lengths $`\le e^2d/4`$ can be appended maintaining positivity, and a reserve of total $`>2D_0/e`$ suffices before appending all other lengths $`\le 2D_0`$.

5. **[4]** Explicitly before common rescaling take $`G=\lceil1000/(e\delta_0)\rceil`$ groups, rich threshold $`r=e\delta_0/10^4`$, integers $`m_1>10^{15}/(e r^3)`$ and $`m_{i+1}=\lceil10m_i/e^2\rceil`$. In each group use $`m_i`$ disjoint intervals in $`(1,1+e/100)/m_i`$ separated by at least $`e/(200m_i^2)`$. As in §2 there, total nonrich mass is $`<1`$, $`a\ge1000/e`$ and $`u_C-a\ge250`$ in these units. Use penultimate rich group $`i`$, $`d=1/m_i`$ as lower bound on the scales used, $`D_0=1/m_1`$, last rich group for reserve. If group $`i`$ retains mass $`H`$, earlier groups can reach $`a-H/2`$ from below within $`2D_0`$. The remaining sum sought to hit $`a+3ed/8`$ lies in $`[.49H,.51H]`$. As in that proof the middle-third cardinality sum ranges overlap: for $`m\ge r m_i/2`$ retained positions, spread at each such cardinality is at least $`2m^2 e/(1800m_i^2)>2d`$ and steps are at most $`ed/100`$. This gives Step 4's forbidden transition.

6. **[1]** Use [Product Residuals, Reduction](../../archive/legacy/product-residuals/reduction.md) and [Rational Products, Diagonal](../../archive/legacy/rational-products/diagonal.md). The central envelopes (4) have disjoint arcs by $`Y P N^{2\tau}/N^2`$ power-small and Poisson tails use $`u+\tau<\alpha`$. The absolute multiplier estimate [Transverse Products (6)](../../archive/legacy/transverse-products/levels.md#1-a-weak-square-bound) uses $`P^2B^2/N`$ power-small through $`B\lesssim N^u`$. These are all scale restrictions in those reductions. It remains first to prove Diagonal (4) for some $`\delta>0`$ and all sufficiently small $`u`$, independently of the number of positions. Suppose it fails. Take its diagonal $`u\to0`$, $`D=N^u=N^{o(1)}`$ with Diagonal (5) holding up to $`D^{o(1)}`$ losses. Include the divisor bounds for every fixed polynomial relative even to the smallest prime scale, $`\log N`$, all individual subpower allowances and the constants in the moment bounds, successively on this diagonal. We use $`\ll_D`$ for $`D^{o(1)}`$ losses.

7. **[6]** Suppose a positive fraction of the set in Diagonal (5) has assignment saving (6) there. Apply [Product Residuals, Transverse](../../archive/legacy/product-residuals/transverse.md) §§2–3 up to (16). Use §2 in roles 1 and 2, including all subproducts. The only inputs are the assignment bound in measure, the divisor bound $`q c_q\le Y_i`$ and the raw tail. Its single-center error summed over products stays negligible since $`D=N^{o(1)}`$. Hence discard central subtractions in both roles. In particular on a set of measure $`\gg_D P/N`$ there are $`L`$ products per point with

```math
|\widetilde B_d|\gg_D1,\qquad |G_1(dt;P_1/d)|\gg_D 1/L.
```

Here and below the degree $`L`$ allows $`D^{o(1)}`$ factors. Use the displayed full sums and the upper bound on $`\sum |H_d|`$ from Diagonal (5). Partition the prime ranges dyadically at cost $`\ll_D1`$ on the main diagonal, keeping common individual bins and $`\gg_D L`$ products. Freeze one multiplier sign and a dyadic number $`J`$ of terms $`d\mid m`$, $`|m|\asymp P_1`$, in the first sum with

```math
|F_1(mt)|\gg_D 1/(J L).
```

Indeed dyadically sum absolute values within each product, discarding terms below $`N^{-10}`$, then pigeonhole over products and points. There are $`\asymp_D H=J L`$ distinct retained multipliers per point by the divisor bound.

8. **[7, THM_PAIRED_PEAKS_INPUT]** Use $`X=YP,\ K=YP^2/N`$. The occupied $`1/Y`$ bins of $`mt`$ number $`\ll_D (Y/N)H^2`$ by Parseval and the same bound for $`F'_1/Y`$ with the interval Sobolev inequality. If $`H=N^{o(1)}`$, remove points supporting chosen multipliers of ratio height $`\ge N^b`$ for each fixed $`b>0`$, using Paired Peaks with polynomial heights and both tests $`F_1`$ with the selected sign. The cost saves a power against $`P/N`$ for each fixed $`b`$. Send $`b`$ slowly to zero. There are $`\ll_D K`$ occupied cells of length $`1/X`$: with $`J_0`$ separated points chosen from them the projection square gives

```math
J_0^2 H^2\ll_D (Y/N)H^2 J_0 P^2(1+J_0/Y).
```

This uses the weighted projection proof in Branch Transport Step 2 with the zero frequency kept. Absorb since $`P^2/N`$ saves a power. As after Transverse (16), choose $`\gg_D K`$ separated samples from cells each containing $`\gg_D1/X`$ measure to inherit assignment.

9. **[8, THM_FACTOR_SAMPLES]** Apply [Factor Samples](THM_FACTOR_SAMPLES.md) with $`M=P`$, taking absolute values of the chosen multipliers. One has $`KM/X=P^2/N`$ and $`K^3/(X^2M^4)=Y/N^3`$, both power-small. The dyadic scales of Step 7 have product $`D^{1+o(1)}`$ and disjoint pools. Hence $`L\ll_D1`$.

10. **[2,7,9]** Finish Transverse §§3–5 with the new parameters. Indeed $`dt`$ now occupies $`\ll_D K/D^2`$ bins by the first projection step in Factor Samples, yielding one with $`\gg_D D^2`$ distinct $`(d,j)`$ by spacing. Formula (17) uses $`P_2`$, and (15) is still available. The points lie in an ellipse of area $`\lesssim N^{1+\beta-\alpha+u}\le N^v`$. Omit content bands above $`N^{g_*}`$: in dimension two they cost $`\lesssim N^{v-g_*}`$ by area with multiplicities, negligible against $`N/P`$, and on a line use §2 of Transverse. At retained content the population in the selected band is $`\asymp_D ND/P`$ by (18) and its pointwise upper bound. Use Step 2 at exponent $`u`$ before taking the diagonal. The bound for the squared average in (18) is $`\ll_D D^{1-2e}D`$ by (19), contradicting $`\gg_D D^2`$. This proves that the assignment saving of Step 7 is impossible.

11. **[10]** Thus Diagonal §§2–3 supply its (7), a common denominator band. For the natural-cell estimate one may take $`Y_3\gtrsim N`$ as there by the square bound with the actual number of labels: in (4) of Reduction use $`\sum_q c_q\lesssim|V_3|`$. Now apply [Ordinary](../../archive/legacy/rational-products/ordinary.md), with the following range verification replacing its stated parameter check. Its natural-cell and overlap estimates use $`P/N`$ power-small, Parseval and the envelopes in Step 6. For the unweighted notation in the proof, keep the original complex bounded coefficients. All applications of the ordinary alternatives in [Common Steps §1](../../archive/legacy/common-steps/steps.md#1-one-role) and Ordinary §3 use the scales in [Power Heights, Projection §§2–4](../../archive/legacy/power-heights/projection.md#2-reduction-to-a-single-band), before the final progression exclusion. They require only polynomial height, $`K_i=(Y_i/N)P_i^2=o(Y_i)`$ by a power and $`4j\rho<1-2\alpha`$ for a fixed $`j`$ chosen after fixing a positive exponent of the remaining multiplier length. The first role or second role in use likewise has $`Y_i\gtrsim N`$ by the square bound. Thus one may normalize to $`\min(N,\lfloor Y_i\rfloor)`$ as in Ordinary. All complex weights, the Möbius restriction (11) and subpower changes of denominator are exactly those in the cited argument, with Cauchy and completion using absolute coefficient bounds and count on multiples. No bound comparing $`Y_i/N`$ to $`P`$ is needed. This gives (8)–(12) of Ordinary.

12. **[11]** In [Square](../../archive/legacy/rational-products/square.md), $`S\lesssim N^\beta`$, and $`r\asymp_* S`$ throughout (14). Thus distinct reduced fractions are separated by at least $`S^{-2}N^{-o(1)}`$. In (16) truncate $`|w|`$ at $`B N^{(1-\beta)/3}`$; the widths in the argument of $`F`$ are still $`o(S^{-2}N^{-o(1)})`$ by a power. The support truncations and trace use only polynomial heights and the grid exclusion. In [Ratios §2](../../archive/legacy/rational-products/ratios.md#2-ratios-and-branches), $`s`$ is within $`\lesssim1/(N S)`$ of its fraction, since the assigned radius is $`\asymp_*1/(NPS)`$. This gives the same uniqueness at $`r\asymp_* S`$. The remaining sum uses $`P/N=o(1)`$ and the diagonal divisor bounds. Its contradiction proves Diagonal (4).

13. **[5,6,12]** Use the intervals of Step 5 at $`\delta_0=\delta/2`$, shrinking $`\delta`$ below one. Apply [Projection](../../archive/legacy/product-residuals/projection.md) and [Branches](../../archive/legacy/product-residuals/branches.md) of Product Residuals. In the first two sections use $`g_*`$ for maximum content exponent, $`t_*`$ for the population threshold, $`v`$ for area exponent. The two-dimensional large-content bound is $`\lesssim N^{v-g_*}`$ and two independent primitive vectors in the ellipse scaled by $`N^{-t_*}`$ are impossible as $`2t_*>v`$. The retained line multiplicities are negligible since $`g_*<t_*`$. The weak-square estimate at (25) holds by Step 6. At (31) the required multiplier exponent belongs to $`[\alpha-u_0,\alpha]`$, within the specified joint exclusion. All other degree comparisons use the same (20)–(32), with $`[K]=\beta+2\alpha`$ kept symbolic. Hence the simultaneous inequalities (5) of Product Branches follow, contradicting Steps 2–5. The per-product unit variant uses the unchanged independent color selection in Reduction §1.
