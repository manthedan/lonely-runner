# Sprint 9: one probability law against every translated test near a progression

Source: Sprint 9 (27 December 2026). Each step states its claim and names the file and section next to this blueprint that proves it: [resistance.md](../replays/sprint9_translated_law/resistance.md) (R, the proof), [shift.md](../replays/sprint9_translated_law/shift.md) (S, the counting estimate), [tower_review.md](../replays/sprint9_translated_law/tower_review.md) (review of R), [shift_review.md](../replays/sprint9_translated_law/shift_review.md) (review of S), [correction.md](../replays/sprint9_translated_law/correction.md) items 6–7, [orbits_packing.md](../replays/sprint9_translated_law/orbits_packing.md) §7 and [orbits_length.md](../replays/sprint9_translated_law/orbits_length.md) §2. Where a copied file disagrees with a step, the step wins.

## Statements

‖x‖ is the distance to the nearest integer; β(q)=φ(q)/q; log* n is the number of times the natural logarithm must be applied to n to reach a value ≤1.

**THM_S9_SHIFT_COUNT.** Fix 0<c₀<C. (Full rows.) Let n≥3, D≥1 be integers. For each 1≤q<n choose λ_q∈{1,(n−q)/n}; let U_q be uniform on residues mod Dq with gcd(U_q,q)=1 and, independently, Y_q have a density ≤C/λ_q supported in [c₀λ_q,Cλ_q]; t_q=(U_q+Y_q/n)/(Dq). Then for all integers v≥1 and all real θ, Σ_{q<n} Pr(‖v·t_q−θ‖≤1/n) ≤ C'(c₀,C). No independence between rows is assumed. θ is the same for all q. (Short rows.) Fix also c₁>0, C₉≥1 and an integer m≥1. For at most C₉m values q=n−d>3n/4 let F_q be uniform on a set of M_q≥m units mod q inside an interval of positive integers F≤C₉d, F<q, with M_q≥c₁dβ(q) whenever d>n^(1/10); let U_q be uniform on the D lifts mod Dq of the class UF_q≡−1 mod q, and Y_q as above with λ_q=1. The same sum is ≤C''(c₀,C,c₁,C₉). The constants are not computed.

**THM_S9_TRANSLATED_LAW.** There are absolute C,A,α,ξ>0 and n₀ such that for all n≥n₀, every integer D≥1 and every finite set V of distinct positive integers with
 r=|D·[1,n−1]∖V|, s=r−log* n, r≤αn, s≥A, |V|≤n+ξs,
there is one absolutely continuous probability measure μ on ℝ/ℤ with μ{t : ‖vt‖>1/n for all v∈V}=1 and
 sup over positive integers u and real θ of μ{t : ‖ut−θ‖≤1/n} ≤ C/s.  (1)
D, max V and u are unbounded. The constants are existential (proof by contradiction along a sequence). Consequences: radius L/n costs ≤C⌈L⌉/s; any family of nonnegative weights on such tests with total weight ≥1 at almost every strictly safe time has total weight ≥s/C.

## The counting estimate (THM_S9_SHIFT_COUNT)

**Step 1 [elementary]:** Write v/D=p/h reduced, T=(p/h)λ_q/q, W=q(1+T), a₀=gcd(p,q), b=q/a₀. Rows with h≥n cost ≤2/n+1/h each; rows with T≥n cost O(1/n+1/T) each; both total O(1). On the rest a hit needs an integer r with |r−hqθ|≤C₁hW/n and gcd(q,r)=a₀, each of weight ≤C₂a₀/(hWβ(b)). Proof: S §3.

**Step 2 [elementary]:** (One rational direction.) With δ=1/50, terms with hb(1+T)≤n^δ all have r/(hq) equal to one rational α; then b is fixed, 1+T≍1+|n(θ−α)|, and the integers A=p/a₀ lie in two intervals of length O(hbJ); total O(1). Proof: S §4. This is the only place where θ may select a coarse residue.

**Step 3 [elementary]:** (Other directions.) Group W dyadically and place (q,r−hqθ) in a box M×H; choose a shortest primitive lattice vector and a unimodular completion, coordinates (x,y) with y in an interval of length O(Z), a₀=gcd(x,y). The line y=0 costs o(1). On a line y≠0, Σ a₀/β(q) ≤C₆Xβ(P/a)/β(|y|)+a₀n^(o(1)), and the short-interval average of f_P(y)=β(|y|)^(−1)Σ_{a|gcd(P,|y|)}β(P/a) over length O(Z) is O((1+Z)B^(1/4)). Summing gives O(M/n) per centered box and O(B^(−3/4)) per translated box, geometric in the dyadic index. This proves the full-row bound. Proof: S §§5–11; shift_review.md items 2–10.

**Step 4 [elementary]:** (Short rows.) For a given r there is one residue of F mod b, hence O(1+d/b) choices; the term 1 costs O(1/M_q) per row, O(1) in total over ≤C₉m rows; for d>n^(1/10) the term d/b is bounded by Step 3 through M_q≥c₁dβ(q); for d≤n^(1/10) the remaining rows force one fixed (A,q). Proof: S §§12–14; shift_review.md item 11.

## The law (THM_S9_TRANSLATED_LAW)

Argue by contradiction: n→∞, s→∞, r=o(n), |V|≤n+o(s), and every candidate law violates (1) with C=C_n→∞. A hole is q=n−d∈[1,n−1] with Dq∉V. The ≤r+o(s) insertions (members of V outside D[1,n−1]) are p/h in units of D, reduced, h|D.

**Step 5 [elementary]:** (Trials. *Correction applied*: the lower bound Y>d/(2n) is part of the definition, correction.md items 6–7.) At a hole take t=(U+Y/n)/(Dq) with UF≡−1 mod q for a unit F∈[d,n), all D lifts of U, and d/(2n)<Y<1, FY<d, and Y>1/2 when q<n/2. Then ‖Djt‖>1/n for every 1≤j<n, j≠q. An insertion hits (closed) only if pU≡−e mod hq and |pY−ne|≤hq for an integer e. If the Y-window has positive lower end and length comparable to its upper end J, the events e≠0 cost O(q/n) of raw mass (summed over the tested F) per insertion. Proof: R §§3–4; tower_review.md item 3 (explicit constant 38q/n); orbits_packing.md §7.

**Step 6 [elementary]:** (Central hits, pairing.) Pair a hole q with the least integral insertion kq with kd<n/2 (injective, k≥2, d<n/4). Let u₀ be the number of unpaired holes. For nonintegral insertions e=0 needs p=lq, ld<2hn, h|U (this is where Y>d/(2n) is used). With H_q the sum of 1/h over these, ΣH_q≤2u₀+o(s), and for each F the fraction of lifts avoiding all of them is ≥exp(−2H_q) (decreasing events on independent prime coordinates are positively correlated). Proof: R §5; tower_review.md item 4.

**Step 7 [uses THM_S9_SHIFT_COUNT]:** (How rows give a law.) If ≥c·s holes admit trials (full rows with F in a fixed positive fraction of the units, or short rows as in the card) of which a fixed positive fraction survives all of V, take ⌈c's⌉ of them with equal weights, each conditioned on survival. The rows are fixed before u,θ; conditioning costs a bounded factor per row; THM_S9_SHIFT_COUNT bounds the sum over rows for each fixed (u,θ); so the mixture satisfies (1) with a fixed C, a contradiction. It is absolutely continuous and lives on strict safety. Proof: R §6; tower_review.md item 5.

**Step 8 [uses THM_S9_SHIFT_COUNT]:** u₀=o(s). If u₀≥εs, a fixed fraction of unpaired holes have H_q≤4 and β(q)≥C₀r/n (Σ_{q≤n}β(q)^(−2)≪n). Full trials: q≤n/3 with all units F and 1/2<Y<2/3; q>n/3 with R₀=max(2d,n/2), d≤F<3R₀/4, d/R₀<Y<4d/(3R₀). No integral insertion hits centrally, ≥exp(−8) survive Step 6, and Step 5 loses O(rq/n) of ≫qβ(q). Step 7 applies. Proof: R §7; tower_review.md item 6; orbits_length.md §2.

**Step 9 [elementary]:** (Ordered prefix.) Keep the paired holes with H_q≤1, ordered by increasing gap d_j; there are m=r−o(s). On trials with F<n/2 at row j no later assigned insertion k'(n−d'), d'>d_j, can hit. So for i≥s/4 and j≤i at most i+o(s) insertions matter. Proof: R §8; tower_review.md item 7.

**Step 10 [uses LEM_PREFIX_SIEVE, THM_S9_SHIFT_COUNT]:** d_i>T_i=exp((log i)^4) for every i≥s/4 (large n). If d_i≤T_i: the i denominators q_j lie in an interval of length T_i, so the sieve card applies with Y=(log i)^8 and any fixed K≥2. First, with a=min(k_j,K), d_j<F<3ad_j/4, 1/a<Y<4/(3a), Step 7 forces min(k_j,K)d_j≤C₁·i·b(q_j) outside o_K(i) rows; hence all but O(i/K)+o_K(i) rows have k_j≤K and k_jd_j≤C₁Ki. Then, for B fixed and K large after B, the rows with i/2≤d_j≪_B i, b(q_j)≤B, with d_j<F<5d_j/4, gcd(F,q_jK!)=1, 2/3<Y<3/4, are hit by no regular prefix insertion (eF=k'(d_j−d') would be an equality with 0<e<k', k'|e) and by O(i/K)+o_K(i) others; Step 7 applies. Proof: R §§9–12; tower_review.md items 8–10.

**Step 11 [uses LEM_SHELL_TOWER, THM_S9_SHIFT_COUNT]:** For i≥s/4 call i productive if (d_i,5d_i/4) has >C₂i units mod q_i. Productive indices give short rows with constant survival (for d_i>n^(1/10) there are ≫d_iβ(q_i) units), so by Step 7 they number o(s). Consecutive non-productive indices i<i' satisfy the hypotheses of the shell card (exp((log i)^4)<d_i<d_{i'}<n, O(i) coprime integers in each window), so log d_{i'}>exp(√(log d_i)/2). At most log* n+O(1) such indices exist, but there are ≥r−o(s)−s/4−O(1)=log* n+3s/4−o(s)−O(1). Contradiction; (1) holds. Proof: R §§13–15; tower_review.md items 11–12 (which also reprove the shell step from the prime number theorem; not needed given the card).

**Step 12 [elementary]:** Covering a closed arc of radius L/n by ⌈L⌉ arcs of radius 1/n and integrating (1) against the weights gives the two consequences. Proof: R §1; tower_review.md item 2.

## Scope

μ is a mixture of conditioned trial laws; it is in general **not** normalized length on the strictly safe set, and nothing is claimed for that measure. Tests have positive integer frequency. The hypotheses are those of THM_QUADRATIC_ISOLATION (which gives only length ≫(s/n)², hence O(n/s²) in (1) for normalized length); nothing is said about lists far from a progression. Not packaged: the sharpness family and applications in the sprint's Consequences note, the reviewer's extension to real inputs and tests, and the real-frequency draft; the last two are unreviewed.
