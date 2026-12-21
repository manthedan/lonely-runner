# Wave 19A | Affine triple counts force near-cubic energy

Step 01 [uses PROTOCOL v2.0] **Path A.** For A a set of n distinct integers, E(A)≤n^(3−γ) ⇒ T_L(A)<n^(2−γ/100)L at every integer 1≤L≤n^B, for fixed B,γ>0 and large n. T counts triples of reduced span ≤L (Step 16). Thus shifted P is bounded below, even without polynomial diameter. Steps 25–25b give a standalone quantitative proof at polynomial diameter.

Step 02 [uses 01] **Audit 094324de.** Five cores AUDITED. POSITIVE repaired (support, quantifiers), SIGNED repaired (inequality direction, finite mask), SHELL passed with sign factor restored, SHIFTED passed for triples, MOMENT_LP passed as a distributional obstruction. Synced 12 W15A + 4 W14C audited claims, retained W14C open. Local copy replay under python3 -OB passed both phases, Q1–5 and W15A. New work awaits independent audit.

## Audit ledger

Step 03 [uses OBJ_W15A_PACKING, OBJ_W15A_TRIMMED_CUBIC] c=1003/1000, μ=2c, d=c/n, D=2d, K=10^9, ρ=1/1000, z=1/3, x=μ−z, P=Pr(min||vt||>d). Under Π₂=o(n) remove saturated vertices of an optimum leaving U, |U|=n−o(n), Σ_{H≤Kn}1/H=o(n) on U by maximality, H=max/gcd. Trim ℓ solving Σ_U min(vℓ,D)=z, recenter, a_v=(D−vℓ)_+, b_v=(a_v+2ρ/n)/(1−ρ).

Step 04 [uses 03] All sums ordered distinct on U unless stated. X counts trimmed hits. Score s is mean active triple weight min(1,5/(X−2)), zero for any pair H≤Kn or coincident centers. λ shortest nonzero integral orthogonal sup norm (zeros allowed), h requires three nonzero coefficients. Σ=Σ_{λ≤Kn}(s−bbb), products indexed by triple. C₅(k)=(k)_2 min(5,(k−2)_+).

Step 04a [uses 03,04, THM_W15A_PACKING] Centered pair overlap differs from a_v a_u by ≤D/H by comparing the two half-axis sums of the decreasing overlap kernel on the 1/lcm grid with its integral. Zero displacement costs ≤D/H. Thus E(X)_2≥x²−μ/K−o(1), since Σ_{ordered}1/H≤n/K+o(n). Low pairs number o(n²) by Step 03.

Step 04b [uses 04a] With P=o(1), take the covering interval ending latest at R, y=R−t, p=1/8, A_v=min(ℓ,D/v). For y≤ℓ test R+py. Uncovered images cost ≤p^(−1)√(P_U E Y²)=o(1) by change of variables and Cauchy. Deleting saturated labels gives P_U≤P+o(1). The enlarged hit count Y of width (1+2p)D dominates the forward wings and has bounded second moment by 04a.

Step 04c [uses 04b] A covering image interval of width w=D/u uses u≠v since (1+p)D<1. It ends at R+h with h>w−y, py≤h≤w+py by latest ownership. For 0≤y≤A_v the allowed y-length as a function of h has interval superlevels by convexity, peak ≤min(A_v,w/p), integral ∫min((1+p)y,w)dy. Summing on the shifted grid costs ≤vu times this integral plus gcd(v,u) times peak. Bound the integrand by (1+p)min(y,A_u). Pair both orientations using ∫₀^{A_v} min(y,A_u)dy plus its reverse = A_v A_u. Total ≤(1+p)z²/2+μ/(pK)+o(1). The event y>ℓ is exactly X>0 up to the common translation.

Step 05 [uses 04,04a–c, THM_W15A_PACKING] Under P=o(1) the latest-edge wing bound and 12·1_{X>0}≤12X−5(X)_2+C₅ give 1≤F+Σ_all s/12+o(1), F=9z²/16+x−5x²/12+(8+20/12)μ/K. Errors are the inner grid peak 8μ/K, factorial lower loss 5μ/(12K), and center deletion 15μ/(12K). Low H costs o(1) by pair cap 5. Exact F+((x+2ρ)/(1−ρ))³/12<29/30.

Step 06 [uses 05] Convolve phase intervals enlarged by ρ/n each side with Fejér of degree Kn−1 and divide by 1−ρ. Tail ≤1/(2Kρ)≤ρ gives majorants. Off the cutoff only the constant mode survives, s≤bbb. Thus Σ ≥ Σ_all(s−bbb), reversing W17B P1 Step 12's last comparison. Since Σ_all bbb≤((x+2ρ)/(1−ρ))³, both excesses exceed 2/5 with fixed slack. Directly Σ_all s>x³+2/5, also Σ_{λ≤Kn}(s−aaa)>2/5. No converse.

Step 07 [uses 04, EX_W15A_QUADRATIC] At p=13,17 all H≤Kn, hence s=0 and Σ<0. Full incident capacity reaches one only possibly at 84,168 for p=17. Old sweep used all labels, distinct centers only, aaa and no H mask. Its positive value >2/5 at 17 concerns that auxiliary statistic alone. No asymptotic signed exclusion of the unshifted quadratic family follows.

Step 08 [uses 03, THM_PRIME_FIBERS, THM_W15A_MULTISCALE] M=⌊10^(-7)n²⌋, I=(⌊M/2⌋,M], N=|I|, V uniform n-subset. At most 2M ordered pairs per H. Expected Σ_{pairs}1/H=O(n² log M/M), E[B_T]=O_T(n/M), E[E(V)]=O(n²+n⁴/M) by determining the final label. Thus w.h.p. Π₂=o(n), B_T=o(1), E≤n²log n, gcd=1 (union over primes costs ≤M(1/2+1/N)^n).

Step 09 [uses 08] For g=1 every eligible majority W≥M/2 gives Y=5000hXW/n≥M, so Z=S. Simultaneously h≤n/(4 log² n) have Y_h=#multiples ≥n/(5h) w.h.p. Indeed E exp(−Y_h)≤(1−(1−1/e)/(2h))^n by expanding e^(−n)∏(1+(e−1)1_miss) and sampling without replacement. Failure ≤exp(−n/(20h)) each. This covers both lower laws.

Step 10 [uses 09] Dyadic prime blocks [A,2A) starting at log² n up to n/(4h), u=n/(hA). If n/h<log³ n total weight O(log log n)=O(R³), R=2+log log(3h). Otherwise blocks u<64 cost O(1) by the prime count. For u≥64 take k=⌈max(A exp(−u/16)/log A,100 log n/u)⌉≤A/16. Any k primes cover ≥(10/21−3/32)kN/(hA)>3kN/(8hA) labels by multiples hp, since each count is ≥N/(2hA)−1≥10N/(21hA) and pair intersections ≤3N/(hA²).

Step 11 [uses 10] Union over ≤(4eA/(k log A))^k choices bounds probability of k missing primes by exp(−ku/4)≤n^(−25). Union over h and blocks succeeds. Missing weight per block ≤2 exp(−u/16)+202 log² n/(n/h), summing to O(1). This proves both exceptional-weight laws simultaneously.

Step 12 [uses 03,08] For full sample trim first at deterministic ℓ₀=z/(n mean(I)), or at zero. Pool hit count B(t) satisfies Var_t(nB/N)=O(n log M/M) by centered overlap error ≤D/H after common translation. Thus nB/N→x (or μ) in probability. Hypergeometric sampling yields Poisson(x) (or μ) for fixed counts by the falling-factorial formula, since n/N→0. Their integrated frequencies concentrate with variance O(1/n) by exposure, as a swap changes hit sets on measure ≤2D.

Step 13 [uses 12] Actual ℓ=z/Σ_U v=(1+o(1))ℓ₀ w.h.p. by sample variance and o(n) deletions, max vℓ<d. Counts differ on measure o(1). Thus P→e^(−μ)>1/10. Also ∫(X)_2→x² by DΣ1/H=o(1), so truncation gives ∫C₅→E C₅(Poisson(x))≤x³ since C₅≤5(X)_2 and C₅≤(X)_3. Every triple has λ≤n by (n+1)³>3Mn+1. Since Σ_all bbb≥Σ_all aaa=x³+o(1), Σ≤o(1) w.h.p.

Step 14 [uses 12,13, THM_W15A_PACKING] Σ_all s≥x²−x−16μ/K−o(1)>11/10 by C₅≥(X)_2−X. A positive triple has a rightmost common point (i+d)/v−ℓ, choosing the endpoint modulo 1 with 0<i<v (center zero forces coincidence at comparable speeds). For i/v=a/q reduced, each other u obeys 0<||ua/q||<4d by distinct centers, u/v≤2 and uℓ<d. Count only this fixed necessary support test, without assuming any lower bound on an intersection length.

Step 15 [uses 14] For fixed owner position the pool count ≤Σ_{q≤M}(M/q)q(8dq)²(M/q+1)²≤256d²M⁴. Expected D³ times sampled support ≤6144μ⁵·10^(−7)<1/50 using three positions and (n/N)³. A swap costs ≤6n²D³, hence variance O(1/n) by the exposure martingale (couple completions by transposition). W.h.p. subtract <1/2 on support, giving Σ[s−aaa]_+>3/5. This strengthens >24/25. See Step 40 for higher orders.

## Affine counting and remaining audits

Step 16 [uses 04] For distinct x₁,x₂,x₃ put g=gcd(|x₁−x₃|,|x₂−x₃|), l=span/g. T_L counts unordered triples with l≤L. Primitive zero-sum relation is the cyclic difference vector divided by g, of norm l. For fixed nonzero coefficients α,β,χ the count of αu+βv+χw=0 is ≤√(nE) by Cauchy over w and then scaled difference multiplicities, E=Σ_d r_{A−A}(d)². Thus T_L≤4L²√(nE) by the two signed differences divided by g.

Step 17 [uses 04, THM_W15A_PACKING] For s>0 and λ≤Kn, h=λ, s≤C_K/(n²λ). At λ≤n/10 the hit numerators m satisfy b·m=0 for shortest b by 3λd<1. With G=gcd(v), W=max(v), (v/G)×m=k b, 0<|k|≤2Wd/(Gλ). Each k has ≤G classes modulo v, each costing ≤2d/W, hence ≤8d²/λ. Otherwise Fejér packing gives ≤(20K+1)³ modes of size O(n^−3).

Step 18 [uses 06,16,17] For E≤n^(3−γ), dyadic λ∈[H,2H) costs O(H² n^(−γ/2)) by O(H³) coefficient choices. For max V≤n^C let m=2H, β range over signed nonzero integers ≤m in modulus. r(t)=#{βu=t} has Σr²≤2mn τ*, τ* maximum divisor count through m max V. For S=Σ_{β,β′,t}r_{βU+β′U}(t)² the diagonal is ≤4m²n². For nonzero βd=β′d′ there are ≤2τ* signed factorizations per value so S≤4m²n²+4mτ*E (use 4, not 2, with both signs).

Step 19 [uses 18] Cauchy gives count ≤√(4m² S Σr²), score ≤n^{o(1)}(H^(3/2)n^(−1/2)+Hn^(−γ/2)). Summing through n^(γ/4−ε) generally or n^(min(1/3,γ/2)−ε) at polynomial height costs o(1). Subtract from Step 06 and use 17 to force Ω_K(n²H₀) triples above the respective H₀.

Step 20 [uses 03,06,16,17] Assume P=o(1). Removing o(n) labels increases avoidance by o(1), relabeling n₀≤n enlarges d. On [M,M+M/(4Kn)] pair H≥4Kn and a short triple relation has |Σ b_i|≤3/4. Thus Π₂=0 and λ=l whenever λ≤Kn. Step 06 (or a direct Σ>2/5 hypothesis on the core) implies a dyadic shell H≤λ<2H carries ≫1/log n score, so the ordered count T with max(|x₁−x₃|,|x₂−x₃|)/g<2H is ≫n²H/log n and ≤16H²√(nE).

Step 21 [uses 20] Original buckets are indexed by g,r mod g,j with x≡r mod g in [4Hgj,4Hg(j+2)), size k≥3. Every counted triple fits using its own g. For diameter ≤n^C let τ=max divisor count to that diameter. Each distinct pair lies in ≤2τ buckets, giving S₂=Σk²≤3τn², S₃≥T. Since |B+B|<16H and nonconstant energy quadruples have a distinct pair, S₄≤16HΣE(B)≤32Hτ(E+3n²) by charging the two trivial types to 2S₂.

Step 22 [uses 21] S₃²≤S₂S₄ gives E+3n²≥(T/H)²H/(96τ² n²). Substitute H≥(T/H)/(16√(nE)) to get (E+3n²)√E≥(T/H)³/(1536τ² n^(5/2)). Since E≥n² this gives E≥n^(7/3−o(1)) and n^(γ/2−o(1))≤H≤n^(1−γ+o(1)) for E=n^(3−γ). For separated blocks require high pairs and confinement of all contributing triples within blocks, then sum indexed buckets. Squares and i(i+p) have n^{o(1)} representations per nonzero difference by factoring out i−j, and Sidon sets have at most one.

Step 23 [uses 04] With x=2509/1500 the first two factorial moments x,x² hold on {1,2,7} with p₇=(x²−2x+2)/30, p₂=x−1−6p₇, p₁=1−p₂−p₇, giving E C₅=22876567/2250000. On {0,1,4} take p₄=x²/12,p₁=x−4p₄. All masses positive, both scores >x³+2/5. This concerns total C₅ only. The pair bound alone at fixed K allows x²+μ/K+o(1), so equality examples suffice.

## New proof DAG | THM_W19A_AFFINE_COUNT

Step 24 [uses 16] Fix 0<γ≤1, δ=γ/100, B>0. Suppose along a sequence E≤n^(3−γ) but T_L≥n^(2−δ)L for some integer 1≤L≤n^B. Then L≥n^(γ/2−δ)/4. Call a triple rich if ≥L n^(−8δ) points of A lie in some 4L consecutive positions of its own step g and residue containing it. We force ≥T_L/2 rich triples.

Step 25 [uses 16,21] **Direct polynomial route.** For any n-set A of integers, n≥3, let τ=max divisor count up to its diameter, W=8L. Take indexed residue windows [Wgj/2,Wg(j+2)/2) as in Step 21 with size k≥3. Then 6T_L≤Σ k³ and Σk²≤3τn². For integer 1≤Q≤L, light windows k<8W/Q contribute ≤24Wτn²/Q to Σk³.

Step 25a [uses 25] In every remaining window partition the W positions for every step u≤⌊W/Q⌋ into residue classes mod u, then groups of Q consecutive positions in each class (last group possibly shorter). There are ≤2W/Q cells per step. Convexity gives ≥(k−4W/Q)³/(2W/Q)²≥k³Q²/(32W²) ordered distinct cell triples per step, using (b)_3≥(b−2)_+³ for each occupancy b. Thus ≥k³Q/(64W) overall. Each has l<Q. A given ordered triple is counted ≤2τ² times globally, since g and gu divide a fixed pair difference, j has ≤2 choices and the cell is unique.

Step 25b [uses 16,20,25a] The heavy sum of cubes is ≤(64W/Q)·2τ²·6T_Q. Consequently T_L/L≤32τ n²/Q+1024τ² T_Q/Q. Choose Q=⌈(n³/E)^(1/4)⌉. Using Step 16 for T_Q (or directly for T_L if L<Q) gives T_L/L≤8224τ² n^(5/4)E^(1/4). Step 20's count T≤6T_{4H} forces E≫_K n³/(τ⁸ log⁴ n), giving n^(3−o(1)) for polynomial diameter by τ=n^{o(1)}. Steps 26–30 instead use only T_L≥n^(2−δ)L and n^(9δ)≤L≤n^B, for any fixed δ,B>0, to dispense with τ.

Step 26 [uses 24] For the diameter-free proof suppose >T_L/2 triples are nonrich. Repeatedly prune any still-present pair in fewer than D₀=L n^(−δ)/4 remaining nonrich triples, removing those triples. Total lost ≤binom(n,2)D₀, so a nonempty family remains. Start a walk at one surviving unordered pair. At each step choose an incident remaining triple, then one of its other two pairs. The ratio of new to old absolute difference is j/i or k/i, where i is the old distance divided by g and j,k the two others divided by g. All three are ≤L and pairwise coprime, k=|i±j| with a fixed ordering of the old endpoints.

Step 27 [uses 26] Fix walk length t>3/δ integral. Given the history with raw numerator U and denominator V (products ≤L^t, initially 1), sort choices by R=gcd(i,U), S=gcd(j,V), T=gcd(k,V), and sign pattern. Only n^{o(1)} classes by divisor bounds. For fixed class there are O(1+L²/(RST)) choices. Indeed distinct primitive (i,j) have distinct slopes, and consecutive determinants are positive multiples of RST by the three congruences and coprimality. Their triangles with the origin have disjoint interiors inside [0,L]². Positions are determined up to bounded orientation choices.

Step 28 [uses 27] Discard RST>L n^(2δ), costing o(D₀). Discard R>L n^(−6δ) as well. For each such divisor R of U there are ≤n^(6δ) possible i, fixing g=old distance/i. All possible third points then lie within L steps on either side of one old endpoint. Since each triple is nonrich this interval contains <L n^(−8δ) points of that residue whenever used. Thus this discard also costs o(D₀).

Step 29 [uses 28] Choose the next pair with numerator a=j or k minimizing gcd(a,V), breaking ties deterministically. Since gcd(i,a)=1, each prime gained divides either i and U or a and V, with valuation bounded by the corresponding gcd. Hence gcd(Ua,Vi)/gcd(U,V)≤R min(S,T)≤√(R·RST)≤L n^(−2δ). At least (D₀/2)^t walks result. At the end there are ≤n² final distances. The reduced ratio is fixed by the endpoints, and the common factor ≤(L n^(−2δ))^t determines both raw products.

Step 30 [uses 29] Each product ≤n^(Bt) has n^{o(1)} ordered t-factorizations for fixed t (≤τ(product)^t). Given the factors there are ≤4 choices per move, from the shared endpoint and direction of the new distance. Thus (L n^(−δ)/8)^t≤n^{2+o(1)}(L n^(−2δ))^t, impossible. This proves Step 24's richness claim.

Step 31 [uses 24,26–30] Put W=8L. For each g≥1, 0≤r<g and integer j take points of A in residue r mod g in [Wgj/2,Wg(j+2)/2), retaining size k≥L n^(−8δ). Taking j=floor(2·first position/(Wg)) for the first integer of the witnessing progression captures all 4L positions, so Σ k³≥T_L/2. For x≠y let m_xy count common retained windows. We claim Σ_{x≠y} m_xy²≤n^(2+16δ+o(1)).

Step 32 [uses 31] Fix x and let G be all retained steps through x, |G|≤nW by a second point. Put f(d)=Σ_{g∈G}1_{d∈g[W]} for positive d, [W]={1,…,W}. Then Σ f²≤|G| W n^{o(1)}. Indeed the Gram matrix M_{gh}=|g[W]∩h[W]| has tr(M^r)≤|G| W^r n^{o(1)} for each fixed integer r≥1. Closed walks choose a start and products ∏u_i=∏v_i with u_i,v_i∈[W], g_i u_i=g_{i+1}v_i fixing all steps. Use the divisor bound for the second factorization. Then Σf²=1ᵀM1≤|G| tr(M^r)^(1/r). The residual |G|^(1/r) costs exponent ≤(1+B)/r+o(1), so send r→∞ after limsup.

Step 33 [uses 32] Each g∈G contributes ≥L n^(−8δ)−1 neighbors. Thus |G| L n^(−8δ)/2≤Σ_{y≠x} f(|x−y|)≤√(2nΣ f²), giving |G|≤n^(1+16δ+o(1))/L. Since m_xy≤2f(|x−y|), this proves Step 31 by summing over x.

Step 34 [uses 25a,31] Set Q=⌈n^(9δ)⌉≤L. In each retained window identify its positions with [W]. For every 1≤u≤⌊W/Q⌋ partition by residue mod u, then into successive groups of Q positions along that residue, allowing shorter ends. At most W/Q+u≤2W/Q cells. For cell sizes b counted in A, Σ(b)_3≥Σ(b−2)_+³≥(k−4W/Q)³/(2W/Q)²≥k³Q²/(32W²) eventually, by convexity and k≥L n^(−8δ).

Step 35 [uses 34] Each cell triple has l<Q since its gcd is a multiple of gu and its span is ≤(Q−1)gu. Summing over u gives ≥k³Q/(64W) ordered occurrences per window, hence ≥n^(2−δ)Q/1024 overall. A fixed ordered triple in a fixed window occurs for ≤n^{o(1)} choices of u, divisors of a nonzero positional difference ≤W. Thus the count is at most n^{o(1)} Σ_{l≤Q} m_xy on ordered triples (x,y,z).

Step 36 [uses 16,33,35] Each ordered pair extends in ≤4Q² ways by the reduced signed ratio (z−x)/(y−x). By Cauchy the upper bound is ≤n^{o(1)}√(6T_Q·4Q²Σ m_xy²)≤n^(2+26δ−γ/4+o(1)), versus ≥n^(2+8δ)/1024. Since 18δ<γ/4 this is impossible. This proves Step 01 uniformly. Subdivision alone recovers the missing exponent.

## Consequences and limits

Step 37 [uses 17,36] For any V with E≤n^(3−γ), all contributing λ≤Kn triples admitting a zero-sum shortest relation have l=λ. Their total score is O_K(n^(−γ/100) log n) by dyadic summation, without P or diameter assumptions. In fact their total Π₃ weight obeys the same bound times n² if h=l≤Kn. Positive-part and signed excess on this support are bounded above by the score.

Step 38 [uses 06,20,37,THM_W15A_PACKING] On the whole short interval Σ≤o(1) under any fixed energy power saving. Even Π₃=o(n²) since all eligible relations there are affine. Therefore P=o(1) forces E≥n^(3−o(1)), also for an n−o(n) short core by removal, with E on the core itself. In fact THM_W15A_PACKING gives an absolute positive liminf on the core for every fixed power saving, transferred back by Step 20. A surplus bounded below by a positive constant (signed or positive-part) on the core alone also forces this energy. This concerns measure. A pure shift already has clearance ≥1/2−1/(8Kn) at t=1/(2M). No inference of positive-density bounded doubling is needed.

Step 39 [uses 06,17,36] Wide-range extension. Assign nonzero integers d_v of magnitude ≤n^{o(1)}. Count surviving triples where some shortest b satisfies Σb_i d_{v_i}=0. Project to Y={v/d_v}, clearing denominators globally. Equal images would give low H. For a dyadic shell H the projected triple has l≤2H max|d_v| by coefficients b_i d_{v_i}. Each image triple has n^{o(1)} lifts. Also |Y|≥n^{1−o(1)}, E(Y)≤(2 max|d_v|)^4 E(V) by fixing four weights and applying Cauchy to scaled pair sums and differences. Step 36 with γ/2 yields total score ≤n^(−γ/200+o(1)). Thus under Π₂=o(n), P=o(1), E≤n^(3−γ), the remaining triples must carry signed excess >2/5−o(1), even after any n^{o(1)} such assignments. For v=d_v M+e_v with 1≤d_v≤n^{o(1)} and |e_v|≤M/(4Kn), every short b obeys |Σb_i d_i|≤3/4, covering all triples under Π₂=o(n).

Step 40 [uses 12–15] Higher positive-part repair. Fix m≥3 and M/(n log n)→∞, M≤α_m n^(m−1). For the same uniform sample from (⌊M/2⌋,M] the pool proof gives trimmed Poisson frequencies and negligible pair deletions (low H count o(n²) and DΣ1/H=o(1)). Score each active ordered m-tuple by 1_{X≤R_m}, masking low H and coincidences. Pair load ≤R_m^(m−2), so discarded mass is o(1). Choose fixed R_m with truncated Poisson factorial moment >2 since x^m>2. The support test costs in expectation ≤m·2^m μ^m(8μ)^(m−1) M/n^(m−1) by M²(16dM)^(m−1) candidates per owner. For small fixed α_m this is <1/2 and swap variance O_m(1/n). Also (n+1)^m>mnM+1. Thus summing the positive part of score minus product of widths over λ≤Kn gives >3/5 w.h.p. No blanket claim for M=O(n).

Step 41 [uses 20] Higher-moment cutoff barrier. Write L=Kn. For ≤9 distinct terms with positive coefficient sum, total negative magnitude ≤4L (one sign has ≤4 entries). A relation would require ≥M from negative offsets, impossible even at equality since four distinct offsets cannot all equal M/(4L). But for n≥27, A=[n], M=(5L−1)n−25L>4Ln, take +L on 1,…,5 and −L on n−4,…,n−1, −(L−1) on n. Sum of coefficients 1, dot product with M+A zero. Thus arity 10 is sharp for this cutoff. At four terms (++−−) detects energy, but general zero-sum coefficients need not be unit.

Step 42 [uses 38,39,41] OPEN_W17B_GENERAL_ENERGY(i) resolved. (ii) remains for relations escaping the weighted zero-sum condition. Random quadratic shot noise rules out deducing energy from unrestricted unsigned counts. No claim of general LRC or of an asymptotic signed quadratic-family computation.
