# Wave 11C Blueprint — Coloring-Subshift `Sigma_V` -> Linear Rotation Gap (Path B: Sharp Barrier)

**Verdict:** Path B (Sharp Barrier). Neither a proper `(k+1)`-coloring's spectral measure `nu_f` (even balanced, all `k+1` colors used) nor constant `omega = chi_f = chi_c = chi = 4` forces a `1/(k+1)`-lonely (or even `Omega(1)`) linear rotation. Sharp extra condition forcing linearity: single-harmonic concentration `gamma_pm(r) > cos^2(pi/C)`.

**Toolbox Note:** `oracle.exact_L` skips reduced fractions whose denominator properly divides `2u` or `v+-u` (e.g., returns `1/4` instead of `1/3` on `[1,5,10,11]`). `reproduce.sh` uses a divisor-complete `exact_L_complete` without modifying `oracle.py`.

## Part I — Spectral Measure & Oracle-First Results (`OBJ_COLORING_SPECTRAL`, `THM_COLORING_SPECTRAL_ID`)

- **Step 1 [uses OBJ_COLORING_SPECTRAL]:** Let `V subset Z_{>0}`, `|V|=k>=1`, and let `f: Z/PZ -> Z/CZ` (`C>=2`) be a proper `C`-coloring of `G(Z,V)` (`f(n+v) != f(n)` for all `n in Z/PZ, v in V`). For `C=k+1`, `oracle.greedy_periodic_coloring(V)` always yields such an `f`.
- **Step 2 [uses Step 1]:** Set `g_m(n) = e(m*f(n)/C)` (`e(x)=exp(2*pi*i*x)`), `g_m_hat(r) = (1/P) sum_{n=0}^{P-1} g_m(n) e(-rn/P)`, and `w_f(r) = (1/(C-1)) sum_{m=1}^{C-1} |g_m_hat(r)|^2 >= 0` for `r in Z/PZ`.
- **Step 3 [uses Step 2]:** By Parseval on `Z/PZ`, `sum_{r=0}^{P-1} w_f(r) = 1`, and `w_f(P-r) = w_f(r)` since `g_{C-m} = conj(g_m)`.
- **Step 4 [uses Step 2]:** Using `(1/(C-1)) sum_{m=1}^{C-1} e(m*(a-b)/C) = (C*1_{a=b} - 1)/(C-1)` and autocorrelation `A_f(d) = #{n in Z/PZ : f(n+d)=f(n)}`, expand `|g_m_hat(r)|^2`:
  `w_f(r) = (1/((C-1)P)) sum_{d=0}^{P-1} (C*A_f(d)/P - 1) cos(2*pi*r*d/P)` (exact autocorrelation identity).
- **Step 5 [uses Step 2]:** Let `rho_c = |f^{-1}(c)|/P`. Since `sum_{m=0}^{C-1} |g_m_hat(0)|^2 = C*sum_{c=0}^{C-1} rho_c^2` and `|g_0_hat(0)|^2 = 1`, we obtain `w_f(0) = (C*sum_c rho_c^2 - 1)/(C-1)`. By Cauchy-Schwarz `w_f(0) >= 0` with equality iff `rho_c = 1/C` for all `c` (`f` balanced). Since `V != empty`, at least 2 colors appear, so `w_f(0) < 1`.
- **Step 6 [uses Steps 2,3,4]:** For every `v in V`, properness gives `A_f(v) = 0`, so `sum_{r=0}^{P-1} w_f(r) cos(2*pi*v*r/P) = -1/(C-1)` identically (`oracle.verify_coloring_cosine_bound_exact`).
- **Step 7 [uses Steps 5,6]:** Define the normalized probability measure `nu_f = (1/(1-w_f(0))) sum_{r=1}^{P-1} w_f(r) delta_{r/P}` on `T\{0}`. Then for every `v in V`:
  `int_T cos(2*pi*v*t) d nu_f(t) = (-1/(C-1) - w_f(0))/(1 - w_f(0)) <= -1/(C-1)` (so `<= -1/k` when `C=k+1`).
- **Step 8 [uses Step 7, oracle.CANONICAL_SETS]:** Greedy `(k+1)`-coloring screen (`nu_f` mass on `{t : min_v ||vt|| >= 1/(k+1)}`):
  - `EX_CONSEC_12` (`P=13`, `w_0=0`): lonely mass `1.0000`; `EX_DOUBLES_12` (`P=26`, `w_0=0`): `1.0000`; `EX_ODDS_2N_12` (`P=2`, `w_0=11/24`): `1.0000`.
  - `EX_TWOGRID_ZERO` (`P=8`, `w_0=1/16`): `0.5690`; `EX_V6PP_12` (`P=41`, `w_0=0.1338`): `0.4405`; `EX_TRIPLES_PLUS1_12` (`P=36`, `w_0=1/144`): `0.1961`; `EX_N12_CAP` (`P=108`, `w_0=0.0369`): `0.0270`.
  - `EX_COPRIME_1347` (`P=8`, `cyc=[0,1,0,1,2,3,2,3]`, `w_0=1/16`): **lonely mass `0` (exact!)**, `supp(nu_f) = {1/8,3/8,4/8,5/8,7/8}`, `max_{supp} min_v ||vt|| = 1/8 < 1/5 = L(V)`.
  - `EX_COPRIME_POWERS_12` (`P=16`, `w_0=3/16`, 4 colors used): **lonely mass `0` (exact!)**, `supp(nu_f) = {1,3,5,7,8,9,11,13,15}/16`, `max_{supp} min_v ||vt|| = 1/16 < 1/13 < 1/6 <= L(V)`.

## Part II — Barrier 1: Non-Lonely Spectrum of Balanced `(k+1)`-Colorings (`EX_COLORING_NONLONELY`, `BARRIER_NONLONELY_SPECTRUM`, `FALSE_SPECTRUM_CONTAINS_LONELY`)

- **Step 9 [uses EX_COLORING_NONLONELY]:** For every integer `m>=3`, set `P=2^m`, `k=P/2-1`, `C=k+1=P/2`, and define
  `V_m^{spec} = {1,3,...,P/2-1} U {P/2+1,...,P-5} U {P/2}`.
  Cardinality check: `P/4 + (P/4-2) + 1 = P/2-1 = k` (for `m=3`: `{1,3,4}`, `k=3, C=4, P=8`; for `m=4`: `{1,3,5,7,8,9,11}`, `k=7, C=8, P=16`).
- **Step 10 [uses Step 9]:** Define `f_m: Z/PZ -> {0,...,C-1}` by `f_m(4j) = f_m(4j+2) = j` and `f_m(4j+1) = f_m(4j+3) = P/4 + j` for `0 <= j < P/4`. Each color class has exact size `2` (`rho_c = 1/C` for all `c`), so `f_m` is balanced and uses all `k+1` colors.
- **Step 11 [uses Step 10]:** Check monochromatic differences: `f_m(n+d) = f_m(n)` holds iff `d in {0, 2, P-2} (mod P)`. Since every `v in V_m^{spec}` is odd or equals `P/2 >= 4`, `v notin {0, 2, P-2} (mod P)`, so `f_m` is a proper balanced `(k+1)`-coloring of `G(Z, V_m^{spec})`.
- **Step 12 [uses Steps 4,10,11]:** Exact autocorrelation: `A_{f_m}(0) = P`, `A_{f_m}(2) = A_{f_m}(P-2) = P/2`, and `A_{f_m}(d) = 0` otherwise. Substituting into Step 4 with `C = P/2` gives `w_{f_m}(0) = (1/((C-1)P))(C + 2*(C/2) - P) = 0`, and for every `1 <= r <= P-1`:
  `w_{f_m}(r) = (C/((C-1)P))(1 + cos(4*pi*r/P)) = (1 + cos(4*pi*r/P))/(P-2) = 2*cos^2(2*pi*r/P)/(P-2)`.
- **Step 13 [uses Step 12]:** Exact spectrum check: `w_{f_m}(r) = 0` iff `r in {P/4, 3P/4}`. Every remaining `r in {1,...,P-1}\{P/4, 3P/4}` lies in `supp(nu_{f_m})`. In particular `r=1 in supp(nu_{f_m})` (since `cos(2*pi/P) > 0` for `P>=8`).
- **Step 14 [uses Steps 9,13]:** Clearance on `supp(nu_{f_m})`:
  - If `r in supp(nu_{f_m})` is even, then `v = P/2 in V_m^{spec}` gives `||v*r/P|| = ||r/2|| = 0`.
  - If `r in supp(nu_{f_m})` is odd, let `u = r^{-1} mod P` (`1 <= u <= P-1`, odd). Either `u <= P/2-1` or `P-u <= P/2-1`; in both cases `v = min(u, P-u) in V_m^{spec}` gives `||v*r/P|| = 1/P`.
  - Hence `max_{t in supp(nu_{f_m})} min_{v in V_m^{spec}} ||v*t|| = 1/P = 1/(2(k+1))`.
- **Step 15 [uses Step 9]:** True clearance satisfies `L(V_m^{spec}) > 1/(k+1) = 2/P` for all `m>=3`:
  - For `m=3`: `V_3^{spec}={1,3,4}`, `t=3/7` gives `min_v ||v*t|| = 2/7 > 1/4 = 1/(k+1)`.
  - For `m>=4` (`P>=16`): take `t = (P-1)/(2P) = 1/2 - 1/(2P)`. For `v=P/2`, `||v*t|| = ||P/4 - 1/4|| = 1/4 >= 4/P > 2/P`. For every odd `v in V_m^{spec}`, `v <= P-5`, so `||v*t|| = 1/2 - v/(2P) >= 5/(2P) > 2/P`.
- **Step 16 [uses Steps 12,14,15]:** Therefore `nu_{f_m}` puts mass `0` on `{t : min_v ||vt|| >= 1/(k+1)}` (and mass `0` on `L(V_m^{spec})`-lonely times) for every `m>=3`, even though `f_m` is balanced (`w_{f_m}(0)=0`) and uses all `k+1` colors. This proves `BARRIER_NONLONELY_SPECTRUM` and kills `FALSE_SPECTRUM_CONTAINS_LONELY`. (At `m=3`, weights are purely rational: `1/6` at `{1/8,3/8,5/8,7/8}`, `1/3` at `1/2`; at `m=4`, exact in `Q(sqrt(2))`: `(2+-sqrt(2))/28`, `1/14`, `1/7`.)

## Part III — Barrier 2: `chi_c(G(Z,V))` vs `1/L(V)` and `P_min(V; C)` (`EX_CHIC_LT_LIN`, `BARRIER_CHIC_LT_LIN`, `THM_PMIN_VS_L_INV`, `FALSE_CHIC_EQ_LIN`)

- **Step 17 [uses OBJ_COLORING_SPECTRAL]:** Chain of inequalities for any finite nonempty `V subset Z_{>0}` and any `C >= chi(G(Z,V))`:
  `omega(G(Z,V)) <= chi_f(G(Z,V)) <= chi_c(G(Z,V)) <= chi_c^{lin}(G(Z,V)) = 1/L(V) <= P_min(V; C)`.
  Proof of `chi_c <= 1/L(V)`: for `t*` attaining `L(V)=delta>0`, `n -> n*t*/delta (mod 1/delta)` places adjacent vertices at circular distance `>=1`. Proof of `1/L(V) <= P_min(V; C)`: if `G(Z/PZ, V)` is `C`-colorable then `P \nmid v` for all `v in V`, so `t=1/P` yields `||v/P|| >= 1/P` for all `v in V`.
- **Step 18 [uses Step 17]:** Tightness and reverse-gap: `1/L(V) = P_min(V; k+1)` holds on `V=[k]` (`k+1`). Conversely, `P_min(V; k+1)/(k+1)` is unbounded even for `k=2, gcd(V)=1`: set `V = {1, M_*}` with `M_* = lcm(1..M)` (`M>=2`). Then every `1<=P<=M` divides `M_*`, so `P_min(V; 3) >= M+1`, while `t = 1/2 - 1/(2*M_*)` gives `||M_* t|| = 1/2` and `||t|| = 1/2 - 1/(2*M_*)`, so `L(V) >= 1/2 - 1/(2*M_*)`. This proves `THM_PMIN_VS_L_INV`.
- **Step 19 [uses EX_COPRIME_1347]:** Smallest pairwise-coprime strict gap: `V={1,3,4,7}` (`k=4`) has `K_4` clique `{0,3,4,7}`, period-`8` proper `4`-coloring `[0,1,0,1,2,3,2,3]`, and `L(V)=1/5` (`p_5=0`, `t=1/5` attains `1/5`). Thus `omega=chi_f=chi_c=chi=4 < 5 = 1/L(V) = P_min(V;5)` while `P_min(V;4)=8`.
- **Step 20 [uses EX_CHIC_LT_LIN]:** Unbounded gap family: for every `m>=2`, set `P=2^m` and `W_m = {v in [1, P^2] : v odd or v == P/2 (mod P)}`.
- **Step 21 [uses Step 20]:** Chromatic values of `W_m`: `{0,1,P/2,P/2+1}` is a `K_4` clique (differences `{1, P/2-1, P/2, P/2+1} subset W_m`, since `P/2+1 <= P^2` for `P>=4`). The map `h_m(n) = 2*floor((n mod P)/(P/2)) + (n mod 2)` is a proper period-`P` `4`-coloring of `G(Z, W_m)` (odd `v` flips parity; `v == P/2 (mod P)` flips `floor((n mod P)/(P/2))`). Thus `omega = chi_f = chi_c = chi = 4` for all `m>=2`.
- **Step 22 [uses Step 20]:** Exact minimum period `P_min(W_m; 4) = P`: for every `1<=d<P`, if `d` is odd then `d in W_m`; if `d=2^a b` (`1<=a<=m-1`, `b` odd, `b < P/2`), then `v = b*(P/2)` satisfies `d | v`, `v == P/2 (mod P)`, and `v < P^2/4 < P^2`, so `v in W_m`. Thus no `d<P` is a valid period; combined with Step 21, `P_min(W_m; 4) = P = 2^m`.
- **Step 23 [uses Step 20]:** Exact `L(W_m) = 1/P = 2^{-m}` (Dirichlet proof). Lower bound `L(W_m) >= 1/P` follows from Step 17 and Step 21. For the upper bound, fix any `t in R`. By Dirichlet's theorem on `P*t` with parameter `P`, choose `1<=q<=P` and `a in Z` with `eta := q*P*t - a` satisfying `|eta| <= 1/(P+1) < 1/P`. Write `q = 2^s q'` with `s>=0`, `q'` odd (`1<=q'<=P`).
- **Step 24 [uses Step 23]:** Case 1 (`2^{s+1} | a`): take `v = q'*(P/2)`. Then `v == P/2 (mod P)` and `1 <= v <= P^2/2 < P^2`, so `v in W_m`, and `v*t = (a+eta)/2^{s+1} == eta/2^{s+1} (mod 1)`, giving `||v*t|| <= |eta|/2^{s+1} < 1/(2P) < 1/P`.
- **Step 25 [uses Step 23]:** Case 2 (`2^{s+1} \nmid a`): write `a = 2^r a'` with `0<=r<=s`, `a'` odd, and set `Q = 2^{s-r} P >= P`. Pick odd `u_0 in {1,3,...,Q-1}` with `u_0*a' == 1 (mod Q)`, set `u_1 = Q - u_0` (odd, `u_1*a' == -1 (mod Q)`), and set `v_i = q'*u_i`. Both `v_i` are odd with `1 <= v_i < q'*Q <= q*P <= P^2`, so `v_0, v_1 in W_m`. Also `v_i*t = u_i*a'/Q + u_i*eta/(2^s P)` with `u_i*|eta|/(2^s P) < (Q/P)/(2^s P) = 1/(2^r P) <= 1/P`.
  - If `eta <= 0`: `v_0*t == 1/Q - u_0*|eta|/(2^s P) (mod 1)` lies in `(-1/P, 1/P]`, so `||v_0*t|| <= 1/P`.
  - If `eta > 0`: `v_1*t == -1/Q + u_1*eta/(2^s P) (mod 1)` lies in `[-1/P, 1/P)`, so `||v_1*t|| <= 1/P`.
- **Step 26 [uses Steps 21,22,24,25]:** Therefore `L(W_m) = 2^{-m}` and `chi_c^{lin}(G(Z, W_m))/chi_c(G(Z, W_m)) = 2^{m-2} -> +infty`, proving `BARRIER_CHIC_LT_LIN` and killing `FALSE_CHIC_EQ_LIN`. (Structural reason: `Z/4Z` accommodates two independent `Z/2Z` parity/dyadic cocycles, whereas `W_m` decouples `L` from `chi_c`; contrast `OPEN_CHI3_GE_THIRD`: `chi<=3` shows 0 counterexamples to `L(V)>=1/3` across all 3-colorings mod `P<=12`, all 3-sets in `[1,16]`, random 3-colorable circulants `P<=25`, and `{1,3,9}`/`{3,4,5}` extensions.)

## Part IV — Exact Condition on `f in Sigma_{V,C}` Forcing Linearity (`THM_SINGLE_MODE_DOMINANCE`)

- **Step 27 [uses Step 1]:** Exact iff (1-mode cyclic / Kronecker coloring): `L(V) >= 1/C` iff there exists `alpha = r/P in T` such that `f(n) = floor(C*{n*alpha})` is a proper `C`-coloring of `G(Z,V)`. Proof: writing `s = (r*v) mod P`, bucket `0 = {x in Z/PZ : C*x/P < 1}` contains `{0, s}` iff `s < P/C`; symmetrically avoiding collisions on `n-v` requires `P-s >= P/C`, i.e., `||v*r/P|| >= 1/C`. Conversely `||v*r/P|| >= 1/C` shifts `C*x/P` by `in [1, C-1] (mod C)`, preventing equal floors. (Note: `L(V)` is always attained at a rational `r/P`.)
- **Step 28 [uses Steps 2,27]:** Sharp Parseval sufficiency (no linearity assumed on `f`): for any proper `C`-coloring `f: Z/PZ -> Z/CZ` (`C>=2`), let `g_1(n) = e(f(n)/C)` and `gamma_pm(r) = |g_1_hat(r)|^2 + |g_1_hat(-r)|^2` if `2r != 0 (mod P)` else `|g_1_hat(r)|^2`. By properness, `Re(g_1(n+v)*conj(g_1(n))) = cos(2*pi*(f(n+v)-f(n))/C) <= cos(2*pi/C)` for all `n, v`.
- **Step 29 [uses Step 28]:** By Parseval on `g_1`, `gamma_pm(r)*cos(2*pi*v*r/P) - (1 - gamma_pm(r)) <= sum_{s=0}^{P-1} |g_1_hat(s)|^2 cos(2*pi*v*s/P) <= cos(2*pi/C)`. Rearranging via `cos(2*theta) = 1 - 2*sin^2(theta)` yields `gamma_pm(r)*cos^2(pi*||v*r/P||) <= cos^2(pi/C)`. Hence whenever `gamma_pm(r) > cos^2(pi/C)`:
  (i) `r != 0` automatically (since `||0||=0` would give `cos(0)=1 < 1`), and
  (ii) `cos(pi*||v*r/P||) <= cos(pi/C)/sqrt(gamma_pm(r))` for all `v in V` (forcing `min_v ||v*r/P|| > 0`).
- **Step 30 [uses Step 29]:** Sharpness of `gamma_pm(r) > cos^2(pi/C)`: exact equality holds with `min_v ||v*r/P|| = 0` on `EX_ODDS_2N` (`r=0`, `f(n)=n mod 2`, `|g_1_hat(0)|^2 = cos^2(pi/C)`) and on `V_3^{spec}` (`C=4, P=8, r=4`, `|g_1_hat(4)|^2 = 1/2 = cos^2(pi/4)`).
- **Step 31 [uses Steps 27,29]:** Unconditional 1-mode constant: if `f(n) = floor(C*{r*n/P})` with `gcd(r,P)=1` and `C | P`, exact geometric summation gives `|g_1_hat(r)| = (C/P)*sin(pi/C)/sin(pi/P) >= sin(pi/C)/(pi/C) = sinc(1/C)`. Substituting into Step 29 gives `cos(pi*||v*r/P||) <= (pi/C)*cot(pi/C)`. Since `h(u)=(1-u^2/3)*sin(u)-u*cos(u)` satisfies `h(0)=0` and `h'(u)=(u/3)*(sin(u)-u*cos(u))>=0` on `(0,pi/2]`, `1 - u*cot(u) >= u^2/3` holds for all `u in (0,pi/2]`. Together with `cos(pi*x) >= 1 - pi^2*x^2/2`, this yields `||v*r/P|| >= sqrt(2/3)/C` for all `v in V` and all `C>=2`.
- **Step 32 [uses Steps 16,26,29]:** Why coloring-subshift fails LRC and what must replace it: `Sigma_{V,k+1}` admits multi-mode colorings (`EX_COLORING_NONLONELY`, `EX_CHIC_LT_LIN`) whose Fourier energy splits across modes with zero `1/(k+1)`-lonely support. Any coloring proof of LRC must enforce **single-harmonic concentration** `max_{\pi in S_C, r} gamma_pm(r; pi o f) > cos^2(pi/(k+1))` (beyond greedy/balancedness/constant-`chi_c`) — or pivot to non-coloring paradigms (`OPEN_CASE1_3N`, `OPEN_DUAL_LATTICE_ODD`, `OPEN_CHI3_GE_THIRD`).
