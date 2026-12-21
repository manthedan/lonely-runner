# Wave 11E Phase 2 Cross-Audit Scorecard — Wave 11A (`blueprint_phase2.md`)

Target: `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-375b0ca0/blueprint_phase2.md` + `phase2.py` (strictly read-only).
Baseline: `main/native/` @ `24246bd` (unified with Wave 11E Phase 1 delta in `delta_claims.jsonl` & `delta_objects.yaml`).
Overall Verdict: **PASS** — all 5 Phase 2 pillars (11 cards + 4 objects + 4 counterexamples) survive ruthless mathematical and exact-integer verification with zero bugs.

## Scorecard

| Claim / Pillar | Verdict | New Status | Key Audit Check |
|---|---|---|---|
| `THM_W11A_COMPONENT` (3–4) | PASS | `AUDITED` | Continuous lift keeps branch integers constant; convexity of `(0,1)` / `[delta,1-delta]` gives straight-line proper path iff `[B_0]=[B_1]`. |
| `THM_W11A_COHOMOLOGY` (5–8) | PASS | `AUDITED` | `W subset [0,2H-1]` gives `h,c` on `[0,2H]`; extension `h(j)=h(j-H)+C(j-H,j)-c_H` closes every `v<H` edge via square `(v,H)` at `j-H-v>=2`; `gcd V=1 => Z^k/ZV ~= Z^{k-1}`; rank-nullity proves `k-1` minimal even without assuming `Phi|_{im grad}=0`. |
| `THM_W11A_SECTOR` (9–10) | PASS | `AUDITED` | `Gamma_uv` has `v/g` `+u` and `u/g` `-v` steps; pair tests match pairwise intersection of `[(delta-c_v)/v,(1-delta-c_v)/v]`; `b_1-b_2=mV` impossible since `b_{1,v}-b_{2,v}<=v-1<v`. |
| `THM_W11A_SLIP` (11–12) | PASS | `AUDITED` | `floor(grad x_e)=-B_e` gives `J_e=floor(grad X_e)+B_e`; straight-line interpolation realizes `|J_e|` crossings and keeps `J_e=0` in `[delta,1-delta]`; `P` protectable iff `z_b` vanishes on all `P`-cycles. |
| `THM_W11A_PACKING` (13–14) | PASS | `AUDITED` | Exact primal-dual `min_p sum |z+dp| = max_{partial y=0, |y|<=1} z.y`: residual longest-path potentials force `y_e=sgn(z_e+dp_e)` (0 when `y_e=0`), zero gap, unit circulation decomposes into edge-disjoint cycles. |
| `BARRIER_W11A_MINENERGY` (15–16) | PASS | `AUDITED` | For `k>=3`, distinct `u,v,w` satisfy `u+v+2w<=4H`, so cube `(i or i-w,u,v,w)` lies in `[0,4H]`; other 5 faces are disjoint across `w`, yielding `sum K^2>=k-1`. `EX_W11A_CORNER` attains `k-1` with both costs `1`; `k<=2` forces `K=0`. |
| `THM_W11A_FILL` (17–18) | PASS | `AUDITED` | `V={1,4,5}, q=4`: length-4 integrals `(2,1,1,2,2)` and length-5 `(2,2,2,2)` exclude `b_4,b_5 notin {1,2,3}` for cost `<=7`; full `3x3` table `[[8,11,26],[23,7,9],[40,24,14]]` verified by independent primal-dual; `(2,2)` fails `9/16>11/20`, so admissible min is `8` vs `7`. |
| `FALSE_W11A_CHEAP` (17–18) | PASS | `FALSIFIED` | Killed by `EX_W11A_FILL` (every cost-7 integral filling violates admissibility). |
| `THM_W11A_TWOCOSTS` (19) | PASS | `AUDITED` | `V=[5], q=6`, length-21 prefixes of `031542` and `013524` match on every `K(i,u,v)`; extra periods `(1,1,2,3)` vs `(0,0,1,1)`; sectors `(0,0,0,0,0),(0,1,2,3,4)` yield costs `(24,19)` vs `(16,24)`, minima `19` vs `16`. |
| `FALSE_W11A_SAMEK` (19) | PASS | `FALSIFIED` | Killed by `EX_W11A_PERIODS`. |
| `BARRIER_W11A_UNBOUNDED` (20–22) | PASS | `AUDITED` | `EX_W11A_SEVEN`: `H=4r+1, 1<=s<=r, a=4r-2s>=2s`; `K_{1,H}=K_{2,H}=0` by `H`-periodicity; `t(i)` has 7 transitions (`sum K^2=7`); `b_2-2b_1 in {0,1}` forces `4s` edge-disjoint nonzero triangles (`2s-2<=a-1`); subtracting `4` at `a+1,a+3,...,a+2s-1` gives adjacent sums in `[1,3]` and exact cost `4s` up to `H-1`. |

## Minor Audit Notes (Non-Blocking)
- **Step 8 rank minimality:** Even without assuming `Phi|_{im grad}=0`, rank-nullity on `0 (+) Z^{k-1} -> Z^m` (`m < k-1`) yields a nonzero kernel element in `ker d \ im grad`, so `k-1` is strictly minimal.
- **Step 11:** Wait — "proper" endpoint separation `delta=1/q` matches `S`; straight-line interpolation stays in `[delta,1-delta]` on all `J_e=0` edges.
- **Unified delta:** Merged into `delta_claims.jsonl` (34 cards: 28 `AUDITED`, 5 `FALSIFIED`, 1 `OPEN`) and `delta_objects.yaml` (14 objects, 9 counterexamples incl. Phase 1's `EX_W11A_SQRT15` drift fix). Replay via `./reproduce.sh` (`verify_w11e_p2.py`, 0 binary floats).
