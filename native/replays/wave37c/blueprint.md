# Wave 37C — Helium Cross-Audit of Wave 34B (Astra) and Wave 33A (Fable 5.2)

Pinned base: `manthedan/lonely-runner` @ `121e238df94b8b520137b3c5b7943770e2189af0`.
Reviewer: Helium (independent cross-model audit; Astra authored Wave 34B, Fable 5.2 authored Wave 33A).
Replay: `native/replays/wave37c/reproduce.sh` runs `python3 -OB verify.py` (exact `int`/`Fraction` + `oracle.py`, zero `assert`s, zero binary floats).

## 1. Wave 34B Audit Scorecard (Astra — 3 `PROVED_UNAUDITED` + 1 `OPEN`)

| Claim ID | Prior | Verdict | Key Verification & Notes |
|---|---|---|---|
| `BARRIER_W34B_PARITY` | `PROVED_UNAUDITED` | `AUDITED` | Mass-1 survivor `EX_W34B_PARITY` passes all 182 `Q/D/L` rows (1139 terms) of `THM_BINARY_CONTACT`, `THM_FOUR_RAYS`, `THM_TERNARY_CARRY`, `THM_ODD_TRIPLES`, and `THM_SCALAR_MIDPOINT`; sharpness at $`t = 1/3`$, inverse/odd-price failures at $`t = 1/4`$, and 4-survivor quarter mesh confirmed. Step 3 clarified below. |
| `THM_W34B_BINARY_LIFTS` | `PROVED_UNAUDITED` | `AUDITED` | Exact tail cuts `(1,8,355,1428,2247,2344,2500)` via inverse 90th moment $`\le 21`$; all 13575 first-digit mod-5 masks; ternary/binary incidences; 0 compatible mod-4 carry lifts; ternary Haar uniformity; unary price identities verified. Steps 10–11 notes below. |
| `THM_W34B_MOD6_PRESSURE` | `PROVED_UNAUDITED` | `AUDITED` | All 57 `ROWS` validated inside $`C = 9/4`$ pure/mixed/ordinary domains; `oracle.verify_lp_dual_exact` certifies objective `16`, tightness $`1/2`$ on all 64 `(parity, bin)` coordinates, triple multiplier $`32/5`$, disjoint $`I, 2I`$, $`L = 27/640`$, $`H_6 \ge 351/344960`$, $`H_{12} \ge 78/2695`$. |
| `OPEN_W34B_HIGH_CELLS` | `OPEN` | `OPEN` | Remains open (preserves `open_tier: "wave_local"`, `parent_wall: "OPEN_CASE1_ALL_CN"`). |

Objects: `OBJ_W34B_PACK` upgraded `proved_unaudited -> audited` (both invariants verified exactly). `EX_W34B_PARITY` retained unchanged.

## 2. Wave 34B Clarifications (No Mathematical Errors Found)

- Step 1 [two-direction exclusion repair in Wave 34B Step 3]: For opposite vertical signs $`(x, U), (y, -V)`$ with $`x \ge y > 0`$, $`x + y > 2`$, $`U + V > 1`$, and $`V > 1/2`$, the blueprint omits the case $`U < 1/2`$. The exact identity closes all $`U > 0`$:

```math
1 = xV + yU = (x - y)V + y(U + V) > \frac{x - y}{2} + y = \frac{x + y}{2} > 1
```

- Step 2 [citation path drift in Wave 34B Step 12]: `bounded-height/height-mill/README.md §3` now resides at `archive/legacy/bounded-height/height-mill/README.md` at `121e238d`. The mixed-frame inequalities $`Y \ge 9/8`$, $`X + 2Y \le 3`$, $`X + Y \ge 1`$ match directly.
- Step 3 [conservative slack in Wave 34B Steps 10–11]: On the three exclusive points of a concurrent binary triple, each nonheavy symbol appears twice, so $`W \ge 10t`$ yields $`3 + 0.8V \ge 3 + 0.7V`$. In Step 11, averaging the two children sharing row digit $`i`$ yields $`x_i \le \mu_1 + 0.039 < \mu_1 + 0.078`$. Both stated bounds are valid with margin.
- Step 4 [conditional Markov & mod-12 closure]: For $`f_6(x, j) \ge 9999/10000`$, $`\mathbb{E}[1 - f_{2,3}] \le 10^{-4}`$ gives $`\Pr(f_{2,3} \ge 999/1000) \ge 9/10`$. At finite precision containing $`2^k`$ ($`k \ge 2`$), $`3, 5`$, Steps 9–11 close the disjunction on mod-6 and mod-12 means, which passes to profinite limits as a closed union.

## 3. Wave 33A Audit Scorecard (Fable 5.2 — 6 `PROVED_UNAUDITED` + 1 `FALSIFIED` + 1 `OPEN`)

| Claim ID | Prior | Verdict | Key Verification & Notes |
|---|---|---|---|
| `THM_W33A_WORD_THRESHOLDS` | `PROVED_UNAUDITED` | `AUDITED` | Independent branch-and-bound + `oracle.verify_lp_dual_exact` confirm infeasibility of $`j_n - 1`$ for $`n = 2,\dots,8`$; rotation-invariant cyclic binary primals pass mean window $`[p - p^2/(512n), p]`$ and all lag pair bounds for $`j_n = \lfloor 3n/2 \rfloor = b_n`$. Note $`n = 3`$ strictly uses the $`p^2/(512n)`$ slack. |
| `THM_W33A_MARK_RATIO_BARRIER` | `PROVED_UNAUDITED` | `AUDITED` | Integrating marks yields simple ground process with factorial density $`\le \mu^2`$; scaling by $`1/\ell_{\max}`$ gives $`\mu \ell_{\max} \ge \mu_*`$, hence $`m \ge \mu_* \bar\ell/\ell_{\max}`$. Window $`19/18`$ (audited) and $`8195/7776`$ (explicitly qualified unaudited Wave 32A) verified. |
| `THM_W33A_SATURATION_RIGIDITY` | `PROVED_UNAUDITED` | `AUDITED` | Disintegration gives mark-pair density $`\le 1/g(r) \le \mu/f_1(r)`$ vs $`\pi \times \pi`$; equality at $`g = 1`$ forces exact independence. Without containment, $`L_0 + L_1 \ge 2T_1`$ Palm a.s.; mean-independence uses Palm shift invariance $`\mathbb{E}_0[L_1] = \mathbb{E}_0[L_0] = \bar\ell`$. Step 6 note below. |
| `THM_W33A_TWO_LENGTH_WORD_TEST` | `PROVED_UNAUDITED` | `AUDITED` | `ZUU, ZDD` strictly upper triangular, `ZUD` zero-diagonal and nonnegative. Exact branch-and-bound confirms all 6 `mk_dual` corners ($`\ell = 3/2, 2, 3`$), dominating every integer pair of cost $`\le 5`$; `eq_half` passes at $`p = 11/32`$. Window indexing checked. |
| `THM_W33A_LADDER_GRAM` | `PROVED_UNAUDITED` | `AUDITED` | Covering/packing bathtub slots unique by integral comparison; renewal overshoot $`9/4 > 3/2`$ at $`r = 1`$; pair-charge identity exact. Rational $`3 < \pi < 22/7`$ gives $`-2/9 < c = -2/(3\pi) < -7/33`$, so $`1 + 4c > 1/9 > 0`$ and $`1 + 5c < -2/33 < 0`$. Lattice $`n = 2`$ inclusion-exclusion gives $`\mathbb{P}(0,0) \le 1/9`$, $`\phi = -1/3`$, $`1 + 4\phi = -1/3 < 0`$. |
| `BARRIER_W33A_FIRST_ORDER_BLIND` | `PROVED_UNAUDITED` | `AUDITED` | All four dependencies audited; accurately synthesizes $`3/2 + 10^{-8}`$ and $`(j_n - 1)/n \le 11/8`$, bathtub coincidence for $`n \le 8`$, and pair-charge blindness at $`3/2`$. |
| `FALSE_W33A_HOMOGENIZATION` | `FALSIFIED` | `FALSIFIED` | Remains falsified by `EX_W33A_SUBDIVISION_ATOM` (lag-1 ratio $`3/2`$ at $`p = 1/2`$) and `EX_W33A_SCALE_MIXTURE` ($`g_2 = 1/w = 2`$ at $`w = 1/2`$). |
| `OPEN_W33A_UNSATURATED_LONG_GAPS` | `OPEN` | `OPEN` | Remains open (preserves `open_tier: "wave_local"`, `parent_wall: "OPEN_W35A_DIL_EXISTENCE"`). |

Objects: `OBJ_W33A_MARKED_WORD_TEST`, `OBJ_W33A_NN_BATHTUB`, and `OBJ_W33A_UNIFORM_LADDER` upgraded `proved_unaudited -> audited`. Both `EX_W33A_*` counterexamples retained unchanged (preserving live `kind: "point_process"`).

## 4. Wave 33A Notes (No Mathematical Errors Found)

- Step 5 [pre-merge replay caveat]: `wave33a_fable/verify.py` S6 asserts disjointness from pre-merge `native/claims.jsonl` and `native/objects.yaml`. Replaying against a temp copy excluding `_W33A_` IDs exits `0` in `9.2 s` under `python3 -OB`.
- Step 6 [two-length remark scope in Wave 33A Step 10]: The blueprint remark that a gap above $`a`$ forbids $`(a, a)`$ and forces $`\mathbb{P}(a) \le 1/2`$ applies for $`r \in (a, (a+b)/2]`$ under marginal independence of $`L_0, L_1`$ from $`T_1`$ (implied by mean-independence for two lengths; if $`r > (a+b)/2`$, then $`(a, b)`$ is also forbidden). Card `THM_W33A_SATURATION_RIGIDITY` states only the exact parts (a)–(c).
- Step 7 [lattice $`n = 2`$ equivalence]: Since $`\mathbb{P}(X_0 = 1) = \mathbb{P}(X_d = 1) = 2/3`$, inclusion-exclusion gives:

```math
\mathbb{P}(X_0 = 0, X_d = 0) = 1 - \frac{4}{3} + \mathbb{P}(X_0 = 1, X_d = 1) \le \frac{1}{9}
```

- Step 8 [real threshold limit of `OBJ_W33A_NN_BATHTUB`]: Normalizing the top $`n/c`$ integers at density $`c/n`$ gives mean $`1 - 1/(2c)`$, matching $`1/c`$ uniquely at $`c = 3/2`$ (uniform on $`[1/3, 1]`$).

## 5. Dependency Assurance & Delta Scope

All external proof dependencies (`THM_ALL_RAYS`, `THM_BINARY_CONTACT`, `THM_CP_GAPS`, `THM_FOUR_RAYS`, `THM_MARKED_PACKING`, `THM_ODD_TRIPLES`, `THM_SCALAR_MIDPOINT`, `THM_STATIONARY_WORDS`, `THM_TERNARY_CARRY`, `THM_UNIT_PRESSURE`, `THM_VARIABLE_PALM`, `THM_W23B_MU_STAR_GT_3Q`) are `DOUBLE_AUDITED` or `AUDITED` at `121e238d`. Upgrading all 9 proved claims clears 9 of the 41 `PROVED_UNAUDITED` cards (zero remaining from Waves 34B and 33A).

`delta_claims.jsonl` updates all 12 cards (9 upgraded to `AUDITED` with `native/replays/wave37c/blueprint.md` and `native/replays/wave37c/reproduce.sh` appended to `evidence_paths`; 1 `FALSIFIED` and 2 `OPEN` unchanged). `delta_objects.yaml` updates all 4 objects to `audited` (no `evidence_paths` on objects) and preserves all 3 counterexamples unchanged.
