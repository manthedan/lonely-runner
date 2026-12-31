# Phase 6 independent audit of THM_FRONTIER_REPLICATION_LIMIT

**Step 1. Verdict before consulting the alternative.** Accept the exact unrestricted entry conditional on THM_REPLICATION_CALIBRATION as stated. No mathematical repair needed. Read “the same number” in main Step 5 as “up to O_R(1)” because the template need not have exactly m sites. The proof below checks auxiliary estimates from definitions to avoid enlarging the assumed bounded statement. It uses no assumption on the rate of either cutoff error beyond that statement.

**Step 2. Identity and dependencies.** Paths in this report refer to the earlier frozen submission. The main proof now explicitly includes the bounded discrepancy in Step 23 of this report. The standalone candidate05/manifest.sha256 has SHA-256 `afd09be9dbd7e18c96bb2ab42095e0eae6a36a0ebd8992fdb9c74a7360a9e588` (29 entries matched). I reviewed delta_claims.jsonl entry 2 against main blueprint.md Steps 1–7 and projection.md P1–7, with entry 1 and the definitions of delta_objects.yaml. Current inputs use base 0b4626126a12a1918d2c43e3ccc4c1673dc3a7e7, native/claims.jsonl and native/objects.yaml. This is AI review only.

**Step 3. Scope.** The six input snapshots match the current cards in that export. Both candidate entries equal the phase brief. Use integer $`N\ge3,Q\ge1`$, $`m\to\infty,\ m=o(N),\ \log^*N=o(m)`$, with no restriction on Q or height. Write $`S(V)=\{\tau\bmod 1:\|v\tau\|>1/N\ \forall v\in V\}`$, $`P(V)=N^2|S(V)|`$, and $`G=\inf P(V)/m^2`$. Remove $`Qq`$ for m distinct $`q\in[1,N-1]`$, then insert m distinct positive integers outside that whole progression. Put $`d=N-q`$. In Steps 4–15 sites are indices q, afterwards depths d. Endpoints are null for each finite list.

## Tightness at bounded price

**Step 4. P1, lines 7–11 [THM_REPLICATION_UNPAIRED].** Suppose $`P\le K_0m^2`$. Choose the least integral $`t`$ with insertion $`Qtq`$ and $`td<N/2`$ if possible. Then $`t\ge2,\ d<N/4,\ \lceil tq/N\rceil=t`$, hence no insertion serves two sites. For u unpaired sites exactly u insertions remain unchosen, including all k nonintegral ratios to Q. If $`u>0`$, use $`j=u,\ k\le u`$ and drop the nonnegative depth term to get

```math
(K_0+12)m^2\gg u^2\log(eN/u)\exp(-(\log\log\log N)/u).
```

The multiplier of $`u^2`$ is $`\gg\log N/\log\log N`$ for $`u\le\sqrt N`$, and asymptotic to the divergent logarithm otherwise. Thus $`u=o(m)`$ also along subsequences containing zeros.

**Step 5. P2, lines 15–22 [THM_REPLICATION_CENTERS, OBJ_REPLICATION_CENTRAL].** At paired q no original multiple remains. Among integral ratios the maximum reciprocal multiplier is $`1/t`$, since every smaller multiplier also qualifies. For reduced ratios $`a/b,\ b\mid Q`$, use one uniform $`Z\bmod Q`$ and $`D_q=\max_{q\mid a,\ b\mid Z}bq/a`$. With $`c_q=(2N/q)\sum_{d\le F<N,(F,q)=1}\mathbf E(d/F-D_q)_+`$, the sum over paired q is $`\le(K_0+12)m^2`$.
For fixed integral $`A\ge2`$ give each such q weight $`1/b`$ from each $`b>1,\ q\mid a,\ a/q<Ab`$. The distinct integer quotients of each row give total weight $`<A`$ per row. Thus at most $`2Ak=o_A(m)`$ sites have weight above half. Elsewhere with probability at least half every nonintegral term is $`\le1/A`$, by a union bound even for coincident lift events.

**Step 6. P3, lines 26–30 [LEM_SHELL_TOWER].** Fix $`0<\alpha<1/4`$. Discard at most $`\alpha m`$ sites with $`c_q>K_1m,\ K_1=(K_0+12)/\alpha`$, plus the exceptions for $`A=2`$. The count $`U(d)`$ of units modulo q in $`(d,5d/4)`$ satisfies $`3U(d)/10\le c_q`$, since $`5d/4<N,\ d/F>4/5,\ \Pr(D_q\le1/2)\ge1/2`$. Apply the shell lemma with $`i=m,\ n=N`$ to consecutive remaining depths above $`X=\exp((\log m)^4)`$. Discard at most $`1+\log^*N=o(m)`$ such depths. This alone needs the iterated-log hypothesis.

**Step 7. P4, lines 34–36 [LEM_PREFIX_SIEVE].** Remove $`d<\alpha m`$, losing at most $`\alpha m`$. The indices lie in a length-X interval starting at $`\max(1,N-X)`$. Pad to m distinct positive integers there. Put $`Y=(\log m)^8,\ B(q)=\prod_{p\mid q,p\le Y}p/(p-1)`$. With fixed integer $`K\ge2/\alpha`$, the shell length $`d/4\ge m/(8K)`$, supremum five times its length and $`\le KX`$ allow $`U(d)\ge d/(8B(q))`$ outside $`o_K(m)`$ exceptions. Hence $`d\le D_1mB(q)`$ with $`D_1=80K_1/3`$.

**Step 8. P4 tail.** On a positive interval of length L expand $`B(q)^2`$ in squarefree divisors with prime coefficients $`c_p=(p/(p-1))^2-1`$. The length term has factor at most $`\prod_p(1+c_p/p)<\infty`$, and rounding costs at most $`\prod_{2\le j\le Y}(j/(j-1))^2\le Y^2`$. For $`2^jB<B(q)\le2^{j+1}B`$ count the entire possible interval of depths $`\le2^{j+1}BD_1m`$, cutting off nonpositive q. Divide by $`(2^jB)^2`$ and sum over $`j\ge0`$. The resulting $`O(D_1m/B+(1+Y^2)/B^2)`$ is $`\le\alpha m`$ eventually for fixed large B. Choose integer $`C\ge\max(1,D_1B)`$. On the retained sites $`B(q)\le B,\ \alpha m\le d\le Cm`$.

**Step 9. P5, line 40.** Fix a large integer T after B, then $`K\ge T+2/\alpha`$. Reapply Step 5 with $`A=T`$ and the prefix sieve simultaneously for all full dyadic blocks $`(F_0,2F_0)`$ with $`F_0=2^j d,\ 2F_0\le Td/2`$. Their lengths are $`\ge\alpha m`$, their endpoints $`\le KX`$ and eventually $`<N`$. Outside common $`o_{K,T}(m)`$ exceptions each has at least $`F_0/(2B)`$ units. If $`t>T`$, on an event of probability at least half each unit pays $`d/F-1/T\ge d/(4F_0)`$ or more. Including the $`2N/q`$ factor gives $`c_q\ge\lfloor\log_2(T/2)\rfloor d/(8B)>K_1m`$ for sufficiently large fixed T.
For any $`0<\delta<1`$, choose $`3\alpha<\delta`$ first. The three tests (paired, $`d\le Cm,\ t\le T`$) therefore fail at only $`s\le3\alpha m+o(m)\le\delta m`$ sites eventually. Auxiliary exclusions used in the proof need not be dropped in the actual projection.

## Directed comparison, including all lifts and arbitrary discard counts

**Step 10. P6, line 44 [THM_REPLICATION_CELLS].** Keep the set D passing the three tests with their chosen partners and restore all other originals, forming $`V_D`$. Thus $`S(V_D)\setminus S(V)`$ requires a hit by one of the s discarded insertions. Some original fails by spacing $`0,x,\ldots,(N-1)x`$, $`x=Q\tau\bmod1`$. The failing q belongs to D and has a reduced center because every proper divisor is retained. Use positive charts $`x=(h+z/N)/q,\ 0<z<1,\ (h,q)=1`$ and reflection, with unique $`F\in[d,N),\ hF\equiv-1\bmod q`$. Reflection permutes the lifts. All lifts $`\tau=(j+x)/Q`$ over surviving x clear $`V_D`$, as all its speeds are divisible by Q.

**Step 11. P6 exposure.** Every such q failure, including either member of a pair, needs $`z>1/t`$ by its own insertion. A single requires $`z<d/F`$, hence $`F<td\le TCm`$. A pair has $`F\in D`$. Each F fixes h and the two signs have total density $`2N/q<3`$ in price per unit z. The q exposure is at most $`3(TC+1)m`$. Charging pairs at both indices is safe in this upper bound.

**Step 12. P6, line 46, nonzero residuals.** This uses the argument of base/native/replays/replication/chair/scattered/blueprint.md U4 beyond the literal centers card, reproduced here. A discarded $`a/b`$ hit requires $`|ax-j'|\le b/N,\ b\mid aj+j'`$ for an integer $`j'`$. Put $`f=ah-qj'`$, so $`|Nf+az|\le bq`$. Nonzero f is a multiple of $`g=(a,q)`$, with at most $`2(bq+a)/(Ng)`$ possibilities. Each allows at most g residues h, each fixing $`j'`$. The lift fraction is $`1/b`$ by $`(a,b)=1`$. The x length times that fraction is at most $`\min(1/(Nqb),2/(Na))`$. Thus cost per q and row including reflection is at most

```math
4(bq+a)\min(1/(bq),2/a)\le 4(1+2)=12.
```

This counts all possible integer labels even when $`b>N`$. Summing costs $`\le12s|D|\le12ms`$ regardless of how many chosen partners were dropped.

**Step 13. P6, lines 46–50, zero residuals.** If $`f=0`$, then $`q\mid a,\ l=a/q,\ z\le b/l`$, so $`l<bt`$. For $`b=1`$ this is impossible since $`l\ge2,\ ld<td<N/2`$ would improve the chosen t. For $`b>1`$ the congruence becomes $`b\mid qj+h`$, since $`b`$ is coprime to both q and l. This selects exactly $`1/b`$ of lifts, with no independence needed across rows, signs or sites. For a single row the distinct l satisfy

```math
0<lN-a=ld<btd<bN/2.
```

Thus at most $`\lceil b/2\rceil\le b`$ sites can contribute. Summed zero-residual exposure from this row is at most $`3(TC+1)m`$, including all its central contacts. There are only $`k\le u`$ such rows. This proves $`N^2|S(V_D)\setminus S(V)|\le12ms+3(TC+1)mu`$. Multiplying s by the cutoff-dependent constant instead would not suffice.

**Step 14. P7, lines 54–58.** Choose s unused depths through m (at least $`m-|D|`$ available), omit there and double, obtaining B. Eventually $`4m<N`$, so these new sites have $`2d<N/2`$. All new insertions exceed the progression, and the ceiling rule precludes collisions. A new success relative to $`V_D`$ requires a failure at a new site. There are at most d single labels $`d\le F<2d`$ and at most $`m-1`$ pair labels. Thus $`N^2|S(B)\setminus S(V_D)|\le6ms`$. Both omission and insertion sets retain the $`|D|`$ original choices, so each needs at most s substitutions (symmetric difference at most $`2s`$).

**Step 15. Main Step 3.** Combine the two directed bounds. For fixed $`\delta,C,T`$ the normalized increase is $`\le18s/m+3(TC+1)u/m\le18\delta+o(1)`$. No monotonicity or restriction on discarded heights is used. Only $`u/m\to0`$ pays the cutoff factor.

## Main Steps 2, 4–6 and the exact bounded interface

**Step 16. Assumption and auxiliary constants.** Use the entire THM_REPLICATION_CALIBRATION entry, including both penalties for every sufficiently large fixed R, and its doubling upper construction along arbitrary sizes with C allowed to depend on the accuracy. Specifically, for m omitted depths $`H\subset[1,Cm]`$ and one integral multiplier $`2\le t_d\le T`$ each, put $`a_d=dM/(m\rho_d),\ H_R^*=\{1\le d<N:a_d<1\}`$. Assume

```math
P/m^2\ge\gamma_R+\frac{10^{-4}}{Mm}\left(\sum_{d\in H,\ t_d>2}W_d+\sum_{d\in H_R^*\setminus H}(1-a_d)\right)-O_{C,T}(1/R)-o_{C,T,R}(1),
  \qquad\gamma_R\downarrow\Gamma_2.
```

We do not assume its proof. The following checks justify the height and price identities referred to in main Steps 5–6 from OBJ_REPLICATION_DOUBLING_PRICE and the defining equation in bounded/blueprint.md Step 3.
Use independent prime flags r of means $`1/p`$ through R, with law $`\mu`$, and physical flags $`r_d`$ of divisibility of $`N-d`$. Write $`W(r)=\prod_{2<p\le R}(1-1/p)^{r_p},\ K(r,s)=(1-r_2)\prod_{2<p\le R}(1-r_ps_p)`$, and $`W_d=W(r_d),\ \rho_d=\rho(r_d)`$.

**Step 17. Moments [bounded/certificate.md A1 subset, independently checked in verify.py].** Write $`V=1/W`$ here for the inverse prime weight, $`A=51/50,\ b=\log 2-1/2`$. The products for $`\mathbf EV^j`$ have factors $`1+((p/(p-1))^j-1)/p`$ for odd primes. For $`j=1,2,20`$ multiply through 3000 and bound the remaining factor by $`1+j/(3000-2j)`$. Indeed $`(1+1/(p-1))^j\le(1-j/(p-1))^{-1}`$, hence the log tail is at most $`j/(3000-j)`$ by telescoping over all larger integers and $`\exp u\le1/(1-u)`$. The bounds are $`1.297,1.775,264000`$.
For $`R\ge11`$ condition on flags at $`3,5,7,11`$, writing $`V=wZ`$ with w their product of inverse factors. Bound $`\mathbf E(V-2)_+`$ conditionally by the smaller of $`(w-2)_++w(\mathbf EZ-1)`$ and $`19^{19}w^{20}\mathbf EZ^{20}/(20^{20}2^{19})`$ (maximize $`(v-2)_+/v^{20}`$). Divide the moment bounds by the four prime factors. The 16-mask average is $`<1/200`$.

**Step 18. Heights.** For $`B(v)=\int_{\min(v,1/2)}^{1/2}u/(1-u)\,du,\ L(v)=\log\max(1,v-1)`$, use

```math
D_f(x,r)=x[bW(r)+\mathbf E_s K(r,s)B(f(s)/x)-\mathbf E_s K(s,r)L(f(s)/x)].
```

For $`1\le f\le AV`$ the defining $`D_f(x,r)/x`$ is continuous nondecreasing in x since B decreases weakly and L increases weakly. At $`x=1`$, $`D_f\le b`$. At $`x=AV(r)`$, the negative integral times x has magnitude at most $`A\mathbf E(V-2)_+/2<b(A-1)`$ since $`xL(f(s)/x)\le(f(s)-2x)_+`$ and $`K(s,r)\le1-s_2`$. Here $`b>193/1000`$ follows from the first three terms of the odd log series at $`1/3`$. Thus there is one positive crossing of b. It increases weakly in f. Iteration from 1 converges on the finite flag space to $`1\le\rho\le AV`$ satisfying the equation. Thus $`1\le M=\mathbf E\rho\le1.324`$.

**Step 19. Finite price identity.** With $`h_x=h(x,r),\ h_e=h(e,s)`$, use $`d\nu=dx\,d\mu(r)`$ on positive x and flags. The infimum $`\gamma_R`$ at mass one, $`0\le h\le1`$, is for

```math
b\int xWh_x\,d\nu+\iint_{0<e<x/2}K(r,s)\frac{e}{x-e}h_x(1-h_e)\,d\nu(x,r)d\nu(e,s).
```

The all-primes version defines $`\Gamma_2`$. For the finite R functional alone, lower the pair factor $`h_x(1-h_e)`$ by $`\mathbf1_{x/\rho(r)<e/\rho(s)}(h_x-h_e)`$. Finite cost implies finite first position moment since $`\min W>0`$ for fixed R. Both resulting integrals converge absolutely because the incoming position ends at $`x\rho(s)/\rho(r)`$. Integrating outgoing from that same threshold to $`x/2`$, and incoming from $`2x`$ to that threshold (empty intervals zero), yields coefficient $`xD_\rho(\rho(r),r)/\rho(r)=bx/\rho(r)`$ including the linear term. The resulting linear integral is minimized at mass one by filling $`x/\rho<1/M`$, where the lowering is exact. Hence $`\gamma_R=b/(2M)`$. This uncapped computation is only for the finite price identity, with no inference about the bounded physical comparison.

**Step 20. Main Step 4, line 36.** Write $`G_{\mathrm{double}}`$ for the infimum restricted to legal all-double lists. For each $`\eta>0`$ the doubling construction gives $`\limsup G\le\limsup G_{\mathrm{double}}\le\Gamma_2+\eta`$ along every admissible sequence. Take $`P/m^2\le G+1/m`$, possible without attainment. Its price is bounded after normalization. For fixed $`\delta`$, use Step 15 and the bounded lower comparison with fixed C,T and R, dropping the penalties. Send sizes to infinity, R to infinity at those C,T, then $`\delta\downarrow0`$. This gives $`\liminf G\ge\Gamma_2`$. Failure of uniformity selects a violating sequence of Q, already covered. No single fixed box must attain the limit.

**Step 21. Main Step 5, lines 40–46.** At common $`N,m,Q`$, project both near minimizers with common $`\delta,C,T`$, then choose a common sufficiently large fixed R so the $`O_{C,T}(1/R)`$ term costs $`\le\delta`$. For either projection let $`\mathcal L`$ be the sum of the two raw penalties in main Step 2. Using $`\gamma_R\ge\Gamma_2`$,

```math
\limsup \mathcal L/m\le19\cdot10^4\cdot1.324\,\delta.
```

R is now fixed as m grows. The upper bound has an absolute coefficient.

**Step 22. Reference ranks.** At residue modulo the product of primes through R, $`\rho_d=\rho(r(N-d))`$ is fixed. For $`0\le v\le1`$ the test $`a_d=dM/(m\rho_d)<v`$ cuts out an interval of length $`vm\rho_d/M`$, eventually below N uniformly in residues. Each residue contributes its length divided by the modulus plus $`O(1)`$. A full residue system gives exactly the product flag law by Chinese remaindering, for every shift N. Hence the count is $`vm+O_R(1)`$, uniformly in v, and

```math
\sum_{H_R^*}W_d^{-1}=m\,\mathbf E(\rho V)/M+O_R(1)
  \le A m\,\mathbf EV^2/M+O_R(1).
```

No equidistribution on the omissions themselves is assumed.

**Step 23. Counting discrepancies.** Each missed rank below $`1-\sqrt\delta`$ costs at least $`\sqrt\delta`$, and the remaining rank band contains $`\sqrt\delta m+O_R(1)`$ sites. Thus missing and extra counts both have limsup fraction $`O(\sqrt\delta)`$, differing by $`O_R(1)`$. For occupied non-doubles in $`H_R^*`$, Cauchy–Schwarz bounds their count squared by $`\mathcal L\sum_{H_R^*}W_d^{-1}`$. Extra sites have already been bounded. Each projection therefore differs in both sets from the common template and its physical doubles by limsup fraction $`O(\sqrt\delta)`$. Reversing edits costs at most $`2\delta`$ in symmetric difference fraction per set. Triangle inequality and then $`\delta\downarrow0`$ give agreement up to $`o(m)`$. Injectivity of doubling gives at most $`o(m)`$ original omissions without their doubles, since each requires an omission or insertion discrepancy. This never sends R to infinity simultaneously with m.

**Step 24. Main Step 6, line 50.** Steps 18–19 and the assumed $`\gamma_R\downarrow\Gamma_2`$ give $`\Gamma_2\ge b/(2\cdot1.324)>0`$. Fill $`x<6/7`$ and continue to $`9/7`$ on flag $`r_3=1`$. Mass is $`6/7+(3/7)/3=1`$ and every $`e<x/2`$ is filled. The infinite product has $`\mathbf EW=\prod_{p>2}(1-p^{-2})=8/\pi^2`$ by bounded convergence, unique factorization and $`\sum n^{-2}=\pi^2/6`$ (Parseval for x on $`(-\pi,\pi)`$). At 3, $`2/9`$ replaces $`8/9`$ for $`\mathbf E(Wr_3)`$. Thus the price is $`b(36+45/4)\mathbf EW/98=27b/(7\pi^2)<4b/\pi^2`$.

## Cross-check, adversaries and disposition

**Step 25. Alternative consulted after independent verdict and first physical replay.** In reduction/blueprint.md Steps 11–15 the alternative orients pairs at larger depth d. A hit by a deleted partner $`t(N-e)`$ with $`e>d`$ would yield $`j'=-f\in[0,t]`$ and $`j'F+t(e-d)\equiv0\bmod q`$. On singles $`zF<d`$ bounds that positive expression by $`<q(te+F)/N<q`$. On pairs replace F by $`F-q<d`$, obtaining at most $`te<q`$. Thus later deletions cause no hit in that route.

**Step 26. Alternative constants.** At depth limit $`m\le L<N/4`$ designating and doubling at most u sites costs $`3u(L+m)`$ on incident charts. At most $`2u`$ unchosen or changed rows cost $`24mu`$ off zero. Each unchosen row has at most $`aL/(N-L)^2`$ further central sites after designation, each costing $`\le4N^2/a`$. Their total is $`\le8Lu`$. The sum is $`\le38Lu`$, within $`40Lu`$. Clipping k large multipliers and filling $`\ell`$ sites then cost $`12mk+6m\ell`$, with $`k,\ell\le\delta m`$ and $`L=Cm`$. This also suffices. Steps 16–19 have compatible quantifiers. Historical references to “local L3” and a deeper split in Steps 7–8 do not describe the current P3 page. Step 8 is dispensable. The new P6 needs neither designation nor a later-partner exclusion.

**Step 27. Test method [verify.py, results.txt].** For ordinary physical lists use oracle.exact_p_N on V and on the two projected lists (divide out their common Q). Exact directed changes use the identity $`|S(A)\setminus S(B)|=p_N(A)-p_N(A\cup B)`$. Independently partition the positive cells at all retained partner boundaries, check the actual failing frame indices at interior midpoints, and count pairs with half weight per q for union prices. For each discarded row check zero and nonzero charges by explicit physical lift enumeration and by the periodic integration below. Test both stages against the directed changes, including $`12ms+3(TC+1)mk`$ with k the actual count of nonintegral rows and $`6ms`$ for filling.

**Step 28. Arbitrary-height control.** At x, integers $`j'`$ with $`|ax-j'|\le b/N`$ represent distinct lift classes as $`2b/N<b`$. Their count a.e. is $`\lfloor ax+b/N\rfloor-\lfloor ax-b/N\rfloor`$. Average by b and integrate using primitive $`G(y)=y\lfloor y\rfloor-\lfloor y\rfloor(\lfloor y\rfloor+1)/2`$ for the floor, with change of variable $`y=ax\pm b/N`$. For one extra row this computes the exact price on terminal frames using the retained-partner cells. It matched direct oracle prices in the small controls. The four giant cases use this formula on physical lists at $`N=31`$ with an 88-digit numerator and denominators up to 138 digits. Full-height enumeration is omitted there.

**Step 29. Hostile contacts.** At $`N=37,Q=23`$ the single insertion 1260 has positive central charges at all $`q=28,30,35,36`$. At $`N=25,Q=12,q=23,h=11,z=3/5`$, four rows hit 8 of 12 lifts with marginals totaling 19 of 12. At $`N=151,Q=2`$ omit indices 127 and 150 and insert 762 and 127. One central contact alone costs more than 12. Thus a per-row bound of 12 including zero would be false. At $`N=32`$ the test distinguishes $`2td=N`$ from strict pairing and checks least-partner choice.

**Step 30. Many discards and direction.** For even m, $`N=8m+1,\ Q=1`$, triple depths $`1,\ldots,m/2`$ and double the rest through m. Every site pairs, yet $`C=1,T=2`$ discards $`m/2`$ partners. At $`m=4,8,12`$ they give $`N^2|S(V_D)\setminus S(V)|>0`$ even though the signed price difference is negative. At $`N=83,Q=1`$, omit $`82,76,68,64`$ and insert $`246,152,136,128`$. For $`C=5,T=2`$ both signed increases are positive, $`P_D-P=49433389/160187328`$ and $`P_B-P_D=83/82`$. Charging only the u unchosen rows would miss the first increase since $`u=0`$.

**Step 31. Scope checks [main Step 7].** The $`N=13`$ intervals and strict length $`1/117`$ match exactly and beat all 15 legal all-double choices (minimum $`3/286`$). At $`N=7`$ the doubled progression has only equality at best. For $`R=5`$, $`\rho=V\le15/8`$ already at the first iteration. Across 60 shift and size tests the reference count minus m ranged from −2 to 1. This illustrates the rounding qualification, without testing the penalty for small R. No test certifies asymptotics. Base lint, graph summary, the native oracle, the strict verifier syntax check and two byte-matched optimized replays passed. No test failures were observed.

**Step 32. Limits of inference.** The counterexamples in reduction Steps 20–21 are consistent. With $`N=2^{m^4}`$, bounded price forces $`u=0`$ by Step 4. Replacing one unique partner by a fresh speed above $`QN^2`$ creates an unpaired site and $`P+12m\gg\log N/\log\log N`$. Likewise for primes $`q\to\infty,\ m=\lfloor(\log q)^{1/4}\rfloor,\ N=q+m^3`$, forcing q into an all-double omission set gives $`P+12m\gg m^3`$ by its unit shell. The obstruction in price/blueprint.md Step 28 concerns growing R during the size limit. No converse, unrestricted Lonely Runner statement or conclusion for comparable $`m,\log^*N`$ is justified.

**Step 33. Decision.** The strongest potential defect would be paying the cutoff-dependent central bound on all s rows or assuming independent lifts. Steps 10–15 rule out both. No rejection of the implication is warranted. If the bounded premise is rejected or only its lower limit is available, withhold the full entry and any closure. The staged result itself is PROVED_UNAUDITED, with direct draft dependency THM_FRONTIER_REPLICATION_LIMIT → THM_REPLICATION_CALIBRATION. I did not audit that physical comparison or its full arithmetic certificate. Subject to their verification and review of the unrestricted entry, the conclusion answers every mathematical part of OPEN_REPLICATION_LIMIT. No other open question is resolved here. No claim promotion.
