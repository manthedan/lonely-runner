# Phase 5/12 · A fixed cutoff or an almost cover on progressions

**Step 1 [problem].** V has 1 to N distinct positive integer speeds, no height bound. Use uniform time t on the circle, strict safe length p_N(V) at 1/N, the least original speed at each lifted rational center n/v, winning fractions ω_v, and M(U)=2Σ_{v∈U}ω_v/N. Hits mean |vt−n|≤1/N. The least speed covers every other interval at its center. Its mask excludes multiples of v/gcd(v,w) for each smaller w, hence is gcd-downward. E counts ordered equal pair sums. A tight list is covered up to εN exceptions by boundedly many integer generalized progressions of bounded rank and volume O(N) for every fixed ε>0, with bounds depending on ε. All limits allow extraction.

**Step 2 [actual test, OPEN_FIXED_CUTOFF_TRIPLES for comparison].** For W⊂V with z=2|W|/N−1>0 use exactly OBJ_FULL_CUTOFF_TRIPLES:

    Σ_{v∈W} min(vx,1) = Nz/5,   Δ=2x/N,   b_v=(1−vx)₊,   r=1+3z/5.

The solution is unique by strict increase to saturation. Count Z intervals won in V by labels in W that cover t and t+Δ in the **same lift**. Equivalently test |v(t+Δ/2)−n|≤b_v/N, ignoring null endpoints. Let D be the full distinct hit count of V at this midpoint, at radius 1/N. Define

    B_K(V,W)=E[(Z)₃ 1_{D≤K}],    (n)_j=n(n−1)…(n−j+1).

No re-election. B_K(V,W)≤T_K(W) of the question. Indeed each counted center still wins in W at the shorter width, and the full count on W is ≤D. For V=W equality holds. The mean h=E Z may be strictly below r.

**Step 3 [result].** There are absolute K integral and ξ>0 with these properties as N→∞.
* For every almost cover p_N(V)→0 split as V=G⊔W with G tight and E(W)=o(N³), if liminf p_N(G)>0 then liminf z≥ξ and liminf (B_K(V,W)−r³)≥3/200.
* The same assertion holds with G tight just on ordinary translates and W sparse on all translates of length O(N), without the energy bound. Here T_K(W) need not be a test on a low-energy list.
* It holds with G empty, W=V, under just sup_g M(V∩g[1,CN])→0 for each fixed C. This tests the **entire original V**.
* Consequently a yes answer to OPEN_FIXED_CUTOFF_TRIPLES would force p_N(G)→0 in every first-kind split. Even the upper bound r³+1/100+o(1) at this one K suffices. This implication neither assumes nor proves that upper bound.

**Step 4 [finite dichotomy].** For some absolute σ>0,D₀>1 and each τ>0 there are C integral, δ>0 such that for large N, if p_N(V)≤δ, at least one of the following holds.
1. A centered integer grid g[1,CN] contains ≥δN labels with ω_v≥δ. Some union U of ≤C generalized progressions of rank ≤C and volume ≤CN each has p_N(V∩U)≤τ and M(V∩U∩[b/D₀,D₀b])>1+σ at every ordinary median b of V.
2. Some W⊂V has z≥ξ/2, E(W)≤τN³ and B_K(V,W)>r³+1/100.

The grid and the union may differ. Volume is the product of integral side lengths. Thus failure of both tests certifies p_N(V)>δ, without an input time. In particular, if centered grid membership and every such low-energy score are small, no assumption on total energy is needed. These constants are ineffective.

**Step 5 [pair interface, THM_PROGRESSION_PARTS_INPUT, THM_ALL_COLORS, THM_AFFINE_PAIRS, THM_AFFINE_SCALE_CUT Step 3, INPUT_DISTINCT_UI].** Use uniform time modulo N! for observations, equivalent on the tested circle. In the first split, condition in joint limits on finitely many G raw hit bits at the base, also for any restrictions of G and fixed radii. Counts on W in deterministic bounded intervals of N(vt−n) with the original masks have unchanged means and distinct-center ordered second moments equal to products of means. Indeed approximate G at each fixed tolerance by the merged noncomparable presentations of Progression Parts, marking selected indices per rational layer, recording integral conditions by finite levels. Every fixed rational window has O(N) pair sums, since the normalized boxes have shrinking mesh and only boundedly many layers and denominators. Cauchy then gives o(N) labels of W there. All Colors Steps 1–3,12 apply. In the second split use Affine Pairs instead, after reducing finitely many translates to independent offsets as in Affine Scale Cut Step 3. Errors in finitely many bits are O(tolerance) by total raw lengths. The enclosing distinct-center count has uniformly integrable square by INPUT_DISTINCT_UI at every fixed radius. Thus the errors vanish also in moment tests. This argument requires no independence of marked higher-rank classes.

**Step 6 [third case, THM_RETAINED_PAIRS Steps 1–2].** Without G the same unconditioned identities follow from weighted centered sparsity. For clarity, write g=gcd(v,w), A=vw/g, H=max(v,w)/g. A fixed pair of scaled-error intervals in [−L,L] gives a trapezoid of overlap against center separation, supported in |s|≤X=2(L+1)/(N min(v,w)), of variation plus supremum O_L(1/(N max(v,w))). Signed separations n/A each have g representatives before masking. Omit n=0, preserving just distinct centers. The determinant prefix discrepancy at T₀=AX∈[H/N,A] for large N also holds for negative n by sign symmetry. Partial summation costs O_L(E_{vw}/N²), summed o(1) by the theorem. The main term is gAω_vω_w times the product of the two time lengths. This includes equal labels. Uniform integrability in Step 5 passes the identities to limits.

**Step 7 [first gap, THM_GAIN55].** Extract all raw and winning masses. On the positive-probability G miss, the full original W count C₀ is ≥1 almost surely by coverage. Its conditional mean m and second falling factorial m² satisfy 1≤m≤1+z by Steps 5–6. Equality m=1 is impossible since the count would be identically one. In particular lim |G|/N<1/2, so the G miss has an absolute lower bound 10^−14 by Gain55, using N≥400|G|/211 eventually (zero or one label is immediate). Thus z≥ξ>0 absolutely. Otherwise, across such limiting examples the conditional C₀ tend to one in probability, but their squares are uniformly integrable. Indeed the uniform square tails of INPUT_DISTINCT_UI pass to the limiting integer laws by nonnegative truncation and conditioning costs a bounded factor. This contradicts m²→1 for the second falling factorial.

**Step 8 [THM_W56B_BANDS Steps 3–4,9–11,18].** Some band of fixed endpoint ratio D₀ carries >1+2σ original mass, for absolute σ>0. This band has >N/2 labels so lies in [b/D₀,D₀b] at every ordinary median b. Extract raw and winning measures of v/b on [0,∞] separately on G,W. Choose R→∞ slowly through continuity cuts so [b/R,Rb] realizes the finite positive masses, both tails realize the end atoms, and (Rb,R²b] has o(N) labels. The prefix v≤Rb still almost covers. Its miss set has O(NRb) boundary points. Winners above R²b cover at most their mass times that miss probability plus o(1) by the cited averaging proof, since NRb=o(N min v_fast). Their mass is ≤1−2σ and the intervening cost is o(1). An empty fast tail costs nothing. Prefix winners are unchanged.

**Step 9 [7–8].** The middle W mass on [b/R,Rb] is at least z+2σ in the limit since 2|G|/N≤1−z. Hence NbΔ is bounded, even if W has a far faster tail. Indeed the raw loss on W is

    (2/N)Σ_{v∈W}min(NvΔ/2,1)=2z/5,

and already saturating the fixed band would cost more. Retain **all** W in Z at the actual Δ, but use only the prefix in Step 8 for coverage. In joint limits let e_i be the prefix G hit bit at time t+iΔ/J, i integral, J fixed positive. Let F={e₀=0}, p=Pr(F)≥z. The law of the bits is stationary. Steps 5–6 give E[Z|F]=h, E[(Z)₂|F]=h² with h≤r since its tests at t are [−1,1−NvΔ] or empty, always bounded, including on fast labels.

**Step 10 [shifted interface, THM_SPARSE_MEDIAN proof Steps 5–6].** The identities of Steps 5–6 apply to bounded scaled-error tests given the whole bit sequence. For finitely many bits first restrict the prefix G to v≤Cb, losing arbitrarily little raw mass as C increases. On each positive-density layer of the finite approximation, v/b is affine in the normalized horizontal coordinates with bounded coefficients. Otherwise a slab of shrinking width in a fixed box of shrinking mesh would contain positive relative mass. The slope bound then bounds the constant. Take coefficient limits and read each shifted bit by a bounded window since NbΔ is bounded. Exclude the zero column, use ordinary vertical intensity for null boundaries, then restore exceptions by Step 5. For rank one this also follows by spacing. Extend by finite cylinders. Prefix W hit, departure and arrival tests at any fixed mesh indices follow by the same upper speed cutoff and the uniform square tails at each time. This checks the shifted argument independently of the no-grid hypothesis of Sparse Median.

**Step 11 [9–10, THM_SPARSE_MEDIAN proof Steps 9–11].** In the prefix W let r_i be limiting expected initial intervals lost by mesh time i≥0, equivalently the expected arrivals present then but absent initially. It is the limit of Σ(2ω_v/N) min(iNvΔ/(2J),1) there. Thus r₀=0, d_i=r_i−r_{i−1}≥0 decrease, r_J≤2z/5, and d₁→0 as J→∞ by upper tightness and Step 9. Take joint limits at all fixed meshes. Initial departures at i and arrivals at l≥i are disjoint tests on one real interval, so the expected product given the bits is d_i r_l.
On F∩{Z=0} some prefix W hit initially but all initial intervals have departed by J. At the first zero bit n(i) at or after the last departure step i, there must be an arrival by prefix coverage. On F all n(i) are finite almost surely by recurrence. Union bound and Step 10, dropping the last-departure restriction, give

    Pr(F,Z=0) ≤ Σ_{i=1}^J d_i E[1_F r_{n(i)}].

These are statements of a countable discrete joint law, with no conditioning on a zero-probability bit pattern. If π_l is the probability a run of l ones starts at a given site, the run at i on F has age at most i. Hence E[1_F(n(i)−i)]≤Σ_l π_l l min(l,i)≤i(1−p). By concavity i d_i≤r_i and r_{n(i)}≤r_i+d_i(n(i)−i). The sum is ≤Σ d_i r_i=(r_J²+Σ d_i²)/2. Sending J→∞ gives

    Pr(F,Z=0) ≤ 2z²/25.

**Step 12 [integer polynomial].** For z≥2/5, use (n−1)(n−4)(n−5)≥0 for positive integers, with value −20 at zero. Thus

    E[(Z)₃ 1_F] ≥ p(7h²−20h+20)−8z²/5 ≥ 40z/7−8z²/5.

Subtracting r³ leaves a concave polynomial whose minimum at the two ends of [2/5,1] is 16/875. There is no need for h to approach r.

**Step 13 [small z].** For 0<z≤2/5, conditional Cauchy with weight (Z−1)₊ gives h⁴≤(E[(Z)₃|F]+2h²)(h−1+2z²/(25p)). Here h>0 since by Step 11 the conditional void is ≤2z/25. Hence A=h−1+2z/25>0 and

    E[(Z)₃ 1_F] ≥ z(h⁴/A−2h²).

Indeed p≥z and h²−2A=(h−1)²+1−4z/25>0. The bound decreases with h since 4A−h≤−1+53z/25<0. At h=r it exceeds r³ by r²(8/17−71z/85+9z²/17)≥58/425. Infinite third moments are allowed in both steps.

**Step 14 [uniform cutoff].** Z≤D and the limiting D² have uniform tails across examples by INPUT_DISTINCT_UI. There is one K for which every limiting law above has E[(Z)₃ 1_{D≤K}]>r³+3/200. Otherwise extract a limit of failing laws at K→∞, including F,D,Z,h,z,p. All constraints of Steps 7,9,11 used in Steps 12–13 persist by discreteness, uniform square tails and z≥ξ. Every fixed cutoff then fails weakly, contradicting Steps 12–13 by monotone convergence. Pass back at this fixed K by bounded discrete convergence. This proves Step 3. It does not assert uniform integrability of cubes.

**Step 15 [4, THM_PROGRESSION_PARTS_INPUT].** If Step 4 fails at fixed τ, extract failures with δ↓0, C,N→∞ and split by Progression Parts. If G misses a positive limiting fraction Step 3 contradicts failure of option 2. Otherwise G itself almost covers. Its internal winning mass suppressed by W tends to zero. Indeed at radius α/N, 0<α<1 fixed, each such suppressed hit injects into an original W winning hit at the same center on the event G hits. Step 5 bounds the limiting expected count by α M(W)·2α≤4α², whereas the suppressed mass scales exactly by α. Send α↓0. Deleting G labels with ω_v<δ therefore costs o(1) internally. This remaining tight almost cover gives the centered grid by Progression Parts. Apply Step 8 to G internally. Its majority band still contains every median of V. Approximate G by a fixed union leaving ≤εN exceptions with 2ε<min(τ,σ), then transfer the band mass by the suppression bound. Both requirements of option 1 follow, a contradiction.

**Step 16 [limits].** The external drafts, the target under review and the open upper bound are not inputs. A single covering chart does not follow from the tight branch. The strongest unresolved issue is a bound on the full-count-truncated cubic on the relevant low-energy lists. The explicit margin here is compatible with the pair-law obstruction BARRIER_S10_PAIR_MEASURES. The positive-energy examples BARRIER_FIXED_CUTOFF_DENSITY cannot replace the varying-energy hypothesis.
