# Wave 77A · Joint valuation laws on one chart

Step 1 [THM_ATLAS_CLOSURE, THM_SOLENOID_REALIZATION]. For distinct positive integer speeds let $`L(V)=\max_t\min_{v\in V}\|vt\|`$ using distance to the integers. Put $`p_N(V)=\Pr(\|vt\|>1/N\ \forall v\in V)`$ for uniform circle time.
Use Haar probability on K=Ẑ. A zero-miss chart has a horizontal density f on (0,∞) × finite adèles, raw integral σ≤1 and a Solenoid Realization table with p(1)=0.
For any rational ρ>0 set F_b(x,J)=1_{(J,b)=1} f(ρx/b,ρJ/b) on x>0, J∈K. These numerator layers have total integral σ by adelic change of variables.
Indeed realize the chart by tight lists and replace step G by aG and speeds by d times themselves for ρ=a/d. Ratios divide by ρ, tightness and miss persist, and extraction gives a table at this normalization.
Write G_b(x,ν) for F_b averaged over the units at valuations ν, whose reference law μ has independent marginals μ_p(e)=(1−1/p)p^(−e).

Step 2 [OBJ_W77A_BLOCKS]. For each layer take a partition of primes into blocks S of size ≤r. The score M is the sum over layers of the integrals over x of G_b recoupled to maximize its mean while **keeping the full product marginal on each block**.
Precisely take the supremum over measurable probability kernels absolutely continuous relative to μ, with these marginals. Partitions may also depend measurably on x. Alternatively use the cost of any majorant of G_b given by a countable sum of nonnegative measurable terms depending on x and at most r valuations each, charged at product mean. These sets of primes may overlap.
Both budgets are additive on position restrictions (for a given majorant restrict its cost). For M this follows by pasting near maximizers on countably many disjoint pieces. Finite budget thus has vanishing tails.

Step 3 [statement, proved below]. For every normalization, the following lower bounds hold for either budget, with the stated restrictions on blocks or allowed terms.
- Singletons give A=2624297270235239/3418139716992000 > 3873307/5045040.
- One fixed pair of arbitrary primes plus remaining singletons gives B=283585961/422702280 > 2/3. Each majorant term must use a subset of one designated block, with the same pair everywhere.
- Arbitrary sets of size ≤2, ≤3, ≤6 give respectively more than 16/25, 3/5, 5427/10000.

Thus each bound holds for σ itself when the G_b have such nonnegative decompositions. For partitions this includes the closed additive span of the block functions in L²(μ) at almost every position.
Indeed with mean g and centered conditional means g_S, finite partial sums g+Σg_S are conditional means by independence. Thus Σ(−ess inf g_S)≤g by independence and positivity. Shifting by these infima gives the nonnegative expansion by martingale convergence. All statements use the unit averages only.

## A small-list substitute

Step 4 [THM_W74D_TEN_REDUCTION, THM_W76D_DEEP_HEAVY]. For ten distinct positive integer speeds we prove L≥δ=4/69. Divide out the gcd. If L<δ<1/11 the zero corner has a unique multiple H of 25, divisible by 125. Of the nine remaining lights at most four are divisible by 5 and no eight agree up to sign modulo 125.
Write E_v={t : ‖vt‖<δ} on the uniform circle. For any pair of reduced speeds a,b (divide out their pair gcd), the intersection measure is
I(a,b)=4δ²+[P((a−b)δ)−P((a+b)δ)]/(ab), with P(t)={t}²−{t} for fractional part {t}.
Indeed multiply the two interval Fourier series in L², pairing frequencies bn,−an. The coefficients sin(2πnδ)/(πn) give the difference by the cosine series of P+1/6 (integrate twice by parts). The correction is ≥−1/(4ab).

Step 5 [4]. In millionths of circle measure, each H-light intersection is at least 4δ²·10⁶ minus 160 for a unit light at five or 1850 otherwise, since the reduced H is divisible by 125 or 25 respectively.
Connect two lights with one a unit at five and differing signed classes modulo 125 (unequal up to sign). With the unit second, let t be the centered absolute residue of a/b modulo 125. On each fiber of translates by i/125 where H fails clearance, their joint losses occupy at most
K_t = max over j modulo 125 of #{0≤i<15 : (ti+j mod 125)<15}
digits. Indeed 250δ<15, and the unit light reindexes the digits bijectively. Thus the intersection **outside** E_H has measure ≥I(a,b)−2δK_t/125.
The replay checks this is at least 5260 millionths, or 5870 when 5 divides t. It checks both estimates of this step for all coprime ab≤2000 and the common tail 4δ²−1/8000 for every eligible t.

Step 6 [4–5]. With b=1,…,4 nonunits at five take any spanning tree of the complete bipartite graph between units and nonunits. For b=0 use the connected complete multipartite graph of signed classes.
Outside E_H subtract the eight tree intersections from the sum of light measures there to upper bound their union, since the induced subgraph on any nonempty hit set is a forest.
The uncovered measure is at least 1−20δ+36δ²+[8c−160(9−b)−1850b]/10⁶ with c=5870 for b>0 and 5260 otherwise. The minimum is 12803/39675000>0, a contradiction.

Step 7 [6, INPUT_FOUR_SPEEDS, INPUT_FIVE_SPEEDS, INPUT_SIX_SPEEDS, THM_W68D_DEFECT1_SEVEN, THM_W69D_DEFECT1_EIGHT, THM_W72D_DEFECT1_NINE, THM_GAIN55]. Define D(s) as the sum of indicators of s below the thresholds
1/k for k=1,…,10, then δ, then 211/(400k) for k≥11. Lists of size j≥0 have L at least threshold j+1, using L(empty)=1.
For one speed this is immediate. For two normalized speeds use thirds if both units, else clear the multiple and translate by thirds. For three use quarters if none divisible by four. Otherwise divide out the gcd first and restart if necessary. With two evens clear them then translate by halves for the odd, and with one even translate by quarters after clearing it (each odd spoils at most two digits).
For this last case sign the two odds u,v to be 1 modulo four. Failure on the odds for all four shifts requires opposite quadrants at ut,vt off null boundaries. Its probability is (1−E[C(ut)C(vt)])/4≤1/2, with C the sign of cosine of 2π times the argument. Indeed multiply the two opposite-sign indicators for sine and cosine. The sine correlation cancels with its doubled-frequency copy by doubling invariance. The bound is strict by agreement near zero, whereas the even passes half the time.

## From the table to multiplier lists

Step 8 [1–2, THM_SOLENOID_REALIZATION, INPUT_FIBER_TILT]. Suppose the chosen budget is finite. Write a=1/110 and let E(B) be the sum of costs on layers b>B and costs at x≥aB/2, so E(B)→0.
In the table, conditional on the ordinary frame and polynomial coefficients z, primitive lines v independently read arrays at (x_v,J_v,R_v z). Denote by H_D the conditional probability of all zeros on a finite bit set D of multiplier-denominator pairs. At (hx,hJ,T_h Z) these are the voids at (x,J,Z) with multipliers multiplied by h. T_h preserves coefficient Haar.
For an integral column (m,n)=ℓv, write (x,y) for its real entries and J=mi+nj, W=mw+nη for its finite entries, iη−jw=1. The bit (ℓ,b) has mean F_b(x,J) over coefficients and array. It can hit only at x>0, |y|<b, b dividing W and (J,b)=1.

Step 9 [8]. For P large sample s,t,u independently uniformly on [a,1],[0,1],[0,ξ], ξP<a/4, and take y=(mt+n)/s, x=ms+uy. This parametrizes an absolutely continuous lift. Through primes P take i uniform unit and j uniform on p^L Z_p independently. Above P take primitive uniform rows.
Use Haar completions conditioned on η a unit through R>P (automatic through P). Also apply any finite coefficient tilt of INPUT_FIBER_TILT concentrating onto the first coordinate with bounded density H₀. It preserves each restricted coefficient law for m≠0. All changes preserve coverage by absolute continuity.
At p^e exactly dividing b and J a unit the divisibility gate costs p^(−e) before conditioning by the uniform completion parameter. Since Jη−jW=m, through R it requires p∤m. If p divides j the conditioning is automatic, otherwise its cost factor is p/(p−1).
Hence charge 1/b with extra factors 1_{p∤m,J unit} p/(p−1) at P<p≤R dividing b. Replacing high primitive rows by unrestricted ones for this upper bound costs at most ζ(2). Each extra factor then gives zero or a normalized unit law.

Step 10 [9]. At fixed u, change (s,t) to (x,y) for m≠0 with inverse Jacobian s/m². At fixed x,y write z₀=|x−uy|, X=⌊z₀/a⌋. The sign of m is fixed, z₀≤|m|≤X, and n lies in an interval of length |m| depending on m.
We claim the unweighted sum of J laws with the extra factors has density O_r(X²) on **any joint block of ≤r primes** relative to Haar. Unit parts are uniform by simultaneous unit symmetry. The extra unit laws cost at most 2 each. For each other prime in the block impose a divisor of m as follows, evaluating at a fixed J off null sets.

Step 11 [10]. For low p put l=L+ν_p(n), allowing infinity. If ν_p(m)<l, fix e=ν_p(J)=ν_p(m) and charge density ≤2p^e. Otherwise sum over e=l≤ν_p(m), charging p^e and requiring p^(e−L) dividing n.
For remaining high p sum over e=min(ν_p(m),ν_p(n)) with charge p^e and p^e dividing n. These bounds follow from convolution with Haar on the indicated ideals.
Write d for the product of p^e forced into m, d′ for the product forced into n. Then d′≤d≤X, and the number of choices is ≤(X/d)(X/d′+1) even with moving n intervals. Multiplying by ≤2^r d and summing 1/d′ costs O_r(X²), by geometric series for each variable exponent and ≤2^r case splits. This proves the claim, including j=0 at low primes by taking l infinite.

Step 12 [2,9–11]. After the Jacobian, every block marginal costs O_{a,r}(1), as does total mass. Divide the measure by twice a common bound. For partitions complete to a coupling by adding the missing mass times the product over blocks of normalized marginal deficits.
Only finitely many primes are affected at each x,y,u (outside primes through max(X,R) the laws are Haar), so completion is absolutely continuous and measurable, including for varying partitions. For overlapping nonnegative terms integrate each directly against its marginal bound.
Integrating dy/b on |y|<b now bounds total hits for m≠0 by a constant times budget, also on any layer or x restriction. Omitting all but 1≤m,b≤P costs O_{a,r}(E(P)), since for b≤P negative m cannot hit and m>P gives x≥aP/2.

Step 13 [9]. For m=0 one needs 0<n<b, with b free of factors through R by the unit condition and (J,b)=1. Bound the tilt by H₀. The density of nj costs ≤ζ(2)n(∏_{p≤P}p)^L, and un/s has density ≤1/(ξn). The gate costs 1/b. Summing first over n gives cost at most ζ(2)H₀(∏_{p≤P}p)^L ξ^(−1) times the raw mass of b>R. Take R last to make this negligible.

Step 14 [8–13, INPUT_FIBER_TILT]. For primitive v=(h,k), h>0, let D_v consist of (ℓ,b) with ℓh,b≤P, (ℓh,b)=1, ℓ|ht+k|<bs, b dividing ht₀+k, where t₀ is uniform modulo D=lcm(1,…,P).
Then the expectation of ∏_v H_{D_v}(hs,hi+kj,T_h Z) is o(1) as P→∞, taking j=0 through P, unrestricted high i,j, and independent Haar Z. Empty factors are one.
Indeed for L large, j vanishes modulo D, η=i⁻¹ there, and t₀=iw modulo D is uniform. Replacing primitive high rows in this finite test costs ≤Σ_{p>P}p⁻². The preceding omissions bound the expected product before taking limits, by conditional independence.
At fixed P send L→∞ and ξ→0 and concentrate z at a common finite stage to make R_v z approach T_h Z with Z the Haar first restriction. There are only finitely many active v since |k|≤2P. Approximate all voids on their compact ranges in Haar L¹ by continuous finite-stage functions. Errors are uniformly bounded by O_P(1) times the approximation error since the horizontal derivative in s is ≥h/2 for ξ small, the finite density is ≤h∏_{p≤P}p/(p−1), and restriction preserves Haar. This proves the limit.

Step 15 [14, LEM_ROUGH_PENCIL]. Condition on s,t,t₀,Z and low i. Each hit probability (one minus the corresponding void) is a function of i_high+(k/h)j_high, h≤P. For max(h,|k|)>2B a tested bit has m>B or b>B.
Their expected summed hit probabilities are O_{a,r}(E(B)) by Steps 10–12 with u=0 and low j=0, since uniform t₀ pays 1/b and m≤P is invertible at every prime above P. The same estimate holds at j_high=0.
Thus the expected infimum of the voids with j_high=0 tends to zero by Rough Pencil on the distinct slopes k/h. Indeed if the conditional mean infimum exceeds ε on sets of measure ε along a subsequence, choose increasing cuts with unconditional tails <ε·2^(−2j−3). By Markov one can select conditioning points there with all conditional tails ≤2^(−j) and shifted product mean tending to zero, contradicting that lemma.

Step 16 [8,14–15]. Sample one table array at (s,i,Z) and form the list of mD/b with bit (m,b) selected, 1≤m,b≤P. These are distinct by coprimality. The time (t−t₀)/D modulo one is uniform independently of the list given s.
Any bit from D_v at multiplier m=ℓh hits at radius s since |mt+ℓk|<bs and b divides mt₀+ℓk. By reindexing the probability of absence on that line in this one array is the unshifted void, so miss probability is o(1).
Off arbitrarily small neighborhoods of the finitely many relevant thresholds in Step 7, a list shorter than D(s) has bounded size and clearance ≥s+ε for a uniform ε>0. This forces positive uniform miss measure by translating a maximizing time by the difference of two independent times whose phases land in identical boxes of mesh <ε. The collision probability is at least the reciprocal number of boxes by Cauchy. Thus short lists have probability o(1).

## Dual certificates

Step 17 [16]. Take nonnegative bounded step weights w vanishing outside [a,1). For the allowed sets S and their subsets, including the empty set, require

```math
W_S(x)=\sum_{\substack{m\ge1\\p\nmid m\ (p\in S)}}\frac{w(x/m)}m\ \le h_S=\prod_{p\in S}(1-1/p).
```

Then ∫w(s)D(s)ds is at most budget. Indeed the weighted expected list count integrated in ds has liminf at least this demand, and changing x=ms gives at each x the measure Σ_{m≤P} w(x/m) Law(ν(mi))/m on every layer.
For S through P, the mass at valuations with prime-power product d is at most W_S(x/d)/d≤h_S/d. Higher primes have independent reference law. Complete as in Step 12 (if mass one nothing is missing), or charge the terms directly. Constraints for subsets follow also by summing over all powers of removed primes.

Step 18 [17]. For knots z_j increasing to 1 and values w_j on [z_j,z_{j+1}), use zero elsewhere including the last knot. Let I be the trapezoidal upper sum for ∫w(t)/t dt (convex reciprocal on each interval) and V=∫w+Σ z_j|w_j−w_{j−1}| including both endpoint jumps.
Then W_S(x)≤h_S I+C_S V/x by summation by parts on w(x/u)/u, whose variation is V/x. Prefix discrepancy is bounded by C_S=2^(|S|−1) for nonempty S by inclusion-exclusion on floors, and one for the empty set. For a singleton p use the sharper (p−1)/p from ⌊u⌋ mod p divided by p minus (1−1/p){u}.

Step 19 [17–18]. For singletons use knots j/d≤1, j positive integral, d in 1,…,20 or 69/4. First ten values in order are 1/20, 1/10, 29/200, 23/140, 1/5, 1/4, 17/56, 5/14, 2/5, 7/15.
At each later knot x<1 set w(x) to the minimum over primes p≤23 of h_{p} minus the m≥2 part of W_{p}(x). The replay checks all simultaneous jumps m z_j through x=6, with W_empty≤19/20 and individual bounds through 19, then I+V/6<1. Demand equals A.

Step 20 [17–18]. For one fixed pair use knots j/18 and the same greedy minimum for the pair and other singletons. For primes >23 drop their sieving but retain cost factors 28/29 then 30/31 for the first and second such prime in a test. This gives 55 classes.
For each resulting constraint W_S≤c verify all bins n=⌊18x⌋ below the common tail cutoff in fixed_pair, using W_{S+p}(x)=W_S(x)−W_S(x/p)/p for p outside S. Above it h_S I+2V/x≤c (use V/x for empty S). Minimum demand equals B.

Step 21 [17–18]. For (r,T)=(2,20),(3,40),(6,110) use knots j/T. The replay constructs integer prices in units 10⁻¹². At bin n=⌊Tx⌋ compute U(n) by flooring each scaled summand of W_empty, at error ≤n. Apply Step 20 recursively with floored quotients to estimate scaled W_S, at absolute error ≤2^|S|·(n+1) by induction.
With w_n initially zero for n<T take the minimum certified integer slack over S of size ≤r, adding this to w_n since m=1 enters all tests equally. For n≥T require slack ≥0. In increasing prime recursion prune remaining extensions starting at p when h_S(1−1/p)^(r−|S|) minus the current upper bound already pays the incumbent (in common units), since sieving only decreases W. No prime cutoff is assumed.
The replay verifies every bin through the start of the analytic tails at x=15,30,213 respectively by Step 18 using the first r primes for minimum h. Integrating all threshold intersections exactly gives the strict bounds of Step 3.

## Finite transfer and sharp limitations

Step 22 [3, THM_ADELIC_ATLAS, THM_ADELIC_FRONTIER, INPUT_GRID_BESSEL]. For distinct positive integer speeds |V|≤βN, β=94/125, N→∞, p_N→0, extract a tight sublist U of zero limiting miss as in Frontier Step 2 before minimality. Indeed Grid Bessel supplies an arbitrarily small miss on a fixed-length grid, meeting at most one chart substantially, with negligible remainder. Only finitely many charts have mass ≥1/4. Thus some chart covers and |U|≥(1/2−o(1))N.
Here compact apertures bound both numerator divided by N and denominator relative to the chart step. Finitely many denominators fit one integer grid of bounded normalized length by taking a common denominator and using integrality.
A compact aperture gives an anchor g holding ≥N/3 labels on g[CN] for all sufficiently large fixed C by diagonal contradiction. Every such anchor overlaps U by ≥(5/6−β−o(1))N, hence has fixed rational ratio to its step after extraction by separation. This bounds all mutual reduced heights uniformly by contradiction.

Step 23 [22,3]. In each normalization ag/d through any fixed integer R form the finite atlas score at level L≥3. For reduced v/(ag/d)=m/b keep b≤L and m/N in bins I=[j/L!,(j+1)/L!), 1≤j<L·L!. For each valuation cell C on primes through L capped at L, tabulate count(b,I,C)/(N·μ(C)), using reference product probability μ(C). Sum maxima of these tables under couplings of the prescribed block marginals, separately per bin and layer.
For any fixed partition the profile analogue increases to M. Lift finite couplings by conditional product tails. Conversely average any admissible density on refining cells on finitely many layers and compact dyadic intervals away from zero. Block constraints persist and L¹ martingale convergence tests bounded G_b. Exhaust and take suprema.
Thus for any bound c strictly below the corresponding Step 3 constant, some fixed L works for all large N and sufficiently small miss, all such anchors and scales and all fixed partitions in that class. Otherwise take failing L→∞, stabilizing partitions on each finite prefix by extraction. The limit still belongs to the class (a pair may escape). On U every fixed cell converges by tight realization and null boundaries. Monotonicity in level and labels and continuity of finite maxima force limit score ≤c, impossible.
For c>β some two-prime rectangle across blocks has absolute alternating sum ≥(c−β)/(n t(t−1)), n=L(L·L!−1), t the prime count through L. Compare to block-axis interpolation from zero. Telescoping individual coordinates inside each block and then preceding blocks bounds each entry error by at most t(t−1)/2 rectangle maxima. The interpolant is a sum of block functions, so has the same expectation under every admissible coupling, including the reference product law. Comparing the original table to it under both laws costs twice the entry error. Summing over n tables gives the stated bound. Enlarge L to absorb anchor heights. In particular c in (β,A) gives exactly the finite atlas conclusion for singletons without a twelve-speed input. For the lower block thresholds replace β throughout Steps 22–23 by any smaller positive mass cap below the chosen c.
This argument rederives the needed substeps of Rational Dilations and Finite Atlas. Their conditional conclusions are not proof inputs.

Step 24 [3,23, THM_ADELIC_FRONTIER, THM_SOLENOID_REALIZATION]. Any unrestricted sequence with k=|V|→∞ and liminf kL(V)≤3/4 gives a minimizing zero-miss table of σ≤3/4 by taking N just below 1/L and applying Frontier at weight one. In every normalization some layer has nonadditive valuation mean by A. Below 5427/10000 even overlapping nonnegative six-prime terms cannot represent the layers at any normalization.

Step 25 [2–3, EX_W77A_PAIR]. Test just the numerical score inequalities of Step 3 at every rational scale. Among profiles additive over one fixed pair and other singletons in some normalization the sharp raw infimum for these tests is B. Necessity follows from the pair score. Take the Boolean mask (0,3B] × {J∈K : J unit at 2 and 3}. Its raw mass is B.
In each nonempty numerator layer the two valuations are specified at max(0,−ν_p(ρ)), since a positive ν_p(ρ) forces that exact denominator exponent. All other conditions are independent of these. The two probabilities u,v are ≤1/2,2/3. Couple their events by nesting, retaining conditional marginal laws and all other primes independently. Singleton score therefore gains min(u,v)/(uv)≥3/2, enough even for A. All other bounds follow from the product test. At ρ=1 the singleton factor is exactly 3/2 by the same upper bound.

Step 26 [2, EX_W77A_GROUPS]. Without that structural restriction the score tests alone have sharp infimum zero, or 1/2 with the raw union bound imposed. For rational 0<σ≤1 form 7m disjoint successive prime groups starting at two, ending each as soon as its product of unit probabilities is ≤1/2 (Euler product divergence). Choose 2^m σ≥1. Take the mask (0,σ/h_S] on K restricted to units at their union S. One batch suffices at σ=1/2.
For clarity write r=ν_p(ρ), e=ν_p(b), v=ν_p(J). At p in S, a nonempty layer requires r+v−e=0 and min(v,e)=0, hence e=max(r,0), v=max(−r,0). Outside S only r+v−e≥0 and min(v,e)=0 are required. The real interval has length bσ/(ρ h_S).
At every scale and layer each group event has probability a≤1/2 as above. For every seven groups multiply the reference law by 1+∏ Z_i where Z_i is one on success and −a_i/(1−a_i) otherwise. The density is nonnegative and preserves every six-prime marginal by integrating out an untouched group. Use independent batches. This raises the mask integral by 2^m and lower bounds every tested coupling supremum and every majorant cost. For the latter, integrate the majorant under this absolutely continuous law, which leaves each term's expectation unchanged.
The same argument works for any prescribed finite maximum arity r with batches of r+1 groups. In particular rational scale changes and arbitrarily many finite refinements of the singleton score do not repair the loss. At any fixed finite collection of scales, Step 23 retains any thresholds strictly below the limiting scores at sufficiently fine finite levels. A cross-block rectangle is forced only where the finite score exceeds raw retained mass.

Step 27 [25–26, THM_ATLAS_CLOSURE]. Both masks belong to the closure and have positive miss. In Step 9 coordinates take s=1/4,t=1/2,u=0 and i odd, j even at two. Integral horizontal and vertical entries at finite places force integral indices. Only odd m are selected and |mt+n|≥1/2. The bounded support and vertical gate leave uniformly finitely many candidates near this frame, hence an open missed set of positive Haar measure. The barrier concerns scores, not the full multiplier lists or gate inequalities. The unrestricted zero-miss mass bound remains open.
