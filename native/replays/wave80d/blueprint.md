# Wave 80D · Partial chart sweeps and the cost of completing division flags

Step 1 [scope and four finite obstruction controls]. N tends to infinity, V has at most N distinct positive integral speeds. Time is uniform modulo N!, p_N is miss at radius 1/N.
Keep the least speed at each rational center n/v. A winner at v contributes 2/(Nv) per center modulo one. All limiting statements allow further extraction.
EX_W32A_SHEAR prohibits conditional stationarity and even conditional products for its translated block. EX_W76E_GATE_JOINING fails the affine fringe identity
(coefficients 1/20000000 and 0). EX_W79D_TWO_GATES separates base and joint misses. EX_W79D_CUBE splits despite Q>1/3 and has positive void.

## THM_W80D_COMPLETION · Branch IIb-1
Step 2 [THM_W79D_LCM, THM_ADELIC_ATLAS, OBJ_W80D_PRICE]. Take centered-grid sparse S in [B,RB], R fixed, with the actual integral packet law
at x=NB(n/v−t). More generally for Steps 3–5 take any stationary locally finite simple packet-center process with finite nonempty lists of profinite
numerators, finite center intensity λ, product ordered distinct-packet measure including packet marks, and invariant under P_d for all positive integers d.
P_d keeps letters with d dividing n, deletes empty packets and divides x,n by d. Write I_d for survival. Let J_D require I_a for every maximal prime power a||D,
with J_1 certain. Put H(D)=D times the intensity of centers with J_D. Thus H(1)=λ and H(p^i q^j)=λ+p^i q^j Δ(p^i,q^j) for distinct primes and i,j≥1.
For finite speeds compute H(D) by counting modulo one the intersection of Γ((D/a)S) over those a, dividing by NB and taking the limit,
where Γ(U)=⋃_{v∈U} v⁻¹ℤ, using Γ(S) for D=1. Indeed these are the centers divided by D after the separate survival tests over period D.
Use bounded-window uniform integrability as in THM_W79D_LCM.

Step 3 [2]. Fix any set T of primes. A completion is a coupled stationary simple point process with one T-adic mark per point, intensity h dx times Haar,
which includes each original center and makes its mark divisible by every T-supported d it survives. Extra positions and flags are allowed.
Necessarily h≥H_T=sup_{D supported on T} H(D), since each J_D point requires divisibility by D. When finite we attain equality with product marked pairs and joint T-division invariance.

Step 4 [2–3]. Take the inverse system Π[D] of copies of the packet process, Π[1] the given one, P_{E/D}Π[E]=Π[D] for D|E in this monoid.
Use a cofinal divisibility chain and consistent finite distributions from its largest index. Real shifts act by D times the shift at level D.
In Π[D] keep J_D, divide positions by D and give each resulting point the vector of maxima of the numerator valuations minus the valuations of D.
These vectors are nonnegative. The resulting process Y_D has intensity H(D) and product pairs with these marks, by a pointwise packet map.
For D|E every letter of Π[D] lifts with numerator multiplied by E/D. Thus the point sets increase and their vectors increase coordinatewise.
In particular H(D) increases under divisibility. This step uses maxima across letters, never a choice of a common witnessing letter.

Step 5 [4]. For H_T finite the increasing union Y is locally finite a.s. and has intensity H_T. Take suprema of valuations, allowing infinity initially.
Projecting Y_D by d uses Π[D] with threshold Dd, subtracting those valuations and dividing positions by Dd.
For every finite list of indices choose a common multiple E. Both towers are projections by E/D from identically distributed Π[E] and Π[Ed], so (Π[Dd])_D and (Π[D])_D agree jointly in law. Substituting the latter in this projection and in P_d Π[1]
gives Y_{Dd} and Π[1] respectively. Pass up the cofinal chain, since each finite threshold flag eventually stabilizes.
Hence joint invariance holds. The d-flag intensity is H_T/d, so infinite valuations are null. Product pairs pass on flag tests by monotone convergence.
Inclusion-exclusion gives independent Haar valuation distributions in both intensity and pairs. Supply fresh independent Haar units per point and prime,
preserved in law under division. Y dominates all original decisions by its D=1 stage. Since I_D implies J_D and has intensity λ/D, H_T=λ iff J_D=I_D a.s. for all T-supported D, equivalently zero splits for every pair of T-supported divisors by iterating lcm.

Step 6 [5, THM_W35A_FINITE_PRIME_BARRIER]. If H_T is finite and S almost covers, the original packet centers cover by intervals of length 2 by null boundaries and stationarity.
Halve positions on Y. If the omitted primes U have finite reciprocal sum, take independent copies of this unit cover stretched by each U-supported r≥1.
Add independent unit parts on U with valuation vector that of r. These shells give full Haar intensity 2H_T/∏_{p∈U}(1−1/p) and product pairs by independence.
For d=d_T d_U only r divisible by d_U remain, reindexed by r/d_U, with the original T-law by Step 5. The shell r=1 covers.
Thus even arbitrary defects confined to pairs touching 2 or 3 allow finite realization by omitting both. The cost may exceed two.

Step 7 [2–6, THM_W37A_CLOCK_BURST, BARRIER_W79D_BURST_LCM, INPUT_DISTINCT_UI, THM_W79D_LCM]. Under almost coverage, m=lim 2k_eff(S)/N is the mean of the stationary longest-interval
cover with product pairs by packet election. Thus lim Q_N≥1/3+(2−m)²≥1/3+4Δ(d,e)²/R² for every pair, by the losing-letter estimate in Wave 79D Step 16.
Use uniform integrability of squared counts. At the 1/3 ceiling every split vanishes. Above it, the finite-price conclusion needs no burst cutoff.
For the cube mechanism of Wave 79D with auxiliary primes escaping, only 2 and 3 can differ in valuation within a packet at fixed primes, by at most one each.
Indeed within one copy this holds eventually, and different copies share negligible centers at every fixed gate (fixed dilations multiply the gcd coincidence bound by at most a fixed factor). Thus H(D)=λ for 6∤D and H(D)=H(6) otherwise:
in the latter case J_D forces every letter to survive D/6, and after that division it is exactly J_6.

## BARRIER_W80D_PRICE · Conditional obstructions at zero void
Step 8 [2, EX_W80D_PAIRS]. A two-speed block {p,q}, p<q primes, contributes p+q−1 ordinary centers per period.
Its completed count is pq when pq|D and p+q−1 otherwise. Indeed the denominators in the intersection of Step 2 can have only primes p,q
to exponent ≤1 by testing each prime separately. Denominator pq qualifies exactly for pq|D. The extra count is (p−1)(q−1). Multiplying both speeds by an integer multiplies every count by it.

Step 8a [2–8, THM_W35A_HARMONIC_COLLAPSE]. With exact pairs automatic, a unit law of OPEN_W35A_DIL_EXISTENCE at intensity m<2 exists iff a Step 2 length-two packet cover exists
with Haar letter intensity coefficient ≤1, H_all<1 and Δ(2,3)>0. One direction is Step 6. Conversely double the unit-law positions.
Independently add Poisson points (x,a) of intensity s dx da on ℝ×𝔸_f, |Ẑ|=1, each carrying integral members of (pa,qa) at x, dropping empty packets.
Division comes from (x,a)↦(x/d,a/d), of modulus one. Off-site products persist by Poisson factorial moments and independence.
Added letter coefficient is s(p+q), center intensity s(p+q−1), and H(D) increment spq if pq|D or s(p+q−1) otherwise by the valuation test of Step 8.
Use (2,3) and 0<6s<1−m/2. This has zero void and process expectation of the burst statistic >1/3 (reserve Q_N for speed lists) by the two-time bound of Step 7 with mean m+8s<2.
Alternatively independent additions over the pairs below with s proportional to p⁻³ small give the infinite-price obstruction at the same letter cap. For s_p proportional to p⁻³, Σ s_p(p+q) converges since q≤2p, while Σ s_p(p−1)(q−1) diverges by Σ 1/p=∞. Finite products of the paired primes thus give unbounded completion cost.

Step 9 [8]. Pair successive primes starting with (2,3), discarding any later pairs with q>2p (only finitely many by the prime number theorem).
Then Σ1/p diverges. Use probability weights w_p proportional to 1/p² and ⌊δNw_p/2⌋ blocks per type for fixed 0<δ≤1 with slowly increasing type cutoff.
Use speeds (L^r+L^i)(A/p){p,q}, A a common multiple of retained p, 0≤i<r for r blocks, B=A L^r. Ratios lie in [1,2+o(1)].
Alternatively, given ANY centered-grid sparse fixed-band almost cover of size ≤(1−δ)N, multiply it by L^r and adjust A to be asymptotic to its original
lower band scale B₀ by rounding up to a common multiple. Take the type cutoff slowly so this multiple is o(B₀), possible since B₀→∞.
Then use scale B=B₀ L^r for the union. Omitting a bounded number of blocks allows size ≤N−1. Multiplication preserves the original void.

Step 10 [9, BARRIER_W79D_BURST_LCM]. Take L large separately at each N. As in the cube, distinct blocks and the old list have negligible mixed intersections
even after the fixed multipliers D/a in Step 2: any two such speeds from different parts have gcd o(L^r) at fixed N by escape of reduced ratios.
Impose errors o(NB) in all counts through D≤N by diagonalization. No three added labels from different blocks fit an N²-term progression,
since that gives one of finitely many nonzero bounded linear relations at fixed N, impossible by the distinct powers. Thus the added part is translated-sparse.
Centered sparsity persists by reducing the grid step by its gcd with the multiplier. Completed counts add up to mixed-intersection errors.
Consequently Δ(2,3)≥δ w₂/12 and H(D)≥(δ/2)Σ_{pq|D} w_p(p−1)(q−1)/p. The latter is unbounded even omitting any U of finite reciprocal sum,
since Σ1/p over pairs touching U is finite. With the old cover this gives zero limiting void and Q above 1/3 by Step 7.
Without the old cover take δ=1. At fixed N the phases (L^r+L^i)t approach independent uniforms by the character criterion, so miss is
≥(1−4/N)^r−o(1) by choosing L still larger. The zero-void implication requires the unproved budget margin hypothesis.

## THM_W80D_PARTIAL_SWEEP · Branch IIb-2
Step 11 [THM_AFFINE_SCALE_CUT, THM_AFFINE_PAIRS, OBJ_W80D_SWEEP]. Let V=G⊔W almost cover, G tight in translated progressions
(all but εN in boundedly many O_ε(N)-term progressions for each ε), W uniformly sparse in all such progressions. Assume c=lim |G|/N>0, P=lim p_N(G)>0. The cut with empty slow part gives W winning mass >1, hence c<1/2.
Let B be an ordinary median of W. Extract raw speed profiles v/B on [0,∞]. Use slowly growing J so the bands [B/J²,B/J] and [JB,J²B]
have o(N) labels of both G and W and the exterior tails converge to the corresponding atoms (diagonalize at fixed continuity cuts). Drop everything above JB.
Fast W mass is ≤1−c+o(1) by the median, so the cut preserves almost coverage with G miss P'≥P.

Step 12 [11]. On the restricted W elect internally, m_v the winning weight and m=lim Σm_v≤2−2c. At the lower cut slow W has mean ≤1−c+o(1).
Its joint miss with restricted G has lower limit ≥cP' by the conditional first moment against the G bit, as in Affine Scale Cut Step 3.
Hence W above B/J has limiting original winning mass >1 by that cut, also true for internal winners. Define
b(u)=lim Σm_v min(uv/(2B),1), u≥0. It is continuous concave from 0 to a limit >1 by weak extraction of the weighted profile,
no positive raw upper escape, and the choice of lower cut. The raw mass between B/J and εB vanishes as ε↓0 by the lower diagonal, so the retained fast winning mass (>1) stays at positive limiting speed ratios and b(∞)>1. Take h with b(h)=1.

Step 13 [12, THM_AFFINE_PAIRS, INPUT_DISTINCT_UI]. Take finite ordered shear times 0=u₀<…<u_k≤h, sampled at t+u_i/(NB).
Suppose restricted G misses them all with probability bounded below. Condition on these misses. Let C count common W winning intervals covering 0 and u_k
(in shear units), A_i those covering 0 and u_{i−1} but missing u_i, B_i those covering u_i but missing 0. Use individual lifted intervals throughout.
With b_i=b(u_i), conditional means tend to m−b_k, b_i−b_{i−1}, b_i. Conditional E[A_i B_i]→(b_i−b_{i−1})b_i and E[C(C−1)]→(m−b_k)².
Indeed on bounded ratios these are deterministic bounded error intervals per label. A_i,B_i use different centers. Approximate G by finitely many
positive-density progression pieces as in Affine Scale Cut Step 3. At bounded ratios a piece of step g has Ng=O(B) by spacing. Shifted errors add
u_i v/B, a bounded affine function of normalized index after recentering and extraction. Thus all bits are observations in the same marked presentations.
Discarded G costs arbitrarily little probability per bit. Restore upper tails using the raw mean at each time and uniform integrability of squared
distinct counts, exactly the finite extension of Wave 37A Steps 7–8. No invariance under translations after conditioning is used.

Step 14 [13]. All sampled times are W-covered with conditional probability tending to one. If C=0, choose among intervals covering 0 one reaching
furthest right. At its first missed sample i, some new interval covers i but misses 0. Thus 1≤1_{C>0}+Σ A_i B_i on success, so
m−1 ≥ Σ(b_i−b_{i−1})(1−b_i) = (1−Σ gaps²)/2, with gaps the increments in (0,b₁,…,b_k,1).
Add liminf E[(C−1)_+] conditionally, uniformly positive for fixed b_k<m and event probability bounded below by factorial moments and uniform square integrability.

Step 15 [14]. On a uniform mesh of [0,h] weight each right endpoint by its b-increment, maximum weight ε→0.
For any 0<τ<P, some fixed pattern of G misses of weight ≥P−τ occurs with probability bounded below on extraction by averaging.
Translate its first success to 0. Every later success retains at least its former mesh weight by concavity. Remove the last mesh increment from each gap
ending at a later success. Remaining gaps have total ≤1−P+τ+ε and restoring increments increases the sum of squares by at most 2ε.
Send mesh to zero then τ to zero. Thus m≥3/2−(1−P)²/2, in particular 4c−1≤(1−P)²≤(2 lim k_eff(G)/N)² using the original G.

Step 16 [11–15]. For max G≤min W suppose c≥1/4. Put r=lim min W/B and e=m−1∈(0,1/2]. A sweep [0,u] costs G at most 2c+ucr in hit probability.
If r=0 use u=h. Otherwise b(u)≥m min(ur/2,1).
Thus b-values below min(1,m(1−2c)/(2c)) are available with a uniform positive miss probability for every mesh at that endpoint.
Refine in Step 14 to get e≥z−z²/2 at z=min(1,e(1+e)/(1−e)), by 2c≤1−e and continuity.
For z<1 the difference 2z−z²−2e=e²(3−6e−e²)/(1−e)²>0 since e²+2e<1. For z=1 equality requires e=1/2.
At b=1 the whole-sweep miss event has probability bounded below by the strict cost margin, hence so does every mesh miss. The conditional factorial moment tends to (m−1)²>0. Uniform square integrability truncates C at a common finite bound, yielding a strict Step 14 gain independent of mesh, impossible.

Step 17 [15, THM_W77D_SHEPP, THM_AFFINE_TRACE Step 3]. Even a tight subpart G₀⊂G of mass c₀ and hit q₀ obeys 4c₀−1≤q₀²:
put a=c−c₀, then 4c₀−1≤(q₀+2a)²−4a≤q₀² since q₀+2a≤2c. Take G₀ the centered charts, tight by atlas extraction.
Absorb all positive translated pieces of the remainder into G by greedy extraction. Unless G itself almost covers, apply this to c₀=M_C, q₀=1−P_center.
In that case for c₀≥1/4, at most one chart is heavy. With none, P_center≥3/4−c₀ by concentrating total hit probabilities ≤2c₀ into entries capped at 1/2
(pairwise transfer to the endpoints decreases the product, then take limits). Hence c₀≤7/4−√2. With heavy hit x, P_center≥(1−x)(1−2c₀+x)≥(1−x)/2.
In either case Step 15 requires P_center≤1−√(4c₀−1). These tests require no speed ordering.

Step 18 [15]. For j≤αN with gcd(j,M)=1, the winning fraction is φ(j)/j since all divisors occur. Its sum divided by N tends to
α φ(M)/M times ∏_{p∤M}(1−1/p²), by expanding over squarefree divisors, tail bounded by Σ_{d>D}1/d². Scaling the grid does not change this cost.
EX_W79D_TWO_GATES has c=7/20 and 2 lim k_eff(G)/N≤(31/30)/ζ(2) by adding the separate costs of units through N and 6[⌊N/60⌋].
EX_W32A_UNIT_ROW has c=31/75 and bound (16/15)/ζ(2) by charging the prefix through N/5, then units modulo 30 above it with all divisors present.
Both squares are below 4c−1 by the first 100 terms of ζ(2). Thus liminf p_N(V)>0 in both families by contradiction on subsequences.

Step 19 [THM_W79D_AFFINE_WINDOW, THM_W75C_WALK, THM_W72C_CONTACT, THM_W74C_NEIGHBORS]. Under the original fixed-band hypotheses and all four
cost caps of Wave 79D Step 9, for some ε(R)>0, limsup_l ‖A_l‖∞>1−ε(R) in every extraction suffices to exclude almost coverage.
Otherwise choose almost-cover limits with the limsup tending to one. In limit j choose an averaging stage l≥j and positive-probability event
A_l>1−o(1). Average the images under this same conditioning. Miss is o(1) by the joint identity and coverage as in Wave 79D Step 7.
Steps 4–8 there give common letter and different-packet pair bounds and vanishing translation and division errors, uniform since R is fixed.
Extract the profiles weakly on [1,R] and pass as in Step 8 there. Bounded counts give compact marked windows, large counts cost uniformly little
by first moments, pair bounds pass by truncation and exclude collisions, and closed coverage passes. Refresh units as there.
This contradicts the strict packet bounds after scaling by R/2. The tolerance need not be effective.

Step 20 [19, THM_W79D_AFFINE_WINDOW, EX_W80D_DUTY]. For M a primorial use B=Ng with complement W in the fixed band [Ng,2Ng] and all indices in the M bands [(i+1/5)/M,(i+2/5)/M]
in j/N, 0≤i<M, plus units mod M through N and residue zero through N/(10M). Wave 79D Steps 10–12 give limsup strictly below one for each M.
Yet it is ≥1−2φ(M)/M. At each stage use the real diagonal frame (1/M,M) and identity residue frame at all needed levels.
Only horizontal l/M with l a unit, 1≤l≤M, can hit. At l=0 a nonzero vertical multiple must have index divisible by d and is too high.
At unit l the allowed vertical indices form one residue mod d. The shear condition |Mk+ul/M|≤d therefore has duty 2/M over period dM²/l.
Averaging over [−H,H] loses O_M(D/H) with D,H from Wave 79D. Nearby positive Haar patches approximate these averages by finite columns and null endpoints.
Now φ(M)/M→0, so for every sufficiently large fixed such M the tolerance applies, for instance at R=2 with remainder proportion ≤4/5.
