# Wave 24B blueprint: m-lift / quotient-torus renormalisation G_d(V_div(m)) -> G_d(V)

Status: all steps PROVED_UNAUDITED, replayed exactly by `verify.py` (2.9 s). Novelty not literature-audited.
The prime pointwise case (Step 07) is the classical pre-jump lemma (Bohman-Holzman-Kleitman).

## Notation
- N1. V finite subset of Z_{>0}, k=|V|, f_V(t)=min_v ||vt||, G_d(V)={f_V>=d}, mu_d(V)=mu(G_d(V)), L(V)=max f_V. G_d(empty)=R/Z.
- N2. m>=2: V_div(m)={v/m : m|v}, V_rem(m)={v : m nmid v}, r=|V_rem(m)|, d_V(m)=k-r.
- N3. For v in V_rem(m): g=gcd(v,m), m'=m/g, v'=v/g. Lifts of s: t_j=(s+j)/m, j=0..m-1.
- N4. Fibre-hit count N_{m,v,d}(s)=#{j : ||v t_j||<d}. Lift cost c_m(v;d)=g*ceil(2dm/g).
- N5. Lift deficit Delta_m(V;d)=m-sum_{v in V_rem(m)} c_m(v;d).
- N6. Transfer operator T_n h(z)=(1/n) sum_{i<n} h((z+i)/n). B_d={y : ||y||<d}.

## A. Exact fibre law (pointwise)
- Step 01: f_V(t)=min(f_{V_div(m)}(mt), f_{V_rem(m)}(t)). So G_d(V)=pi_m^{-1}G_d(V_div(m)) n G_d(V_rem(m)), pi_m(t)=mt.
- Step 02: For v in V_rem(m), {v t_j mod 1 : j<m} is the grid {(theta+i)/m' : i<m'} taken g times, theta={v's}.
- Step 03 [uses 02]: N_{m,v,d}(s)=g(ceil(dm'-theta)+ceil(dm'+theta)-1) for 0<d<=1/2 (integers in an open interval of length 2dm').
- Step 04 [uses 03]: max_s N = c_m(v;d), int_0^1 N ds = 2dm exactly, and 2dm <= c_m(v;d) < 2dm+g.
- Step 05 [uses 01, 04]: for s in G_d(V_div(m)), #{j : f_V(t_j)<d} <= sum_{V_rem} N(s) <= m-Delta_m(V;d).
- Step 06 [uses 05] THM_W24B_POINTWISE_LIFT: Delta_m(V;d)>0 and L(V_div(m))>=d imply L(V)>=d, and
  mu_d(V) >= (Delta_m/m) mu_d(V_div(m)) (t uniform iff (s,j) uniform).
- Step 07 [uses 06]: prime p<=1/(2d): c_p=1, so r<=p-1 and L(V_div(p))>=d give L(V)>=d (pre-jump).
- Step 08 [uses 06]: exact-divisibility case. If (k+1)gcd(v,m) | 2m for all v in V_rem(m), then
  Delta_m(V;1/(k+1)) = m(1-2r/(k+1)) > 0 iff r<(k+1)/2.

## B. Unconditional classes
- Step 09: bases with no induction. L(W)>=1/(k+1) if |W|<=(k+1)/2 [THM_KEFF_BOUND], or 2<=|W|<=211(k+1)/400
  [THM_GAIN55], or W=empty. mu_{1/(k+1)}(W)>0 if |W|<(k+1)/2 or in the GAIN55 window.
- Step 10 [uses 04, 06, 09] THM_W24B_LARGE_MODULUS: if sum_{V_rem(m)} gcd(v,m) <= m(k+1-2r)/(k+1) and
  |V_div(m)| is in a Step 09 window, then L(V)>=1/(k+1). Proof: c_m < 2m/(k+1)+g.
- Step 11 [uses 10]: prime form. p >= r(k+1)/(k+1-2r) and ceil(k/2) <= d_V(p) <= 211(k+1)/400 give L(V)>=1/(k+1).
  With r=floor(k/2): p>=k(k+1)/2 (k even), p>=(k^2-1)/4 (k odd). Valid for every k.
- Step 12 [uses 06]: lift closure Cl_d(Base) = least class containing Base, closed under V <- V_div(m) when Delta_m(V;d)>0.
  Every member has L>=d. Each stage needs r_i<1/(2d) at the fixed level d, not relative to the stage size.
- Step 13 [uses 07, 12] THM_W24B_VALUATION_STAIRCASE: p prime, d<=1/2. If every p-adic valuation class
  {v : v_p(v)=a} has fewer than p/ceil(2dp) elements, then L(V)>=d (peel the lowest class, base empty).
  Cases: classes of size <=p-1 give L(V)>=1/(2p), any k. Distinct p-adic valuations give L(V)>=(p-1)/(2p).
- Step 14 [uses 13]: LRC holds unconditionally for every k-set with a prime p<=(k+1)/2 whose valuation classes
  all have size <=p-1. Mixed towers: {1,2,4,6,12,18} = {1} u 2({1,2} u 3{1,2,3}), Delta = 1, 1, base size 3.

## C. Averaged lift (transfer duality)
- Step 15: for measurable A and v in V_rem(m): mu{t : mt in A, ||vt||<d} = int_A (T_{m'}1_B)(v's) ds
  = int_0^1 (T_{v'}1_A)(z) (T_{m'}1_B)(z) dz. Proof: (mt,vt)=(m'u,v'u) with u=gt uniform, then push A forward by x v'.
- Step 16 [uses 03]: (T_{m'}1_B)(z) = N_{m,v,d}(s)/m at theta=z. Its mean is 2d.
- Step 17 [uses 15]: for an interval I, floor(v'|I|)/v' <= T_{v'}1_I <= ceil(v'|I|)/v' a.e. So
  2d floor(v'|I|)/v' <= mu(B_d(v) n pi_m^{-1}I) <= 2d ceil(v'|I|)/v' <= 2d(|I|+g/v).
- Step 18 [uses 17] THM_W24B_LIFT_TRANSFER_DUALITY (b): summing over components I of G_d(V_div(m)),
  mu_d(V) >= sum_I ( |I| - 2d sum_{V_rem} ceil(v'|I|)/v' )_+. Positive value gives L(V)>d.
- Step 19 [uses 15]: exact independence. If N*lcm(V_div(m)) | v' (d=1/N) then T_{v'}1_G = mu_0 a.e., so
  mu(B_d(v) n pi_m^{-1}G) = 2d mu_0 and mu_d(V) >= mu_0(1-2dr).
- Step 20 [uses 09, 19]: unconditional class E. d=1/(k+1), r<=floor(k/2), mu_0>0 by Step 09,
  (k+1) lcm(V_div(m)) gcd(v,m) | v for all v in V_rem(m). Then L(V)>1/(k+1). No condition on m.
- Step 21: the two certificates are incomparable. {3,6,50,77}: Delta_m<=0 for all m, Step 18 gives 142/1925
  (true 1411/9625). {1,2,5,10}: Delta_5=1, Step 18 gives 0 on both components.

## D. Antipodal m=2 law
- Step 22: V=U u 2W, U odd, t=s/2. f_U(t+1/2) = 1/2 - max_{u in U} ||ut||.
- Step 23 [uses 22]: for d<=1/4 and s in G_d(W), both lifts are bad iff some u_1 != u_2 in U have
  ||u_1 t||<d and ||u_2 t||>1/2-d. So L(V)<d iff G_d(W) is covered by such anti-correlated odd pairs.
- Step 24 [uses 23]: such a pair forces ||u_i s||<2d (i=1,2) and ||e s||>1/2-2d for e=(u_1+u_2)/2, |u_1-u_2|/2.
- Step 25 [uses 24] shadow criterion: s in G_d(W) with #{u in U : ||us||<2d}<=1 has a good lift.
  This is Step 03 at m=2: N_{2,u,d}(s)=1 iff ||us||<2d.
- Step 26 [uses 23]: |U|<=1 gives L(V)>=min(L(W),1/4). Given LRC(k-1), every k-set (k>=3) with one odd speed obeys LRC.
- Step 27: no sum-free shortcut. Step 24 puts e*s near 1/2, which is compatible with e in W whenever d<=1/6.

## E. Two-sided divisor squeeze
- Step 28 [uses 06] THM_W24B_DIVISOR_SQUEEZE: let L(V)<1/(k+1), gcd(V)=1, and LRC hold for all sizes <k.
  Then Delta_m(V;1/(k+1))<=0 for every m>=2, i.e. sum_{V_rem(m)} g*ceil(2m/(g(k+1))) >= m.
- Step 29 [uses 28]: (i) d_V(p)<=k-p for primes p<=(k+1)/2. (ii) d_V(p)<=k-ceil(p/ceil(2p/(k+1))) for all primes.
  (iii) d_V(p)<=ceil(k/2)-1 for primes p>=k(k+1)/2. (iv) sum_{V_rem(m)} gcd(v,m) > m(k+1-2r)/(k+1) for all m.
- Step 30 [uses 11]: unconditional part of (iii): d_V(p) is never in [ceil(k/2), 211(k+1)/400] for such p.
- Step 31 [uses 06]: tight sets (L=1/(k+1)): if L(V_div(p))>1/(k+1) and p<(k+1)/2 and r>=1 then r>=p.
  Use d'=min(L(V_div(p)),1/(2p))>1/(k+1). Equality r=p at [4], p=2.
- Step 32: against THM_PRIME_FIBERS (near-extremal V: each fixed h divides >>_h n/log n speeds) the window is
  c_h k/log k <= d_V(h) <= k-h. It contains `d_[k](h)=floor(k/h)`, so the squeeze cannot close on its own.

## Profile table at d=1/(k+1) (verify.py check_named)
| set | lift moduli with Delta_m>0 | verdict |
|---|---|---|
| [k], k>=2 | none | resistant for every k (ledger B2) |
| 2[k] | m=2 only, Delta=2 | one free stage, then [k] |
| {1,3,4,7}, {1,3,4,5,9}, {1,2,3,4,5,7,12} | none | tight and resistant |
| U_k={2..k+1} | m=2 at k=3, none for 4<=k<=40 | resistant |
| V'_N=[N-1]u{N+1}, even N<=40 | none | resistant |
| EX_SQRT_GRIDS_4x4 | none, d_V(p)=4<8 | resistant by majority |
| EX_TRIPLES_PLUS1_12 | m=3, Delta=2 | reduces to [11] |
| EX_TWOGRID_ZERO {2,3,4,6} | m=2, Delta=1 | reduces to [3] |

## Barrier ledger
- B1 (majority): c_m(v;d)>=2dm, so Delta_m>0 forces r<1/(2d). At d=1/(k+1): d_V(m)>=ceil(k/2). Step 18 needs the same,
  since ceil(v'|I|)/v'>=|I|. Sets with d_V(p)<k/2 for all primes p evade every single-stage and recursive lift.
- B2 (gcd sum): c_m>=g, so Delta_m>0 forces sum_{V_rem(m)} gcd(v,m)<m. [k] fails this for every m<k
  (speeds 1..m-1 and m+1), has c_k(1)=2 at m=k, and fails B1 for m>k. So [k] is resistant for all k>=2.
- B3 (exact boundary): single-stage solvable iff some m has Delta_m>0 with a certified base. Sandwich:
  sum max(g,2m/(k+1)) < m is necessary, sum (g+2m/(k+1)) <= m is sufficient. Threshold floor(k/2) is attained (Step 11).
- B4 (averaging): the full-circle mean is exactly 2dm per speed, so averaging never beats r<1/(2d) in the
  equidistributed regime. Tight sets have mu_d(V)=0, so no averaged certificate exists at d=L(V).
- B5 (box census, primitive and imprimitive k-sets): resistant fraction 183/560 (k=3, H=16), 486/715 (k=4, H=13),
  588/792 (k=5, H=12), 456/462 (k=6, H=11). Lifting is a dense-divisibility tool only.
- B6: FALSE_W24B_AVERAGED_SUBMAJORITY. Component averaging does not lower the divisor threshold below k/2.
  It lowers the pointwise prime threshold k-p+1 to ceil(k/2), at the price of v/gcd(v,m) >> 1/|I|.

## Open
- O1 OPEN_W24B_NEGATIVE_CORRELATION: the exact first-order sum is sum_v int T_{v'}1_G T_{m'}1_B. Beating B1 needs
  int (T_{v'}1_G - mu_0)(T_{m'}1_B - 2d) < 0 for slow v (v'|I|<1). Is there a k-uniform negative-correlation
  law for r>=(k+1)/2? New object needed: the signed pairing of OBJ_W24B_TRANSFER_PAIRING.
- O2: characterise Cl_{1/(k+1)}(trivial base) by divisor-chain data (r_i, gcd sums) alone.

## Replay
`./reproduce.sh` -> `python3 -OB verify.py`: fibre law on all s-cells (Steps 03-04), 2719 box sets (Steps 06, 13, 26, 31, B1),
named families and towers, 20 class instances (Steps 08, 10), 21 duality/bound instances (Steps 15-21), 6829 antipodal triples.
