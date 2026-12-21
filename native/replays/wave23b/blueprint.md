# Wave 23B blueprint: Cross-Audit (22B-P1, 20A-P2) & Measure-Amplification Strike

Base: `main/native/` @ `46bff82e` (265 claims). Targets: Wave 22B-P1 @ `1d5e869`, Wave 20A-P2 @ `3c7548e`. Replay: `./reproduce.sh`.

## I. Cross-Audit Scorecard

### A. Wave 22B Phase 1 (`1d5e869`, 9 cards: 5 thm, 1 falsified, 1 barrier, 2 open)
- **Verdict:** 6 upgraded `AUDITED`, 1 `FALSIFIED` confirmed, 2 `OPEN` retained. `verify.py` passed under `python3 -OB` (0 binary floats, explicit `AssertionError`).
- `THM_W22B_STAR_PROFILE` -> **AUDITED.** Steps 02, 05–09 verified incl. wraparound (cut circle at `x_0 not in B`, then subadditivity on `R/Z`) and sign checks (`lam(r_i-r_j)>=c_j-c_i`, `lam(r_j-r_i)>=c_j-c_i`, `c_j-lam*r_j = lam(c_j-r_j)-(lam-1)c_j`). Precision note: `U_V(d)-d*U_V'(d)=S_V(d)` holds at non-critical `d in (0,L)` and as right-derivative `U_V'(d+)` with right-limiting boundary arcs; at overtaking corners (e.g. `V={1,5}, d=1/4`), `U_V'` jumps up (`6/5 -> 14/5`), `S_V` jumps down (`2/5 -> 0`), and `U_V(d)/d` stays continuous and nonincreasing.
- `THM_W22B_PAR_GE_2` -> **AUDITED.** Steps 10–14 verified: equality squeeze via continuous `F_V`; Bezout distinctness `gcd(u,v)/(uv)<=1/v<=1/2`; Step 13(i) incl. `H=2`; Step 13(ii) `2n^2>(2n-1)(n+1)/2` and `(n+1)|2`.
- `THM_W22B_MEASURE_AMPLIFY` -> **AUDITED.** Steps 16–17 verified: `F_V(d)>=c>0` auto-implies `d<L` and `1-c>0`; strict `>1/N` equals `>=1/N` since `{f_V=d}` is finite.
- `THM_W22B_PAIR_MEAN` -> **AUDITED.** Steps 18–19 verified: tent identity on `0<=y<=x<=1/2`; `m(a,b)=1/4-m(b-a,b+a)/2=1/8+m(2a,2b)/4 => 1/6`.
- `THM_W22B_FAREY_MEAN` -> **AUDITED.** Steps 20–22 verified. Filled implicit Step 20 check: for `b/v<a/q`, `g(t)=vt-b` satisfies `g(t^*)=(v(a+a')-b(q+q'))/(q+q')>=1/(q+q')` at triangle peak `t^*=(a+a')/(q+q')`, so `g>=T` on `[a/q,a'/q']`. Row bound `2/k^2` and Mobius density `6/pi^2` verified.
- `FALSE_W22B_CONSEC_MIN_MEAN` -> **FALSIFIED** (confirmed: `23/210<7/60`, `41/504<2/21`, `32/495<37/504`, `2/15>1/8`).
- `BARRIER_W22B_MEAN_ROUTE` -> **AUDITED** (quantifier note: `2(k+1)L_bar([k])<1` is proved asymptotically via `12 ln 2/pi^2<1` and replayed for `3<=k<=50` plus `k=64,128`, not algebraically proved for all `k>=3`). `c_1<=32/99`, `2c_1<=64/99>0.5355` confirmed.
- `OPEN_W22B_MEAN_FLOOR`, `OPEN_W22B_PAR_GAP` -> **OPEN** (retained).

### B. Wave 20A Phase 2 (`3c7548e`, 6 cards: 4 thm, 1 falsified, 1 open)
- **Verdict:** 3 upgraded `AUDITED` (1 with surgical scope repair), 1 `PROVED_UNAUDITED` (`--full` deferred), 1 `FALSIFIED` confirmed, 1 `OPEN` retained. `verify_phase2.py` passed under `python3 -OB` (0 floats, 0 asserts).
- Note: Wave 20A Phase 1 IDs (`THM_W20A_HARMONIC_CEILING`, `THM_W20A_R1_TABLE`, `THM_W20A_R2_TABLE`, `OPEN_W20A_R2_ALL_K`) are not yet merged in `main/native/` @ `46bff82e`; recorded in `source` so `delta_claims.jsonl` validates cleanly against `46bff82e`. Phase 1 Step 03 (`min(theta,2d)-2d*theta<=2d(1-2d)`) independently verified.
- `THM_W20A_TOP_ACCELERATION` -> **AUDITED.** Steps 01–04 verified incl. `h=3`, `c in {0,1,h-1}` and `2<=c<=h-2`; `(*)` auto-implies `m_h<=n-2`; `r=1` converse at `2<=m<=n-2` verified; `t=1/n` attains `1/n` when `n` divides no `m_h*h`.
- `THM_W20A_R2_TIGHT_FAMILY` -> **AUDITED.** Step 05 verified: for `k=73 mod 210` (`k>=73`), `6|(k-1)`, `70|(k-3)`, `gcd(k-1,k-3)=2`, `n>=74>8` implies `n` divides neither `2h_i`; `k=73,283` engine-verified with strict controls; `r=3`, `k=23173` integer `star()` verified.
- `THM_W20A_R2_TABLE_EXT` -> **PROVED_UNAUDITED** (honest flag: `--full` 63<=k<=74 sweep ~4 min not replayed in this sprint).
- `FALSE_W20A_R2_STRICT_ALL_K` -> **FALSIFIED** (confirmed killed by `EX_W20A_K73_R2`).
- `THM_W20A_PRIME_WINDOW` -> **AUDITED (scope repair).** Steps 06–10 verified (`p_0<=2n-(2T-1)`, `b_1+h<n^2`, `b_2+h<n^3` for `r=2`, `b_i+h<n^{i+2}` for `r>=3` via `n>=4^{r-1}(r-1)!`). **Repair:** the last sentence `b_1+h<n^2 and b_i<=4(r-i+1)n b_{i-1}` holds ONLY on the contradiction branch `|P_h|>=T(r)` (not unconditionally when `|P_h|<T(r)`, e.g. `P_h=empty`).
- `OPEN_W20A_R2_CLASSIFICATION` -> **OPEN** (retained).

## II. Measure-Amplification Strike (Mission 2)

### A. Low-`B_T` / `g_2<=1` Wall: Exact Ceiling + Strict Break of `mu_* > 3/2`!
- **Notation:** Rescale `X` in `OBJ_MU_STAR_G2` to unit intensity, ordered factorial density `<=1`, `P(X((0,mu))=0)=0` (`mu=2c`). Under Palm `P_0` (`...<x_{-1}<x_0=0<x_1<...`), put `T_k=x_k`, `tau_j=x_j-x_{j-1}`, densities `h_k` of `T_k`, `H_k=sum_{j=1}^k h_j`.
- **Step 01 [uses THM_W22B_MEASURE_AMPLIFY] (Barrier: 1-gap `h_1<=1` ceiling):**
  By Campbell-Mecke, `0<=h_1(r)<=1`, `int h_1=1`, `int r h_1=1`, `p_0(L)=E_0[(T_1-L)_+]`.
  For `L in [1/2,3/2]`, `phi(r)=(r-L)_+-(3/2-L)(r-1/2)` is `<=0` on `[1/2,3/2]` and `>=0` outside; integrating against `h_1-1_{[1/2,3/2]}` yields `p_0(L)>=p_1^{LB}(L)=(3/2-L)^2/2` (attained by `T_1~Unif[1/2,3/2]`). For `L in [0,1/2]`, `p_1^{LB}(L)=1-L`.
  Exact identity: `3/4 - L/(2(1-p_1^{LB}(L))) = (3/2-L)(3L-1/2)/(8(1-p_1^{LB}(L))) >= 0` on `[1/2,3/2]` (`1/2` on `(0,1/2]`). Ceiling is **exact `3/4`**, attained uniquely at `L=3/2`.
- **Step 02 [uses THM_W22B_MEASURE_AMPLIFY, THM_COPRIME_3Q] (Barrier: `coprime-clearance` Eq. (8) ceiling):**
  Even replacing `p^{-1} int_U Y` by its idealized Poisson limit `mu|U|`, Eq. (8) at `p->0, T->inf, B_T->0` gives `p_owner(mu)=(3/2-mu)/(1+mu)` on `[1,3/2]` and `(1-mu^2/2)/(1+mu)` on `(0,1]`.
  Exact identity: `3/4 - mu/(2(1-p_owner(mu))) = (3-2mu)(2mu-1)/(4(4mu-1)) >= 0` on `[1,3/2]` (max `3/4` at `mu=3/2`), and `(1+mu)/(2+mu)<=2/3` on `(0,1]`.
  With actual Eq. (8)'s `L/(2p)|U|+(2mu^2+mu)/(2L)`, optimizing `L` yields `|U|=O((3/2-mu)^2)`, strictly `<3/4` for all `mu<3/2`. Records `BARRIER_W23B_G2_AMPLIFY`.
- **Step 03 (Bathtub + Palm foundations for `OBJ_MU_STAR_G2`):**
  Since `P(X((0,mu))=0)=0`, `X` hits every `(m*mu,(m+1)*mu)` a.s., so `P_0` exists with infinite points on both half-lines, Neveu shift `theta_{x_1}` preserves `P_0`, inversion gives `E_0[T_1]=1`, hence `E_0[T_k]=k` and `x_n-x_m =^d T_{n-m}` (`m<n`).
  For any `eta>0`, `(x,x+mu+eta)` contains `(q,q+mu)` for some `q in Q`, so `P_0(T_1<=mu)=1`.
  Ordered factorial density `<=1` + Campbell-Mecke gives `sum_{k>=1} P_0(T_k in A) = E_0[X(A)] <= |A|`, so `h_k>=0` exist with `sum_{k>=1} h_k<=1` a.e., hence `0<=H_k<=1` a.e., `int H_k=k`, `int r H_k=k(k+1)/2`.
  Bathtub lemma: for measurable `g:[0,b]->[0,1]` with `int g=s`, `int_0^b x g(x) dx - s^2/2 = int_0^b (x-s)(g(x)-1_{[0,s]}(x)) dx >= 0`.
- **Step 04 [uses 03] (`k=1` stability, `mu=3/2+eps`, `eps>=0`):**
  Put `v_1=int_0^{1/2} h_1`, `c_1=int_{3/2}^mu h_1<=eps`, `a_1=int_{1/2}^{3/2}(1-h_1)=v_1+c_1`, `L_1=int_0^{1/2}(1/2-r)h_1`.
  From `0=int_0^mu (r-1/2)(h_1-1_{[1/2,3/2]}) dr`: `L_1 + int_{1/2}^{3/2}(r-1/2)(1-h_1) dr = int_{3/2}^{3/2+eps}(r-1/2)h_1 dr <= eps+eps^2/2`.
  Bathtub gives `L_1>=v_1^2/2` and `int_{1/2}^{3/2}(r-1/2)(1-h_1)>=a_1^2/2`, hence (as `a_1>=v_1`) `v_1^2<=eps+eps^2/2`, `a_1^2<=2eps+eps^2`, `L_1<=eps+eps^2/2`, and `||h_1-1_{[1/2,3/2]}||_1 = 2a_1`.
- **Step 05 [uses 03, 04] (`H_k` stability, `k>=2`):**
  If `T_j=tau_1+...+tau_j<1/2` (`j>=2`), some `tau_i<1/(2j)`, so `(1/2-tau_i)_+>(j-1)/(2j)`. Union bound + Markov give `P_0(T_j<1/2)<=2j^2 L_1/(j-1)` and `E_0[(1/2-T_j)_+]<=P_0(T_j<1/2)/2<=j^2 L_1/(j-1)`.
  Thus `B_k=int_0^{1/2} H_k <= v_1 + L_1 sum_{j=2}^k 2j^2/(j-1)` and `L_k=int_0^{1/2}(1/2-r)H_k <= L_1(1 + sum_{j=2}^k j^2/(j-1))`.
  Put `A_k=int_{1/2}^{k+1/2}(1-H_k)`, `C_k=int_{k+1/2}^inf H_k` (`B_k+C_k=A_k`).
  From `0=int_0^inf (r-(k+1/2))(H_k-1_{[1/2,k+1/2]}) dr`: `int_{1/2}^{k+1/2}(k+1/2-r)(1-H_k) dr <= k B_k + L_k`.
  Bathtub on `g(x)=1-H_k(k+1/2-x)` gives `A_k^2 <= 2(k B_k + L_k)`. Also `||H_k-1_{[1/2,k+1/2]}||_1 = 2A_k`, hence `||h_k-1_{[k-1/2,k+1/2]}||_1 <= 2(A_k+A_{k-1})` (with `A_1:=a_1`).
- **Step 06 [uses 03-05] `THM_W23B_MU_STAR_GT_3Q` (`mu_* >= 3/2 + 10^{-8} > 3/2`!):**
  Under `P_0`, set `Z_n=e^{3 pi i (x_n-n)}` and `K=21`. By Step 03 (`x_n-x_m =^d T_{n-m}`):
  `0 <= (1/(K+1)) E_0|sum_{n=0}^K Z_n|^2 = 1 + 2 sum_{k=1}^K (1 - k/(K+1)) int_0^inf cos(3 pi (r-k)) h_k(r) dr`.
  Since `int_{-1/2}^{1/2} cos(3 pi u) du = -2/(3 pi) < -7/33` (using `pi < 22/7`) and `|cos|<=1`, this is at most
  `S_ub = 1 + 2 sum_{k=1}^{21} ((22-k)/22)(-7/33 + 2(A_k_ub + A_{k-1}_ub))` (with `A_0_ub=0`).
  At `eps=10^{-8}`, exact `Fraction` rational-ceiling square roots (`denom=10^{12}`) give `S_ub < -0.62 < 0` in `reproduce.sh`, contradiction! Hence **`3/2 + 10^{-8} <= mu_* <= 2`**, strictly breaking the `3/2` endpoint of `OPEN_MU_STAR_G2`! (At `eps=0` already `K=5` gives `1-10/(3pi)<0`.)
  Scope: applies to unit-window `OBJ_MU_STAR_G2`; transfer to variable-arc-length low-`B_T` speed sets remains `OPEN_W23B_MU_STAR_GAP`.

### B. All-`V` Wall: Exact Amplification Barrier!
- **Step 07 [uses THM_W22B_MEASURE_AMPLIFY] (Global 2-moment ceiling):**
  Write `X_d(t)=sum_{v in V} 1_{||vt||<d}`, `mu=2kd`, so `F_V(d)=1-mu+E[(X_d-1)_+]`. Knowing only `E[X_d]=mu`, `E[X_d(X_d-1)]=mu^2`, and `0<=X_d<=k`:
  - For `0<mu<=1`, `k>=2`: `P(X=1)=mu-mu^2/(k-1)`, `P(X=k)=mu^2/(k(k-1))`, `P(X=0)=1-mu+mu^2/k` is exact and nonnegative; amplification `<= 1/(2k(1-mu/k)) -> 1/(2k)`.
  - For `1<mu<=2`, `k>=2+(mu^2-2mu+2)/(mu-1)`: `p_k=(mu^2-2mu+2)/((k-1)(k-2))`, `p_2=mu-1-(k-1)p_k`, `p_1=2-mu+(k-2)p_k`, `P(X=0)=0` is exact and nonnegative!
- **Step 08 [uses THM_W22B_MEASURE_AMPLIFY] (Pairwise-coprime Hunter-Worsley tree ceiling):**
  For coprime `u<v` and `d in (0,1/2)`, changing variable `y=uv(t-j/v)` with `m=iv-ju` ranging bijectively over `Z` gives `mu(A_u(d) cap A_v(d)) = (1/(uv)) sum_{m in Z} f(m)`, where `f(x)=mu((-du,du) cap (x-dv,x+dv))` is nonnegative unimodal with integral `4d^2 uv` and max `2du`. Thus `sum_m f(m) <= 4d^2 uv + 2du`, i.e. `mu(A_u(d) cap A_v(d)) <= 4d^2 + 2d/v`.
  Rooting any spanning tree `T` of a pairwise-coprime `k`-set `V={v_1<...<v_k}` at `v_1` maps each `v_j` (`j>=2`) to its parent edge with `max(e_j)>=v_j>=j`, so `sum_{e in T} mu(A_u(d) cap A_v(d)) <= 4(k-1)d^2 + 2d sum_{j=2}^k 1/j = O((log k)/k^2)` at `d=c/k`. Amplification ceiling is `(1/(2k))(1+O((log k)/k))`.
- **Step 09 [uses THM_W22B_MEASURE_AMPLIFY, THM_GAIN55, THM_GAIN713] (`BARRIER_W23B_ALLV_AMPLIFY`):**
  Tiny-measure bounds (`c=10^{-14}`) boost by `1/(1-10^{-14})`; jumping from `0.53565/k` to `0.58/k` needs `F_V(0.53565/k)>=887/11600` (`~7.65%`), to `0.60/k` needs `10.725%`. Thus `THM_W22B_MEASURE_AMPLIFY` cannot break `0.5355/k` from 2-moment, Hunter-Worsley tree, or `10^{-14}`-measure inputs.

## III. Barrier Ledger & Open Bridges
- `BARRIER_W23B_G2_AMPLIFY`: 1-gap `h_1<=1` and idealized `coprime-clearance` Eq. (8) cap `THM_W22B_MEASURE_AMPLIFY` at exact `3/4` (bypassed by `THM_W23B_MU_STAR_GT_3Q`).
- `BARRIER_W23B_ALLV_AMPLIFY`: global 2-moment, coprime HW trees, and `10^{-14}`-measure bounds cap amplification at `1/(2k)+o(1/k)` or `0.53565/k + negligible` (pivot: `Omega(1)` measure at `d~0.535/k` or span defect in `OPEN_W22B_MEAN_FLOOR`).
- `OPEN_W23B_MU_STAR_GAP`: narrow `3/2 + 10^{-8} <= mu_* <= 2` (is `mu_*=2`?) and prove weak-limit transfer from `OBJ_MU_STAR_G2` to low-`B_T` speed sets (first narrow bands `[H,(1+delta)H]`, then variable arc lengths).
