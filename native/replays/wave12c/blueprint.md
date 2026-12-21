# Wave 12C · Half-arc tensions and the exact length of an obstruction

Step 1 [uses OBJ_L_V, PROTOCOL.md] Fix distinct positive integers V=(v₁,…,v_k), k≥3, H=max V, q=k+1, δ=1/q. Write {x} for fractional part. G has vertices 0,…,4H and edges n→n+v_i when present. A coloring f takes values in ℝ/ℤ. For intervals I_i⊆[δ,1−δ] with endpoints L_i,U_i, require d_i(n)={f(n+v_i)−f(n)}∈I_i. Assume |I_i|+|I_j|<1 for i≠j (lengths). Half-arcs use I⁺=[δ,1/2], I⁻=[1/2,1−δ] according to σ_i=±1.

Step 2 [uses oracle.py, EX_COPRIME_1347] Booted and screened all finite inputs below before proof. EX_F_KILL and EX_G2_BARRIER pass the supplied checks, EX_239_240 has only its mass check. None of these three is a speed set. The pinned 24246bd graph omits Waves 11–12. Steps 3–7 give the needed version of Wave 11A's THM_W11A_FLAT (§§2.1–2.3, audited by 11E) and Phase 2 Steps 5–10, with the Wave 12A Step 5 observation.

Step 3 [uses Step 1] For i≠j both lifted path sums around any (i,j) square belong to I_i+I_j and agree modulo one. Its length is <1, so they agree over ℝ. For equal speeds the paths coincide. In the half-arc case the length is 1−2/q. Thus all squares are flat, including for nonlinear f.

Step 4 [uses Step 3] Divide speeds by g=gcd(V), restricting f to multiples of g and resetting H. A slope for the normalized problem divided by g works originally. Take real lifts x of f. The integer edge function C_i(n)=x(n+v_i)−x(n)−d_i(n) is flat. Choose a walk W from 0 to 1 in [0,2H−1] by adding speeds modulo H and immediately subtracting H on wraps. Gcd one ensures reachability (use +1 for H=1).

Step 5 [uses Step 4] For 0≤n<2H let D(n) be the signed C-sum on n+W. For n+v_i<2H sum squares along the walk, reversing signs on backward steps. This gives D(n+v_i)−D(n)=C_i(n+1)−C_i(n), with all vertices ≤4H−2. Hence if h(0)=0 and Δ₁h=D, then C_i=Δ_{v_i}h+b_i on [0,2H] for integers b_i. Here Δ_v h(n)=h(n+v)−h(n). Extend h successively via incoming H-edges. Each other incoming edge at j>2H follows by the square based at j−H−v_i.

Step 6 [uses Step 5] Consequently d_i=Δ_{v_i}y−b_i with y=x−h. For each distinct u,v∈V, add u modulo u+v starting at 0 until return, stepping −v on wraps. With a=gcd(u,v), there are v/a up-steps and u/a down-steps in [0,u+v−1]. Telescoping y shows the intervals J_i=(b_i+I_i)/v_i for these two speeds overlap. Indeed the two averages of increments per unit distance agree, each belonging to its own interval even for open or half-open intervals.

Step 7 [uses Step 6] Finitely many pairwise intersecting intervals have a common t. Take a point strictly between the greatest lower and least upper endpoints, or their common value when equal (then pairwise intersection forces inclusion). Thus {v_i t}∈I_i for all i, and conversely f(n)=nt mod 1 works. Scaling back preserves b. In particular L(V)≥δ iff some σ admits a coloring, with either sign allowed at 1/2. For general prescribed intervals the conclusion retains each individual interval. No assertion that every f is linear is needed.

Step 8 [uses OBJ_DUAL_LATTICE_ZONOTOPE, Step 7] Return to original V. Write Λ=ker(V·)∩ℤ^k. Every additive w:Λ→ℤ has w(m)=−b·m with integral b unique modulo ℤ(V/g). Indeed choose z∈ℤ^k with z·(V/g)=1 and extend w by zero on ℤz in ℤ^k=Λ⊕ℤz. The ambiguity merely translates all J_i together.

Step 9 [uses Steps 6–8] For fixed σ orient speed i in direction σ_i, obtaining G_σ. On a closed walk let P,N count steps with and against this orientation, r_i the net oriented counts, m_i=σ_i r_i. Then m∈Λ. The exact test is existence of ONE w as in Step 8 with, on every closed walk,

`δP−N/2 ≤ w(m)+Σ_{σ_i=−1}r_i ≤ P/2−δN.`

Indeed an edge oriented toward smaller labels uses 1−d_i. Hence summing along the walk adds Σ_{σ_i=−1}r_i to the original signed sum −b·m. Equivalently, in original directions, min_{x∈∏I_i} m·x ≤ w(m) ≤ max_{x∈∏I_i} m·x for walks without opposite copies of a speed. Cancellations only weaken the walk bounds.

Step 10 [uses Steps 8–9] For fixed b the LP is b_i+L_i≤Δ_{v_i}y≤b_i+U_i. Give forward arcs cost b_i+U_i and reverse arcs −b_i−L_i. Nonnegative cycle costs are necessary by summation and sufficient by shortest distances from a new zero-cost source to all vertices. Applying both directions gives Step 9. This holds also for arbitrary closed I_i in the original orientation. For u=v_i,v=v_j the pair test is vL_i−uU_j ≤ v b_j−u b_i ≤ vU_i−uL_j, exactly J_i∩J_j≠∅. By Steps 6–7 the pair walks suffice for this same w. Disconnected components need no common lifts from a given f, since Step 7 supplies a single rotation.

Step 11 [uses Steps 8–10] Every m∈Λ can be walked without cancellation inside [0,2H−1]. Starting at 0 take a remaining positive step below H and a negative one otherwise. If positives run out, descend to 0. A negative is always available at height ≥H. Thus the box test in Step 9 applies to every m, and length ≤B on walks equals testing ||m||₁≤B. A violating walk contains a violating simple cycle by additive costs.

Step 12 [uses OBJ_W12C_HALF_TENSION, Steps 8–11] Let ρ=(1/2−δ)/2, c_i=1/2−ρσ_i, π project onto V^⊥, K=π([−1/2,1/2]^k). Fixed-sign feasibility is exactly

`min_{w∈Hom(Λ,ℤ)} max_{i<j} |w(m_{ij})−c·m_{ij}| / ||m_{ij}||₁ ≤ ρ,   m_{ij}=(v_j e_i−v_i e_j)/gcd(v_i,v_j).`

For any w the maximum equals the supremum over all nonzero relations because the pair bounds at that maximum R give pairwise overlap of (b_i+[c_i−R,c_i+R])/v_i. A common slope bounds every relation by R. The minimum exists by discreteness on the finite pairs.

Step 13 [uses Steps 7–8,12] Equivalently π(c)+2ρK meets πℤ^k=Λ* (Step 8), since πx=−πb iff x+b∈ℝV. Before projection the box is the closed orthant piece σ_i(x_i−1/2)≤0 of [δ,1−δ]^k. After projection pieces may overlap. Their union recovers the full zonotope test. Windings belong to Λ* in V^⊥. The sign choice is made before projection.

Step 14 [uses Step 11] If each m gets its own integer, EVERY σ passes. For ||m||₁≥4 the interval has length ≥1. A nonzero shorter relation has norm 3. Reflecting to oriented variables changes only an integer. Three like signs allow sum 1 up to reversal, two against one allow 0 since 2δ≤1/2. Even all multiples of one primitive relation can use the same additive choice on its span.

## Sharp length barrier for a common winding

Step 15 [uses OBJ_W12C_TEST_DEPTH, Steps 11–12] Now V=[k]={1,…,k}. Define `B_*` as the least integer B≥0 for which existence of one w passing all ||m||₁≤B implies feasibility for every σ. We prove `B_*=⌊q/2⌋+2` for odd q and q+1 for even q. Pair tests alone have sharp cutoff 2k−1.

Step 16 [uses Steps 8,14] Normalize b₁=0. Write s_i=0 for +, 1 for −. For i+j≤k the triple e_i+e_j−e_{i+j} forces b_{i+j}−b_i−b_j to equal s_i if s_i=s_j, and 1−s_{i+j} otherwise. Existence follows from Step 14. For uniqueness, the sum x_i+x_j is in (0,1] for two pluses, [1,2) for two minuses, and (1/2,3/2) for mixed signs. Subtract x_{i+j} in its own half. This includes i=j. Thus triples with i=1 determine all b.

Step 17 [uses Step 16] Set D_i=2b_i+s_i. The triple rule is precisely D_i+D_j≤D_{i+j}≤D_i+D_j+1 by parity. Then D_i/i < (D_j+1)/j for every i,j. Induct on i+j, splitting the larger index as the smaller plus the difference and applying the upper inequality for i>j or the lower for j>i. Equality of indices is immediate. Choose irrational 2t strictly between the maximal lower and minimal upper bounds. Then 0<t<1, D_i=⌊2it⌋ and b_i=⌊it⌋.

Step 18 [uses Steps 16–17] Conversely every such generic t gives consistent triples. As 2t runs through (0,2), the floor vector changes exactly at reduced fractions of denominator ≤k. Distinct open intervals give distinct signs because b is forced. Thus exactly 2Σ_{j=1}^k φ(j) signs pass all triples, with φ(1)=1.

Step 18a [uses Steps 16–18] Exact clearance per surviving sign. Let A/u<B/v be its consecutive reduced breakpoints for 2t. Its positive-clearance times modulo 1 are exactly the closed cell divided by two, discarding times with an integral speed phase. Indeed the uniqueness in Step 16 works at any positive clearance, so every such time has the same b and satisfies D_i≤2it≤D_i+1. Conversely the closed cell respects the selected halves by continuity in these lifts.

Step 18b [uses Step 18a] Here uB−vA=1 and u+v>k. Starting with 0/1,1/1,2/1, a determinant-one pair has every interior reduced fraction represented by positive integral coefficients of its two columns (invert the matrix). The least denominator is u+v at the mediant, whose insertion preserves determinant one. Iterating through denominator k proves both facts.

Step 18c [uses Steps 18a–b] The maximum clearance in the cell is 1/d. Take the least candidate d in (k,2k] from the following list.
- Include 2u if A is odd and 2v if B is odd, independently.
- Include u+v if A,B are both odd, u+2v if A is even, or 2u+v if B is even.

Step 18d [uses Steps 18a–c] The cell has interior points with positive clearance. A positive maximum occurs at an endpoint or where two active affine slopes have opposite signs (possibly a single speed at 1/2). Thus its reduced denominator d satisfies k<d≤2k, since an interior contact gives (i+j)t integral. For any such reduced time the minimum distance equals 1/d, since ±[k] contains an inverse of the numerator modulo d. Endpoint reduction gives the first list. At an interior time d must be odd, else 2t has denominator ≤k. In the positive combination of Step 18b the numerator must be even. The smallest admissible coefficient pair is (1,1), (1,2) or (2,1) respectively, giving the second list. Each is primitive by unimodularity. The corresponding denominator exceeds k and any larger candidate cannot improve clearance.

Step 18e [uses Steps 7,18a–d] For any V containing a block g[ℓ] (g≥1, ℓ≥3), use Steps 16–18d with size ℓ and slope gt. The allowed signs on the isolated block at ambient clearance 1/q are exactly cells with d≤q. Thus if disjoint blocks have respective cell counts C_j after this filter and sizes ℓ_j, the full uniform success probability is ≤∏_j (C_j/2^{ℓ_j}) by independence. The filter is necessary for joint feasibility.

Step 19 [uses Steps 10,17] More generally take any V and t with all {v_i t} outside {0,1/2}. Use the indicated halves and b_i=⌊v_i t⌋. For a nonempty sequence of signed speeds n∈±V summing to zero, let h=Σ{2nt} and p count favorable steps ({nt}<1/2). On +v_i the lower bound is b_i+L_i and on −v_i it is −b_i−U_i. Their sum equals

`Σ(⌊2nt⌋/2 + 1_{{nt}<1/2}/q) = p/q−h/2.`

A violation is exactly a positive sum in one of the two traversal directions. Here h is a positive integer, with parity equal to the number of unfavorable steps since ⌊2nt⌋ is odd exactly there. If h=1 a violation needs p≥P₀=⌊q/2⌋+1 and at least one other step. If h≥2 it needs ≥q+1 steps.

Step 19a [uses Steps 11,19] Thus every generic sign pattern with its own branch passes all tests through ⌊q/2⌋+1, for every V. In particular all-plus with b=0 always passes that truncation. The first possible failure is attained for every q≥4 in Step 25.

Step 20 [uses Step 19] Return to V=[k] and the irrational t of Step 17. Order the q points {it}, 0≤i≤k, around the circle. If any point has ≥P₀ successors within the next open half-circle, take the P₀ successive index differences and close with their negated sum. This has p=P₀ and h=1 since the forward gaps sum to <1/2. It violates at length P₀+1.

Step 21 [uses Step 20] Suppose no such run exists and q is odd. The forward counts average (q−1)/2 by counting unordered pairs, so every count equals this. Label i has count Σ_{j≤i}s_j+Σ_{j≤k−i}(1−s_j) (indices start at 1). Consecutive differences give s_i+s_{q−i}=1. Thus {it}+{(q−i)t} lies in (1/2,3/2) and is congruent to qt, hence equals 1+qt−a with one integer a. Now `ia/q−b_i = (1−i/q){it}+(i/q)(1−{(q−i)t})` lies strictly in the prescribed half. It is a multiple of 1/q, so a/q works.

Step 22 [uses Step 20] For even q without such a run, every consecutive gap is <1/2, since a larger gap leaves q−1≥P₀ successors in the complementary arc. All q signed gap indices n are favorable, sum to zero, and Σ{nt}=1. If one gap can be split into two favorable steps in ±[k] whose indices and arc lengths sum to the original, we get p=q+1, h=2, a violation.

Step 23 [uses Step 22] Two distinct gap indices of the same sign allow splitting the longer arc by subtracting the shorter (the nonzero index difference has magnitude ≤k). Thus without a split only +r,−s occur, both present. If r+s≤k the same subtraction works across signs. Otherwise each step advances by r modulo r+s≥q. Visiting labels 0 and 1 forces gcd(r,s)=1, and return forces r+s to divide q, hence r+s=q.

Step 24 [uses Step 23] Put a=r⁻¹ mod q. Label i has forward rank ai mod q from label 0. All ranks >q/2 have phase >1/2 by absence of a run. Ranks <q/2 have phase <1/2 by the same argument from that point back to 0. The middle rank permits either sign at the grid. Thus a/q works, proving the upper bounds.

Step 25 [uses Steps 16–19] For any q take generic 0<t<1/(2k). All signs are +. The P₀ copies of +1 followed by −P₀ violate at length P₀+1, and Step 19 forbids any shorter violation. Triples force this winding, so the sign is infeasible. This attains the upper bound for odd q.

Step 25a [uses Steps 16–19] For even q set D=q+1 and take t=a/D for any unit a mod D other than ±1. These exist since D≥5 is odd. There are no integral or midpoint phases, so Step 19 applies. Each favorable step contributes at least 2/D to h. Thus h=1 forces p≤q/2, and any violation needs ≥q+1 steps.

Step 25b [uses Step 25a] Let r be the inverse of a in [1,D−1] and s=D−r. Both are ≤k. Use s copies of +r and r copies of −s. All D are favorable with phase 1/D, giving h=2 and a violation. The forced branch has unique optimal slope a/D since the two active distances 1/D vary with opposite slopes inside that branch. Thus these φ(D)−2 choices yield distinct infeasible signs requiring q+1 steps. This completes Step 15 for all relations.

Step 26 [uses Steps 6,16–17] For pairs the upper bound is immediate from ||m_{ij}||₁≤2k−1. Take generic t just above 1/k so b_k=1, other b_i=0 and s_i=1 exactly for k/2≤i<k. All J_i except J_k contain 1/k. All except J_{k−1} contain (1+δ)/k, since (k−1)(k+2)<k(k+1) and (k−2)(k+2)<k². But (1+δ)/k>(1−δ)/(k−1), so only the longest pair fails. No alternative winding works by Step 16.

Step 27 [uses Step 7] On [k], q points at separation ≥1/q must be equally spaced, giving exactly unit numerators a mod q. Each produces one sign for odd q and two for even q (only index q/2 ties). Different units give disjoint signs. Otherwise their ratio r mod q preserves S={1,…,⌊(q−1)/2⌋} under multiplication. For r∈S, r>1, j=⌈q/(2r)⌉ belongs to S but q/2≤jr<q, impossible. Thus the exact uniform success probability is (1+1_{2|q})φ(q)/2^k. This limits independent uniform trials, without ruling out structured sign selection.

Step 28 [uses Steps 7,27, reproduce.sh] Every nonempty fixed-sign slope interval in [0,1) contains its left endpoint (j+δ)/v or (j+1/2)/v for some 0≤j<v. Test these points exactly, expand all midpoint ties, deduplicate masks. Counts below use q=|V|+1, including the corrected 16-speed square-root grids.

| Input | Feasible / total |
|---|---:|
| [12] | 12/4096 |
| EX_DOUBLES_12 | 12/4096 |
| EX_TRIPLES_PLUS1_12 | 36/4096 |
| {1,3,4,7} | 4/16 |
| EX_TWOGRID_ZERO | 8/16 |
| E12a | 22/4096 |
| W32 | 66/4294967296 |
| EX_V6PP_12 | 24/4096 |
| EX_ODDS_2N_12 | 4096/4096 |
| EX_COPRIME_POWERS_12 | 44/4096 |
| EX_SQRT_GRIDS_4x4 | 208/65536 |

Step 29 [uses Steps 9–28] Replay checks the merged graph and oracle. For k=3,4 and V⊆[6] it checks all 400 sign instances by finite graph search (flooring 2qf preserves the integral scaled bounds), pair tests and slope endpoints. For 3≤k≤15 it checks all 65528 signs on [k], including cell clearances and shortest violations for triple survivors. It checks the block filter on 2[k] for k+1≤q≤2k+1. The sharp cutoff concerns certification of a prescribed sign. Existence of a feasible sign for every V remains equivalent to LRC.
