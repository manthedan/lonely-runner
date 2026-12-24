# Wave 72C · Variance of core counts after simultaneous division

## THM_W72C_WINDOW

**Step 1 [THM_W69C_DIVISION, THM_W71C_MATCH].** Consider a stationary locally finite covering law of packets on the line, each carrying finitely many centered closed intervals of lengths a in a compact positive band with profinite numerators n.
Letter intensity is bounded by $`dx\,\lambda(da)\,dn`$ with Haar probability dn, and ordered letter pairs from distinct packets by its square. For every integer d at least one, retaining letters with $`d\mid n`$ and dividing positions and numerators by d preserves the law.
Suppose $`m=\int a\,d\lambda\le3/2+\eta,\quad\eta=9/4000`$. We derive a contradiction without a completely positive deficit hypothesis.

**Step 2 [uses 1, THM_W71C_MATCH Step 9].** Since coverage implies $`m\ge1`$, take L with $`\int\min(a,L)\,d\lambda=1`$. Keep concentric cores of lengths $`u=(a-L)_+`$, ignoring zeros. Let H be their intensity majorant on lengths, $`P=\int u\,dH=m-1`$.
Their union has density at least one half. Indeed between consecutive inclusion-maximal full intervals (one per tie) separation h lies between $`|a-b|/2`$ and $`(a+b)/2`$. The length between centers outside cores is bounded by $`(h-(u+v)/2)_+`$ with v the core length from b.
Integrating this bound over the allowed h gives $`\min(a,L)\min(b,L)/2`$ by endpoint squares. The pair bound and stationarity give at most half outside. Thus $`1/2\le P\le1/2+\eta`$. The shortfall l in actual core cost from P plus the expected positive excess e of raw core multiplicity over one is at most $`\eta`$.

**Step 3 [uses 2, OBJ_W72C_PRUNE].** In any divided law delete redundant cores, meaning those contained in the union of the others, preserving the union. A stationary implementation repeats independent rounds of fresh continuous iid priorities, deleting redundant cores with minimum priority among themselves and all intersecting neighbors.
Simultaneous deletions are disjoint. Local finiteness and bounded lengths ensure finitely many initial neighbors and preserve the union even at the limit. Any finally redundant survivor would have been redundant throughout and would eventually have minimum priority among its initial neighbors almost surely. Apply this to the countably many cores.
No two remaining cores have the same center or contain each other. At most two cover any location, since among three covering it the middle one in center order would be redundant by endpoint order.
Thus if b is the deleted cost per unit length and o the sum of overlap lengths of unordered remaining pairs per unit length in expectation, $`b+o=e`$ by counting multiplicities. Use the same procedure in each law, so these numbers do not depend on d.

**Step 4 [uses 3].** For $`1\le d\le D=22`$ perform Step 3 after dividing. Keep in the original process just the cores passing every applicable test (including d equal to one). The cost discarded from actual intensity is at most $`\sum_{d=1}^D b/d`$, by pulling counts back from the compressed line.
For any d in this range and retained pairs with both numerators divisible by d write $`U=(u+v)/2`$, h the absolute center distance. The sum of $`(U-h/d)_+`$ over these unordered pairs per original unit length in expectation is at most $`o/d`$. Indeed this is exactly the overlap after division by noncontainment, and the images are a subset of the pruned pairs there.
All simultaneous tests are stationary by translation equivariance with the respective spatial rescalings. Pair sums per unit length use the left center as anchor, equivalently averaging contributions at their locations by stationarity.

**Step 5 [uses 4, OBJ_W72C_WINDOW].** Rescale positions and lengths by the same arbitrary positive factor, retaining notation for the rescaled quantities (intensities transform inversely, costs are unchanged).
Set $`x=\min(u,1),\ r=\max(u,1),\ w(x)=\max(27/100,\min(1,7/(50x)))`$ with $`w(0)=1`$. Write y,s for the corresponding parameters of v and $`W=w(x)w(y)`$.
At the origin count retained centers in their respective centered windows of lengths r with weights $`u w(x)/r`$. Call the sum Z and put $`M=\int u w(x)\,dH`$. The mean lies between $`M-l-\sum b/d`$ and M. Its square is at least $`M^2-2P(l+\sum b/d)`$ by factoring the difference.
The diagonal in the second moment is at most $`\int x w(x)^2 u\,dH`$. The pair contribution has kernel $`uvW K(h)`$ where K is the density of the difference of independent centered uniforms of lengths r,s. This follows by integrating over the first position. Its full product majorant integrates to $`M^2`$.

**Step 6 [uses 4–5].** For Haar pairs the largest common integer divisor is d with probability $`\gamma/d^2`$, $`\gamma=1/\zeta(2)>G=6079/10000`$ by prime independence and the reciprocal-square tail after 200.
In each such shell through D subtract from the pair kernel the nonnegative quantity
$`\min(uvW K(h),\ k_d(U-h/d)_+/2)`$
where $`k_1=2`$ and $`k_d=201/200`$ otherwise. Its actual ordered contribution is at most $`k_d o/d`$ by Step 4. Bound the remaining kernel by product domination, valid since at most one retained core is at any center.

**Step 7 [uses 6].** Dividing the subtraction by uv and integrating over signed displacement gives at least
$`W B_d(x,y)-2dW^2xy/k_d`$,
where for x,y below one $`B_d=1-(1-d(x+y)/2)_+^2`$. If either is one take $`B_1=3/4`$ and $`B_d=1`$ for all larger d.
Indeed inside $`|h|<dU`$ the mass of K is at least $`B_d`$. For two unit windows use the triangular density. Otherwise $`2U\ge\max(r,s)`$, and a centered interval of width the longer window has probability $`1-\min(r,s)/(4\max(r,s))`$ by conditioning on the shorter uniform. Double that width contains the support.
The loss from taking the minimum is bounded by two triangles of height $`W/\max(r,s)`$ and slope $`k_d/(2duv)`$, since K is bounded by the reciprocal longer width. Use $`uv/\max(r,s)^2\le xy`$.

**Step 8 [uses 2–7].** Write expectation below for independent u,v of law $`u\,dH/P`$. Put
$`C=2G\sum_{d\le D}1/(dk_d),\quad E=4\eta\sum_{d\le D}k_d/d`$.
Since the actual subtraction is nonnegative we may use G before applying the lower bound in Step 7 to its product integral. Comparing the squared mean and second moment and dividing by $`P^2`$ gives

```math
0\ge\mathbb E\left[GW\sum_{d\le D}B_d/d^2-CxyW^2-xw(x)^2-yw(y)^2-E\right].
```

Indeed $`1/P\le2`$ for the diagonal and $`2P\le\min k_d`$, so all mean and overlap errors together cost at most $`(l+b+o)\sum k_d/d\le\eta\sum k_d/d`$ before normalization.

**Step 9 [uses 5,8].** Specify p at knots by
$`(0,-222/1000),(7/50,21/100),(14/27,33/100),(1,395/1000)`$.
Interpolate $`p/w`$ linearly. Choose the rescaling in Step 5 so that $`\mathbb E p(x)=0`$, possible by continuity and opposite limiting signs since cost is supported on positive lengths. Adding $`p(x)p(y)`$ in Step 8 leaves its expectation unchanged.
The resulting integrand divided by W is separately concave on each knot rectangle. Indeed $`B_d`$ is separately concave there (at one a downward endpoint jump is allowed), and all other terms are separately affine since $`xw(x),1/w(x),p(x)/w(x)`$ are piecewise affine.
At all ten unordered knot pairs the replay checks the augmented integrand before division exceeds $`6/1000`$. Hence the expectation is positive, a contradiction.

**Step 10 [uses 9, THM_W69C_DIVISION, THM_W69C_MIXED].** For every fixed $`R\ge1`$ we have excluded $`m\le6009/4000`$. Fix $`0<c\le1, C_0\ge2, 0<\rho<1/2`$. Split at most N distinct positive integers between $`[cN,C_0N]`$ and $`[M_0,RM_0]`$, $`M_0\ge N`$, with at most $`6009N/8000`$ assigned to the latter.
For all large N a uniformly positive measure of times $`(a+x/N)/j\bmod1`$ with $`2\le j\le\rho N,(a,j)=1,0<x<\rho`$ satisfies $`\|vt\|>1/N`$ for every assigned v. Otherwise the cited division theorem gives Step 1 at cost at most twice the budget. The cited mixed theorem's common-offset conclusion follows by its same threshold enlargement. Onset and measure may depend on R.

## THM_W72C_CONTACT · Joint tests on the recovery flow

**Step 11 [uses 1, THM_W71C_MATCH Steps 2–5, OBJ_W72C_CONTACT].** Drop the cost assumption, normalize full lengths to $`[1,R]`$, and independently multiply by uniform factors in $`[1,1+\epsilon]`$. Elect the longest at each center. This respects division for retained winners and removes triple ties. Grow each interval linearly from its center to full length in unit time.
For perturbed lengths $`a\ge b`$ at separation h put $`B=(a+b)/2, A=(a-b)/2`$. Count exposed events outside other interiors. At $`h/B`$ a face loses both inner endpoints. At $`h/A`$ for positive A a switch loses the smaller's outward endpoint and recovers the larger's inner one.
Losses minus recoveries by letter type give twice elected intensity. Signed separations (faces positive, switches negative) integrate to one per unit length by telescoping the union growth rate, half the sum of exposed endpoint lengths. Coverage and the pair bound leave no exposed endpoints at time one.
Every recovery uses a distinct preceding facing loss of that endpoint to a shorter letter, with release $`h/A`$ of that earlier pair no later than recovery, since the partner covers it up to release. Switch losses are permanent.

**Step 12 [uses 11].** Use classes $`[i]=\gcd(i,6)\in(1,2,3,6)`$ with weights $`w=(2,2,1,1)`$ and bar denoting average with $`w/6`$. Here $`R=5/2, M=1601/1000,c=283/1000`$.
Take affine prices Z with $`1000 Z(1)=(454,283,283,283),1000Z(R)/R=(660,440,518,322)`$. Subtract half price per loss, add per recovery, and restore at most $`\int\overline Z\,d\lambda`$ using the perturbed majorant.
Add half $`(Z_i(a)-c-(a-1)t)_+`$ at each longer facing incidence at release t up to one, subtract half at recovery. The change is nonnegative by Step 11.
For classes i,j of a,b the doubled face reward is bounded by $`\max(2h-Z_i(a)-Z_j(b),-c-Z_j(b))`$ since $`(a-1)h/A\ge2h`$. The doubled switch reward is at most $`c-Z_j(b)+(b-1)t`$ at time t.
Thus the switch integral per length pair ordered spatially left to right is at most $`(a-b)G_0(b)/4`$, $`G_0(b)=\overline{\int_0^1(c-Z_j(b)+(b-1)t)_+\,dt}`$, by pair domination.

**Step 13 [uses 11–12].** In shell d write the numerators as d times a primitive pair with classes i,j, whose conditional weights are $`w_iw_j/24`$ on coprime pairs. The face density relative to the pair bound at time t is $`0\le f_d(t)\le1`$, with $`f_{ed}(t)\le f_d(t/e)`$ almost everywhere since any such exposed face survives division by e and the spatial Jacobian cancels the shell factor.
Set $`z_d=(Z_{[di]}(a)+Z_{[dj]}(b))/(a+b), p_d=(c+Z_{[dj]}(b))/(a+b)`$.
With $`s=t/d`$, take level sets of $`f_d(ds)`$ (meaning time d times s). Bound the face integral per length pair by $`\gamma(a+b)^2 S/4`$, where S averages over primitive classes the integral on $`0<s\le1`$ of

```math
\max_I\sum_{d\in I}\max(s-z_d/d,-p_d/d).
```

Take subsets of integers from one through $`1/s`$, including empty, requiring every selected d to force all its divisors among 1,2,3. In particular shell six must pay for both two and three. Each strip has four nonempty cases according to which of two and three occur. Include every compatible profitable term above three.

**Step 14 [uses 12–13, THM_W71C_MATCH Steps 6–7].** Send perturbations to zero by continuity and dominated convergence (each positive summand is at most s). To exclude cost at most M it suffices on $`1\le b\le a\le R`$ that

```math
\frac{ab-M(b\overline Z(a)+a\overline Z(b))/2-M^2(a-b)G_0(b)/4}{a+b}
  -\frac{M^2\gamma}{4}(a+b)S>0.
```

Indeed multiply by $`(a+b)/(ab)`$ and average over independent lengths of law $`a\,d\lambda/m`$, sorting arguments. This contradicts unit volume since all upper contributions increase with cost.
The subtracted support is convex as a maximum inside an integral of sums of convex functions after multiplication by $`a+b`$. The fraction is concave along rays by convexity of $`G_0`$. It suffices to check edges $`b=1,a=R`$.
On each edge the fraction has second derivative at most four distributionally as in the cited steps. Indeed the nonswitch part is a constant plus $`D_0 ab/(a+b), |D_0|\le1`$. The switch part contributes at most $`4G_0(1)/(a+1)^3`$ on the first edge and $`8/(a+b)`$ on the second using $`G_0(b)\le b, |G_0'|\le1`$. The slopes of all prices lie in the unit interval.
The replay checks margin above $`9/10000>(R-1)^2/(2\cdot48^2)`$ on 48 equal pieces per edge, enough by chord interpolation.

**Step 15 [uses 13–14].** Use $`\gamma<608/1000`$ by integral remainder after 200 terms. On $`1/(j+1)<s\le1/j,\ j<100`$, take convex trapezoid upper sums with the smallest power of two at least $`256/j^2`$ subdivisions (same active indices at both ends).
For smaller s evaluate each of the four cases bounding mandatory terms at $`s=1/100`$ and every enabled free residue r modulo six by $`(1-z_r)^2/(6(1+z_r))+1/100`$, allowing duplicates. Indeed sum $`s(1-z_r/(ds))_+`$ by monotonicity with mesh $`6s`$. The integral before division by six is $`1-z_r+z_r\log z_r\le(1-z_r)^2/(1+z_r)`$ by differentiation. Compare also with zero.
Thus Step 10 holds at ratio $`5/2`$ with tail budget $`1601/2000>4/5`$.

**Step 16 [uses 11, BARRIER_W71C_MATCH, EX_W71C_MATCH].** Now test any proposed lift of the Wave 71C contact table, with its two lengths 1,2 and majorant intensities $`a=117/160,b=143/320`$ respectively. Write $`q=a+b`$. Full initial elected intensity in that table saturates the letter majorant, so every packet must be a singleton.
Let F count facing incidences per unit length strictly before $`t=1/12`$ on unit letters whose numerators are not divisible by six, counting both if applicable. The table has $`F=0`$. The replay checks every reference and alternative prefix in its 486 cells, using the lower time endpoint $`2dx/(a'+b')`$ for cell left endpoint x and lengths $`a',b'`$. This uses only support.

**Step 17 [uses 11,16].** In each divided law for $`1\le d\le8192`$ mark such short letters with an early facing incidence and delete their preimages simultaneously from the original count. Write $`H=\sum_{d=1}^{8192}1/d`$. Remaining intensity is at least $`q-HF`$. Use perturbed contacts, retaining original length labels.
In shell d through 8192 two survivors with an applicable short letter after division cannot be closer than d times t times their original half-sum of lengths. Otherwise after division the short letter would intersect another interval before t, hence have a first contact by then. Its first contact must be an exposed face, since interiors grow from distinct centers with triple ties absent.
In a window of length $`T=1024`$ put $`J(h)=2Hh-8192h^2/T`$. The ordered factorial second moment divided by T is at most $`Tq^2-\gamma [a^2 J(t)+2ab(11/12)J(3t/2)]`$.
Indeed each excluded radius dh removes $`2dh-(dh)^2/T`$ before multiplying by $`\gamma/d^2`$. Two primitive short letters always have an applicable one, and in a mixed pair the primitive short class differs from six with probability $`11/12`$.

**Step 18 [uses 16–17].** Nonnegative count variance with diagonal at most q after normalization therefore implies
$`q(1+2THF)\ge\gamma[a^2 J(t)+2ab(11/12)J(3t/2)]`$.
Use $`\gamma>6079/10000`$. The replay gives $`F>13/2000000`$, contradicting Step 16. The inequality applies also to limiting contact tables by taking thresholds below t and passing up to t, since bounded pair densities preclude time atoms. This tests the contact measures themselves independently of any proposed periodic realization.

**Step 19 [uses 10,15,18, OPEN_W72C_WORD].** Can the joint contact and window tests exclude all laws at cost strictly beyond $`13/8`$ for ratio two and $`8/5`$ for ratio three? Does the mixed conclusion hold above $`T(R)`$ for every fixed R?
