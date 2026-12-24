# Wave 74C · Consecutive long letters and marked windows

## THM_W74C_NEIGHBORS

**Step 1 [THM_W69C_DIVISION, THM_W73C_WINDOW].** Consider a stationary locally finite process of packets at distinct centers on the line. Each carries finitely many centered closed intervals of lengths a in a compact positive band of ratio R and profinite marks n.
The line is covered. Letter intensity is bounded by $`dx\,\lambda(da)\,dn`$ with Haar probability dn and ordered different-packet pairs by its square. Selecting letters with $`d\mid n`$ and dividing centers and marks by d preserves the law for each positive integer d. Write $`m=\int a\,d\lambda`$.
The fixed Wave 73C Steps 6–7 knot certificate has sharp strict-positivity cutoff $`\eta=3036743716878778139/569898651722400000000`$. Divide the ten zero-error margins by their error coefficients. The minimum occurs at (1,1) and separate concavity after weight division proves sufficiency below it. This ceiling concerns those fixed functions and that pointwise test only.

**Step 2 [uses 1, THM_W72C_WINDOW, OBJ_W74C_WORD].** Replace a by any bounded nonnegative core length u depending only on a, ignoring zeros. Let H be the image majorant on positive lengths and $`P=\int u\,dH>0`$. Write l for the shortfall of actual cost from P and e for expected multiplicity at zero minus probability of coverage there.
Elect one longest core per packet and remove contained cores. The remaining ordered word has both endpoints increasing. Its consecutive overlaps sum per unit length to its multiplicity excess, since all letters covering any point form a contiguous block.
Delete also any middle letter covered by its two neighbors until none remain. These tests can be made stationary by fresh iid continuous priorities at each round, deleting only candidates least in their closed intersection neighborhood. Ties in election use independent priorities.
Deletions in one round are disjoint. Local finiteness preserves the union at the limit.
If a surviving middle letter were covered by its two final neighbors, its immediate neighbors in every earlier round would lie between those survivors (inclusively) in endpoint order and still cover it. Thus it would be a candidate every round. Given the past, fresh priorities give each candidate deletion probability at least the reciprocal of its finite initial closed-neighborhood size. Almost surely no letter persists as a candidate forever. Triple coverage would make a middle letter redundant. Thus deleted cost b including election and containment plus surviving consecutive overlap o satisfies $`b+o=e`$, with o now counting **all** unordered overlaps. This construction works in every divided law with the same b,o.

**Step 3 [uses 2, OBJ_W74C_WINDOW].** Fix N and $`D=\sum_{d=1}^N1/d`$. Count only letters retained in every applicable divided word through N, including one. Their cost shortfall from P is at most $`l+Db`$ by pullback. For any d through N, among these survivors with both marks divisible by d, unordered pairs at distance h satisfy
$`\int ((u+v)/2-h/d)_+\le o/d`$
per original unit length. Indeed projected pairs have no containment and their positive overlaps are consecutive.
Rescale space and lengths together arbitrarily. Put $`x=\min(u,1),\ r=\max(u,1)`$, and y,s for v. Use weights $`w_i(x)\in[0,1]`$ indexed by $`i=[n]=\gcd(n,6)\in(1,2,3,6)`$. Auxiliary independent labels depending on x are allowed and sampled after pruning. Bars denote averages with multiplicities $`c=(2,2,1,1)`$ divided by six.
For independent draws of u,v from $`u\,dH/P`$ with their labels, set $`M=P\mathbb E\bar w(x)`$. Count surviving centers in centered windows of width r at zero with weights $`uw_{[n]}(x)/r`$. The squared mean is at least $`M^2-2M(l+Db)`$ and the diagonal at most $`P\mathbb E[x\overline{w^2}(x)]`$.

**Step 4 [uses 3, THM_W73C_WINDOW Steps 4–5].** Under Haar pairs, greatest common divisor d has probability $`\gamma/d^2`$ with $`\gamma=1/\zeta(2)>G=6079/10000`$ by prime independence and integral remainder after 200 terms. After division by d the primitive classes i,j have weights $`c_ic_j/24`$ on coprime pairs.
Write $`W=w_{[di]}(x)w_{[dj]}(y)`$. The ordered pair kernel at signed displacement h is uvW times the difference density K of centered uniforms of widths r,s. Its product integral is $`M^2`$. In shells through N subtract the minimum of this kernel and $`k((u+v)/2-|h|/d)_+/2`$ for $`k>2\sup_{x,i} xw_i(x)^2`$. Actual subtraction costs at most $`kDo`$ by Step 3. Apply product domination to the remainder.
Put $`A=d(x+y)/2,\ B=2dxyW/k,\ J=1`$ if $`A\ge1`$ and $`J=1-(1-A)^2/(1-B)`$ otherwise. Integrated subtraction is at least uvWJ. Indeed $`B<A`$ for positive A by AM–GM. For unit widths the normalized minimum takes the lesser of $`(1-|h|)_+`$ and $`(A-|h|)_+/B`$, with missing area $`1-J`$ by triangles. Zero weights contribute nothing.
For both lengths above one K equals overlap divided by uv and $`2W<k`$. For $`u=r>1,v=y\le1`$ the cap covers the plateau since $`4yW\le k(1+y)`$. On the falling flank subtract $`(r-1)/2`$ from positive h and multiply normalized densities by r. The same lines result with A increased by $`(d-1)(r-1)/2`$, so loss is at most $`(1-J)/r`$.

**Step 5 [uses 3–4].** The joint variance inequality is

```math
P^2\mathbb E V\le P\mathbb E[x\overline{w^2}(x)]+2M(l+Db)+kDo,
  \qquad V=G\sum_{d=1}^N\sum_{(i,j)=1}\frac{c_ic_j}{24d^2}WJ.
```

This couples counts of all four classes in the same pruned words. In particular increasing the weight on multiples of two and three affects shells differently from the diagonal.

## Two terminal neighbors

**Step 6 [uses 1–2, THM_W71C_MATCH, BARRIER_W73C_INCIDENCE].** Suppose a stationary lift of either all-threshold EX_W73C_COUPLED table exists. Full elected intensity forces singleton packets. Lengths are 1 and R. Use long letters alone with constant core length L. Then $`l=0`$ and $`e=E(L)=\int(L-h)_+`$ over consecutive long gaps h per unit length.
Independently perturb lengths by uniform factors in $`[1,1+\epsilon]`$ and grow them linearly in time from zero to full at one. Exposed facing meetings hide both inner endpoints. A switch loses the smaller outward endpoint and recovers the larger inner endpoint. Count by original lengths and actual classes.
Use limiting contacts as perturbations vanish. Indeed couple factors by fixed independent uniforms. In bounded windows only finitely many comparisons of rational functions of $`\epsilon`$ decide the events, eventually constant almost surely by absence of triple ties for each fixed positive perturbation. Counts are locally dominated by enlarged-window pair counts. Equal-length switches disappear by distinct centers. Independent perturbations restrict to independent perturbations after division. Thus the same reasoning and marginal contact measures apply simultaneously in each divided law.

**Step 7 [uses 6].** On each long endpoint a recovery has a distinct preceding face against a short letter at distance s. Recovery by overtaking a short letter at distance t requires $`t\ge s`$ in the limit. Indeed the first partner hides the endpoint until release at $`2s/(R-1)`$, while recovery is at $`2t/(R-1)`$.
Thus terminal mixed faces (no later recovery) on a given long class are bounded on every initial distance interval by mixed faces minus switches there, denoted by U for that class. This also holds integrated against any nonnegative decreasing function by layers. Denote direct long-long face measure by F, counting each pair once.

**Step 8 [uses 6–7].** Each consecutive long gap $`h<L<R`$ produces either a direct long-long face or **two terminal mixed faces**, with distances s,t from the respective long centers satisfying $`s+t\le h`$.
Indeed by the mutual meeting time tending to $`h/R`$ both inward endpoints are permanently hidden. Only the facing long neighbor can be a long partner since an intervening long covers any farther such meeting for sufficiently small perturbations. Each mixed partner lies inside the gap since its distance is at most $`(R+1)h/(2R)<h`$ in the limit.
A terminal mixed face on each side exists in the nondirect case because switches cannot hide long endpoints in the limit. The two short partners occur in spatial order, possibly coinciding. If reversed, at the earlier terminal face the other short center is between its long center and its partner. The other short interval cannot extend past the meeting point by exposure, since its left endpoint is strictly before that point for small perturbations (orient the earlier event left to right and use the equal limiting short lengths). It is then permanently swallowed by the faster long, preventing the later face.
Each terminal incidence belongs to at most one gap. Hence

```math
E(L)\le\int(L-h)_+\,dF(h)+\sum_i\int(L/2-s)_+\,dU_i(s),
```

by splitting the excess between the two sides. This constraint uses the neighboring contacts jointly even when several short letters intervene.

**Step 9 [uses 8, EX_W73C_COUPLED].** At ratio three take $`L=9/10`$. The Step 8 bound is below $`344/10^6`$. At ratio two take $`L=5/12`$. Here F has no mass on $`(1/12,L)`$ and the four U measures vanish below $`(1/2,1/4,1/3,1/10)`$ respectively.
Thus a nondirect gap below L has classes 2,6 or 6,6. The former has $`h\ge1/4+1/10`$. After division by two the gap stays consecutive, its half lies strictly between $`1/12`$ and $`L/2`$, and the first indicated class becomes 1 or 2. Neither a direct face nor two mixed faces are possible there.
A 6,6 gap stays consecutive after division by six and must then be direct since $`L/6<2/10`$. Hence $`E(L)\le\int[(L-h)_++(L/6-h)_+]\,dF(h)<123/10^6`$. Pullback divides intensity by six and multiplies the weight by six.
For these checks the replay reconstructs the Step 19 mixtures of Wave 73C. Each shell contributes constant separation density $`G\lambda_a\lambda_b c_ic_j/(24d^2)`$ times orientation count and mixture weight on the scaled cell. For U retain only face shells outside the nested switch ideal.

**Step 10 [uses 5–9].** Use $`w=(21,35,30,50)/50`$ on the long letters, $`k=2M=2P\bar w`$. At ratio two take $`(P,x,N)=(143L/320,1/100,300)`$, at three $`(22L/75,1/50,120)`$, rescaling to the indicated x.
Step 5 forces $`E(L)\ge(P^2 V-Px\overline{w^2})/(kD)`$, above $`147/10^6`$ and $`652/10^6`$ respectively. This contradicts both tables.

## Uniform budget

**Step 11 [uses 1–2, THM_W73C_WINDOW Steps 1–2].** Suppose $`m\le3/2+\eta,\ \eta=61/10000`$. Since coverage gives $`m\ge1`$, choose T with $`\int\min(a,T)\,d\lambda=1`$. Use $`u=(a-T)_+`$. Its union has density at least half.
Indeed consecutive maximal full intervals with lengths a,b have separation between half-difference in absolute value and half-sum. Between centers at most $`(h-(u+v)/2)_+`$ lies outside cores. Integrating over that separation range gives $`\min(a,T)\min(b,T)/2`$ by endpoint squares, so domination gives the claim. Thus $`P=m-1\ge1/2`$ and $`l+b+o\le\eta`$.

**Step 12 [uses 5,11].** Take $`N=13,\ 10000(h,f,k)=(2007,3739,6968)`$. Put $`g=\max(f,\min(1,h/x))`$ with $`g(0)=1`$. On the four intervals with endpoints $`0,h/2,h,h/f,1`$ use $`w=g(AB,B,A,1)`$ with respective parameters
$`10000A=(10000,8232,7930,8977),\ 10000B=(10000,8822,9169,8853)`$.
Here A,B are mark factors local to this step. The Step 4 cap holds since $`2\max(h,f^2)<k`$. List both endpoints of each interval in order, duplicating internal knots. Interpolate $`p/g,q/g,z/g`$ linearly from these values of p,q,z in ten-thousandths.

```text
p  -2546   378   354  2594  2294  1583  2077  3505
q  -2130   996   511  1385  2495  5122  3972  5050
z  -3057  -777  -284   839  1157  4373  4311  3978
```

**Step 13 [uses 12].** Choose scale with $`\mathbb E p=0`$, allowing independent random choice of the two incident interval labels at internal knots. Indeed as scale goes from zero to infinity the mean goes from negative to positive. The right-continuous version has left limits by bounded convergence. At first crossing mix its left and right labels to attain zero, using the same label for all functions on a letter.
Divide Step 5 by $`P^2`$. With $`d(x)=x\overline{w^2}(x)`$ the expectation of $`V-d(x)-d(y)`$ is at most $`4D\eta\max(k,\mathbb E\bar w)`$. Test the two terms of this maximum **after averaging**, with separate corrections. For $`(v,C)=(q,k),(z,(\bar w(x)+\bar w(y))/2)`$ use

```math
V-d(x)-d(y)-4D\eta C+(p(x)v(y)+v(x)p(y))/2.
```

**Step 14 [uses 13].** Each expression divided by $`g(x)g(y)`$ is separately concave on the labeled rectangles. Indeed $`xg,1/g`$ are affine there. For each class pair the loss in Step 4 is a convex quadratic perspective of affine functions in either coordinate on $`A<1`$, meeting zero with derivative zero. All nonkernel terms are separately affine after division.
The replay checks the 72 endpoint expressions before division exceed $`1/20000`$. Both expectations are therefore positive, contradicting Step 13 since the corrections average to zero. This proves $`m>15061/10000`$ independently of R.

**Step 15 [uses 14, THM_W69C_DIVISION, THM_W69C_MIXED].** Fix $`0<c\le1, C\ge2, R\ge1, 0<\rho<1/2`$. Split at most n distinct positive integers between $`[cn,Cn]`$ and $`[M_0,RM_0]`$ with $`M_0\ge n`$ and at most $`15061n/20000`$ assigned to the latter.
For all large n uniformly positive measure of times $`(a+x/n)/j\bmod1`$ with integers a,j and real x satisfying $`2\le j\le\rho n,(a,j)=1,0<x<\rho`$ clears $`\|vt\|>1/n`$ for every assigned v. Otherwise division gives Step 1 at cost at most twice the budget. The cited common-offset conclusion follows by the same threshold enlargement.

**Step 16 [uses 10,15, OPEN_W74C_WORD].** The two specific projected tables fail. The uniform result uses the same joint marked window inequality with the core coverage estimate in place of the two-length terminal estimate. Can the neighboring constraints exclude every stationary packet law through costs $`13/8,8/5`$ at ratios two and three respectively, and can the uniform budget reach $`19/25`$?
