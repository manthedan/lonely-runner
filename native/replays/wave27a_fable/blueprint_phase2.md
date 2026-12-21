# Wave 27A Phase 2 blueprint: measure floor, uniform-kernel Parseval, elementary GCD sum, sub-polynomial single gap

Base: `native/` at `29cbb415` (394 claims). Phase 1 `blueprint.md` and `verify.py` are untouched; steps continue from Step 28. Replay: `sh reproduce.sh` (both verifiers, exact `int`/`Fraction`, about 7 s).
Verdicts. Synergy 1: the floor `λ(G_{d'}(S)) >= 1-d'/L(S)` is false, the audited inequality is the reverse, so `lam ≈ 0.013` and `112 Gamma_1/s` do not follow. The kernel constant improves from `8/3` to `2`, which is optimal for the Parseval step. Synergy 2: proved, `Gamma_1(F) <= s^{1+o(1)}` by a self-contained Poisson-Hölder argument. Goal: proved for all `k>=3` with constant `4.052*10^18`; the sub-polynomial form only takes over at astronomically large `k` (Step 50).

## Notation
- P1. Phase 1 N1-N4. `d'=d+Delta`, `T=G_{d'}(S)`, `lam=λ(T)`, `eps=Delta/H`, `mu = psi*1_T/lam` with `psi` uniform on `[-eps,eps]`.
- P2. `P_eps(l) = f(1-f)/(n+f)^2` where `2 eps l = n+f`, `n` integer, `0<=f<1`. `Q_eps(F) = sum_{v,v' in F} P_eps(lcm(v,v'))`.
- P3. `Gamma_beta(F) = sum_{v,v' in F} (min(F)/lcm(v,v'))^beta`. `G(F) = sum_{v,v' in F} gcd(v,v')/sqrt(vv')`. `h(a/b)=max(a,b)` for a reduced fraction.
- P4. `a(s)` is the bit length of `ceil(2 log2 s)-1`, at most `log2 log2 s + 2`. `Theta(s) = min(2 sqrt(s), 1 + min_{n>=1} s^{1/n} 6^n e^{n(1+8a(s))})`.

## A. Measure floor (Synergy 1)
- Step 29 [direction, uses THM_W22B_STAR_PROFILE]: `U_S(d)/d` is nonincreasing and `U_S(L(S))=1`, so `λ(G_{d'}(S)) <= 1-d'/L(S)` for `d'<=L(S)`, with equality for one runner. The proposed `>=` fails: `{1,2,3}`, `d'=1/8`: `11/24 < 1/2`; `[6]`, `1/9`: `23/135 < 2/9`; `{7,11,13}`, `1/8`: `1669/4004 < 3/4`; and every gcd-1 3-subset of `[8]` at `d' = L/2, 3L/4, 9L/10`.
- Step 30 [floors that hold]: (i) `lam >= 1-2 k_eff(S) d'` (union bound); (ii) `lam > 10^-14` at `d'=211/(400r)`, `r>=2` (THM_GAIN55); (iii) `lam >= 2(L(S)-d')/H` (one interval). `L(S)>=1/(r+1)` alone gives only (iii), and then Step 33 scales with `H`. Tight sets have `λ(G_{1/(r+1)}(S))=0`. So `L(S)>=1/(r+1)` yields no inductive multi-interval constant, and `R_ind` of Step 11 stays the inductive ratio.

## B. Uniform kernel
- Step 31 [exact Parseval sum]: for `psi` uniform on `[-eps,eps]`, periodising with period `1/l` gives `sum_{i≠0} |psihat(il)|^2 = P_eps(l)`. So `P_eps(l) <= 1/(2 eps l)`, `P_eps(l) <= 1/(16 eps^2 l^2)`, `P_eps(l)=0` iff `2 eps l` is an integer, and `P_eps(l) = 1/(2 eps l)-1` when `2 eps l<1`. Every density on `[-eps,eps]` has `sum_{i≠0}|psihat(il)|^2 >= 1/(2 eps l)-1`, so the constant `1/2` (Phase 1: `2/3`) cannot be lowered.
- Step 32 [master bound, as in Step 25]: `sum_{v in F} |mu(B_v(d))-2d| <= 2d sqrt((1-lam) Q_eps(F)/lam)`, with `Q_eps(F) <= Gamma_1(F) H/(2 Delta min F)` and `Q_eps(F) <= Gamma_2(F) H^2/(16 Delta^2 min(F)^2)`.
- Step 33 [criteria]: let `2ds<1`, `lam>0`. Each of these forces `L(V)>d`: (G1) `min(F)/H > 2 d^2 (1-lam) Gamma_1(F)/(lam Delta (1-2ds)^2)`, equivalently `sum_{v,v'} 1/lcm(v,v') < lam Delta (1-2ds)^2/(2 d^2 (1-lam) H)`; (G2) `min(F)/H > d sqrt((1-lam) Gamma_2(F)/lam)/(2 Delta (1-2ds))`; (Z) `2 eps' v` is an integer for all `v in F` and some `eps' <= eps` (then `Q=0` and every mass is exactly `2d`). No ordering of the speeds is used.
- Step 34 [measure transfer]: `mu <= 1/lam` pointwise, so `λ(G_d(V)) >= lam (1 - 2ds - 2d sqrt((1-lam) Q_eps(F)/lam))`. With `d'=1/(r+1)` and `d=1/(k+1)` the output is LRC-level measure for `V`, so Steps 33-34 iterate over blocks `F_1, F_2, ...` with `|F_i| <= |S|+|F_1|+...+|F_{i-1}|`.
- Step 35 [common-divisor lift, uses Step 02]: if `g=gcd(F)`, `2ds<1` and `g W_d(S) >= 1`, then `U_{floor(gW)/g}` inside a widest component gives every `v in F` mass exactly `2d`, so `L(V)>d`. `g >= H/(2(L(S)-d))` suffices; under `L(S)>=1/(r+1)`, `d=1/(k+1)` this is `g/H >= (r+1)(k+1)/(2s)`, balanced splits `r=s` included. A lift removes `sum 1/lcm` only when `F ⊂ gZ`. THM_W24B_POINTWISE_LIFT at `m=g` has `V_rem=S` and needs `r<(k+1)/2` (BARRIER_W24B_MAJORITY), the opposite side of `2r>=k`, so it cannot replace `Gamma_1` here.

## C. Constants
- Step 36 [general level]: `d=1/(k+1)`, `d'=x/r`, `λ(G_{x/r}(S)) >= lam_0`. (G1) reads `min(F)/H > c(k,r,x) ((1-lam_0)/lam_0) Gamma_1(F)/s` with `c = 2rs(k+1)/((x(k+1)-r)(2r-k+1)^2) <= phi_x(u) = 2u(1-u)/((x-u)(2u-1)^2)`, `u=r/(k+1)`. At the LRC level `x=r/(r+1)`: `c = 2(r+1)(k+1)/(2r-k+1)^2`, which is `6` at `r=3k/4`; there `lam_0 = λ(G_{1/(r+1)}(S))` has no universal floor (Step 30).
- Step 37 [unconditional, uses THM_GAIN55]: `x=211/400`, `lam_0=10^-14`, `r>=2`, `2r>=k`, `400r<211(k+1)`. Put `C_1(k,r) = 800 r (k+1)(10^14-1)/((2r-k+1)^2 (211(k+1)-400r))`. Then `min(F)/H > C_1(k,r) Gamma_1(F)` forces `L(V)>1/(k+1)`. `C_1 s <= phi(u)(10^14-1)` and `min phi = 40516.43` at `u=0.51834`, so the constant is `4.052*10^18 * Gamma_1/s`, which is `3/4` of the Phase 1 value `5.41*10^18`. `C_1(3,2) = (400/11)(10^14-1)`.
- Step 38 [Gamma_2 route]: with `C_2(k,r) = 200 r (k+1)/((211(k+1)-400r)(2r-k+1))`, (G2) reads `min(F)/H > C_2 sqrt((10^14-1) Gamma_2(F))`. With Step 40 and `r ≈ 0.5137k`: `min(F)/H > 4.74*10^9 sqrt((k+1) H_k)` suffices. This is below `661k` (Step 12) for `k >= 2*10^15`.
- Step 39 [other floors]: level `0.5355/r` (THM_GAIN71, measure not explicit): `1.88*10^4/lam_0`. Hypothetical levels `3/(5r)`: `820/lam_0`; `3/(4r)`: `47.5/lam_0`. Class `k_eff(S) <= kappa r`, `kappa<1`: `lam >= 1-2 kappa x`. For `S=[r]` (`k_eff = sum_{q<=r} phi(q)/q`), `k=2000`, `r=1300`, `x=0.74`: `lam >= 0.100` and the coefficient is `501`.

## D. Elementary bound for Gamma_1 (Synergy 2)
- Step 40 [rows]: for fixed `v`, `v' -> v'/v` is injective and `lcm(v,v')/min(F) >= h(v'/v)`. At most `M^2` rationals have height `<= M`, so the `i`-th smallest height in a row is `>= sqrt(i)`. Hence `Gamma_beta(F) <= s sum_{i<=s} i^{-beta/2}`: `Gamma_2 <= s H_s`, `Gamma_1 <= 2 s^{3/2}`. One row can reach order `sqrt(s)`, so row counting stops at `s^{3/2}`, i.e. at a ratio of order `sqrt(k)`.
- Step 41 [reduction]: `min(F)/lcm(v,v') <= gcd(v,v')/sqrt(vv') = prod_p p^{-|nu_p(v)-nu_p(v')|/2}`, so `Gamma_1(F) <= G(F)`.
- Step 42 [Poisson identity]: let `p_1..p_m` be the primes dividing elements of a finite set `D`, `r_j = p_j^{-1/2}`, `P_r(t) = sum_e r^{|e|} e^{iet} > 0` with mean 1, and `Phi(t) = sum_{v in D} e^{i<nu(v),t>}` on the `m`-torus. Then `G(D) = ∫ |Phi|^2 prod_j P_{r_j}(t_j) dt`.
- Step 43 [Hölder]: `∫|Phi|^2 = |D|` and `|Phi| <= |D|`, so `∫|Phi|^{2n/(n-1)} <= |D|^{(n+1)/(n-1)}` and `G(D) <= |D|^{1+1/n} prod_j ||P_{r_j}||_n` for every integer `n>=1`.
- Step 44 [norms]: `||P_r||_n <= sup P_r = (1+r)/(1-r)`. Also `∫P_r^n = sum_t N_t r^{2t}` with `N_t = #{e in Z^n : sum e=0, sum|e|=2t} <= C(n+t-1,t)^2 <= C(n+t-1,t) n^t`, so `∫P_r^n <= (1-n r^2)^{-n}` and `||P_{p^{-1/2}}||_n <= p/(p-n) <= 1+2n/p` for `p>=2n`.
- Step 45 [large primes]: split `F` by the part of `v` made of primes above `s^2`. Pairs in different classes have `gcd/sqrt(vv') < 1/s`, in total `< s`. Inside a class `D_q` the ratios are `s^2`-smooth and Step 43 applies; `sum_q |D_q|^{1+1/n} <= s^{1+1/n}`.
- Step 46 [assembly]: at most `n` primes are below `2n`, and `(sqrt(p)+1)/(sqrt(p)-1) < 6`. So `G(F) < s + s^{1+1/n} 6^n prod_{2n<=p<=s^2} (1+2n/p)` for every `n>=1`.
- Step 47 [primes]: `prod_{p<=x} p < 4^x` (induction, `C(2m+1,m) <= 4^m` is divisible by the primes in `(m+1,2m+1]`). So fewer than `2^{j+2}/j` primes lie in `(2^j, 2^{j+1}]`, and `sum_{p<=2^J} 1/p < 1/2 + 4 H_{J-1} <= 1/2 + 4a` when `J-1 < 2^a`.
- Step 48 [rate]: `Gamma_1(F)/s <= G(F)/s < 1 + s^{1/n} 6^n e^{n(1+8a(s))}` for every `n>=1`. Put `Lambda = ln 6 + 1 + 8a(s) <= 18.8 + 8 log2 log2 s` and `n = ceil(sqrt(ln s/Lambda))`: `Gamma_1(F)/s < 1 + exp(2 sqrt(Lambda ln s) + Lambda) = exp(O(sqrt(ln s lnln s)))`. So `Gamma_1(F) <= s Theta(s) = s^{1+o(1)}` for every `s`-set, with no external input. The rate equals the Aistleitner-Berkes-Seip rate for `G`; Bondarenko-Seip is sharper. Neither is used.

## E. Theorem
- Step 49 [sub-polynomial single gap, uses 33, 37, 38, 40, 48]: let `k>=3`, `V` a `k`-set, `S ⊂ V` with `|S|=r`, `r>=2`, `2r>=k`, `400r<211(k+1)` (such `r` exists for every `k>=3`), `F=V∖S`, `s=k-r`. If `min(F)/max(S) > C_1(k,r) Gamma_1(F)`, in particular if `min(F)/max(S) > C_1(k,r) s Theta(s)`, then `L(V)>1/(k+1)`. At `r = ceil(0.51834(k+1))` the threshold is `(4.052*10^18 + o(1)) Theta(k) = exp(O(sqrt(ln k lnln k))) = k^{o(1)}`. Also `min(F)/max(S) > 4.74*10^9 sqrt((k+1) H_k)` suffices at `r ≈ 0.5137k`. All speeds; nothing is assumed about `F` beyond the one gap.
- Step 50 [where each form applies]: `661k` (Step 12) for `k < 2*10^15`; `4.74*10^9 sqrt((k+1) H_k)` above that; the `k^{o(1)}` form of Step 48 is below `sqrt(s)` only near `s = 2^4000` (replayed: `Theta(2^4000) < 2^2000`, `Theta(2^40000) < 2^6667`). When `Gamma_1(F) = O(s)` the ratio is `O(1)` for every `k`, with constant `4.052*10^18`.

## F. Barrier check
- Step 51 [dual form]: with `n=lcm(F)` and `D={n/v}`: `Gamma_1(F) = (1/max D) sum_{d,d' in D} gcd(d,d') = (1/max D) sum_g phi(g) #{d in D : g|d}^2`. Every finite `D` arises.
- Step 52 [lower bound]: `F_s = {lcm(1..s)/d : d<=s}` has `Gamma_1 = (1/s) sum_{g<=s} phi(g) floor(s/g)^2 = (1/s) sum_{g<=s} g c(floor(s/g))`, where `c(m) > m^2/2` counts coprime pairs in `[m]^2` (as `sum_p p^{-2} < 1/2`). So `Gamma_1(F_s)/s >= (H_s-2)/2`. The true size is `(6/pi^2) ln s + O(1)`: `4.44988` at `s=1000`, `7.2434` at `s=10^5`. (G1) cannot give an `O(1)` ratio uniformly in `F`.
- Step 53 [extremal search]: `y`-smooth numbers up to `N` as `D` beat `[s]`. `19`-smooth up to `20000`: `s=1641`, `Gamma_1/s = 6.152` (`[s]`: `4.750`). `47`-smooth up to `200000`: `s=14114`, `Gamma_1/s = 9.458 = 0.99 ln s` (`[s]`: `6.054`). Farey fractions with denominators up to `30`: `s=278`, `4.337`. Squarefree divisor sets have `Gamma_1/s = prod_p (p+3)/(2p) <= 5/4`. Nothing above `ln s` was found; growth faster than every power of `ln s` is neither exhibited nor excluded.

## Barrier ledger (Phase 2)

| Route | Result | Status |
|---|---|---|
| Floor `λ(G_{d'}(S)) >= 1-d'/L(S)` | reverse of THM_W22B_STAR_PROFILE | FALSIFIED (Step 29) |
| Inductive constant from `L(S)>=1/(r+1)` | needs a measure floor; none exists at the LRC level (tight sets) | closed (Steps 30, 36) |
| Kernel constant in the Parseval step | `2`, optimal | closed (Step 31) |
| Row counting (heights) | `Gamma_1 <= 2s^{3/2}`, ratio of order `sqrt(k)` | closed (Step 40) |
| Poisson-Hölder | `Gamma_1 <= s exp(O(sqrt(ln s lnln s)))` | proved (Steps 41-48) |
| `O(1)` ratio from (G1) for all `F` | impossible, `Gamma_1/s >= (H_s-2)/2` on co-divisor sets | BARRIER (Step 52) |
| Lift in place of `sum 1/lcm` | exact when `F ⊂ gZ` and `g W >= 1`; the W24B lift needs `r<(k+1)/2` | proved, limited (Step 35) |
| Constant `4.052*10^18` | equals `min phi * (1-lam_0)/lam_0`; only a better measure floor changes it | open |

Objects needed next: a measure floor `λ(G_{x/r}(S)) >= lam_0` with `x>1/2` and `lam_0` far above `10^-14` (FALSE_W22B_MEASURE_LEVEL_35 rules out `11/100` at `x=3/5`); the true order of `sup Gamma_1/s` between `(H_s-2)/2` and `exp(O(sqrt(ln s lnln s)))`; a multi-interval criterion for `r` close to `k/2`, where `1-2ds -> 0`.

## Replay

`python3 -OB verify_phase2.py`: Step 29 on five witnesses and 156 3-set samples; Steps 31-34 with exact masses on 20 instances; Steps 33 and 35 against `oracle.exact_L` on 72 instances; the algebra and limits of Steps 36-39; Steps 40-47 (row heights, Hölder with exact norms for `n=2,3` on five sets, the counts `N_t`, primorials up to `2^16`) and the two instances of Step 50; the families of Steps 51-53; card schema, ID collisions and references against `native/`.
