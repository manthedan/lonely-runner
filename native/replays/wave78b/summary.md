# Wave 78B Executive Summary (Rev. 2 — Post-Audit Repair)

**Status:** Revised after adversarial audit (Codex gpt-6.2-sol xhigh). Overclaimed `THM_W78B_GRID_INPUT_COMPLETE` and the weighted part of `LEM_W78B_EXCEPTIONAL_SPECTRUM` have been cleanly retracted and split into separate claims, the audit's exact weighted-Poisson counterexample, and an honest open bridge (`OPEN_W78B_GRID_CLOSURES`). Branch II(iii) of `THM_W78B_POLY_HEIGHT_DICHOTOMY` has been removed so Part 2 is 100% independent of `THM_GRID_INPUT`.

## Deliverables (`native/replays/wave78b/`)
- `blueprint.md` — compact 14-step proof DAG (≤ 150 lines).
- Four cards are `AUDITED`. `LEM_W78B_ORDINARY_SPECTRUM` stays `PROVED_UNAUDITED` with no length bound in the low-frequency principal exception. Both bridges stay `OPEN`.
- `delta_objects.yaml` — `OBJ_W78B_UNIFORM_SIEVE_SUP`, `OBJ_W78B_DIVISOR_DEFICIT` (`audited`), `EX_W78B_RANK2_SUPERCRITICAL`, `EX_W78B_WEIGHTED_POISSON`.
- `verify.py` — strict exact `int`/`Fraction` verifier (zero `assert`, zero floats, zero `math`).
- `manifest.sha256` — SHA-256 digests of the other 5 files.

## Repairs Applied
1. **`LEM_W78B_UNIFORM_PLANAR_SIEVE`:** Scoped strictly to **prime moduli** (explicitly excluding rough composite moduli with prime powers, conductor projections, and shared-divisor errors); corrected Lagrange–Gauss lattice coefficient in Step 2 to $`\tfrac{28}{3}+\tfrac{34}{3\sqrt3}<25`$ (verified via $`34^2=1156<6627=47^2\cdot 3`$); computed $`T^{-\mathsf T}J`$ and $`(\det T)^{-1}JT`$ independently in `verify.py`.
2. **Retraction & split of `LEM_W78B_EXCEPTIONAL_SPECTRUM` / `THM_W78B_GRID_INPUT_COMPLETE`:**
   - Recorded Sol's exact counterexample as `BARRIER_W78B_WEIGHTED_POISSON` / `EX_W78B_WEIGHTED_POISSON` ($`q=r=f=3,d=U=1,L=P,\tau=0,\alpha_p=\overline{\chi_3(p)}`$; $`626`$ plateau primes on $`[12000,18000]`$ at $`P=10{,}000`$, lower bound $`313>\sqrt 3`$).
   - Replaced the overclaimed lemma with `LEM_W78B_ORDINARY_SPECTRUM` (ordinary $`c_q=1`$ case strictly): fixed moment constant $`4(c_2/c_1)^j`$, explicit $`H^{3\eta_0/16}`$ before subconvexity $`\eta`$, exact $`O_m(|\tau|U^{-m})`$ phase derivatives on a fixed rescaled annulus, explicit ordinary dual-completion hypotheses ($`\#\mathcal D\lesssim K/(QU)`$, normalized tests, fixed $`\rho`$, fixed-$`\rho_0`$ power saving before $`\rho_0\downarrow 0`$), and genuine row+column character-orthogonality tests in `verify.py`.
   - The ordinary one-list route still needs the rough-composite sieve (prime powers, conductor projections and shared divisors), q-dependent label restrictions and review of inverse-hits, branch-parity (n=5) and prime-paths. THM_DENSE_GRAPH_INPUT is AUDITED. Weighted completion and removed-prime accounting belong to the broader archived argument. THM_GRID_INPUT remains DRAFT_MAIN_REPO.
3. **Part 2 (`THM_W78B_POLY_HEIGHT_DICHOTOMY`, `BARRIER_W78B_SUPERCRITICAL_KEFF`, `OPEN_W78B_POLY_SUPERCRITICAL_COVER`):**
   - Removed Branch II(iii) and `THM_GRID_INPUT` dependency; `THM_W78B_POLY_HEIGHT_DICHOTOMY` now depends solely on `THM_EFFECTIVE_COVER`, `THM_KEFF_BOUND`, and `THM_W66D_STRUCTURAL_COLLAPSE`. Explicitly defined $`V_{k,q}`$, eligible range $`2\le q<(k+1)/2`$, empty-set exclusion, and eventual $`k\le N`$ bound.
   - Narrowed `BARRIER_W78B_SUPERCRITICAL_KEFF` to compatibility of supercritical intensity ($`2/\zeta(3)`$), small ownership deficit ($`1-1/\zeta(3)`$), and proper rank-2 structure (removed `THM_W78B_POLY_HEIGHT_DICHOTOMY` dependency; no optimality claim for `1.504`).
   - Updated `OPEN_W78B_POLY_SUPERCRITICAL_COVER` to $`\limsup_k m_{\mathrm{eff}}(V_k,k+1)>1.504`$, describing `1.504` as the available `THM_EFFECTIVE_COVER` cutoff and noting the reduction produces nearly linear almost-covering sublists.
