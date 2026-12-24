# Wave 71C · Matching recoveries and dividing core gaps

## THM_W71C_MATCH

**Step 1 [THM_W69C_DIVISION, THM_W70C_PALM].** Consider a stationary locally finite packet cover of the line. Each packet at x carries finitely many letters with centered closed intervals of positive lengths a in a compact band of ratio R, and profinite numerators n.
The letter intensity is dominated by $`dx\,\lambda(da)\,dn`$ with Haar probability dn, and ordered letter pairs from different packets by its square. Write $`m=\int a\,d\lambda`$.
Keeping letters with $`d\mid n`$ and dividing x and n by d preserves the packet law for every positive integer d. All estimates below hold without the additional completely positive deficit requirement on elected words.

**Step 2 [uses 1, THM_W69C_SHELLS, THM_W70C_PALM Steps 2–4].** Scale to $`[1,R]`$. As in those steps perturb lengths independently by uniform factors in $`[1,1+\epsilon]`$, pushing the majorant forward. This preserves cover and division. Elect the longest letter at each center and grow intervals to length ta for $`0\le t\le1`$.
For lengths $`a\ge b`$ and separation h put $`B=(a+b)/2,\ A=(a-b)/2`$. A facing contact at $`h/B`$ loses both facing endpoints. A switch at $`h/A`$ loses the smaller's outward endpoint and recovers the larger's endpoint pointing toward the smaller. Omit zero A and count only exposed events outside other interiors.
Triple ties are null by perturbation. Initially all endpoints are exposed and finally none are by coverage and pair domination. Per unit length, losses minus recoveries by type equal twice elected intensity. Facing h minus switch h sums in expectation to one, by integrating union growth at half the sum of exposed lengths and telescoping. Bounded lengths and moments justify taking spatial averages.

**Step 3 [uses 2, OBJ_W71C_MATCH].** Each recovery on a given endpoint has its own preceding loss on that endpoint, necessarily facing since a switch loss permanently hides it. If that loss involved length b at distance h from the recovering letter a, then $`a>b`$ and recovery time is at least $`h/A`$.
Indeed the facing partner covers the endpoint from $`h/B`$ through $`h/A`$, forever after contact if $`a\le b`$. The recovering partner can differ from the facing partner. Thus for each longer type and each deadline t, recoveries by t are bounded by facing losses to shorter letters with $`h/A\le t`$.
Equivalently subtract a nonnegative nonincreasing price P at recovery time and add it at $`h/A`$ on such facing pairs, extending P by zero after one. The total change is nonnegative by the injection.

**Step 4 [uses 2–3].** Classes are $`[n]=\gcd(n,6)`$ in $`C=(1,2,3,6)`$ with multiplicities $`w=(2,2,1,1)`$. Let $`Z_i(a)`$ be affine nonnegative endpoint weights, c positive, and take
$`P_i(a,t)=(Z_i(a)-c-(a-1)t)_+`$ up to one.
Subtract $`Z_i(a)/2`$ per endpoint loss and add it per recovery, restoring the initial term bounded by $`\int\overline Z(a)\,d\lambda`$ where the bar averages with $`w/6`$. Apply Step 3 with half-price P/2.
For classes i,j of a,b the facing reward doubled is bounded by
$`\max(2h-Z_i(a)-Z_j(b),-c-Z_j(b))`$,
since $`(a-1)h/A\ge2h`$. This also bounds ties in length. The doubled switch reward at time t is at most $`c-Z_j(b)+(b-1)t`$. Using the full pair bound, the switch contribution per ordered length pair is at most $`(a-b)G(b)/4`$, where
$`G(b)=\sum_j(w_j/6)\int_0^1(c-Z_j(b)+(b-1)t)_+\,dt`$.
Here and below order spatially left to right and sort the length arguments of the resulting symmetric kernel.

**Step 5 [uses 4].** Write both numerators as d times a primitive pair of classes i,j. Under Haar product the common divisor d has weight $`\gamma/d^2,\ \gamma=1/\zeta(2)`$, and the primitive classes have conditional weights $`w_iw_j/24`$ for coprime i,j by independence at primes.
At fixed lengths and primitive classes let $`f_d(t)`$ be exposed facing density relative to this bound with $`dh=B\,dt`$. It is between zero and one, with $`f_{ed}(t)\le f_d(t/e)`$ almost everywhere. Restriction retaining both winners preserves exposure at the rescaled time, and dividing both spatial coordinates cancels the shell weight ratio. The same holds for switches with A replacing B.
Put $`z_d=(Z_{[di]}(a)+Z_{[dj]}(b))/(a+b),\ p_d=(c+Z_{[dj]}(b))/(a+b)`$. Define

```math
S_{ij}=\int_0^1\max_I\sum_{d\in I}\max(s-z_d/d,-p_d/d)\,ds,\qquad
S=\sum_{(i,j)=1}\frac{w_iw_j}{24}S_{ij}.
```

Allow empty I and subsets of positive integers up to $`1/s`$ forcing 1 for any member and 2 for any even member. Substituting $`t=ds`$ and taking level sets of $`f_d(ds)`$ bounds facing contribution by $`\gamma(a+b)^2 S/4`$.
Send perturbations to zero. The priced bounds are continuous on the sorted band, by bounded convergence since each positive summand is at most s. The affine prices remain positive on slightly enlarged bands.

**Step 6 [uses 4–5].** To exclude cost at most M it suffices everywhere on $`1\le b\le a\le R`$ to have

```math
H(a,b)=\frac{ab-M(b\overline Z(a)+a\overline Z(b))/2-M^2(a-b)G(b)/4}{a+b}
  >\frac{M^2\gamma}{4}(a+b)S.
```

Indeed multiply by $`(a+b)/(ab)`$ and average with two independent lengths of law $`a\,d\lambda/m`$. The initial and contact bounds at m are no larger than those at M and must reach one.
The right side is convex in both variables jointly, as integrated maxima of sums of maxima of affine functions. Along a ray $`a=rb`$, H is concave in b since G is convex and the other terms are affine. Hence it suffices to test $`b=1`$ and $`a=R`$.

**Step 7 [uses 6].** On either edge H has second derivative bounded above by 4 in the variable length, in the sense that subtracting twice its square gives a concave function.
Indeed H has form $`Dab/(a+b)+E-k(a-b)G(b)/(a+b)`$ with $`|D|\le1,\ k=M^2/4<1`$ since all slopes lie in $`[0,1]`$ and $`M<2`$. The first term has second derivative at most $`2/(a+b)`$. Since $`0<c\le1`$, we have $`0\le G(b)\le b`$ and $`|G'|\le1`$ where defined.
On $`b=1`$ the last term contributes at most $`4kG(1)/(a+1)^3`$. On $`a=R\ge2`$ it contributes at most $`4k(aG/(a+b)^3+a/(a+b)^2)\le8/(a+b)`$, giving a total at most $`10/3`$. The discarded second derivative measure of G has nonpositive coefficient, including at kinks.
Thus a mesh of n equal pieces on each edge needs margin greater than $`(R-1)^2/(2n^2)`$ by linear interpolation.

**Step 8 [uses 5–7].** The following rows specify $`R,M,1000 Z(1),1000 Z(R)/R,1000c,n`$ and lower bounds on the mesh margins in millionths.

| R | M | Left | Right | Price | Pieces | Margin |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 321/200 | 550,280,320,220 | 660,420,490,290 | 260 | 20 | 3337 |
| 5/2 | 159/100 | 485,273,305,214 | 658,450,515,325 | 250 | 32 | 3664 |
| 3 | 1581/1000 | 425,265,290,208 | 654,479,539,360 | 240 | 60 | 910 |

The replay uses $`6079/10000<\gamma<608/1000`$ by integral remainders after 200 terms. On $`1/(j+1)<s\le1/j`$ take 1 and profitable odd terms, optionally 2 with profitable even terms above 2, then compare with zero. Use the trapezoid upper sum of this convex function with the smallest power of two at least $`128/j^2`$ pieces for $`j<120`$.
For $`s\le1/120`$ bound the integrand by
$`[7/120-\min(z_1,p_1)+\sum_{d=1}^6(1-z_d)^2/(6(1+z_d))]_+`$.
Keep the cost of 1 and sum all free positive terms by residue. The increasing function $`(1-z/x)_+`$ on the unit interval has integral $`1-z+z\log z\le(1-z)^2/(1+z)`$ by differentiation, with mesh $`6s`$ upper error at most $`6s`$ before dividing by six. This proves the three exclusions.

## Uniform exclusion by the first two successors

**Step 9 [uses 1, THM_W70C_PALM Step 8, THM_VARIABLE_PALM].** Suppose $`m\le3/2+\eta,\ \eta=1/10000`$. Choose L with $`\int\min(a,L)\,d\lambda=1`$ since coverage requires $`m\ge1`$. Give each raw letter a concentric core of length $`u=(a-L)_+`$, omitting zero. Let H now denote their length intensity majorant, l its cost shortfall against raw intensity, and e the expected excess of raw multiplicity at zero over one, positive part.
The core union has density $`m-1-l-e\ge1/2`$. Indeed consecutive inclusion-maximal full intervals, electing once at ties, have separation $`h\in[A,B]`$. Between centers the length outside cores is at most $`(h-(u+v)/2)_+`$ for core lengths u,v. Integrating this over $`[A,B]`$ gives $`\min(a,L)\min(b,L)/2`$ by endpoint squares. The pair bound therefore gives at most half outside. Thus $`l+e\le\eta`$.

**Step 10 [uses 9, THM_MARKED_PACKING, OBJ_W71C_SUCCESSORS].** Keep inclusion-maximal cores with one per tie. The discarded cost is at most e since the union is unchanged. For cutoff s put $`q=H((s,\infty)),\ D=\int_0^s H((x,\infty))\,dx`$ and let $`1-r`$ be the retained intensity above s divided by q.
Then $`\int r\,dD\le\eta`$ over positive q by integrating missing intensity. Choose s with $`D+8r/3\le232/10000=:J`$, since otherwise integration up to $`D=J`$ gives $`\eta\ge3J^2/16>\eta`$.
Keep only survivors above s, scaling space and lengths by q. Their intensity is $`1-r`$, cost $`P\ge1/2-D`$ by the original union bound, and the rescaled restricted length majorant $`\Lambda`$ has mass one. Numerators still have Haar majorant. Division acts on the raw law before maximal selection.

**Step 11 [uses 10].** For successors one and two write $`y_i=h_i-(u_0+u_i)/2`$, h center distances and u rescaled lengths. Integrals below count each starting point per unit length in expectation. Each successor has the same marginal as the start by stationarity. Nonempty stationary chains almost surely have no extreme point and $`\int h_i\le i`$ by summing successive gaps.
Either the first edges alone or both orders combined have density bounded by $`dy\,\Lambda(du)\Lambda(dv)\,dn\,dn'`$ since all pairs are distinct. The integral of $`(-y_1)_+`$ is at most e since consecutive overlaps form a forest at each location and no containment occurs. Also $`y_2=y_1+y_1'+u_1`$ with prime denoting the next edge, so $`y_2\ge y_1`$ by noncontainment.
Hence negative mass for the first order is at most $`\sqrt{2\eta}`$ and for both at most $`2\sqrt\eta`$, by filling from zero at density one.

**Step 12 [uses 11].** Write $`F_k(y)=(k-y)1_{0\le y\le k}`$. The pair bound integrates this to $`k^2/2`$. For the first k orders, $`k=1,2`$, the actual integral is

```math
k^2(1-r)-\sum_{i\le k}\int y_i
  -\sum_{i\le k}\int_{y_i<0}(k-y_i)+\sum_{i\le k}\int(y_i-k)_+.
```

Thus the first-order deficit is at most $`D+r+\sqrt{2\eta}+\eta`$. For two orders, using $`\sum\int y_i\le3-2P`$, obtain $`\int(y_2-2)_+\le2D+4r+4\sqrt\eta+2\eta`$.
Since $`u_1\le y_2+(-y_1)_++(-y_1')_+`$ this implies
$`\beta=\int\min(u,2)\,d\Lambda\ge1/2-3D-4r-4\sqrt\eta-4\eta\ge39/100`$.

**Step 13 [uses 10–12].** Set $`c_*=1/40,\ U=(u+v)/2`$. Test $`F_1`$ on $`0\le y_1<U-c_*`$ for pairs both divisible by 2 or both divisible by 3. Haar probability is $`1/3`$. The dominating integral there is at least $`(\beta/2-\beta^2/8-c_*)/3`$.
Indeed $`K(x)=\int_0^x F_1(y)\,dy`$ for nonnegative x is increasing concave and 1-Lipschitz. Truncate u,v at two, then replace independently by zero or two preserving means, giving lower bound $`\tfrac12(1-(1-\beta/2)^2)`$ before the shift.

**Step 14 [uses 13].** For either divisor d the projected separation is $`(U+y_1)/d<U-c_*/d`$. Projected endpoints failing maximal election above the cutoff have intensity at most r in the divided law. Each costs at most two original incidences, giving at most $`2r/d`$ before division.
When both survive, the overlap is at least $`c_*/d`$ by noncontainment. Projected edges form a subgraph of the original chain under injective scaling, even if no longer adjacent. At each location edges covering it with both cores form a forest on the covering letters, so their total overlap per divided unit length is at most e. Pullback therefore costs at most $`\eta/c_*`$ edges per original unit length.
Summing both bounds and adding the Step 12 deficit gives
$`(\beta/2-\beta^2/8-c_*)/3\le J+\sqrt{2\eta}+\eta+2\eta/c_*`$,
impossible already at $`\beta=39/100`$. This proves $`m>15001/10000`$ independently of R.

## Mixed application and BARRIER_W71C_MATCH

**Step 15 [uses 8,14, THM_W69C_DIVISION, THM_W69C_MIXED, THM_W69C_MARKED_WORDS, BARRIER_W70C_FLOW].** Fix $`0<c_0\le1,\ C_0\ge2,\ 0<\rho<1/2`$. Split at most N distinct positive integers between $`[c_0N,C_0N]`$ and $`[M_0,RM_0]`$ with $`M_0\ge N`$, the latter assigned at most $`\theta N`$ integers.
For fixed R and all large N a uniformly positive measure of times $`(a+x/N)/j\bmod1`$ with $`2\le j\le\rho N,\ (a,j)=1,\ 0<x<\rho`$ has $`\|vt\|>1/N`$ for every assigned v, whenever $`\theta\le15001/20000`$ or $`\theta\le M/2`$ at a Step 8 row.
Otherwise Wave 69C supplies Step 1 with $`m\le2\theta`$. Its common-offset conclusion follows by the same threshold enlargement, giving strict LRC for $`N=k+1`$. All three rows strictly beat $`T(R)=\max(\nu(R),s_{\mathbb N}(R))/2`$ since the word cost is at most $`8195/5184<1581/1000`$ and the shell costs are at most $`313/200,307/200,301/200`$ respectively.

**Step 16 [uses 2–5, EX_W71C_MATCH].** At $`R=2,\ m=13/8`$ retain the Wave 70C projection of both contact boxes, every divisor order, endpoint balances by length and class with full initial intensity, and signed unit volume. Add the Step 3 matching for all deadlines. In fact the witness pairs every switch directly to a facing event of the same pair at the same separation.
Use cost proportions $`9/20,11/20`$ on lengths 1,2. For unordered primitive types $`(a,i),(b,j)`$ sorted lexicographically, $`a\le b`$ and $`A=(b-a)/2`$ here, use $`x=h/d`$. Cut $`[0,B]`$ at twelfths and at $`B/d,A/d`$ through shell ten. On each cell choose prefix lengths $`0\le g\le f\le10`$ for switches and faces, with $`gx\le A,\ fx\le B`$. Use the mixture in the replay multiplied by $`(6079/10000)/\gamma`$, zero elsewhere.
These are decreasing along every divisor chain and switch density is bounded by facing density at equal h. Each matched facing loss on the longer letter has deadline exactly the switch time. The short letter's opposite facing loss is also available. This satisfies even simultaneous matching of both incidences within the projected measures.

**Step 17 [uses 16].** For a cell of width l and midpoint z put $`Q=(6079/10000)\lambda_a\lambda_b w_iw_j l/24`$ times the number of distinct spatial orientations. Each shell $`d\le f`$ with $`w=1_{d\le g}`$ contributes $`Q(1+w)/(2d),Q(1-w)/(2d)`$ to the two half-balances of classes $`[di],[dj]`$, and $`Qz(1-w)`$ to volume, since $`dh=d\,dx`$.
The replay reads two base-eleven digits per cell in enumeration order as the reference prefixes f,g. It solves for nine transfers from these references to alternate prefix pairs, checking nonnegativity including the residual per cell and all eight half-balances $`\lambda_a w_i/6`$ plus unit volume. This proves feasibility only at the stated projection.

**Step 18 [uses 16–17].** After forgetting shell labels retain residues modulo six, uniform independently within each actual class by multiplication by independent units. Cancel each switch against its matched face. Write E for the remaining terminal facing measure per unit length, symmetric under reflection. Its first separation moment is one since the canceled terms have equal h. The long endpoint incidence of E equals twice long intensity by balance.
At each long class, terminal incidence strictly dominates switch incidence in mass above every time $`t<1`$ in the unit interval. The replay checks tails at every cell endpoint transformed to time $`dx/B`$ on terminal faces and $`dx/A`$ on switches (here d times x). Tails are linear between endpoints. Common factors cancel. The dominance holds separately for either orientation and each residue by symmetry.
Thus one can assign at most one switch to each long terminal incidence, at a strictly earlier time. Indeed pad the switch measure at zero to equalize masses, match equal quantiles and disintegrate the switch marks given their time. Continuous positive-time distributions and strict tail inequalities give strict ordering almost surely. Zero represents no assignment.

**Step 19 [uses 18].** Sample a terminal edge with probability measure $`h\,dE`$. Repeat its two marked letters alternately at spacing h and randomize phase uniformly over a period. Each chosen edge thus yields density $`1/h`$ split between itself and its reflection, realizing E.
In each gap, to each long endpoint with assigned switch time u attach its assigned short letter at distance $`u/2`$ into the gap. One can repeat the same assignments periodically, taking the conditional law per long incidence given residue, orientation and terminal time. The two primaries meet at $`T=h/B`$. Each attachment meets its parent at $`u/3`$ and is swallowed at u, strictly before T.
At T all attachments are strictly inside their parents. In each gap the families on opposite sides are disjoint before T by nesting in time. Attachments on opposite sides of one parent cannot interact outside it, since each is shorter and lies on its own side wherever exposed. At T the line is covered. These are exactly the prescribed contact measures. Each attachment restores two short losses and zero net long losses, giving the prescribed letter intensities.
This stationary residue cover fails full pair domination. Even the number of primary long letters per unit length has nonconstant limiting density across samples (there are positive terminal masses on both unit-only and long-only pairs, checked in the replay). Product domination at exact intensity would give count variance at most the mean, contradicting Fatou after normalization by window length.

**Step 20 [uses 14–19, OPEN_W71C_WORD].** Do the matched contacts extend to one stationary division-invariant packet cover at cost at most $`13/8`$ with the required completely positive word deficit? The projection omits full division of the word and nonadjacent pair tests. Can the common tail proportion reach $`751/1000`$ or exceed $`T(R)`$ for every fixed R?
