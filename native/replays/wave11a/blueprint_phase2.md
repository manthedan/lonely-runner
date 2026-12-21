# Wave 11A · Phase 2 · Exact cost of flattening a circular coloring

Step 1 [uses OBJ_W11A_SQUARE, THM_W11A_FLAT]: One question. Which edge collisions are unavoidable in deforming a given proper coloring to any flat proper coloring? Throughout gcd V=1, H=max V, N=4H, k=|V|, q=k+1, δ=1/q. Orient each speed edge i→i+v on [0,N]. Use real circular colors. This is a continuous deformation problem, distinct from [one-vertex discrete recoloring](https://arxiv.org/abs/1508.05573).

Step 2 [uses PROTOCOL v2, oracle.py]: Before proof, tested the hypothesis on all canonical sets, EX_COPRIME_1347 and the three earlier random sets using the shared exact_L and greedy_periodic_coloring. The supplied EX_F_KILL and EX_G2_BARRIER checks pass. EX_239_240 is only summarized in objects.yaml and none of these three has speed-graph input type. Phase 2 uses no measure bound.

## I. Minimal complete winding data

Step 3 [uses 1]: Write ∇h(i,j)=h(j)−h(i), d for signed circulation around a square (+u,+v,−u,−v), and πc(i,i+v)=c_v. For a proper f choose representatives x_i∈[0,1). Its positive lifts are ω=∇x+B∈[δ,1−δ]^E, with integer B(i,j)=1[x_j<x_i]. Its curvature K=dB is in {−1,0,1} on each square. The intrinsic datum is the class [B] modulo integer gradients.

Step 4 [uses 3]: Two proper colorings are joined through proper colorings iff [B] agrees. Necessity follows by lifting a path of vertex colors to real coordinates. Each edge's branch integer is continuous, hence constant. Conversely choose endpoint lifts to match the branch integers, then interpolate linearly. Edge lifts stay in the convex interval. In particular a curved coloring cannot flatten continuously even if intermediate separation may shrink arbitrarily while staying positive. This motivates allowing and counting collisions.

Step 5 [uses 3]: For every integer cochain C with dC=0, there are integers h_i,c_v with C=∇h+πc on the **entire** box. Walk from 0 to 1 by positive V-steps modulo H, subtracting H immediately on wrap. Gcd one gives such a walk W within [0,2H−1] (use +1 for H=1). Let D(i) be its signed C-integral translated by i, for 0≤i<2H.

Step 6 [uses 5]: Summing squares along W gives D(i+v)−D(i)=C(i+1,i+1+v)−C(i,i+v) when i+v<2H. Reversed steps telescope with a minus sign, and parallel steps commute identically. Thus take h(0)=0 with increments D on [0,2H]. The remaining edge values C−∇h there are constant by speed. Extend successively for j>2H by h(j)=h(j−H)+C(j−H,j)−c_H. For v<H the square based at j−H−v forces the edge into j of speed v as well.

Step 7 [uses 6]: For u<v let Γ_uv be the cycle starting at 0 adding u modulo u+v until return, using −v on wraps. With g=gcd(u,v), its integral on πc equals (v c_u−u c_v)/g. Thus πc is an integer gradient iff c∈Z V, using gcd V=1. Consequently ker d / im ∇ ≅ Z^k / Z V ≅ Z^(k−1) integrally.

Step 8 [uses 4,7]: Fix the least speed u. Exactly K plus the k−1 integrals B(Γ_uv), v>u, determine [B]. Apply Steps 5–7 to a difference with zero K. This is minimal in rank among additive integer measurements supplementing K on **all integer cochains**, by Step 7. No lower bound on arbitrary encodings of the finite coloring set is claimed. Among proper colorings [B] is the complete path-component invariant.

## II. Which integer corrections work?

Step 9 [uses 7]: For every closed integral C define admissibility by the pair tests
`(u+v)δ−u ≤ g C(Γ_uv) ≤ v−(u+v)δ` for all u<v.
These are necessary for any representative in [δ,1−δ] because Γ has v/g positive and u/g negative edges.

Step 10 [uses 6,9]: If C=∇h+πc, the tests say exactly that intervals [(δ−c_v)/v,(1−δ−c_v)/v] intersect pairwise. A common t exists. Then ∇(it−h_i)+C has values vt+c_v in the allowed interval. Reducing t mod 1 adjusts c by an integer multiple of V. Thus the flat proper components are indexed bijectively by
`S={b=(floor(vt))_v : 0≤t<1, δ≤vt−floor(vt)≤1−δ for all v}`
with class [−πb]. Distinct b cannot differ by a nonzero multiple of V. Each sector contains a linear coloring. Modulo a global rotation each component is a convex polytope in the unique compatible lifts with vertex 0 pinned.

Step 11 [uses 3,10]: For a deformation ending flat and proper, let X_i be final real lifts continued from x_i. Define the signed slip J_e=floor(∇X_e)−floor(∇x_e), the net number of integer crossings of that edge difference. Final positive lifts are ∇X+B−J. Thus an integer J is attainable **iff** dJ=K and C=B−J passes Step 9. Sufficiency uses the final lifts in Step 10 and straight interpolation. On every edge this realizes exactly |J_e| collisions without cancellation, and any edge with J_e=0 retains separation δ for the entire deformation.

Step 12 [uses 11]: Equivalently all attainable slips are the union over b∈S of `B+πb+∇Z^{N+1}`. A specified protected edge set P can stay proper iff some b makes the integral of B+πb zero on every cycle inside P. Indeed solve the integer gradient equations along a spanning forest of P. Therefore the minimum number of **distinct** edges that must collide equals the minimum over b of the smallest edge set hitting all cycles of nonzero integral. Empty sector minima are +∞.

## III. Exact potential and circulation dual

Step 13 [uses 12]: Count collisions as edge-time pairs, even when simultaneous. Write D(f) for the minimum total over continuous paths to a flat proper endpoint. For z=B+πb define
`D_b=min_{p integral} Σ_{i→j}|z_ij+p_i−p_j| = max_{∂y=0, y_e∈{−1,0,1}} Σ_e z_e y_e.`
Then D(f)=min_{b∈S}D_b. The inner maximum is equivalently the largest sum of absolute winding discrepancies on edge-disjoint undirected cycles, oriented independently. No interchange of min and max is used.

Step 14 [uses 13]: Weak duality follows by telescoping the potential. Start with y=0. Give the forward arc gain z_e if y_e<1 and the reverse gain −z_e if y_e>−1. Augment around any positive cycle by one. The integer objective increases and is bounded. At termination take longest-path labels p from a new zero-gain source. For every available forward arc z_e+p_i−p_j≤0, and for every available reverse arc the reverse inequality holds. Hence each nonzero residual has sign y_e and the totals agree. Decompose the integral circulation into edge-disjoint cycles. The checker verifies both sides directly, without an LP solver.

## IV. Sharp obstructions

Step 15 [uses 3]: If k≥3, every nonzero K has energy Σ K²≥k−1. Pick a nonzero uv square. For each w outside {u,v} it bounds a formal uvw cube extended either forward or backward by w, since N≥u+v+2w. The alternating face sum vanishes even for coincident cube vertices, by cancellation of edges. Another face is nonzero. For different w these other faces are distinct, either different speed pairs or uv squares at distinct nonzero offsets.

Step 16 [uses 11,15]: Equality for every k≥3. Take V={3}∪{1+jq:0≤j≤k−2}, f(i)=i/q mod 1 except f(0)=2/q. It is proper. Only squares at 0 using speed 3 with one other speed are curved, each by one unit. Raise f(0) continuously to 1. Only the edge to 3 collides, exactly once, restoring the rotation. Both minimum collision costs are 1. For k≤2 no curvature is possible by 2−4δ<1.

Step 17 [uses 11–14]: **Curvature cancellation alone gives the wrong minimum.** Take V={1,4,5}, q=4, f=121023021013032021013 divided by 4. Dropping the pair tests lets b range over all integer triples modulo Z V. Normalize b_1=0. The five edge-disjoint paths of four +1 steps closed by −4 have B-integrals (2,1,1,2,2). Four analogous length-five paths give (2,2,2,2). Thus any competitor costing ≤7 has b_4,b_5∈{1,2,3}, by summing absolute differences.

Step 18 [uses 17]: The certified matrix of D_b in those rows and columns is [[8,11,26],[23,7,9],[40,24,14]]. The unique cheapest sector (2,2) violates the interval test, since 9/16>11/20. The admissible pairs are only (1,1),(2,3). Therefore min_{dJ=K} Σ|J|=7 while D(f)=8. The wrong answer persists even with integral corrections.

Step 19 [uses 8,14]: **Even the entire signed curvature array fails to determine D.** For V=[5], take the first 21 letters of repetitions of 031542 and 013524, divided by 6. The K arrays coincide entrywise. The four extra periods from Step 8 are (1,1,2,3) and (0,0,1,1). The only sectors are (0,0,0,0,0) and (0,1,2,3,4). The certified costs are (24,19) and (16,24), so the minima differ.

Step 20 [uses 3]: **Constant energy, unbounded repair.** Let r≥1, H=4r+1, V={1,2,H}, q=4. For each 1≤s≤r set a=H−2s−1. Start at 0 and repeat four times the H increments
`1^a, 2, 3^(2s−1), 2` in quarter units modulo 4, where powers denote repetition.
Their sum per period is H+4s. No adjacent pair sums to 4, and H-edges have increment 1 mod 4. Thus the word is proper.

Step 21 [uses 20]: The winding of the triangle (+1,+1,−2) at i is the carry in adding adjacent increments. Each period its pattern is a zeros, 2s ones, one zero, omitting the very last zero of the fourth period. Only the 1,2 squares can be curved by periodicity and the constant H-lift. Their curvatures are successive carry differences up to sign. Thus Σ K²=7 for every r,s.

Step 22 [uses 12,21]: A flat endpoint has constant triangle winding, necessarily 0 or 1. For each value the input has 4s edge-disjoint triangles of that winding, starting at offsets 0,2,...,2s−2 or a,a+2,...,a+2s−2 in each period. At least 4s distinct edges must collide. Conversely subtract 4 from the increments at a+1,a+3,...,a+2s−1, indexed from zero. The new lifted increments sum to H per period, and every adjacent sum is in [1,3]. Interpolate these lifts to all increments 1. Speed-2 and H edges remain proper, and only the 4s changed unit edges cross an integer once each. Hence **both costs equal 4s**, up to H−1 with energy seven. No bound depending only on k and nonzero square energy controls the repair cost.

Step 23 [uses 2,14,18,19,22]: phase2.py checks the finite certificates by integer primal-dual equality, both infinite families on finite parameter ranges and the oracle suite. The formulas for all parameters are proved above. No universal LRC improvement follows. The unresolved existence step is an integral curvature filling satisfying every pair test in Step 9. The dual certifies repair cost for a fixed sector, not existence of a sector.
