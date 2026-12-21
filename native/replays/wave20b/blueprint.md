# Wave 20B · Higher-Degree Edge-Moment Ceilings and Lower-Bound Positivstellensatz Barriers

## 0. Boot and Problem Statement

Step 0.1 [uses OBJ_L_V, OBJ_W12B_EDGE_SDP, OBJ_INDEX2_ODD_COSET_ZONOTOPE] Booted from `main/native/` @ `bc1375f08f687eba5dcb7d2b2ef4d565bf953ad7` into `base_native/` (read-only). Wave 12B proved `THM_W12B_COLLAPSE` and `BARRIER_W12B_SUMFREE_INF`: degree-2 `SDP(Lambda_V, delta)` accepts `Sigma=(1/20)I_k` at `delta=1/6` on every sum-free `V` (witness `EX_W12B_SUMFREE_14` has `L=17/132<1/6`) and only certifies upper bounds `L(V)<=delta`. Target: both halves of `OPEN_W12B_HIGHER_DEGREE`.

Step 0.2 [uses 0.1, OBJ_W20B_HIGHER_EDGE_SDP] Fix primitive `V={v_1,...,v_k} subset Z_{>0}`, `H=max V`, `delta in (0,1/2]`, `r=1/2-delta`, `Lambda_V={w in Z^k : w.V=0}`, `s_w=sum w_i`, `I(w,r)={m-s_w/2 : m in Z, |m-s_w/2|<=||w||_1 r}`, `m_max(w,r)=max_{x in I}|x|`. Define centered zero-curvature lift set `S(V,delta)={Z in [-r,r]^k : w.Z+s_w/2 in Z for all w in Lambda_V}`, gap quadratic `g_{w,m}(Z)=(w.Z+s_w/2-m)(w.Z+s_w/2-m-1)`, and degree-`2m` parity polynomial `p_{2m}(x)=prod_{j=0}^{m-1}(x^2-r_j^2)` (`r_j=j+1/2` for odd `s_w`, `r_j=j` for even `s_w`).

## 1. Part 1A · Exact `c_2(L_min)`, Degree-3 Collapse/SA, and Degree-4 Exchangeable Kill

Step 1.1 [uses 0.2, BARRIER_W12B_SUMFREE_INF] **Exact isotropic degree-2 ceiling (`THM_W20B_C2_EXACT_CEILING`):** Let `L_min>=3` and `L_odd` be the least odd integer `>=L_min`. For `Sigma=s I_k` (`s>0`) to satisfy `SDP(Lambda_V,delta)` across all `V` with `lambda_1(Lambda_V,B_1^k)>=L_min`, odd all-`+-1` walks force `s>=1/(4 L_odd)`, while box and walk upper bounds require `s<=r^2` and `s((t-1)^2+1)<=m_max(t,r)^2` for all `t>=L_min`. Setting `s=1/(4 L_odd)` yields exact thresholds (verified in `verify_w20b.py` for `t<=400`, with analytic tail `4 L_odd (t r-1)^2>=t^2>(t-1)^2+1` beyond `t=400`):

| `L_min` | `3` | `4, 5` | `6, 7` | `8` | `9, 10` | `12` | `16` |
|---|---|---|---|---|---|---|---|
| `L_odd` | `3` | `5` | `7` | `9` | `9, 11` | `13` | `17` |
| `c_2(L_min)` | `0` | `1/6` | `2/9` | `1/4` | `3/11` | `4/13` | `1/3` |
| Bottleneck `(t_crit, m_req)` | `(3,1)` | `(6,2)` | `(9,5/2)` | `(8,2)` | `(11,5/2)` | `(13,5/2)` | `(18,3)` |

In particular `c_2(4)=c_2(5)=1/6` is exact (Wave 12B's `1/6` cannot be tuned higher via `s I_k`, because `t=6` gives `26/20>1`, forcing `m_max(6,r)>=2 <=> r>=1/3 <=> delta<=1/6`). For every odd `g>=5`, taking `r=1/(2 sqrt(g))+1/g` gives `t r-1>=t/(2 sqrt(g))>sqrt((t-1)^2+1)/(2 sqrt(g))` for all `t>=g`, proving `1/2 - 1/(2 sqrt(g)) - 1/g <= c_2(g) <= 1/2 - 1/(2 sqrt(g))`, i.e., `c_2(g)=1/2-Theta(g^{-1/2}) -> 1/2`.

Step 1.2 [uses 0.2, THM_W12B_COLLAPSE] **Pure degree-3 Lasserre collapse (`THM_W20B_DEG3_COLLAPSE_AND_SA`):** Because `S(V,delta)=-S(V,delta)`, replacing any degree-3 pseudo-expectation `E~` by `E~_sym[p]=(E~[p(Z)]+E~[p(-Z)])/2` kills all degree-1 and degree-3 moments while preserving all constraints. For any linear `q_1(Z)=a+b^T Z`, `E~_sym[(r+-Z_i) q_1^2] = r(a^2+b^T Sigma b) +- 2a(Sigma b)_i >= 0` holds for all `a,b` iff `((Sigma b)_i)^2 <= r^2 b^T Sigma b` for all `b`, which for `Sigma>=0` holds iff `Sigma_{ii}<=r^2` (Cauchy-Schwarz / Schur complement). Identically, `E~_sym[(m_max+-w.Z) q_1^2]>=0` iff `w^T Sigma w<=m_max^2`. Hence pure degree-3 Lasserre/PSD collapses identically to Wave 12B's degree-2 `SDP(Lambda_V,delta)`.

Step 1.3 [uses 1.2, EX_W12B_SUMFREE_14] **Degree-3 Sherali-Adams cross-walk kills `Sigma=c I_k`:** Augmenting degree-3 with the non-squared product `(m_max(w_1,r)+-w_1.Z) g_{w_2,m}(Z)>=0` (`x=m-s_{w_2}/2`) gives the new linear constraint on `Sigma`:
`m_max(w_1,r) * (w_2^T Sigma w_2 + x(x+1)) >= |2x+1| * |w_1^T Sigma w_2|`.
On `EX_W12B_SUMFREE_14` at `delta=1/6` (`r=1/3`), `w_1=6 e_{10}-e_{60}` (`l_1=7`, `s_{w_1}=5`, `m_max=3/2`) and `w_2=2 e_{10}+e_{24}-e_{44}` (`l_1=4`, `s_{w_2}=2`, `x=0`) satisfy `(3/2)||w_2||_2^2 - w_1.w_2 = 9-12 = -3 < 0`, killing EVERY scalar `Sigma=c I_k` (`c>0`). The same holds on `B_2`+sum-free (`lambda_1>=5`) sets containing `(6,0,-1,0)` and `(3,1,-1,-1)` (`(3/2)*12-19=-1<0`). Non-isotropic diagonal `Sigma` survives all checked short constraints on `V_{14}`.

Step 1.4 [uses 0.2, EX_W12B_SUMFREE_14] **Degree-4 exact kill of exchangeable moments (`THM_W20B_DEG4_EXCH_KILL`):** Let `V` contain both a `(1,1,-1,-1)`-type relation `w_1` and a `(2,-1,-1)`-type relation `w_2` (in `EX_W12B_SUMFREE_14`: `10+58=24+44` and `10+38=2*24`). For EVERY `delta in (0,1/2)` (`r<1/2`), `4r<2`, so `w_j.Z in {-1,0,1}` and `(w_j.Z)^2((w_j.Z)^2-1)=0` identically. Under any coordinate-diagonal exchangeable degree-4 pseudo-expectation (`E~[Z_i^2]=s`, `E~[Z_i^4]=kappa`, `E~[Z_i^2 Z_j^2]=rho`, all other degree-`<=4` moments `0`), `w_1` yields `4*kappa+36*rho=4s` (`kappa+9*rho=s`) and `w_2` yields `18*kappa+54*rho=6s` (`3*kappa+9*rho=s`). Subtracting gives `2*kappa=0`; PSD (`s^2<=rho<=kappa`) forces `kappa=s=0` for every `delta>0` despite `L(V_{14})=17/132`. (Non-exchangeable `FULL_SDP_4` on `V_{14}` remains open; see Step 4.1.)

## 2. Part 1B · Universal All-Degree-`2m` High-Girth Barrier (`BARRIER_W20B_DEGD_GIRTH_INF`)

Step 2.1 [uses 0.2] **Univariate degree-`2m` barrier via `mu_a`:** Fix any integer `m>=1` (degree `d=2m`) and `delta=1/2-r in (0,1/2)`. Put `L=max(ceil(2/r), ceil(16 m^3/r^2))` and `a=r-1/L>=r/2`. Let `mu_a=Unif({-a,+a})^k` on `[-r,r]^k`. Because `mu_a` is a genuine probability measure on `[-r,r]^k`, `M_inf>=0` and all box constraints hold to degree `inf`. For every `w in Lambda_V\\0` with `t=||w||_1>=L`:
1. Walk box (degree `inf`): `|w.Z|<=t a=t r-t/L<=t r-1<floor(t(1/2+r))-t/2=m_max(w,r)` a.s.
2. Single gap: `E[g_{w,j}(S)]=Var(S)+(x_j+1/2)^2-1/4>=a^2 L-1/4>=4 m^3-1/4>0` (`S=w.Z`).
3. Parity polynomial `p_{2m}`: let `U=E[S^{2m}]^{1/(2m)}>=E[S^2]^{1/2}=a||w||_2>=a sqrt(L)>=2 m^{3/2}` (`w_i^2>=|w_i|`). Since `0<=r_j<m` and Jensen gives `E[S^{2(m-s)}]<=U^{2(m-s)}`, `E[p_{2m}(S)]>=U^{2m}(1-sum_{s=1}^m C(m,s)(m/U)^{2s})=U^{2m}(2-(1+m^2/U^2)^m)>=U^{2m}(2-(1+1/(4m))^m)>0` (since `(1+1/(4m))^m<e^{1/4}<2`).
Thus `mu_a` satisfies `SDP_{2m}^{univ}(Lambda_V,delta)` whenever `lambda_1(Lambda_V,B_1^k)>=L`.

Step 2.2 [uses 0.2, 2.1] **Full degree-4 Lasserre + cross-walk barrier via `mu_{1/3,r/3}`:** At `d=4` (`m=2`), set `L=ceil(27/r^2)`, `a=r/3`, and let `Z_i` be i.i.d. `0` w.p. `2/3` and `+-a` w.p. `1/6` each. Then `s=E[Z_i^2]=a^2/3=r^2/27`, `E[Z_i^4]=a^4/3=3 s^2` (exact kurtosis `3`), so for any `S_j=w_j.Z` with `sigma_j^2=s||w_j||_2^2` and `rho_{jl}=s(w_j.w_l)`, `E[S_1^2 S_2^2]=sigma_1^2 sigma_2^2+2 rho_{12}^2` identically and odd moments vanish. Whenever `lambda_1(Lambda_V,B_1^k)>=L`, we have `sigma_j^2>=s L>=1`, `r^2=27 s>16 s` (`r>4 sqrt(s)`), and `L r>=54 => m_max_j>t_j r-1>(5/6)t_j r=(5/2)t_j a => m_max_j^2>(75/4)sigma_j^2>16 sigma_j^2` (`m_max_j>4 sigma_j`). Every degree-`<=4` generator of `FULL_SDP_4` holds:
- `M_2>=0` and all box/walk-box products hold a.s. since `|Z_i|<=a<r` and `|S_j|<=t_j a<m_max_j`.
- Pairwise gap products `E[g_1 g_2]` (`g_j=(S_j-c_j)^2-1/4`, `u=c_1/sigma_1`, `v=c_2/sigma_2`, `tau=rho_{12}/(sigma_1 sigma_2)`, `p=|uv|`, `t=|tau|<=1`): `E[g_1 g_2]/(sigma_1^2 sigma_2^2)>=9/16+2 t^2+(3/2-4 t)p+p^2`, which is `>=9/16` for `t<=3/8` and `>=9/16+2 t^2-(2t-3/4)^2=t(3-2t)>=27/32` for `t in [3/8,1]`.
- Gap localizing `M_1(g_1 .)>=0`: minimizing `E[g_1(alpha+beta^T Z)^2]` over `alpha` reduces (`B=1-1/(4 sigma_1^2)>=3/4`) to `(B+u^2)^2+2(B+u^2)-4 u^2>=(u^2-1/4)^2+2>=2>0`.
- Mixed degree-4 products `(m_1+-S_1)(m_2+-S_2)g_3` (and `r+-Z_i` replacing `m_j+-S_j`): using `m_j>4 sigma_j` gives `m_1 m_2+rho_{12}>=(15/16)m_1 m_2`, `|2 rho_{13} rho_{23}|<=(1/8)m_1 m_2 sigma_3^2`, and `|2 c_3(m_1 rho_{23}+m_2 rho_{13})|<=(1/2)m_1 m_2(c_3^2+sigma_3^2)`, totaling `>=m_1 m_2((5/16)sigma_3^2-15/64+(7/16)c_3^2)>=(5/64)m_1 m_2>0`.
- Univariate `p_4`: odd gives `3(sigma^2-5/12)^2+1/24>0`; even gives `sigma^2(3 sigma^2-1)>=2>0`.

Step 2.3 [uses 2.1, 2.2] **Elementary Dirichlet witness (`L(V)<delta_1` with `lambda_1>=L`):** Fix `L>=2` and `delta_1 in (0,1/4)` (e.g. `delta_1=1/20`), set `eta=(3/4)delta_1`, `eps=delta_1/2`, `Q=ceil(40/eta)` (`1067`), `p_0=eta/(40 Q)>0`, `N=4(2k+1)^{max(L-1,2)}`, `M_mesh=ceil(N/eps)`. Sample `v_1,...,v_k` i.i.d. uniform in `[N]`:
1. `P(duplicate)<=C(k,2)/N<1/4`.
2. `P(exists 1<=||w||_1<L, w.v=0)<=((2k+1)^{L-1}-1)/N<1/4` (fixing `v_j`, `j!=i`, leaves `<=1` root for `v_i`).
3. If `L(V)>=delta_1`, the nearest mesh point `t_0=j/M_mesh` has `||v_i t_0||>=eta` for all `i`. By Dirichlet (`M_dir=floor(N/10)`), `exists 1<=q<=M_dir, gcd(a,q)=1` with `|t_0-a/q|<10/(q N)`. If `q>=Q`, `|v t_0-v a/q|<eta/4`, so `>=floor(N/q)*(1+2 floor((3/4)eta q))>=(9/10)eta N` integers fail `eta`; if `q<Q`, multiples `m q<=floor(eta N/(20 q))` satisfy `||v t_0||<=eta/2`, giving `>=p_0 N` failures (for `N>=40 Q/eta`). Thus `P(L(V)>=delta_1)<=M_mesh e^{-p_0 k}<1/2` for sufficiently large `k` (since `log N=O(L log k)`). Dividing by `gcd(V)` preserves `Lambda_V` and `L(V)`.

Step 2.4 [uses 2.1-2.3] **Verdict (Part 1):** For every fixed `d=2m`, `c_{2m}(L)->1/2` as `L->inf` even on primitive sets with `L(V)<delta_1` (arbitrarily small). Degree-3 Lasserre collapses to degree-2; degree-3 SA and exchangeable degree-4 break Wave 12B's isotropic `Sigma=(1/20)I_k` on `EX_W12B_SUMFREE_14`, but fixed-degree edge-moment hierarchies still fail universally once `lambda_1(Lambda_V,B_1^k)>=poly(d, 1/(1/2-delta))`.

## 3. Part 2 · Lower-Bound Positivstellensatz, Cohn-Elkies Iff, and Sign-Free Degree Barriers

Step 3.1 [uses OBJ_L_V] **1D lower-bound degree barrier (`THM_W20B_1D_LOWER_BARRIER`):** If `f(t)=sum_{|n|<=D} c_n e(nt)` has `c_0>0` and `f(t)<=0` whenever `min_{v in V}||vt||<delta` (`delta>0`, `H=max V`), then `D>=H`: otherwise exact discrete orthogonality yields `c_0=(1/H)sum_{j=0}^{H-1} f(j/H)<=0` since `||H(j/H)||=0<delta`.

Step 3.2 [uses THM_W15C_INDEX2_COSET_PACKING, OPEN_DUAL_LATTICE_ODD] **Exact non-product Cohn-Elkies equivalence (`THM_W20B_POISSON_IFF_LOWER`):** For mixed-parity primitive `v` (`k>=2`) and `0<delta<1/2`, `L(V)>delta` holds iff there exists Schwartz `phi` on `v^perp` with `hat{phi}>=0`, `supp(hat{phi}) subseteq (1-2 delta) relint(K_v)`, and `sum_{Lambda_v^odd} phi(m) < sum_{Lambda_v^even} phi(m)`. Sufficiency is `THM_W15C_INDEX2_COSET_PACKING`. For necessity, `lambda_1(L_1\\L_0,K_v)=1-2 L(V)<1-2 delta` yields `y_0 in (L_1\\L_0) cap (1-2 delta) relint(K_v)`; take a smooth even nonnegative bump `hat{phi}` supported near `+-y_0` inside `(1-2 delta) relint(K_v)` with `hat{phi}(y_0)>0`, giving `sum_{L_1\\L_0} hat{phi}>0`.

Step 3.3 [uses BARRIER_W15C_CLOSED_SUBGROUP_G_EQ_K, EX_W20B_DEG2_DEG3_KILLS] **Sign-free universal degree barriers (`BARRIER_W20B_SIGNFREE_DEG2`):** Drop `BARRIER_W15C_CLOSED_SUBGROUP_G_EQ_K`'s `(2Z)^k` nonnegativity hypothesis completely; consider `C_{k,d}(0)` (`c_0=1`, `supp(hat{P}) subset B_1(d)`, `P<=0` on `union_i {x_i=0}`). Averaging over `B_k=S_k x| (Z/2)^k` preserves `C_{k,d}(0)`.
- `d=1`, all `k>=2`: putting `x_j=0` and `x_i in {0,1/2}` to match `sgn(a_i)` gives `c_0+a_j+sum_{i!=j}|a_i|<=0`; summing over `j` gives `k c_0+(k-2)sum|a_i|<=0`, contradiction.
- `d=2`, all `k>=4`: let `p(c,h,q)` (`c+h+q=k-1`) evaluate `(1, S_1, S_2, S_{11})` at `(0, 0^c, (1/2)^h, (1/4)^q)`.
  - `k=4`: `1*p(0,3,0)+2*p(0,0,3)=(3,0,0,0) => 3<=0`.
  - Even `k>=6` (`m=(k-2)/2`): weights `(k-2, k, 2(k-1)(k-5), 2k(k-1))>0` on `(p(k-1,0,0), p(0,k-1,0), p(m,k-1-m,0), p(0,1,k-2))` cancel `(S_1,S_2,S_{11})` identically (verified for `k<=200`).
  - Odd `k>=5` (`m=(k-1)/2`): weights `(2(k-2), k(k-3), k(k-5)(k-2), k(k-1)^2)>=0` (sum `>0`; 3 points at `k=5`) on the same tuple cancel `(S_1,S_2,S_{11})` identically (verified for `k<=201`).
- `d=3`, `k=6`: exact 6-point positive integer kill on `(p(4,1,0), p(0,5,0), p(0,0,5), p(0,1,4), p(0,3,2), p(3,2,0))` with weights `(15, 13, 32, 120, 40, 20)` (sum `240`) cancels all 6 `B_6`-symmetric degree-`<=3` basis functions identically.

Step 3.4 [uses 3.3, EX_W20B_SCHUR_P3_P5] **Exact Schur bypass at `k=3,4,5` (`THM_W20B_SCHUR_BYPASS_K3_K5`):** Write `c_i=cos(2 pi x_i)`, `s_i=1+c_i>=0`, `Schur_3(a,b,d)=a(a-b)(a-d)+b(b-a)(b-d)+d(d-a)(d-b)>=0` (for `a,b,d>=0`). Explicit rational certificates in `C_{k,d}(0)` with negative `(2Z)^k` coefficients (all verified identically in `Fraction` arithmetic):
- `k=1, d=1`: `P_1=1-c_1`. `k=2, d=2`: `P_2=3-phi_2(x_1)-phi_2(x_2)` (`phi_2=(1+2c)^2/3>=0`).
- `k=3, d=2`: `P_3=2-(4/3)sum c_i-(2/3)sum c_i^2+(4/3)sum_{i<j} c_i c_j` (coeff `-1/3` on `cos(4 pi x_i)`); `P_3(0,x_2,x_3)=-(2/3)(s_2-s_3)^2<=0`.
- `k=4, d=3`: `P_4(s)=12-4p_1-(1/2)p_2+(3/2)e_2-(1/4)p_3+(1/4)p_{21}-(3/4)e_3` (coeff `-1/4` on `cos(4 pi x_i)`, Fourier coeffs `1, -17/16, -1/4, -1/16, 1, 1/8, -3/4`); `P_4(2,s_2,s_3,s_4)=-(1/4)Schur_3(s_2,s_3,s_4)<=0`.
- `k=5, d=3`: `P_5(c)=1-(21/10)sum c_i-sum cos(4 pi x_i)-(3/10)sum cos(6 pi x_i)+2 sum_{i<j} c_i c_j+(2/5)sum_{i!=j} cos(4 pi x_i)c_j-(6/5)sum_{i<j<l} c_i c_j c_l` (coeff `-1` on `cos(4 pi x_i)`); `P_5(0,x_2..x_5)=-(2/5)sum_{T subset {2..5}, |T|=3} Schur_3(s_T)<=0`.
Thus the exact minimal `d` for `C_{k,d}(0)!=empty` is `(1, 2, 2, 3, 3, >=4)` for `k=(1, 2, 3, 4, 5, 6)`, matching `ceil((k+1)/2)` — strictly below `k` from `BARRIER_W15C_CLOSED_SUBGROUP_G_EQ_K` at `k=3,4,5`! However `P_3`, `P_4`, `P_5` all fail for every `delta>0` (`P_3(c_1,0,0)=(2/3)(1-c_1)(c_1+3)>0`, `P_4(s_1,0,0,0)=(1/4)(2-s_1)(s_1^2+4s_1+24)>0`, `P_5(c_1,0,0,0,0)=(2/5)(1-c_1)(3c_1^2+8c_1+15)>0`).

## 4. Residual Open Bridge and Reproducibility

Step 4.1 [uses 1.1-3.4, OPEN_W12B_HIGHER_DEGREE, OPEN_DUAL_LATTICE_ODD] **Residual (`OPEN_W20B_HIGHER_DEGREE_RESIDUAL`):** (1) Decide non-exchangeable `FULL_SDP_4(Lambda_{V_{14}},1/6)` and extend `mu_{1/3,r/3}` cross-walk positivity to all `d=2m>=6`. (2) Prove `d>=ceil((k+1)/2)` for `C_{k,d}(0)!=empty` across all `k>=7`. (3) Construct any low-complexity non-product `v^perp` Cohn-Elkies certificate for `L(V)>=1/(k+1)` (or resolve `OPEN_DUAL_LATTICE_ODD`).

Step 4.2 [uses 0-3] Run `./reproduce.sh` (deterministic, `python3 -OB`, zero binary floats in assertions): imports `base_native/oracle.py`, verifies every theorem/barrier/polynomial identity in `verify_w20b.py`, merges `delta_claims.jsonl` + `delta_objects.yaml` into a temp copy of `base_native/`, and passes `query_graph.py --validate`.
