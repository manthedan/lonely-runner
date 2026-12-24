# Wave 73E — Shared centers and fractional charges for edited grids

Step 1 [notation]. Let [x]={1,…,⌊x⌋}, k=n−1, V a k-set of positive integers and L=max_t min_{v∈V} ||vt|| with distance to integers.
Strict failure means L<1/n. Write p_n(U) for the uniform probability all u∈U clear strictly above 1/n.

## THM_W73E_CENTER_ENERGY

Step 2 [1]. At integer anchor g≥1 reduce v/g=a/b for each v in a block T⊆V. For nonempty T put D=gcd of all a and
W=n⁻¹Σ a/(Db), I=(2/n)Σ gcd(a,c)/max(ad,bc) over ordered pairs (a/b,c/d), diagonals included. Empty costs are zero.
For fixed z real and s>0 average the number of hits ||vt||≤1/n on T at t=(i+y+x/n²)/g over independent uniform
i∈{0,…,g−1}, x∈[z−s,z+s]. Call this F(y), μ=2|T|/n. At y=ℓ/p for 1≤ℓ<p and primes 2n<p<3n use weight (log n)/n².
The weighted L¹ error from μ is O_s(√I+W) after omitting at most one prime, or O_s(√(I log n)) without omissions.
Step 3 [2]. Before x averaging the summand is almost everywhere b⁻¹Σ_{j∈ℤ} 1_{|ay−j|≤b/n} by uniform lifting, of mean 2/n.
The integral squared deviation of their sum from μ is ≤I. Indeed for each pair unfold one period using one representative of each
first center and all translates of the second. Separations run over the mesh 1/lcm(a,c), each gcd(a,c) times by Bézout.
Overlap length of intervals of radii b/(na),d/(nc) is even decreasing on the positive axis. Thus excluding zero the sum is bounded
by density ac times the integral by right endpoint comparison. After dividing by bd this is 4/n². Zero gives exactly the pair cost in I.
Step 4 [3]. The unaveraged sum is H(Dy), where H replaces a by a/D. The absolute deviation of H has variation ≤2nW on the circle
by counting jumps and L¹ norm ≤√I. If p∤D, extend to all ℓ mod p and compare each translated grid average to the integral
with error ≤2nW/p by variation. If D≤n² omit its at most one prime divisor in range. If D>n², averaging x spans
length ≥2s in the H coordinate and costs O_s(√I) at every point. Prime counting gives the first bound.
For the second, Jensen bounds each squared deviation by the local average over length 2s/n² of the unsmoothed squared deviation.
These arcs have bounded overlap by reduced fraction spacing ≥1/(9n²). Use Step 3 and Cauchy with bounded total weight.

## THM_W73E_DISPERSED_GRIDS

Step 5 [1–4]. Merge positive real [2n] dilates meeting V by reduced step numerator u, enlarging to u[2n] and assigning each originally
covered speed once to a corresponding step. Fix K≥1, 0<γ<1, integer J≥1, κ>0. At most J designated steps together carry ≥(1/2+κ)n speeds.
There exist R₀,c>0 depending only on these parameters such that the following tests at every designated g₀ suffice for large n.
At most J steps have height H=max(u,g₀)/gcd(u,g₀)≤R₀. Split farther labels into the disjoint parts of Step 6 at this anchor.
Under strict failure Ω(n/log n) speeds lie outside the original family. If ≤cn are outside, they require Ω(n/log n) further [2n] dilates.
Step 6 [5]. Allow two global blocks, one with I+W≤c and one with I log n≤c. Also allow a block with Δ≤cn, R≤cn/log n
of THM_W72E_LIFT_UNIONS. Here Δ sums B times the union probability of divisibility by denominators in each dyadic [B,2B) per a,
and R sums over Step 2 primes the same union probability for all denominators with p|a and a<n², on uniform residues modulo their lcm.
Split the rest in each dyadic shell X≤H<2X as in THM_W71E_LOAD_ROWS. In I of that theorem require Σ_A T_A²≤K X^(1−γ)
counting distinct steps per numerator A of u/g₀. In II after deleting ≤Kn X^(−γ) labels require per a total min(1/b,n/a)≤K X^(−γ).
Step 7 [5–6, THM_W72E_PILED_GRIDS, THM_ADELIC_ATLAS, THM_W32A_FIRST, THM_POLYNOMIAL_HEIGHT_MAJORITY].
Use the piled grids proof with the following details. Negating Step 5 gives a diagonal sequence R₀→∞, c→0 with o(n) outsiders
on o(n/log n) further grids, using singletons if necessary. The cardinality atlas remainder meets each linear grid in o(n) uniformly,
so raw chart mass exceeds half. The first moment theorem gives an almost covering tight chart, of size >.51n by polynomial majority.
It overlaps a designated grid in positive limiting proportion after extraction. A fixed aperture loses arbitrarily little proportion
and lies in a linear grid at bounded height to its chart step. Two linear grids meet in O(n/H) by cancellation.
Hence that designated g₀ is at bounded height to the chart, so each fixed aperture uses bounded b and a=O(n) there.
Step 8 [7]. Of the ≤J near steps extract fixed ratios to g₀ and let the rest escape in height. The fixed ones give gU with g
their gcd and U⊆[Cn] for fixed C. In any fixed aperture escaping near steps cost o(n), shell part I and deletions cost
O_aperture(n Σ_{dyadic X>R₀/2} X^(−γ)) by intersections and Step 6. Remaining II cannot meet it eventually. The Δ block costs
o(n) there since every occupied bin costs ≥1/2. For both new blocks use I≥(2/n)Σ1/b. Exhausting apertures gives o(n) chart omissions.
Thus p_n(U)→0 by union bound and |U|>.505n eventually.
Step 9 [6–8, THM_W71E_LOAD_ROWS, THM_W72E_LIFT_UNIONS]. At g ratios multiply by fixed integer h=g₀/g. New a,b are ha/f,b/f
with f=gcd(h,b), so D cannot decrease, W grows by at most h and I by at most h² since pair gcd grows by at most h.
The other tests transfer up to bounded factors as in the piled grids proof. Indeed splitting by f gives comparable bins and shells,
boundedly many old numerators per new one, comparable loads and the square bound by Cauchy. Divisor probabilities increase by at most f
on each piece by conditioning on divisibility by f, and new resonances imply old ones. Thus the Δ block has weighted hit probability o(1)
by the lift unions bound O_{z,s}(Δ+p R_p) summed over ℓ per prime, where R_p is the p summand in R.
Step 10 [2–9, THM_W68E_THICK_ESCAPE]. The shell pieces including deletions and each escaping near step have summed weighted L¹ error
o(1) by geometric summation of O(X^(−γ/1000)) from load rows. Add Step 2's errors outside one prime. Combined mean is <.99.
For thick escape d∈(0,1/100) at C use primes 2n<p<(2+d²/2)n. None divides a U label, a bounded integer times a label ≤2n.
At ≥dn units a sign clears U throughout ℓ/p±[d,2d]/(np), containing Step 2's respective box with z=±7d/10,s=d/20.
Delete also primes dividing outsider numerators a<n² at g. Each further grid costs at most one since a=A m/gcd(m,B) for
step ratio A/B and m≤2n, forcing p|A<n². Positive normalized mass survives by prime counting. Outsiders cost o(1)
by lift unions since Δ≤their count and remaining R_p vanish. Applying both signs contradicts a hit on every lift.
Step 11 [2–6]. Let M=2^m→∞, n=M^10. Use first mM² primes a in (M³,2M³), all primes b in (M⁶,M⁸), and all pairs.
Take g=lcm of D_b=b⌈n/b⌉, step g/D_b with label a⌈n/b⌉≤2n. These steps are distinct since two such b have product >2n.
Complete to k speeds on g using initial indices. By prime counting the block fraction tends to 1/(8 log 2), and by Mertens
each load tends to log(4/3) in this single height shell [n,2n). W=o(1). For fixed a,b, summing 1/max(b,d) over prime d
costs O(1/m) for d≤b and O(1) overall. Summed over b the same-numerator cost is O(#{b}/m) by symmetry.
Other numerators add O(mM²/M³) per label by coprimality. Hence I=o(1).
Step 12 [11]. Every sublist has Δ≥size/4 eventually by Bonferroni since reciprocal sums per prime bin tend uniformly to zero.
No other listed step carries a block speed since b would have to divide its reduced denominator.
The old partition cannot absorb the block for small c. Part I uses O(n^((1−γ)/2)) steps since A=1,
hence o(n) labels. Part II uses O(mM² M⁸ n^(−γ)) labels beyond deletions. This separates the tests. At t=(1+1/n)/g the anchor indices attain distance at least 1/n by residues and block phases are in (1/n,1/2).

## THM_W73E_PACKED_EDITS

Step 13 [1]. Assume max V≤20k, G∈{2,4,6,12}. The r holes q≤k with Gq absent count insertions outside G[k]. Let o count off-G
speeds, o≤r/5. Strip 2,3,5,7 leaving core c(q), call products of these primes smooth and put X(q)=c(q)/φ(c(q)).
Test holes q∤n except on ≤ηn cores. For some absolute η>0 and all large n Steps 14–16 imply L≥1/n.
A free Q≤k has no multiple of GQ in V. Maxima over empty lists are zero.
Step 14 [13]. For G≥4 put C₄(q)=6, C₆(q)=8+2·1_{5|q}, C₁₂(q)=max(16,18·1_{3|q},20·1_{5|q},22·1_{11|q}).
Require φ(Gq)/C_G(q)≤max(o,max_free (φ(GQ)/C_G(Q))). For o≤3r/20 one may instead use constant C_G=2(G−1).
G=4 permits o≤r/4. A free multiple of q suffices by totient growth, since a proper multiple of Gq increases φ at least twofold.
Step 15 [13]. For G=2 let E count insertions 2j with even j. An admissible n/2<Q<n has dx≥1 whenever 2dQ∈V,
where x=min(1−Q/n,(2−Q/n)/10). Let S per parity maximize φ(2Q)−o·1_{3|Q} over admissible Q of that parity.
Let U maximize φ(2Q) over admissible odd Q with dx≥2 whenever odd dQ∈V. Take largest smooth u≤n/q at each test.
If uq>10n/11 require max(2o,max_free φ(2Q))≥32n/(77 X(q)). Otherwise take i=1 for u=1 or largest even smooth i≤u for u>1.
For even iq require φ(2iq)−o·1_{3|iq}≤max(S_even,2(r−E)). For odd iq=q use Step 16.
Step 16 [15]. Choose one route globally. First, require φ(2q)≤max(U,r) on odd iq, with no nonfree count test.
Alternatively require φ(2q)−o·1_{3|q}≤max(S_odd,r+o) there, and at most E+n/50 nonfree tested even holes in (n/2,10n/11].
If o≤r/6 this latter cap may be E+3n/100. Simply using 20% in the old Wave 72E envelope fails at r/n=5/8,E/n=7/40:
even before high and free allowances the count bound divided by n exceeds 5/8 by 749422/309684375 (verify.py).

Step 17 [13–16, THM_W67E_LINEAR_EDITS]. Otherwise extract strict failure with o(n) exceptional cores, r/n→ρ≥2^(−60), E/n→e
when applicable. Ignore exceptional holes by truncating smooth parts since Σ_{s smooth}1/s=35/8. Divisors of n cost o(n).
In ordinary counts q/n and divisibility marks converge to independent length and prime marks of probability 1/p by periodicity.
For Y=q/φ(2q) or products omitting more primes, truncating reciprocal products beyond P costs ≤Σ_{p>P}1/p² in mean.
Thus the laws follow by truncation, using closed upper bounds and interval endpoints null by independence of length.
Write X_m for the product of p/(p−1) over marked primes ≥m. Then X=X_11 in law and Y=X_3.
Step 18 [17, verify.py]. E X_m^j=∏_{p≥m}(1+((p/(p−1))^j−1)/p) over primes by monotone convergence.
E X<207/200, E X^15<11/5, E X^20<17/5, E X_29<1009/1000, E(Y/X)=301/240. Beyond 10000 bound each factor by
((p−1)²/(p(p−2)))^b with b=1 for j=1 or 2j otherwise by the mean value theorem and telescope over all integers.
Step 19 [14–18]. At free Q test units a at a/(GQ). Only off-G speeds hit strictly. For f=gcd(v,GQ) one needs a nonzero
residue of magnitude <G divisible by f with gcd against G equal to gcd(f,G). Each costs ≤f units. Enumerating f<G and using
f/gcd(f,G)|Q gives ≤C_G(Q) units or ≤2 for G=2. Thus each free score is ≤o after division by its price.
For G≥4 write Y_G omitting primes of G from q/φ(q). Then ρ≤(limsup o/n) E[C_G Y_G]/φ(G)<ρ.
Indeed E Y_G is E Y for 4 and (6/7) E Y otherwise. For variable prices average C_G times the 5,11 factors over marks 3,5,11
to get 9879/1100 for 6 and 5693/300 for 12. Multiply by (43/42)(207/200)(110/111) for an upper bound including remaining factors.
Step 20 [15–19]. For G=2 high holes uq>10n/11 need X≥80/(77ρ) in the limit. Other q/n lie in gaps (l,h]=(1/v,10/(11u)]
for consecutive smooth u,v with 11u<10v. Enumeration through 80 gives fifteen gaps with 2i≥v and total length J=1825/2772,
none beyond 40 by doubling [40,80]. Hence ρ≤J+(1−J) Pr(X≥80/(77ρ)). Markov on X−1 starting at 1 gives .97,.84,.72
successively, then on X^20 gives 2/3. High holes thus cost at most H=(3ρ/2)^20/5000 in limiting density.
Step 21 [15–16]. At admissible Q test (a+x/n)/(2Q) for units mod 2Q. A strict hit needs e'≡−av mod 2Q with
|e'−vx/n|<2Q/n, hence −2<e'<4 and zero excluded. Even v=2j needs e'=2, hence j≥n by x≤1−Q/n and gcd(j,Q)=1.
This fixes a mod Q, costing one unit at odd Q and two at even Q. Odd v allows ≤2 odd residues since the interval has length <4.
For odd v a nontrivial gcd only allows e'=3 with gcd three. Thus S_odd≤r+o and S_even≤2(r−E) since even j are excluded at even Q.
For U use even a=2b with b a unit mod odd Q. Zero is again excluded by the extra test, and only e'=2 remains,
fixing b uniquely if possible. Retained even speeds still cannot hit. Thus U≤r.

Step 22 [17–21]. Split gap holes into A odd and C even at u=1, B at u>1. Free C have q≤2oY, so their limiting density
is ≤E[(4ρY/5−1)₊]/4≤F=(3ρ/2)^15/400 by parity and (x−1)₊≤x^15(14/15)^14/15 with Step 18.
For the first route we now prove |C|/n≤e+9/44−.1065+F+o(1) without any assumption on the multiples.
Step 23 [22]. For all potential C write q=2cs stripping primes ≤19 from q/2 to leave c. Put z=5n/c, keep s≤1000,
11s≤z<20s. Nonfree holes use insertions j=dq<10n with 2≤d≤19. Such j determines c uniquely since d is 19-smooth.
Give s weight in {0,1/2,1}, total ≤1 per product ds<z. Thus the weight on nonfree C is ≤E. Missing weight relative to
unit weights on all even indices of this interval costs at most (9/44−.1065+o(1))n by Step 24.
Step 24 [23, verify.py]. Cut z at ds for 11≤d≤20 for each retained smooth s. On each open cell (a,b) connect active s sharing
a product <b with multipliers ≥2. Greedily take minimum current degree (largest s on ties), delete closed neighborhood, repeat.
Give picks weight one. Twice visit picks in order, tentatively releasing a half unit if positive. Add half to each feasible neighbor
in increasing original degree then increasing s, rolling back unless at least two gain. Directly check all product constraints.
The weighted density sums cell weight times 5(1/a−1/b)∏_{p≤19 prime}(1−1/p) by periodicity on c, endpoints negligible.
There are 1476 endpoints and the floor of one million times the density is 106747.

Step 25 [17–24]. Use (α,D)=(0,9/44−.1065),(1/5,.02),(1/6,.03) respectively for the three routes of Step 16.
In each gap condition on d=gcd(q,3·5·7·11·13·17·19·23). Put w=dT/φ(2id) with T=ρ(1+α(1+1_{3|id})) in A
or T=2(ρ−e)+ρ·1_{3|id}/5 elsewhere. Then q/n≤w X_29 asymptotically by Step 21.
Bound group densities A',B',C' by averaging min(h−l,(w−l)₊+.009w) over d and summing gaps with half weight for A,C.
Indeed E min(h−l,(w X_29−l)₊) is bounded this way since X_29≥1.
Truncation at interval length and E(X_29−1)≤.009 give this bound. Thus ρ≤H+A'+B'+min(C',e+D+F).
Step 26 [25, verify.py]. Each contribution as a function of w changes slope at l and h/1.009 if 1.009l<h, otherwise only at (h−l)/.009.
For ρ≤1/20 ignore the cap and take e=0. All w≤l there, so after division by ρ the bound peaks
at 1/20 and is <1. Bisect [1/20,2/3]×[0,2/3] on its longer side (ρ on ties), skipping boxes entirely above e=ρ.
Evaluate the right side with upper ρ, lower e in B',C' and upper e in the cap. Every retained box closes strictly below
its lower ρ, in 278,332,338 terminal boxes respectively. This contradicts Step 25.
Step 27 [15–16]. For large primes p set n=⌊221p/100⌋, Q=2p. In 2[k] delete Q and pairs of indices (2s,3s) for even
n/4<s<3n/10, (3t,4t) for even n/5<t<9n/40 with 3∤t. These are disjoint by ranges and divisibility by three.
Insert one index 6s or 12t per pair, the first ⌊r/5⌋ odd speeds and fill with successive odd indices ≥n.
Q is free with φ(2Q)=2p−2>.90n dominating all other scores. The pair count E is asymptotic to n/30 and 2E nonfree
holes violate the old cap. At n=38,p=17 the recipe gives r=5,E=2,o=1 and oracle L=3/83 at 27/83.

Step 28 [open]. Unrestricted dispersed loads and edits without score hypotheses remain open.
