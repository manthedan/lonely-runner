# Wave 15A.2 | Three pair capacities versus raw owner excess
Step 01 [uses THM_OWNER_B3_1003]. V has n distinct positive integers. Set c=1003/1000, μ=2c, D=μ/n, d=D/2, P=p_{1/d}(V), H(v,u)=max(v,u)/gcd(v,u).
Wave 7B notation, Wave 8D §2 corrections. T=10^10. B_T=D² #{ordered distinct v,u : H≤T/D}=μ² oracle.exact_B_T(V,T/D).
Step 02 [uses 01]. R=(i+d)/v, I_u=1{[R−sD,R] lies in a single closed u-hit interval}, f_u=(1−su)_+.
B₃=D³ Σ_{ordered distinct v,u,w} v ∫_0^{1/v} [D^{−2} E_{i mod v} I_u I_w−f_u f_w]_+ ds. For n≥113327, P=0 implies B_T>10^{−8} or B₃>10^{−5}.
Step 03 [uses THM_PRIME_FIBERS]. Radius caveat. The pinned η₀ may be <3/1000. Its divisor conclusions and Step 02 follow simultaneously for L≤(1+min(η₀,3/1000))/n. At c/n alone only the owner inference here and Steps 17–32 below are justified.

## Barrier first
Step 04 [uses 02]. For each unordered triple take an intersection of three real lifted hit intervals modulo translation by one. Assign it to the earliest right edge R, resolving ties arbitrarily.
An intersection of length h contributes at least 2h to the joint integral before independent subtraction, since both partner orders work for 0≤s≤h/D with prefactor D³vD^{−2}/v=D.
Thus B₃≥2 E binom(X,3)−μ³ for any simultaneous hit subcount X, even with a fixed winning-center mask. This lower bound uses [a−b]_+≥a−b after center averaging.
Step 05 [uses 04, EX_W15A_TRANSLATED_FAREY, blueprint.md Steps 03–16]. Both Phase 1 families have B₃≫log n, since radius d dominates 1/n. For fixed T=10^10 all F pairs count, no cross-block or translated-block pairs count, and padding is o(n). Thus B_T=μ²(f/n)²+o(1)≫1.
Step 06 [uses 05]. In Phase 1 notation P≫1 even at this c. For q∈[n/100,n/50], take all reduced a/q+[0,1/(10qn)]. These are disjoint with total length ≫1 by Σ_{j≤x}φ(j)=x²/(2ζ(2))+O(x log x), by Möbius inversion.
Keep ||qMt||≥1/4, retaining ≥1/3 per interval by M=n^7. Then ||q(M+i)t||≥1/4−1/10 for all i≤m. There are O(n^8) components since each interval has O(1+M/n) pieces.
F-hit union has period n^{−10}, density ≤D|F|≤μ/4. Intersecting the retained components costs at most this fraction plus O(n^{−2}) by partial periods. Padding costs D|B|=o(1).
Step 07 [uses 06]. Without padding, 1/(2s)≤L≤1/(s+1) for large n. Upper by D_F[s]⊆F with D_F=n^10 lcm([r]). Take prime s<q≤2s and t=(j+1/q)/n^10 nearest 1/(2M). Every F phase is nonzero mod 1 on the q-grid and the translated block has distance 1/2−o(1).
With padding, L≤J/m by Dirichlet applied to t with denominator q≤m and the Step 04 Phase 1 witness qk, k≤J. Step 06 supplies the lower bound. EX_W15A_FINITE_16 has L=1/3, p_16=17215046792153139/141936461211184640, B_T=3018027/800000 and 2≤B₃<3 by verify_phase2.py.
Step 08 [uses 02]. A separate obstruction. At the fastest anchor v of any triple the center i=0 alone contributes ≥[D/v−D³]_+ per partner order. Thus all sets with max V=o(n²) have divergent B₃. No bounded-coefficient equation was required.

## EX_W15A_MANY_BLOCKS | survives even distinct centers
Step 09 [uses blueprint.md Step 04]. For every large n take R=⌊√(log₂ n)⌋, L₀=n³, M=n^14, and the o(n) padding B of Phase 1 with U(n)=n. Put
V=B ∪ ⋃_{j=1}^R (M+jL₀+j²L₀²+[m_j]), with positive lengths differing by ≤1 summing to n−|B|. Each m_j∼n/R. All speeds ≤n^15.
Step 10 [uses 09, THM_PRIME_FIBERS, THM_W15A_MULTISCALE]. At g=1 and enlarged C≥15, S_1(h)≥(n−|B|)/h−R, also ≥1 for every h≤n via qk∈B for q=h, k≤J=n^{o(1)}.
For n/h≥4R the first bound suffices, otherwise 1 suffices since R=o(log n). Exceptional prime weight is zero. For any integral majority cutoff W≥M all hp≤hX have hpJ≤5000hXW/n, so the multiscale weight is zero too and its lower law follows by the same prime sum.
Step 11 [uses 09]. Distinct block labels (including two in one block) have H≥M/O(R²n⁶)≫n by differences. Thus B_T=o(1). For fixed K, any relation of sup norm ≤Kn on three block labels with nonzero coefficients lies in a single block.
Indeed reduce modulo L₀ to kill the sum of offsets i, of magnitude ≤3Kn²<L₀. Then compare the L₀ and L₀² digits (M is divisible by L₀³ and 3KnR²<L₀). The sums of coefficients weighted by j and j² vanish, then also their unweighted sum. Vandermonde forces zero sums in each represented block.
Step 12 [uses 11]. The same digit argument on four labels for coefficients (1,1,−1,−1) forces identical unordered block pairs by equality of sums and sums of squares. Hence additive energy E≤O(R²(n/R)³)+4|B|n²=o(n³).
No Ω(n) subset can have bounded doubling or lie in a fixed-rank GAP of volume O(n), since such a subset has O(n) sums. Also g[n^α] meets the blocks in ≤R+n·n^α/M=o(n) for fixed α<14, since intersection requires g≥M/n^α. This excludes both the Phase 1 affine majority and the majority grid needed for positive THM_MEDIANT_HYBRID at N∼n.
Step 13 [uses 12]. For any fixed nonzero a,b,e, #{ax+by+ez=0}≤√(nE)=o(n²) by Cauchy over z and then on the two scaled difference counts. Thus even the first step of the proposed BSG inference fails.
Step 14 [uses 04,09]. In each block of length m count triples of indices i,i+ak,i+bk with 1≤i≤m/2, 2≤b≤√m, 1≤a<b coprime to b, 1≤k≤m/(2b). No repetitions by reduction.
For first speed v impose ||kt||≤1/(4bn) and ||vt||≤1/(4n). These imply all hits and have measure ≥1/(4bn²)−2(k+1)/v by clipping periods. A shared center with any other speed costs ≤D/H per label pair by counting common centers, hence O(R²/n⁸) per triple after union (H≥M/max B against padding).
Step 15 [uses 14]. Each (a,b) supplies ≫m²/b triples. Removing o(n) labels leaves ≥R/2 blocks with o(m) deletions each, costing o(m²/b) triples per (a,b) there. Thus even the contribution at distinct winning centers gives B₃≫R(n/R)² n^{−2} Σ_{b≤√m} φ(b)/b²≫log(n)/R→∞ (partial summation).
Step 16 [uses 11–15]. The excess can concentrate entirely on a vanishing fraction of pairs as far as this lower bound is concerned. We next force an alternative with a budget on each of the THREE pairs.

## THM_W15A_PACKING | quantitative radius, qualitative masses
Step 17 [uses 01]. Fix K=10^9. Define Π₂ as maximum total nonnegative weight on unordered pairs H≤Kn with weight ≤1/H and vertex loads ≤1. Define Π₃ on unordered triples having a primitive relation with all coefficients nonzero, least such height h≤Kn (sup norm), weight ≤1/h and each unordered pair load ≤1.
Step 18 [uses 17]. Claim inf_{|V|=n}(P+Π₂/n+Π₃/n²) is bounded away from zero as n→∞. Otherwise take a sequence with all three terms tending to zero. Remove vertices saturated in an optimal pair packing. There are o(n). All remaining eligible edges are full by maximality.
On the remainder U, avoidance P_U≤P+o(n)D=o(1). With unordered sums, Σ_{H≤Kn}1/H=o(n), #{H≤Kn}=o(n²), and Σ_all 1/H≤o(n)+n/(2K).
Step 19 [uses 18]. For centered circular hit trains of phase widths a_v,a_u≤D the distinct-center overlap is ≤a_v a_u. Total overlap differs from this product by ≤D/H.
Indeed center displacements form a grid of spacing 1/lcm(v,u) and multiplicity gcd(v,u). Compare both half-axis sums of the even decreasing overlap kernel with its integral. Zero displacement costs ≤gcd(v,u) min(a_v/v,a_u/u)≤D/H. The same argument scales for larger widths <1.
Step 20 [uses 18, THM_OWNER_B3_1003 inner argument]. Fix p=1/8, z=1/3. Choose ℓ>0 so Σ_{v∈U} v A_v=z, A_v=min(D/v,ℓ). At each covered t take a hitting lift with latest right endpoint R, and y=R−t. Split into y≤ℓ and y>ℓ.
Step 21 [uses 19,20]. For y≤ℓ try t'=R+py. The part with t' uncovered costs ≤p^{−1}√(P_U E Y²)=o(1), changing variables per lift. Y counts all enlarged hits of radius (1+2p)d, dominating the forward wings. E Y²=O(1) by Steps 18–19.
Step 22 [uses 20]. If t' is covered its hitting interval starts after t by latest ownership and uses a different speed since (1+p)D<1. For its width b=D/u and right endpoint R+h, we need h>b−y and py≤h≤b+py.
The admissible y-length on [0,A_v] is [min(A_v,h/p)−max(0,b−h,(h−b)/p)]_+. This unimodal function peaks at ≤min(A_v,b/p). Its integral over h is ∫_0^{A_v}min((1+p)y,b)dy by slicing.
Step 23 [uses 18,22]. Over the shifted displacement grid the cost per ordered pair is at most vu times that integral plus gcd(v,u) times the peak, by counting grid points in each superlevel interval.
The integrand is ≤(1+p)min(y,A_u). The integrals of min(y,A_u) over [0,A_v] and min(y,A_v) over [0,A_u] sum to A_v A_u by splitting a rectangle. Summing both orientations gives main term ≤(1+p)z²/2 and peak errors ≤(2D/p)Σ_all 1/H≤μ/(pK)+o(1). Thus the inner charge is ≤(1+p)z²/2+μ/(pK)+o(1).
Step 24 [uses 20]. The outer event is the union of right-trimmed intervals of lengths a_v/v with a_v=(D−vℓ)_+. All centers shift by −ℓ/2, so translate together. Let X count these hits, x_n=E X=|U|D−z→x=μ−z.
Step 25 [uses 19,24]. E(X)_2≥x²−μ/K−o(1), using Σ a_v²≤nD² and both orientations of Step 19. Here (X)_j denotes a falling factorial.
Step 26 [uses 24]. For every integer X≥0,
1_{X>0} ≤ X−5(X)_2/12 + (X)_2 min((X−2)_+,5)/12.
At 1≤X≤7 the excess is (X−1)(X−3)(X−4)/12. At X≥7 the right side is X. Give each ordered active triple score min(1,5/(X−2)), zero if X<3. Its total is the capped term before division by 12.
Step 27 [uses 18,19,26]. Drop triples with any pair H≤Kn. Their expected score is o(1), since each fixed pair in fixed positions costs ≤5(a_v a_u+D/H) and the low-height count and reciprocal sum obey Step 18.
On all remaining triples drop joint hits with any coincident centers at total cost ≤30D Σ_{H>Kn}1/H≤15μ/K by the same cap. Each surviving unordered pair has load ≤30D² summing all orientations, by Step 19.
Step 28 [uses 24,27]. Put λ=min ||b||∞ over nonzero integral vectors orthogonal to the triple of speeds, allowing zero coordinates. For λ>Kn upper bound scores by raw intersections. With ρ=1/1000, convolve each centered phase interval enlarged by ρ/n on both sides with the Fejér kernel of order Kn and divide by 1−ρ.
This majorizes its indicator since the kernel has integral one and is ≤1/(4Kn||t||²), hence tail ≤1/(2Kρ)≤ρ. Degree <Kn leaves only the zero Fourier mode upon multiplying and integrating. Total ordered contribution ≤((x_n+2ρ)/(1−ρ))³.
Step 29 [uses 27,28, short-relations §2]. For λ≤Kn all shortest vectors have no zero coordinates since all pairs have H>Kn. Thus h=λ. When n/10<λ≤Kn the same convolution has ≤(20K+1)³ orthogonal modes by packing disjoint sup balls of radius n/20. Each coefficient product is O(n^{−3}), giving O_K(1/(n²h)).
Step 30 [uses 27,29]. At h≤n/10 let b be shortest, v the speed vector, m the hit numerators after recentering. Then |b·m|≤3hd<1, so b·m=0. Write g=gcd(v), A=max v. The integral vector (v/g)×m=k b has k≠0 by distinct centers, |k|≤2Ad/(gh).
Each k gives ≤g choices modulo translation m↦m+v since the kernel is ℤ(v/g). Each class costs ≤2d/A by the fastest interval. Thus probability ≤8d²/h.
Step 31 [uses 27,29,30]. Sum surviving expected scores with λ≤Kn over the six orientations per triple. Multiplying by n²/C_K for a sufficiently large fixed C_K gives a feasible Π₃ packing by the height and all-pair bounds. Its unscaled mass is o(1).
Step 32 [uses 18,23–28,31]. Therefore
1−o(1)≤(1+p)z²/2+μ/(pK)+x−5(x²−μ/K)/12 + (((x+2ρ)/(1−ρ))³+15μ/K)/12 + o(1) < 1−1/30
for large n by exact arithmetic, a contradiction. No assumption on the largest speed enters.

## Consequences
Step 32a [uses 18–32]. Stronger necessary statistic. Assume only Π₂=o(n), P=o(1), and take U as in Step 18. Let s_{vuw} be the expected ordered score surviving Step 27, zero for triples deleted there. Then eventually
Σ_{λ≤Kn} [s_{vuw}−a_v a_u a_w]_+ > 2/5.
Indeed for λ>Kn Step 28 bounds each score by b_v b_u b_w with b_i=(a_i+2ρ/n)/(1−ρ)≥a_i. For λ≤Kn add just the displayed excess to this same bound. If the excess were ≤2/5, Step 32 would gain at most 1/30 on the right, still strictly below one by a fixed amount.
Step 32b [uses 27–31,32a]. Scaling this positive excess by n²/C_K as in Step 31 packs Ω(n²) weight on actual distinct-center hits, all H>Kn. Furthermore h≤2d max(v,u,w)/gcd(v,u,w) since the cross product of Step 30 itself gives an all-nonzero relation, even for h>n/10.
Step 33 [uses 17–18,32]. For L≤c/n either Ω(n) disjoint pairs of height ≤Kn or Ω(n²) triples of height ≤Kn sharing no pair, greedily removing weight ≤2 or ≤3 respectively. The weighted alternative is stronger.
Step 34 [uses 13,17,32, BSG and Freiman]. If Ω(n²) triple weight lies at bounded height, Step 13 forces E≫n³, then a positive-density small-doubling subset in a bounded-rank O(n)-volume GAP. For E=o(n³), Π₂=o(n), small avoidance instead forces superquadratically many triples of growing heights (discard each fixed range, then use 1/h).
Step 35 [uses 09–12,17,32]. The many-block example has Π₂=o(n) since every eligible pair touches B. Triples touching B cost ≤n|B| by pair capacities, all others ≤Σ m_j²=o(n²). Hence P≫1 and L>c/n despite Steps 10 and 15.
Step 36 [uses 03,32, THM_W15A_AFFINE_MAJORITY]. At the common smaller radius also enforce all prime fibers and, for any fixed affine-majority parameters, take η additionally ≤κ/(1000R) to force a linear box in that case. A positive-density GAP alone need not be a majority. The remaining cases are growing-height excess packings and the multiplicative branch.
## EX_W15A_QUADRATIC | even the packing can be diffuse

Step 37 [uses 01]. Reset p to a prime. Let p→∞ through primes 1 mod 4 (a prime factor of (2∏p)²+1 supplies another). Set n=p−1 and V={v_i=i(i+p):1≤i≤n}. S_1(h)≥⌊n/h⌋ as h|i suffices.
For any majority W at g=1, W≥n²/2. Every q≤n has v_q/q≤3n, so Steps 21–26 of Phase 1 pass (all primes unmarked). At t=a/p for any nonsquare a, av_i≡ai² avoids 0,±1 since −1 is a square. Thus L≥2/p>c/n. For p=13 the oracle gives L=4/17 and p_12=607510429/6177956400.
Step 38 [uses 08,37]. For i≤n/10, v_i≤n²/8 for large n. Two orders per triple on these speeds give liminf B₃≥(8μ−μ³)/3000>1/1000 by i=0 alone.
For each nonzero difference v_i−v_j=(i−j)(i+j+p) there are n^{o(1)} representations by divisor counting. Thus E≤n^{2+o(1)} and Step 13 excludes every fixed equation at quadratic density.
Step 39 [uses 37]. For d|v_i, p∤d. Hence d|v_j restricts j to ≤2^{ω(d)} residues by CRT (each prime power divides j or j+p). In particular for any fixed 1≤α<2, g[n^α] contains o(n) labels uniformly.
Indeed for g≤n^{(2−α)/2}, i≤gn^α/p=o(n). Otherwise use n^{o(1)}(n/g+1) if g divides some speed. This also excludes the linear majority grid.
Step 40 [uses 37]. For any distinct positive a,b≤n^{1/4}, bv_i=av_j gives bX²−aY²=(b−a)p² with X=2i+p,Y=2j+p. Since Y is a unit mod p, X/Y mod p² has ≤2 possibilities (two simple roots mod p, unique lifts).
For each possible residue fix one solution X₀,Y₀. Then XY₀−X₀Y is a multiple of p² of magnitude <9p². Each of these O(1) lines meets the nonsingular conic at ≤2 points. Thus O(n^{1/2}) pairs have H≤n^{1/4}.
Step 41 [uses 39,40]. In Π₂ discard pairs touching i≤n^{3/4} at cost O(n^{3/4}) by vertex capacities, then Step 40 pairs at cost O(n^{1/2}). Charge each remaining pair to the larger label i and sum 1/H over j<i by exact gcd d|v_i.
Each d costs ≤(d/v_i)n^{o(1)}(n/d+1)≤n^{o(1)}(n^{−3/4}+n^{−1/4}) by v_i≥n^{7/4} and d/v_i=1/H<n^{−1/4}. There are n^{o(1)} divisors. Thus Π₂=o(n), and for ANY fixed A only o(n²) pairs have H≤An, so B_T=o(1).
Step 42 [uses 38,41]. All but o(n³) triples have all H>3n. For any such triple the (3n+1)³ coefficient vectors in {0,...,3n}³ give ≤18n³+1 possible dot products since max V≤2n². A collision gives a relation of height ≤3n with no zero coordinate.
Assign weight 1/(3n) per such unordered triple, satisfying all capacities. Hence Π₃≫n², carried outside every fixed height by Steps 13,38. So even this strengthened statistic cannot force the proposed BSG input. Even actual simultaneous hits support substantial weight as follows.
Step 42a [uses 24–31,41,42]. For the quadratic family take U after deleting saturated vertices as in Step 18, without assuming small avoidance. Steps 24–25 use only the trim and pair bounds. Pointwise (X)_2 min((X−2)_+,5)≥(X)_2−X, so after Step 27 the total surviving score is ≥x²−x−16μ/K−o(1)>1.
Every surviving triple has λ≤3n by Step 42. Thus Step 31 gives Ω(n²) weight even with distinct-center support, all H>Kn, and the geometric height bound of Step 32b. This does not establish the surplus in Step 32a. Ruling out that surplus for low-energy, low-Π₂ sets with the fiber laws would close the remaining sparse branch.
Step 43 [sources]. Wave 8D audit_report.md §2 (1756b6b3), Wave 7B report.md notation (a0b0a711), project short-relations/README.md §§1–3 for the lattice bounds and cap precedent, progressions/README.md §1 for BSG/Freiman. The prior weighted extraction bounds two pair positions without our Π₂ alternative. Step 32 bounds all three in the low-Π₂ case at c=1003/1000.
