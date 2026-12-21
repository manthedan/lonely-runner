# THM_VARIABLE_PALM

[THM_VARIABLE_PALM](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_VARIABLE_DEFECT, THM_MARKED_PACKING]. Theorem.** On the unit circle let $`V`$ be any finite set of distinct positive integers. At each center $`j/v`$, $`j\bmod v`$, place an interval of length $`\ell_v>0`$. Set

```math
m=\sum_v v\ell_v,\qquad
\Xi=\sum_{v\ne w\in V}\min\{vw\ell_v\ell_w,\ (v,w)\min(\ell_v,\ell_w)\},
\tag{1}
```

on ordered distinct **labels**, with $`(v,w)`$ the gcd. Write $`p`$ for the uncovered measure. For every fixed $`\epsilon_0>0`$ impose $`\max_v v\ell_v\le1-\epsilon_0`$. This removes the single-grid counterexample $`\ell_1=1`$. There is **no** sequence with $`\Xi\to0,\ m\le3/2+o(1)`$ and $`p\to0`$.

   There is likewise no sequence of stationary marked interval processes with the pair bound of [Marked Packing](THM_MARKED_PACKING.md) Step 1, total mean length per unit volume $`m\le3/2+o(1)`$ and probability $`p\to0`$ of missing the origin. No comparability of lengths or common moment above the first on length marks is required.

2. **Step 2 [uses 1].** Hereafter suppose such a sequence exists. In the stationary case truncate to a bounded length range away from zero, possibly depending on the member of the sequence, losing $`o(1)`$ mass and increasing $`p`$ by at most that loss. This ensures finite intensity. In the circle case use periodic lifts, taking $`T`$ small enough that $`T(1-\epsilon_0)<1`$. Expand all lengths by $`s`$ with $`1<s<T<2`$, keeping centers fixed. The count $`Y_T`$ of intervals covering a typical location after expansion by $`T`$ satisfies

```math
\mathbb E Y_T^2\le Tm+T^2m^2+o(1). \tag{2}
```

This is immediate in the stationary case by the pair assumption. For the circle use (2) only after electing a single longest interval per distinct center. To avoid ambiguity, $`Y_T`$ in (2) will always be this elected count there.

3. **Step 3 [uses 2].** In the circle case the ordered differences for two labels are $`h g/(vw)`$ modulo one, each of multiplicity $`g=(v,w)`$. Distinct centers omit zero. Thus the count of positive lifted differences in $`(0,r]`$ is at most $`vwr`$ for $`0<r<1`$. For an arc pair of lengths $`T\ell_v,T\ell_w`$, the real overlap as a function of positive difference is nonincreasing, supported below one for large indices, with integral $`T^2\ell_v\ell_w/2`$. Sum both orientations by the prefix bound using all raw labels but only distinct centers. This proves (2).

4. **Step 4 [uses 2]. Clipping.** Use the geometry of [Grid Span §2](../../archive/legacy/grid-span/spans.md#2-charging-spans). For length $`\ell`$ put $`a=\min(\ell,L),\ d=\ell-a`$, choosing $`L`$ by continuity so $`a`$ has total mass $`b=\min(m,1)`$. Here total mass means integral against length intensity, $`\sum_v v\,\delta_{\ell_v}`$ on the circle. Call the interval of length $`d`$ the core, omitting empty ones. Let $`e`$ be the expected excess $`(C-1)_+`$ of the original **raw** core count. The expanded cores cover a fraction at most

```math
s(m-b)-e, \tag{3}
```

since the raw excess cannot decrease. This includes all repeated centers.

5. **Step 5 [uses 4].** Remove contained expanded full intervals, breaking ties arbitrarily. Consider the portions between consecutive surviving centers. This makes sense also in the stationary case: lengths are bounded, and the locally finite centers on a nonempty realization are unbounded in both directions. Every interval lies in a maximal one. The surviving left and right endpoints are ordered. Charge a location originally covered and outside the union in (3) as follows.

   For two facing intervals of lengths $`s\ell,s\ell'`$ with center separation $`r>0`$, if they overlap or touch, charge to the pair. The available length between centers outside their expanded cores is at most

```math
F_s(r)=(r-su)_+\,1_{\{sA\le r\le sB\}},\qquad
A=|\ell-\ell'|/2,\ B=(\ell+\ell')/2,\ u=(d+d')/2. \tag{4}
```

The lower bound on $`r`$ is noncontainment. If the facing intervals leave a gap, the location must be in one of them. Charge it to the corresponding exposed end, with available length at most $`sa/2`$ for that end. The exposed end is missed by the original intervals: any original hit there puts it in the interior of the expanded union. This counts ordinary lengths on each realization. In expectation charge per unit volume to the first center or the exposed interval by the exchange of unit cells in Marked Packing Step 8.

6. **Step 6 [uses 2,5].** Integrate against $`ds/s^3`$ on $`[1,T]`$. For an exposed right end of an interval of length $`\ell`$ centered at $`c`$, bound the cost by integrating $`sa/2`$ subject only to $`c+s\ell/2`$ being originally missed. Changing variables to that end costs density at most $`a/\ell\le1`$. The left end gives the other side. Only elected centers can be exposed. The resulting expected total cost is bounded by $`\mathbb E[1_{\mathrm{miss}}Y_T]=O(\sqrt p)`$ by (2), again by exchanging centers and receiving sites.

7. **Step 7 [uses 4,5].** For every pair,

```math
\int_0^\infty F_s(r)\,dr=s^2 aa'/2. \tag{5}
```

Indeed $`B-u=(a+a')/2`$ and $`(A-u)_+=|a-a'|/2`$, whether both lengths are above $`L`$, both below, or on opposite sides. In the stationary case the marked pair bound immediately gives expected pair charge at most $`s^2 b^2/2`$ per unit volume. We next obtain this bound after integration up to $`o(1)`$ on the circle.

8. **Step 8 [uses 1,3,7].** Fix distinct labels $`v,w`$ and use (4) with their lengths. The average with the stated weight is

```math
\int_1^T F_s(r)\,\frac{ds}{s^3}
  =\int_A^B (h-u)_+\,\frac{1_{\{h\le r\le Th\}}}{r}\,dh.
```

At fixed $`h>0`$ the integrand has total variation at most two, since $`(h-u)_+\le h`$. For fixed $`T`$ and large indices the supports are below one. Summing over the nonzero difference grid of Step 3 instead of integrating against $`vw\,dr`$ costs at most $`2g(B-A)`$ by the variation estimate for a Riemann sum. Also each of the sum and integral is $`O(vw\ell_v\ell_w)`$ by the prefix bound: the function has supremum $`\le B-A=\min(\ell_v,\ell_w)`$ and support in $`[0,TB]`$. Thus the summed error is $`O(\Xi)`$. This argument uses no equidistribution of the elected numerators, since the pair charge is bounded using **all** raw pairs at distinct centers. Same-label pairs never overlap at these expansions. Thus before integration the diagonal contribution to the comparison $`s^2b^2/2`$ can be omitted, subtracting $`s^2\sum_v(v a_v)^2/2`$.

9. **Step 9 [uses 4–8].** Divide by $`\int_1^T ds/s^3`$, pass to a subsequence where $`m,b,e`$ converge at fixed $`T`$, then take $`T\downarrow1`$ using the same limits. As $`1-p\le m`$ and $`p\to0`$, $`b\to1`$. By the three charge bounds

```math
1\le\lim(m-b-e+b^2/2).
```

Hence $`m\to3/2`$ and $`e\to0`$, and in the circle case $`\sum_v(v a_v)^2\to0`$ by the subtraction above. The cores have total mass $`m-b\to1/2`$. In the stationary case, mapping lengths to their positive core lengths preserves (1) of Marked Packing, contradicting its theorem.

10. **Step 10 [uses 9, THM_MARKED_PACKING]. Circle cutoff in the diffuse case.** If $`\max_v v\ell_v\to0`$, adding diagonal terms to (1) costs at most $`m\max_v v\ell_v=o(1)`$. Write $`\Xi`$ for this enlarged sum through Step 12. Use the deletion of Marked Packing Step 8 on the cores. Denote its small parameter by $`\delta`$ and the intensity above threshold $`t`$ by $`q_t=\sum_{d_v>t}v`$. In addition to the bad fraction impose that

```math
\frac{1}{q_t}\sum_{d_v,d_w>t} E_{vw}=o(1),
  \qquad E_{vw}=\min\{(v,w),vw\max(\ell_v,\ell_w)\}.
```

Indeed average with weights $`q_t\,dt`$ on the range of that step, of total weight $`\delta`$. The integrated numerator is bounded by $`\sum_{v,w}E_{vw}\min(\ell_v,\ell_w)=\Xi`$. Choose $`\delta\to0`$ sufficiently slowly also for $`\Xi=o(\delta)`$. After both deletions and shrinking, the remaining intervals are disjoint with lengths $`d'_v=(1-2\delta)d_v`$. Their count $`q`$ satisfies $`q/q_t\to1`$ and tends to infinity since the total length tends to $`1/2`$ and $`\max_v\ell_v\to0`$.

11. **Step 11 [uses 3,10].** Scale the period and marks by $`q`$ as in Marked Packing Step 9. Use

```math
\Lambda=\sum_{d_v>t}\frac{v}{q}\,\delta_{q d'_v}.
```

To bound the Palm count with $`0\le R_j\le z`$, at each eligible label pair require an ordered positive unscaled separation in $`[u',u'+z/q]`$ where $`u'=(d'_v+d'_w)/2`$. The separation is strictly above $`u'`$ by the strict shrinking, and the upper endpoint is below one for fixed $`z`$ and large indices.

12. **Step 12 [uses 10,11].** The number of ordered raw pairs in this half-open interval is at most

```math
vw z/q+\min(g,vw u')\ \le\ vw z/q+E_{vw}
```

by subtracting the two positive grid prefix counts. Include only labels with the prescribed marks in the main term. Sum and divide by $`q`$ for the uniformly selected initial center. This gives (2) of Marked Packing on every required prefix, by Step 10. Its gap lemma rules out this case.

13. **Step 13 [uses 1,9]. A positive-mass label.** Otherwise pass to a subsequence with a label $`v`$ of mass $`D=v\ell_v\to D_*>0`$. By Step 9, $`va_v=vL=o(1)`$ eventually, so $`vd_v\to D_*`$. Write $`\Xi_{vw}`$ for one summand in (1). For $`w\ne v`$ the raw grid intersection of intervals of lengths $`0\le S\le\ell_v`$, $`0\le U\le\ell_w`$ differs from $`vwSU`$ by at most $`\Xi_{vw}/D`$. Indeed, the correlation includes zero and both signs. Bounding the two nonzero halves by adjacent Riemann sums of a decreasing function as in Step 3 gives absolute error at most $`g\min(S,U)`$. Also the actual intersection and the comparison are both at most $`w\ell_w`$, since each single label is disjoint.

   Use this for the cores. The sum of all other core counts inside label $`v`$'s cores costs at most $`e=o(1)`$, so $`D_*(1/2-D_*)=0`$. Thus $`D_*=1/2`$, every other label has vanishing mass uniformly by Step 9 and the remaining cores have total mass $`o(1)`$.

14. **Step 14 [uses 9,13].** Let $`G`$ be the open complement of the full label $`v`$, of length $`1-D`$. Trim every other label to length $`a_w`$. This loses $`o(1)`$ and still covers all but $`o(1)`$ of $`G`$. Retain only trimmed intervals lying strictly inside $`G`$. At most $`2vL=o(1)`$ of $`G`$ can be lost at its ends. If $`N_w`$ of the $`w`$ arcs survive, then

```math
\sum_{w\ne v} a_w|N_w-(1-D)w|=o(1). \tag{6}
```

Indeed the phases $`vj/w`$ have $`w/g`$ equally spaced values with multiplicity $`g`$. Requiring separation above $`(D+v a_w)/2`$ from the nearest integer costs at most $`wv a_w`$ beyond the predicted exclusions plus rounding error $`\min(w,2g)`$. After multiplication by $`a_w`$ the first costs at most $`vL\,wa_w`$, the second at most $`2\Xi_{vw}/D`$ since $`a_w\le L\le\ell_v`$. This proves (6). Thus the retained mass tends to $`1/2`$ and its excess tends to zero.

15. **Step 15 [uses 10–12,14].** Repeat the threshold procedure of Step 10 on these intervals inside $`G`$. Use $`q_t=\sum_{a_w>t}N_w`$ and raw count $`Q_t=\sum_{a_w>t}w`$ (both sums omit $`v`$). Impose also $`Q_t/q_t\to2`$, possible by (6) since $`\int|q_t-(1-D)Q_t|\,dt=o(1)`$. In the extra $`E_{ij}`$ error sum of Step 10 use all remaining raw labels $`i,j`$ with $`a_i,a_j>t`$ and use lengths $`a_i,a_j`$ in $`E_{ij}`$. Its integrated numerator tends to zero by monotonicity of (1), now including the diagonal for these labels since $`\max_{w\ne v}w\ell_w=o(1)`$. All conditions hold together by taking $`\delta`$ sufficiently slow. The disjoint shrunken intervals then have count $`q\sim q_t`$, total length approaching $`1/2`$, and $`v/q=O(vL)=o(1)`$.

16. **Step 16 [uses 11,12,15].** After multiplying by $`q`$, a uniformly chosen retained point has first forward residual $`R_1`$ converging to zero in probability. Indeed all except at most $`v`$ transitions stay within one gap of $`G`$, and on those transitions the sum of the unscaled spacings between interval ends is at most the remaining uncovered length in $`G`$, tending to zero. Yet Steps 11–12 bound $`\Pr(R_1\le z)`$ by $`(Q_t/q)^2 z+o(1)`$ for any fixed $`z>0`$, impossible at $`z=1/8`$. This finishes the proof of Step 1.

17. **Step 17 [uses 1–16]. Runner consequence.** With $`n=|V|\ge2`$, $`D=2c/n`$, $`\ell_v=D/v`$ and $`B_T`$ as in THM_COPRIME_3Q (here $`T`$ is the arithmetic cutoff), we have

```math
\Xi\le B_T+n^2D^2/T.
```

Thus there are fixed $`c>3/4,\ T,\epsilon,\eta>0`$ such that $`B_T\le\epsilon`$ implies $`p\ge\eta`$ for all $`n\ge2`$, by contradiction along $`c\downarrow3/4,\ T\to\infty,\epsilon,\eta\to0`$ since $`D\le4/5`$ eventually. This gives the arbitrary-width transfer of the Palm obstruction asked for in OPEN_W23B_MU_STAR_GAP. It does not transfer the entire numerical gap for equal lengths. [Grid Bessel §1](../../archive/legacy/grid-bessel/README.md#1-result) already gives a stronger explicit runner threshold by a different method: any nearly covering sequence in its range admits a covering reduction within grids with every slowly diverging length factor. Taking a diagonal factor forces a fixed-length-factor grid containing a positive fraction of the labels, incompatible with $`B_T\to0`$ for every fixed $`T`$.
