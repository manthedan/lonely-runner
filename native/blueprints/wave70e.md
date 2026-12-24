# Wave 70E — Joint prime rows and parity of replacement indices

Step 1 [definitions]. Write [x]={1,…,⌊x⌋}, k=n−1, V a k-set of positive integers, L(V)=max_t min_v ||vt|| with distance to integers.
Strict failure means L(V)<1/n. Let p_n(U) be the uniform circle probability all labels in U clear strictly above 1/n.
For positive integer steps put H(u,g)=max(u,g)/gcd(u,g), the larger component of the reduced ratio. This height is submultiplicative on ratios.

## THM_W70E_JOINT_ROWS

Step 2 [1]. Fix K≥1, 0<γ<1/2, z real, s>0. For X≥2 use ≤K X^(1/2−γ) distinct steps u at X≤H(u,g)<2X, masks M_u⊆[2n] of total size ≤n.
Sum their hit counts ||um t||≤1/n, averaging over t=(i+y+x/n²)/g with i uniform in {0,…,g−1} and x uniform on [z−s,z+s] independently.
Call this F(y), of circle mean μ=2Σ|M_u|/n. Uniformly for large n,
(log n)/n² Σ_{2n<p<3n prime} Σ_{1≤ℓ<p} |F(ℓ/p)−μ| ≪ X^(−γ/20). Constants may depend on the fixed parameters.

Step 3 [2]. Reduce u/g=A/D, set d=gcd(m,D), r=m/d, a=Ar, b=D/d. The lifts give b equally weighted residues, hence the contribution
b⁻¹ Σ_{j∈Z} Pr_x(|a(y+x/n²)−j|≤b/n). Put B=√X. Keep a center j/a only when the reduced denominator h of Aj/a is ≥n/B, obtaining F₀.
At fixed d the proportion lost for r is at most Σ_{eh=r,h<n/B} 1/e since e|j. Use
Σ_{h<n/B} Σ_{e≤2n/h} τ(e)/e ≪ (n/B) log²(2B), by expanding divisor count τ and integrating the decreasing squared logarithm.
Thus lost mean is ≤X^(−γ+o(1)), summing over d|D and steps, as τ(D)≪_ε D^ε by prime powers. Here and below o(1) in exponents refers to X→∞.

Step 4 [3]. At one surviving center, h is fixed per step and r=eh. The profile height is ≪ min(1/b,n/a)≤2n/(Xr) up to fixed factors since dr≤2n.
Summing over e≤2n/h and d|D costs ≪ τ(D)B log(2B)/X per step. Joint height there is ≤X^(−γ+o(1)).
In ∫F₀² exact coincidences after unfolding cost this height times μ. For all other separations restore all centers. Each pair of profiles has overlap
even decreasing in absolute separation by layer integration after the common translation. Differences form the mesh 1/lcm(a,a') with multiplicity gcd(a,a')
including all integer translates. Omitting zero, right endpoint sums cost at most mesh density times the overlap integral, giving the product of means.
Thus ∫(F₀−μ)²≤X^(−γ+o(1)) by Step 3, also with box width parameter in [s/2,2s].

Step 5 [4]. Set ε=X^(−γ/5)/2. At each reduced sample of denominator in (2n,3n), F₀ lies between (1±ε) times its versions with s replaced by (1±ε)s
at any point within εs/n² by box nesting. These neighborhoods have bounded overlap by fraction spacing. Summing with normalization n⁻²,
the squared deviation costs ≪ ε²+X^(−γ+o(1))/ε over all such samples. For primes with extra log n weight the bound is
≪ ε²+(log n)X^(−γ+o(1))/ε by the prime number theorem. Discarded terms cost ≪(log n)X^(−γ+o(1))/ε in prime L¹ by upper nesting.
This proves Step 2 by Cauchy for X≥(log n)^(10/γ). Below this threshold we transfer the joint square.

Step 6 [3–5]. In Steps 6–8 assume 2≤X<(log n)^(10/γ) and n sufficiently large depending on γ. For 2n<q<3n and unit l mod q let w=l⁻¹ mod q, j=(al−k')/q. Define P(q,w) for any integer w by summing over all labels and
k'≠0 with a≡k'w mod q and r/gcd(k',r)≥n/B, using weights b⁻¹ Pr_x(|k'/(q/n)+(a/n)x|≤b). On units P≤F₀(l/q) since gcd(j,r)|k'.
Weights are ≪1/W and supported on |k'|≪W with W=b+a/n. For k'≠0 the sum per label and q over l with e|k', e|r costs ≪gcd(e,q)/e:
f=gcd(a,q) must divide k', allowing ≤f solutions, so count multiples of lcm(e,f). The mean of gcd(e,q) is O(τ(e)) by divisor expansion.
Step 3's sum therefore bounds all nonzero losses from F to P by X^(−γ+o(1)) with n⁻² normalization. This holds also on log weighted primes since p>r.
There k'=0 is impossible as p>A,r. For F₀ on all q zero costs ≪ τ(A)τ(D) B/X per step after normalization:
each surviving weight is ≪B/X. At fixed d and f' = gcd(A,q), there are ≤3n/f' denominators and ≤f' choices of r divisible by q/f'.
Thus F₀−P costs ≤X^(−γ+o(1)) in unweighted L¹ on units. By Step 5 the unweighted squared deviation of P is ≪ X^(−2γ/5),
using (μ−P)₊≤(μ−F₀)₊+min(μ,F₀−P) and μ≤2.

Step 7 [6, THM_W69E_PRIME_ROWS proof Steps 9–10]. Use the audited prime approximation there with parameter X and saving exponent 100.
On every subinterval the difference of (log q)1_{q prime} and a weight W₀ has every exponential sum ≪ n X^(−100), and mean |W₀|^j ≪ log^(O_j(1))(2X)
for each fixed positive integer j. The same proof applies up to the fixed log power 10/γ by increasing the auxiliary log exponent C there
as follows. Take Z=X^404, W₀(q)=Σ_{d≤Z} μ_M(d)c_d(q)/φ(d) with Ramanujan sums over reduced frequencies. Its modulus is at most
∏_{p≤Z}(1+1/(p−1)) times two to the number of primes ≤Z dividing q. Expand powers over squarefree divisors and use Mertens for the moment bound.
Set T=(log n)^C≥X^2000 log^20 n. Approximate frequency by reduced a'/d with d≤n/T and error ≤min(1/d²,2T/(nd)) by Dirichlet.
For d>T Vaughan's bound ≪(n/√d+n^(4/5)+√(nd))log⁴ n suffices. Otherwise Siegel–Walfisz and partial summation give the sum at the error
frequency over all integers times μ_M(d)/φ(d) to arbitrary log saving. This matches the resonance if d≤Z and costs O(n/√Z) otherwise.
All nonresonant W₀ frequencies are separated from the target by ≫1/(dZ), costing O(dZ²) by geometric summation.
Weight w∈Z by ψ(w)=(1−|w|/(6n))₊, dominating half weight on [q] with bounded residue multiplicity. On this support P≪X⁴:
choose step, d, k', i' in a=k'w+i'q, each with O(X) possibilities, determining m. Hölder with integer j>200/γ on |W₀| and interpolation
of Step 6 with the squared supremum O(X⁸) bound the ψ-weighted normalized square on units against |W₀| by O(X^(−γ/4)).

Step 8 [7]. Transfer the signed W₀ square to primes. Replace unit restriction by Σ_{d'|q,w,d'≤X^30} μ_M(d') with Möbius μ_M.
For primes the error costs O(X⁸/n) at w≡0. For W₀ the omitted d' cost ≪ X⁸ log^O(1)(2X) Σ_{d'>X^30} (d')^(−3/2)
by Cauchy over q multiples and O(n/d') choices of w for d'≤3n. The absolute truncated sum likewise has polylogarithmic weighted mean.
Freeze q/n in the probabilities only on O(X^24) cells of width ≤X^(−24). Each change costs O(X^(−22)) by a/n≥1/B on retained terms.
The change of P is O(X^(−18)), negligible even after squaring. Each frozen square has O(X⁸) products of bounded unary functions
U(k'w+i'q)V(k''w+i''q) supported on O(Xn) indices. Constants can use w. Both w coefficients are nonzero.
Use a prime modulus of order Xn larger than four times all arguments on the summation domain and all coefficients, by Bertrand.
Divisibility tests are averages of additive twists. Expand U,V in normalized Fourier coefficients. On a fixed combined w frequency
their absolute products sum to O(1) by Parseval and Cauchy since both coefficients are invertible. Summing absolute unnormalized transforms
of ψ over this frequency grid with any twist costs at most the modulus by Parseval on the two interval factors of the triangle.
The q sum costs O(n X^(−100)) by Step 7. Hence normalized error per product is O(X^(−99)), enough for cells, products and divisors.
Step 7, Cauchy and the prime L¹ loss in Step 6 give Step 2.

Step 9 [2, sharp power threshold for this estimate]. Take integer B→∞, n=B³, X=B², g=B lcm(B,…,2B−1), u_b=g/(Bb) for B≤b<2B.
Use labels Br with r≤R=⌊n/(100B)⌋ and gcd(r,b)=1. Speeds are distinct by reduced fractions r/b. There are ≫n pairs since noncoprime pairs
cost ≤Σ_{2≤d≤R}(B/d+1)R/d≤3BR/4+o(BR). With z=0,s=1 every hit requires ||rℓ/p||≤2B/n+R/n².
For each r this allows ≤2p(2B/n+R/n²) nonzero residues by permutation. Thus over half the units have F=0 for every prime eventually.
The normalized deviation stays positive by the prime number theorem. This obstructs uniform concentration at √X steps, without asserting strict failure.

## THM_W70E_CROWDED

Step 10 [1–2]. Fix K,γ as above, integer J≥1 and κ>0. Ignore real [2n] dilates with no integer speeds and merge by reduced numerator u,
enlarging to u[2n]. Assign each originally covered speed to one such step. Suppose the union of the assigned speeds on at most J designated steps has size at least (1/2+κ)n.
There exist R₀,c>0 depending only on these parameters such that the following suffices at each designated step u:
at most J steps including itself have H(u,v)≤R₀ and at most K R^(1/2−γ) have R₀<H(u,v)≤R for each R≥R₀.
Under strict failure Ω(n/log n) speeds are outside the original family. If ≤cn are outside, those alone require Ω(n/log n) further unrestricted dilates.
Step 11 [10, THM_ADELIC_ATLAS, THM_W32A_FIRST, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Otherwise diagonalize with R₀→∞, uncovered E of size o(n)
covered by o(n/log n) further grids, using singletons if necessary. The cardinality atlas remainder meets each fixed length factor grid in o(n) speeds uniformly,
so raw chart mass exceeds 1/2. The first moment theorem gives a chart whose tight list almost covers, thus has >.51n speeds by polynomial majority.
It overlaps some designated grid in positive limiting proportion after extraction. A fixed chart aperture contains all but arbitrarily small proportional loss
and lies on a grid of bounded length factor at bounded ratio height to the chart step. Grids of fixed length factors intersect in O(n/H) speeds by cancellation.
Hence that designated u is at bounded height from the chart. Among its ≤J near steps extract fixed ratios to u and others escaping to infinity in height.
Step 12 [11]. The fixed steps give assigned speeds gU with g their gcd, U⊆[Cn] for fixed C. They omit o(n) chart speeds:
for each fixed aperture escaping near steps cost o(n), and farther steps cost O_aperture(n R₀^(−1/2−γ)) by dyadic summation. Then exhaust the aperture.
Thus p_n(U)→0 by union bound and |U|>.505n eventually. Since g/u is fixed, the remaining steps at X≤H(g,v)<2X number O(X^(1/2−γ))
and their minimum height diverges. Step 2 summed dyadically gives joint prime L¹ error o(1) from their mean <.99.
Step 13 [12, THM_W68E_THICK_ESCAPE]. Take d∈(0,1/100) from thick escape at C. Primes 2n<p<(2+d²/2)n divide no label in U,
each a bounded integer times a label ≤2n. At ≥dn units some sign clears U on ℓ/p±[d,2d]/(np), containing the corresponding Step 2 box
with z=±7d/10,s=d/20. Delete p dividing a<n² for any reduced v/g=a/b from E. On one further grid a=A m/gcd(m,D) with m≤2n
and reduced step ratio A/D to g, so deletion requires p|A<n², at most once per grid. The surviving windows have positive normalized mass by prime counting.
Each E speed costs O_d(1) per prime summed over units by Step 6's nonzero count with e=1 for arbitrary a,b. Zero requires p|a and costs
O_d(p n/a)=O_d(1) since a≥n². Thus E costs o(1), contradicting the required hit on every lift, applying Step 12 for both signs.
Step 14 [10–13, THM_W56B_BANDS]. Alternatively fix D₀ and require ≤D₀ steps per [b,2b) for all b, with the neighborhood conditions at every step
(using any fixed near count J). The same conclusion holds without assuming a majority. Indeed strict failure forces >(1+η)k/2 speeds in some [b,Db]
for absolute D,η>0. Steps below b/(2n) cannot contribute. Those above Tb/n contribute ≤2D₀Dn/T by geometric summation. Take T large fixed,
then c small. The boundedly many intermediate steps give Step 10 with enlarged J and κ=η/4. Choose R₀ accordingly.
Step 14a [10]. For example include step 1 and ⌊n^(1/3)⌋ primes in (n,2n). With a majority on step 1 the hypotheses hold with J=K=1,
γ=1/6 eventually, whereas the sum of H^(−1/100) from step 1 to the primes diverges.

## THM_W70E_LOCAL_EDITS

Step 15 [1]. Assume max V≤20k, G∈{2,4,6,12}. Strip primes 2,3,5,7 leaving core c and call their products smooth. Write r for the number of holes
q≤k with Gq absent, equivalently insertions outside G[k], and o for the count outside G multiples. Require o≤r/100.
For each hole forbid Gqm in V for 2≤m≤10 and, if q>n/2, also m∈{12,14,15,16,18}. Allow exceptions on ≤ηn hole cores.
Only for G=2, require every Gct∈V with t smooth to have c≤6n and if c>3n then t=1, again except on ≤ηn cores.
For some absolute η>0 and all sufficiently large n, L(V)≥1/n. This includes divisor-closed G-index sets under per-core counts bounded by G[N], N≤6n,
since above 3n the budget is at most one and all forbidden multipliers are smooth.
Step 16 [15, THM_W67E_LINEAR_EDITS]. Otherwise take strict failure with o(n) exceptional cores, r/n→ρ≥2^(−60), o/n→β≤ρ/100.
Any o(n) cores cost o(n) holes since Σ_{s smooth}1/s=35/8 by geometric series, truncating first. Discard exceptional holes and q|n, at most o(n) in total.
Write δ(q)=φ(q)/q. Divisibility marks on q/n in bounded intervals converge jointly to length times independent prime divisibility with probabilities 1/p,
also conditioning on core integers (density 8/35). For δ use periodicity after truncation and mean tail loss ≤O(Σ_{p>P}1/p²).
Step 17 [16, verify.py]. Write X=1/δ(c), Y=q/φ(2q)=X Z, with Z from 3,5,7 independent of X. Under ordinary counting E Z=301/240.
Under either law E X=∏_{p≥11 prime}(1+1/(p(p−1)))<207/200 by monotone convergence, bounding the tail above 1000 by 1000/999
via factors (p−1)²/(p(p−2)) over all integers. Also E(1/δ(q))<2 unconditionally. All interval counts below have null boundaries by the length coordinate.
Step 18 [15–17]. At Q≤k with no multiple of GQ in V, test units a at a/(GQ). Only off-G speeds hit strictly. With f=gcd(v,GQ),
nonzero residues divisible by f of absolute value <G cost ≤2f⌊(G−1)/f⌋ units. Hence φ(GQ)≤2(G−1)o.
For G≥4 take Q the dyadic multiple of a surviving hole q just below n. It remains a hole by iterating the ban (same core), and Q>n/2.
Height allows only multipliers ≤9, impossible. Thus φ(G)φ(q)≤φ(GQ)≤2(G−1)o giving φ(q)≤6o. Hence ρ≤12β, impossible.
Step 19 [15–18]. Now G=2. For any surviving hole Q≤10n/11 test units mod 2Q at (a+1/(11n))/(2Q).
A hit requires e≡−av mod 2Q and |e−v/(11n)|<2Q/n. Zero is excluded by the ban. Even speeds need e=2, thus v=2j with j≥n,
gcd(j,Q)=1, costing ≤2 units. Odd speeds allow at most two odd residues, costing ≤3 units since for gcd≥3 only e=3 can occur.
For Q≤n/11 only e=1 can occur. Discard such holes q, with φ(2q)≤o. Also discard q>n/11 if some Q=iq≤k has no multiple of 2Q in V,
so φ(2q)≤2o. The latter requires Y>50/11 and X>2 since Z≤35/16. Jointly q≤oZ(3X−2), so the limiting cost divided by n is
≤β(301/240)(3 E X−2)≤3β/2 by X 1_{X>2}≤2(X−1).
Step 20 [19]. For remaining q=cs, s smooth, put u=⌊n/q⌋≤10. Every Q=iq, i≤u is a hole by the ban and has a multiple 2dQ in V.
Thus d≥11, Q≤10n/11 and u≤9 (10q>10n/11). For Q>n/2 we have d∈P={11,13,17,19} by height and the extra ban. Hence c≤6n/11,
and c≤3n/11 if su>1, by applying Step 15 at core dc for i=u (discard o(n) holes with dc exceptional for some d∈P).
Step 21 [20]. Let E count insertions 2j with j even, E/r→λ after extraction. To each even q>n/2 assign its insertion j=dq, charging
w(c)=1/(1+#{p∈P:p|c}). Total charge ≤E since for each possible d all other candidate primes divide c. Under the law tilted by X
the primes in P independently divide c with probabilities p/(p²−p+1), giving E_tilt w≥43/50 by enumeration.
Step 22 [19–21, verify.py]. Split q into A odd above n/2, B below n/2, C even above n/2. Set M=max φ(2si)/2 for i≤u,
using only even si in B,C (available via i=2 in B). Step 19 gives cM≤X(r+o/2) in A and cM≤X(r+o/2−E) otherwise.
For each group sum lengths of x=c/n in (1/(s(u+1)), min(10/(11su), b/11)] with Mx≤z, b=6 if su=1 and 3 otherwise.
For every z>0 these sums are ≤z times 1.42, 1.92, 1.69 respectively. Sweep s smooth through 500000 and u=1,…,9.
Each nonempty interval (l,h] adds (min(h,z/M)−l)₊, so the ratio peaks at a breakpoint Ml or Mh. For larger s use disjointness over u,
M≥8s/35 and add (35/8)Σ_{s>500000 smooth}1/s to each ratio. The exact sweep covers 178, 8559, 892 intervals respectively.
Step 23 [16–22]. Count holes with weight 1 except 1−a w(c) in C, a=63/100. Their total including discarded holes at unit weight is ≥r−aE.
Apply Steps 16–17 first for fixed smooth cutoff then exhaust as in Step 16, conditioning on the marks and using Step 22 with z=Xρ(1.005−λ) outside A
and z=1.005Xρ in A. Dividing by ρ gives 1≤aλ+3/200+(8/35)(207/200)[1.42·1.005+(1.92+1.69(1−43a/50))(1.005−λ)].
The affine right side peaks at 86905546653/87500000000<1 on [0,1] by endpoint checks. This proves Step 15.
Step 24 [15]. For G=2 replace indices q coprime to 210 in (3n/4,n) by 4c with c=q+210⌈n/420⌉. These distinct new cores exceed n and are below 2n
eventually, so N=2n suffices. They violate divisor closure on positive density while meeting both bans, height and Step 15. Unrestricted edits remain open.
