# Wave 20A Phase 2 blueprint: OPEN_W20A_R2_ALL_K is false; acceleration criterion; prime-window localization

Replay: `./reproduce.sh` (Phase 1 + Phase 2, <= 15 s). `python3 -OB verify_phase2.py --full` adds the exhaustive r = 2 table for 63 <= k <= 74.

## Verdict
- V0. "Every r = 2 replacement of [k], k >= 8, has L > 1/(k+1)" is FALSE. Smallest known kill: k = 73,
  V = ([73] minus {70,72}) u {140,144}, L(V) = 1/74. Infinite family: every k = 73 mod 210.
- V1. What survives for all k >= 8: a hard r = 2 replacement has both holes in the top prime window (Step 09).

## Notation
- P0. k >= 4, n = k+1, H holes, B overflow, V' = [k] minus H as in Phase 1. j_h = n - h. "Hard" means L(V) <= 1/n.
- P1. S(t) = {v in [k] : ||vt|| <= 1/n}, nonempty for every t (Dirichlet). U = {t : S(t) subset H} (OBJ_W20A_DIRICHLET_SET).
- P2. P_h = set of primes in [n+h, 2n-1] (OBJ_W20A_PRIME_WINDOW).

## Part A: hole arcs and the acceleration criterion (Path B)
- Step 01 [Phase 1 Step 02]: {f_{V'} > 1/n} = U. V is hard iff every t in U has some b in B with ||bt|| <= 1/n.
- Step 02 [hole-arc lemma]: let h in H, h > k/2, t = a/h + s/(nh), |s| <= 1, gcd(a,h) = 1, e = a^{-1} mod h. For v in [k], v != h:
  v in S(t) iff (v = e mod h and s <= -j_h/v) or (v = -e mod h and s >= j_h/v).
  Proof: va/h = c/h mod 1 and |vs/(nh)| < 1/h. For 2 <= c <= h-2 the distance exceeds 1/h > 1/n. For c = 1 it is 1/h + vs/(nh).
  - (a) If all holes exceed k/2 and S(t) subset H with h in S(t), then gcd(a,h) = 1: otherwise h/gcd(a,h) <= k/2 lies in S(t).
  - (b) Hence with lam_e = max{v in V' : v = e mod h}, rho_e = lam_{h-e}, both >= j_h: the component of G_{1/n}(V') at a/h is
    [a/h - j_h/(n h lam_e), a/h + j_h/(n h rho_e)], and these are all nondegenerate components. Extends THM_W16B_PRIMORIAL_COMPONENTS (j = 2).
- Step 03 [uses 01, 02] THM_W20A_TOP_ACCELERATION: H subset (k/2, k], integers m_h >= 2, the m_h h distinct, V = V' u {m_h h}.
  (*) for every h in H and every unit e mod h some v in {e, e+h} has v <= k, v not in H, v >= j_h m_h.
  Then L(V) <= 1/n, and L(V) = 1/n when n divides no m_h h.
  Proof: take t in U, h in S(t). By 02(a) a is a unit. (*) gives v_1 = e and v_2 = -e mod h in V', both >= j_h m_h, not in S(t).
  By 02, -1/m_h <= -j_h/v_1 < s < j_h/v_2 <= 1/m_h, so ||m_h h t|| = m_h|s|/n < 1/n. Equality: t = 1/n.
- Step 04 [uses 02, Phase 1 Step 01] converse for r = 1: h > k/2, b = mh, 2 <= m <= n-2. Then V is hard iff (*).
  Proof: if (*) fails at e, the points s in (-j/lam_e, -1/m) lie in U and outside the bad arcs of mh (next arc needs m >= n-1).
  (*) reproduces every top-hole row of THM_W20A_R1_TABLE and THM_W16B_TIGHT_LADDER (j = 2: no unit in [2, 2m-1]).
  j = 3: 30 | h (k = 32). j = 4: 70 | h (k = 73, [73] minus {70} u {140}).
- Step 05 [uses 03] THM_W20A_R2_TIGHT_FAMILY: k = 73 mod 210, H = {k-3, k-1}, B = {2k-6, 2k-2}. Then L(V) = 1/(k+1).
  Proof of (*): h = k-1, j = 2: 6 | h, so no unit in [2,3]; e = 1 lifts to k. h = k-3, j = 4: 70 | h, so no unit in [4,7];
  units 1, 3 lift to k-2, k. gcd(k-1, k-3) = 2, so no hole is a unit of the other. n does not divide 2h since n > 8.
  - (a) No pair of top holes satisfies (*) for 8 <= k <= 72. (b) r = 3 member: k = 23173, H = {k-7, k-3, k-1}, all m = 2.
  - (c) FALSE_W20A_R2_STRICT_ALL_K is killed by EX_W20A_K73_R2. Controls {140,216}, {210,144}, {280,144}, {140,288} are strictly clear.
  - (d) Exhaustive search (Phase 1 Step 06) for 63 <= k <= 74: the only hard r = 2 set is the k = 73 one.

## Part B: prime-window localization (Path A, all k >= 8, unrestricted height)
- Step 06 [prime shadow]: h in H, p in P_h, a = h^{-1} mod p. Every v in [k], v != h has ||va/p|| >= 2/p > 1/n (p-h >= n > k).
  So f_{V'}(a/p) >= 2/p, and a speed b has ||ba/p|| <= 1/n iff p divides b, b-h or b+h.
- Step 07 [reach]: the component of G_{1/n}(V') at a/p has width >= 2(2n-p)/(pnk).
- Step 08 [residual reach]: if p divides none of b_i, b_i-h, b_i+h for i < s, the component of G_{1/n}(V' u {b_1..b_{s-1}}) at a/p
  has width >= 2(2n-p)/(p n b_{s-1}).
- Step 09 [uses 06-08, THM_W20A_HARMONIC_CEILING] THM_W20A_PRIME_WINDOW (r = 2): k >= 8, V hard. Then |P_h| <= 9 for both holes.
  Proof: suppose |P_h| >= 10, p_0 = min P_h <= 2n-19. Step 07 and the ceiling give b_1 <= 4n^2(n-1)/(19(n-4)), so b_1+h < n^2:
  each of b_1, b_1-h, b_1+h has at most one prime factor >= n. Some p in P_h is free of b_1. Step 08 and the single-arc ceiling give
  b_2 <= p b_1/(2n-p) < 2n b_1, so b_2+h < n^3: at most two each. At most 3+6 = 9 primes are covered. A free p gives f_V(a/p) > 1/n.
- Step 10 [same proof] general r: n >= max(9, 4r, 4^(r-1) (r-1)!), V a hard r-replacement. Then |P_h| <= T(r)-1 for every hole,
  T(1) = 4, T(2) = 10, T(r) = 3(r+1)(r+2)/2 - 5 for r >= 3. Stages: b_1+h < n^2, b_i <= 4(r-i+1) n b_{i-1}, b_i+h < n^(i+2).
  So all holes of a hard r-replacement lie within the top T(r) primes below 2n, a window of O(r^2 log n) by the prime number theorem.

## Barrier ledger
- Step 11. (1) Strict clearance for all large k fails for r = 1, 2, 3 (Steps 04, 05). The mechanism of Part B cannot close r = 2.
  (2) Every tight set of Part A has |P_h| <= j_h/2: the window of Step 09 is where all known tight sets live.
  (3) Inside the window U is carried by hole arcs (Step 02), where prime counting gives nothing: the test moduli are the holes themselves.
  (4) Phase 1 OPEN_W20A_R2_ALL_K is answered in the negative and should be retired in favour of Step 12.

## Open bridge
- Step 12 OPEN_W20A_R2_CLASSIFICATION: for k >= 8, is every hard r = 2 replacement of [k] an acceleration of Step 03
  (both holes > k/2, B = {m_h h}, (*))? Known: true for 8 <= k <= 74 (exhaustive), and holes outside the window are excluded for all k.
  Missing: (A) the converse of Step 03 for r = 2 (can m_{h'} h' cover the gap (-j/lam_e, -1/m_h) of an h-arc, or can B avoid multiples
  of a hole pair with lcm(h,h') | b), (B) holes <= k/2 inside the window for moderate k.
- Step 13 prior art: compare Step 03 with Goddyn-Wong, Tight instances of the lonely runner (Integers 6, 2006) before claiming novelty.
