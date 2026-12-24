# Wave 69C · Simultaneous division of return windows

## THM_W69C_DIVISION

**Step 1 [OBJ_W68C_FIBERS].** Fix $`0<c\le1,\ C\ge2,\ R\ge1,\ 0<\rho<1/2`$. Let integers $`N\to\infty`$ and real $`M\ge N`$ vary.
Take at most $`N`$ distinct positive integers $`V=A\sqcup B,\ A\subset[cN,CN],\ B\subset[M,RM]`$.
Write $`W_\rho=\{(a+x/N)/j\bmod1:2\le j\le\rho N,\ (a,j)=1,\ 0<x<\rho\}`$ with integral $`a,j`$.
Suppose its measure with every $`\|vt\|>1/N`$ tends to zero. We derive a stationary cover on the line with simultaneous division symmetries.

**Step 2 [uses THM_W68C_MIXED_BAND, proof Steps 6–8 only].** Extract translated progressions from B, greedily maximizing new labels in $`iN`$ terms at stage i. Keep A as a step-one piece.
Take subsequential limits of proportions in units of N, then a slowly growing prefix with sum of absolute errors tending to zero. Put unassigned and zero-limit B pieces in S.
Every translate of every positive-integer-step progression of $`LN`$ terms meets S in $`o(N)`$ for fixed L, uniformly by comparison with each fixed stage $`i\ge L`$ whose limiting proportion tends to zero with i.
Group positive pieces by eventually fixed rational step ratios after extraction, with all other ratios escaping in reduced height. Include step one even for empty A.
Use representative g equal to one there and one actual step elsewhere. All labels in each group are at least $`c_g Ng`$ for some fixed $`c_g>0`$ since a representative of proportion $`\alpha>0`$ has $`g\alpha N/2\le RM`$. Use $`c_1=c`$.
Extract $`\xi=\lim N^{-1}\sum_{v\in S}\delta_{v/M}`$ weakly. Set $`m=2\xi([1,R])`$.

**Step 3 [uses 2, INPUT_AFFINE_COLORS, THM_W68C_PROGRESSION_MISS].** Fix integer $`D,H\ge1`$, $`L=\max(C,R),\ K=D+LH`$ and tolerance $`\tau>0`$. Time is uniform modulo $`N!`$.
We can condition on finitely many ordinary centered frame events of positive limiting joint probability so that the limiting probability of any $`\|vt\|\le K/N`$ outside S is at most $`\tau`$.
Indeed choose finitely many groups including the base so omitted raw mass times $`2K`$ is below $`\tau/2`$. In each chosen group require a primitive return
$`\epsilon\le N(jgt-a)\le2\epsilon,\ 2\le j\le c_g\epsilon N/(2(K+1)),\ (a,j)=1`$ with separately chosen small fixed $`\epsilon>0`$.
Within that group the conditional error can be made arbitrarily small. The tail beyond finitely many pieces costs at most $`64(K+1)`$ times its raw proportion, then each fixed piece in $`h+(rg/s)[FN]`$ costs at most $`128r\epsilon(K+1)(F+s)`$ by the cited proof Steps 2–4.
Different groups' observations are independent in joint limits. As in Wave 68C Step 8 take a rational basis of offsets modulo $`g\,O(N)`$ integer multiples divided by fixed integers, deciding bounded relations diagonally.
Clearing denominators gives horizontal selection marks and fixed levels with no bounded scaled relation. Return rectangles are ordinary primitive-column tests, omitting $`j=1`$ at vanishing cost. Boundaries have zero limiting mass.
Apply independence first to finite pieces, then approximate the omitted groups and each chosen group by raw summability at fixed conditioning probability. This proves the claim without conditioning on any offset.

**Step 4 [uses 1–3].** Choose the base $`\epsilon<\rho/(4D)`$. For $`|u|\le H`$ the shifted time $`t'=t+u/(NM)`$ changes $`N(jt-a)`$ by at most $`jH/M\le\epsilon/2`$.
For every $`1\le d\le D`$, $`t'/d\in W_\rho`$. Reduction divides numerator a, denominator $`jd`$ and scaled offset by $`(a,d)`$, leaving denominator at least j.
A hit outside S at $`t'/d`$ forces the Step 3 error by multiplying by d. Each such divided time is uniform modulo one before conditioning.
Thus under these same frame events the limiting S miss at each divided time is at most $`\tau`$, by Step 1 and positivity of the fixed conditioning probability.

**Step 5 [uses 2–4, THM_PACKET_PAIRS].** Record all integral lifts $`(v,n)`$ of S at positions $`x=-N(vt-n)/y,\ y=v/M`$ with marks $`a=2/y`$ and $`n\in\widehat{\mathbb Z}`$ (residues at every fixed level). Group equal centers into packets.
Extract jointly with the frames before conditioning. This is the integral part of the cited packet theorem with numerator sign reversed, since bounded positions use bounded errors. In this limit every Step 3 conditioning preserves the entire packet intensity and ordered different-packet product measure, by that theorem on bounded scores.
Each packet has one position. The individual letter intensity is at most $`dx\,\lambda(da)\,dn`$ where $`dn`$ is Haar probability and $`\lambda`$ is the image of $`y\,\xi(dy)`$ under $`2/y`$.
Indeed integrate each label at finite residue levels before taking limits, then truncate counts and use monotone convergence. The same bound applies after conditioning. Distinct packets have distinct positions by the product bound.
The unconditioned packet law is translation invariant and unchanged by $`P_d`$ selecting $`d\mid n`$ and dividing both x and n by d, dropping empty packets. These follow from shifting time and dividing time by d before limits, since every fixed residue period divides $`N!/d`$ eventually. The maps read bounded enlarged windows with null boundaries.
Consequently the first and different-packet product measures stay fixed under either operation even on the conditioned laws.

**Step 6 [uses 4–5].** Take d uniform on products of the first h primes with exponents independently uniform from 0 to h. Set D to their maximum product, $`H=hD,\ \tau=1/h`$.
Under the common conditioning first subtract independent uniform $`u\in[-H,H]`$ from positions and then apply $`P_d`$. By Step 4 the origin misses intervals of lengths a with probability at most $`1/h`$ (integrate in u, using null endpoints).
Translation by fixed s now changes the law in total variation by at most $`|s|D/H`$. Applying fixed $`P_e`$ changes it by at most the variation distance between d and ed, tending to zero by the exponent boxes.
Extract a local weak limit as h grows. Packet counts on bounded windows have fixed first and second moments. Large packet sizes have uniformly vanishing probability there by the letter bound. Hence tightness follows by compact marks and bounded counts on an exhaustion.
First packet moments pass by uniform integrability, and different-packet moments are at most product by truncation on continuous nonnegative tests. In particular packets cannot merge. Window cuts and divisibility selections pass by null boundaries and clopen residues.
The limit is stationary, invariant under every $`P_e`$ and covers zero almost surely by closedness with bounded lengths, hence covers the line by rational translates. It has the Step 5 letter majorant, with different-packet letter pairs dominated by its square.

**Step 7 [uses 6, THM_CP_COMPLETION].** Keep the longest interval per packet, forgetting numerators. This stationary cover has cost (mean length per unit volume) at most m, so $`m\ge1`$.
Its product minus ordered factorial measure is completely positive (CP) on finite disjoint continuity cells. Indeed before the last limit the elected centers have fixed intensity and exact factorial product by Step 5. Election after forgetting numerators is continuous on each nonempty finite packet, including ties in length. For a count vector X on finitely many bounded disjoint continuity cells, the prelimit raw second matrix E[XXᵀ] equals λλᵀ+diag(λ) for the common mean vector λ.
The cell counts converge in law, so the matrices truncated to total count ≤K converge for each integer K. The discarded matrices are CP as sums of nonnegative outer products.
Subtract the truncated limit from the fixed raw matrix, then let K grow. By closedness of the finite-dimensional CP cone the difference remains CP. The limiting mean is λ by uniform integrability, so subtracting the common diagonal identifies this difference with the factorial deficit. Rescaling positions and lengths together puts lengths in $`[1,R]`$ without cost change.

## THM_W69C_SHELLS and BARRIER_W69C_ONE_MODULUS

**Step 8 [uses 5–6, THM_W32A_RAW_DILATION, THM_W32A_DILATION, proof Steps 19–25].** Use either all divisors $`\mathcal D=\mathbb N`$ or just $`\mathcal D=\{q^j:j\ge0\}`$ for one fixed integer $`q\ge2`$. Shell d means largest common divisor of two numerators in this system.
Its Haar pair weight is $`\gamma/d^2`$ with $`\gamma=1/\sum_{d\in\mathcal D}d^{-2}`$ by scaling (infinite common divisibility is null).
Grow intervals to length $`ta`$ for $`0\le t\le1`$. First perturb lengths independently by continuous uniform factors in $`[1,1+\epsilon]`$, also perturbing the majorant. This commutes in law with selection. Use only the longest per center.
The covered fraction F has initial slope $`m'\le\int a\,d\lambda`$ with perturbed majorant, by the pair bound. Its slope loses $`B=(a+b)/2`$ at an exposed facing meeting and gains $`A=|a-b|/2`$ at an exposed same-direction overtaking.
Indeed exposed endpoints move at half their lengths, disappearing in pairs or switching to the faster endpoint. Ties of three are null after perturbation. Count per unit length by stationarity, or cut to long segments with bounded expected end errors by the two moment bounds.
The meeting times are positive separation divided by B or A respectively (omit zero A). Thus $`-F''`$ has density $`U f-V g`$ where $`U=\iint B^2\,d\lambda d\lambda,\ V=\iint A^2\,d\lambda d\lambda`$.
Here $`f=\sum_d\gamma f_d/d^2`$ and likewise for g. Each shell density after normalization is in $`[0,1]`$ by the different-packet bound, counting oriented left-to-right pairs and using $`dr=B\,dt`$ or $`A\,dt`$. Set zero-cost densities to zero.

**Step 9 [uses 8].** Both families obey $`f_{ed}(t)\le f_d(t/e)`$ for all $`d,e\in\mathcal D`$ a.e., and likewise for g. An exposed event survives restriction retaining both winners. Position and meeting time divide by e, the Jacobian cancels the shell weight ratio, and the new shell is d.
Since $`F(1)=1,\ F'(1)=0`$ (the density argument holds beyond one), integration gives $`\int_0^1(Uf-Vg)\le\int a\,d\lambda,\ \int_0^1 t(Uf-Vg)=1`$.
Send perturbations to zero by weak-star compactness of bounded densities, preserving these linear conditions including dilations. Now $`V=(\lambda(1)\int a^2d\lambda-m^2)/2`$ with $`\lambda(1)`$ denoting total mass, and $`U=m^2+V`$.
Under normalized $`\xi`$ the product of means of y and its reciprocal is at most $`(R+1)^2/(4R)`$ by $`y+R/y\le R+1`$. Equality holds for equal weights on the endpoints.
Hence $`V\le m^2 b,\ b=(R-1)^2/(8R)`$. Enlarge both coefficients to $`U=m^2(1+b),\ V=m^2 b`$ by scaling down each density family separately, preserving both integrals (take zero for a vanishing coefficient).

**Step 10 [uses 9, OBJ_W69C_SHELLS].** Retain exactly these shell orders, boxes and two integral constraints with enlarged coefficients, and $`m\ge1`$. This relaxation is feasible iff
$`Q(m)=\min_{0\le z\le1}\{zm+U K(z)+V z^2/2\}\ge1`$ where
$`K(z)=\gamma\int_0^1\max_I\sum_{d\in I}(s-z/d)\,ds`$.
At s take all divisor-closed subsets I of $`\{d\in\mathcal D:d\le1/s\}`$ relative to the system, including empty.
Indeed maximize $`\int_0^1(t-z)f(t)\,dt`$ by substituting $`t=ds`$. Values $`f_d(ds)`$ decrease under divisibility, hence are mixtures of such indicators by thresholding. A maximizing choice is measurable by finite comparison on each strip. For g use $`1_{t\le z}`$.
The attainable two integrals form a compact convex set by weak-star compactness. Separation from $`(-\infty,m]\times[1,\infty)`$ gives exactly this test, since zero is attainable, the second coefficient must be positive, and $`z>1`$ already gives at least m. Scale down to make the second integral exactly one.
This gives a computable cutoff $`s_{\mathcal D}(R)=\min\{m\ge1:Q(m)\ge1\}`$ for computable R. Truncate at $`d\le J`$ with error at most $`1/(2J)`$ in K at true normalization (extend by zeros), and enclose the normalizer by the integral tail. Finite maxima integrate by rational line crossings at rational z.
K is 1-Lipschitz by its support formula. Thus mesh bounds compute Q, and increasing m by a factor increases Q by at least that factor. At $`m=2`$ take $`Uf=2,\ g=0`$ constant. These bounds allow interval subdivision to any precision, even at equality.

**Step 11 [uses 10, single modulus].** For $`\mathcal D=q^{\mathbb N_0}`$ the maximum on $`q^{-j-1}<s\le q^{-j}`$ is $`[(j+1)s-z\sum_{i=0}^j q^{-i}]_+`$ since prefix increments increase. This is the sharp single-modulus test for these signed moments.
At $`R=2,\ m=3/2`$ modulus two excludes by $`z=19/50`$ giving $`4083267/4096000<1`$ (only strips 0–2 contribute).
Every single $`q\ge3`$ passes. For 3 set $`z=189/500,\ f_1=1_{[z,1]\cup[2z/3,1/3]},\ f_3=1_{[2z,1]}`$, all other f zero and all $`g_d=1_{[0,z]}`$ on the unit interval.
The two integrals are $`431723/288000,\ 288519647/288000000`$ before common scaling. For $`q\ge4`$ set $`z=1/3,\ f_1=1_{[1-(m+Vz)/(U\gamma),1]}`$ with all later f zero and the same g prescription.
Then the first integral is m and the second is increasing with $`\gamma`$, at least $`10937/10880`$ at four. These witnesses concern only the relaxation.

**Step 12 [uses 10, THM_W35A_DILATION_LIMIT, BARRIER_W35A_TWO_POINT_SAT].** For all integers use $`z=41/100,\ J=200,\ L_0=(1-z)^2/2,\ H_J=\sum_{d=1}^J d^{-2}`$.
Allow any subset containing one in the truncated maximum, or empty. Its integral I is the integral of $`[s-z+\sum_{2\le d\le J,\ ds\le1}(s-z/d)_+]_+`$.
Bounding omitted shells independently gives $`K(z)\le L_0-\gamma(H_J L_0-I)<1343/10000`$ by the replay's exact integration and $`\gamma>6079/10000`$.
Thus $`zm+1343U/10000+Vz^2/2\le1`$ excludes. At $`R=2,\ m=39/25`$ the left side is $`199928703/200000000`$. At $`R=5/2,\ m=38/25`$ it is $`247560063/250000000`$. At $`R=3,\ m=1501/1000`$ it is $`119997419483/120000000000`$.

Conversely, for every R at $`m=13/8`$ take $`g=0,\ f_d(t)=1_{t\ge d/5}`$ as in the cited step example. Shell orders hold with equality.
The second integral is $`U\gamma(4549/7200)>1`$, and the ratio of first to second is $`7250/4549<13/8`$. Scale to equality in the second. Thus $`s_{\mathbb N}(R)\le13/8`$.

## THM_W69C_MARKED_WORDS

**Step 13 [uses THM_VARIABLE_PALM, THM_W32A_JITTER, THM_CP_COMPLETION].** Write $`\mu(R),\nu(R)`$ for the minimum cost of stationary line covers with lengths in $`[1,R]`$ and factorial deficit respectively nonnegative or CP. Deficit means intensity product minus ordered distinct-point expectation.
Both minima exist. Bounded cost bounds intensity, hence gives local tightness, and product domination passes first moments by bounded second moments and gives limiting domination by lower semicontinuity. Closed coverage passes on rational points. For CP approximate each law by exact products with vanishing independent additions by Completion and apply necessity to the limit.
Thus $`3/2<\inf_R\mu(R)\le\mu(R)\le\nu(R)\le8195/5184`$ by the cited Palm and unit-length results. The exact-product infimum equals $`\nu(R)`$ by the same additions. Larger costs in either minimum problem are attained by independent Poisson padding.
The two functions decrease weakly. Lowering R to r costs a factor at most $`R/r`$ by scaling space and lengths by $`r/R`$ and raising small lengths to one. Deterministic mark maps preserve both bounds by pulling back cells (approximate by continuity cells in intensity measure using domination). It suffices to compute at rational R.

**Step 14 [uses 13, OBJ_W69C_WORD, THM_STATIONARY_WORDS construction adapted].** For rational R and integer $`n\ge4`$ take length types $`a=1+i/n\le R`$ for integers $`i\ge0`$ and include R once. Let b be their number, $`M=n^2\lceil R\rceil,\ s=2Mb,\ \delta=(ns)^{-4},\ e=\delta/100,\ L=\lceil4s^2/e\rceil`$.
A word has $`2M`$ sites, one slot per type per site. Slot counts lie in $`[0,L+1]`$ in integers. Occupied type a at i protects all sites within $`r_a=\lfloor na/2+1/2\rfloor`$ steps.
Every site at distance at least $`r_R`$ from both end sites must be protected. Minimize $`P=n\sum_a a p_a\le3`$ over means $`p_a\in[0,1]\cap e\mathbb Z`$ common to all sites and laws on these words.
With p repeated by site, set $`D=pp^\top+\operatorname{diag}p-\mathbb E XX^\top`$ for count vector X. Require $`D_{ij}\ge-\delta`$ in the domination version. In the CP version require entrywise error at most $`\delta`$ from a conic sum of $`zz^\top`$ for vectors in $`[0,1]^s`$ on mesh $`e/(4s^2)`$. These are finite rational LPs at each candidate p.

**Step 15 [uses 13–14, lower certificate].** Round lengths of an optimizer up to types, costing at most $`2/n`$. Count in consecutive cells of width $`1/n`$. Covering the middle of each required cell implies word protection. The original slot means u are at most $`2/n`$ and its deficit has the required sign or CP property.
For total count Z, $`\mathbb E Z^2\le2s^2`$. On $`Z>L`$ replace the whole word by all ones, changing each mean by at most e. Raise each mean independently by Bernoulli additions to the smallest mesh value at least $`u_i+e`$, adding at most $`3e`$ per slot.
The new deficit differs from the old plus $`\mathbb E[XX^\top 1_{Z>L}]`$ (original counts) by at most $`20e`$ per entry. Products of means cost $`4e`$, the diagonal $`2e`$, replacement $`e`$ and the additional raw seconds at most $`6e+3e+9e^2`$.
The target remains nonnegative or CP. In the CP case its entries are bounded by 2 by the new deficit formula. Normalize CP factors to coordinate sum one, so total coefficient is at most $`2s^2`$. Rounding each coordinate down to the specified mesh costs at most e per entry.
Thus the LP optimum P is at most the minimum cost plus $`2/n+2nbRe\le3/n`$ and below 3.

**Step 16 [uses 14, exact repair].** To each feasible word add independent random vectors. For each unordered pair of distinct slots add one count at either slot with probability $`\sqrt\delta`$ each, otherwise none. At each slot separately add one with probability $`2s\sqrt\delta`$.
Deficits add under independence. Each addition contributes the outer square of its mean. Thus off-diagonals gain $`\delta`$ and diagonals gain at least $`4s^2\delta`$. In the CP case subtract the LP cone witness. The residual is entrywise nonnegative with off-diagonals at most $`2\delta`$ and is diagonally dominant.
It is CP by placing each off-diagonal value on the outer square of the corresponding pair of unit vectors summed, then using singleton squares. In either version the exact condition holds, with common per-slot mean increase at most $`3s\sqrt\delta`$.

**Step 17 [uses 16, assembly].** Partition the integer line into M-site blocks with uniform phase. Independently choose one uniform cut site per block. From each cut inclusive to the next exclusive use the corresponding prefix of a fresh repaired word. Add one type R guard at each cut.
Conditional on cuts, prefix means are constant by site and deficits are direct sums of principal submatrices. Cross terms with guards therefore cancel. Given block phase the guards alone have CP deficit, one outer square per block by mutual exclusion. Average over cuts and phase using closed convexity, since guard means given phase are constant.
Every site within $`r_R`$ of a cut is protected. Else it lies far enough inside its segment for word protection to use only that prefix, since segments have length at most $`2M-1`$.
Place counts independently uniformly in their cells of width $`1/n`$ and randomize global phase uniformly in one cell. This gives stationarity. For fixed phase, bounded cell tests push the slot deficit through the matrix of placement probabilities by nonnegative congruence, since same-slot distinct placements are independent. Mean measures are phase independent.
Distances from any point of a protected cell to the relevant center are at most $`(r_a+1)/n\le(1+3/n)a/2`$. Divide positions by $`1+3/n`$ leaving lengths unchanged. This yields the two-sided certificate, for the corresponding optimum w,
$`P-3/n\le w\le(1+3/n)(P+3nbRs\sqrt\delta+nR/M)`$.
The error tends to zero since $`s=2Mb`$. This computes both cutoffs with no assumption equating them.

## THM_W69C_MIXED and OPEN_W69C_REMAINDER

**Step 18 [uses 1–13, 17].** Define $`T(R)=\max\{\nu(R),s_{\mathbb N}(R)\}/2\le13/16`$. For every fixed $`\theta<T(R)`$ and $`|B|\le\theta N`$, Step 1's strict measure is uniformly positive for all sufficiently large N.
Otherwise Step 7 gives $`m\ge\nu(R)`$ and Step 10 gives $`m\ge s_{\mathbb N}(R)`$, contradicting $`m\le2\theta`$. This uses the two tests separately. Each cutoff is sharp for its stated relaxation alone.
Step 12 permits $`\theta=39/50`$ for $`R=2`$, $`19/25`$ for $`R=5/2`$ and $`1501/2000`$ for $`R=3`$. More generally every fixed R admits one common absolute $`\theta>3/4`$ by Step 13.
With $`N=k+1`$ this gives strict LRC. For fixed base parameters and that absolute budget there is even some nondecreasing $`R_N\to\infty`$ giving strict LRC, by taking successive integer ratios after increasing onset thresholds. No growth rate or uniform measure in this diagonal is claimed.

**Step 19 [uses 18, THM_W68C_MIXED_BAND Step 12].** For fixed R let $`\eta>0`$ be the measure bound. Increasing the distance threshold to $`(1+\eta/4)/N`$ loses at most $`\eta/2`$ by interval lengths.
Integrate successful unit fractions at common x against $`\sum_{2\le j\le\rho N}\varphi(j)/(Nj)`$ with each fraction inside the sum. The integral on $`(0,\rho)`$ is at least $`\eta/2`$ by change of variables.
Some x therefore has at least $`\eta N/4`$ moduli each with successful fraction at least $`\eta/4`$. These units clear $`(1+\eta/8)/N`$ throughout time radius $`\eta/(8\max(C,R)MN)`$ by the speed bound.

**Step 20 [uses 18].** Does the same uniform measure conclusion hold for every fixed $`T(R)\le\theta<1`$? Neither a stationary word construction nor a feasible pair of shell densities supplies integer speeds. This is the residual part of OPEN_W68C_LARGER_TAIL.
