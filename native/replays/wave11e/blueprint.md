# Wave 11E Cross-Audit Blueprint — Wave 11A (Phase 1 `blueprint.md`)

Target: `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-375b0ca0/blueprint.md` (Phase 1 only; `blueprint_phase2.md` / `phase2.py` ignored).
Baseline: `main/native/` @ `24246bd` (`PROTOCOL.md`, `objects.yaml`: 38, `claims.jsonl`: 71, `oracle.py` with P0-fixed `exact_L` and `gen_sqrt_grids(4)` = 16-element `{5,7,11,13}*[1..4]`).
Overall Verdict: **PASS-WITH-MINOR-FIX** — all 5 proof pillars survive ruthless adversarial audit; **1 genuine baseline mismatch found** (`THM_W11A_TABLE` certified the stale pre-`24246bd` 15-element `EX_SQRT_GRIDS_4x4 = {2,3,5,7}*[1..4]` rather than `24246bd`'s 16-element `{5,7,11,13}*[1..4]`), plus 3 minor wording tightenings. All 19 non-falsified/non-open Wave 11A cards upgraded `PROVED_UNAUDITED -> AUDITED` (plus 3 `FALSIFIED`, 1 `OPEN`; total 23 cards; first independent audit, not `DOUBLE_AUDITED`).

## 1. Master Audit Scorecard

| Claim / Area | Verdict | New Status | Key Audit Finding / Repair |
|---|---|---|---|
| `THM_W11A_MAX` (0.3) | PASS | `AUDITED` | Opposite slopes `(+u,-v)` incl. `u=v` cusp; no plateau since `|slope|=v>=1`; `M<=D=cos(2 pi L)`. |
| `THM_W11A_POOL` (1.1–1.2) | PASS | `AUDITED` | `z=(q E sum p_a^2 - 1)/(q-1)<1`; `C=-R/(1-R)` exact; `k=1` gives `R=1/2, C=-1`; circular rounds first. |
| `THM_W11A_COS` (1.3) | PASS | `AUDITED` | Hahn-Banach minimax + finite Gram-to-unitary Toeplitz SDP exact; optimal `nu` avoids `0` since `M<0`. |
| `THM_W11A_RIGID` (1.4–1.7) | PASS | `AUDITED` | Both `<=>` survive (`{1,2,4}`, `{1,3,4}` w/ `C=-1/3, M<-1/3`, `E12a`, `3[11]U{1}`). Minor note: 1.4 uniqueness is per strand mod `g` (`(q!)^g` colorings). |
| `THM_W11A_FRACTION` (1.4) | PASS | `AUDITED` | Fejér weights `2(q-v)/(kq)>0` force support on `{j/q}` and moments `-1/k`; symmetry fixes mass `1/k`, lonely `phi(q)/k`. |
| `BARRIER_W11A_CONTACTS` (1.8) | PASS | `AUDITED` | Exact `6(P_a+1/3)=4(x+1)(2x-1)^2(2x^2-1)^2`; `01012323` gives `z=1/16`, masses `(1/6,1/6,1/3)` at `(+-1/8,+-3/8,1/2)`; all contacts fail `1/5`. |
| `FALSE_W11A_MASS` (1.8) | PASS | `FALSIFIED` | Killed by `EX_W11A_OPTIMAL` (`V={1,3,4,7}`, `L=1/5`). |
| `THM_W11A_SUPPORT` (1.8) | PASS | `AUDITED` | Open-semicircle phase bound holds for all `q>=2` (`eps_n in [0,1/q)`, finite max `<1/q<=1/2`); `a/P!=0` survives DC deletion. |
| `THM_W11A_FLAT` (2.1–2.3) | PASS | `AUDITED` | `0..4H` unbreakable (squares stay in `0..4H-2`); non-monotone `D`, `gcd(u,v)>1`, `q=2`, `k=1..3` pass. Tighten circular phrasing to `delta in (0,1/2]`. |
| `THM_W11A_COST` (2.4) | PASS | `AUDITED` | Fixed-`P` mean `S in qZ`; `2H`-word digraph has `u+v<=2H`; Karp/LP dual `beta>=1/(4H+1)` when `L<1/q` (nonempty shift assumed). |
| `BARRIER_W11A_CUTOFF` (2.5) | PASS | `AUDITED` | `delta>1/4 => |K_uv|<=2-4delta<1 => 0`; `delta=1/4` rainbow squares only; `EX_W11A_QUARTER` gives `L=2/15`. |
| `FALSE_W11A_PERIOD` (2.6) | PASS | `FALSIFIED` | `P=4 floor(q/2), V=[1..q]\{2}` satisfies `P-2>q` (proper) and `P/2<=q, P>q` (kills unit & nonunit `a/P` for all `q>=4`). |
| `BARRIER_W11A_GROUP` (2.7) | PASS | `AUDITED` | Closed-walk invariance factors through `Z->A` (`{1,3}` fails `Z/3`); TU 1D kernel primitive vector in `{0,+-1}^k` (no `k>1` distinct `+` entries). |
| `THM_W11A_EDGE_SPECTRUM` (2.8) | PASS | `AUDITED` | Exact Parseval `E sum_{u<v} K_uv^2 = int(||a||^2 tr B - a* B a) dtau`; `a(t)=0 <=> t=0` under `gcd V=1`; `Sigma` realizability needed. |
| `FALSE_W11A_SCALAR` (2.9) | PASS | `FALSIFIED` | `EX_W11A_RELABEL`: `0123` vs `0132` on `[3], q=4` share all pooled lags; mean costs `0` vs `1`. |
| `THM_W11A_TABLE` (3.1–3.5) | **PASS-WITH-MINOR-FIX** | `AUDITED` | **Mismatch repaired:** `EX_SQRT_GRIDS_4x4.json` certifies pre-`24246bd` 15-elem `{2,3,5,7}*[1..4]` (`H=28, L=2/17`), NOT `24246bd` 16-elem `{5,7,11,13}*[1..4]` (`H=52, L=1/6`, `M` uncomputed). All 7 JSON certs + all rational rows independently verified. |
| `BARRIER_W11A_DEGREE` (4.1) | PASS | `AUDITED` | Odd `p, p nmid prod V`; `m<=k=q-1 => d=mb<2h`; `b=0 => P=1` works; `p=bq+1, m=k => d>=h` for all `k>=1`. |
| `THM_W11A_RANK` (4.2) | PASS | `AUDITED` | CRT gives `rank(mult by R) = witness pairs`; duplicate roots `zj^2` keep Vandermonde row corank `h-|S_bad|`; `s=0, h-1` exact; `W32@97: s=14, c_15=81`, sole pair `+-3`. |
| `THM_W11A_DOUBLE` (4.3) | PASS | `AUDITED` | Odd `M in (2q,3q], M nmid v`; `gcd(+-2,M)=1` shields nonunits; `M=5 (ell=2)` exact; `c ceil(ell/2) <= q-1` sharp. |
| `THM_W11A_MERSENNE` (4.4) | PASS | `AUDITED` | Odd `d>=5, M=2^d-1, q=(M-1)/2`; `ell=d`; `phi(M)>=sqrt(M)`; `c(5,7,9,11)=(3,9,24,88)`; `d>=13 => sqrt(M)>4d => c>=3`; interval nonempty & `<=q-1`. |
| `THM_W11A_NERVE` (5.1) | PASS | `AUDITED` | For `q>=3`, distinct-speed arc length sum `<=(2/3)(1+1/2)=1` => good cover; `omega` is a 1-cocycle on 2-simplices, exact iff `G_{1/q}!=empty`; `H_{>=2}=0`. |
| `BARRIER_W11A_EQUIV` (5.2–5.6) | PASS | `AUDITED` | `q>=5` vertex cover `>=3` proves nonanchor guarding; `q=3,4` exceptions exact; homotopy & `D_q` lift monotonicity pass. Minor note: "grid" = full `{j/q}` / `{j/(2q)}`. |
| `OPEN_W11A_BRIDGE` (6.1) | OPEN | `OPEN` | Properly isolates the open step (proper flat `0..4H` coloring / excluding `beta>0` at `q=k+1`). |

## 2. Adversarial Stress-Test Details

- **Step 1 (Flat Coloring `0..4H` & 3 Duals):**
  - Step 2.2 [uses `THM_W11A_FLAT`]: Walk `W` from `0` to `1` stays in `[0,2H-1]` (`x in [0,H-1]`, `+v -> <=2H-1`, `-H` if `>=H`). For `i+v<=2H-1`, every square vertex lies in `[0, 4H-2] subset [0, 4H]` (2 vertices of slack!). Equal steps `u=v` commute tautologically.
  - Step 2.3 [uses Step 2.2]: `+u/-v` wrap walk mod `u+v` stays in `[0, u+v-1] subset [0, 2H-1]`, yielding `0 in (au)(I_u - I_v)`, so `I_u` intersect pairwise; 1D Helly gives `alpha`, `t=alpha/q` (valid for `alpha<0` since `c_v in qZ`). Exhaustive check on `[2,3]` at `q=4` found **9,169/14,676** flat words with non-monotone `D(i)` (`<0` or `>=q`) — **100% extracted a valid `t`**. Pairwise non-coprime `V={6,10,15}` (`gcd V=1`), `H=1`, `q=2` (`[1,3]`) all pass.
  - Step 2.4 & 2.8 [uses `THM_W11A_COST`, `THM_W11A_EDGE_SPECTRUM`]: Verified `beta=0` via Bellman-Ford on `2H`-word graphs for `[1,2]@q=3` (`|S|=6, |E|=6`) and `[1,3]@q=3` (`|S|=48, |E|=78`), and exact `Fraction` Parseval identity on both letter (`[1,2,3]` `0123` vs `0132`: `0` vs `1`) and circular (`[1,3,4]/4`, `EX_W11A_QUARTER/4`) inputs. Check transpose sign: cross term `-E[(U^u-I)Y_v (U^v-I)Y_u] = -int a_u conj(a_v) dS_{vu}` yields `||a||^2 tr B - a* B a` identically.
- **Step 2 (Rigidity `M=-1/k <=> h_top=0 <=> V=g[1..k]`):**
  - Step 1.5–1.6: Closure under positive differences forces `V = m[1..k]`. Absent `u-v` allows precoloring `H-u, H-v` alike (`0<=H-u<H-v<=H-1`), filling remaining positions in increasing order (`<=k-1` earlier since `H` cannot occur, `<=1` later since both share color `0`), forcing out-degree `>=2`. On any branchless sink SCC (cycle), `|{f(n-v)}|=k` implies `|{f(n+v)}|=k` via `n'=n+u+v`, so in-degree is `1` globally (isolated). Thus the branching state reaches a branching sink with positive-entropy Markov chain `mu`.
  - Step 1.7: If `M=-1/k`, `P_a+1/k` is nonzero (constant term `1/k>0`), so its zero set `E` has size `r<=2H`. Then `supp(sigma_1) subset E`, so `Q(U) Z_0 = 0` `mu`-a.s. (`Q=prod(z-e(t_j))`), forcing `f(n)` deterministic from `f[n-max(r,H)..n-1]`, contradicting branching.
  - Non-grid adversarial checks: `{1,2,4}` has `M<=-1/2<-1/3` (at `t=1/3`); **`{1,3,4}` has `C=-1/3` via `01012323` yet `M<-1/3` rigorously certified** by exact `Fraction` Taylor upper bounds on `cos` at `{(27/200, 68/200), (77/200, 68/200), (1/2, 64/200)}` (all 3 moments `<-0.338`). Thus `C=-1/k` fails rigidity while `M=-1/k` holds.
- **Step 3 (Scalar Spectral Barrier `{1,3,4,7}`):**
  - Exact `Fraction` check: `L=1/5` at `1/5, 2/5`; `a=(1,2,2,1)/6` polynomial identity exact; `01012323` (`q=5`) yields `probs=(1,0,1/2,0,0,0,1/2,0)`, `z=1/16`, normalized `nhat=(1,-1/3,1/3,-1/3,-1/3,-1/3,1/3,-1/3)`, exact `Z[sqrt(2)]` DFT masses `(0, 1/6, 0, 1/6, 1/3, 1/6, 0, 1/6)`; all dual contacts `{+-1/8, +-3/8, +-1/6, 1/2}` have `min_v d(vt) <= 1/6 < 1/5`.
- **Step 4 (Exact Cosine Table & Interval Certificates):**
  - Independently rewrote the integer-interval (`S=10^82, R=10^38`) Newton/Banach contraction checker, Chebyshev `T, T', T''` recurrences, synthetic division, Bernstein subdivision, `h=2` odd-speed lifts (`RANDOM3/7` via `isqrt`, `RANDOM5` via exact `2x2` Vandermonde identity `11 theta_i in 2 pi Z`), and exact `Fraction` rational proofs (`EX_TRIPLES_PLUS1_12`: `v=1` in `(1/3,2/3)` gives `cos<-1/2<-1/11`; `EX_TWOGRID_ZERO`: `v=3` gives `-(2/3)/sqrt(2)<-1/3`; `E12a`: exact Bernstein min `>=0`).
  - **Caught baseline drift:** All 7 JSON certificates match and confirm `floor(10^6 M)`, **except** `EX_SQRT_GRIDS_4x4.json` certifies `EX_W11A_SQRT15 = {2,3,5,7}*[1..4]` (`|V|=15, H=28, L=2/17, floor=-139060`), NOT `24246bd`'s `EX_SQRT_GRIDS_4x4 = {5,7,11,13}*[1..4]` (`|V|=16, H=52, L=1/6`).
- **Step 5 (Algebraic & Wave 11D Topology Cross-Check):**
  - Verified `W32@p=97` (`m=31, d=62, s=14, c_15=81`, `R_poly` nonzero solely at square `9 = (+-3)^2`), `Step 4.2` boundaries (`b=0`, `s=0`, `s=h-1`, repeated roots `z j^2`), `EX_W11A_PERIOD` (`q=4..40`), `Mersenne` (`d=5,7,9,11,13,15`, exact `c` and `sqrt(M)>4d`).
  - Verified `Step 5.4` nonanchor guard (`q=3..8` exact: fails iff `q=3` or `(q=4, W=(1,2))`), `Step 5.1` nerve cocycle on 9 canonical sets + `{1,3,4,7}`, `EX_V6PP_12` sole anchor `13` with empty `26`-grid.
  - **Wave 11D Compatibility (`BARRIER_DM_EQUIV_TOPOLOGY`, `THM_COMP_NERVE_EXACT`):** **100% compatible.** Wave 11D fixes `m` (killing `D_m` loops whenever `2m|v_r, m|v_s`, plus full `m=2` classification) and restricts nerve good-cover proof to `delta<1/4`; Wave 11A advances equivariance to the target denominator `m=q=k+1` (strictly stronger on `q>=5`) and extends nerve good-cover exactness to `q>=3` (`delta<=1/3`) via the 1-cocycle `omega`. Consistent on `2q|a_1, q|a_2` (empty `2q`-grid, `inf<1/q`) and `q=4, V={1,2,8}` (empty `8`-grid, no `4|v_s`, sole anchor forces witness).

## 3. Surgical Repairs Applied in Delta Cards & Minor Notes

1. **`THM_W11A_TABLE` (`delta_claims.jsonl`) & `EX_W11A_SQRT15` (`delta_objects.yaml`):** Replace `"All ten oracle sets"` with the 9 unchanged `24246bd` canonical sets plus `EX_W11A_SQRT15 = {2,3,5,7}*[1..4]` (`|V|=15, H=28, L=2/17, floor(10^6 M)=-139060`). Explicitly record that `24246bd`'s `EX_SQRT_GRIDS_4x4 = {5,7,11,13}*[1..4]` (`|V|=16, H=52, L=1/6`) is outside Wave 11A's `M` table.
2. **`THM_W11A_FLAT` (`delta_claims.jsonl`):** Clarify circular separations `delta in (0, 1/2]` (matches Step 2.3).
3. **`BARRIER_W11A_EQUIV` (`delta_claims.jsonl`):** Clarify "grid" = full `{j/q}` / `{j/(2q)}` so "no anchors" already gives grid witness `1/q = 2/(2q)`.
4. **Prose micro-note (Step 1.4, unchanged card):** "unique only up to permutation" holds for `g=1`; for `g>1` there are `(q!)^g` colorings (independent permutations on each strand mod `g`, still zero entropy).

## 4. Replay

Run `./reproduce.sh` (0 binary floats, asserts enabled, reads Wave 11A `certificates/` strictly read-only). Validates `main/native/` @ `24246bd`, merges `delta_claims.jsonl` + `delta_objects.yaml` in a temp dir and runs `query_graph.py --validate --open`, runs `python3 -O oracle.py`, and executes `verify_w11e.py`.
