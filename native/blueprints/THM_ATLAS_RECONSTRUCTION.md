# THM_ATLAS_RECONSTRUCTION

[THM_ATLAS_RECONSTRUCTION](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ATLAS_STARS]. Observations.** Take $`N\to\infty`$, distinct positive integer labels $`V=V_N`$ with $`|V|\le N`$, optionally colored in a common compact metric space. Use a countable iid sample from the $`N`$ slots obtained by padding $`V`$ with blanks. At a label $`v`$ sample its center $`a/v`$, $`a`$ uniform modulo $`v`$ independently. Report a blank unless $`v`$ is the **least** label having that center modulo one. Otherwise call the vertex visible and report the star

```math
S=\{w/v:w\in V,\ w a/v\in\mathbb Z\}
```

marked by the color of each member $`w`$. Use one bit per rational $`r\ge1`$ with an isolated symbol for absence. This observation does not report $`v`$ or $`a`$.

2. **Step 2 [uses 1].** On each pair of visible vertices with labels $`v,w`$, report for each integer $`M\ge1`$ the Radon measure on $`\mathbb R^2\times(\mathbb Z/M)^2`$

```math
\frac{N^2}{M}\int_0^M
\sum_{j,k\in\mathbb Z:\,j/v\ne k/w}
\delta_{(N(vt-j),N(wt-k),j\bmod M,k\bmod M)}\,dt. \tag{1}
```

The measure uses the whole period independently of the sampled centers. Pairs involving blanks give zero. Use product topology for bits and colors, and vague topology for measures. In a limiting observation, join visible vertices when the real measure at $`M=1`$ is nonzero and singular to Lebesgue measure. The **component observation** replaces all isolated vertices by blanks, removing also their pair data.

3. **Step 3 [uses 1–2, THM_ADELIC_ATLAS]. Statement.** Along any subsequence realizing the [Atlas](THM_ADELIC_ATLAS.md) one can extract joint limits of the observations. The law of the component observation and the multiset of positive chart horizontal laws determine one another. More precisely a single infinite limiting sample recovers one copy of the following data per positive chart:
   * its horizontal density and its joint law of the colored membership bits at **all positive rational multiples**, conditional on the horizontal point $`y=(X,J)\in(0,\infty)\times\mathbb A_f`$, up to null sets,
   * up to one common positive rational rescaling of both coordinates of $`y`$ per chart.

   At level $`M=1`$ alone the same equivalence holds after replacing $`J`$ by its valuations and averaging over its units. This theorem concerns the horizontal laws. It makes no identification of the conditional dependence of three or more distinct lines, or of the law of a remainder. The absent color convention is used throughout.

4. **Step 4 [uses 2].** Let $`g=(v,w)`$, $`u=v/g,\ z=w/g,\ x=u/N,\ y=z/N`$. At a pair of errors $`E=N(vt-j), F=N(wt-k)`$ one has

```math
y E-x F=u k-z j=h.
```

For each $`h\in\mathbb Z\setminus\{0\}`$ the measure (1) on this line is $`dE/x`$ times the uniform law on the $`M`$ solutions of $`u k-z j=h\bmod M`$. Indeed for fixed $`E`$ the integral solutions differ by $`(u,z)`$, and $`0\le t<M`$ allows $`gM`$ consecutive translates. The Jacobian is $`1/(Nv)`$. This proves the formula even when either component is not invertible modulo $`M`$.

5. **Step 5 [uses 4].** Vague masses on each compact box are bounded uniformly: on $`|E|,|F|\le L`$ there are at most $`2L(x+y)`$ nonzero levels, each of mass $`\le2L/\max(x,y)`$, using $`dF/y`$ when convenient. This gives subsequential compactness for the sampling laws. If $`\max(x,y)\to\infty`$ the limit is plane Lebesgue measure times uniform residues, by ordinary Riemann sums. For example for $`x\ge y`$ at fixed residues sum $`F=(yE-h)/x`$ on one progression of spacing $`M/x`$, each with weight $`1/(xM)`$ against $`dE`$; deleting zero costs $`O_L(1/x)`$. If $`x,y`$ tend to finite positive limits and $`u,z`$ converge profinitely, the formula in Step 4 passes to the limit.

6. **Step 6 [uses 4–5].** In that last case recover $`x,y`$ in the limit from the line slope and spacing, choosing the positive coefficients and normalizing the first positive level to one. On that line the residues determine $`u,z`$ profinitely. Indeed the solution set modulo $`M`$ of one primitive linear form equal to one determines the form. It contains a solution and its translates by the kernel. The solution together with a primitive kernel generator is a basis, by determinant one up to sign. This recovers the ordered coordinates with the signs of Step 4.

7. **Step 7 [uses 3–5, THM_ADELIC_SPECTRUM].** Keep the latent chart indices of sampled vertices. For each chart of step $`G`$ also keep their horizontal points $`(v/(NG),v/G)`$. Within that chart, with sublist $`U`$, the visible-vertex law is the subprobability

```math
\eta_N=\frac1N\sum_{v\in U}\frac1v
\sum_{a\bmod v:\,v\ {\mathrm{wins}}}\delta_{((v/(NG),v/G),S)}.
```

Extract its weak limit $`\eta`$ simultaneously for each chart. Tightness follows from that of the chart, and the horizontal marginal is bounded by the chart density times Haar. The visible mass is strictly positive by [Spectrum Step 2](THM_ADELIC_SPECTRUM.md). The probability of two visible vertices **not in the same positive chart** and with $`\max(x,y)\le C`$ tends to zero for every fixed $`C`$. In fact the probability is $`N^{-2}`$ times a sum of products of the winning fractions. On these pairs the summands equal $`K_a-D_N`$ in Spectrum Steps 2–5 for every $`0<a<1/(2C)`$. Use Cauchy and that iterated squared bound, taking $`a\downarrow0`$. Repeated copies of a single label have probability $`O(1/N)`$. As usual one takes a further extraction for the auxiliary limits in Spectrum. Thus Step 5 leaves only product Lebesgue data between unrelated visible vertices.

8. **Step 8 [uses 7].** In a common chart write the limiting points as $`(X_i,J_i),(X_j,J_j)`$. Then the ratio $`g/G`$ tends in the joint law, with discrete positive rational target, to

```math
q_{ij}=\prod_p p^{\min(\nu_p(J_i),\nu_p(J_j))}. \tag{2}
```

Indeed restrict to both positions $`\le L`$ and both finite coordinates in $`D^{-1}\widehat{\mathbb Z}`$, discarding arbitrarily little by tightness. At finite $`N`$ this gives integers $`Dv/G,Dw/G\le DLN`$ whose gcd equals $`Dg/G`$. The probability of gcd exceeding $`T`$ is bounded by $`\sum_{h>T}(DL/h)^2`$ by counting all pairs of multiples among these integers, normalized by $`N^2`$. Each finite divisibility test is clopen. The same tail estimate holds in the limit by testing finite unions, so (2) follows, and its product has only finitely many nontrivial factors almost surely. In particular the endpoints in Steps 4–6 are

```math
(X_i/q_{ij},J_i/q_{ij}),\qquad (X_j/q_{ij},J_j/q_{ij}). \tag{3}
```

These statements apply to every finite subarray simultaneously.

9. **Step 9 [uses 5–8].** Thus the nontrivial components are exactly the visible samples from positive charts, each a complete graph with infinitely many vertices, almost surely. Indeed the vertices with their latent data are iid with each chart having its stated positive sampling mass. The total mass in charts beyond a fixed finite prefix can be made arbitrarily small by the atlas extraction. Choose two vertices $`i,j`$ of one component and use their data (3) as the normalization. For every other vertex $`k`$, the ratio of the two recovered real coordinates of $`i`$ on edges $`ij,ik`$ is $`q_{ik}/q_{ij}`$, observable exactly as a positive rational. Multiply the coordinates of $`k`$ on $`ik`$ by this ratio to obtain them divided by $`q_{ij}`$. By empirical limits over all sample slots this recovers $`\eta`$ in the chosen normalization, including its mass. This use of a random rational scale is legitimate by the simultaneous strong law on a countable convergence-determining family and all rational scalings.

10. **Step 10 [uses 8–9].** Even without residue observations the same ratios are available. For each vertex $`k`$ and prime $`p`$,

```math
\nu_p(J_k/q_{ij})=\sup_{l\ne k}\nu_p(q_{kl}/q_{ij})
```

within its component. Indeed every valuation threshold attained at a sampled vertex has positive probability under the component law almost surely, by countability of thresholds. There are infinitely many other samples attaining it. Formula (2) proves the equality and hence recovery of the projected $`\eta`$ at level one.

11. **Step 11 [uses THM_ADELIC_ATLAS]. A tightness fact.** For a label $`w`$ in one positive chart sampled with weight $`1/N`$, and a uniform center $`j/w`$, the probability of any slower label sharing the center at a ratio of reduced height $`>T`$ tends to zero as $`T\to\infty`$ after upper limit in $`N`$. To see this, at uniform time count the raw chart hits with $`\|wt\|<1/N`$. Every center of $`w`$ contributes $`2/(Nw)`$ in expectation, and each slower label at the same center necessarily also hits. These chart counts are uniformly integrable by [Atlas Step 5](THM_ADELIC_ATLAS.md), first in a compact aperture and then by the small first moment of the tail. Cross-chart or remainder coincidences have probability tending to zero by Atlas Step 6. A label outside a sufficiently large compact aperture of the chart hits with arbitrarily small probability by the union bound. All these event losses thus remain small against the raw count.

12. **Step 12 [uses 11].** Within the aperture clear a fixed common denominator $`D`$. For a hit of $`w`$ at numerator $`j`$ the vector

```math
\left(\frac{D w}{NG},\ DN(wt-j)\right)
```

is a bounded vector of the ordinary integral lattice at time $`Gt`$ with rows $`(1/N,0),(NGt,N)`$. Exact-center partners give proportional vectors. Outside an arbitrarily small probability event the shortest length is bounded below by a positive constant, by Atlas Step 5. Hence both vectors are bounded integer multiples, in absolute value, of the same primitive vector. This bounds the reduced height of their ratio and proves the fact.

13. **Step 13 [uses 9–12]. Re-rooting.** Work first at finite $`N`$. Fix a finite set $`A`$ of positive rationals containing one, and put $`d_A=\operatorname{lcm}_{a\in A}\operatorname{den}(a)`$. In the visible star at $`v`$ count each $`r\in S`$ with $`w=rv`$ in the chosen chart, with weight $`d_A/r`$, provided $`ra\in S`$ for every $`a\in A`$. Apply a bounded continuous test to the point of $`w`$ and the colors at $`ra`$, taking it compactly supported in horizontal coordinates. The expectation over the whole padded experiment is exactly the $`1/N`$-weighted sum of this test over $`w`$ in the chart with $`aw\in V`$ for every $`a\in A`$. Indeed each center has a unique winner and the weight $`1/(Nv)`$ at that winner becomes $`1/(Nw)`$ after division by $`r`$. When the queried labels exist, $`d_A\mid w`$ and the exact proportion of its numerators admitting all of them at that center is $`1/d_A`$. If any label is absent neither side counts that root.

14. **Step 14 [uses 11–13].** Restrict first to $`r`$ of reduced height at most $`T`$. For each fixed such $`r`$, membership of $`w`$ in the chosen chart can be replaced by membership of $`v`$ there at vanishing error. Indeed either member in the chart lies in a fixed compact aperture up to arbitrarily small mass. The other then lies in another fixed compact aperture of this same chart step, where only $`o(N)`$ labels are assigned outside the chart by Atlas Step 2. The same observation applies to fixed rational queries at $`w`$. The discarded $`r`$ cost vanishes by Steps 11–12, with fixed $`d_A`$. Thus the limiting positive moment is obtained by integrating

```math
d_A\sum_{\substack{r\in S\\ r A\subseteq S}}\frac1r\,
H\big(r y_v,(\mathrm{color}(ra))_{a\in A}\big)
```

against $`\eta`$, where $`H`$ is the chosen test. The formula first follows with finite cuts and then by exhaustion, using the same bound for absolute values. In particular $`A=\{1\}`$ gives the full raw horizontal measure. For general $`A`$ it gives the positive moments of the horizontal array in Atlas Step 3. For queries excluding one, divide the indices by any chosen member and scale the horizontal variable by that member, using rational reindexing and Haar modulus one. Inclusion-exclusion and compact metric tests now determine the conditional array law. At level one the same proof uses only valuations, since scaling by a rational acts deterministically on them.

15. **Step 15 [uses 7–12]. Converse.** Given a chart horizontal law, take its horizontal variable against Haar and sample its array. Retain only roots with bit one at ratio one. Independently sample $`n`$ Haar on $`\widehat{\mathbb Z}`$ and keep selected ratios $`r`$ for which $`\operatorname{den}(r)\mid n`$. Report the point and this star only if none of the kept ratios is below one. This produces exactly $`\eta`$. For fixed finite cuts this follows from Atlas Step 3 and uniformity of a numerator modulo the lcm of denominators of all present queried labels. Removing the cut on smaller labels is justified by Steps 11–12 and decreasing limits. The argument also works after averaging over units. Now sample iid from the subprobabilities $`\eta`$ of all charts, filling the deficit by blanks. Use (2)–(3) and Step 4 within components and the product limit of Step 5 across components. This produces precisely the component law. Rescaling a chart by a positive rational rescales (2) by the same factor, leaving (3) unchanged. This proves the stated equivalence.

16. **Step 16 [uses 3, THM_ADELIC_FRONTIER, THM_SOLENOID_REALIZATION, THM_RATIONAL_DILATIONS].** For example, take $`|V|\le94N/125`$ with miss tending to zero. Already the **uncolored level-one** limiting experiment must almost surely display a component whose recovered horizontal mass is at least $`1/2`$ and whose valuation coupling score from [Rational Dilations (1)](THM_RATIONAL_DILATIONS.md) is at least $`3873307/5045040`$ in every rational normalization. Indeed the first part of [Frontier Step 2](THM_ADELIC_FRONTIER.md) gives a zero-miss chart without requiring minimality. Apply Solenoid Realization and Rational Dilations. The score uses just the recovered projection: the reference measure is the pushforward of horizontal Haar to valuations, and the unit-averaged profile is the density there. The pushforward is $`\sigma`$-finite by exhaustion over $`(D!)^{-1}\widehat{\mathbb Z}`$ and bounded real intervals. This argument applies to any joint observation limit by further extraction of the atlas. The condition does not require identifying an integer grid step in the original sample.

17. **Step 17 [uses 4,6,9,13]. Finite checks.** The [oracle](../oracle.py) tests every pair of each canonical set at levels two through eight, the signed first determinant level and unique residue reconstruction, normalization of real positions on ordered triangles, and the exact re-rooting identity on single and double queries at every center.
