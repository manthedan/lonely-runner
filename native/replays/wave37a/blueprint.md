# Wave 37A · Path A2 · Two-time multiplicity

1. **Arithmetic statement (THM_W37A_BURST_BRIDGE).** For every sequence of sets of at most $`N`$ distinct positive integers, let $`N\to\infty`$ and assume for each fixed $`C>0`$
   
```math
\sup_{g\ge1}|V\cap g[1,\lfloor CN\rfloor]|=o(N)
```

   with integral steps and indices. For uniform circle time $`t`$, let $`Z`$ count distinct fractions $`a/v\pmod 1`$ with $`v\in V`$ and circle distance to $`t`$ at most $`1/(Nv)`$. Define OBJ_W37A_BURST by

```math
T(j)=((j-1)(j-4)+2)1_{j\ge5},\qquad Q_N=\mathbb E T(Z).
```

   If $`\limsup Q_N\le1/8`$, then $`\liminf p_N(V)>0`$. If the sparsity assumption holds also for **all translates**, it suffices that $`\limsup Q_N<1/3`$. Thus eventually $`L(V)>1/N`$, including $`N=|V|+1`$. No height bound enters. One can count all hits instead for a stronger hypothesis. Sorting rational interval endpoints computes the test exactly. Even $`\Pr(Z\ge5)=o(1)`$ suffices by INPUT_DISTINCT_UI. No effective starting index is asserted.

2. **THM_W37A_TWO_TIME.** Take two counts $`Z_0,Z_1`$ of distinct objects, both at least one, of equal mean $`m`$ and second factorial moment $`m^2`$. Suppose the departing and arriving counts $`A,B`$ each have mean $`u`$, second factorial moment $`u^2`$ and $`\mathbb E AB=u^2`$. Then

```math
\tfrac12\sum_i\mathbb E T(Z_i)\ge(m-2)^2+2u-3u^2.
```

   Indeed $`D=|Z_1-Z_0|=|B-A|\ge A+B-2AB`$, and $`\mathbb E D^2=2u`$. The integer function $`D(3-D)`$ is positive only at one and two, when it equals two and some endpoint lies in $`H=\{2,3\}\cup[5,\infty)`$. Thus the expected sum of these endpoint indicators is at least $`2u-3u^2`$. Expand $`T(j)=(j-1)(j-4)+2\mathbf1_{j\in H}`$ for positive integers. The gain peaks at $`u=1/3`$.

3. **Clock application (THM_W37A_CLOCK_BURST).** Under OPEN_W35A_DIL_EXISTENCE hypotheses, THM_W35A_HARMONIC_COLLAPSE gives product pairs. For unit windows distance $`1/(3m)`$ apart (coverage gives $`m\ge1`$), the two differences are disjoint sets of mean $`1/3`$. Step 2 forces $`\mathbb E T(Z)\ge(m-2)^2+1/3`$, strengthening the four-point exclusion of THM_W35A_BOUNDED_MULT. This also holds for stationary variable intervals with product pairs and finite mean covering count, by Step 5 below.

4. For an almost cover as in Step 1, use THM_JOINT_QUARTER Steps 2–5. After the upper cut of THM_AFFINE_MEDIAN Step 4, keep the translated-progression sparse remainder $`W`$ and call its complement in the cut $`G`$. THM_JOINT_REMOVAL (using THM_CLOCK_REMOVAL and THM_VOID_PAIRS) gives the law on tight scales alone. Its top class has mean $`\mu>1`$, and all tight classes together have original winning mass $`m_*\ge3/2+c_1`$ for absolute $`c_1>0`$ by THM_JOINT_QUARTER Step 6. Here each rational center is assigned to its least speed, a winner contributing its interval length. We use only this concentration conclusion for the arithmetic transfer.

5. In that law count one hit per packet, using the longest integral-letter interval on the top class as in THM_JOINT_QUARTER Step 4. Shift top time by $`b>0`$ keeping slower hits fixed. Both counts cover by stationarity. With center-length intensity $`dc\,\lambda(d\ell)`$, the two exclusive regions have mean

```math
u(b)=\int\min(b,\ell)\,\lambda(d\ell).
```

   This is continuous from zero to limiting value $`\mu`$ by domination by length. At $`u=1/3`$, product packet pairs give every Step 2 identity, including mixed scales. Thus the gate count has expected penalty at least $`(m_*-2)^2+1/3`$. The same computation works for a single stationary interval cover. Closed support alone cannot transfer this expectation.

6. **Original law.** For a contradiction extract a subsequence with $`p_N\to0`$. Use Step 4 on it. Let $`m`$ now denote the limiting original winning mass of the entire cut $`W`$, including diffuse speeds. Thus $`2\ge m\ge m_*`$. Record its original elected counts $`Z_i`$ and raw $`G`$ miss bits $`F_i`$ at times $`t,t+b/(NB_0)`$ with median scale $`B_0`$ from Step 4. Extract joint limits. The cut still almost covers and preserves winners, so $`Z_i\ge1`$ on $`F_i=1`$. The union bound gives $`\Pr(F_i=1)\ge m-1`$ since $`2|G|/N\le2-m+o(1)`$.

7. Conditional on the two bits the first and ordered distinct-center second identities of Step 2 hold, without requiring coverage on every bit pattern. Here are details of this use of THM_AFFINE_PAIRS. As in THM_AFFINE_SCALE_CUT Step 3, approximate $`G`$ by finitely many positive-density translated progression pieces with marked indices. Both hit bits are observations of the same colored presentations. Indeed first discard speeds above $`K B_0`$, costing arbitrarily little as $`K\to\infty`$ by upper tightness. On each remaining positive-density piece of step $`g`$, spacing gives $`Ng=O(B_0)`$. The second error adds $`bv/B_0`$, a bounded affine function of normalized index with convergent coefficients on extraction (recenter at a selected index). Thus both tests use ordinary windows with null boundaries, exactly the shifted-bit argument of THM_SPARSE_MEDIAN Steps 5–6 in rank one. Discarded labels cost at most twice their normalized size per bit. INPUT_DISTINCT_UI permits these errors to tend to zero in pair tests.

8. For $`W`$ on the same truncation, initial and shifted hits use intervals $`[-1,1]`$ and $`[-1,1]-bv/B_0`$ in scaled error. Their differences are disjoint intervals per winner. Apply THM_AFFINE_PAIRS Step 1 with containing election. Restore tails by the raw first bound at both times and INPUT_DISTINCT_UI on their counts. This gives the conditional identities with deterministic means. Specifically the exclusive mean is the limit of

```math
\sum_{v\in W} m_v\min(1,bv/(2B_0)),
```

   where $`m_v`$ is the original winner weight. By weak convergence of the weighted speed profile with no upper escape this varies continuously from zero to the positive-scale mass $`\mu>1`$. Fix $`b`$ giving $`1/3`$. Only two fixed times are needed.

9. On both misses apply Step 2 conditionally. On a single miss use the endpoint expansion alone at that endpoint. Elsewhere use nonnegativity. Since each elected count is bounded by the full distinct count and $`T`$ is increasing, truncation and stationarity give

```math
\liminf Q_N\ge(m-1)(m-2)^2+(2m-3)/3>1/8.
```

   Indeed both misses have probability at least $`2m-3`$. With $`y=2-m<1/2`$ the bound has derivative $`-3(y-1/3)^2-1/3`$ in $`y`$ and value $`1/8`$ at one half. For translated sparsity take $`G=\varnothing`$ so both misses are certain. This contradicts Step 1's respective hypotheses.

10. **Low-energy refinement (THM_W37A_ENERGY_BURST).** In THM_SPARSE_MEDIAN Steps 3–6 use instead their $`X\cup S`$ of energy $`o(N^3)`$ and their complement $`P`$. Write $`r`$ for the combined winning mass and $`a`$ for the limiting raw miss probability of $`P`$. Their conditional identities apply directly to Step 8, with positive-scale mass above one. Thus the original elected count on this low-energy sublist alone has limiting lower penalty at least $`a(r-2)^2+(2a-1)_+/3`$. This is positive since $`a\ge r-1>0`$. This argument does not place the median triple excess under a new law.

11. **Scope.** THM_W35A_ADELIC_LATTICE supplies no cover. THM_W35A_NO_CLUSTER_REPAIR requires a persistent base deficit for its exclusion. Neither excludes all unbounded bursts. No claim of unrestricted nonexistence, third-density control or sharpness of the constants is made. The three requested Wave 32A names ending in DILATION_ABOVE_19_12, REGIME1_CLOSURE and NO_CONDITIONAL_STATIONARY are absent at the pin. No inference uses those names.
