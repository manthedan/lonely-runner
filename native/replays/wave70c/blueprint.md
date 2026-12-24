# Wave 70C · Palm balance under division

## THM_W70C_PALM

**Step 1 [THM_W69C_DIVISION, OBJ_W70C_FLOW].** Use a stationary locally finite packet cover of the line. A packet at x carries finitely many letters of positive lengths a in a fixed compact range of ratio R and profinite numerators n. Intervals are centered and closed.
Letter intensity is bounded by $`dx\,\lambda(da)\,dn`$, with Haar probability dn. Ordered letter pairs from distinct packets are bounded by its square. Put $`m=\int a\,d\lambda`$.
For each positive integer d, keeping letters with $`d\mid n`$ and dividing x and n by d preserves the law. Require also the Wave 69C stationary word constraint on the longest letters, namely completely positive factorial deficit on disjoint continuity cells. The bounds below use only the first two dominations and division.

**Step 2 [uses 1, THM_W69C_SHELLS Steps 8–9].** Independently multiply lengths by uniform factors in $`[1,1+\epsilon]`$, pushing the majorant forward too. This preserves division in law and coverage. Use perturbed parameters until passing to the limit. Elect the longest at each site, after any selection.
Grow lengths from zero to a at constant speed. Track each exposed endpoint individually, meaning it is on the union boundary. For an ordered left-to-right pair of lengths a,b at separation h write $`B=(a+b)/2,\ A=|a-b|/2`$.
At a facing contact $`t=h/B`$ both endpoints disappear. At a same-direction contact $`t=h/A`$ the smaller loses an endpoint and the larger recovers one. Count only contacts outside all other interiors, omitting zero A. Triple ties are null by the independent perturbations.
These are all changes almost surely. Initially all elected endpoints are exposed and at one none are, since the line is covered and equality at a fixed time is null by pair domination. Thus for **each length and numerator class**, losses minus recoveries per unit length equal twice the elected intensity in that class.
Also the signed sum of $`Bt`$ at facing events and $`-At`$ at switches per unit length equals one. Indeed union growth rate is half the sum of exposed endpoint lengths per unit volume. Integrate in time and telescope. One may take expectations on long segments since bounded lengths and the two dominations give bounded end errors.

**Step 3 [uses 2].** For any nonnegative periodic weight Z on numerators, subtract $`aZ(n)/2`$ per endpoint loss and add it per recovery. The initial term is at most $`m\overline Z`$ by the first domination. The remaining facing reward is $`B(t-z)`$ where $`z=(aZ(n)+bZ(n'))/(a+b)`$. For a switch with $`a>b`$ the reward is $`(aZ(n)-bZ(n'))/2-At`$, exchanging labels for the other order.
The signed sum plus the initial term must reach one. This is a two-letter Palm constraint on the same marked word that supplies the divisor statistics. It retains how often individual types can be incident to the transitions.

**Step 4 [uses 2–3].** Use $`Z(0,1,2,3,4,5)=(21,59,36,44,36,59)/100`$ modulo six. Let $`C=(1,2,3,6)`$, class $`[n]=(n,6)`$, class multiplicities $`w=(2,2,1,1)`$ respectively.
Write the two numerators as $`d(u,v)`$ with primitive pair and common divisor d. Under Haar product this has weight $`\gamma/d^2`$ where $`\gamma=1/\zeta(2)`$. The primitive classes $`i=[u],j=[v]`$ have weights $`w_iw_j/24`$ for coprime i,j by independence at primes.
For fixed lengths and primitive classes write $`f_d(t)`$ for the exposed facing density relative to the pair bound with these weights, per unit of first position and $`dh=B\,dt`$. Define $`g_d`$ similarly for switches with $`dh=A\,dt`$.
Both lie in $`[0,1]`$ and $`f_{ed}(t)\le f_d(t/e)`$, likewise g, almost everywhere. A contact retaining both winners remains exposed under restriction and rescaling. Both real coordinates divide by e, canceling the shell weight change. Election commutes on these retained winners. Disintegrate against the common length product. The densities and elected intensities can also be taken for unperturbed marks as limits of these statistics by pulling back to original lengths, averaging over perturbations and weak-star extraction. Switches of equal original lengths vanish in the limit by their Jacobian.

**Step 5 [uses 4].** For $`r=a/b\ge1`$ set $`z_d=(r Z(di)+Z(dj))/(r+1)`$. Write
$`S(z)=\int_0^1\max_I\sum_{d\in I}(s-z_d/d)\,ds`$,
where I ranges over subsets of $`[1,1/s]\cap\mathbb N`$ with each member forcing 1 and each even member forcing 2. Empty is allowed.
This bounds $`\sum_d d^{-2}\int_0^1(t-z_d)f_d(t)\,dt`$ by putting $`t=ds`$ and taking level sets of $`f_d(ds)`$. For switches just take the positive part. Divide the resulting bound by ab to define

```math
K(r)=\frac{(r+1)^2}{4r}\gamma\sum_{(i,j)=1}\frac{w_iw_j}{24}S(z)
  +\frac{1}{288r}\sum_{p,q=0}^5\left((r Z(p)-Z(q))_+^2-(r Z(p)-Z(q)-r+1)_+^2\right).
```

Here i,j range over C. The switch term uses unrestricted Haar pairs, integrating the positive linear reward against $`A\,dt`$. Interchanging a,b gives the same bound. For independent lengths a,b of law $`a\,d\lambda/m`$, necessity is $`1\le m\overline Z+m^2\mathbb E K(\max(a/b,b/a))`$.

**Step 6 [uses 5].** The function $`K(\exp |x|)`$ is convex. For the facing term, first sum over all ordered primitive class pairs. Take the supremum over joint measurable choices $`I_{ij}(s)`$ for these pairs. Each choice gives a function proportional to $`(r+1)(Ur+V)/r`$, where U,V are the weighted aggregate coefficients after integration and summation. Transposing the pairs preserves the weights and exchanges U,V. Empty choices give zero.
For $`r\ge1`$ take $`U\ge V`$ and the positive part. On the positive region $`U\ge0`$, and the first two derivatives in log r are $`Ur-V/r`$ and $`Ur+V/r`$, both nonnegative. Thus the even extensions are convex.
Each switch summand after division by r is zero up to $`rp'=q'`$ if initially inactive, with $`p'=Z(p),q'=Z(q)`$. In its middle regime it is $`r p'^2-2p'q'+q'^2/r`$, convex in log r. In the saturated regime $`rp'-q'\ge r-1`$ its second derivative is
$`r(2p'-1)+(1-2q')/r\ge(r-1)(2p'-1+1/r)\ge0`$
since $`p'\ge1-1/r`$. The pieces join with matching derivatives and start at zero with nonnegative right derivative.
Replace each log length independently by endpoint randomization preserving its mean. Convexity bounds the expectation above by the resulting one, with unequal endpoints of probability at most half. Sending perturbations to zero by continuity gives
$`1\le m\overline Z+m^2(K(1)+K(R))/2`$.

**Step 7 [uses 5–6, exact evaluation].** For $`1/(j+1)<s\le1/j,\ 1\le j<80`$, take 1 and all profitable odd indices, then optionally take 2 with every profitable even index above 2, finally compare with zero. Split at $`z_d/d`$ and the zero of the even sum. Integrate the positive affine part by the difference of squared positive endpoint values divided by twice the slope.
For $`s\le1/80`$ the integrand is bounded by
$`[7/80-z_1+\sum_{d=1}^6 (1-z_d)^2/(6(1+z_d))]_+`$.
Indeed retain the cost of 1 and bound free positive contributions on each residue progression by the integral of $`(1-z_d/x)_+`$ on the unit interval divided by six plus s, by monotone summation with mesh $`6s`$. The integral is $`1-z_d+z_d\log z_d\le(1-z_d)^2/(1+z_d)`$ by differentiation.
Summing reciprocal squares through 200 with integral remainder gives $`6079/10000<\gamma<608/1000`$. The replay gives $`10^6 K(r)<k_r`$, with
$`(r,k_r)=(1,114556),(6/5,118972),(2,146651),(5/2,168861),(3,192846)`$.
Thus at the latter four ratios respectively $`m>13/8,633/400,31/20,759/500`$, by substitution and monotonicity of the right side in m.

## A common explicit cost obstruction

**Step 8 [uses 1, THM_VARIABLE_PALM Steps 4–7, OBJ_W70C_CORE].** Suppose $`m\le3/2+\eta,\ \eta=2^{-220}`$. Necessarily $`m\ge1`$. Choose L with $`\int\min(a,L)\,d\lambda=1`$. The core of a letter has length $`u=(a-L)_+`$ and the same center. Ignore zero cores. Let P be majorant core cost, e the expected excess of the raw core count at zero over one (positive part), and l the shortfall in raw core cost from P.
Then $`1\le P-l-e+1/2`$. Indeed count the core union first. Between successive centers of inclusion-maximal full intervals (elect once at ties) separation h lies in $`[A,B]`$. Outside the two cores at most $`(h-(u+v)/2)_+`$ remains for core lengths u,v. Its integral over this range is $`\min(a,L)\min(b,L)/2`$ by subtracting endpoint squares. Apply the different-packet bound and stationarity.
Hence $`1/2\le P=m-1`$ and $`e+l\le\eta`$. Scale centers and lengths so one is a median of core length under normalized majorant core cost. Write H for the rescaled core intensity majorant on lengths alone, so $`\int u\,dH=P`$.

**Step 9 [uses 8].** A short group with lengths at most x and majorant cost h satisfies $`h\le400(x/T+4\eta)`$ if a disjoint group of lengths at least $`2T`$ has cost at least $`1/4`$.
Indeed the event E that one long core covers $`[0,T]`$ has probability at least $`1/8-2\eta>1/10`$, by counting centers then subtracting excess. Elect the longest core per packet, losing at most e in cost. The spatial average Y of elected short counts there has mean between $`h-2\eta`$ and h and variance at most $`xh/T+4h\eta`$ by the different-packet bound and the same-point contribution (each weight at most $`x/T`$).
The expectation of $`Y1_E`$ is at most e by integration of raw excess. For $`h\ge64\eta`$ Cauchy gives $`h/20\le\sqrt{\operatorname{Var}Y}`$, proving the bound, also immediate for smaller h.
Thus cost at $`u\le x<1`$ is at most $`800x+1600\eta`$. Cost at $`u\ge2^{14}`$ is below $`1/4`$ by applying the claim to $`x=1,T=2^{13}`$. To bound intensity above one quantitatively, repeat with long cost at least $`1/8`$: E then has probability at least $`1/16-2\eta`$, giving $`h/25\le\sqrt{\operatorname{Var}Y}`$ for $`h\ge64\eta`$. This still contradicts $`h\ge1/4`$. Hence $`H([1,2^{14}])\ge2^{-17}`$.

**Step 10 [uses 8–9, THM_MARKED_PACKING Steps 8–10].** Put $`s=2^{-80},\ \delta=2^{-64},\ q=H([s,\infty))`$. Then $`1/8<q<2^{19}`$ by the median below one and summing Step 9 over 80 dyadic bins below one (take left limits for upper endpoints). Each bin starting at x costs at most $`1600x+1600\eta`$ and contributes at most that divided by x to q.
Call a raw core bad if its intersection with the union of others exceeds fraction $`\delta`$ of its length. Total bad cost is at most $`2e/\delta`$ since multiplicity on overlaps is at most twice excess. Keep nonbad cores of length at least s and shrink by factor $`1-2\delta`$. They are disjoint by the overlap test including containment.
Their intensity is at least $`q-D/s`$ where $`D=\eta+2\eta/\delta`$ and their cost is at least $`P'=(1-2\delta)(1/2-800s-1600\eta-D)`$.

**Step 11 [uses 10].** Count successive surviving pairs per unit length divided by q with mark lengths u,v before shrinking, retaining numerators. Set $`y=q(h-(1-2\delta)(u+v)/2)\ge0`$.
This measure has mass at least $`1-D/(sq)`$ and first y moment at most $`1-P'`$. Indeed forward gaps span at most unit volume per unit length, and both endpoint marginals are the survivor intensity by stationarity. Nonempty realizations have no last or first point almost surely.
The pair bound dominates this measure by dy times independent marks of law $`1_{u\ge s}H(du)\,dn/q`$. For the normalized survivor edge measure $`\mu`$ we have $`\int (1-y)_+\,d\mu\ge\mu(1)-\int y\,d\mu\ge P'-D/(sq)`$. The dominating measure integrates $`(1-y)_+`$ to $`1/2`$, so the deficit is at most $`1/2-P'+8D/s<2^{-55}`$.

**Step 12 [uses 11].** Restrict to $`u\ge1,\ y\le1/2`$ and both numerators divisible by 32. This part of the dominating integral contributes at least $`2^{-17}2^{-19}/(4\cdot32^2)`$.
Yet $`h\le(u+v)/2+4\le9(u+v)/2`$. After division by 32 even the shrunken cores overlap, so at least one projected raw letter must be bad there. By invariance, projected bad letters of length at least s have intensity at most $`2\eta/(\delta s)`$. Pullback divides intensity by 32, and each original survivor has only two incident edges.
The actual contribution is at most $`8\cdot4\eta/(32\delta s)`$ after normalizing. The difference exceeds $`2^{-55}`$, a contradiction. This uses simultaneous marked-word incidence and division even with no control on the length ratio.

**Step 13 [uses 7,12, THM_W69C_DIVISION, THM_W69C_MIXED].** Fix $`0<c\le1,\ C_0\ge2,\ 0<\rho<1/2`$. Take at most N distinct positive integers split between $`[cN,C_0N]`$ and $`[M,RM]`$, $`M\ge N`$, at most $`\theta N`$ assigned to the latter.
For fixed R and all large N, uniformly positive measure of times $`(a+x/N)/j`$ modulo one with $`2\le j\le\rho N,\ (a,j)=1,\ 0<x<\rho`$ has $`\|vt\|>1/N`$ for all labels v, for any $`\theta\le3/4+2^{-221}`$ or any half-cost bound of Step 7 at its stated R.
Otherwise Wave 69C gives Step 1 with $`m\le2\theta`$. Its common-offset conclusion follows unchanged by the same threshold enlargement. This gives strict LRC for $`N=k+1`$. Onset and measure can depend on R.

## BARRIER_W70C_FLOW and OPEN_W70C_LIFT

**Step 14 [THM_W69C_SHELLS, THM_W69C_MARKED_WORDS].** For $`R=2,5/2,3`$ respectively the separate shell cutoffs lie in
$`(39/25,313/200],(38/25,307/200],(1501/1000,301/200]`$.
Use Wave 69C for the lower ends. For the upper ends take $`f_d(t)=1_{t\ge dc},\ g_d(t)=1_{t\le41/100}`$ with $`1000c=191,190,189`$ respectively. With that wave's enlarged coefficients the zeroth signed integral is at most m and the first at least one by direct integration through d equal to five for f. Scale both families down together.
Also $`3/2<\nu(2)\le8195/5184`$. Hence Step 13 strictly beats $`T(2)`$ since $`8195/5184<633/400`$. For the two larger ratios it beats the shell cutoff and published numerical budgets. Comparison with the unknown exact word cutoffs there and the old existential common budget is unresolved.

**Step 15 [uses 2–4, EX_W70C_FLOW].** Retain only the two contact boxes and divisor orders, endpoint balances by length and class with initial intensity equal to the majorant, and unit signed volume. Use symmetric left-right statistics. The replay constructs feasible densities at costs $`13/8`$ (lengths 1,2 each carrying half the cost) and $`7/4`$ (unit length).
For each unordered primitive pair of types $`(a,i),(b,j)`$ and each contact kind mix threshold functions, zero beyond $`d=10`$. Facing uses $`1_{t\ge dc}`$, switches $`1_{t\le c}`$. Divide the replay's nonnegative coefficients by $`\gamma`$. Each block sums before division to $`6079/10000`$, with zero functions available, so boxes and all orders hold.
For each distinct orientation the event weight before time integration is $`\lambda_a\lambda_b w_i w_j/(24d^2)`$ times B or A and the coefficient. Charge the left type $`(a,[di])`$ once with positive sign except negative for the larger switching endpoint. By reflection this gives half the endpoint equation. For volume charge $`Bt`$ or $`-At`$. The solver inverts specified rational bases and checks all 37 or 10 equations including block sums.

**Step 16 [uses 15, THM_W32A_JITTER].** At $`7/4`$ the facing measure divided by intensity is even a stationary adjacent-gap law on six-residue words after forgetting higher digits and the divisor. Class marginals are correct by balance, and actual residues within a class are uniform by independent unit multiplication of the primitive numerators. The mean gap is $`4/7`$ by volume.
Use the conditional next-residue and gap distribution from that measure as a stationary two-sided Markov transition. Positive gaps give divergent sums each way by recurrence or the ergodic theorem. Length-bias the root gap and shift uniformly inside it to stationarize in space (translation exchanges equal boundary terms by index stationarity). Gaps at most one ensure coverage.
Separately a stationary product-pair cover at this same intensity exists by jitter and independent Haar marking. The Markov construction controls adjacent pairs only. Neither construction realizes the full joint law.

**Step 17 [uses 16, THM_W35A_HARMONIC_COLLAPSE].** In fact no stationary singleton cover with full division, exact first intensity $`dx\,\lambda(da)\,dn`$ and product domination admits a Markov renewal description on the observed marks, even after grouping them into finitely many classes.
Let $`b=\lambda(1)`$ denote total intensity and L the maximum length. At a typical point let G be the forward gap, $`H(t)=\Pr(G>t)`$, and $`N(t)`$ the number of successors within distance t. Harmonic Collapse gives exact product, so $`\mathbb E N(t)=bt`$ even conditional on the initial mark.
Define $`D(t)=\mathbb E[(N(t)-1)_+]-b\mathbb E(t-G)_+=H(t)-1+b\int_0^t H(u)\,du`$. Integration with an exponential factor gives
$`H(t)=e^{-bt}+D(t)-b\int_0^t e^{-b(t-u)}D(u)\,du`$.
Since $`H(L)=0`$, necessarily $`\sup_{[0,L]}|D|\ge e^{-bL}/(2-e^{-bL})`$. For a Markov renewal the conditional expected count after the first successor given its class and G is $`b(t-G)_+`$ by the same Palm product and restart, giving zero discrepancy. Thus the adjacent realization in Step 16 cannot lift while preserving this restart property. At $`b=7/4,L=1`$ discrepancy must exceed $`1/11`$ since $`e^{7/4}<6`$.

**Step 18 [uses 13–17].** Can a single stationary division-invariant packet cover at ratio two realize cost at most $`13/8`$ or $`7/4`$? Can the mixed-band measure theorem beat both separate cutoffs for every fixed ratio, or reach every fixed budget below one?
