# THM_EFFECTIVE_COVER

[THM_EFFECTIVE_COVER](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_KEFF_BOUND]. Theorem.** For $`N\to\infty`$ let $`V_N`$ be arbitrary finite sets of distinct positive integer speeds. Suppose

```math
\Pr(\|vt\|>1/N\ \forall v\in V_N)\to0,\qquad
  \limsup_N 2k_{\mathrm{eff}}(V_N)/N\le1.504. \tag{1}
```

Then for every $`T_N\to\infty`$ there are nonempty sublists $`U_N\subset V_N`$ eventually, still almost covering at radius $`1/N`$, with

```math
\max U_N/\gcd(U_N)\le N T_N.
```

This extends [Grid Bessel §1](../../archive/legacy/grid-bessel/README.md#1-result) by removing the condition $`|V_N|\le N`$. In particular (1) includes exact coverage by any sequence with $`L(V)\to0`$ and $`\limsup 2 k_{\mathrm{eff}}(V)L(V)\le1.504`$, using $`N=\lfloor1/L(V)\rfloor`$ as scale parameter. It gives a height reduction without determining the optimal clearance.

2. **Step 2 [uses 1].** Retain only the smallest speed per center. As in [Uniform Gap Step 2](THM_W22B_UNIFORM_GAP.md), the masks are nonincreasing under divisibility of the numerator gcd. Their fractions $`\alpha_v`$ satisfy $`\sum\alpha_v=k_{\mathrm{eff}}`$. Write $`M(D)=(2/N)\sum_{v\in D}\alpha_v`$. This always refers to the original retained intervals, even on sublists. Extract along any subsequence to have convergence of $`M(V)`$.

3. **Step 3 [uses 2].** For $`j=1,2,\ldots`$ choose $`j`$ grids $`G[jN]`$ maximizing $`M`$ on their union inside $`V`$. Write $`D_j`$ for the labels contained in all families through $`j`$ taken together, i.e. the cumulative union. Take limits of all maxima $`r_j`$ and of $`M(D_j)`$ denoted by $`s_j`$. Both have the same limit by $`r_j\le s_j\le r_{j(j+1)/2}`$. Choose $`j_N\to\infty`$ sufficiently slowly and put $`S=D_{j_N}`$, $`W=V\setminus S`$ so $`M(S)\to\lim_j s_j`$. By adjoining one more grid to $`D_j`$ as in [Grid Span, Decomposition §1](../../archive/legacy/grid-span/decomposition.md#1-two-parts-of-the-list), $`W`$ satisfies (2) of Retained Pairs.

   For all pairs of steps in this countable enumeration extract so their ratio is fixed or the reduced height tends to infinity. Group by fixed ratio. On every finite prefix $`D_j`$ each group lies on one grid of length $`O_j(N)`$ by taking the gcd of the steps, and different groups have separated steps. Pass also to limits of all raw miss probabilities of $`D_j`$ and its individual groups.

4. **Step 4 [uses 3, THM_RETAINED_GRIDS].** Let $`F`$ indicate that all retained intervals of $`S`$ miss, and $`F_j`$ indicate that all raw labels of $`D_j`$ miss. Then

```math
\lim_{j\to\infty}\limsup_N\|F-F_j\|_1=0. \tag{2}
```

Indeed a retained hit in $`S`$ missing all of $`D_j`$ costs at most $`M(S\setminus D_j)`$. In the other direction a raw hit in $`D_j`$ without any retained hit in $`S`$ is covered at that same center by a label of $`W`$. Its probability tends to zero at fixed $`j`$ by [Retained Grids Step 3](THM_RETAINED_GRIDS.md), applied to the finitely many grids with the whole grid at radius $`1/N`$. The hypothesis (3) of Retained Pairs there follows from (2) of Retained Pairs by clearing bounded denominators. Hence every bounded Boolean combination of translates of $`F`$ admits the finite grid approximation used in Grid Span.

5. **Step 5 [uses 3,4].** Write $`P=\lim\int F`$, $`q=1-P`$ and $`m=\lim M(W)`$, so that

```math
m+q\le1.504.
```

Up to $`o(1)`$ all times in $`F`$ have a retained hit from $`W`$. We show $`P=0`$ by checking the inputs to [Grid Bessel §§2–3](../../archive/legacy/grid-bessel/README.md#2-saving-the-excess-in-the-nearby-time-argument). Suppose instead $`P>0`$.

6. **Step 6 [uses 3–5, THM_RETAINED_GRIDS, THM_RETAINED_SIZE].** For $`W`$ every outside first moment and shifted version in [Grid Span, Anchor](../../archive/legacy/grid-span/anchor.md) and Grid Bessel holds by Retained Grids. Indeed the observed tests approximate by (2), with the uniform second moment in Step 2 there giving errors tending to zero by Cauchy. This includes the test at nearby displacements and deterministic subintervals of bounded scaled size. In particular $`m\ge1`$ by testing $`F`$ itself.

   The same substitution suffices for [averaging at moving ends](../../archive/legacy/grid-span/averages.md#3-applying-the-first-moment). Its simultaneous approximation in length uses only the maximal inequality and separation on finite grid products, still valid by (2). Its row coefficients use restrictions of $`W`$ with the same masks, and the total weight used to freeze the width mesh is $`\sum_v |E_v|/(Nv)=M(W)/2`$, bounded, where $`E_v`$ is the set of retained numerator classes. The exceptional ends in the charging argument cost $`o(1)`$ by the enclosing second moment again.

7. **Step 7 [uses 3, THM_RETAINED_PAIRS].** The list $`W`$ satisfies the self-comparison (1) of [Retained Pairs](THM_RETAINED_PAIRS.md) by its Step 4. The only estimate summed over pairs in the nearby-time proof is [overlapping spans](../../archive/legacy/grid-span/spans.md#4-the-overlapping-spans), using Scale Mass (6) with the retained masks and a bounded variation kernel after the shorter length is factored out. This follows from Retained Pairs Step 12. The resulting bound for the integrated charges at expansions $`1<s<T`$ is still $`b^2(\log T)/2+o(1)`$, where $`b`$ is the limiting mass of the clipped lengths.

   The [packing estimate](../../archive/legacy/grid-bessel/packing.md#1-statement) also holds for these centers. Its §2 uses the same test on the shorter displacement scale, then the larger-shift estimate in Retained Pairs Step 12 for the remaining scales. Thus every summed pair error there tends to zero, replacing the per-pair unweighted error. Within-center terms use only the retained masses and the clipping lengths. The change to exact displacements after the smoothing diagonal uses the same bounds for the centered error intervals of small mass. The rest of that proof uses these scalar products and length comparisons only.

8. **Step 8 [uses 5–7].** Consequently Anchor gives $`m-1\ge bP-b^2/2`$ for every $`0<b\le m`$ by the same charging and cancellation. The lengths are clipped to total $`b`$ by continuity (or by approaching $`b`$ from below). Use $`b=P`$ to get $`M_*=m+q\ge1.5+q^2/2`$. Now use $`b=m-\mu`$ for $`\mu=53/100`$, so $`0<b<1`$. For the remaining lengths the packing estimate gives limiting inferior mean excess greater than $`e_0=461/10^5`$. Grid Bessel §2 saves this excess on the region tested at a nearby time using the shifted first moment of Step 6. Thus its (3) gives

```math
m-1\ge bP-b^2/2+(m-1)e_0/\mu.
```

As in [Grid Bessel §3](../../archive/legacy/grid-bessel/README.md#3-closing-the-estimate), completing the square yields

```math
M_*-1.5\ge e_0-\tfrac12(1+\mu-M_*+e_0/\mu)^2
  +\tfrac12(q-e_0/\mu)^2.
```

The first two terms on the right exceed the left on $`[1.5,1.504]`$, a contradiction. Thus $`P=0`$.

9. **Step 9 [uses 3,4,8]. Choosing a single group.** For each fixed $`j`$ denote the limiting raw miss probabilities of its groups by $`p_{i,j}`$ (one for an absent group). They are nonincreasing in $`j`$ and by [separation](../../archive/legacy/grid-independence/separate.md#1-phases-and-observations) the limiting miss probability of $`D_j`$ equals their product. By (2) this product tends to zero as $`j\to\infty`$.

10. **Step 10 [uses 2,3,9, THM_RETAINED_GRIDS].** We have $`\sum_i(1-p_{i,j})\le1.504`$ uniformly in $`j`$. Indeed elect separately in each group on the prefix. Summing the masses of the group winners counts the longest interval at any given center at most once except for the extra terms bounded by the sum of pairwise same-center intersections between groups. The longest lengths together cost at most $`M(V)`$. Each pairwise error tends to zero for fixed $`j`$ by Retained Grids Step 3. To check (3) of Retained Pairs there for labels on $`G'[C'N]`$ against a separated $`G`$, the intersection of $`G'[C'N]`$ with $`G r/s`$, $`r\le AN,\ s\le A`$, has size $`o(N)`$. Indeed for each $`s`$ the ratio $`sG'/G`$ still has diverging reduced height, so the number of solutions with both integer indices $`O(N)`$ is $`o(N)`$.

11. **Step 11 [uses 9,10].** Hence $`\sum_i(1-\lim_jp_{i,j})<\infty`$. If every limiting factor were positive their infinite product would be positive, contradicting Step 9. Choose a group with limiting factor zero. At each fixed prefix it lies on a single grid of length $`O_j(N)`$, so we may use increasing prefixes sufficiently slowly to get miss tending to zero while keeping reduced height $`\le NT_N`$. Along each initial subsequence this gives a further such subsequence. Minimizing miss among all nonempty sublists of the prescribed reduced height at each large $`N`$ proves Step 1.
