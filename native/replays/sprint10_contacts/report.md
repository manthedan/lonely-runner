# A gap in the conditional count, with unequal left and right radii

<!-- Sprint 10 (29 December 2026) source file round1/overlap/REPORT.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

Independent research draft, 29 December 2026. **Proposed theorem, unaudited.** The stipulated half-prefix escape follows without a prior safe time. Its common-radius conclusion was available by earlier routes. The new parts proposed here are a thin-interval estimate with independently moving offsets, an example showing why the center election matters, and its application to variable radii and a core specified by a moment condition. No general solution of Lonely Runner. For the original question start with the [short half-grid proof](half.md). It gives the extra rigidity at unit mean and needs only the pair estimates from [Arithmetic](arithmetic.md) and elementary smoothing. An [actual-list consequence](cuts.md) obtains a strict majority in a bounded linear grid from a condition on pairs in a half-sized sublist, with no grid given in advance. Its general version uses the existing input in §16. The reduced-sum version is independent of that input.

## Full half-grid application

1. Let $`N\to\infty`$ count the runners including the observer. Take $`G=g[1,m]`$, $`m/N\to1/2`$, and $`N-1-m`$ distinct positive integer extras $`R`$ off $`G`$. Write $`v/g=A_v/B_v`$ reduced and assume $`\min_R(A_v/N+B_v)\to\infty`$. Use common phase radius $`1/N`$. At each rational center among the extras keep only its widest bad interval, writing $`\omega_v`$ for the fraction of centers kept at $`v`$. Let $`X`$ count retained hits and $`U`$ be **all** times clearing $`G`$ strictly at radius $`1/N`$. With $`p=|U|`$, $`M=2\sum_R\omega_v/N`$, the conclusions are

```math
\mathbb E[X\mid U]=M+o(1),\qquad
  \liminf\Pr(U, X\ne 1)>0,\qquad
  \liminf\Pr(U, X=0)>0.
```

In particular, if the conditional first moment tends to one, both $`\int_U(X-1)_+`$ and strict safe length have positive lower limits and differ by $`o(1)`$. In fact both $`\Pr(U,X\ge2)`$ and $`\Pr(U,X=0)`$ then have positive lower limits. No pair-count prediction is assumed. Endpoints change no integral. A strict safe set of positive length supplies a closed safe time.

2. **Budget and comparison to the one-speed calculation.** Write $`X_0`$ for the raw extra count. Using the proposed one-speed formula, §2 with $`\lambda_v=\Pr_{j\bmod A_v}((j,A_v)\le A_v/N+B_v)`$, we get

```math
\Pr(X=0\mid U)=\frac2N\sum_R(1-\lambda_v)+\mathbb E[X_0-X\mid U]+\mathbb E[(X-1)_+\mid U]+o(1).
```

The error is uniform by choosing a worst row and $`p\gg1`$. In fact [Half §§1–4](half.md) shows the gcd loss averages to zero, and proves independently that $`\mathbb E[X_0\mid U]=1+o(1)`$ and $`\mathbb E[X_0-X\mid U]=1-M+o(1)`$. Thus the **raw** mean alone is always near one here. If the **retained** mean tends to one, the extras have $`o_K(N^2)`$ pairs of reduced height at most $`KN`$ for every fixed $`K`$, and their unconditional retained factorial second moment tends to one. No unverified assertion about gln enters these conclusions.

## More general statement

3. A family consists of signed rows. Write $`d[L]=\{dk:1\le k\le L,\ k\in\mathbb Z\}`$. A row at positive integer speed $`v`$ and center $`j/v`$ tests $`N(vt-j)\in I_v`$, a deterministic interval on its assigned side of zero in $`[-C,C]`$, of length $`\ell_v`$. On each side, speeds are distinct, the retained numerator masks are Boolean functions of $`\gcd(j,v)`$ nonincreasing under divisibility, at most one row is retained per center, and the retention fractions satisfy $`\sum f_v\le C N`$. Here $`C`$ is fixed and the lists are finite. Count real lifts and use uniform time modulo one. There is no height or raw cardinality bound. At a center the two sides have disjoint interiors. A subinterval keeps the original mask unchanged. Ordinary intervals with unequal left and right radii at most $`C/N`$ in phase are included by electing the widest wing on each side, breaking ties by least speed. The winning speed depends only on the reduced center denominator, since the competitors are precisely the speeds divisible by that denominator. Increasing the numerator gcd by divisibility can only add competitors.

4. Take two families, of counts $`Y`$ (core) and $`X`$ (extra), each elected separately. Write $`M_X(E)=\sum_{v\in E}f_v\ell_v/N`$ over both signs, $`M_X=\int X`$, similarly for $`Y`$. Assume

```math
\int Y(Y-1)=o(1),\qquad
  \sup_{d\ge1}\min(M_X(d[KN]),M_Y(d[KN]))=o_K(1)\quad\text{for every fixed }K. \tag{A}
```

Then $`U=\{Y=0\}`$ satisfies $`\liminf p>0`$, $`\int_U X=p M_X+o(1)`$, and for every fixed positive integer $`j`$

```math
\liminf \Pr(U,X\ne j)>0. \tag{B}
```

Consequently $`M_X\le j+o(1)`$ implies $`\liminf\Pr(U,X<j)>0`$. Conversely, with the first hypothesis in (A), if $`\Pr(U,X=0)\to0`$ and $`M_X\le1+o(1)`$, then some common $`d[KN]`$ must carry positive fixed mass from **both** families for all sufficiently large indices, allowing $`d`$ to vary. A diagonal subsequence proves the uniform quantifier.

5. For §1 first truncate $`m`$ to $`\lfloor N/2\rfloor`$ if larger, at cost $`o(1)`$ in probability. In the coordinate $`gt`$, retained core intervals are at reduced fractions of denominators $`q\le m`$ with radii $`1/(Nq)`$. Distinct centers have separation at least $`1/(qq')`$ and $`q+q'\le N`$, hence disjoint interiors. Also $`p=1-(2/N)\sum_{q\le m}\varphi(q)/q\to1-1/\zeta(2)`$ by Möbius inversion. If $`d[KN]`$ contains $`\gg N`$ core labels then $`\max(d,g)/(d,g)=O_K(1)`$ with the density understood fixed, by counting common multiples. Its labels have bounded $`A_v/N+B_v`$, proving (A). Truncation errors in the first moment vanish by the square bound below. Finally $`M\le 2|R|/N=1+o(1)`$. For (B) the expectation of $`(j-X)_+`$ on $`U`$ must be bounded below if $`M_X\le j+o(1)`$, by subtracting the two parts of $`X-j`$. When $`M_X\to j`$, both parts have integrals bounded below. Cauchy gives the probability assertion in §1.

## Proof of the general statement

6. **Arithmetic inputs, proved here.** See [Arithmetic §§1–12](arithmetic.md) for the relative determinant estimate (1), the graph bound (4) and summation (5). See [Thin intervals §§1–10](strips.md) for the key estimate. In particular a family of mean at most $`s`$ has integrated distinct-center factorial count $`o(s)`$ as $`N\to\infty`$ first and then $`s\downarrow0`$. For a shift $`u`$ uniform on $`[h,2h]`$, if

```math
S_X(h)=N^{-1}\sum f_v\min(Nvh,\ell_v)=s,
```

the integrated number of departure-arrival pairs at distinct centers is also $`o(s)`$. This includes the two signs by summing over the four assignments. The decisive step is [Thin intervals §8](strips.md), where the alternating sum on a rectangle of four contacts eliminates all four freely varying offsets.

7. **Products away from common centers.** For scaled subintervals of the rows, the integrated product for a pair $`v,w`$, excluding equal centers, differs from the product of means by

```math
O_C(N^{-2} f_v f_w W(ab) R^{-1/4})
```

in Arithmetic notation. Indeed the kernel in the signed displacement integer is a trapezoid on $`[-2CR,2CR]`$, of sup norm and variation $`O_C(1/(N\max(v,w)))`$. Apply partial summation in (1) and multiply by $`g=(v,w)`$. Integration on the real line gives the independent product by convolution and $`g\operatorname{lcm}(v,w)=vw`$. With every interval enlarged about its nominal center by $`L\ge1`$ and weighted by $`1/L`$, replace $`R`$ in this error by $`LR`$. By (5) the original counts have bounded second moments, including their own diagonal. The enlarged weighted count has variance $`O_C(L^{-1}+L^{-1/4})`$, since its own-center square terms cost $`M/L`$ and the two sides do not overlap there.

8. For two families with the second property in (A), the off-center product formula has summed error $`o(1)`$, uniformly over subinterval choices. First drop rows of original length below $`\eta`$ on either side. Their second moments are $`O_C(\eta)+o_{N\to\infty}(1)`$ for small fixed $`\eta`$ by §6, so the cost is arbitrarily small. On the rest the product weight with $`H\le K N`$ is $`o_K(N^2)`$ by Arithmetic §12, since retained fractions there are controlled by mass times $`N/\eta`$. Use Hölder and (4) on any compact subinterval of $`0<R<\infty`$, then use the summable tails in (5). This also applies when replacing rows by intervals no longer than the originals, moved by a bounded scaled amount, first on rows of length bounded below. For arbitrary moved short rows use (6) on each side separately and the triangle inequality in square norm, since moving can cause overlap between sides.

9. **An almost disjoint core has one rational scale.** Pass to subsequences with $`M_Y\to m_0>0`$, leaving the case $`M_Y\to0`$ for §12. Split the core speeds into two parts of positive mass, possible since a speed costs $`O_C(1/N)`$. If the two parts satisfied the second condition of (A) on a subsequence, §8 would give positive integrated cross product, contradicting the factorial hypothesis. Thus after extraction a grid $`g[C_0N]`$ carries a fixed positive mass. Write

```math
D_g(K)=\{v:v/g=A/B\text{ reduced},\ A\le KN,\ B\le K\}.
```

Then $`\lim_{K\to\infty}\limsup_N M_Y(D_g(K)^c)=0`$. Otherwise take a positive-mass portion escaping every such bound by diagonalization. By the common multiple argument in §5 this portion and the original grid portion satisfy the second condition of (A), again contradicting §8. Moreover $`M_X(D_g(K))\to0`$ at fixed $`K`$, since both it and the original grid portion lie on a bounded linear grid after dividing $`g`$ by $`(g,\lfloor K\rfloor!)`$. With $`B_*=gN`$, the core mass outside $`[B_*/D,D B_*]`$ is arbitrarily small for large fixed $`D`$. Indeed after the fixed denominator cut the number below $`B_*/D`$ is $`O_K(N/D)`$.

10. **Equal centers.** Under both hypotheses in (A) the common centers of $`X,Y`$ cost $`o(1)`$ too. Approximate $`Y`$ by §9 inside $`d[KN]`$ for one fixed $`K`$, $`g/d`$ bounded. Omitted mass costs at most a constant times itself by center uniqueness per side. Discard $`w=dj`$ with $`j<\eta N`$ and extra rows with scaled length below $`\eta`$, at cost $`O_C(\eta)`$. For the others restrict to $`v\asymp dN`$ up to arbitrarily small cost by charging the shorter physical length to the longer, using the bounded total mass, after first discarding short core rows too. Write $`v/d=A/B`$ reduced. If a center $`i/v`$ occurs at $`dj`$, then $`q=A/(A,i)\mid j`$. If $`(A,i)>T B`$, then $`q\ll N/T`$. All these projections modulo one in $`dt`$ lie within $`O(1/N^2)`$ of fractions with such denominators. Their union has length $`O(T^{-2})`$, costing $`O(1/T)`$ against $`X`$ by §7. Constants may depend on the fixed comparisons.

11. Otherwise $`(A,i)\asymp_T B`$ since $`j\le KN`$. For $`B\to\infty`$ this requires a divisor of $`i`$ in a fixed-ratio window among divisors of $`A\mid v`$, of vanishing probability by Arithmetic §11. Conditioning on retention cannot increase it. The capped prime valuations of $`i\bmod v`$ are independent, the divisor event is increasing, the mask decreasing, and covariance is nonpositive by the two-copy identity in one coordinate and induction. In one coordinate use twice the covariance equal to the expectation of the product of differences on independent copies. Conditional means preserve monotonicity in all remaining coordinates. Thus the cost is small relative to the bounded sum of retained lengths. Bounded $`B`$ costs $`o(1)`$ by §9. Send the cutoffs successively. Finally $`\|1_U-(1-Y)\|_2^2\le\int Y(Y-1)=o(1)`$. This proves the first moment assertion, also for any subinterval count of $`X`$. The same equal-center argument bounds by $`o(1)`$ a cross-pair integral with a translated second interval of arbitrary shift when the two *nominal* centers agree, by charging the minimum of the two full lengths per center before translating.

12. **Leaving an interval.** First consider $`U`$ the whole circle. If $`X=j`$ except on probability $`o(1)`$, $`M_X\to j`$ by §7. Choose $`h`$ by continuity with $`S_X(h)=s`$ for small fixed $`s>0`$. Reflect time if necessary so the positive-side rows account for at least $`s/2`$, reflecting the core too if present. Mark their terminal strips of scaled length $`\min(Nvh,\ell_v)`$, of count $`D`$. Every marked hit leaves its center on shifting by any $`u\in[h,2h]`$, since the other side is behind it. If both counts are $`j`$, some new interval enters at a distinct real center. Exceptional endpoints cost $`o(1)`$ in marked mass by the square bound. Thus $`s/2\le o(s)+o_N(1)`$ by §6, impossible. This proves (B) for uniform time. It also gives $`\liminf p>0`$ by applying it to $`Y`$ at $`j=1`$ if $`p\to0`$. If $`M_Y\to0`$, the first moment and (B) follow from §7 and this uniform case.

13. Now suppose $`\Pr(U,X\ne j)\to0`$, so $`M_X\to j`$ by §§7,11. If a positive mass of $`X`$ has $`v\ge\sigma B_*`$ for some fixed $`\sigma>0`$, use the same shifts and strips. Then $`h N B_*\ll s`$ by the contribution of those rows to $`S_X(h)`$, since $`\ell_v\le C`$. Initial marked mass on $`U`$ is at least $`ps/2-o_N(1)`$. A shift landing outside $`U`$ needs a core entrance. Its cost is $`o(s)`$ in the iterated limits. Indeed truncate the core to $`w\le D_s B_*`$ losing at most $`s^4`$ mass by §9, costing $`O_C(s^2)`$ against $`D`$ by Cauchy. At fixed $`s`$ the entering portions in the initial time coordinate are strips of bounded scaled offset (at most $`C+2D_s h N B_*`$) and lengths at most $`\min(2Nwh,\ell_w)`$. By §§8,11 their product with $`D`$ costs at most $`s S_Y(2h)+o_N(1)`$ uniformly in the shift. Here $`S_Y(2h)=o_{s\to0}(1)`$ in upper limit by core tightness. Thus §12 again gives a contradiction.

14. Otherwise discard negligible extra mass so $`V=\max v_X=o(B_*)`$. Put $`F=\{X\ne j\}`$ after discarding, with $`O(N V)`$ boundary points since there are at most $`V\sum f_v`$ retained centers. At fixed tolerance restrict the core to $`w\ge B_*/D`$ by §9. Enlarge its rows as in §7 by $`L\to\infty`$ slowly with $`L V=o(B_*)`$. The weighted enlarged count averages to its mean on $`F`$ up to $`o(1)`$ by §7. The same is true of the original restricted count, since changes to this integral occur only within $`O_C(LD/(N B_*))`$ of the boundary and both counts have bounded second moment. Restore the omitted core at arbitrarily small cost. Then $`\Pr(F\cap U)=p\Pr(F)+o(1)`$ by §11. This contradicts the uniform case and completes the proof.

## Further consequences and sharpness

15. **Two consecutive counts.** In fact if $`\liminf M_X>0`$, some consecutive pair $`k,k+1`$, allowed to vary, has both joint probabilities with $`U`$ bounded below. In §§12–13 do not assume concentration. On the marked positive departure mass the events of a distinct second departure and of a distinct arrival cost $`o(s)`$. For departures use (6) at the initial time on strips of total mean at most $`2s`$. For arrivals use Thin intervals §9. There is no arrival at the same real center to the right of a positive exit. Thus a mass $`\gg s`$ of pairs has both times in $`U`$ and the count decreases by exactly one. On this event the marked multiplicity is one. Fix sufficiently small $`s`$ and use Markov to restrict to bounded counts before pigeonholing. In §14 the uniform result transfers because the same boundary argument applies to each event $`X=k`$.

16. **Optional extension with an existing upper-structure input.** One can replace the core hypothesis altogether by a set $`U`$ of probability bounded below given by any fixed finite Boolean combination of shifted grid tests in THM_RETAINED_GRIDS, Step 1 (project file native/blueprints/THM_RETAINED_GRIDS.md at c87e930c), with the exact separation hypothesis there for each side of $`X`$. The tests are $`\exists j\in B_N:\|j(G_i t+\phi_N)\|\le1/N`$, $`B_N\subset[1,CN]`$. For clarity the only input called for this extension, copied from the pinned card (project file native/claims.jsonl at c87e930c), is

> THM_RETAINED_GRIDS (DOUBLE_AUDITED). Arbitrary finite W with masks as in THM_RETAINED_SIZE, bounded retained mean, and finitely many pairwise separated integer steps G. For each fixed B and each step G, labels v with v/G=r/s reduced, r≤BN and s≤B have total retained fraction o(N).
>
> First moments of the retained count on arbitrary deterministic bounded scaled error intervals factor asymptotically against every fixed finite Boolean combination of shifted grid hits on those steps. This needs neither |W|=O(N) nor a uniform lower bound on retention probabilities.

The cited card depends on THM_RETAINED_SIZE and THM_RETAINED_PAIRS. Steps are pairwise separated when pairwise reduced heights tend to infinity. The side masks in §3 have exactly the required gcd monotonicity and uniqueness. Use this input on $`U`$ for the mean and on $`U\cap(U-u)`$ for departures. Take $`S_X(h)=s`$, $`u`$ uniform on $`[h,2h]`$, $`J>2/\liminf p`$ fixed. For some $`1\le i<J`$, $`\mathbb E_u|U\cap(U-iu)|\gg_J1`$ by squaring $`\sum_{i=0}^{J-1}1_U(t+iu)`$ and Cauchy. The same positive strips as §12 therefore give mass $`\gg_J s`$ in that intersection, by uniformity in shift. Apply §15 at displacement $`iu`$ since $`S_X(ih)\le Js`$. This proves the same conditional conclusions. Only this extension and its use in [Cuts §5](cuts.md) need the shifted-grid theorem.

17. **Why the election is essential even for thin intervals.** Put $`B=\{N+1,\ldots,2N\}`$, $`G=\operatorname{lcm}(B)`$, speeds $`G/b`$ for $`b\in B`$. A nominal center $`j/G`$ occurs exactly at labels with $`b\mid j`$. With phase radii $`1/(2b)`$ every physical interval has length $`1/G`$. Thus distinct cells have disjoint interiors, but the raw ordered adjacency per cell is

```math
G^{-1}\sum_{j\bmod G}\#\{b\in B:b\mid j\}\#\{c\in B:c\mid j+1\}
  =\sum_{b,c\in B:(b,c)=1}\frac1{bc}\gg1.
```

This is CRT and the coprime pair count by Möbius inversion. Put strips of length $`s/G`$ centered at offsets $`+1/(2G)`$ for even $`b`$, $`-1/(2G)`$ for odd $`b`$. Their scaled phase offsets stay bounded. Raw distinct-center cross mass is $`\gg s`$ since the even-odd coprime count is $`\gg N^2`$ by the same sum over odd common divisors. Both total means are at most $`s`$. Thus (6) fails without the retained-center condition even when the *pairs being counted* exclude identical centers. Electing once per center leaves only a vanishing fraction of cells by Arithmetic §11.

18. **The retained fraction bound also has content.** Take finite sets of primes $`p>N^2`$ with reciprocal sums tending to infinity, $`G`$ their product, speeds $`G/p`$, phase radii $`1/(2p)`$. After election the merged count is zero or one, with missed length $`\prod_p(1-1/p)\to0`$. Here $`M_X\to1`$ although $`\sum f_v\gg N^2`$, since $`M_X=\sum f_v/p`$. Thus bounding only $`M_X`$ in §3 would be false, even for centered intervals and arbitrarily small individual phase radii. Neither this many-label example nor §17 is a counterexample to ordinary Lonely Runner.

## Scope and checks

19. The single common-radius application is also implied by Grid Alternative B (project file archive/legacy/grid-remainder/README.md at c87e930c), its conditional mean (project file archive/legacy/grid-remainder/moment.md at c87e930c) and comparison (project file archive/legacy/grid-remainder/comparison.md at c87e930c), and at raw half-count by 27 December Ordinary §1. Earlier Coverage uses selected windows and raw saturation. Stability treats the raw count with arbitrary radii. Translated tests §8 has a separate phase condition. THM_RETAINED_SIZE (project file native/blueprints/THM_RETAINED_SIZE.md at c87e930c) already handles unbounded cardinality at a common phase radius. The proposed distinction is the freedom of each retained strip's position **and** width without a mass loss from raw label multiplicity. The common-radius departure calculation (project file archive/legacy/uniform-turnover/departures.md at c87e930c) counts one free factor. That count can fail here by §17. Arithmetic §§1–4 also give a short alternate determinant proof relative to both retained fractions. All arithmetic arguments used for §§1,3–15,17–18 are included. No literature priority claim.

20. The two-step endpoint note, Fresh §§1–4 and remainder reconstruction address recovery of whole ladders or tight sublists under a prefix or majority. None is used. The strongest objection to check here is the density transfer in Thin intervals §§5–8, especially in highly asymmetric boxes. The proof uses a fixed positive budget before the large-list limit. In [Half](half.md), the raw mean calculation gives a separate check of how much loss merging can cause. The next missing implication for an unrestricted race is a reason to find a core satisfying (A) with remaining mean at most one, or a way to resolve the forced common grid when separation fails. The ladder itself prevents universal positive strict length.

21. Exact replay and output include the two scaled grids, consecutive ladders, large relative denominators, mixed scales, different elected wings, signed pair counts, determinant coefficients, four-corner cancellation, primitive coincidences, exit-entry costs, the reduced-sum packing bound and §§17–18. Finite arithmetic checks do not prove the limiting bounds. Fetch and startup succeeded at c87e930c7bb86c22f7d27bd0bf7ac010cb61493d. Logs are in work/. No project edits.
