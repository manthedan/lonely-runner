# Wave 73C · Capped overlap and the limits of early incidence

## THM_W73C_WINDOW

**Step 1 [THM_W69C_DIVISION, THM_W72C_WINDOW].** Let a stationary locally finite packet process cover the line by centered closed intervals of lengths a in a compact positive band of ratio R. A packet at a distinct center carries finitely many letters with lengths and profinite numerators.
Letter intensity is bounded by $`dx\,\lambda(da)\,dn`$ with Haar probability dn, and ordered different-packet pairs by its square. Keeping letters with $`d\mid n`$ and dividing position and numerator by d preserves the law for every positive integer d. Put $`m=\int a\,d\lambda`$.
Suppose $`m\le3/2+\eta,\ \eta=53/10000`$. Since $`m\ge1`$ choose L with $`\int\min(a,L)\,d\lambda=1`$. Use concentric cores of positive lengths $`u=(a-L)_+`$, majorized by the induced measure H on positive lengths, with $`P=\int u\,dH=m-1`$.

**Step 2 [uses 1, THM_W72C_WINDOW Steps 2–4].** The core union has density at least half. Between consecutive inclusion-maximal full intervals of lengths a,b (one per tie), separation h lies in $`[|a-b|/2,(a+b)/2]`$. With core lengths u,v allowing zeros, at most $`(h-(u+v)/2)_+`$ is outside the cores there.
Its integral over that range equals $`\min(a,L)\min(b,L)/2`$ by endpoint squares, so pair domination bounds total uncovered density by half. Hence $`P\ge1/2`$ and the shortfall l of raw core cost from P plus excess multiplicity above one in expectation is at most $`\eta`$.
In each divided law repeatedly delete cores covered by the union of the others and minimal in fresh iid continuous priority among intersecting neighbors including themselves. Simultaneous deletions are disjoint, preserving the union even at the limit by local finiteness. A redundant survivor would always have been redundant and eventually least among its finite initial neighborhood.
Survivors have no containment and multiplicity at most two by endpoint order. Deleted cost b plus expected unordered surviving overlap o per unit length equals raw excess. Thus $`l+b+o\le\eta`$, with identical charges in each law.

**Step 3 [uses 2, OBJ_W73C_CAP].** Keep cores passing all applicable prunings for $`1\le d\le13`$ including one. Writing $`D=\sum_{d=1}^{13}1/d`$, the lost cost from P is at most $`l+bD`$ by pullback. Among retained pairs divisible by d in both marks the sum per unit length of $`(U-|h|/d)_+`$ is at most $`o/d`$ for unordered pairs, where $`U=(u+v)/2`$ and h is signed displacement. This is divided overlap by noncontainment. Independent stationary priorities suffice.
Rescale all lengths and positions together, leaving costs unchanged. Put $`x=\min(1,u),\ r=\max(1,u),\ w(x)=\max(358/1000,\min(1,154/(1000x)))`$ with $`w(0)=1`$, and y,s analogously for v. Write $`W=w(x)w(y)`$.
Count retained centers at zero in their respective windows of length r with weights $`u w(x)/r`$. The squared mean is at least $`M^2-2M(l+bD)`$ for $`M=\int uw(x)\,dH`$. The diagonal is at most $`\int xw(x)^2u\,dH`$, and ordered pair kernel is $`uvW K(h)`$ for K the difference density of independent centered uniforms of widths r,s. Its product integral is $`M^2`$.

**Step 4 [uses 3].** Haar pairs have largest common divisor d with probability $`\gamma/d^2`$ by prime independence, where $`G=6079/10000<\gamma=1/\zeta(2)<608/1000`$ by integral remainders after 200 terms.
In each such shell through 13 subtract $`\min(uvWK(h),k(U-|h|/d)_+/2)`$ with $`k=69/100`$. Its actual ordered cost summed over shells is at most $`koD`$. Use product domination on the remainder, since at most one retained core occurs per center.
Write $`A=d(x+y)/2,\ B=2dxyW/k`$. The subtraction integrated in h and divided by uv is at least $`W J_d`$, where $`J_d=1`$ for $`A\ge1`$ and $`J_d=1-(1-A)^2/(1-B)`$ otherwise.
Indeed $`B/A\le2\max_x xw(x)^2/k<1`$ for positive A by AM–GM. For unit windows the normalized minimum after dividing by uvW is between the lines $`(1-|h|)_+`$ and $`(A-|h|)_+/B`$, taking their pointwise minimum. The missing area is zero for $`A\ge1`$ and otherwise a pair of triangles of total area $`(1-A)^2/(1-B)`$.

**Step 5 [uses 4].** If both lengths exceed one then K is their overlap divided by uv and $`2W<k`$, so there is no loss. Otherwise by symmetry take $`u=r>1,\ v=y\le1`$ for the remaining case.
On $`0\le h\le(r-1)/2`$ the density is $`1/r`$ and the cap dominates even at the right endpoint since $`4yW\le k(1+y)`$. On the falling flank put $`z=h-(r-1)/2`$. The two lines multiplied by r are $`(1-z)_+`$ and $`(A+(d-1)(r-1)/2-z)_+/B`$. Thus loss on both sides is at most the unit-window loss divided by r.

**Step 6 [uses 3–5].** Take independent u,v of probability $`u\,dH/P`$. By variance nonnegativity after division by $`P^2`$,

```math
0\ge\mathbb E\left[GW\sum_{d=1}^{13}J_d/d^2-xw(x)^2-yw(y)^2
  -4\eta D\max(k,(w(x)+w(y))/2)\right].
```

Indeed $`1/P\le2`$ and the charges are at most $`4D((l+b)\mathbb E w+ko)`$. The maximum inside the expectation covers either allocation of the common excess. This retains the dependence of the mean loss on the length law.

**Step 7 [uses 6].** At knots $`0,154/1000,154/358,1`$ use $`1000p=(-257,149,124,444),\ 1000q=(-270,58,528,407)`$. Interpolate p/w and q/w linearly. Rescale to $`\mathbb E p=0`$ by continuity and opposite limiting signs. Add $`(p(x)q(y)+q(x)p(y))/2`$ to the integrand without changing its average.
After division by W this is separately concave on knot rectangles. Indeed $`xw,1/w`$ are piecewise affine. On $`A<1`$ the loss in J is a convex quadratic perspective of affine functions in either coordinate, meeting zero with zero derivative at $`A=1`$. All other terms are separately affine or negatives of maxima of affine terms.
Before division the replay finds margin above $`2/10000`$ on all ten knot pairs. This contradiction proves $`m>15053/10000`$ uniformly.

## Contact bounds under the same theorem

**Step 8 [uses 1 without cost assumption, THM_W71C_MATCH, THM_W72C_CONTACT].** Normalize to $`[1,R]`$ and multiply lengths independently by uniform factors in $`[1,1+\epsilon]`$. Elect the longest per center. Grow elected intervals linearly to full length in unit time. For $`a\ge b`$ at distance h put $`B=(a+b)/2,\ A=(a-b)/2`$.
Exposed meetings outside other interiors lose both facing endpoints at $`h/B`$ or, when $`A>0`$, lose the smaller outward endpoint and recover the larger inward endpoint at $`h/A`$. Perturbation removes triple ties. Losses minus recoveries by type equal twice elected intensity by final coverage and absence of fixed-time ties.
Facing h minus switching h integrates to one per unit length by telescoping union growth, half the sum of exposed endpoint lengths. Each recovery uses its own prior facing loss to a shorter letter with release $`h/A`$ no later than recovery, since the partner covers until release and switch losses are permanent.

**Step 9 [uses 8].** Write $`[i]=\gcd(i,6)`$ in classes $`1,2,3,6`$ with weights $`w=(2,2,1,1)`$ and bar averaging with w/6. For affine nonnegative prices Z subtract half price per loss and add per recovery, restoring at most $`\int\overline Z\,d\lambda`$ using the perturbed majorant.
Add $`(Z_i(a)-c-(a-1)t)_+/2`$ at each longer facing incidence at release t through one, subtract at recovery. The change is nonnegative by matching. Doubled face reward is at most $`\max(2h-Z_i(a)-Z_j(b),-c-Z_j(b))`$ since $`(a-1)h/A\ge2h`$ for positive A. Doubled switch reward is at most $`c-Z_j(b)+(b-1)t`$.
Switch contribution per length pair ordered spatially is thus bounded by $`(a-b)Q(b)/4`$ with $`Q(b)=\overline{\int_0^1(c-Z_j(b)+(b-1)t)_+\,dt}`$ by pair domination.

**Step 10 [uses 9].** Conditional on shell d, divide marks by d to get primitive classes i,j with weights $`w_iw_j/24`$ on coprime pairs. Face density $`f_d(t)`$ relative to this product box with $`dh=B\,dt`$ lies in $`[0,1]`$ and $`f_{ed}(t)\le f_d(t/e)`$ almost everywhere. Restricting preserves both winners and exposure, and scaling both spatial coordinates cancels the shell weight ratio.
Put $`z_d=(Z_{[di]}(a)+Z_{[dj]}(b))/(a+b),\ p_d=(c+Z_{[dj]}(b))/(a+b)`$. Substitute $`t=ds`$ and use level sets of the densities. Face contribution is bounded by $`\gamma(a+b)^2 S/4`$, where S averages over primitive classes the integral on $`0<s\le1`$ of $`\max_I\sum_{d\in I}\max(s-z_d/d,-p_d/d)`$.
Take subsets up to $`1/s`$ including empty, forcing all divisors among 1,2,3 of each selected member. Pass to unperturbed prices and lengths by bounded convergence since positive summands are at most s.

**Step 11 [uses 10, THM_W71C_MATCH Steps 6–7].** To exclude $`m\le M`$ it suffices that throughout $`1\le b\le a\le R`$,

```math
\frac{ab-M(b\overline Z(a)+a\overline Z(b))/2-M^2(a-b)Q(b)/4}{a+b}
  -\frac{M^2\gamma}{4}(a+b)S>0.
```

Multiply by $`(a+b)/(ab)`$ and average over sorted independent lengths of law $`a\,d\lambda/m`$ to contradict unit volume. The subtracted support is convex as integrated maxima of affine sums. The fraction is concave along rays by convexity of Q.
On edges $`b=1,a=R`$ the fraction has second derivative at most four distributionally. The nonswitch part is constant plus a multiple of $`ab/(a+b)`$ of absolute coefficient at most one. For switches use $`Q(b)\le b,\ |Q'|\le1`$ from price slopes in $`[0,1]`$, giving upper bounds $`4Q(1)/(a+1)^3`$ and $`8/(a+b)`$ respectively.

**Step 12 [uses 11, THM_W72C_CONTACT Steps 14–15].** Rows give $`R,M,1000Z(1),1000Z(R)/R,1000c`$ and equal mesh pieces n on each edge.

| R | M | Left | Right | Price | Pieces |
| --- | --- | --- | --- | --- | --- |
| 2 | 202/125 | 542,272,272,272 | 659,420,509,260 | 272 | 56 |
| 3 | 397/250 | 396,275,275,275 | 658,469,546,333 | 275 | 72 |

On $`1/(j+1)<s\le1/j,\ j<120`$ use convex trapezoid sums with the smallest power of two at least $`256/j^2`$ subdivisions, keeping the same indices at both endpoints. Compare empty and the four choices of two and three with one mandatory, adding compatible profitable terms above three.
For smaller s bound mandatory terms at $`1/120`$ and free terms per enabled residue by $`(1-z)^2/(6(1+z))+1/120`$, allowing duplicates. Indeed sum $`s(1-z/(ds))_+`$ by monotonicity with mesh $`6s`$ using $`\int_0^1(1-z/x)_+dx=1-z+z\log z\le(1-z)^2/(1+z)`$ by differentiation.
Replay margins exceed $`(R-1)^2/(2n^2)`$, enough for chord interpolation.

**Step 13 [uses 7,12, THM_W69C_DIVISION, THM_W69C_MIXED].** Fix $`0<c_0\le1,\ C\ge2,\ 0<\rho<1/2`$. Split at most N distinct positive integers between $`[c_0N,CN]`$ and $`[M_0,RM_0]`$ with $`M_0\ge N`$ and at most $`\theta N`$ in the latter.
For every fixed R take $`\theta=15053/20000`$, improved to $`101/125`$ at two and $`397/500`$ at three. For all large N uniformly positive measure of times $`(a+x/N)/j\bmod1`$ with $`2\le j\le\rho N,(a,j)=1,0<x<\rho`$ satisfies $`\|vt\|>1/N`$ for every assigned v. Otherwise division supplies Step 1 with $`m\le2\theta`$. The cited common-offset conclusion follows by the same threshold enlargement.

## BARRIER_W73C_INCIDENCE

**Step 14 [uses 8,10, THM_W72C_CONTACT Steps 16–18, OBJ_W73C_MASK].** Specialize to two lengths 1,R with intensities $`\lambda_a`$ and full initial elected intensity, so packets are singletons. Write $`q=\sum_a\lambda_a`$. For any subset S of the eight length-class types let $`F_S(t)`$ count incidences on S of exposed faces strictly before $`0<t\le1`$ per unit length, counting both if applicable.
For any nonempty finite set E of divisors put $`H=\sum_{d\in E}1/d`$. Delete preimages of these incident letters in all indicated divided laws. Intensity left is at least $`q-HF_S(t)`$. In shell d in E two survivors with a primitive endpoint in S cannot be closer than $`dtB`$, since after division the applicable letter would have a first contact before t, necessarily an exposed face. Use perturbations from above with original labels and pass to limits by the pair time densities.

**Step 15 [uses 14].** Index ordered primitive type pairs $`e=((a,i),(b,j))`$ of coprime classes with either endpoint in S. Set $`B_e=(a+b)/2`$ and $`c_e=\gamma\lambda_a\lambda_b w_iw_j/24`$. For every window length T the linear variance test is

```math
q(1+2TH F_S(t))\ \ge\
\sum_e c_e\sum_{d\in E}\frac{T-(T-dtB_e)_+^2/T}{d^2}.
```

Indeed the right side is the excluded ordered factorial integral divided by T, using the triangular window kernel. The diagonal divided by T is at most q and the squared mean divided by T is at least $`T(q^2-2qHF_S(t))`$. This is the Wave 72C linear test extended to arbitrary masks, radii and divisor sets.

**Step 16 [uses 15].** Define $`f(x)=1-x/2`$ for $`0\le x\le1`$ and $`1/(2x)`$ otherwise. For all $`z>0`$,

```math
\left(\sum_{d\ge1}f(d/z)^{4/3}/d\right)^3\le(206/100)z.
```

By convex chords through 0, half and one, using $`(1/2)^{4/3}<2/5`$, the sum is bounded by $`H_k-3k/(5z)+(2z/5)(\zeta(2)-\sum_{d\le k}d^{-2})`$ for $`k=\lfloor z\rfloor`$ and harmonic sum $`H_k`$.
For k zero use $`\zeta(2)<1645/1000`$. For k from 1 through 80 the replay uses this same bound at right endpoints of sixteenths against the left endpoints for z on the right side of the inequality. For $`k\ge80`$ the sum is at most $`H_k+81/200`$ by integral remainder. Its bounding cube divided by k decreases since $`H_k>4`$ and $`(1+1/(4k))^3<1+1/k`$.

**Step 17 [uses 16].** Replace gamma by $`608/1000`$ in c and set $`\alpha_e=2B_ec_e/q,\ L=\sum_e\alpha_e,\ U=\sum_e\alpha_e/B_e,\ p=T/t`$. The enlarged right side of Step 15 divided by q is $`tZ`$ for $`Z=\sum_e\alpha_e\sum_{d\in E} f(dB_e/p)/d`$.
Hölder first over pairs and divisors, then over pairs, gives
$`Z^4\le LH(\sum_e\alpha_e(206p/(100B_e))^{1/3})^3\le(206/100)pHL^3U`$.
Thus all tests pass if $`F_S(t)\ge r_S t^3`$ with $`r_S\ge27(206/100)L^3U/512`$. Indeed $`v-1\le27v^4/256`$ for $`v=tZ\ge0`$ implies $`tZ-1\le2THr_S t^3`$.

**Step 18 [uses 8–10,15, BARRIER_W71C_MATCH, OBJ_W73C_TABLE].** Define a contact LP with the eight half-balances, unit signed volume and Step 15. Use masses $`a\lambda_a`$ equal to $`9/20,11/20`$ times cost, in increasing length order. Take $`R=2`$ at $`13/8`$ or $`R=3`$ at $`8/5`$.
Enumerate unordered primitive type pairs lexicographically with $`a\le b`$, now $`A=(b-a)/2`$. Cut $`x=h/d`$ from zero to B at twelfths and $`A/d,B/d`$ through shell ten. In each cell $`[x,y]`$ mix all pairs of divisor-closed sets $`J\subseteq I\subseteq\{1,\ldots,10\}`$ with $`dy\le B`$ in I and $`dy\le A`$ in J. Include empty sets.
Use relative densities $`G/\gamma`$ on I for faces and J for switches and zero elsewhere. These satisfy both boxes and every divisor order. Each switch is matched to its own face with exact release time, so all recovery deadlines hold. Here balances retain classes modulo six. This is a finite projection of contact statistics with a restricted support and density cap.

**Step 19 [uses 18, EX_W73C_COUPLED].** For a cell put $`Q=G\lambda_a\lambda_b w_iw_j(y-x)/24`$ times the number of distinct orientations. For each d in I with $`u=1_{d\in J}`$ the column adds $`Q(1+u)/(2d),Q(1-u)/(2d)`$ to the respective half-balances of types $`(a,[di]),(b,[dj])`$ and $`Q(1-u)(x+y)/2`$ to volume by $`dh=d\,dx`$. Face incidence on each endpoint is $`Q/d`$ uniformly spread from $`dx/B`$ to $`dy/B`$.
REF2 and REF3 in the replay encode one reference column per cell in order, two characters for I,J. Digits zero through a denote initial segments of that size in base eleven. Special b,e,f denote bit masks 959,5,31 with d at bit $`d-1`$. MOVES2 and MOVES3 give nine alternatives as zero-based cell index and two bit masks.
For the all-threshold tables transfer $`3/100`$ at two in each initial cell of a long-long pair, or $`3/400`$ at three in each initial cell of every pair, from the reference to $`I=\{1\},J=\varnothing`$. Solve for the nine further transfers to reach half-balances $`\lambda_a w_i/6`$ and unit volume. Replay checks every mass, cell sum, order and equation.

**Step 20 [uses 17,19].** For the two tables respectively the replay certifies individual incidence lower bounds $`r_i t^3`$ for all t with rates in thousandths
$`(487,460,234,224,333,306,159,148)`$ and $`(467,239,159,208,257,217,116,54)`$.
Check every time breakpoint including zero and one, sufficient by piecewise linearity and convexity of the cubic. The sums of the rates over each of 255 nonempty masks satisfy Step 17. Thus both tables pass all Step 15 inequalities simultaneously.

**Step 21 [uses 17–20].** At ratio two maximize $`F_S(1/12)`$ for unit letters outside class six in Step 18 with Step 15 imposed for every mask and every threshold whenever $`H\le10`$. This includes every selection through 8192 since $`H_{64}+7\log 2<10`$ by $`\log 2<7/10`$ (expand the exponential). The exact maximum is
$`5675289424388182171300201/341356198725668044800000000`$.
Omit the initial transfer in Step 19 and solve the nine equations again. The objective equals the stated value. For $`t\ge7/100`$ the first rate vector passes with unrestricted H.
Below that cutoff each individual short type has incidence at least $`2t^3`$ by the breakpoint test, sufficient for any mask containing it even with unrestricted H by Step 17. For a pure long mask the replay verifies $`tZ\le tLH<1`$ when $`H\le10`$.
For sharpness append the objective as tenth entry per column. Give it price one and solve for nine prices annihilating the nine alternatives minus their references by the transpose inverse of the same system. Each reference maximizes priced value among all allowed columns in its cell, checked over 99056 columns. Switch increments are independent of the enclosing face set by Step 19. The nine totals are fixed and all used columns tie, proving optimality even before the window constraints.

**Step 22 [uses 13,20–21, OPEN_W73C_WORD].** The ceiling is for the specified cell LP and objective. The two all-threshold witnesses already prevent the linear incidence tests alone from proving either requested cost exclusion in this projection. They supply no stationary lift or higher-modulus balance. Can joint statistics of neighboring contacts under division exclude every packet law at these costs, and can the common budget reach $`19/25`$?
