# THM_FINITE_ATLAS

[THM_FINITE_ATLAS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_FINITE_ATLAS].** Fix a finite list $`V`$ of distinct positive integers, scale $`N`$, positive rational $`g`$ and integer $`B\ge3`$. For $`v\in V`$ write $`v/g=m/b`$ reduced. Use denominator layers $`b\le B`$, intervals

```math
I=[j/B!,(j+1)/B!),\quad 1\le j< B\cdot B!,
```

and valuation vectors $`z(m)=(\min(\nu_p(m),B))_{p\le B}`$ over the primes. Write $`h(z)`$ for the law of this vector under Haar on $`K=\widehat{\mathbb Z}`$, the product of the truncated geometric laws $`h_p`$. For each cell $`(b,I)`$ put

```math
A_{b,I}(z)=\frac{\#\{v:\operatorname{den}(v/g)=b,\ m/N\in I,\ z(m)=z\}}{N h(z)}.
```

All denominators here are positive. With $`\Pi_B`$ the finite probability polytope of couplings with individual marginals $`h_p`$, set

```math
D_B(V,g,N)=\sum_{b,I}\max_{\pi\in\Pi_B}\sum_z\pi(z) A_{b,I}(z).
```

This is a finite rational linear program for any height. Each summand uses its own coupling.

2. **Step 2 [uses 1].** For each cell, take any two different primes $`p,q\le B`$, two distinct entries at each of these coordinates, and fix all other coordinates. Let $`\Delta_B(V,g,N)`$ be the largest absolute alternating sum of $`A_{b,I}`$ on any such four corners. Put $`t_B=\#\{p\le B\}`$ and $`n_B=B(B\cdot B!-1)`$. Then

```math
D_B(V,g,N)\le |V|/N+n_B t_B(t_B-1)\Delta_B(V,g,N). \tag{1}
```

Indeed compare each table to its additive interpolation from the origin and coordinate axes. Enter the coordinates successively from zero. The $`i`$th increment differs from its axis value by at most $`(i-1)\Delta_B`$, by changing one previous coordinate at a time. The interpolation has the same integral under all couplings. Thus the improvement over $`h`$ is at most $`t_B(t_B-1)\Delta_B`$ in each cell. Summing the $`h`$ term counts only retained labels.

3. **Step 3 [uses 1–2]. Main statement.** Set $`\beta=94/125`$, $`c_*=3873307/5045040`$. Call a positive integer $`g`$ an anchor at $`C`$ if $`|V\cap g[CN]|\ge N/3`$, with integer parts understood. For every rational $`c\in(\beta,c_*)`$ there is $`C_0<\infty`$ such that for each $`C\ge C_0`$, integer $`R\ge1`$, there are $`B,N_0`$ and $`\delta>0`$ with the following property. Suppose

```math
N\ge N_0,\qquad |V|\le\beta N,\qquad p_N(V)\le\delta.
```

There is an anchor at $`C`$. For **every** such anchor and every $`1\le a,d\le R`$,

```math
D_B(V,ag/d,N)\ge c,\qquad
\Delta_B(V,ag/d,N)\ge\frac{c-\beta}{n_B t_B(t_B-1)}. \tag{2}
```

Moreover for any two anchors the reduced numerator and denominator of their ratio are at most $`B`$. Constants are existential. No restriction on arithmetic energy, height or the number of outlying labels is imposed.

4. **Step 4 [uses 1, THM_RATIONAL_DILATIONS]. Finite approximation.** Let $`f`$ be the horizontal profile in [Rational Dilations](THM_RATIONAL_DILATIONS.md) and put $`F_b(x,J)=1_{(b,J)=1} f(x/b,J/b)`$. Use the continuous analogue $`D_B(f)`$ with the counts divided by $`N`$ replaced by integrals of $`F_b(x,J)`$ over $`x\in I,\ z(J)=z`$. Then

```math
D_B(f)\ \uparrow\ \sum_{b\ge1}\mathcal M(F_b), \tag{3}
```

even allowing an infinite limit. To lift a finite coupling use independent conditional product-law tails given the finite coordinates. This preserves every individual geometric marginal and gives a density against the full product law. These tests are nested as $`B`$ increases, by refinement and projection. They apply independently in each interval and layer.

5. **Step 5 [uses 4].** For the reverse bound first take finitely many layers and restrict to a compact dyadic interval of positions with positive lower endpoint. In each layer any eligible measurable coupling gives an integrable density on this interval times the infinite valuation space, relative to Lebesgue times the product law. Absolute continuity follows by disintegration. Average this density on the finite cells in Step 4, eventually refining the endpoints. The averages are still eligible by the fixed marginals and agree with the lifted finite couplings. They converge in $`L^1`$ by the refining martingale theorem, since all coordinates and positions are recovered. The unit-averaged profiles are bounded by one. Take the suprema and exhaust both cutoffs to obtain (3). Also $`D_B`$ is nondecreasing on finite lists separately in $`B`$ and in the inclusion of labels, by the same lifting and nonnegative weights.

6. **Step 6 [uses THM_ADELIC_ATLAS, INPUT_GRID_BESSEL, THM_ADELIC_FRONTIER].** Given any sequence with $`N\to\infty,\ |V|\le\beta N,\ p_N(V)\to0`$, extract the atlas of [Atlas Step 2](THM_ADELIC_ATLAS.md). By the first part of [Frontier Step 2](THM_ADELIC_FRONTIER.md), some chart sublist $`U`$ is rationally tight at steps $`G_N`$ and has $`p_N(U)\to0`$. That part needs just [Grid Bessel §1](../../archive/legacy/grid-bessel/README.md#1-result), applicable since $`k_{\mathrm{eff}}\le |V|`$, and no minimizing hypothesis. By the union bound $`\liminf |U|/N\ge1/2`$. A fixed compact aperture in this chart contains more than $`N/3`$ labels eventually and fits one grid of length $`C'N`$ with integral step, by Atlas Step 2. Thus some absolute $`C_0`$ works for existence of anchors with large $`N`$ and small miss. Otherwise take a sequence having no anchor at lengths $`jN`$ with $`N\ge j`$, $`p_N\le1/j`$.

7. **Step 7 [uses 6].** At fixed $`C`$ any sequence of anchors satisfies $`|U\cap g[CN]|\ge (1/3+1/2-\beta-o(1))N`$. On a further subsequence $`g/G_N`$ is a fixed rational. Indeed otherwise a subsequence of unbounded reduced heights contradicts the negligible intersection of separated compact apertures in Atlas Step 2 and tightness of $`U`$. This applies simultaneously to any two sequences of anchors, hence their ratios have uniformly bounded reduced heights for large $`N`$ and small miss by contradiction.

8. **Step 8 [uses 3–7, THM_SOLENOID_REALIZATION, THM_RATIONAL_DILATIONS].** If the first inequality in (2) fails for arbitrarily large $`B`$ with $`N\to\infty`$ and $`p_N\to0`$, fix $`a,d`$ after extraction and use Step 7. Then $`U`$ is rationally tight at $`ag/d`$. Multiply all speeds of $`U`$ by $`d`$ and use integer steps $`ag`$, leaving the ratios and uniform-time miss unchanged. By [Solenoid Realization](THM_SOLENOID_REALIZATION.md) extract a zero-miss table. Its profile is the weak horizontal limit in this chart. For each fixed layer $`b`$, $`J\mapsto J/b`$ with $`(J,b)=1`$ parametrizes exactly the adèles of denominator $`b`$, and the paired scaling $`(x,J)\mapsto(x/b,J/b)`$ has modulus one. Thus every fixed finite cell of the sublist converges to the integral in Step 4, using clopen residue tests and null real boundaries. By continuity of finite maxima over compact polytopes and Step 5,

```math
D_j(f)\le c\qquad\text{for every fixed }j\ge3.
```

But (3) and Rational Dilations give $`\sup_j D_j(f)\ge c_*>c`$. This proves the first inequality. Enlarge $`B`$ to absorb the ratio bound, then use (1).

9. **Step 9 [uses 2–3].** In particular at unrestricted heights any sequence with $`|V|\le\beta N`$ and $`p_N(V)\to0`$ must have a fixed nonzero rectangle discrepancy along a subsequence at any chosen anchors at $`C`$. This is a discrepancy of the original integer list, including all additional labels in its cells. For clearance, take $`N=\lceil k/\beta\rceil`$ for $`k=|V|`$. If the anchor condition or (2) fails at this $`N`$ with the constants of Step 3 for all large $`k`$, then $`p_N>\delta`$ and $`L(V)>1/N`$, hence $`\liminf kL(V)\ge\beta`$. This criterion does not yet exclude lists satisfying every test.

10. **Step 10 [uses 1–3]. Finite tests.** Anchors can be enumerated as the integral quotients $`v/m`$ with $`1\le m\le CN`$, independently of the largest speed in the count of candidates. The shared oracle addition `finite_atlas_two_primes` computes both statistics at $`B=3,4`$. It starts each transportation problem at the product law and improves on positive residual cycles. Each pivot preserves margins and increases cost strictly on a fixed rational mesh, so this terminates. With no positive cycle the longest-path potentials give a dual attaining the final cost, checked by `verify_lp_dual_exact`. The executable tests both refinements and sublists on all canonical inputs at six rational steps, rescales by seven and also checks an exact complete period in every cell of the first layer at $`B=3`$. These finite levels test the definitions, without any claim that they suffice in (2).
