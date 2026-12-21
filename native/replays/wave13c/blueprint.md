# Wave 13C · Cross-Audit (12A + 12C) & Half-Arc Chamber / Dual-Lattice Strike

## Audit Scorecard (base `cbe85a81`, 12 cards + 3 objects -> `AUDITED`)

| Card / Object | Verdict | Audit check |
|---|---|---|
| `THM_CHI3_PERIOD_MULTIPLIER` + `OBJ_CHI3_COMPONENT_MEAN` | PASS | `h>=2`, `b_{-r}=h-b_r`, `g>1`, uniqueness mod `h`; 12A replay OK. |
| `THM_CHI3_IMPLIES_ONE_THIRD` | PASS | `P<D` recurrence (`t_s<D`), `k=1`, non-coprime `V`, rational/real `chi_c`. |
| `THM_CHI3_FULL_LIFTS` | PASS | Strict convex combo for `eps!=0`, `r=P/2`, `g>1`, `a in 1..P-1`. |
| `THM_W12C_ARC_FLAT` | PASS | `gcd` scaling, walk in `[0,2H-1]`, `n+v_i=2H`, `j-H-v_i>=2`, 1D Helly. |
| `THM_W12C_WINDING_DUAL` + `OBJ_W12C_HALF_TENSION` | PASS* | *Typo in 12C `blueprint.md:25`: `v b_j-u b_i` -> `u b_j-v b_i`; card & script exact. |
| `BARRIER_W12C_RANK_ONE` | PASS | `2*rho*||m||_1>=1` for `||m||_1>=4`; `i=j` handled for `||m||_1=3`. |
| `THM_W12C_SCHUR_SIGNS` | PASS | All 8 sign triples, `D_i` parity equivalence, Farey count `2*sum phi(j)`. |
| `THM_W12C_CELL_CLEARANCE` | PASS | Unimodularity, odd interior denom, `2u<=k` excluded, block filter exact. |
| `BARRIER_W12C_GENERIC_TRUNCATION` | PASS | `h===L-p (mod 2)`, `P_0<=k` for `k>=3`, sharpness at `t<1/(2k)`. |
| `BARRIER_W12C_SHARP_DEPTH` + `OBJ_W12C_TEST_DEPTH` | PASS | Odd-`q` balance, even-`q` split-free orbit `r+s=q`, pair witness `2k-1`. |
| `BARRIER_W12C_UNIFORM_SIGNS` | PASS | Disjointness for `q=4,5,6` and `q>=7` (`ceil(q/(2r))<=(q-1)/2`). |
| `THM_W12C_SIGN_TABLE` | PASS | Replayed 12C & independently recomputed via open chambers + midpoint ties. |

## Mission 1 — Audit Proof DAG

Step 1 [uses base_native/claims.jsonl, oracle.py]: Pinned `cbe85a8109a99c8d60acc9845a88e36594718d55` into `base_native/` (140 claims, 79 objects/counterexamples). Copied Wave 12A and Wave 12C read-only into scratch subdirs and replayed both `reproduce.sh` scripts with exit `0` (12A: `[524250,11039,1773]`, `[82400,3400,2968,1098,462,40]`; 12C: 400 finite-graph checks, 65528 signs on `[k]` for `3<=k<=15`, pair extremizers `k<=100`).

Step 2 [uses THM_CHI3_PERIOD_MULTIPLIER]: Since `R subset {1,...,P-1}` is nonempty symmetric, `g=gcd(P,R)<=P/2`, so `h=P/g>=2`. For `r in R`, `b_r in [h/3,2h/3] subset (0,h)`, so `b_r mod h = b_r`. Self-inverse `r=P/2` forces `h` even and `b_r=h/2`. If `{a'r/P}=b_r/h` for all `r in R`, then `(a'-a)(r/g)===0 (mod h)` and `gcd(h,{r/g})=1`, forcing `a'=a` in `[1,h-1]`.

Step 3 [uses THM_CHI3_IMPLIES_ONE_THIRD]: For any non-periodic `f:Z->Z/3` of `G(Z,V)` (`D=max V`), pigeonhole on `3^D+1` length-`D` blocks yields `i<j` with `P=j-i`. Even if `P<D`, iterating `f(i+P+t)=f(i+t)` for `0<=t<D` reduces any `n+v` (`0<=n<P, 1<=v<=D`) mod `P`, preserving all edges and forcing `P>=2, R subset {1,...,P-1}`. For `k=1`, `L=1/2, chi=chi_c=2`. For real `c:Z->R/rZ` with `r<4`, discretizing `floor(p*c(n)/r)` with `p=floor(Nr), q=N-1` yields rational `(p,q)` colorings with `p/q->r`, so `chi_c=1/L(V)` under both definitions.

Step 4 [uses THM_CHI3_FULL_LIFTS]: For `t` with `delta=min_{r in R}||rt||>=1/3` and `x={rt}, y={(P-r)t} in [delta,1-delta]`, `eps=x+y-1 in [-1/3,1/3]` satisfies `eps===Pt (mod 1)`, hence is independent of `r` (width `2/3<1`). With `a=Pt-eps in Z`, `ar/P === (1-r/P)x + (r/P)(1-y) (mod 1)`. If `eps!=0`, then `x!=1-y` and `0<r/P<1` place every `ar/P` strictly in `(delta,1-delta)`, excluding off-grid maximizers (including `g>1` and `r=P/2`).

Step 5 [uses THM_W12C_ARC_FLAT]: Scaling by `g=gcd(V)` preserves `4H_new = 4H/g`. In `Step 5`, `D(m+v_i)-D(m)=C_i(m+1)-C_i(m)` for `0<=m<=2H-v_i-1` reaches edge `(2H-v_i,2H)`, covering all edges in `[0,2H]`. For `j in [2H+1,4H]` and `v_i<H`, base vertex `m=j-H-v_i>=2` satisfies `m+H+v_i=j<=4H`, completing the induction. For open/half-open `I_i`, convex averages stay inside `J_i=(b_i+I_i)/v_i` and 1D Helly still holds when `max inf J_i = min sup J_i` by pairwise intersection.

Step 6 [uses THM_W12C_WINDING_DUAL, BARRIER_W12C_RANK_ONE]: On `Z^k = Lambda oplus Z z` (`z dot V_0=1`), `pi(Z^k)=Lambda^*` exactly (since `y dot m = -b dot m` gives `y-pi(b) in V^perp cap Lambda^perp = {0}`). Minor typo recorded in Wave 12C `blueprint.md:25`: `(b_i+L_i)/u <= (b_j+U_j)/v` multiplies to `v L_i - u U_j <= u b_j - v b_i <= v U_i - u L_j` (not `v b_j - u b_i`). Step 12 and `reproduce.sh` use the correct sign. Rank-one test gives interval length `2*rho*||m||_1=(1/2-1/q)||m||_1>=1` for `||m||_1>=4`; for `||m||_1=3` (including `i=j`), `3/q<=3/4<=1<=3/2` and `2/q-1/2<=0<=1-1/q`.

Step 7 [uses THM_W12C_SCHUR_SIGNS, THM_W12C_CELL_CLEARANCE]: All 8 triple parities `(s_i,s_j,s_{i+j})` force `D_i+D_j<=D_{i+j}<=D_i+D_j+1` with `D_i=2b_i+s_i`, uniquely matching `floor(2it)`. For `t in [A/(2u),B/(2v)]`, positive clearance forbids `2u<=k` (since `u*A/(2u)=A/2 in Z` gives `||2ut||=0`). At an interior maximum `t=p/d`, opposite active slopes give `i+j<=2k-1<2k` and `d` odd (else `2t` has denominator `<=k-1`), so `mA+nB` even forces primitive `(m,n) in {(1,1),(1,2),(2,1)}` with `u+v`, `u+2v`, `2u+v` guaranteed odd by `uB-vA=1`.

Step 8 [uses BARRIER_W12C_GENERIC_TRUNCATION, BARRIER_W12C_SHARP_DEPTH]: For `k>=3`, `P_0=floor(q/2)+1<=k`, and `h=sum{2nt}===L-p (mod 2)` forbids `L<=P_0`. For odd `q`, `s_i+s_{q-i}=1` gives `a=1+b_i+b_{q-i}` and `ia/q-b_i=(1-i/q){it}+(i/q)(1-{(q-i)t})`. For even `q`, split-free gaps satisfy `r+s>=q`, so at most one of `x+r, x-s` stays in `[0,q-1]`, forcing orbit size `r+s=q` and `gcd(r,s)=1`; rank `q/2` permits either sign. For `D=q+1` odd, `a not=== +-1` gives unique maximizer `a/D` with clearance `1/D`. Pair extremizer at `t=1/k+eps` (`0<eps<1/(2k(k-1))`) breaks only `(k-1,k)` for all `k>=3`.

Step 9 [uses BARRIER_W12C_UNIFORM_SIGNS]: If `a != a'` mod `q` share a sign, `r=a'a^{-1} mod q in {2,...,floor((q-1)/2)}` preserves `S={1,...,floor((q-1)/2)}`. For `q=4,6` no such unit exists; for `q=5` (`r=2`) and `q>=7`, `j=ceil(q/(2r)) in S` (since `q/4+1<=(q-1)/2` for `q>=6`) satisfies `q/2<=jr<q`, contradiction.

Step 10 [uses THM_W12C_SIGN_TABLE]: All 11 canonical counts re-verified both by Wave 12C endpoint sweep and independently in Step 14 by open-chamber closure intersection plus midpoint-tie enumeration.

## Mission 2 — Proof DAG: Sign Chambers, `Lambda_V^*`, and Scale-Free / `l_infty` Barriers

Step 11 [uses OBJ_W13C_SIGN_CHAMBERS, THM_W12C_ARC_FLAT]: **Chamber Reduction.** For distinct `V subset Z_{>0}` (`k>=3, q=k+1, g=gcd(V), V_0=V/g`), if `t^*` achieves `||vt^*||>=1/q` for all `v in V`, let `eps>0` lie below the next breakpoint of `{2vt in Z}` above `t^*`. Then `t^*+eps` lies in an open chamber assigning `-1` to every midpoint speed `{vt^*}=1/2` and preserving all other signs (even boundary phases `1/q, 1-1/q` stay in `(1/q,1/2)` and `(1-1/q,1)`). Thus `L(V)>=1/q` iff `Sigma_open_adm(V) != empty`, with `Sigma_open_adm(V) subseteq Sigma_adm(V) cap Sigma_real(V)`.

Step 12 [uses OBJ_W13C_SIGN_CHAMBERS]: **Polynomial Chamber Bound.** Scaling `t'=gt in (0,1)` identifies `Sigma_real(V)=Sigma_real(V_0)`. Distinct breakpoints of `{2vt' in Z}` (`v in V_0`) in `(0,1)` are reduced fractions `a/d` with `d in D_0(V)={d>=2: exists v in V_0, d|2v}`, giving exact chamber count `1+sum_{d in D_0(V)} phi(d)`. Hence `|Sigma_open_adm(V)| <= |Sigma_real(V)| <= 1+sum_{d in D_0(V)} phi(d) <= 1+sum_{v in V_0}(2v-1) = 2*sum(V_0)-k+1`.

Step 13 [uses THM_W12C_WINDING_DUAL, OBJ_W13C_SIGN_CHAMBERS]: **Dual-Lattice Multiplicity.** Each open chamber in `Sigma_open_adm(V)` has a unique `b in Z^k` (`b_i=floor(v_i t^*)` constant across the chamber since no `m/v_i` lies inside) with `pi(b) in Lambda_V^* cap Z_V` and closed chord `T(b)={t: tV-b in [1/q,1-1/q]^k}` meeting the chamber's closure. On `T(b)`, each `v_i t-b_i` crosses `1/2` at most once. If `c<=k` distinct crossing times `t_i=(b_i+1/2)/v_i` lie in `T(b)`, at most `c+1<=k+1` open chambers of `R\{t_i}` have closures meeting `T(b)` (including `T(b)={t_0}` giving `2<=k+1`). Hence `|Sigma_open_adm(V)| <= (k+1)*|Lambda_V^* cap Z_V|`.

Step 14 [uses Steps 11–13, THM_W12C_SIGN_TABLE]: **THM_W13C_CHAMBER_REDUCTION.** Verified on all 11 canonical sets (`reproduce.sh`): `[12]` `(92,12,12,12)`, `DOUBLES_12` `(92,12,12,12)`, `TRIPLES+1_12` `(168,36,36,38)`, `TWOGRID` `(16,8,8,6)`, `E12a` `(240,14,22,8)` (8 tie-only signs at `t in {1,5,7,11}/12` tying `{6,18}`), `W32` `(1500,66,66,48)`, `V6PP_12` `(288,24,24,16)`, `ODDS_2N_12` `(118,20,4096,17)` (3978 tie-only + 98 rescued by `t=1/2`), `COPRIME_POW_12` `(384,44,44,24)`, `SQRT_4x4` `(396,124,208,72)` (84 tie-only at `t=1/8` etc.), `{1,3,4,7}` `(16,4,4,4)`. (All tuples are `(|S_real|, |S_open_adm|, |S_adm|, |Lambda^* cap Z|)`.)

Step 15 [uses OBJ_W13C_LPLUS]: **Exact 2-Runner `L^+`.** Given distinct `u,v in Z_{>0}`, put `g=gcd(u,v), u_0=u/g, v_0=v/g` with `u_0<v_0`. Solve `u_0 a === (v_0-u_0)/2 (mod v_0)` if `u_0===v_0 (mod 2)`, else `u_0 a === (v_0-1-u_0)/2 (mod v_0)`, with `0<=a<v_0`. At `t_0=(2a+1)/(2v)`, `{vt_0}=1/2` and `{ut_0}=1/2` (same parity) or `1/2-1/(2v_0)=1/2-g/(2v)` (opposite parity). Since `v_0>=2`, `L^+({u,v}) >= 1/2-g/(2*max(u,v)) >= 1/4` (sharp at `{1,2}` and `{1,4}`).

Step 16 [uses Step 15]: **3-Runner `L^+` — Cases C1 & C3.** Fix `0<u<v<w` and target `[1/32,1/2]` (complement length `17/32`).
- **C1 (`w<=16u`):** `t=1/(2w)` gives `wt=1/2` and `1/32<=ut<vt<1/2`.
- **C3 (`w>16u, v in {2g,3g}`, `g=gcd(u,v)`):** Take `t_0=1/(4g)` for `(g,2g)`, `1/(2g)` for `(g,3g)`, `1/(6g)` for `(2g,3g)`. Sliding `t=t_0-eps` over `eps in [0,1/(8g)]` keeps `t>0` (`t_0>=1/(6g)`), `{ut} in [1/12,1/2]`, `{vt} in [1/8,1/2]`, while `w*eps` sweeps length `w/(8g)>2>17/32`, forcing `{wt} in [1/32,1/2]` (either `eps=0`, or drop `{wt_0}-1/2` if `>1/2`, or drop `{wt_0}+1/2` if `<1/32`).

Step 17 [uses Steps 15–16]: **3-Runner `L^+` — Case C2 (`w>16u, v/g>=4, 15w>=17v`).** Step 15 yields `t_0=(2a+1)/(2v)` with `{vt_0}=1/2` and `{ut_0}>=3/8`. Slide `t=t_0-eps`:
- If `15u<=11v`, let `E=15/(32v)` (`t_0-eps>=1/(32v)>0`): `{vt} in [1/32,1/2]`, `{ut}>=3/8-(11/15)(15/32)=1/32`, and `wE>=17/32`.
- If `15u>11v`, then `w>16u>(176/15)v>11v`; let `E=1/(16v)` (`t_0-eps>0`): `{vt} in [7/16,1/2]`, `{ut}>=3/8-1/16=5/16`, and `wE>11/16>17/32`.
In both cases `w*eps` hits `[1/32,1/2]`.

Step 18 [uses Steps 16–17]: **3-Runner `L^+` — Cases C4a & C4b (`w>16u, v/g>=4, v<w<(17/15)v`).** Put `d=w-v`; then `0<d<(2/15)v<(15/32)v` and `u/v<(17/15)/16=17/240<1/14`.
- **C4a (`d>=4u`):** Set `m=floor(d/(2u))`. Then `1/(4u)=1/(2u)-1/(4u)<=1/(2u)-1/d<m/d<=1/(2u)`. Pick the largest `t=(2a+1)/(2v)<=m/d`, so `m/d-1/v<t<=m/d`. Then `t>1/(4u)-1/(14u)>0`, `{vt}=1/2`, `ut in (1/4-1/14,1/2] subset [1/32,1/2]`, and `{wt}=1/2-d(m/d-t) in (1/2-d/v,1/2] subset [1/32,1/2]`.
- **C4b (`1<=d<4u`):** Set `lo=1/(32u), hi=min(1/(2u),15/(32d))`. Then `hi-lo>=15/(128u)-1/(32u)=11/(128u)>1/(14u)>1/v`. Pick the largest `t=(32a+1)/(32v)<=hi`, so `lo<hi-1/v<t<=hi`. Then `t>0`, `{vt}=1/32`, `ut in (1/32,1/2]`, and `{wt}=1/32+dt in (1/32,1/2]`.

Step 19 [uses Steps 15–18]: **THM_W13C_LPLUS_LOW_ARITY.** Steps 15–18 prove `L^+({u,v,w})>=1/32` for all distinct `u,v,w in Z_{>0}` (verified on all 230698 primitive triples with `w<120` in `reproduce.sh`, zero failures). Upper bound `1/8` is attained by `{1,2,4}` and `{1,3,4}` (open: is `1/8` exact for all triples?).

Step 20 [uses THM_W13C_LPLUS_LOW_ARITY, BARRIER_W12C_RANK_ONE, THM_W12C_SCHUR_SIGNS]: **Scale-Free Local Arity Barrier (Lower).** For `r=2`, every `sigma in {+1,-1}^k` is `2`-locally admissible for every `V` (`k>=3`) by `BARRIER_W12C_RANK_ONE`. For `r=3`, take `V=[k]` and `sigma=(+)^k in Sigma_real([k])`. For every `k>=3` (`q>=4`), `THM_W12C_SCHUR_SIGNS` forces `b=0`, and `t>=1/q` gives `kt=k/(k+1)>1/2`, so `sigma` is infeasible. Yet for every `q=k+1>=32` and every 3-subset `S subset [k]`, Step 19 gives `L^+(S)>=1/32>=1/q`, so `sigma|_S in Sigma_adm(S;q)` (verified empirically for all `q>=8`; open: `r>=4` threshold `inf_{|S|=r} L^+(S)>0`).

Step 21 [uses Step 20, THM_W12C_SCHUR_SIGNS]: **BARRIER_W13C_LOCAL_ARITY (Upper).** On `V=[k]` (`k>=3, P_0=floor(q/2)+1<=k`), build a binary addition chain `S subset [1,P_0]` for `P_0`: take `1,2,4,...,2^b` (`b=floor(log_2 P_0)`) and add remaining set bits of `P_0` sequentially, using `|S|<=2b+1` elements (all in `[k]`). Since `1 in S`, normalize `b_1=0`; each doubling/addition triple in `S` uniquely forces `b_s=0` (`THM_W12C_SCHUR_SIGNS`). Then `t>=1/q` and `P_0*t<=1/2` contradict `2P_0>q`, so `r_*([k],(+)^k)<=2*floor(log_2 P_0)+1`.

Step 22 [uses THM_W12C_WINDING_DUAL, BARRIER_W12C_GENERIC_TRUNCATION]: **`l_infty` Relation Test Model.** On `V=[k], k>=3, q=k+1, P_0=floor(q/2)+1`, fix `sigma=(+)^k` and `w=0` (`b=0`). For `m=m^+-m^- in Lambda_{[k]}` (disjoint supports, `p=||m^+||_1, n=||m^-||_1>=1`), `|w(m)-c_+ dot m|<=rho||m||_1` fails (for `m` or `-m`, WLOG `m`) iff `2p>nq`.

Step 23 [uses Step 22]: **Exact Lower Bound on `||m||_infty`.** Suppose `||m||_infty<=C` and `2p>nq`. Put `a_i=m^+_i in {0,...,C}`. Then `sum a_i=p` and `sum i*a_i=sum j*m^-_j<=n(q-1)`. Hence `2a_1+a_2 >= sum_{i>=1}(3-i)a_i = 3p-sum i*a_i >= 3p-n(q-1)`. With `p>=floor(nq/2)+1`: if `nq` is even, `3p-n(q-1)>=n(q/2+1)+3>=q/2+4`; if `nq` is odd, `3p-n(q-1)>=n(q/2+1)+3/2>=(q+5)/2`. In both parities the minimum occurs at `n=1` and equals `3P_0-q+1`, giving `3C>=2a_1+a_2>=3P_0-q+1`. Also `a_1+a_2<=p` gives `a_1>=2p-n(q-1)>=2P_0-q+1` (`n+2>=3` for even `q`; `n+1>=2` for odd `q`). Thus `C >= C_*^+(q) := max(2P_0-q+1, ceil((3P_0-q+1)/3))`.

Step 24 [uses Steps 22–23, THM_W12C_SCHUR_SIGNS]: **BARRIER_W13C_LINF_DEPTH (Sharpness).** Let `C=C_*^+(q)`. For `q>=4`, if `2C>P_0`, set `a_1=C, a_2=P_0-C, a_3=0`; else set `a_1=a_2=C, a_3=P_0-2C in [0,C]` (since `3C>=3P_0-q+1>=P_0+2`). Put `s=a_1+2a_2+3a_3`. Then `4<=P_0<=s<=q-1=k` (for `q=4`, `a_1=3, s=3, m=3e_1-e_3` directly; for `q>=5`, `s>=4>3` unless `q=5` where `a_1=2,a_2=1,s=4>2`). Thus `m=a_1 e_1+a_2 e_2+a_3 e_3-e_s in Lambda_{[k]}` has `||m||_infty=C` and `p=P_0, n=1`, violating `w=0`. For all `q>=4` except `q in {5,7}`, `C-1>=2` (since `C>=3`), so all Schur triples `e_i+e_j-e_{i+j}` (`||m||_infty<=2`) are included and force `w=0` uniquely: NO global winding rejects `(+)^k` at `||m||_infty<=C-1`.

## Open Next Steps (Non-Closing Notes)
- Close `inf_{|S|=3} L^+(S)` (`in [1/32, 1/8]`) and determine whether `inf_{|S|=r} L^+(S) > 0` for all `r>=4` (would prove `r_*([k], (+)^k) -> infinity` for every fixed `r`).
- Combine `THM_W13C_CHAMBER_REDUCTION` with global `Lambda_V^*` geometry to explain why `|Sigma_open_adm(V)| / |Lambda_V^* cap Z_V| <= 2` on all 11 canonical sets (far below `k+1`).
