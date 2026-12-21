# Wave 13A · Phase 2 · Wave 13B audit and the speed-relation dual
Step 01 [uses Phase 1 Steps 01–05] V finite nonempty positive, k=|V|, H=max V, ||·|| distance to Z. Same Λ_w,Y,L.
  Normalize θ(0)=0 and shift every unit step by the same integer so α∈[0,1]. Closed constraints on bounded
  coordinates give compactness by diagonal extraction. Thus Λ_w is attained, and so is minimum width for attainable d.
Step 02 [uses 01, W13B 1–2 AUDITED with repairs] Integers Q=cq,P=cp with q≥2p≥2, c≥1 and W=Qw integral.
  For F(n)=floor(Qθ(n)), it is ΔF that belongs to Y. Speed differences round within integer gap endpoints.
  Unit differences lie in [floor(Qα),ceil(Qα)+W], at most W+2 letters, W+1 when Qα integral.
  A grid witness of m letters suffices at w≥(m−1)/Q. All cells empty exclude even Λ_w≥P/Q at w≤(m−2)/Q
  by rounding at the latter budget. This brackets a width threshold, without deciding equality at every rational width.

Step 03 [uses W13B 3–4 AUDITED with repairs] B={v:vt0 integral} nonempty. Any g dividing B with v/g odd on B works.
  σ_g(n)=(-1)^floor(n/g), θ(n)=nt0+dσ_g(n)/2. B moves by integers ±d. Other speeds lose at most d in distance.
  Hence width 2d works through d=min(1/2,min_{v outside B}||vt0||/2), ignoring an empty inner minimum.
  Maximize over admissible t0 for F(V). Candidates mod 1 lie among a/v. Then Λ_w≥min(w/2,F(V)).
Step 04 [uses 03, THM_W11B_JITTER_PLATEAU, BARRIER_W11A_CUTOFF] C. If even speeds all have valuation ν and odd speeds exist,
  take t0=1/2, g=2^ν (possibly smaller than gcd B). F=1/4 since B=V is inadmissible for mixed parity. With only odd or only
  same-valuation even speeds, L=F=1/2 by the common odd quotient and t0=0 for the flip.
  For clearance >1/4 restrict to the gcd strand and apply the audited primitive cutoff, dividing its time by gcd V.
  No 1∈V needed. Thus Λ_w=max(L,min(w/2,1/4)) for w≥0, with a rising segment only if L<1/4.

Step 05 [uses 02–04, W13B 5 AUDITED] D. q=k+1≥4, r=1 distinct even valuation. F_n=floor((qn+σ_g(n))/2).
  Every even v gives qv/2±1. Odd v before rounding gives qv/2 plus 0 or ±1, at least q/2−1≥1 from qZ.
  For even q=2h, unit steps are h+Δσ/2. For odd q=2h+1, even n gives h+1 and odd n gives h+Δσ/2.
  Both flips occur at odd n; g≥2. The span is exactly 2, including q=4. With no even speed use floor(qn/2).
  Hence every pairwise-coprime k-set has LRC_3 for k≥3. D asserts existence, not minimality.
Step 06 [uses 02, W13B 6 AUDITED and strengthened] E. Order even valuations ν_1<...<ν_r, r≥1. Put A=2^(r−1),
  b_i=2^(r−i), θ=n/2+(d/2)Σ b_i σ_{2^ν_i}. At valuation ν_i lower bits stay, bit i flips, higher weights sum b_i−1.
  Absolute perturbation there lies in [d,(2A−1)d]; odd speeds lose ≤(2A−1)d. Both clear d for d≤1/(4A).
  At a unit step the toggled bits form a prefix. All but the highest toggled bit change − to +. The coefficient of d
  therefore ranges from −A to 2A−1, attained at the first lowest-bit flip and full reset. Width (3A−1)d.
  At d=1/q, q≥4A, Step 02 gives m≤(3A−1)+2=3A+1. In fact all toggles start at odd n, Σ b_i σ_i is odd.
  Thus floor(qθ) steps on odd n are floor(q/2) plus that coefficient, on even n ceil(q/2). The lifted span covers 3A consecutive positions
  (counting intervening residues), an improvement by one. The displayed 6,24,3 in P2 agree.

Step 07 [uses 02, Phase 1 Steps 12–16, W13B 7–8] S={2,3,6,8,10} has Λ_w=max(2/9,min((1+w)/7,1/4)).
  At d=1/4 the minimum width is 3/4. T={2,5,6,7,8,10} has L=1/6 and minimum width 3/5 at d=1/5 (Step 14).
  Both have F=1/6 by finite enumeration. Mixed valuations alone do not prove this. Both stated coloring periods check.
  P3 alone excludes only ≤2/5 on T. For d>L, multiplier 2 requires a jump across a gap using opposite extremes,
  and also a globally feasible width-2d phase. A single local jump does not certify that global budget.

Step 08 [uses 01] Speed-relation dual. On 0..N (N≥H), 0≤w≤1, label each forward speed edge i→i+v by j∈{0,...,2v}.
  This suffices by normalization. Upper bounds on forward/reverse differences are j+1−d,−j−d. Add separate unit
  edges with bounds α+w,−α even when 1∈V. For a directed cycle C let P,M count forward,reverse unit edges,
  R count speed edges, and K sum j+1 forward and −j backward over speed traversals. Add counts with multiplicity.
Step 09 [uses 08] Each cycle requires Rd≤K+Pw+(P−M)α. For fixed α this is sufficient over all simple cycles:
  no negative cycle, so shortest distances from an added source supply potentials satisfying all edges.
  Eliminate unrestricted α by keeping balanced simple cycles (P=M) and pairing each positive imbalance with each negative
  in the least positive integer multiplicities canceling imbalance. These pairs compare every lower and upper bound on α.
  Pure unit cycles are automatic. Ignoring α normalization in this test is safe because every output still gives a phase.
Step 10 [uses 08–09] For each labeling J take b_J(w)=min (K+Pw)/R over those balanced tests with R>0.
  Then Λ_w=inf_{N≥H} max_J b_J(w). Indeed a reversed speed pair bounds d≤1/2, linear phases give positive maxima,
  and decreasing window maxima converge to the bi-infinite optimum by recentering, renormalizing and extracting as in 01.
  Each finite bound is piecewise rational affine. For w>1 use Λ_1. Lower witnesses on a fixed branch interpolate affinely.
  Quantitative converse. For integer Q≥2, m=floor(Qw)+1, let G_Q be best periodic Q-grid clearance within m letters.
  If N≥m^(H−1)+H−1, then G_Q≤Λ_w≤max_J b_J(w)≤G_Q+H/Q. Round each step D to
  (ceil(Qα)+floor(Q(D−α)))/Q. Error <1/Q, so every speed loses ≤H/Q. The finite word repeats an (H−1)-state,
  giving a cycle of length ≤m^(H−1) by taking the first repetition. For H=1 the empty state repeats after one step.
  Repeat the increments, then multiply the period by Q for colors. Thus both sides approximate at the SAME width.
  Both finite and infinite optima are H/2-Lipschitz in w by clipping steps symmetrically when reducing width.

Step 11 [uses 09–10] Net signed speed counts λ satisfy λ·V=0. Reversal replaces K by R−K, so
  R(1−2d)+2Pw≥|2K−R|. Every integer speed relation gives a closed speed walk on a sufficiently large window.
  Odd ||λ||_1 gives d≤(1−1/||λ||_1)/2 using its uncancelled walk. The ordered labels retain information lost in λ.
  A consecutive v-gap index jump uses the unit/v rectangle with R=2,P=1,K=1−|Δj|, recovering w≥2d.
Step 12 [uses 11, Phase 1 Steps 12–16] On S's interpolated word starting at 0, the cycle 1,11,5,6,12,9,15,14,4,1
  gives λ_6=1, λ_3=−2, others zero. Both endpoints saturate every arc, (K,P,M,R)=(1,1,1,7), hence 7d≤1+w.
  The bare relation 6=3+3 gives only d≤1/3. Phase 1 excludes the other labelings for w<7d−1 above L.

Step 13 [uses 08–09] On T at d=1/5 suppose width <3/5. Fit steps strictly in (α,α+3/5), adjust center slightly if half-integral, then normalize by
  reflection and integer shifts to [0,1/2). For l=floor(10α)=−3,...,1 use relaxed closed steps [l,l+7]/10.
  Enumerate on 0..24 by Phase 1 Step 14 with closed speed gaps [j+1/5,j+4/5]. Counts 44,44,112,112,0.
Step 14 [uses 13] In fifths set a=5α, bound unit edges strictly by a+3,−a. Each cycle gives ra+s≥0,
  strict if it uses units. From a∈[−5,5] test the midpoint by Bellman–Ford after clearing denominators, multiplying
  by 26 and subtracting 1 per strict edge (simple length ≤25). Replay checks the actual violated cycle and clips a.
  Nonconstant cuts are strict, so a singleton left by them is impossible. All 312 assignments fail.
  Repeat 3120302101203021302033033020 mod 5 (increments); width 3/5, color period 28, verified in reproduce.sh.

Step 15 [uses 05,11, THM_W11B_JITTER_PLATEAU] Any feasible ternary word at d=1/q either has constant gap indices
  per speed and compresses via Helly plus rounding, or a jump forces width 2/q throughout that fixed labeling.
  In D with both speed parities, j_u=(u−1)/2 for odd u, while j_v for even v toggles between v/2−1 and v/2 with σ_g.
  On (u,v) squares the signed sum of forward fractional edge differences has absolute value 1 where σ_g(n+u)≠σ_g(n),
  density ||u/(2g)||·2>0. It is integer and continuous along any collision-free path. Binary words have zero such sums.
  Each edited site meets at most four such squares. Any binary recoloring changes lower density ≥||u/(2g)||/2 of sites.
  Thus no continuous proper deformation of D reaches a binary witness. Universal binary existence remains open.
Step 16 [uses 05, Phase 1 Steps 04–05] On pairwise-coprime {3,4,5,7}, q=5, no time a/8 works and G_{1/5}
  misses [1/5,4/5] (exact interval replay). D has period 8 and alphabet {1,2,3}. Every binary solution needs residue 0
  and cannot have period 8, even though t=1/10 clears 3/10. Neither fixed-period nor fixed-alphabet compression suffices.

Step 17 [uses W13B 9, THM_W11A_RIGID, THM_W11B_CARRY_TRICHOTOMY] Grids give only finite or empty cells for m≤q
  since lifted steps are unique per cell. Strict sets first have entropy at m=2. P4 prints observations; replay explicitly
  verifies first m=3 on all three named tight nongrids. The full nongrid guess remains open.
Step 18 [uses 05] Positive entropy for r=1 and q≥5. In independent blocks of length 2g set z=0 on the first g sites.
  For even q choose z=±1 constant on the second half. For odd q set z=1 there except its first site freely ±1.
  Color by floor(qn/2)+z. Even speeds join zero to nonzero. Odd speeds clear since perturbation ≤2 for q≥6;
  for q=5 even sites use {−1,0,1} and odd sites {2,3}. Even-q steps lie within 1 of q/2.
  Odd-q steps lie within 1 of ceil(q/2): entering at odd n changes z by ±1, leaving by −1, internal rise 2 starts at even n.
  Blocks encode choices injectively, so h≥log(2)/(2g). For tight instances of this class m=3 is first.

Step 19 [uses pinned replay] Replace previous delta files against cbe85a81. Raw W11B and 154431cf W13B also validate separately.
  P1–4 pass. P1 omits B=V in general flips; P2 skips r=0. Phase 2 additions verify endpoints, witnesses and actual cuts.
