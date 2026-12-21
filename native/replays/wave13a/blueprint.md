# Wave 13A · audit and proof DAG

Step 01 [uses W11B D1–D4] V nonempty finite positive integers, k=|V|, H=max V. G_d={t: all ||vt||≥d}, L=max feasible d.
  A phase on consecutive integers has clearance d in (0,1/2] if all available v-differences clear d mod 1.
  Jitter ≤w means real unit differences in [α,α+w]. Λ_w is supremal clearance on Z. Use q≥2p≥2 integers.
  Y(a,m) uses integer increments in [a,a+m−1], all v-sums mod q in [p,q−p]. G_a=G_{p/q}∩[a/q,(a+m−1)/q].
  Union always uses a=0,...,q−1 or residue words. Finite case always means finite NONEMPTY. These repair W11B D4,13–14.

Step 02 [uses 01, W11B 1–2 PASS] Write D_n=θ(n+1)−θ(n), d_v(n)=θ(n+v)−θ(n).
  Δd_v(n)=D_{n+v}−D_n. If |Δd_v|<2d then the connected index path stays in one J_v=[j_v+d,j_v+1−d].
  Sufficient: w<2d, or sup|D_{n+v}−D_n|<2d per v, or pointwise |ΔD|<2d/H by summing v terms.

Step 03 [uses 02, W11B 3–5 PASS] Use indices 0 through B=max({H}∪{u+v−gcd(u,v): u<v in V}).
  At any fitting base, adding v mod u+v visits exactly 0,g,...,u+v−g for g=gcd(u,v).
  Steps +v from multiples of g below u and −u to multiples below v give equal sums of u/g terms d_v and v/g terms d_u.
  Thus J_v/v meets J_u/u. For u=v this is tautological. B≤2H−2 for H≥2, sharp walk for H−1,H. Singleton B=H, including H=1.
  Each d_v/v averages unit steps so also meets the unit interval [α,α+w] when imposed, even for negative α.
  The greatest lower endpoint ρ lies in all intervals by pairwise intersection. Then ρ∈G_d. Curvature alone can omit the unit interval.

Step 04 [uses 01–03, W11B 6–8 PASS] Linear phases and 03 give L≤Λ_w≤max(L,w/2), equality to L through w=2L.
  Λ_1=1/χ_c by lifting every circular unit difference into [0,1). Integer m≤2p gives w=(m−1)/q<2p/q, also for wraparound.
  Conversely t∈G_a gives e_n=⌊(n+1)qt⌋−⌊nqt⌋. Each v-sum rounds vqt up or down inside the same integer-ended qJ_v.
  Thus at q=k+1,p=1, a binary window through B, bi-infinite binary feasibility and L≥1/q are equivalent, including k=1.
  Greedy q-coloring on Z follows by finite lookback repetition. Hence inf{w:Λ_w≥1/q} is 0 iff L≥1/q, else in [2/q,k/q].

Step 05 [uses 03–04, W11B 9–10 PASS with units] For m≤2p let I be the intersection in time units for θ with D=e/q.
  Every block mean of length divisible by lcm(V) lies in qI by grouping v-sums for each v. Bounded remainders vanish.
  Thus Rot (pointwise limiting or subsequential block means across words) equals qG_a by 04. Finitely many gap choices ensure closedness.
  Exclude mixing invariant measures across components: V={3},q=2,p=1,a=0,m=2 has slopes 1/3,1 (repeat 001 or 1) but mixture mean 2/3.
  A P-periodic COLOR word lifts to P-periodic increments with sum R divisible by q, hence t=R/(qP)=integer/P.
  Increment period alone need not suffice (constant 1 mod 2). FALSE_W11A_PERIOD lacks this alphabet, checked q=4..18.

Step 06 [uses 03,05, W11B 11 PASS] If G_a finite and e exists then I={ρ}. Choose a binding lower and upper endpoint.
  For distinct speeds u lower,v upper, (v/g)lo_u=(u/g)hi_v. Every summand saturates at every base, giving periods u,v and g.
  Same speed on both sides forces q=2p and period v. Two virtual ends force m=1, constant.
  One virtual end forces an extreme unit average on every binding speed window, hence constant, also if that speed is 1.
  All periods ≤H, hence finitely many words. A period need not be least.

Step 07 [uses 04–05, W11B 12 repaired] An interval in G_a contains rational t1<t2 within a single unit cell b+[0,1] after scaling by q.
  Set x_i=qt_i−b. Gap indices agree by connectedness. Use blocks b+C_i where C_i is the floor-difference word for x_i over its denominator.
  An internal length-v factor has binary sum floor or ceil(vx_i). Across cuts the suffix length l contributes ceil(lx_i),
  full blocks length h contribute hx exactly, and prefix length r contributes floor(rx_j), by integral totals, including slope 0 or 1.
  Thus vx_1−1<S<vx_2+1 even through many cuts, so floor(vx_1)≤S≤ceil(vx_2) including integral endpoints. Add bv to get qJ_v membership.

Step 08 [uses 07] Unequal means forbid commutation (commuting words have equal infinite repeats). With a specified cut at 0, decoding is injective:
  for noncommuting A,B, if neither prefixes the other, decode forwards. Otherwise B=AC after exchange. A,C do not commute.
  Induct on total length for A,C, then group every C with its preceding A. Reverse words to decode backwards. Same proof for finite inputs.
  Variable length does not assert shift conjugacy. AB,BA give equal-length shift blocks. Of 2^n free products ≥2^n/(nM) share a length ≤nM,
  M=max block length, giving h≥log(2)/M by the subshift word-count limit. No decoding claim for arbitrary unmarked tilings.

Step 09 [uses 04–08, W11B 13–14 repaired] Each G_a is a finite union of closed intervals and points. For 2≤m≤2p cells cover a full turn.
  Empty / finite nonempty / positive entropy correspond to L below / equal / above p/q globally: the level maximum is finite mod 1 by nonzero piecewise slopes.
  All-integer lifted union would give infinitely many translates even at equality. Binary core embeds as increments of color words up to q initial choices.

Step 10 [uses 02–09, W11B 16–17] 02 implies square flatness by subtracting fixed j_v from exact differences. THM_W11A_FLAT and OPEN_W11A_BRIDGE
  share the existence target for gcd 1. No conversion preserving an arbitrary flat input's increments is required.
  BARRIER_W11A_CUTOFF follows above 1/4 for 1∈V by lifts in [d,1−d], also at fixed period by averaging. Without 1 this lift bound is unavailable.
  THM_W12C_ARC_FLAT retains prescribed speed arcs with pair lengths summing below 1. Derived arcs here can sum to 2−4d≥1.
  THM_W11A_RIGID concerns the full color shift. U={1,3,4,7} is tight but nongrid, giving a finite binary core and positive full entropy.

Step 11 [uses 04, BARRIER_CHIC_LT_LIN, W11B 15 PASS scoped] U has L=1/5, clique {0,3,4,7}. All five literal witnesses pass.
  For every 1/5≤d≤1/4 repeat (3d,2d,1−2d,1−2d,d,2d,1−2d,1−2d). Width 2d. For v=1,3,4,7 respectively
  the cyclic gap indices at BOTH endpoints are 00000000,11111111,21111222,33333333, so affine interpolation works.
  For W_m of EX_CHIC_LT_LIN, P=2^m, m≥2, L=1/P≤d≤1/4, take θ(n)=n/2+d(⌊2n/P⌋ mod 2). Odd speeds clear 1/2−d or more,
  speeds P/2 mod P toggle the bit and clear d. Thus both families have Λ_w=max(L,min(w/2,1/4)) by 04 and the clique bound.

Step 12 [uses 01,04] Counterexample S={2,3,6,8,10}, L=2/9 (oracle), clique {0,2,8,10} gives d≤1/4.
  At d=2/9 and 1/4 respectively repeat (6,−1,6,−1,6,7,−3,7)/18 and (1,0,1,0,1,2,−1,2)/4.
  Equal cyclic gap indices at both endpoints for each speed (replay) imply interpolation gives width 7d−1 throughout.

Step 13 [uses 12] Exact converse on 0..18. If clearance d0>2/9 has w<7d0−1, decrease to 2/9<d<d0 with w<7d−1.
  All inequalities can now be strict. Place steps in (α,α+7d−1) and reflect and translate steps by integers to center in [0,1/2].
  Since −3/8<α<2/9, l=floor(18α) lies in −7..3, steps inside [l,l+15]/18. Enumerate each speed edge's integer gap j at relaxed clearance >2/9.

Step 14 [uses 13, reproduce.sh enumerate_slab] Newest vertex first. A_ij bounds θ_i−θ_j in units 1/(18·19). Strict speed bounds tighten by one unit:
  every simple cycle with a strict edge originally has positive integral slack in units 1/18, and length ≤19. Thus no negative cycle is introduced.
  Start A=(0), append unit bounds via the last vertex. Branch each new speed v over floors allowed by [−A_v0,A_0v]/(18·19).
  Insert θ_i−θ_j≤c by min(A_ab,A_ai+c+A_jb), rejecting c+A_ji<0. This is shortest-path closure since a new edge suffices once.
  Merging equal matrices loses no branch: floor(A_i,i+v/(18·19)) recovers each j. Slab counts 8,48,48,32,0,32,48,48,0,0,48.

Step 15 [uses 14, reproduce.sh rule_out] For each surviving assignment, bounds on forward/reverse differences are strict affine forms
  α+7d−1,−α on units and j+1−d,−j−d on speeds. Any directed cycle must sum strictly positive.
  Start polygon [2/9,1/4]×[−1,1]. At the sum of positive homogeneous vertex representatives, find a cycle of nonpositive value
  by Bellman–Ford (integer evaluations times 20 minus 1). Replay sums actual cycle coefficients and checks the cut before clipping.
  Retain the closed nonnegative half-plane, reject if maximum ≤0. All 312 branches rejected. Only necessary cuts used.

Step 16 [uses 04,12–15] Λ_w(S)=max(2/9,min((1+w)/7,1/4)) for every w≥0. At w=1/2 this is 2/9<1/4.
  Thus width 2d is necessary above L and can be insufficient. At d=1/4 every lift needs width ≥3/4.

Step 17 [uses 01, W11B 17] Let q=k+1, k≥2. LRC_m asks for proper q-colors with increments in a cyclic interval of m residues.
  Forbidding 0 is feasible iff adding speed 1 preserves q-colorability. V={2,...,q} then needs q+1 colors after addition, yet ⌊n/2⌋ mod q works before it.
  For V=2[1..k] that same coloring works before addition. After addition use c(2j)=j,c(2j+1)=j+2 mod q.

Step 18 [uses 17] Fix 2≤b≤q, s=1+#{v:b divides v}. If bs≤q, color each strand n mod b greedily with s colors,
  using disjoint intervals of size s starting at floor(iq/b), i=0,...,b−1. Cross-strand edges are automatic.
  Unit increments lie in [floor(q/b)−s+1,ceil(q/b)+s−1], length m=2s−1+[b does not divide q]≤k.

Step 19 [uses 18] Sharp for arbitrary independent choices within fixed disjoint size-s palettes. If m<q, the next palette must avoid
  the union of s translates of a forbidden interval of length q−m. This covers ≥min(q,q−m+s−1) by cyclic gaps, so m≥2s−1.
  Indeed spacings g_i between starts give coverage sum_i min(g_i,q−m). If any spacing exceeds q−m the other s−1 terms are at least 1.
  If q=2s then b=2 divides q already. Otherwise equality forces consecutive starts (one unfilled gap, all other spacings 1), then the next palette is the unique full complement.
  Thus each step translates by the same residue, of order b by disjointness and closure. Hence b divides q. Singletons obey the same conclusion.
  In particular b≥3 gives m≤k−1 since q≥3s and nondivisibility implies q≥3s+1.
  This method can fail for every b: T=q!, V=T[1..q−2] plus 1 or qT+1. Each strand contains a (q−1)-clique. Yet t=(T+1)/(qT) clears 1/q.

Step 20 [uses 17] Sharp extension barrier. For either ε=0 (1 absent) or 1 (1 present), every 2≤m≤q−1−ε,
  take a cyclic interval B of m residues excluding 0 when ε=1. Write s for its last element so s−1,s∈B and s+1∉B.
  Calculations of colors are mod q. Take D any multiple of q ≥4q, M=3D+1. Set V=M[1..q−2] plus H=(q−1)M+D if ε=0,
  or plus 1 with H=(q−2)M if ε=1. Both gcds are 1. Construct a legal H-color history forcing D−1 unique moves then none.

Step 21 [uses 04,20] Both have global solutions in {s−1,s}. Let b∈[1,q] represent s, t=(b−(b−1)/M)/q.
  Mt=integer+1/q, Ht for ε=0 has fractional part (q−1−D(b−1)/M)/q≥1/q. For ε=1, 2≤b≤q−1 so t clears 1/q.

Step 22 [uses 20] History on [−H,−1] comprises an extra row E_j=sj (0≤j<D) only when ε=0, then full rows length M read left to right.
  Each column of full rows must have distinct entries; for ε=0 the LAST D columns must also avoid the aligned extra-row entry.
  This suffices for all speed constraints within the history if unit steps lie in B. Speed H has no internal edge when ε=0.

Step 23 [uses 20–22] First D columns are X+sj for 0≤j<D−1 and Z+s(D−1) for the last, with tuples as follows.
  ε=0: h=1, X=(0,2,3,...,q−1), Z changes 2 to 1. Desired last D columns Y+sj, Y=(2,3,...,q−1,1).
  ε=1: h=0, choose r outside B other than s+1, X increasing residues except 0,r−s. Then X starts with 1.
  Z changes 1 to 0. Y drops X's first entry and appends 0. Desired last column Y−s.
  In both cases Y drops X's first entry and appends h. End-to-next-row steps and step to h are s, as is E to X when present.

Step 24 [uses 23] Connect Z−s to Y (ε=0) or Y−s (ε=1). Lift Y in tuple order, adding q after its wrap to get T.
  Z_i≤T_i≤Z_i+2q and both tuples increase with span <q. At times t=1,...,2q use min(Z_i+t,T_i)−s+t(s−1).
  Strict increase persists even across the cyclic seam by extending both tuples periodically with vertical shift q. Steps s−1 or s suffice.
  Of the M−2D+1 or M−D remaining transitions counted FROM Z−s, after these 2q use each B-step once uniformly.
  At least q−1 transitions remain, so uniform s−1 or s steps can correct any final translation. History uses all of B.

Step 25 [uses 22–24] At future j=0,...,D−1 subtract sj. For ε=0 forbidden colors are E_j−sj=0 and the full column except its first entry.
  The sole spare is h until the last move, then 2. Thus steps s are forced until s+1 is required and banned.
  For ε=1 the full column leaves 0,r−s until the last move, then 1,r−s. Relative previous color is −s.
  Thus s is forced over banned r, then both s+1 and r are banned. Even adaptive intervals cannot change after saturation.

Step 26 [uses 20–25] For fixed k,m these failures have delay Ω(H). No fixed lookahead guarantees indefinite extension from every legal history
  admitting that lookahead. At m=q (or q−1 with 1 present, alphabet all nonzero) every history extends forward by greedy.
  This gives the exact threshold for unrestricted forward extension of legal histories with adaptive intervals. Special histories remain possible.
  For m=1 any speed q prevents a solution. On V=[2..q] or [1..q] minus 2, the H=q ramp history dies at once.

Step 27 [uses pinned replay] Pinned native cbe85a81 + W11B b7968173. Original reproduce.sh and verify.py pass C0–4 under optimization.
  C1 (7473 cells, 4395 empty, 1578 finite nonempty, 1500 positive) checks a cycle mean in each nonempty cell.
  C1 pruning retains bi-infinite paths; internal branching in a strongly connected component detects positive entropy. Open-band merging preserves contacts.
  C1 samples m in {1,2,2p}. C2 checks 858340 words, 3007 instances. C3 searches a cycle rather than reading literal data.
  C4 samples finite swaps (no proof of non-Sturmian behavior) and free products. EX_239_240 is mass only. Added checks cover 1243 histories,
  negative/translated cells, internal factors, literal witnesses and finite emptiness, endpoint branches and both full native DAG validations.
  Use these delta files IN PLACE OF W11B against pinned main. Universal LRC_k without 1 and LRC_{k−1} with 1 remain open in general.
