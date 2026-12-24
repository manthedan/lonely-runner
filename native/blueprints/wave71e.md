# Wave 71E — Numerator loads and routing holes to top orders

Step 1 [definitions]. Write [x]={1,…,⌊x⌋}, k=n−1, V a k-set of positive integers, L(V)=max_t min_v ||vt|| with distance to integers.
Strict failure means L(V)<1/n. Write p_n(U) for the uniform probability all speeds in U clear strictly above 1/n. For integer steps u,g≥1 reduce u/g=A/D and put H(u,g)=max(A,D). Heights are submultiplicative. Fix K≥1 and 0<γ<1.

## THM_W71E_LOAD_ROWS

Step 2 [1]. Take distinct integer steps u in a shell X≤H(u,g)<2X, X≥2, and assign masks M_u⊆[2n] of total size ≤n. For m∈M_u write d=gcd(m,D), r=m/d, v=um, v/g=a/b with a=Ar and b=D/d. Partition the labels arbitrarily into two parts.
In part I require Σ_A T_A²≤K X^(1−γ), counting distinct steps per A there. In part II after deleting ≤Kn X^(−γ) labels require max_a Σ_{labels with numerator a} min(1/b,n/a) ≤ K X^(−γ). This sum is the load at a, counting multiplicities.
For fixed real z,s with s>0 let F(y) average the total hit count ||vt||≤1/n at t=(i+y+x/n²)/g over independent uniform i∈{0,…,g−1} and x∈[z−s,z+s]. Include deleted labels. With μ=2Σ|M_u|/n, uniformly for large n,
(log n)/n² Σ_{2n<p<3n prime} Σ_{1≤ℓ<p} |F(ℓ/p)−μ| ≪ X^(−γ/1000). Constants may depend on K,γ,z,s.

Step 3 [2]. Put δ=γ/20, τ_L(r)=#{e|r:e≤L}, τ(r) the full divisor count. Throughout o(1) in exponents refers to X→∞.
For fixed positive integer j the mean of τ_{X⁴}(r)^j over any initial segment is polylogarithmic in 2X. Expand over j divisors,
bound divisibility by the reciprocal lcm and extend the resulting sum to a product over primes ≤X⁴. Its local factor is 1+Σ_{h≥1}((h+1)^j−h^j)/p^h=1+O_j(1/p), so use Mertens. Also τ(t)≪_ε t^ε by prime powers.
Discard the specified deletions, r<n/X⁴ and τ_{X⁴}(r)>X^δ. These cost O(n X^(−γ)) labels by j>5/δ, at most 4X² possible reduced ratios and τ(D) choices of d. In I discard also r<n T_A/X^(1−γ/2), costing ≤n X^(−γ/2+o(1)) by the square condition.

Step 4 [3]. At each remaining a there are ≤X^(δ+o(1)) choices of A. Indeed each divides a and τ_{2X}(a)≤τ(A)τ_{2X}(r) using any remaining representation. At fixed A,r each step contributes ≤τ(D) labels and each costs ≤2n/(Xr)
since dr≤2n. Thus the remaining load in I is ≤X^(−γ/2+δ+o(1)) and the same bound holds for the combined load.

Step 5 [2–4]. Lifts give each label the profile b⁻¹ Σ_{j∈Z} Pr_x(|a(y+x/n²)−j|≤b/n) of mean 2/n. In addition to Step 3 retain only centers j/a with gcd(j,A),gcd(j,r)≤X^(2δ), giving F₀. The lost mean is O(X^(−δ+o(1))).
Indeed for either t=A,r the lost fraction is at most Σ_{e|t,e>X^(2δ)} 1/e. Even with τ(e) inserted this suffices: through X⁴ use Step 3's retained divisor bound. Above X⁴ only r matters, costing at most
O(X^(2+o(1)) Σ_{e>X⁴} τ(e)/e²) after averaging over r≤2n, steps and d with normalization 1/n.
At a center of reduced denominator h, a=h gcd(j,a)≤h X^(4δ). Each individual peak is ≪_s min(1/b,n/a). Hence total height at any one center is ≪ X^(−5δ+o(1)) by Step 4.

Step 6 [5]. Thus ∫(F₀−μ)²≪X^(−δ+o(1)), uniformly also with s replaced by any width parameter in [s/2,2s]. Indeed equal centers in the unfolded square cost at most total peak height there times the integrated first moment.
For unequal centers restore all labels and centers. Overlap at separation t is even decreasing in |t| by layer integration
of the two interval convolutions after removing the common shift. Differences including translates form the mesh 1/lcm(a,a')
with multiplicity gcd(a,a'). Omitting zero, right endpoint sums are bounded by density times integral, giving ≤μ² in total.

Step 7 [6]. Use ε=X^(−δ/5)/2. At any point within εs/n² of a sample, F₀ with widths (1±ε)s multiplied by 1±ε bounds the sample value above and below respectively by box nesting. Reduced samples of denominators 2n<q<3n have bounded
neighborhood overlap by spacing. Thus with normalization n⁻² their summed squared deviation is ≪ε²+X^(−δ+o(1))/ε.
For primes weighted by log n only the second term gains log n by prime counting. Discards cost ≪(log n)X^(−δ+o(1))/ε in prime L¹ by upper nesting. This proves Step 2 by Cauchy for X≥(log n)^(10/δ).

Step 8 [5–7]. Below this threshold let w=ℓ⁻¹ mod q for units. Define P(q,w) for all w by summing over retained labels
and nonzero k' with a≡k'w mod q, gcd(k',A),gcd(k',r)≤X^(2δ), with weight b⁻¹ Pr_x(|k'/(q/n)+(a/n)x|≤b).
At units P≤F₀(ℓ/q) since k'=aℓ−jq. Weights are ≪1/W with |k'|≪W, W=b+a/n. For e|a the nonzero terms with e|k'
cost ≪gcd(e,q)/e per label summed over units, counting multiples of lcm(e,gcd(a,q)) with ≤gcd(a,q) solutions each.
Averaging q gives O(τ(e)/e) by divisor expansion, also on log weighted primes as p>A,r for the divisors tested. Thus nonzero losses from F to P cost ≪X^(−δ+o(1)) by Steps 3,5 including e=1 for discarded labels.
Zero is absent on primes. For F₀ at composite rows zero uses only the single center ℓ/q, covered by Step 5's joint height.
Hence P has unweighted normalized squared deviation ≪X^(−2δ/5) on units by Step 7, bounding its negative deviation by that of F₀ plus min(μ,F₀−P), whose square costs at most μ(F₀−P).

Step 9 [8, THM_W69E_PRIME_ROWS proof Steps 9–10, THM_W70E_JOINT_ROWS proof Steps 7–8]. Use their prime approximation with saving 100. On every subinterval all exponential sums of (log q)1_{q prime}−W₀(q) are ≪n X^(−100),
and mean |W₀|^j is polylogarithmic in 2X for each fixed j. Explicitly W₀=Σ_{d≤Z} μ_M(d)c_d(q)/φ(d), Möbius μ_M,
Ramanujan sums c_d and Z=X^404. Bound |W₀| by ∏_{p≤Z}(1+1/(p−1)) times two to the number of such primes dividing q.
Expand powers over squarefree divisors and use Mertens. Take T=(log n)^C≥X^2000 log^20 n with C fixed sufficiently large.
Dirichlet gives reduced a'/d with d≤n/T and error ≤min(1/d²,2T/(nd)). For d>T Vaughan's bound ≪(n/√d+n^(4/5)+√(nd))log⁴ n suffices. Otherwise Siegel–Walfisz and partial summation give the exponential sum at the error
frequency over all integers times μ_M(d)/φ(d) to arbitrary log saving. This matches the resonance if d≤Z and costs O(n/√Z) otherwise.
Nonresonant frequencies of W₀ are separated by ≫1/(dZ) from the target, costing O(dZ²) by geometric summation.

Step 10 [8–9]. Weight w∈Z by ψ(w)=(1−|w|/(6n))₊, dominating half weight on [q] with bounded residue multiplicity. Here P≪X⁵ by choices of step, d, k', l in a=k'w+lq, respectively O(X²),O(X),O(X),O(X), determining m.
Hölder with integer j>200/δ on |W₀| and interpolation of Step 8 with this supremum bound the normalized ψ-weighted
unit square against |W₀| by O(X^(−δ/4)). To transfer the signed sum replace coprimality by Σ_{d'|q,w,d'≤X^36} μ_M(d').
Prime error costs O(X^10/n) at w≡0. For W₀ omitted terms cost ≪X^10 log^O(1)(2X) Σ_{d'>X^36} (d')^(−3/2) by Cauchy on q multiples and O(n/d') choices of w for d'≤3n. The absolute truncated weight likewise has polylogarithmic mean.

Step 11 [10]. Freeze q/n only in probabilities on O(X^32) cells of width ≤X^(−32). Since a/n≥X^(−4), each change
is O(X^(−27)), thus O(X^(−22)) for P, negligible even after squaring. Expand into O(X^10) products of bounded unary functions
U(k'w+lq)V(k''w+l'q) per cell, using w for constants. Each tuple fixes all label tests and weights as a function of a alone after freezing. Both w coefficients are nonzero. Work modulo a prime of order Xn
larger than four times all arguments and coefficients by Bertrand. Divisor tests are averages of additive twists.
At each combined w frequency the absolute products of normalized Fourier coefficients sum to O(1) by Cauchy and invertibility.
The sum of absolute unnormalized transforms of ψ over this grid with any twist is at most the modulus by Parseval on the two
interval factors of the triangle. The q sum costs O(n X^(−100)) by Step 9. Thus normalized error per product and divisor is O(X^(−99)), sufficient after all sums. Cauchy and Step 8's prime losses prove Step 2.

## THM_W71E_DENSE_GRIDS

Step 12 [1–2]. Merge real [2n] dilates containing integers by reduced numerator u, enlarging to u[2n]. Assign each covered speed to one such step. Fix integer J≥1, κ>0. At most J designated steps together carry ≥(1/2+κ)n assigned speeds.
There exist R₀,c>0 depending only on K,γ,J,κ such that the following suffices at each designated anchor g: ≤J steps including itself at H≤R₀ and Step 2's partition conditions for the assigned labels at H>R₀ in each dyadic shell.
Under strict failure Ω(n/log n) speeds are outside the original family. If ≤cn are outside, even those require Ω(n/log n) further arbitrary dilates.

Step 13 [12, THM_ADELIC_ATLAS, THM_W32A_FIRST, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Otherwise diagonalize with R₀→∞ and
o(n) exceptions E covered by o(n/log n) further grids, using singletons if needed. The cardinality atlas remainder meets each fixed length factor grid in o(n) uniformly, hence raw chart mass exceeds half. The first moment theorem gives a chart with
almost covering tight list, thus >.51n speeds by polynomial majority. It overlaps some designated grid in positive limiting proportion.
A fixed aperture captures all but arbitrarily small proportional loss and lies on a linear grid at bounded height from the chart step.
Two fixed length factor grids intersect in O(n/H) speeds by cancellation. Hence this designated anchor has bounded height to the chart.

Step 14 [13]. Extract among its ≤J near steps fixed ratios to the anchor, all other near steps escaping in height. The fixed steps carry gU with g their gcd, U⊆[Cn] for fixed C. They omit o(n) chart speeds. Indeed in each fixed aperture
escaping near steps cost o(n), part I and deletions cost O_aperture(n Σ_{dyadic X>R₀/2} X^(−γ)) by intersections and Step 2.
Remaining part II cannot meet it eventually since b is bounded and a=O_aperture(n) relative to the anchor. Exhaust the aperture.
Thus p_n(U)→0 by union bound and |U|>.505n eventually. Changing anchor to g multiplies ratios by a fixed rational h/j. Heights change by bounded factors and each new numerator comes from boundedly many old ones since cancellation divides hj.
Thus sums of squared step counts grow by bounded factors by Cauchy and loads likewise since each a,b changes by bounded factors.
Split each old shell across boundedly many comparable new shells. Step 2 summed geometrically and applied separately to escaping near steps gives o(1) normalized prime L¹ error from the remaining assigned mean <.99.

Step 15 [14, THM_W68E_THICK_ESCAPE]. For its d∈(0,1/100) at C and each prime 2n<p<(2+d²/2)n no U label is divisible by p
since each is a bounded integer times a label ≤2n. At ≥dn units some sign clears U throughout ℓ/p±[d,2d]/(np),
containing the respective Step 2 box with z=±7d/10,s=d/20. For E delete primes dividing a<n² in reduced v/g=a/b.
On one further grid a=A m/gcd(m,D), m≤2n, so deletion requires p|A<n², at most once per grid. Positive normalized mass survives by prime counting. Each E speed costs O_d(1) per prime summed over units by Step 8 with e=1
for arbitrary a,b. Zero requires p|a and costs O_d(p n/a)=O_d(1). Thus E costs o(1), contradicting a hit on every lift by Step 14 for both signs.

Step 16 [2,12]. Distinct A allow X^(1−γ) steps by I. For II take X≤A,D<2X coprime with ⌊X^(1−γ)⌋ choices of D per A,
g clearing denominators, label one, n=4X⌊X^(1−γ)⌋ for integer X large. Inclusion-exclusion gives Xφ(A)/A+O(τ(A)) choices, enough since A/φ(A)≤τ(A). Load ≤X^(−γ). Add the remaining speeds on g using indices ≥2. Conversely in
EX_W70E_SHARED_DENOMINATORS all steps share A=1 and a positive proportion of n labels have load bounded below even after o(n) deletions:
there are ≫n labels on ≤n/(100√X) numerators with b≤2√X, so groups smaller than ε√X cost ≤εn/100 labels. This is a concentration obstruction only.

## THM_W71E_TOP_ORDERS

Step 17 [1]. Assume max V≤20k, G∈{2,4,6,12}. Strip primes 2,3,5,7 leaving core c and call their products smooth.
Let r count holes q≤k with Gq absent, equivalently insertions outside G[k]. Allow o≤r/10 speeds outside G multiples.
Call Q free if no multiple of GQ occurs. Impose the following on holes q∤n except on ≤ηn cores.
For G≥4 require some free Q≤k divisible by q. For G=2 put u=max smooth integer ≤n/q.
If uq>10n/11 require some free smooth multiple Q of q (meaning Q/q smooth) in (10n/11,n).
Otherwise set i=1 for u=1 and i=largest even smooth integer ≤u for u>1. Put Q=iq, x=min(1−Q/n,(2−Q/n)/10).
Require dx≥1 whenever 2dQ∈V. For even q>n/2 in this latter case, if q is not free require some 2pq∈V with p∈P={11,13,17,19}.
For some absolute η>0 and all sufficiently large n these conditions give L(V)≥1/n, without any core budget.

Step 18 [17, THM_W67E_LINEAR_EDITS]. Otherwise take strict failure with o(n) exceptional cores, r/n→ρ≥2^(−60), o/n→β≤ρ/10.
Exceptional cores cost o(n) holes by truncating smooth factors since Σ_{s smooth}1/s=35/8. Ignore q|n, also o(n).
Prime divisibility marks on q/n converge jointly to length times independent probabilities 1/p by periodicity.
For Y(q)=q/φ(2q)=XZ write X=c/φ(c), Z=d/φ(d), d=gcd(q,105). The tail error for reciprocal Y is bounded in mean by Σ_{p>L}1/p²
after cutting at L, so the limiting law follows by truncation. Use closed upper bounds for mark thresholds and integrate the length coordinate, whose interval endpoints have zero mass.

Step 19 [18, verify.py]. E Z=301/240 and E X^j=∏_{p≥11 prime}(1+((p/(p−1))^j−1)/p) by monotone convergence.
For j=1,15 these are <207/200,11/5 respectively. Above 1000 majorize factors by ((p−1)²/(p(p−2)))^b with b=1,30 respectively
by the mean value theorem and telescope over all integers. In particular E Y<10/6.

Step 20 [17–19]. At free Q≤k test units a at a/(GQ). Only off-G speeds hit strictly. For f=gcd(v,GQ) nonzero residues
of absolute value <G divisible by f cost ≤2f⌊(G−1)/f⌋ units. Thus φ(GQ)≤2(G−1)o. For G≥4 use
φ(GQ)≥φ(G)q/Y(q), so q≤6oY(q), giving ρ≤6β E Y<ρ. For G=2 and Q>10n/11 as in Step 17,
q≤Q≤2oY(Q)≤(35/8)oX, forcing X>2. Discard these holes at limiting cost divided by n ≤(35/8)β E X^15/2^14<ρ/1000.

Step 21 [17–20]. Remaining q/n lie in (l,h]=(1/v,10/(11u)] for consecutive smooth u,v with 11u<10v.
There are 15 such pairs through 40 and none beyond by doubling the block [40,80]. In each 2i≥v, hence n/2<Q≤10n/11.
At (a+x/n)/(2Q) for units a mod 2Q a hit needs e≡−av' mod 2Q and |e−v'x/n|<2Q/n for speed v'.
Then −2<e<4 and zero is excluded by dx≥1. Even v'=2j requires e=2, j≥n by x≤1−Q/n, and gcd(j,Q)=1.
This fixes a mod Q, giving at most one unit for odd Q and two for even Q. An odd speed permits at most two odd residues,
costing ≤2+1_{3|Q} units since gcd≥3 allows only e=3 and gcd three.

Step 22 [21]. Let E count insertions 2j with j even, E/r→λ. Split holes into A odd with u=1, C even with u=1, B with u>1.
In A we have φ(2Q)≤r+(1+1_{3|Q})o. Otherwise Q even excludes all E, so φ(2Q)≤2(r−E)+1_{3|Q}o.

Step 23 [20–22]. In C free holes have q≤2oY(q), Y(q)>5/2. Since Y(q)=q/φ(2q) depends only on odd-prime divisibility marks, its limiting law is independent of parity and the length coordinate by Step 19. Even q contribute a factor 1/2, bounding the limiting density by (1/2)(2β) E[Y 1_{Y>5/2}] ≤ β(2/5)^14 E[Y^15] < .002ρ.
For each other C hole choose j=pq from Step 17, charging weight 1/(1+#{p'∈P:p'|q}). Each j pays at most one since all
other candidate primes divide q. Over all even q in (n/2,10n/11] the limiting lost weight divided by n is
D=(9/44) E[1−1/(1+#{p∈P:p|q})]=135483/5080790. Thus limsup |C|/r≤λ+.002+D/ρ.

Step 24 [19,21–23, verify.py]. Put t=1/ρ and choose b∈{0,.01,…,.99} with λ∈[b,b+.01].
For each gap and d=gcd(q,105), let a=(id/φ(2id))/i times 1+(1+1_{3|id})/10 in A or 2(1−b)+1_{3|id}/10 elsewhere.
Then Step 22 gives q/r≤aX asymptotically since Y(iq)=X id/φ(2id). For the limiting count divided by r average the following bound over d, with extra factor half in A,C:
E min((h−l)t,(aX−lt)₊) ≤ min((h−l)t,(a−lt)₊+7a/200) by Step 19. Sum these upper bounds by group.

Step 25 [24]. Add A+B to the smaller of C and b+.012+Dt. The result for all t≥0 peaks over the hundred cells at 692231/700000.
Indeed for 207l<200h each term changes slope at 207a/(200h) and a/l, otherwise only at 7a/(200(h−l)).
Sweep the breakpoints and each crossing with the C cap, after the final event use the constant sum without the cap.
Adding 1/1000 from Step 20 gives strictly less than one, impossible.

Step 26 [17]. Banning Gqm at holes for m=2,…,10 and additionally 12,14,15,16,18 above n/2 suffices since smooth lifts below n remain holes by iterating prime factors. Use the largest dyadic lift for G≥4.
Here x≥1/11 and top multiples have index ≤19 for G=2 or ≤9 for G≥4. Hence divisor-closed smooth indices work for any seed length.
For G=2 start with 2[k] and delete indices q and 4q for all n/5<q<11n/50. Insert 5q and 2c for distinct c coprime to 210 in (3n,4n),
available by periodicity. The selected top 4q are free since inserted indices lie below 8n/5 or are twice odd numbers.
Both 2q and 3q remain. At n=14 the same construction with q=3,c=43 gives L=2/17 by oracle.
Step 27 [open]. Arbitrary high loads and arbitrary edits without top tests remain open.
