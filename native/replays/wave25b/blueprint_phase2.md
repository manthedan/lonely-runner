# Wave 25B Phase 2 Blueprint | 25e8ee98 | PROVED_UNAUDITED
Verdict: NO Path B survivor found; partial Path A closure (exact 12D local polytopes + continuous macro e in [7/16,2] + 30 zero-star subsets at e in [1/2,2]); verbatim Z_2 x Z_3 6-coset lift blocked.
## 1. Barrier-First Adversarial Search
Step 1 [uses THM_W25B_Q6_EXTENDED_LOCAL_KILL, THM_W25B_Q6_E14_MACRO_KILL] Local Q=6 search over 133 valid n=2 pairs, 48 valid n=4 pairs, and 150 s in {0,1,2} samples found NO survivor with W_6/(6e)<=3 (min 3.009259 at a=0, s=(0,0,e/2,0,e/2,0)).
Step 2 [uses Step 1] Macro Q=6 search over 48 n=8 tests (a_i in [0,1/2], e in {0,2/8,3/8,4/8}) with d in (1/2,5/8) dichotomy on {1,5} found NO survivor with M<=1 (n=12 a=0: e=1/4->1.0350, 1/3->1.0473, 5/12->1.0516, 1/2->1.0354, >=1/2->1.0221).
## 2. Local 12D Continuous Polytopes (THM_W25B_Q6_LOCAL_12D_POLYTOPE)
Step 3 [uses OBJ_W25B_Q6_BOUNDARY_WINDOW, OBJ_W25B_Q6_TRIMMED_POLYTOPE] Regime: Q=6, 0<e<=1/4, C<=3-3e and C<=4-7e (all 2<C<=9/4 and all e<=1/6 at C<=5/2). Half-width grid n=2 (cell width e/2, 84 columns). Let a_i, s_i in [0,e] be maximal left/right-of-e full widths of f_i on (0,e).
Step 4 [uses Step 3] Exact zero-enlargement trimmed a_i-star: on cell z in [n,4n) and gcd(i,j,6)=1, for a_i<e/4 integrate Band 1 x-star at d->a_i+ over (z+a_i, z+1-a_i) (e/2 units), giving f_j(z)+f_{j+i}(z)+f_{j-i}(z)+4(a_i/e)>=1; for a_i>=e/4, 4(a_i/e)>=1 trivially. Holds for ALL a_i in [0,e] with no cap (L^1 continuity).
Step 5 [uses Step 3] Exact zero-enlargement trimmed s_i-star: for s_i in [0,e] (di=2, shift d=e-s_i-), trimming each cell z in [2,6) by s_i leaves f_j(z)+f_{j+i}(z-2)+f_{j-i}(z+2)+4(s_i/e)>=1 (trivial if s_i>=e/4). For s_i in [e/2,e] (di=1, delta_i=s_i-e/2>=0), f_j(z)+f_{j+i}(z-1)+f_{j-i}(z+1)+4(delta_i/e)>=1 (trivial if delta_i>=e/4) plus f_i=1 on (e/2,e).
Step 6 [uses Steps 4-5] LOC0 (s=0, all a_i,s_i in [0,e]): oracle.verify_lp_dual_exact certifies (54 nnz weights):
  W_6/(6e) >= 6074073/2000000 - sum_i (ca_i a_i + cs_i s_i)/e, sum(ca+cs) = 5111111/3000000.
  Active coords: a in {0,1,2,3}, s in {1,2,4} (a_4,a_5,s_0,s_3,s_5 have zero weight, free over [0,e]).
  Uniform l_inf ball > 3: max(a_i/e, s_i/e) < 222219/10222222 (~0.021739); l_1 ball < 222219/3333334 (~0.066666).
Step 7 [uses Steps 4-5] LOC1 (s_2,s_4>=e/2, delta_k=s_k-e/2>=0, s_j>=0 for j in {0,1,3,5}): oracle.verify_lp_dual_exact certifies (63 nnz weights):
  W_6/(6e) >= 36111107/12000000 - sum(ca_i a_i + cs_j s_j + cs_k delta_k)/e, sum = 5611109/3000000.
  Active coords: a in {0,1,2,3}, s in {1,2,4,5} (a_4,a_5,s_0,s_3 free). l_inf ball < 811/163828 (~0.004950); l_1 < 111107/10777776 (~0.010309).
Step 8 [uses Steps 6-7] Remark: LRC profiles obey f(x,-r)=f(x,r) (a_1=a_5, a_2=a_4, s_1=s_5, s_2=s_4), collapsing 12D to 8D; duals do NOT assume evenness and apply to arbitrary measurable [0,1] profiles.
## 3. Macro Continuous e in [7/16, 2] (THM_W25B_Q6_MACRO_CONTINUOUS_E)
Step 9 [uses THM_FINITE_CONDUCTOR_FULL_UNIT_SAT, THM_HUNTER_WORSLEY_8TREES, THM_W17_DIFFERENCE_STAR] Regime: Q=6, H=9/4, 2<C<=9/4, arbitrary a_i in [0,1/2]. ZERO moving R_i rows are used; every certificate is a static exact LP dual checked by oracle.verify_lp_dual_exact.
Step 10 [uses Step 9] Band 0 (x in [1/2,1), k in {1..4}, 12/k integral), Free Band 2 (HW, z in [m,3n], x<z/2, zstep=1 at n=8 and zstep=2 at n=16), and unit strip saturation f_1=f_5=1 on [sat_lo/n, 2) hold for ALL e>=2-sat_lo/n (sat_lo=25 at n=16 -> e in [7/16,2]; sat_lo=12 at n=8 -> e in [1/2,2]).
Step 11 [uses Step 9] Exact zero-enlargement trimmed diff-star on I=[u0/n,(u0+1)/n], u0 in [n,3n/2-1]: integrate over [u0/n,(u0+1)/n-a_i] (gives LHS+n*a_i>=1; trivial if a_i>=1/n). Since 2u+d<=2(u0+1)/n-d<=3-d<3, valid for ALL a_i in [0,1/2].
Step 12 [uses Step 9] Exact zero-enlargement trimmed x-star on I=[y0/n,(y0+1)/n], y0 in [m/2,2n-1]: integrate over [y0/n+a_i,(y0+1)/n-a_i] (gives LHS+2n*a_i>=1; trivial if a_i>=1/(2n)). Since y>=H/2+d>max(1,2d,(H+d)/2) and y<2, valid for ALL a_i in [0,1/2].
Step 13 [uses Steps 10-12] Measurable-safe d-dichotomy on {1,5} over I_d=(1/2,5/8): for each i in {1,5}, either f_i=1 a.e. on I_d or good d in I_d gives enlarged x-star rows of lengths (1,2,3,4) at n=8 or (1,2,4,8) at n=16 on y0>=max((m+dh+1)//2,n+dh) (13 at n=8, 26 at n=16; 2y0>m+dh and y0>2dh), y0+wl<=2n.
Step 14 [uses Steps 10-13] E716 (ALL continuous e in [7/16,2], n=16, sat_lo=25, zstep=2): all 4 dichotomy branches exceed M=1 via oracle.verify_lp_dual_exact:
  (d,d): M>=961933/960000 - sum(ca_i a_i), rad=48325/71173004 (~0.000679).
  (d,f): M>=32551773/32000000 (~1.017243, rad=1655319/297161072); (f,d): 13020709/12800000 (rad=1103545/198107392); (f,f): 3714347/3600000 (rad=571735/58783431).
Step 15 [uses Steps 10-13] E12 (ALL continuous e in [1/2,2], n=8, sat_lo=12, zstep=1): all 4 dichotomy branches exceed M=1 with larger radii:
  (d,d): M>=146191997/144000000 (~1.015222, rad=2191997/185650776); (d,f): 148033687/144000000 (rad=4033687/202655856);
  (f,d): 14803369/14400000 (rad=2016845/101327928); (f,f): 1168931/1125000 (rad=702896/29796717).
Step 16 [uses Steps 10] ZERO-STAR large-a_i closure on ALL e in [1/2,2] (n=8, zstep=1, ZERO a_i-stars, ZERO d-dichotomy):
  All 15 four-fiber subsets with a_i>=1/4 give min M>=142309/140625 (~1.011975);
  All 15 two-fiber subsets with a_i>=1/2 give min M>=146212417/144000000 (~1.015364).
## 4. Verbatim Z_2 x Z_3 Lift Obstruction (BARRIER_W25B_Z2Z3_VERBATIM_LIFT)
Step 17 [uses BARRIER_W21B_PARITY_HALF_LOSS, EX_W25B_Z2Z3_PROFINITE_LOSS] Let I=(1/10,1/9). All intervals I, 2I, 3I, 4I, 6I are pairwise disjoint in (0,2/3). Every profile below equals 1 on (1/3,C] (C=9/4 or 5/2), so unit strip holds and Band 1/2 are rooted by full vertex v_3=y-x>1 (verified across all 8 Hunter-Worsley trees of K4\{12}).
Step 18 [uses Step 17] Q=12 pullback (EX_W21B_PARITY_HALF_LOSS lifted to Z/12Z): holes on I (odd r) and 2I (r=0 mod 4). Band 0 holds (k<=2). On 6-coset averages F_i(x)=(f(x,i)+f(x,i+6))/2, for all odd i in {1,3,5}, F_i(x)=0 and F_{2i}(2x)=1/2 on I, so F_i(x)+F_{2i}(2x)=1/2<1 inside (0,e) at e=1/4.
Step 19 [uses Step 17] Q=18 pullback: holes on I (r in {1,7,13}), 2I (r in {2,8,14}), 3I (r in {9,15}). Band 0 holds (k<=3), unit strip holds for x>1/9. On 6-coset averages F_i(x)=sum_{t=0..2} f(x,i+6t)/3, F_1(x)=0, F_2(2x)=0, F_3(3x)=1/3 on I: F_1(x)+F_2(2x)+F_3(3x)=1/3<1 while F_1+F_2+3F_3=1 (exact 1/3->1 charge factor loss).
Step 20 [uses Step 17] Non-constant a(g): taking holes only on I for r=1 mod 12 (leaving r=7 mod 12 full) gives a(1)=1/10 vs a(7)=e on coset 1+6Z_2. Thus Q=6 local/macro duals do NOT lift verbatim to measurable Z_2 x Z_3 (pushforward obstruction only; M>1 in all examples).
## 5. Exact Open Gap (BARRIER_W25B_Q6_MIDRANGE_GAP)
Step 21 [uses Steps 6-7, 14-16] Unclosed Q=6 Case 1 regions at 2<C<=9/4 (no claim of 100% closure):
  (a) Local (a_i,s_i) in [0,e]^12 outside LOC0/LOC1 halfspaces (and remaining 62 slices s in {0,e/2}^6 for a>0).
  (b) Macro e in [1/4,7/16) continuously (n=16 static enlarged-R gave 0.9935/0.9877/0.9769 on [25,26],[26,27],[27,28]; n=16 moving-R minimax on unrefined 1m grid gave 0.9948/0.9922/0.9818; needs n>=32 moving-interval duals or 2x-refined j_s=1 rows).
  (c) Macro e in [7/16,2] outside E716/E12 small-a_i halfspaces with #{a_i>=1/4}<=3 and #{a_i>=1/2}<=1 (and e in [7/16,1/2) zero-star subsets).
  (d) Measurable Z_2 x Z_3 requires conditioning on full mod-12/mod-18/mod-36 classes (blocking verbatim 6-coset projection).
## 6. Verification Map
Step 22 [uses Steps 1-21] verify_phase2.py (0 floats via AST, -O-safe ValueError, parse_float rejected) calls oracle.verify_lp_dual_exact on all 40 LP duals (LOC0, LOC1, 4 E716, 4 E12, 15 ZERO4, 15 ZERO2), checks exact Q=12/Q=18 pullbacks + 8 HW trees, and reproduces every Fraction above. reproduce.sh runs w21b_audit, Phase 1, Phase 2 under python3 -OB, and validates merged DAG against 25e8ee98.
