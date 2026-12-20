# Wave 22B blueprint: concave-cell profile of f_V, mean loneliness, peak-to-average ratio

Base: native @ 46bff82e (265 claims). Replay: `./reproduce.sh` (exact int/Fraction, about 2 s).

## N. Notation
- N1. V finite set of positive integers, k=|V|, v_1=min V, H=max V. f_V(t)=min_{v in V} ||vt|| on R/Z.
- N2. Z(V)={a/v mod 1}, v_z=min{v in V : vz in Z}. Cells = components of (R/Z) minus Z(V).
- N3. F_V(d)=mu{f_V>=d}, U_V(d)=1-F_V(d)=mu{f_V<d}. L=max f_V. L_bar=int f_V=int_0^L F_V.
- N4. M_p=int f_V^p. R(V)=L/L_bar. All of L, L_bar, M_p, R, F_V are invariant under V -> gV.
- N5. Primitive arc A_z(d)=(z-d/v_z, z+d/v_z). k_eff=sum_z 1/v_z (= OBJ_KEFF).

## A. Cell geometry and coarea
- Step 01: On a cell every ||vt|| equals min(vt-a, a+1-vt) for one integer a, hence is concave.
  So f_V is concave on each cell, vanishes at both ends, with end slopes v_z and v_z'.
- Step 02: {f_V<d} = union_z A_z(d). Proof: ||vt||<d puts t within d/v of some a/v=z, and v_z<=v.
- Step 03 [uses 02, THM_KEFF_BOUND]: U_V(d) <= 2 k_eff d, with equality iff the arcs A_z(d)
  are pairwise disjoint. Hence F_V(d) >= (1-2 k_eff d)_+ and L >= 1/(2 k_eff).
- Step 04 (coarea): for non-critical d, -F_V'(d) = sum over components (a,b) of {f_V>d} of
  1/f_V'(a+) + 1/|f_V'(b-)|. At d=0+ this is 2 k_eff. By Step 01 a good component never splits;
  bad components merge exactly at local maxima of f_V.

## B. Star-shaped bad set (new)
- Step 05 (span lemma): let B=(a,b) be a component of {f_V<d}, not the whole circle, lifted to R.
  For lam>=1 let i maximise c_z+lam*r_z and j minimise c_z-lam*r_z over arcs in B (centre c_z,
  radius r_z=d/v_z). Then c_i>=c_j. Proof: if c_i<c_j the two extremal conditions give
  lam(r_j-r_i)>=c_j-c_i>0 and lam(r_i-r_j)>=c_j-c_i>0, a contradiction.
- Step 06 [uses 05]: c_i+lam*r_i = lam(c_i+r_i)-(lam-1)c_i <= lam*b-(lam-1)c_i and
  c_j-lam*r_j >= lam*a-(lam-1)c_j. So the lam-dilated arcs of B span length at most
  lam(b-a)-(lam-1)(c_i-c_j) <= lam(b-a).
- Step 07 [uses 02, 06] THM_W22B_STAR_PROFILE: U_V(lam*d) <= lam*U_V(d) for lam>=1, i.e.
  U_V(d)/d is nonincreasing on (0,1/2]. Exact form at lam=1+: U_V(d) - d*U_V'(d) =
  sum over bad components of span(B), where span(B)=c_right-c_left>=0 is the distance between
  the centres of the two boundary arcs of B.
- Step 08 [uses 07]: {f_V=L} is finite, so U_V(L)=1. Hence for 0<d<=d'<=L:
  F_V(d) <= 1-(d/d')(1-F_V(d')), and in particular F_V(d) <= 1-d/L.
- Step 09 [uses 03, 08] sandwich: (1-2 k_eff d)_+ <= F_V(d) <= (1-d/L)_+ for all d.

## C. Peak-to-average ratio (Question 1: Path A1 holds)
- Step 10 [uses 09] THM_W22B_PAR_GE_2: 1/(4 k_eff) <= L_bar <= L/2, so R(V)>=2 for every V.
  Also M_p = p int d^(p-1) F_V <= L^p/(p+1), so L >= ((p+1) M_p)^(1/p); p=2 gives L^2 >= 3 M_2.
- Step 11 [uses 03, 07]: R(V)=2 iff U_V(d)=d/L on [0,L] iff U_V(d)=2 k_eff d on [0,L] iff the
  arcs A_z(L) have pairwise disjoint interiors and 2 k_eff L=1 (perfect tiling). The same
  condition is equality in each of L_bar>=1/(4 k_eff), L^2>=3 M_2, L>=1/(2 k_eff).
- Step 12 [uses 11]: in a perfect tiling any two zeros z!=z' have |z-z'| >= L(1/v_z+1/v_z').
  For u<v in V Bezout gives zeros a/u, b/v at distance gcd(u,v)/(uv), so L <= gcd(u,v)/(u+v).
- Step 13 [uses 11]: assume gcd V=1, k>=2, perfect tiling. Cell (0,1/H) has slopes v_1, H, so
  L=v_1/(v_1+H). Let H' be the second largest speed.
  - (i) H'<=H/2: the next zero after 1/H is 2/H, with v_z=H/2 if H/2 in V and v_z=H otherwise.
    v_z=H gives L=1/2 and v_1=H, impossible. v_z=H/2 gives L=1/3, so H=2 v_1 and V={1,2}.
  - (ii) H/2<H'<H: the next zero is 1/H' with v_z=H', so L=(H-H')/(H+H'). Step 12 for (H',H)
    forces gcd(H,H')=H-H'=e, H=(n+1)e, H'=ne, n>=2, L=1/(2n+1), v_1=(n+1)e/(2n)<H'.
    So e=n e', v_1=(n+1)e'/2. Step 12 for (v_1,H') needs gcd(v_1,H') >= (v_1+H')/(2n+1) > v_1/2,
    so v_1 | H'=n^2 e', i.e. (n+1) | 2n^2, i.e. (n+1) | 2. Contradiction with n>=2.
- Step 14 [uses 13]: R(V)=2 iff V={g} or V={g,2g}. For every other V, R(V)>2 strictly.
- Step 15 (data): exhaustive primitive boxes give min R = 15/7 at [3] (H<=40), 21/10 at [4]
  (H<=22), 77/34 at {2,3,4,6,8} (H<=16), 792/371 at [6] (H<=14), 175032/78847 at
  {1,..,6,12} (H<=12). Whether inf over k>=3 is 21/10 is OPEN_W22B_PAR_GAP.

## D. Measure-to-threshold amplification (new unconditional bound)
- Step 16 [uses 08] THM_W22B_MEASURE_AMPLIFY: L(V) >= d/(1-F_V(d)) for every 0<d<=L.
  The right side is nondecreasing in d, tends to 1/(2 k_eff) as d->0+, and equals L at d=L.
- Step 17 [uses 16, THM_GAIN55]: avoidance measure c at threshold d gives L >= d/(1-c). With
  THM_GAIN55: L(V) >= (211/(400k))/(1-10^-14) for k>=2. Any positive-measure theorem
  self-improves its threshold by the factor 1/(1-c) with no further input.

## E. Mean loneliness (Question 2)
- Step 18 (tent identity): | ||x||-||y|| | = min(||x-y||, ||x+y||) for all real x, y. Both sides
  are even and 1-periodic in each variable; on [0,1/2]^2 the right side is |x-y|.
- Step 19 [uses 18] THM_W22B_PAIR_MEAN: m(a,b)=L_bar({a,b}) satisfies m(a,b)=1/4-m(|a-b|,a+b)/2
  for a!=b. Applying it twice gives the pair (2 min, 2 max), and m(2a,2b)=m(a,b). So
  m=1/8+m/4, m=1/6 for every a!=b. Hence R({a,b})=6 L({a,b}) on 2-sets.
- Step 20 THM_W22B_FAREY_MEAN: on [k] each Farey cell (a/q,a'/q') of F_k is the triangle
  min(q(t-a/q), q'(a'/q'-t)) of height 1/(q+q'). So L_bar([k]) = (1/2) sum 1/(q q'(q+q')) over
  coprime 1<=q,q'<=k with q+q'>k.
- Step 21 [uses 20]: coprime density 6/pi^2 and 1/(xy(x+y)) = (1/x+1/y)/(x+y)^2 give
  int over {x,y<=1<x+y} = 2 int_0^1 (1/x)(x/(1+x)) dx = 2 ln 2. Rows q<=k/2 contribute at most
  2/k^2 each, so the Riemann sum is dominated. Result: k L_bar([k]) -> 6 ln 2/pi^2 and
  R([k]) -> pi^2/(6 ln 2), twice the Levy constant.
- Step 22 (data): k L_bar([k]) < 6 ln 2/pi^2 < (k+1) L_bar([k]) holds at k=32, 64, 128.
- Step 23 FALSE_W22B_CONSEC_MIN_MEAN: L_bar({1,3,4})=23/210 < 7/60=L_bar([3]). Also
  41/504 < 2/21 at k=4 ({1,3,4,5}) and 32/495 < 37/504 at k=5 ({1,3,4,5,7}).
- Step 24: L_bar({1,2,4})=2/15 > 1/8, so L_bar <= 1/(2(k+1)) (independent value) is false.
- Step 25 (trade-off): {1,3,4,5,7} has k L_bar=32/99, R=45/16, L=2/11. [5] has k L_bar=185/504,
  R=84/37, L=1/6. Low mean comes with high R. Neither factor alone controls L.

## F. Barrier ledger
- B1 BARRIER_W22B_MEAN_ROUTE [uses 10, 21, 23]: the route L >= 2 L_bar has ceiling
  2 L_bar([k]) ~ (12 ln 2/pi^2)/k < 1/(k+1) for k>=3. It cannot prove LRC on [k]. A universal
  mean constant c_1 with L_bar >= c_1/k satisfies c_1 <= 32/99, so the route yields at most
  (64/99)/k. This sits above the 0.5355/k wall, so the route is not banned by Rule 1.
- B2 [uses 09, 11]: the union-bound input F_V >= (1-2 k_eff d)_+ fed into Step 10 returns
  exactly L >= 1/(2 k_eff). The constant 2 is attained, so no universal c_2>2 exists.
  Any gain must come from an overlap lower bound, i.e. from int_0^L (F_V - (1-2 k_eff d)_+).
- B3 [uses 19]: on 2-sets the mean is blind (constant 1/6). All of L lives in R.
- B4: [k] is neither the minimiser of L_bar (Step 23) nor, for k=5, of R (Step 15).

## G. Open bridges
- O1 OPEN_W22B_MEAN_FLOOR: is inf_V k L_bar(V) > 0.26775? With Step 10 this gives
  L(V) > 0.5355/k for every k, not only asymptotically. Smallest value found: 32/99 at k=5.
- O2 OPEN_W22B_PAR_GAP: is inf over |V|>=3 of R(V) equal to 21/10, and is
  liminf_k min_{|V|=k} R(V) > 2? Step 14 gives only strict inequality set by set.
- O3: in Step 07, lower-bound sum of span(B) at d ~ 1/(2k). Spans are the exact defect
  of the union bound, and d*sum(span) integrates to the gain in O1.
