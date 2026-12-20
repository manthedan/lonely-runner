# Wave 20A blueprint: divisor-complete k-sets, r-replacements of [k], multi-modulus covering

Replay: `./reproduce.sh` (<= 15 s, exit 0). `./reproduce.sh --full` extends Step 07 from k <= 34 to k <= 62.

## Notation
- N0. k >= 4, n = k+1, d = 1/n. V a k-set, V' = V cap [k], H = [k] minus V (holes), B = V minus [k] (overflow), |H| = |B| = r.
- N1. A_b = {t : ||bt|| <= d}, closed, 1/b-periodic, density 2d. G_d(V') = {t : ||vt|| >= d for all v in V'} (OBJ_W16B_GOOD_SET).
- N2. W = W_d(V') = largest width of a component of G_d(V'). Hole-overflow graph: h ~ b iff h | b (OBJ_W20A_HOLE_OVERFLOW_GRAPH).

## Proof DAG
- Step 01 [trivial, t = 1/m]: L(V) <= 1/n implies every m <= k divides some v in V. Hence every hole h > k/2 has an edge in the graph.
- Step 02 [uses THM_W16B_KILLER_EQUATION]: L(V' u B) <= d iff every nondegenerate component of G_d(V') lies in the union of A_b, b in B.
  Proof: the open set {f_{V'} > d} is the union of the interiors of the nondegenerate components; closed sets cover closures.
- Step 03 [measure lemma]: for an interval C of length W, lambda(C cap A_b) <= 2dW + 2d(1-2d)/b.
  Proof: write W = (j+theta)/b, 0 <= theta < 1. j periods carry 2dj/b, the rest at most min(theta,2d)/b, and min(theta,2d) - 2d*theta <= 2d(1-2d).
- Step 04 [uses 02, 03] THM_W20A_HARMONIC_CEILING: if L(V' u B) <= d and 2rd < 1 then for every component width W
  sum_{b in B} 1/b >= W(1-2rd)/(2d(1-2d)), i.e. at d = 1/n: sum 1/b >= W n (n-2r)/(2(n-2)).
  - (a) min B <= 2r/(W(n-2r)). For r = 2: b_1 <= 4/(W(n-4)).
  - (b) Contrapositive: sum 1/b < W n (n-2r)/(2(n-2)) forces L(V' u B) > 1/n. No induction hypothesis, any r < n/2, any heights.
- Step 05 [uses 04, THM_W16B_CONSEC_SPECTRUM] THM_W20A_BOTTOM_BLOCK: V = [m] u B, r = k-m, 2r < n.
  W_{1/n}([m]) >= W_{1/(m+2)}([m]) = 1/(m(m+2)) (components grow as d decreases). So
  sum_{b in B} 1/b < n(n-2r)/(2(n-2)m(m+2)) implies L(V) > 1/(k+1). Sufficient: every b > 2rm(m+2).
- Step 06 [uses 04(a), THM_W16B_QUANTIZED_COMPONENTS] finite height: order b_1 < ... < b_r. If G_d(V' u {b_1..b_{r-1}}) has a
  nondegenerate component of width W_res then b_r <= 2/(n W_res) (single arc). With 04(a) the set of hard B for fixed V', r = 2 is finite and
  enumerable: b_1 <= 4/(W(n-4)), b_2 <= 2/(n W_res(b_1)). The run raises if some V' u {b_1} has no such component (never happens).
- Step 07 [uses 06] THM_W20A_R2_TABLE (exhaustive, unrestricted height): for 4 <= k <= 62, every hole pair, every b_1 < b_2 outside [k]:
  L(V) >= 1/(k+1). Equality iff V = 2[4] = {2,4,6,8} (gcd 2) or V = {1,4,5,6,7,11,13} (k = 7, H = {2,3}). L < 1/(k+1) never.
  For 8 <= k <= 62 every r = 2 replacement of [k] has L(V) > 1/(k+1).
  - (a) Track 1 answer: two holes sharing one overflow speed is never tight in this range.
  - (b) The unique primitive tight r = 2 set has EMPTY hole-overflow graph (holes 2,3 <= k/2 are covered by 4,6 inside [k]).
    Top-half hole packing is not the mechanism of r = 2 tightness.
- Step 08 [uses 02, single-arc ceiling] THM_W20A_R1_TABLE (exhaustive, unrestricted height, 4 <= k <= 32), pairs (hole -> b):
  k=4: 2->7. k=5: 2->9. k=7: 6->12. k=13: 12->24. k=19: 18->36. k=25: 24->48. k=31: 30->60, 30->90. k=32: 30->60. No other k.
  - (a) k = N+1 rows agree with THM_W16B_TIGHT_LADDER (2m <= p(N)). Row k=32 is [29] u {31,32,60}, outside that ladder (k = N+2).
  - (b) FALSE_W20A_BRIEF_R1_CRITERION: "tight iff b = mq and 2m(k+1-q) <= k+1" fails. k=7,q=7,m=2: L([6] u {14}) = 2/15 > 1/8.
    k=31,q=30,m=4: [29] u {31,120} is not tight. {1,3,4,7} and {1,3,4,5,9} are tight with b not a multiple of the hole.

## Barrier ledger
- Step 09 BARRIER_W20A_WIDTH_PRUNE: put mu(k) = min over hole pairs of W n (n-4)/4. Step 04(a) excludes a pair iff its value is > 1.
  mu(8) = 5/32 at H={3,4}, mu(16) = 13/56 at {7,8}, mu(24) = 7/32 at {10,12}. Surviving pairs: 28 of 28 (k=8), 102 of 120 (k=16), 222 of 276 (k=24).
  The ceiling only gives b_1 <= n/mu(k), here 6.4n, 4.4n, 4.6n. It never decides r = 2 without the second stage of Step 06.
- Step 10 [uses 05] BARRIER_W20A_CRT_LIFT (all k >= 4, r = floor(k/2), any D >= 3k): Lambda = lcm(1..D), m = k-r,
  V = [m] u {v + j_v*Lambda : m < v <= k}, j_v >= 1 arbitrary.
  - (i) For every M | Lambda (all M <= D) and every a: residues of V mod M equal those of [k], so min_v ||va/M|| <= 1/(k+1).
  - (ii) V is primitive with the divisor profile of [k] through D: m | some v iff m <= k. Divisor-complete on [1,k].
  - (iii) L(V) > 1/(k+1) strictly by Step 05, since Lambda >= 2^(3k-1) > 2rm(m+2).
  So covering systems mod M <= D, for any D, are necessary conditions only. r = Theta(k) and max V >= 2^(3k-1) pass all of them.
  A lonely time needs a denominator not dividing Lambda. Divisor-completeness plus small-modulus covering cannot imply tightness.
- Step 11 dead ends: (1) lcm(h_1,h_2) | b size arguments (Step 07b). (2) width-only pruning for r = 2 (Step 09).
  (3) the criterion of Step 08(b). (4) tests a/M with bounded M as a sufficiency test (Step 10).

## Open bridge
- Step 12 OPEN_W20A_R2_ALL_K: is L(V) > 1/(k+1) for every r = 2 replacement of [k] and every k >= 8?
  Reduction: (A) prove mu(k) >= c > 0 uniformly (a width floor c'/n^2 for [k] minus two holes), giving b_1 <= n/c.
  (B) for each (H, b_1) with k < b_1 <= n/c bound the b_2 window of Step 06 and exclude it. Verified for k <= 62.
  New object needed: the two-stage killer spectrum K_2(V'; d) of OBJ_W20A_MULTI_KILLER.
