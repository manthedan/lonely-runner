Step 1 [uses OBJ_L_V, Wave 11C OPEN_CHI3_GE_THIRD]: **PROVED.** For every nonempty finite V ⊂ ℤ_{>0}, χ(G(ℤ,V)) ≤ 3 iff L(V) = max_t min_{v∈V} ‖vt‖ ≥ 1/3. Here ‖x‖ is distance to ℤ and the graph joins n to n+v. Step 11 gives sharpness at every size k ≥ 2.

Step 2 [uses PROTOCOL.md, oracle.py]: Replayed the 24246bd oracle (EX_239_240 mass only). For every 2 ≤ P ≤ 35, encode nonempty symmetric R ⊂ (ℤ/P)∖{0} by its members ≤ P/2. Mark all subsets of each {r : 3 min(ar mod P, −ar mod P) ≥ P}, 1 ≤ a ≤ P/2. Of 524250 masks, 11039 were marked. Each unmarked mask contains a minimal unmarked one. Exact three-color backtracking with singleton propagation rejected all 1773 minimal ones.

Step 3 [uses Step 2, reproduce.sh]: For any ternary word f of length P let R(f) = {1 ≤ r < P : ∀x, f(x+r) ≠ f(x)} with cyclic indexing. It is symmetric. Enumerated all 82400 words with R(f) nonempty up to color permutations for 2 ≤ P ≤ 14. Sampled 3400 more by coloring cycles of one distance for 2 ≤ P ≤ 35. Of those, 2968 are outside all relabelings of ⌊3((ax+b) mod P)/P⌋ and 1098 have gcd(P,R(f)) > 1. Including solver words, oracle.exact_L checked 462 distinct (P,R(f)) on half representatives and on one and three full periods. No failures, 40 full-period optima equal 1/3.

Step 4 [uses OBJ_CHI3_COMPONENT_MEAN]: Fix P ≥ 2, a nonempty symmetric R ⊆ R(f), g = gcd(P,R), H = gℤ/Pℤ, h = P/g. Work only on H, the component of 0. For r ∈ R and x ∈ H let d_r(x) = (f(x+r)−f(x)) mod 3 ∈ {1,2}. Put b_r = (Σ_{x∈H} d_r(x))/3. Translation permutes H, so b_r is integral and h/3 ≤ b_r ≤ 2h/3.

Step 5 [uses Step 4]: For all r,s ∈ R and x ∈ H, d_r(x)+d_s(x+r) = d_s(x)+d_r(x+s). Both sums equal f(x+r+s)−f(x) modulo 3 and both lie in {2,3,4}. This is automatic vanishing of Wave 11A's square circulation K_rs for q=3, independent of |R|. At q=4 sums 2 and 6 can coincide modulo 4.

Step 6 [uses Step 5]: For any word W=(r₁,…,r_m) over R of displacement w = Σr_i mod P, let D_W(x) = Σ_i d_{r_i}(x+Σ_{j<i}r_j). Summing Step 5 gives D_W(x+s)−D_W(x) = d_s(x+w)−d_s(x) for every s ∈ R. If w=0, D_W is constant on H since R generates H. Its constant value is in 3ℤ by telescoping colors modulo 3.

Step 7 [uses Steps 4,6]: Sum a closed word's D_W over H. Then 3Σ_i b_{r_i} ∈ 3hℤ. Thus r ↦ b_r mod h defines a homomorphism φ:H→ℤ/h. Indeed (r,−r) gives inverse values, so two words to the same endpoint agree by appending the reversed negation of one. Concatenation gives additivity. This also handles r=−r.

Step 8 [uses Steps 4,7]: **THM_CHI3_PERIOD_MULTIPLIER.** Choose 0 ≤ a < h representing φ(g). For every r ∈ R, b_r ≡ (r/g)a mod h, hence {ar/P} = b_r/h ∈ [1/3,2/3], where braces denote fractional part. Thus a ≠ 0 and the character extends to all ℤ/P without averaging unrelated components. The means uniquely determine a modulo h. Take R=R(f) whenever nonempty. Empty R imposes no conditions.

Step 9 [uses Step 8]: Given a proper ternary coloring of ℤ for finite V, let D=max V. Among 3^D+1 consecutive length-D blocks two agree, starting at i<j. Repeat the segment [i,j) with period P=j−i. Its next D symbols match the original by block equality (iterate the equality for overlaps). All edges from that segment remain proper since v≤D. Thus P≥2 and each v mod P lies in R(f). Step 8 gives ‖av/P‖≥1/3 for every v.

Step 10 [uses OBJ_L_V, Step 9]: **THM_CHI3_IMPLIES_ONE_THIRD.** Conversely if L(V)≥1/3, take a maximizing t by continuity on the circle. Coloring n by ⌊3{nt}⌋ works since two points in a common half-open third have circular distance <1/3. The same construction for t=a/P proves the converse at a prescribed period P (possibly with smaller fundamental period).

Step 11 [uses Step 10]: For every k≥2 take the first k positive integers not divisible by 3. Reduction modulo 3 colors the graph, and 0,1,2 form a triangle. For any t, two of 0,t,2t on the circle have distance ≤1/3, so L=1/3. Hence inf_{χ=3, |V|=k} L = 1/3 for all k≥2, also in the limit. A singleton has L=1/2.

Step 12 [uses Step 8, OBJ_CHI3_COMPONENT_MEAN]: For R as in Step 4 define B = max_{1≤a<P} min_{r∈R} ‖ar/P‖ and V_M = {r+jP : r∈R, 0≤j<M}. Every M≥1 has B≥1/3 and B≤L(V_M)≤L(V_1), by grid times and inclusion.

Step 13 [uses Step 12]: Take any t with δ=min_{r∈R} ‖rt‖≥1/3. For each r let x={rt}, y={(P−r)t}. Both belong to [δ,1−δ]. Then ε=x+y−1 ≡ Pt mod 1 is in [−1/3,1/3], hence independent of r. Set a=Pt−ε ∈ ℤ. Modulo 1,
`ar/P ≡ x−(r/P)ε = (1−r/P)x+(r/P)(1−y).`
This lies in [δ,1−δ], strictly inside for every r if ε≠0 since the two endpoints then differ and 0<r/P<1.

Step 14 [uses Steps 12,13]: **THM_CHI3_FULL_LIFTS.** Applying Step 13 to a maximizer for V_1 proves L(V_1)=B, and strict improvement excludes off-grid maximizers. Every V_M therefore has the same optimum and exactly the same maximizing times modulo 1, namely the maximizing a/P. No limiting argument is needed. For P=5, f=01012 gives R={1,4}, L(V_1)=2/5, but t=5/12 still clears 1/3 off-grid. The grid conclusion concerns maximizers.

Step 15 [uses Steps 4–10]: For χ≤3 let χ_c be the infimum of p/q over integers p≥2q>0 admitting colors in ℤ/p with every directed edge difference in [q,p−q] modulo p. Since 3/1 works, it suffices to consider p/q<4. Step 9 gives a periodic such word with p^D in place of 3^D. Use the nonzero residues of ±V as R. In Step 4 divide the sums by p instead of 3. Step 5 still holds since two-step sums lie in [2q,2p−2q] of width 2p−4q<p. Closed sums in Step 6 are multiples of p. Steps 7–8 now give {ar/P} ∈ [q/p,1−q/p], hence 1/L(V)≤χ_c.

Step 16 [uses Step 15]: For any rational 0<q/p≤L(V) in positive integers, take a maximizing t. Colors ⌊p{nt}⌋ mod p have directed differences in [q,p−q] modulo p since p{vt} is in that interval and rounding a difference via the two floors gives its floor or ceiling modulo p. Taking q/p up to L(V) gives χ_c≤1/L(V). Thus χ_c^{lin}/χ_c=1 whenever χ≤3.

Step 17 [uses Steps 5–10,15–16]: Wave 11A blueprint §§2.1–2.5 (THM_W11A_FLAT, THM_W11A_COST, BARRIER_W11A_CUTOFF) already implies the integer result at separation 1/3 after gcd normalization. Steps 4–8 compute the original-period multiplier directly. The general abelian statement appears as [Theorem W, Three colours and characters](https://github.com/decalion89/chromatic-number-of-the-plane#three-colours-and-characters-3-october-2026). No priority claim. The pinned DAG lacks the Wave 11 cards, so all proofs above are self-contained.
