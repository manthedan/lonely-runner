# Wave 72E — Divisibility on lifts and extremal orders

Step 1 [notation]. Write [x]={1,…,⌊x⌋}, k=n−1, V a k-set of positive integer speeds, L=max_t min_{v∈V} ||vt|| with distance to integers.
Strict failure means L<1/n. Write p_n(U) for the circle probability that all u∈U clear strictly above 1/n.

## THM_W72E_LIFT_UNIONS

Step 2 [1]. For any list T⊆V reduce v/g=a/b at integer anchor g. Write D(S) for the probability a uniform residue modulo lcm(S)
is divisible by some b∈S, with D(∅)=0. For B=1,2,4,… put S(a,B)={b∈[B,2B) at numerator a in T}.
Define Δ=Σ_{a,B} B D(S(a,B)), R_p=D({b in T with p|a and a<n²}), R=Σ_{2n<p<3n prime} R_p.
For such a prime p and ℓ∈[p−1], take t=(i+ℓ/p+x/n²)/g, i uniform in {0,…,g−1} and x independently uniform on [z−s,z+s], s>0 fixed.
Then Σ_ℓ Pr(any T hit ||vt||≤1/n) ≪_{z,s} Δ+p R_p. For one a coprime to p and bins B≤n/4 the sum for that sublist
is also ≥Σ_{B≤n/4} B D(S(a,B)), even at each fixed x.

Step 3 [2]. A hit uses an integer j with b|ai+j and |a(ℓ/p+x/n²)−j|≤b/n. For a given j and bin the union over b costs at most D(S)
since lcm(S)|g and a is invertible there. With h=aℓ−pj, the nonzero h satisfy |h|≤C_{z,s} p(B/n+a/n²).
If p∤a each h determines ℓ and j. Otherwise h must be a multiple of p, with at most p choices. Thus the count is O_{z,s}(B+a/n)
and each x probability is ≤min(1,2Bn/(sa)), giving O_{z,s}(B)D(S) per bin.

Step 4 [2–3]. For h=0 we need p|a. At a≥n² this costs O_s(p Bn/a)D(S)=O_s(B)D(S) per bin summed over ℓ.
For all smaller a simultaneously b|ai+j is exactly b|pi+ℓ since j=aℓ/p and gcd(a,b)=1. This costs at most R_p per ℓ by invertibility of p.
For the lower bound take ||a(ℓ/p+x/n²)|| in [B/(2n),B/n). The two half-open arcs each contain ≥B points of the translated full p-grid.
Omitting ℓ=0 leaves ≥B. The nearest j works for every b in the bin, giving probability D(S), and different bins use disjoint arcs.

Step 5 [2]. Uniformly D([B,2B)∩ℤ)→0. Here is an elementary divisor argument. Put H=Σ_{p≤B^(1/4) prime}1/p→∞.
Among integers b in the bin, all but O(B/H) have ≥3H/4 distinct such factors by Chebyshev. Indeed the mean is H+O(B^(−3/4))
and variance O(H) by counting multiples and pair multiples with errors O(1/B) per probability.
Model a uniform residue by independent prime valuations with Pr(ν_p≥j)=p^(−j), exact for finite divisibility events by CRT.
The sum of valuations through B^(1/4) has mean H+O(1) and variance O(H) by geometric series. Its chance of reaching 3H/2 is O(1/H).
Conditioned on b dividing, these valuations have the same law plus those of b. For each typical b the conditional chance of staying below 3H/2
is O(1/H). Sum with weights 1/b and add the atypical weights. This proves the assertion, including a bound O(1/H).

Step 6 [2–5]. Consequently Δ=o(n) if occupied bins have Σ B=O(n) and minimum B→∞. R=o(n/log n) follows if per prime
the resonant denominators occupy boundedly many such scales, or if minimum B≫log n since R≤Σ D(S)≤Δ/min B
(each a<n² pays at most one prime). In particular EX_W70E_SHARED_DENOMINATORS with n=m³, a≤n/(100m), m≤b<2m, gcd(a,b)=1
has Δ=o(n), R=0 despite ≫n labels and persistent loads. Indeed noncoprime pairs cost at most Σ_{d=2}^{⌊n/(100m)⌋}(m/d+1)n/(100md),
at most three quarters of the rectangle plus o(n). Groups with <εm labels cost ≤εn/100, the rest have load ≥ε/2.
For m dyadic the same construction uses steps g/(mb) at height m² to 2m² with labels ma and g=m lcm(m,…,2m−1).

## THM_W72E_PILED_GRIDS

Step 7 [1–6]. Merge real [2n] dilates containing integer speeds by reduced step numerator u, enlarging to u[2n], assigning each originally
covered speed once. Fix K≥1, 0<γ<1, J≥1 integral, κ>0. At most J designated steps carry together ≥(1/2+κ)n speeds.
There exist R₀,c>0 depending only on these parameters such that the following suffices at each designated anchor g₀.
At most J steps have H=max(u,g₀)/gcd(u,g₀)≤R₀. Among farther assigned speeds allow any T with Δ≤cn, R≤cn/log n at g₀.
In each dyadic shell X≤H<2X partition the remaining far labels as in THM_W71E_LOAD_ROWS. In I require Σ_A T_A²≤K X^(1−γ)
with T_A counting distinct steps of reduced numerator A in u/g₀. In II after deleting ≤Kn X^(−γ) labels require
max_a Σ_{v/g₀=a/b} min(1/b,n/a)≤K X^(−γ). Under strict failure Ω(n/log n) speeds lie outside the original family.
If ≤cn are outside, they alone require Ω(n/log n) further arbitrary [2n] dilates. All conclusions hold for sufficiently large n.

Step 8 [7, THM_ADELIC_ATLAS, THM_W32A_FIRST, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Otherwise diagonalize with R₀→∞, c→0,
outside set E of size o(n) covered by o(n/log n) further grids, using singletons if needed. The cardinality atlas remainder meets each
fixed length factor grid in o(n) uniformly. Thus raw chart mass exceeds half. The first moment theorem supplies a chart with almost covering
tight list, hence >.51n speeds by polynomial majority. It overlaps a designated grid in positive limiting proportion after extraction.
A fixed aperture captures all but arbitrarily small proportional loss and lies on a linear grid at bounded height from the chart step.
Two fixed length factor grids intersect in O(n/H) by cancellation. Thus this designated anchor g₀ has bounded height from the chart.

Step 9 [8]. Extract fixed ratios to g₀ among its ≤J near steps, all other near steps escaping in height. The fixed steps give gU
with g their step gcd, U⊆[Cn] for fixed C. They omit o(n) chart speeds. In each fixed aperture escaping near steps cost o(n).
Part I and deletions cost O_aperture(n Σ_{dyadic X>R₀/2} X^(−γ)) by intersection and Step 7. Remaining II cannot meet it eventually
since b is bounded and a=O_aperture(n). In T each occupied (a,B) costs ≥1/2 in Δ, so bounded b contribute o(n) distinct speeds.
Exhaust the aperture. Thus p_n(U)→0 by union bound and |U|>.505n eventually.

Step 10 [9, THM_W71E_LOAD_ROWS]. Changing anchor to g multiplies ratios by fixed integer h=g₀/g. Split by d=gcd(h,b),
sending (a,b) to (ha/d,b/d). Dividing denominators by d multiplies D by at most d by conditioning a uniform multiple on divisibility by d.
Each bin splits across boundedly many comparable bins. New resonances imply old ones for p>h since ha/d≥a. Thus Δ=o(n), R=o(n/log n)
persist by subadditivity. Likewise heights and loads change by bounded factors and each new numerator has boundedly many old possibilities.
The square condition transfers by Cauchy, splitting old shells across boundedly many comparable shells. Apply the audited load theorem to
each light piece including deletions and separately to each escaping near step. Its O(X^(−γ/1000)) errors sum geometrically to o(1).
Thus for fixed z,s the expected hit count of these labels has L¹ error o(1) from twice their number divided by n, which is <.99,
over (p,ℓ) with weight (log n)/n². The union probability of T costs o(1) in this measure by Steps 2–4 and prime counting.

Step 11 [10, THM_W68E_THICK_ESCAPE]. Take d∈(0,1/100) from thick escape at C. For primes 2n<p<(2+d²/2)n no U label is divisible by p
since each is a bounded integer times a label ≤2n. At ≥dn units some sign clears U on ℓ/p±[d,2d]/(np), containing the corresponding
box of Step 2 with z=±7d/10,s=d/20. Delete primes dividing a<n² from E at g. Each further grid costs at most one prime since a=A m/gcd(m,D)
for reduced step ratio A/D, m≤2n, so p|A<n². Positive normalized mass survives by the prime number theorem.
On surviving primes E costs o(1) by Step 2 since Δ≤|E| and R_p=0 there. Applying Step 10 for both signs contradicts a hit on every lift.
Dropping just the R test, either the conclusions hold or some designated anchor has R>cn/log n. Then Ω(n/log n) primes
have R_p bounded below by a fixed positive constant by prime counting and R_p≤1. They require Ω(n/log n) original grids carrying
these resonances by the same one-prime argument. If minimum B→∞ each such prime requires unboundedly many dyadic bins by Step 5.

## THM_W72E_EXTREMAL_ORDERS

Step 12 [1]. Assume max V≤20k, G∈{2,4,6,12}. Holes are q≤k with Gq absent. Their number r equals the number of insertions outside G[k].
Let o count speeds outside G multiples, o≤3r/20. A free Q≤k has no multiple of GQ in V. Put F=max φ(GQ) over free Q, default zero.
Strip primes 2,3,5,7 to get core c(q), call their products smooth and put X(q)=c(q)/φ(c(q)). For some absolute η>0 and all large n
the following tests imply L≥1/n. Test holes q∤n except on ≤ηn cores. For G≥4 just require φ(Gq)≤F.

Step 13 [12]. For G=2 count insertions 2j with even j by E. Call n/2<Q<n admissible when every 2dQ∈V satisfies
d min(1−Q/n,(2−Q/n)/10)≥1. For each parity take the maximum S of φ(2Q)−o·1_{3|Q} over admissible Q of this parity, default zero.
For each tested hole take largest smooth u≤n/q. If uq>10n/11 require F≥32n/(77 X(q)). Otherwise use i=1 for u=1,
largest even smooth i≤u for u>1, and require φ(2iq)−o·1_{3|iq}≤S of parity iq. Among tested even q>n/2 with q≤10n/11
require at most E+3n/100 nonfree ones. No matching to insertions is required. Only three orders are needed to witness the score inequalities.

Step 14 [12–13, THM_W67E_LINEAR_EDITS]. Otherwise take strict failure with o(n) exceptional cores, r/n→ρ≥2^(−60), o/n→β≤3ρ/20.
Exceptional cores cost o(n) holes by truncating smooth factors since Σ_{s smooth}1/s=35/8. Ignore q|n, also o(n).
Under ordinary counting q/n converges jointly with prime divisibility to uniform length and independent marks of probabilities 1/p
by periodicity. Write Y=q/φ(2q)=XZ with Z=d/φ(d), d=gcd(q,105). Truncating reciprocal Euler factors beyond P costs ≤Σ_{p>P}1/p²
in mean, giving the limiting law by truncation. Use closed upper bounds on marks, with interval endpoints null by independent length.

Step 15 [14, verify.py]. Write X_m for the random product of p/(p−1) over marked primes p≥m, so X=X_11 in law.
By monotone convergence E X_m^j=∏_{p≥m prime}(1+((p/(p−1))^j−1)/p). We use E X<207/200, E X^15<11/5, E X_17<1019/1000,
E Z=301/240. Above 1000 bound factors by ((p−1)²/(p(p−2)))^b with b=1 for j=1 and b=30 for j=15
by the mean value theorem, then telescope over all integers.

Step 16 [12–15]. At free Q test units modulo GQ at a/(GQ). Only off-G speeds hit strictly. For f=gcd(v,GQ) nonzero residues
of absolute value <G divisible by f cost ≤2f⌊(G−1)/f⌋ units, so F≤2(G−1)o. For G≥4 use φ(Gq)=φ(G)q/Y_G(q)
where Y_G omits primes dividing G from q/φ(q). Thus ρ≤2(G−1)β E Y_G/φ(G)<ρ since E Y_G=E Y for G=4 and (6/7)E Y otherwise.

Step 17 [13–16]. Now G=2. High holes uq>10n/11 require X≥320/(231ρ) in the limit. The rest have q/n in (l,h]=(1/v,10/(11u)]
for consecutive smooth u,v with 11u<10v. There are fifteen such gaps through 40 and none beyond by doubling [40,80].
Their total length is 1825/2772, and 2i≥v throughout. Thus ρ≤1825/2772+(11/5)(231ρ/320)^15 by Markov.
Starting at ρ≤1 gives successively ρ≤17/25 and ρ≤2/3. Hence β≤1/10 and high holes cost <ρ/1000 in limiting density.

Step 18 [13,17]. At an admissible Q take units a mod 2Q at (a+x/n)/(2Q), x=min(1−Q/n,(2−Q/n)/10).
A hit needs e≡−av mod 2Q and |e−vx/n|<2Q/n, so −2<e<4 and zero is excluded. Even v=2j needs e=2, hence j≥n
by x≤1−Q/n and gcd(j,Q)=1. This fixes a mod Q, costing one unit for odd Q and two for even Q. Odd v permits at most two
odd residues since the interval has length <4. A nontrivial gcd only permits e=3 with gcd three. Thus S≤r+o for odd Q
and S≤2(r−E) for even Q since even j are excluded there. These bounds transfer to every tested iq by Step 13.

Step 19 [13–18]. Take E/r→λ. Split the remaining holes into A odd with u=1, C even with u=1, B with u>1.
Free q in C have q≤2oY(q), hence Y≥5/2 in the limit. Parity is independent of Y, so limiting density is at most
β E[Y 1_{Y≥5/2}]≤β(2/5)^14 E[Y^15]<.002ρ by Step 15. Thus limsup |C|/r≤λ+.002+.03/ρ.

Step 20 [17–19]. Put t=1/ρ and bracket λ∈[b,b']. For each gap and d=gcd(q,3·5·7·11·13), let a be id/φ(2id) divided by i
times 1+(1+1_{3|id})3/20 in A or 2(1−b)+1_{3|id}3/20 elsewhere. Then asymptotically q/r≤a X_17 since i is smooth.
Bound the limiting count divided by r by averaging over d with extra half weight in A,C and summing by group the quantities
E min((h−l)t,(a X_17−lt)₊) ≤ min((h−l)t,(a−lt)₊+19a/1000) by Step 15.

Step 21 [20, verify.py]. Add A+B to the smaller of C and b'+.002+.03t. When 1019l<1000h the term changes slope at
1019a/(1000h) and a/l, otherwise only at 19a/(1000(h−l)). Sweep all corners and cap crossings, taking the constant uncapped
tail after the final event. Bisect [0,1000] at integer midpoints for thousandth endpoints until each bound is <.999.
The 12 terminal intervals peak at 59970521213/60060000000. Adding .001 from Step 17 gives less than one, impossible.

Step 22 [12–13]. The Wave 71E tests suffice even adding 18 to P={11,13,17,19}. Free multiples dominate by totient divisibility,
and at a high smooth lift Q one has Y(Q)≤35X(q)/16. Other iq are admissible. For nonfree C choose j=dq, d∈P∪{18}.
Loss from duplicate charges is bounded by summing (multiplicity−1)₊ over all possible j<10n. For subsets I of these five multipliers
of size ≥2, common j are multiples of 2 lcm(I) above n max(I)/2. Inclusion-exclusion gives limiting loss divided by n at most
Σ_I (−1)^|I| (10−max(I)/2)/(2 lcm(I))=11854/415701<.03. Each distinct j counts toward E.

Step 23 [13]. For large primes p put n=5(p+1)/2. Delete from 2[k] the even indices q in (.51n,.73n) and Q=2p.
Insert 4q for the first r−⌊3r/20⌋ such q and the first ⌊3r/20⌋ odd speeds. Q is free and φ(2Q)=2p−2>.73n, so its score
dominates every tested score. E≥r−.03n. Thus r/n→11/100 and a positive density retain index 2q,
violating the old top test. At p=23 the oracle gives L=1/46 at 3/92.

Step 24 [open]. Arbitrary piles and arbitrary edits without extremal orders or the even count remain open.
