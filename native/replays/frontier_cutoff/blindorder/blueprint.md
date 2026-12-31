# Phase 8/12 · THM_FRONTIER_SORTED_CUTOFF · independent conditional reconstruction

Step 1 [scope and dependencies]. Use the first record of the blind packet as target, with N the radius denominator and 1 ≤ |V| ≤ N.
This is an AI derivation conditional on the later records, with no claim promotion or review of the source proof.
The direct non-base theorem input is THM_CUTOFF_OR_TIGHT, only its two liminf assertions under (i).
Use THM_PROGRESSION_PARTS_INPUT and THM_GAIN55 as stated, and OBJ_FULL_CUTOFF_TRIPLES and OBJ_ORIGINAL_MIDPOINT_TEST including W=V.
The latter midpoint definition and THM_CUTOFF_OR_TIGHT are stipulated here. No inference is made about their independent assurance.

Step 2 [strict safe length]. For any A,B ⊆ V, p_N(B) ≤ p_N(A) + 2|A ∖ B|/N.
Indeed escaping B but failing A requires a closed bad event from A ∖ B, each of measure 2/N for N≥2.
Take p_N(∅)=1. Equality points at radius 1/N can be discarded in integrations, being a finite set for each list.

Step 3 [THM_PROGRESSION_PARTS_INPUT]. From any sequence with N→∞ and p_N(V)→0, extract V=G ⊔ W,
G tight and E(W)=o(N³), then extract again so p_N(G)→g in [0,1]. Use ordered pair-sum energy E throughout.
The next steps hold on every such extraction. Degrees always count triples in the original V.

Step 4 [3, tight part]. For every vanishing threshold h_N≥0, |G ∖ H_{h_N}|=o(N).
Otherwise at least εN such labels occur infinitely often, for some ε>0. At tolerance ε/2 use M≥1 progressions
of ranks ≤R, volumes ≤CN, with M,R,C fixed. One contains a set A of at least εN/(2M) such labels.
Doubling the parameter box gives |A+A|≤2^R CN even for non-injective presentations. Thus
|A|⁴/(2^R CN) ≤ E(A) ≤ N² Σ_{v∈A} d(v) ≤ h_N N³,
by Cauchy–Schwarz and restriction of the triples to A. This contradicts h_N→0.

Step 5 [3, small-energy part]. Let f_{A,B}(s) count ordered sums a+b=s and g_A(u) count ordered differences a−a'=u.
Then ‖f_{W,V}‖₂² = Σ_u g_W(u)g_V(u) ≤ (E(W)E(V))^{1/2}, since Σ g_A²=E(A) by rearrangement.
So N² Σ_{v∈W} d(v) = Σ_s f_{W,V}(s) f_{V,V}(s) ≤ E(W)^{1/4} E(V)^{3/4}=o(N³), as E(V)≤N³.
Set q_N=N⁻¹Σ_{v∈W}d(v), h_N=√q_N+1/N. At most Nq_N/h_N=o(N) labels of W have d≥h_N.
By Step 4, L=V ∖ H_{h_N} satisfies |L △ W|=o(N). With s=|L| it is precisely U_s, since d=h_N is excluded.
Any ties inside this prefix use the prescribed increasing speed order.

Step 6 [2–4, THM_GAIN55, g=0]. Eventually k=|G|≥2 by Step 2. If k≤211N/400 then N≥400k/211,
hence p_N(G)≥p_{400k/211}(G)>10⁻¹⁴, including equality of the denominators. Eventually k>211N/400.
For every a_N≥0 tending to zero, Steps 2 and 4 yield p_N(H_{a_N})→0 and liminf |H_{a_N}|/N≥211/400>51/100.
Consequently liminf d*>0. Otherwise on a further subsequence take a_N=d*+1/N→0.
The descending rank ⌊N/2⌋+1, padded if needed, forces |H_{a_N}|≤⌊N/2⌋, a contradiction.

Step 7 [OBJ_FULL_CUTOFF_TRIPLES, OBJ_ORIGINAL_MIDPOINT_TEST]. For N≥5 and N/2<|A|,|B|≤|V| with A,B⊆V,
put e=|A △ B|. Extend each raw weight vector b^A,b^B by zeros on missing labels.
The defining loss is strictly between 0 and |A|, and the piecewise linear loss function is continuous and strictly increasing
until all terms saturate, so x_A is unique. Σ b^A=(3|A|+N)/5 and r_A=2Σ b^A/N≤8/5, and likewise for B.
On A∩B the differences b^A−b^B have a common weak sign by comparison of x_A,x_B, including v x_A=1.
Their absolute sum there is thus ≤3e/5 + e by subtracting the off-intersection contributions. Hence ‖b^A−b^B‖₁≤13e/5.

Step 8 [7, midpoint continuity]. Keep V fixed. The full count D and the winning labels at each center do not change.
For each speed v, the two shortened events are nested and differ on measure 2|b^A_v−b^B_v|/N before restricting to won centers.
Restricting cannot increase this measure, so E|Z_A−Z_B|≤2‖b^A−b^B‖₁/N. On D≤K both counts are integers in [0,K].
The increment of (z)₃ is 3z(z−1)≤3K² there. Thus |B_K(V,A)−B_K(V,B)|≤(78/5)K²e/N.
For A=V the elected least speed realizes the largest shortened time radius (1/v−x_A)₊/N at each center,
including zero radii. This gives B_K(V,V)=T_K(V), so this endpoint needs no exception.
Also |r_A³−r_B³|≤3(8/5)²(6/5)e/N<10e/N for e>0, and it vanishes for e=0.
Writing F(A)=B_K(V,A)−r_A³, we have |F(A)−F(B)|≤C e/N with C=16K²+10 at every height.

Step 9 [THM_CUTOFF_OR_TIGHT, 3, 5, g>0]. Fix the absolute constants K₀,ξ of that premise once for all sequences,
K=⌈K₀⌉≥4 (the integrand is nonnegative, so raising the cutoff preserves lower bounds), C as in Step 8,
η=min(ξ/8,1/(400C)), J=⌈2/η⌉≥4. These choices apply also in the finite assertion.
For g>0 the extracted partition meets (i), including if G is empty. Thus liminf |W|/N≥1/2+ξ/2
and liminf F(W)≥3/200, with W in the midpoint domain eventually.
By Step 5 eventually s/N>1/2+3η. Fewer than N/2 labels are outside L, so d*≤h_N→0.

Step 10 [5, 8–9]. Take the closed interval I_N=[s/N−η,s/N] inside [1/2+η,|V|/N].
For j_N=⌊J(s/N−η)⌋+1, j_N/J is in its interior since 1/J≤η/2.
Simultaneously for EVERY t∈I_N, ℓ=⌊tN⌋ satisfies ℓ/N>1/2+η for N>1/η and ℓ≤s, including the upper endpoint.
Then U_ℓ⊆L, max_{v∈U_ℓ}d(v)<h_N and |U_ℓ △ W|≤|L △ W|+ηN+1. Therefore
liminf_N inf_{t∈I_N} F(U_{⌊tN⌋}) ≥ 3/200−Cη ≥ 1/80 > 1/100.

Step 11 [3, 6, 9–10, finite quantifiers]. With J,K,η fixed, suppose some τ>0 defeats every a,δ>0.
Taking a=δ=1/n for n=1,2,… choose strictly increasing N_n and lists with p_{N_n}(V)≤1/n failing both alternatives.
Apply Step 3. If g=0 then Step 6 at the chosen thresholds gives both first-alternative inequalities eventually.
If g>0 then Step 10 supplies the second alternative eventually, since h_N→0 and the excess bound is strictly separated.
Both are contradictions, yielding the required a,δ and a sufficiently large N threshold uniform over V.

Step 12 [3, 6, 9–10, sequential quantifiers]. If p_N(V)→0 and d*→0, Step 6 precludes g=0.
Pass to a subsequence with j_N=j fixed among finitely many choices. For ℓ=⌊jN/J⌋, Step 10 gives
liminf ℓ/N≥1/2+η/2, max degree→0 and liminf F(U_ℓ)≥1/80>1/100.
If p_N(V)→0 and liminf d*>0, fix any a_N↓0. A subsequence with p_N(H_{a_N}) bounded below by a positive constant
would admit Step 3 again. Step 9 precludes g>0 and Step 6 contradicts that lower bound. This proves convergence on the original sequence.

Step 13 [stress assessment]. No counterexample or residual logical gap found conditional on the supplied premises.
The key objection to a shortcut is that deleting a fixed fraction of W may leave a non-tight complement.
The cutoff premise need only apply to the unmodified split. Steps 7–10 pay for the whole interval without reapplying it.
The exact replay tests finite implications, including tied ranks, strict equality, saturation and nontrivial cutoff effects.
A 64-label mixed-height control checks degrees and weights only. The 8-label test at K=8 computes B exactly even with speed 2^1024.
There D≤8 automatically and the largest speed has weight zero, so one can skip its centers while retaining the other original weights.
The nonzero moments agree with a direct sweep for largest speed 256. No finite test establishes the liminf premises.
