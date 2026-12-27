# Independent review of ordinarythree at height 9/4

**Verdict — repair required, theorem recovered.** The submitted arithmetic is reproducible. The submitted proof of the Ordinary implication fails at Steps 3 and 5. Twelve radial rows omit possible hits, and the certificate uses four of those rows. The replacement below uses the same Ordinary tests and the same floor. Its independent exact certificate proves the conclusion, even with $`\delta=10^{-18}`$. No changes were made to the submitted package or repository.

Reviewed base `fd415a457ea57c60f2c91c7027577ad0768629b2`, submitted manifest SHA256 `9be0860b5221dc1d291073d942853ba104fa0bbdbd604ab25f3c993d8d657faa`. All eight source digests and the supplied replay passed. The repository lint, graph startup queries and native oracle passed.

## 1. Blocking defect and exact repair

For $`q=x<n`$, the entire speed set hitting **any** given reduced numerator is $`\{mx:1\le mx\le H\}`$. There are exactly three multiples for $`9n/16<x\le3n/4`$. For $`n=96`$, $`H=216`$, the orders $`39`$ and $`51`$ (both $`3\bmod6`$) give respectively $`\{39,78,117,156,195\}`$ and $`\{51,102,153,204\}`$. The extra hits persist over intervals of positive length. The alternative pure triple in `mixed/third` Step 3 below $`7/12`$ uses $`3n<q<4n`$, outside the specified family.

In `rows.py` at the first `yield terms, 2` of `radial_rows`, append the following terms **before** yielding, leaving the D2 prefix intact.

```python
if i in (3, 4):
    for m in (4, 5):
        for t in range(m*i, min(m*(i+1), 18)):
            if m == 4 and r in (0, 3):
                terms.append(v(t, 0))
            else:
                terms.extend(mean(t, m*r))
```

The $`4x`$ term for $`r=0,3`$ costs only one $`Z`$ per output bin, since $`4x\equiv0\bmod12`$. The $`5x`$ term occurs only in bin 3 of the root, with outputs clipped to bins 15–17. The sorted order retains all indices. The changed rows with positive old weights are 793, 873, 947 and 1139, used in 9, 320, 10 and 1901 leaves respectively (zero-based indices). Reusing the original weights on the corrected pool fails in **389 of 1906 leaves**, minimum $`1009216589710<1152000000000`$ on path `LLRRRRRRLRR`. The failure concerns the proof. The repaired system below still forces positive mass.

## 2. Scope, normalization and floor

Let $`H=\lfloor9n/4\rfloor`$ and let $`V_n\subseteq[1,H]`$ be integer sets of size $`\le n+o(n)`$ missing $`o(n^2)`$ reduced fractions in the following ranges. Take any weak subsequential density $`f`$ of $`n^{-1}\sum_{v\in V_n}\delta_{(v/n,v)}`$ against length times profinite Haar probability, with the four floor bounds below. Ordinary here needs only $`1\le q<n`$, $`n<q<2n`$ and $`H<q<3n`$, with a hit at reduced $`b/q`$, $`0\le b<q`$, meaning $`\|vb/q\|\le1/n`$ for some $`v\in V_n`$. The fuller sprint family implies this. Actual $`p_n\to0`$ also suffices for the tests. Discard orders within $`\eta n`$ of $`n,2n,3n`$ for $`0<\eta<1/2`$, costing $`O(\eta n^2+n)`$. At every remaining miss the mesh gives distance $`\ge1/n+\eta/(3n)`$ for every speed. Arcs of radius $`\eta/(20n^2)`$ stay strictly clear by $`H\le9n/4`$ and are disjoint by reduced-fraction spacing $`\ge1/(9n^2)`$. Take $`n\to\infty`$ then $`\eta\downarrow0`$.

Use $`t=v/n`$ and bins $`J_i=(i/8,(i+1)/8)`$. In a cylinder $`a\bmod d`$ let $`F_{d,a}(t)`$ mean conditional density with respect to uniform Haar measure within the cylinder. It is the weak density of counts normalized by $`d/n`$. The bin **mean** thus uses $`8d/n`$. The five nonzero classes modulo six have $`d=6`$. The two refinements $`Z,B`$ of zero have $`d=12`$ and residues $`0,6`$. The unrefined zero mean is $`(Z+B)/2`$. Writing $`X`$ for the 126 bin means, $`c_j=12/d_j`$, gives $`c\cdot X=96\int f\le96`$. These are continuous variables. Only the bounds of $`12X`$ are integral. Open endpoints have zero limit mass by domination.

Only the bound $`X_{i,r}\ge5/12`$ for $`i=14,15`$ and $`r=1,5`$ is needed. `THM_W80E_UNIT_MEAN_EXT` (Wave 80E Step 4, audited, graph assurance unconditional at this base) gives the stronger pointwise bound for **actual Case 1** profiles. Indeed $`(3-C)/3=1/4`$, and conditioning its $`\mathbb Z_2^\times\times\mathbb Z_3^\times`$ statement on either unit class gives the asserted mean by Fubini. It supplies no floor for arbitrary Ordinary sequences. The implication from the four explicit bounds uses no ray theorem. The actual Case 1 application has the dependency path `THM_W80E_UNIT_MEAN_EXT → THM_UNIT_MEAN → THM_ALL_RAYS`.

## 3. Strict hit sets and boundary corrections

Here $`x,y,q`$ are positive integers. In the transfer argument we also use $`x,y`$ for their real locations after division by $`n`$. If $`b=a^{-1}\bmod q`$, hits satisfy $`v\equiv ja\bmod q`$ with $`|j|\le\lfloor q/n\rfloor`$ in the tested ranges. Use coprime $`x,y`$.

* T uses $`q=x+y`$ between $`n`$ and $`2n`$, $`a=x`$. The conditions $`q+x,q+y>H`$ and $`2q>H`$ leave $`x,y,q`$.
* M and M+ (the draft's M with possible $`2y`$) use $`H<q=x+2y<3n`$, $`a=y`$. Since $`q>H`$, the hits are exactly $`\{x,y,x+y,2y\}\cap[1,H]`$ in the specified region. M has $`2y>H`$. M+ retains this term only where eligible. Three of the eleven M+ segments cross above $`2y=9n/4`$. The object card needs the intersection and the lower endpoint $`2n`$ when $`y=n`$. At $`n=80`$, $`(x,y)=(1,91)`$ gives hits $`1,91,92`$ and $`(21,80)`$ gives $`21,80,101,160`$.
* D2 uses $`n/2<x<3n/4`$, $`9n/4-x<y<3n-2x`$, $`q=2x+y`$, $`a=x`$. Then $`q-x=x+y>H`$ leaves $`x,2x,y`$. The segment $`y/n=9/4-x/n`$ is a **limit from above**. At equality the draft's strict inequality is false, e.g. $`n=80,x=41,y=139`$ admits $`180`$ too.

For each fixed geometry $`(q,b)`$ recovers the indicated inverse representative in $`(0,q)`$ and then both inputs. The transformations to two of $`x,y,x+y`$ have determinant $`\pm1`$. Thus missed pairs cost $`o(n^2)`$, also in survivor coordinates. In T, interchanging $`x,y`$ as inverse representative simply changes the sign of $`b`$.

## 4. Independent transfer for linear rows

The submitted Step 4(2) compares finite indicators to limiting means pointwise. That comparison is invalid. For its pivot argument one must first pass the union indicator to a weak limit. With $`y\equiv\ell\bmod12`$ the limit is at most $`F_{12,\ell}(y)+F_{24,2\ell}(2y)\le F_{12,\ell}(y)+2Z(2y)`$. The factor two may be necessary. A pivot in a prescribed mod-12 lift still has the same limiting coprimality mark at primes $`\ge5`$ by the Chinese remainder theorem and the reciprocal-prime tail. In all four pivot cases the varying undoubled labels are affine with coefficient $`\pm1`$ in a mod-6 trial, while varying $`2y`$ has coefficient $`\pm2`$. The fixed-$`x+y`$ T case indexes distinct numerators. Pivoting at $`x`$, $`y`$ or $`x+y`$ preserves the coprimality test against the other coordinate. In a compatible mod-6 trial of integer length $`L`$ the count is $`L\lambda_6/6+O(\sqrt n)`$ by inclusion-exclusion, even for a mod-12 pivot. The pivot uses normalization $`12/n`$ if refined, but the trial still uses $`6/n`$.

For completeness the needed mark bound also holds in every such lift. Let $`\Lambda=\prod_{p\ge5}(1-1/p)^{B_p}`$ for independent Bernoulli bits with probabilities $`1/p`$. Finite-prime equidistribution and the $`O(1/Y)`$ average of $`\sum_{p>Y,p\mid x}1/p`$ in each fixed cylinder give this law independently of position. Since $`\sum_{p\ge5}1/(p(p-1))\le1/4`$, the inverse moment is at most $`1/(1-1/4)=4/3`$ by the product expansion. Markov on $`\Lambda^{-1}-1`$ gives $`\Pr(\Lambda\le z)\le z`$ up to $`z=2/3`$. For $`0<t=1-z\le1/3`$ take odd $`A\ge3`$ within one of $`1/t`$. Avoiding primes through $`A`$ costs a factor at least $`\sqrt{3/A}`$ by odd telescoping. The remaining mean reciprocal sum is at most $`\sum_{m>A,\ m\ {\mathrm{odd}}}(m^2-1)^{-1}=1/(2(A+1))\le t/2`$, so $`\Pr(\Lambda>z)\ge\sqrt{3/A}/2>t`$. Endpoints are immediate. Below is a direct replacement proof requiring no mark domination lemma.

Take any fixed product of real intervals strictly inside a T, M, M+ or D2 region. Fix compatible classes $`r,s\bmod6`$ for $`x,y`$, so $`\gcd(r,s,6)=1`$. For a line row choose uniform lifts modulo 12 subject to the prescribed lift of the unique zero class among $`x,y,x+y`$, if present. For D2 use all lifts. Choose $`P\ge5`$ fixed, $`M_0=12\prod_{5\le p\le P}p`$ over primes. At each such $`p`$ choose a projective line in $`\mathbb F_p^2`$ with probability $`1/p`$ for each of the three kernels of $`x,y,x+y`$ and $`(p-3)/(p(p-2))`$ for each of the remaining $`p-2`$ lines. Choose a uniform nonzero vector on it. Each linear label is uniform modulo $`p`$ by its kernel probability and scaling. Different primes are independent. Given residues modulo $`M_0`$, sample the two integers independently in their intervals and residues.

No prime through $`P`$ divides both inputs. Relative to uniform pairs the weight is $`O(\sqrt P)`$ for large $`n`$ at fixed $`P`$. Indeed the local ratio is at most $`p/(p-1)`$, and $`(1-1/m)^2\ge(m-2)/m`$ telescopes over odd $`5\le m\le P`$. In the fixed intervals pairs with some common prime $`p>P`$ have unweighted fraction $`O(\sum_{m>P}m^{-2})`$ by counting multiples through $`O(n)`$. Using bounded reuse for coprime misses, after $`n\to\infty`$ then $`P\to\infty`$ the limsup probability of missing all labels is zero.

For fixed residues the limiting expectation of each label indicator is its conditional density averaged against the corresponding real projection. For $`x+y`$ this follows by counting representations at each integer sum in the right residue. The count is $`n/M_0`$ times the length of the first interval intersected with the reflected translate of the second, plus $`O(1)`$. This gives the convolution weight by weak convergence. Doubling sends a fixed $`d`$-class uniformly to the specified $`2d`$-class, with the real length also doubled. These statements concern one label at a time. There is no independence assumption on three selections.

For a line the undoubled means are therefore precisely the three stored classes, including either chosen lift of zero. If $`s=0`$, doubled $`y`$ costs at most $`2Z`$ as above. If $`s=3`$, $`y`$ retains both lifts and $`2y`$ costs exactly $`B`$ in the average, safely enlarged to $`2B`$. Otherwise its fixed class modulo 12 costs at most twice its coarser mean. In D2 keep the exact conditional mean at $`2r\bmod12`$ for $`2x`$. Applying the union bound on arbitrary interior rectangles gives the corresponding sum of means $`\ge1`$ almost everywhere by differentiation.

Contract any closed segment toward a strict interior point of its region and perturb by small translations to good parallel segments by Fubini. All used projections have nonzero slopes, so translation and dilation continuity in $`L^1`$ returns the desired integral as the perturbations and contraction vanish. This handles T boundaries, $`q/n=9/4`$, $`q/n=3`$, and D2. Extend densities by zero above height. In eighths a projection of slope $`d`$ contributes $`2/|d|`$ per traversed bin at row right side 2. Doubled $`y`$ with slope $`2k`$ and multiplier two gives $`2/|k|`$ per retained bin. No partial bin is rounded.

## 5. Radial forcing

For all but $`o(n)`$ roots $`x<n`$, some multiple through $`H`$ must be selected. Otherwise each bad root misses $`\varphi(x)`$ tests. In detail, $`\sum_{x\le n}\sum_{p\mid x}1/p\le n\sum_{m\ge2}1/m^2`$, so outside $`O(n/K)`$ roots the inner sum is $`\le K`$ and $`\varphi(x)/x\ge e^{-2K}`$. Trim $`x<\eta n`$, take $`n\to\infty`$, then remove the trim and let $`K`$ grow. For $`x<(3/8-\eta)n`$ one can instead force the pure pair $`x,2x`$ by using $`H+2x<q<3n`$, $`a=x`$. Inclusion-exclusion gives at least $`2\eta n\varphi(x)/x-O(\sqrt n)`$ coprime orders, distinct tests across $`(x,q)`$. The same exceptional-set argument applies. For $`3n/4<x<n`$ the multiple test already gives just this pair.

For root class $`r\bmod6`$ in bin $`i`$, count the available images $`mx`$ injectively. In a full output bin each containing stored cylinder modulo $`d`$ contributes at most $`(n/(8d))X_{j,c}+o(n)`$ selections. Divide by the root count $`n/48+O(1)`$ and multiply by two, giving coefficient $`12/d`$ for each such cylinder. Use $`mi\le j<\min(m(i+1),18)`$. The reached residues modulo 12 are $`mr,m(r+6)`$. Thus $`m=2`$ reaches just $`Z`$ or $`B`$ for $`r=0`$ or 3 respectively. For $`m=3`$ the pointwise subcylinder factor is three, canceled by spreading over three bins before the row factor two. In particular when $`3r\equiv0\bmod6`$ use $`Z+B`$ per bin. For bins $`3,4,5`$ the last possible multiplier is respectively $`5,4,3`$. This proves the corrected pure rows of §1.

In bins $`i=4,5`$ take the D2 limit. For $`r=0`$ use companion class $`b=1,5`$, for $`r=3`$ use $`b=1,2,4,5`$. The doubled class is exact and the companion term $`2X_{17-i,b}`$ is correct. For other roots choose $`b=3`$, allowed by coprimality modulo six. Combine roots $`r,r+3`$ for $`r=1,2`$. The two doubled lifts fill the entire class $`2r\bmod6`$. This gives
\[
 X_{i,r}+X_{i,r+3}+X_{2i,2r}+X_{2i+1,2r}+2X_{17-i,3}\ge2 .
\]
The last term vanishes under the zero-mass hypothesis. For $`i=0,1,2,6,7`$ the pure pair gives the same combined row without this term by disjointness of doubled lifts. No combined row is used for $`i=3`$.

## 6. Coupling on surviving rectangles

Write $`\epsilon=\int_{1<t<7/4,\ r=3\bmod6} f`$. The 23 rectangles (13 T and 10 M) use independent survivor coordinates $`u,v`$ and the missing label $`h=u+v`$ or $`v-u`$ inside the middle interval. The missing label has class $`3\bmod 6`$. Both survivor classes are prime to three and they have opposite parity. Interior strictness follows from invertibility of the two real coordinates and the corner checks.

Take $`M_1=6\prod_{5\le p\le P}p`$ over primes. Choose survivor residues uniformly in their classes modulo six conditioned on $`p\nmid h`$ for every $`5\le p\le P`$ prime. Sample the integers independently in their bins given the residues. No prime through $`P`$ divides both survivors. The local transition on a centered function is $`-g(\pm u)/(p-1)`$, since exactly one value of $`v`$ is excluded. The 2 and 3 factors are singletons. The tensor decomposition by nonempty sets of centered factors bounds the norm on the centered subspace by $`1/4`$. Residue marginals stay uniform. Thus for bin means $`X,Y`$ the probability that both survivors are absent is at least
\[
 D-\tfrac14\sqrt{DXY},\qquad D=(1-X)(1-Y),
\]
in the limit at fixed $`P`$. Indeed the conditional absence probabilities have means $`1-X,1-Y`$ and variances at most the Bernoulli variances. This uses full rectangles, avoiding any nonlinear averaging along a line.

Relative weight against independent sampling within the two mod-6 bins is at most $`(1+o(1))\prod p/(p-1)\le(1+o(1))\sqrt P`$. Missed tests cost $`o(1)`$ at fixed $`P`$. For common prime divisors beyond $`P`$, through fixed $`L`$ use the Chinese remainder theorem to get limiting probabilities $`1/p^2`$. The rest cost $`O(\sqrt P/L)`$ by counting both multiples. Let $`L\to\infty`$, giving total $`\le1/P`$. Each selected $`h`$ has at most $`n/48+O(1)`$ representations since $`u`$ determines $`v`$. There are at most $`(\epsilon+o(1))n`$ such labels and each marginal bin has $`n/48+O(1)`$ eligible inputs. Consequently
\[
 D-\tfrac14\sqrt{DXY}\le 1/P+48\sqrt P\,\epsilon .
\]
At $`\epsilon=0`$ take $`P\to\infty`$. This yields $`16D\le XY`$ including the endpoints. Hence $`X+Y\ge1`$, some endpoint is at least $`4/5`$, and for $`X\ge4/5`$ one has $`16(1-X)\le(16-15X)Y\le4Y`$. In each complete bipartite split at least one whole side is high, since two low vertices across it would be adjacent.

## 7. Exact contradiction and uniformity

The independently generated pool contains 1712 line, 74 radial and 250 graph inequalities, with 132 directed edges on 52 vertices. Of 85 line segments, 56 use T, 18 M and 11 M+. This covers all four former X-only lines. The X-only rectangle $`(1,10,1)`$ is indeed absent. For the submitted pool the ordered rows, edges, intervals and costs match exactly, and the old minimum $`1152021497261`$ at denominator $`12\cdot10^9`$ is verified **only for that pool**.

For the corrected pool `repaired.json.gz` has 1559 leaves, 1558 internal nodes, depth 17 and 129542 positive weights. Minimum at `LRLRLRRR` is
\[
 \frac{1152041666465}{12000000000}=96+\frac{8333293}{2400000000}>96.
\]
The same flat row-index and positive weight format is used. With $`S=10^9`$, $`L\le12X\le U`$, rows $`AX\ge b`$ and leaf weights $`w`$, a lower bound on $`12S c\cdot X`$ is
\[
 S c\cdot L + w^\top(12b-AL)+\sum_j\min(0,Sc_j-(w^\top A)_j)(U_j-L_j).
\]
The verifier checks every cross edge, enabled key and integer weight and certifies this translated bound through `oracle.verify_lp_dual_exact` at every leaf. The excess above $`1152S`$ is at least $`41666465`$. The HiGHS linear optimizer proposed replacement weights, and its solutions guided branching. Verification is independent of any solver.

**Existential uniformity.** Use a countable convergence-determining set of continuous functions on the compact space $`[0,9/4]\times\widehat{\mathbb Z}`$ of locations and marks. The determining family in Step 8 concerns weak convergence. The missed-test condition is a separate scalar error. Given profiles with $`\epsilon\to0`$, extract a weakly convergent subsequence of their measures. Choose one realizing list per profile at increasing sizes so the first $`k`$ integrals, size excess divided by $`n`$ and total miss fraction meet errors $`1/k`$. The limit is dominated by length times Haar by convergence of the full lattice counts. Clopen classes and null interval endpoints preserve the four floor bounds and give $`\epsilon=0`$, impossible by the certificate. No closedness of Case 1 is required.

**Direct error check.** Even $`\epsilon\le10^{-18}`$ is impossible. In §6 take $`P=10^{12}`$, so the error is at most $`\eta=10^{-9}`$. By $`2\sqrt{DXY/16}\le D+XY/16`$, we get $`16D-XY\le32\eta`$. Put $`a=4/5-4\eta`$. The left side decreases in each argument and at $`(a,a)`$ equals $`32\eta+240\eta^2`$. Every edge therefore has an endpoint $`\ge a`$. Branch at this relaxed threshold. The unconditional graph row loses at most $`2\eta`$, the high bound $`5X\ge4`$ loses at most $`20\eta`$, and $`4X+Y\ge4`$ loses at most $`23\eta`$ since $`16(1-X)\le(4+60\eta)Y+32\eta`$ for $`X\ge a`$.

Set the six middle class-3 coordinates to zero, decreasing cost. Each was at most $`48\epsilon`$, and the largest sum of their coefficients in any row is 6. Including the two D2 companion contributions dropped in §5, additional loss is at most $`8\cdot48\epsilon\le\eta`$. Thus every enabled row loses at most $`24\eta`$ in unscaled units. The largest leaf weight sum is $`40687869238`$. The resulting penalty $`12\cdot24\eta\cdot40687869238<41666465`$ still leaves a strict contradiction. This is a profile bound, with no effective finite-size cutoff.

## 8. Scope corrections and replay

* Step 9 without the floor or another restriction is false as a forcing claim. Both $`[1,n]`$ and $`2[1,n]`$ hit every time by the circular pigeonhole principle on $`0,dt,\ldots,ndt`$ for $`d=1,2`$. Both have zero target mass and zero unit floor. The separate question for sequences with positive normalized distance from both grids is unresolved here. The exploratory outcomes do not prove sharpness or logical necessity of the stated floor.
* Amend the claim's leaf count, minimum, and M+ clipping, as well as the object card and radial proof. Retain the actual Case 1 qualifier on the source of the floor. The original verifier checks T only at $`24,48,96`$ and does not scan for extra M+ hits at $`1347`$. The review scans every speed for the indicated geometries at $`22,24,48,96`$ and for sampled pairs at $`1347`$. It also checks the separate $`\{1,3,4,7\}`$ oracle anchor, both grid profiles, the odd decoy and the finite local laws. These controls do not substitute for the transfer proofs.
Run `sh native/replays/sprint6_support/reproduce.sh` from the repository root to check the corrected certificate.
