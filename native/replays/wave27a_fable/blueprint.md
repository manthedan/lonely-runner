# Wave 27A blueprint: kernel decoupling, single-gap LRC, half-threshold free-width law

Base: `native/` at `25e8ee98` (325 claims); `native/` was resynced to 394 claims during the run and the card checks pass against it too. Replay: `sh reproduce.sh` (exact `int`/`Fraction`, about 5 s).
Verdicts. Q1: proved, any partition of V. Q2: Path A is false at the half threshold (`W*max <= 2/sqrt(m)` on an explicit family), the single-interval route is capped, and a multi-interval Parseval bound removes the width from the criterion.

## Notation

- N1. `0<d<1/2`, `B_v(d)={t : ||vt||<d}`, `G_d`, `W_d` as in `OBJ_W16B_GOOD_SET`. `V = S ⊔ F` (slow, fast), `r=|S|`, `s=|F|`, `H=max S`, `W=W_d(S)`.
- N2. Excess of a probability density `phi` on an interval of length `W`: `E_phi(v) = sup_x phi(B_v(d)-x) - 2d`. `U_w` is the uniform density on an interval of length `w`.
- N3. `Phi_alpha(m) = inf_{|U|=m} W_{alpha/m}(U) * max U`. `Phi(m)` is the same at `d=1/(2m+1)` (half threshold).
- N4. `Gamma_1(F) = sum_{v,v' in F} min(F)/lcm(v,v')`, between `sum_v min(F)/v` and `s^2`.

## Q1. Exact decoupling and the single-gap theorem

- Step 01 [master inequality]: if `I` is an interval inside `G_d(S)`, `phi` a density on `I` and `sum_{v in F} phi(B_v(d)) < 1`, then `G_d(V) ∩ I` has positive measure, and since `{t : ||vt||=d for some v}` is finite, `L(V) > d`. Nothing here uses an ordering of the speeds.
- Step 02 [periodization identity]: let `phi = U_{w_1} * ... * U_{w_m}`, `sum w_i <= W`, `v w_i = n_i + f_i` with `n_i` integer and `0<=f_i<1`, `A_i` an arc of length `f_i` in `R/Z`. Pushing `phi` forward by `t -> vt mod 1` gives the density `(prod(n_i+f_i) - prod f_i + 1_{A_1}*...*1_{A_m}) / prod(n_i+f_i)`, because convolving with a constant gives a constant. Hence `E_phi(v) = (sup_J ∫_J 1_{A_1}*...*1_{A_m} - 2d prod f_i) / prod(v w_i)` over arcs `J` of length `2d`, and `E_phi(v)=0` as soon as one `v w_i` is an integer.
- Step 03 [m=1, uses THM_W20A_HARMONIC_CEILING]: with `f={vW}`, `E_1(v) = (min(f,2d) - 2df)/(vW) <= 2d(1-2d)/(vW)`, equality iff `{vW}=2d`. The bound in the brief is the exact maximum.
- Step 04 [m=2, Fejér]: with `N=vW/2`, `f={N}`, `g=min(f,1-f)`: `E_2(v) = d(2f(1-f)-d)/N^2` if `d<=g`, and `g^2(1-2d)/N^2` if `d>=g`. So `E_2(v) <= 2d(1-2d)/(vW)^2`, equality iff `vW` is an odd integer, and `E_2(v)=0` iff `vW` is an even integer. The maximiser centres an arc on the peak.
- Step 05 [order m]: from Step 02, `sup(1_A^{*m}) <= f^{m-1}`, so `E_m(v) <= f^{m-1} min(2d(1-f), f(1-2d)) (m/(vW))^m <= 2d (m-1)^{m-1}/(vW)^m`. By Fourier series, `E_m(v) <= 4 d zeta(m) (m/(pi vW))^m`, rational for even `m`: `(8/3)d/(vW)^2`, `(512/45)d/(vW)^4`. With `m = floor(pi vW/e) >= 2` this is at most `(2 pi^2/3) d e^{-m}`.
- Step 06 [one speed, optimal kernel]: if `vW>=1` then `U_{floor(vW)/v}` has excess exactly 0, which is optimal since the mean of `x -> phi(B_v(d)-x)` is `2d`. B-splines are not optimal: their excess is positive unless `vW/m` is an integer. If `vW<1` every density has positive excess and `sup_x phi(B_v(d)-x) >= max(2d, 1/(floor(vW/(2d))+1))` (cover the support arc by that many arcs); `U_W` gives `min(1, 2d/(vW))`, which is not optimal in general.
- Step 07 [annihilator kernel]: if `sum_{v in F} 1/v <= W`, put `phi = *_{v in F} U_{1/v} * U_{W - sum 1/v}`. Each factor `U_{1/v}` averages `B_v` over a full period, so `phi(B_v(d)-x) = 2d` exactly for every `v in F` and every `x`.
- Step 08 [hybrid]: annihilate `A ⊂ F`, leaving width `w_0 = W - sum_{A} 1/v > 0` for a uniform factor. For `v` outside `A` the mass is at most `2d + 2d(1-2d)/(v w_0)`.
- Step 09 [single-gap theorem, uses 01, 03-08]: let `2ds<1` and `W>0`. Each of the following forces `L(V)>d`:
  (H1) `sum_F 1/v < W(1-2ds)/(2d(1-2d))`; (H2) `sum_F 1/v^2 < W^2(1-2ds)/(2d(1-2d))`; (H4) `sum_F 1/v^4 < 45 W^4(1-2ds)/(512 d)`;
  (A) `sum_F 1/v <= W`; (Hy) `sum_{F minus A} 1/v < w_0(1-2ds)/(2d(1-2d))`. `S` may be any `r`-subset of `V`.
- Step 10 [uniform threshold]: `min(F)*W > kappa` suffices with `kappa_1 = 2ds(1-2d)/(1-2ds)`, `kappa_2 = sqrt(kappa_1)`, `kappa_m = (m/pi)(4 zeta(m) ds/(1-2ds))^{1/m}`, or `min(F)*W >= s`. At `d=1/(k+1)`: `kappa_1 = 2s(k-1)/((k+1)(k+1-2s))`. If `1-2ds>=c` then `kappa_1 <= (1-c)/c`, so `m=1` already gives `O(1)` and Fejér is not needed. At `s=k/2`: `kappa_1 ~ k`, `kappa_2 ~ sqrt(k)`, `kappa_A = k/2`, and `m ~ ln(2k)` gives `kappa ~ (e/pi) ln(2k)`.
- Step 11 [inductive ratio, uses THM_W16B_UNIT_GAP_FLOOR]: assume `L(S)>=1/(r+1)` and `d=1/(k+1)`. Then `W*H >= 2s/((r+1)(k+1))`, so `min(F)/H > R_ind(k,r) = (k-1)(r+1)/(2r-k+1)` forces `L(V)>1/(k+1)` for every `(k-1)/2 < r < k`. `R_ind` decreases in `r`: it is `k` at `r=k-1` (the known top gap), about `rho k/(2 rho-1)` at `r=rho k`, and `(k-1)(k+2)/2` at `r=k/2`. Higher order does not beat `k`: Fejér gives at best about `sqrt(2) k` (at `s=k/3`), and `k sqrt((k+1)/2)` at `s=1`.
- Step 12 [unconditional ratio, uses THM_GAIN55]: `L(S) > 211/(400r)` for `r>=2`. For `r>=2`, `2r>=k`, `400r<211(k+1)` (nonempty for every `k>=3`): `min(F)/H > R_unc(k,r) = 400 r s (k-1)/((2r-k+1)(211(k+1)-400r))` forces `L(V)>1/(k+1)`. Optimum `r ≈ 0.51375 k`, `R_unc < 661 k` (limit `660.66 k`); `R_unc(3,2)=200/11`, `R_unc(4,2)=320/17`. Fejér: about `101.6 k` at `r ≈ 0.509 k`. With a floor `c_0/r` in place of `211/(400r)` the constant is `2/(2c_0-1)^2`. The trivial floor `1/(2r)` only works at `r=k/2`, `k` even, and gives the cubic ratio `k^2(k-1)/2`.
- Step 13 [unordered example]: `S={1,2,30}`, `F={25}`, `d=1/5`: `W=1/50`, `25W=1/2>2d`, so `L({1,2,25,30})>1/5` although `25<30`.

## Q2. The free-width law

- Step 14 [floors]: `W_d(gU)=W_d(U)/g`; `W_d` decreases in `d`, so `Phi_alpha(m) >= Phi(m)` for `alpha<=m/(2m+1)`. Arc count: `G_d(U)` has at most `sum u <= mH` components and measure `>= 1-2dm`, so `Phi_alpha(m) >= (1-2 alpha)/m`. Lipschitz: `Phi_alpha(m) >= 2(211/400-alpha)/m` for `m>=2`, and `>= 2(1/(m+1)-alpha/m)` under LRC. At the half threshold these read `(22m+211)/(200m(2m+1))` and `2m/((m+1)(2m+1))`.
- Step 15 [exact table, box-exhaustive over gcd-1 `m`-subsets of `[1,N]`]: minimum of `W_d(U)*max U`, with a minimiser.

| m | N | d=1/(2m+1) | d=1/(2m) | d=1/(3m) | d=2/(5m) | d=9/(20m) |
|---|---|---|---|---|---|---|
| 2 | 40 | 2/5 {1,2} | 1/4 {1,2} | 1/2 {1,2} | 2/5 {1,2} | 13/40 {1,2} |
| 3 | 30 | 1/3 {1,3,4} | 5/18 {1,3,4} | 4/9 {1,3,4} | 16/45 {1,3,4} | 19/60 {1,3,4} |
| 4 | 26 | 3/10 {1,4,5,6} | 1/4 {1,3,4,5} | 2/5 {1,5,6,7} | 33/100 {1,4,5,6} | 237/800 {1,4,5,6} |
| 5 | 20 | 3/11 {1,3,4,5,7} | 9/40 {1,3,4,5,7} | 1/3 {1,6,7,8,9} | 3/10 {1,6,7,8,9} | 11/40 {1,6,7,8,9} |
| 6 | 17 | 31/130 {1,4,7,9,10,11} | | | | |

  Larger boxes `N=22` (m=5), `N=19` (m=6) give the same minima (search, not replayed). Annealing at the half threshold reached (sets in `verify.py` `SEARCHED`, replayed) `145/663` (m=8), `11/57` (m=9), `5/29` (m=14), `41/344` (m=21), all between `0.54/sqrt(m)` and `0.65/sqrt(m)`. `[m]` gives `1-(m+1)d`, any set with `max/min < 1/d-1` gives `>= 1-d-d*max/min`, quadratic residues mod `p ≡ 3 (4)`, `p<=199`, stay above `0.17`.
- Step 16 [two-block family]: `U_{m,j} = [1,j] ∪ [m+1, 2m-j]`, `n=2m+1`, `d=1/n`, `H=2m-j`. The interval `[2/n, (2-d)/H]` is a component: its left end is the arc end of `m+1`, its right end the arc start of `2m-j` near `2/H`, and inside it every `ut` with `u<=j` lies in `[2u/n, 1/2)`, every block `ut` in `[1+d, 2-d]`. So `W*H >= (2j+1)/n`.
- Step 17 [Farey arcs]: let `m>=4j`, `N=m-j`. Call `t` Farey if `||qt|| < 1/N` for some `q<=j`; take `q` minimal, `t = a/q + rho/q` with `gcd(a,q)=1`, and by `t -> -t` assume `rho>0`. The arcs for different `a/q` are disjoint since `N>2j`. Speed `q` forces `rho>=d` on the free set. For a block speed `u`, `||ut||<d` iff `dist(ua+u rho, qZ) < qd`; as `u rho` lies in `(1/2, 2+j/N)`, the hits are `|u rho-1|<qd` with `ua ≡ -1 (q)` (class `C_1`) and `|u rho-2|<qd` with `ua ≡ -2 (q)` (class `C_2`).
- Step 18 [inside a Farey arc]: let `[rho_1,rho_2]` be free. Let `u_a` be the largest member of `C_1` in the block with `u_a rho_1 <= 1-qd`. If `u_a+q` is in the block then `(u_a+q) rho_1 >= 1+qd`, which needs `2u_a <= n-q`, impossible for `u_a>=m+1`. So `u_a >= H-q+1` and `rho_2-rho_1 <= (1-qd)/(H-q+1) - d = j/(n(H-q+1))`.
- Step 19 [inside a Farey arc, continued]: if no such `u_a` exists then `rho_1 >= (1+qd)/(m+q)`. Let `u_c` be the largest member of `C_2` in the block with `u_c rho_1 <= 2-qd` (it exists since `m>=4j`). If `u_c+q` is in the block then `u_c > 2m-2j-q` and `rho_2-rho_1 <= q(2n-q-2u_c)/(n u_c(u_c+q)) < q(4j+q+2)/(n(2m-2j-q)(2m-2j))`. Otherwise `u_c >= H-q+1` and `rho_2-rho_1 <= (2-qd)/(H-q+1) - (1+qd)/(m+q) = (3q(m+1)+(n+q)(j-1))/(n(H-q+1)(m+q))`. Dividing by `q` and multiplying by `H`, the last term is `(2j+1)/n` at `q=1` and smaller for `q>=2`.
- Step 20 [non-Farey points, uses the three-distance theorem]: if `t` is free and not Farey, let `q_k <= N < q_{k+1}` be consecutive convergent denominators of `t`. Then `||q_k t|| < 1/N` gives `q_k >= j+1`, and the `N` points `{ut}`, `u` in the block, have every gap at most `||q_{k-1}t|| + ||q_k t|| < 1/(j+1) + 1/(N+1)`. All block points move forward with speed `>= m+1` in `t`, so the component of `t` has width at most `(gap - 2d)/(m+1)`.
- Step 21 [ceiling]: a component containing a non-Farey point obeys Step 20, any other lies in one half-arc of Step 17. Hence for `m>=4j`: `(2j+1)/n <= W*H <= max over q<=j of the terms of Steps 18-19, and (H/(m+1))(1/(j+1)+1/(m-j+1)-2/n)`.
- Step 22 [rate]: with `j=floor(sqrt(m))` the ceiling is below `2/(j+1) < 2/sqrt(m)` for `16<=m<=4000` (exact check); in general the Farey terms are at most `(2j+1)/n` up to `1+O(j/m)` and `(2j+1)(j+1) < 2n`. So `Phi(m) <= 2/sqrt(m)` and `Phi(m)*log m -> 0`. Exact values `W*H = (2j+1)/(2m+1)`: `3/11` (m=16), `11/51` (25), `13/73` (36), `5/33` (49), `17/129` (64), `19/163` (81), `7/67` (100), `25/289` (144), `29/393` (196), `11/171` (256).
- Step 23 [verdict on Path A]: no bound `W_{1/(2m+1)}(U)*max U >= c` or `>= c/log m` holds. The window is `(22m+211)/(200m(2m+1)) <= Phi(m) <= 2/sqrt(m)`, with lower end `2m/((m+1)(2m+1))` under LRC. The exponent in `[1/2,1]` is open; the search data sit near `0.6/sqrt(m)`.
- Step 24 [single-interval cap, uses 10, 22]: a criterion that sees `S` only through `W` and `F` only through the numbers `vW` needs `kappa >= 2ds` (place `s` arcs of length `2d/v` end to end; a model statement with free arc offsets). Since `W_d` decreases in `d`, every `r>=k/2` has an `r`-set with `W_{1/(k+1)}*H <= 2/sqrt(r)`. With `s>=ck` the guaranteed ratio from one interval is therefore at least `ds*sqrt(r)`, of order `sqrt(k)`, against the `O(k)` of Steps 11-12. The route cannot reach `O(1)` or `O(log k)`.
- Step 25 [multi-interval Parseval]: let `Delta>0`, `T=G_{d+Delta}(S)`, `lam=λ(T)>0`, `eps=Delta/H`, `psi` the triangle density of half-width `eps`, `mu = psi * 1_T/lam`, supported in `G_d(S)`. Then `sum_{v in F} |mu(B_v(d))-2d| <= (2d/lam) sum_{n≠0} tau_F(n) psihat(n) |1_T^(n)|` with `tau_F(n)=#{v in F : v|n}`. Cauchy–Schwarz, `sum_{n≠0}|1_T^(n)|^2 = lam(1-lam)` and `sum_{i≠0} psihat(i l)^2 <= 2/(3 eps l)` (Parseval on period `1/l`; for `2 eps l>1` use `1/(45(eps l)^4)`) give `sum_F |mu(B_v)-2d| <= 2d sqrt(2(1-lam) Gamma_1(F)/(3 lam eps min F))`.
- Step 26 [criterion]: if `2ds<1` and `min(F)/H > 8 d^2 (1-lam) Gamma_1(F) / (3 lam Delta (1-2ds)^2)` then `L(V)>d`. No interval width appears.
- Step 27 [unconditional instance, uses THM_GAIN55]: `d=1/(k+1)`, `r>=2`, `2r>=k`, `400r<211(k+1)`, `Delta=211/(400r)-d`, `lam>10^-14`: `min(F)/H > 3200 r(k+1) Gamma_1/(3 lam (2r-k+1)^2 (211(k+1)-400r))` suffices. At `r ≈ 0.5183 k` this is about `5.41*10^4 * (Gamma_1/s)/lam`, independent of `k`. So fast sets with `Gamma_1 = O(s)` (pairwise coprime with `min F >= s` gives `Gamma_1 <= 2s`) have an `O(1)` gap ratio, with constant about `5.4*10^18`. It beats `661k` only when `k > 8*10^15 Gamma_1/s`. `Gamma_1 <= s^2` always, which returns `O(k)`.
- Step 28 [sub-half thresholds]: for `alpha<1/2` a consecutive top block below `m/alpha` leaves a component with `W*H` about `(1-2 alpha)/(1-alpha)`, so Step 16 does not transfer. Annealing gives `2/9` (alpha=1/3, m=20) and `2353/11900` (alpha=2/5, m=20), both replayed and still falling roughly like `1/sqrt(m)`. Open.

## Barrier ledger

| Route | Ceiling | Status |
|---|---|---|
| B-spline order `m`, one speed | excess `>0` unless `vW/m` is an integer; `U_{floor(vW)/v}` has excess 0 for `vW>=1` | beaten (Step 06) |
| Uniform threshold `min(F) W >= kappa` | `2ds <= kappa <= min(kappa_1, sqrt(kappa_1), s, ~(e/pi)ln(2k))`; sharp up to 2 when `2ds<=1/2` | gap open near `2ds=1` |
| Inductive single gap via Lipschitz floor | `k` at `r=k-1`, `rho k/(2 rho-1)` at `r=rho k`; higher B-spline order does not help | closed (Step 11) |
| Unconditional single gap via Lipschitz floor | `660.66 k` (m=1), `101.6 k` (Fejér); needs `0.5k<=r<0.5275(k+1)` | closed (Step 12); do not tune |
| `Phi(m) >= c` or `c/log m` (Path A) | false: `Phi(m) <= 2/sqrt(m)` | FALSIFIED (Step 23) |
| Single interval with true widths | ratio `>= ds*sqrt(r)`, order `sqrt(k)` for `s>=ck` | BARRIER (Step 24) |
| Multi-interval Parseval | `O(Gamma_1/s)` ratio; constant `~5*10^18` from `lam>10^-14`; needs `1-2ds>=c` | proved (Steps 25-27) |

Objects needed next: a measure floor `λ(G_{theta/r}(U)) >= lam_0` with `theta>1/2` and usable `lam_0` (replaces `10^-14`), and a ceiling for `Gamma_1(F)/s` over all `s`-sets (`Gamma_1 <= sum gcd(v,v')/sqrt(vv')`, so the Bondarenko–Seip GCD-sum bound would give `s^{o(1)}`; external, not in the DAG).

## Replay

`python3 -OB verify.py`: closed forms of Steps 03-08 on rational grids; Step 09 against `oracle.exact_L` on 1,300+ instances per criterion; ratio algebra of Steps 10-12; the table of Step 15; Steps 16-22 for `10<=m<=60`, `j<=m/4` and the listed exact values; Step 25 on small instances; card schema, ID collisions and references against `native/`.
