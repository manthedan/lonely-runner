# `native/replays/` — Rescued Lever 1 Wave Evidence Inventory

Rescued against `origin/main` @ `6aed7951` (plus `40c60fd2` baseline) and `origin/research-index` @ `c9a78439`.

- **Wave replay folders:** 97 (9 Fable clean-room folders from `origin/research-index` + 88 scratch wave/audit folders, including `wave8a/`, `wave9b/`, `wave9d/`, `wave36a/`..`wave46d/`) — 99 subdirectories total including `research_index_notes/` and `research_index_originals/`
- **Supplemental notes:** `research_index_notes/` (7 lightweight Fable/Helium strike and idea markdown files from `origin/research-index`) and `research_index_originals/`
- **Archive size (excl. `INVENTORY.md`):** 668 files, 6.13 MB (target < 10 MB; 0 files > 500 KB; largest file: `wave21b/reproduce.sh` at 487,554 bytes)
- **Scope:** Source evidence only (`blueprint*.md`/`report.md`, `verify*.py`, `phase*.py`, `audit*.md`/`AUDIT.md`, `audit*.py`, `reproduce.sh`/`replay34a.sh`, `delta*.jsonl`, `delta*.yaml`, plus helper/certificate `.py` modules directly imported or executed by `verify*.py`/`reproduce.sh`). Excluded: cloned repos, `base_native/`, `oracle.py`, `query_graph.py`, `__pycache__`, `.git`, `.zip`, logs, binary/data dumps.

## Rescued Wave Folders

| Folder | Source Origin | Claims in `delta*.jsonl` | Blueprint/Audit | Verifier/Repro | Files | Size (KB) | Notes |
|---|---|---:|:---:|:---:|---:|---:|---|
| `wave8a/` | `2026-12-20-act-as-the-research-sub-f73908f2` | 0 (2 in manifest) | Yes (`report.md`) | Yes (`check.py`, `descent.py`, `reproduce.sh`) | 5 | 55.7 | Pre-Lever-1 foundation (`THM_CASE2_CLOSED_LT4`, `THM_CASE1_NON_SAT_CLOSED`) |
| `wave9b/` | `2026-12-20-act-as-the-research-sub-805a1382` | 0 (8 in manifest) | Yes (`report.md`, `frontier.md`) | Yes (`geometry.py`, `pairwise.py`, `reproduce.sh`) | 6 | 56.3 | Foundation of Wall 2 (`THM_CASE2_ALL_HEIGHT`, `THM_TWO_SIDED_NEAR_UNIT_SAT`) |
| `wave9d/` | `2026-12-20-act-as-the-research-sub-e9570922` | 0 (7 in manifest) | Yes (`report.md`) | Yes (`verify.py`, `structural.py`, `reproduce.sh`) | 5 | 62.5 | Dual-lattice foundation cited by Wave 10B (`AUDIT_9D_THM*`, `OPEN_DUAL_LATTICE_ODD`) |
| `wave10a/` | `2026-12-20-act-as-the-research-sub-ca28f981` | 7 | Yes | Yes | 9 | 114.7 |  |
| `wave10b/` | `2026-12-20-act-as-the-research-sub-76b9272f` | 18 | Yes | Yes | 5 | 61.1 |  |
| `wave11a/` | `2026-12-20-act-as-the-research-sub-375b0ca0` | 34 | Yes | Yes | 16 | 80.8 | Includes helper scripts invoked directly by reproduce.sh |
| `wave11b_fable/` | `research-index@c9a78439` | 13 | Yes | Yes | 11 | 100.1 |  |
| `wave11c/` | `2026-12-20-act-as-the-research-sub-8fb1a2b6` | 8 | Yes | Yes | 4 | 36.1 |  |
| `wave11d/` | `2026-12-20-act-as-the-research-sub-359a8181` | 7 | Yes | Yes | 5 | 43.8 |  |
| `wave11e/` | `2026-12-20-act-as-the-review-sub-e67781a8` | 34 | Yes | Yes | 7 | 73.4 | Cross-audit of Wave 11A |
| `wave12a/` | `2026-12-20-act-as-the-research-sub-d3d6ed1d` | 3 | Yes | Yes | 4 | 17.6 |  |
| `wave12b/` | `2026-12-20-act-as-the-research-sub-22e51e0e` | 9 | Yes | Yes | 5 | 40.4 |  |
| `wave12c/` | `2026-12-20-act-as-the-research-sub-005c5858` | 9 | Yes | Yes | 4 | 33.1 |  |
| `wave12d/` | `2026-12-20-act-as-the-research-sub-ee9ecfd7` | 5 | Yes | Yes | 7 | 43.7 |  |
| `wave13a/` | `2026-12-20-act-as-the-research-sub-19991204` | 20 | Yes | Yes | 5 | 65.1 |  |
| `wave13b/` | `2026-12-20-act-as-the-research-sub-19991204/w13b` | 8 | Yes | Yes | 4 | 29.3 | Phase 2 of Wave 11B |
| `wave13c/` | `2026-12-20-act-as-the-research-sub-af80b6aa` | 16 | Yes | Yes | 4 | 45.4 |  |
| `wave14c/` | `2026-12-20-act-as-the-research-sub-094324de/w14c` | 5 | Yes | Yes | 6 | 64.6 | Wave 14C Phase 3 (built on Wave 11B) |
| `wave15a/` | `2026-12-20-act-as-the-research-sub-85378689` | 12 | Yes | Yes | 9 | 67.7 | Phase 1 + Phase 2; Phase 1 delta/reproduce archived as *_phase1.* from f36348f5/w15a |
| `wave15b/` | `2026-12-20-act-as-the-research-sub-f236c560` | 12 | Yes | Yes | 4 | 52.8 |  |
| `wave15c/` | `2026-12-20-act-as-the-research-sub-592867fb` | 6 | Yes | Yes | 4 | 43.0 |  |
| `wave16b_fable/` | `research-index@c9a78439` | 27 | Yes | Yes | 13 | 98.3 |  |
| `wave16c/` | `2026-12-20-act-as-the-research-sub-7c497d85` | 6 | Yes | Yes | 4 | 48.4 |  |
| `wave17a/` | `2026-12-20-act-as-the-research-sub-f2aa13dc` | 5 | Yes | Yes | 4 | 24.2 |  |
| `wave17b/` | `2026-12-20-act-as-the-research-sub-094324de` | 23 | Yes | Yes | 6 | 74.3 |  |
| `wave18b/` | `2026-12-20-act-as-the-research-sub-2c161c73` | 12 | Yes | Yes | 6 | 59.6 |  |
| `wave19a/` | `2026-12-20-act-as-the-research-sub-5300b65d` | 35 | Yes | Yes | 6 | 110.0 |  |
| `wave20a_fable/` | `research-index@c9a78439` | 14 | Yes | Yes | 9 | 46.9 |  |
| `wave20b/` | `2026-12-20-act-as-the-research-sub-c2fa5561` | 9 | Yes | Yes | 5 | 53.2 |  |
| `wave21b/` | `2026-12-20-act-as-the-research-sub-dc213f77` | 12 | Yes | Yes | 8 | 798.0 |  |
| `wave22a/` | `2026-12-20-act-as-the-research-sub-98b11f44` | 23 | Yes | Yes | 4 | 58.3 |  |
| `wave22b_fable/` | `research-index@c9a78439` | 16 | Yes | Yes | 9 | 43.8 |  |
| `wave23a/` | `2026-12-20-act-as-the-research-sub-1d19a556` | 3 | Yes | Yes | 4 | 37.4 |  |
| `wave23b/` | `2026-12-20-act-as-the-research-sub-7d5835b8` | 19 | Yes | Yes | 4 | 42.0 |  |
| `wave24a/` | `2026-12-20-act-as-the-research-sub-13b18f56` | 4 | Yes | Yes | 4 | 43.6 |  |
| `wave24b_fable/` | `research-index@c9a78439` | 10 | Yes | Yes | 5 | 36.3 |  |
| `wave25b/` | `2026-12-20-act-as-the-research-sub-df5269dc` | 21 | Yes | Yes | 6 | 106.0 |  |
| `wave26a_fable/` | `research-index@c9a78439` | 6 | Yes | Yes | 5 | 32.5 |  |
| `wave26b/` | `2026-12-20-act-as-the-research-sub-fef4120a` | 29 | Yes | Yes | 6 | 113.8 |  |
| `wave27a_fable/` | `research-index@c9a78439` | 18 | Yes | Yes | 7 | 107.4 |  |
| `wave27b/` | `2026-12-20-act-as-the-research-sub-ddb5139f` | 11 | Yes | Yes | 5 | 63.4 |  |
| `wave28b/` | `2026-12-20-act-as-the-research-sub-5c7ddd84` | 12 | Yes | Yes | 7 | 69.6 |  |
| `wave29a/` | `2026-12-20-act-as-the-research-sub-7a13d51d` | 19 | Yes | Yes | 5 | 68.8 |  |
| `wave29b/` | `2026-12-20-act-as-the-research-sub-a069079d` | 6 | Yes | Yes | 5 | 52.1 |  |
| `wave30b/` | `2026-12-20-act-as-the-research-sub-5c0ddab2` | 20 | Yes | Yes | 9 | 215.6 | Includes certs_w30b*.py directly imported by verify*.py |
| `wave31a_fable/` | `research-index@c9a78439` | 17 | Yes | Yes | 7 | 82.3 |  |
| `wave31b/` | `2026-12-20-act-as-the-research-sub-dacef0c5` | 35 | Yes | Yes | 5 | 87.8 |  |
| `wave32a/` | `2026-12-21-act-as-the-research-sub-c1ce7e62` | 15 | Yes | Yes | 7 | 66.2 |  |
| `wave33a_fable/` | `research-index@c9a78439` | 8 | Yes | Yes | 5 | 57.7 |  |
| `wave33b/` | `2026-12-21-act-as-the-implementation-sub-712dde6b/w33b_audit` | 60 | Yes | Yes | 9 | 181.1 | Includes patched verify*.py and verify*_original.py from Wave 35B audit |
| `wave34a/` | `2026-12-21-act-as-the-implementation-sub-8aa52117/w30b_audit` | 0 | Yes | Yes | 5 | 15.5 | Wave 34A cross-audit of Wave 30B (repair scripts only; base_native/w28b_audit excluded) |
| `wave34b/` | `2026-12-21-act-as-the-research-sub-5020d0aa` | 4 | Yes | Yes | 5 | 24.2 |  |
| `wave35a/` | `2026-12-21-act-as-the-research-sub-efb1d646` | 20 | Yes | Yes | 7 | 83.6 |  |
| `wave35b/` | `2026-12-21-act-as-the-implementation-sub-712dde6b` | 0 | Yes | Yes | 5 | 17.9 | Wave 35B cross-audit of Wave 33B |
| `wave36a/` | `2026-12-21-act-as-the-review-sub-281d9e3c` | 2 | Yes | Yes | 6 | 42.1 | Wave 36A independent audit of `THM_VOLUME_ANCHOR` & `THM_DISPLACEMENT` (unlocks unconditional `THM_EFFECTIVE_COPRIME` & `THM_COPRIME_FINITE_REDUCTION`) |
| `wave36c/` | `2026-12-21-act-as-the-review-sub-339b0f23` | 10 | Yes | Yes | 10 | 89.7 | Wave 36C independent audit of Wave 35A (8/8 proved claims `AUDITED`, plus updated `OPEN_W35A_DIL_EXISTENCE`, `FALSE_W35A_POISSON_RIGIDITY`, and 7 objects/counterexamples) |
| `wave37a/` | `2026-12-21-act-as-the-research-sub-ec353f6e` | 4 | Yes | Yes | 6 | 12.7 | Wave 37A Phase 1: Wall 3 burst penalty `OBJ_W37A_BURST` & strict LRC bridge (`THM_W37A_TWO_TIME`, `THM_W37A_CLOCK_BURST`, `THM_W37A_BURST_BRIDGE`, `THM_W37A_ENERGY_BURST`) |
| `wave37b/` | `2026-12-21-act-as-the-review-sub-9b3dcbf8` | 5 | Yes | Yes | 6 | 33.3 | Wave 37B independent audit of 5 Wall 3 `INPUT_*` bottlenecks (`INPUT_DISTINCT_UI`, `INPUT_MARKED_PAIRS`, `INPUT_SEPARATED_GRIDS`, `INPUT_GRID_MEAN`, `INPUT_CLUSTER_RIGIDITY`) |
| `wave37c/` | `2026-12-21-act-as-the-review-sub-e4c53a5a` | 12 | Yes | Yes | 6 | 54.9 | Wave 37C independent cross-audit of Wave 34B (`3/3`) & Wave 33A (`6/6`), plus 4 objects upgraded to `audited` |
| `wave38a/` | `2026-12-21-act-as-the-review-sub-b0d31079` | 4 | Yes | Yes | 6 | 28.8 | Wave 38A independent cross-audit of Wave 37A Phase 1 (`4/4` claims `AUDITED`, `OBJ_W37A_BURST` `audited`) |
| `wave38b/` | `2026-12-21-act-as-the-review-sub-3f005fb1` | 3 | Yes | Yes | 6 | 40.3 | Wave 38B independent audit of `INPUT_AFFINE_COLORS`, `INPUT_AFFINE_WITNESS`, and `THM_POLYNOMIAL_HEIGHT_MAJORITY` |
| `wave38c/` | `2026-12-21-act-as-the-review-sub-a2acddee` | 5 | Yes | Yes | 6 | 45.6 | Wave 38C independent audit of final 5 draft ancestors of `THM_CLOCK_REMOVAL` & `THM_SPARSE_MEDIAN` (`INPUT_AFFINE_AVERAGES`, `THM_COLOR_RECORD_INPUT`, `THM_PRIME_COLOR_INPUT`, `THM_PROGRESSION_PARTS_INPUT`, `THM_SLOPE_MOMENTS_INPUT`) |
| `wave36b_fable/` | `2026-12-21-act-as-the-research-sub-4b7839a0/wave38d/w36b_src` | 4 | Yes | Yes | 6 | 25.3 | Wave 36B (Fable): Wall 2 $`C=9/4`$ marginal saturation, strip kill, saturation window barrier |
| `wave37a_p2/` | `2026-12-21-act-as-the-research-sub-ec353f6e/wave37a_p2` | 5 | Yes | Yes | 6 | 15.8 | Wave 37A Phase 2: cubic energy, short-triple strict LRC, quadratic family, 3-window & coprime $`B_5`$ barriers |
| `wave38d/` | `2026-12-21-act-as-the-research-sub-4b7839a0/wave38d` | 5 | Yes | Yes | 12 | 44.1 | Wave 38D Phase 1: odd/even price for Wall 2 $`C=9/4`$; bundles `w36b_src/` per manifest |
| `wave38d_p2/` | `2026-12-21-act-as-the-research-sub-4b7839a0/wave38d_p2` | 3 | Yes | Yes | 7 | 19.8 | Wave 38D Phase 2: noncoprime & odd mod-4 strip closures through $`1/3`$; includes `mask.json` |
| `wave39a/` | `2026-12-21-act-as-the-research-sub-22504fe8/wave39a` | 3 | Yes | Yes | 6 | 43.9 | Wave 39A: Wall 1 single-exponential cutoff collapse to $`\lceil e^{10^{10007}}\rceil`$ |
| `wave39b_fable/` | `2026-12-21-act-as-the-review-sub-36fe0373/wave39b_fable` | 5 | Yes | Yes | 6 | 37.3 | Wave 39B (Fable): Wall 4 one-defect fold, collision-count minimality, two-defect falsification |
| `wave40a/` | `2026-12-21-act-as-the-review-sub-7bc0c228/wave40a` | 5 | Yes | Yes | 6 | 30.0 | Wave 40A cross-audit of Wave 37A Phase 2 (`5/5 AUDITED`, `unconditional`) |
| `wave40b/` | `2026-12-21-act-as-the-review-sub-45058a6d/wave40b` | 3 | Yes | Yes | 6 | 31.8 | Wave 40B cross-audit of `INPUT_RAY_MARKS`, `INPUT_GRID_BESSEL`, `INPUT_NIL_COEFFICIENTS` (`3/3 AUDITED`) |
| `wave40c/` | `2026-12-21-act-as-the-review-sub-66665a6c/wave40c` | 5 | Yes | Yes | 6 | 28.7 | Wave 40C cross-audit of Wave 36B + Wave 38D Phase 1 (`4/4 AUDITED` + `1 OPEN`) |
| `wave40d/` | `2026-12-21-act-as-the-review-sub-6d9a1a0a/wave40d` | 3 | Yes | Yes | 6 | 38.0 | Wave 40D cross-audit of `INPUT_VOID_EXCHANGE`, `INPUT_FIBER_TILT`, `INPUT_RAY_CHANGE` (`3/3 AUDITED`) |
| `wave41a/` | `2026-12-21-act-as-the-review-sub-0ea9ba08/wave41a` | 3 | Yes | Yes | 6 | 18.2 | Wave 41A cross-audit of Wave 39A (`3/3 AUDITED`, `unconditional`) |
| `wave41b/` | `2026-12-21-act-as-the-research-sub-6a0bdcc3/wave41b` | 6 | Yes | Yes | 6 | 16.9 | Wave 41B: linear random phase law, height bound, pure 3-term triples, bounded-order sieve, moment barrier, energy |
| `wave41c/` | `2026-12-21-act-as-the-review-sub-da676cfb/wave41c` | 3 | Yes | Yes | 6 | 25.6 | Wave 41C cross-audit of Wave 38D Phase 2 (`3/3 AUDITED`, `unconditional`) |
| `wave41d/` | `2026-12-21-act-as-the-research-sub-7181845f/wave41d` | 3 | Yes | Yes | 6 | 10.9 | Wave 41D: Wall 3 void, excess, and dilation intensity bound $`m > 1.6049`$ |
| `wave41e/` | `2026-12-21-act-as-the-review-sub-36fe0373/wave41e` | 5 | Yes | Yes | 6 | 47.8 | Wave 41E cross-audit of Wave 39B (`3/3 AUDITED`, `1 FALSIFIED`, `1 OPEN`) |
| `wave42a/` | `2026-12-21-act-as-the-review-sub-3696c296/wave42a` | 6 | Yes | Yes | 6 | 31.6 | Wave 42A cross-audit of Wave 41B (`6/6 AUDITED`, `unconditional`) |
| `wave42b/` | `2026-12-21-act-as-the-research-sub-07f63661/wave42b` | 6 | Yes | Yes | 6 | 14.1 | Wave 42B: refutation of strong Perarnau–Serra Open Problem 10, $`B_h`$ strict LRC, grid barrier |
| `wave42c/` | `2026-12-21-act-as-the-review-sub-88634ae4/wave42c` | 3 | Yes | Yes | 6 | 25.5 | Wave 42C cross-audit of Wave 41D (`3/3 AUDITED`, `unconditional`) |
| `wave42d/` | `2026-12-21-act-as-the-research-sub-b9b45dcb/wave42d` | 7 | Yes | Yes | 6 | 18.4 | Wave 42D: full $`(k, M)`$ random Lonely Runner phase diagram, real speeds & fixed shifts |
| `wave43a/` | `2026-12-21-act-as-the-review-sub-31c3f7ba/wave43a` | 6 | Yes | Yes | 6 | 33.0 | Wave 43A cross-audit of Wave 42B (`5/5 AUDITED` + `1 OPEN`, `unconditional`) |
| `wave43b/` | `2026-12-21-act-as-the-review-sub-a43af531/wave43b` | 7 | Yes | Yes | 6 | 39.0 | Wave 43B cross-audit of Wave 42D (`7/7 AUDITED`, `unconditional`) |
| `wave43c/` | `2026-12-21-act-as-the-research-sub-16ba1dde/wave43c` | 4 | Yes | Yes | 6 | 11.0 | Wave 43C: Perarnau–Serra Open Problem 7 lacunary window/mixed-growth LRC & packing barrier |
| `wave44a/` | `2026-12-21-act-as-the-review-sub-ba8b263c/wave44a` | 4 | Yes | Yes | 6 | 25.6 | Wave 44A cross-audit of Wave 43C (`4/4 AUDITED`, `unconditional`) |
| `wave43d/` | `2026-12-21-act-as-the-research-sub-fbfb4853/wave43d` | 6 | Yes | Yes | 6 | 16.0 | Wave 43D: Perarnau–Serra Open Problem 10 sublinear $`B_h`$, cyclic Sidon translates, Singer/4th-moment barriers |
| `wave44b/` | `2026-12-21-act-as-the-review-sub-1d1a2adc/wave44b` | 6 | Yes | Yes | 6 | 27.2 | Wave 44B cross-audit of Wave 43D (`5/5 AUDITED` + `1 OPEN`, `unconditional`) |
| `wave44c/` | `2026-12-21-act-as-the-research-sub-ddc42f8f/wave44c` | 6 | Yes | Yes | 6 | 14.3 | Wave 44C: Perarnau–Serra Open Problem 8 / Rifford's Conjecture, Bohr local density eq. (23), first-arrival & lap bounds |
| `wave45a/` | `2026-12-21-act-as-the-review-sub-81a18eb8/wave45a` | 6 | Yes | Yes | 6 | 38.4 | Wave 45A cross-audit of Wave 44C (`6/6 AUDITED`, `unconditional`) |
| `wave44d/` | `2026-12-21-act-as-the-research-sub-d3ccd0d6/wave44d` | 5 | Yes | Yes | 6 | 19.3 | Wave 44D: Wall 4 defect-1/2 residue survival, exact continuous/half box searches, ledger, signed ternary Fourier theorem |
| `wave45b/` | `2026-12-21-act-as-the-review-sub-13917486/wave45b` | 5 | Yes | Yes | 6 | 31.9 | Wave 45B cross-audit of Wave 44D (`5/5 AUDITED`, `unconditional`) |
| `wave45c/` | `2026-12-21-act-as-the-research-sub-95d2172c/wave45c` | 2 | Yes | Yes | 6 | 13.4 | Wave 45C: Wall 2 enriched $`223/224`$ binary survivor across 6 heights, 1,420 O-triangles, $`33/224`$ $`L^1`$ repair bound |
| `wave46a/` | `2026-12-21-act-as-the-review-sub-80fb3c93/wave46a` | 2 | Yes | Yes | 6 | 27.6 | Wave 46A cross-audit of Wave 45C (`2/2 AUDITED`, `unconditional`) |
| `wave45d/` | `2026-12-21-act-as-the-research-sub-bb24368f/wave45d` | 8 | Yes | Yes | 6 | 14.2 | Wave 45D: Perarnau–Serra Open Problem 4 translation stability, monotonicity/asymptotic refutations, sparse & height-independent bounds |
| `wave46b/` | `2026-12-21-act-as-the-review-sub-b5b28f43/wave46b` | 8 | Yes | Yes | 6 | 35.4 | Wave 46B cross-audit of Wave 45D (`5/5 AUDITED` + `2 FALSIFIED` + `1 OPEN`, `unconditional`) |
| `wave46c/` | `2026-12-21-act-as-the-research-sub-5a2d2a04/wave46c` | 4 | Yes | Yes | 6 | 17.4 | Wave 46C: Exact polynomial $`\max\{4/3,(\alpha+1)/2\}\frac{\log k}{k}`$ transition at $`\alpha=5/3`$, linear constant, $`O_{\Pr}(1/k)`$ window |
| `wave46d/` | `2026-12-21-act-as-the-review-sub-4ea7de58/wave46d` | 4 | Yes | Yes | 6 | 32.6 | Wave 46D cross-audit of Wave 46C (`4/4 AUDITED`, `unconditional`) |
| `research_index_notes/` | `research-index@c9a78439` | 0 | N/A | N/A | 7 | 504.0 | Lightweight Fable/Helium strike and idea notes from origin/research-index |

## Claim-ID Coverage (`_W\d+[A-Z]?_` prefixes in `native/claims.jsonl`)

| Wave Prefix | Covered / Total Claims | Blueprint | Verifier | Covering Replay Folder(s) |
|---|---:|:---:|:---:|---|
| `W11A` | 34/34 | Yes | Yes | `wave11a/`, `wave11e/` |
| `W11B` | 4/4 | Yes | Yes | `wave11b_fable/`, `wave13a/`, `wave13b/` |
| `W12B` | 9/9 | Yes | Yes | `wave12b/` |
| `W12C` | 9/9 | Yes | Yes | `wave12c/`, `wave13c/` |
| `W13A` | 12/12 | Yes | Yes | `wave13a/`, `wave15b/` |
| `W13B` | 4/4 | Yes | Yes | `wave11b_fable/`, `wave13a/`, `wave13b/` |
| `W13C` | 4/4 | Yes | Yes | `wave13c/` |
| `W14C` | 5/5 | Yes | Yes | `wave11b_fable/`, `wave14c/`, `wave17b/`, `wave19a/` |
| `W15A` | 12/12 | Yes | Yes | `wave15a/`, `wave17b/`, `wave19a/` |
| `W15B` | 3/3 | Yes | Yes | `wave15b/` |
| `W15C` | 6/6 | Yes | Yes | `wave15c/` |
| `W16B` | 25/25 | Yes | Yes | `wave16b_fable/` |
| `W16C` | 6/6 | Yes | Yes | `wave16c/` |
| `W17` | 5/5 | Yes | Yes | `wave17a/`, `wave18b/` |
| `W17B` | 6/6 | Yes | Yes | `wave17b/`, `wave19a/` |
| `W18B` | 7/7 | Yes | Yes | `wave18b/` |
| `W19A` | 12/12 | Yes | Yes | `wave19a/`, `wave22a/` |
| `W20A` | 13/13 | Yes | Yes | `wave20a_fable/`, `wave22a/`, `wave23b/` |
| `W20B` | 9/9 | Yes | Yes | `wave20b/` |
| `W21B` | 12/12 | Yes | Yes | `wave21b/`, `wave25b/` |
| `W22A` | 3/3 | Yes | Yes | `wave22a/` |
| `W22B` | 15/17 | Yes | Yes | `wave22b_fable/`, `wave23b/` |
| `W23B` | 3/3 | Yes | Yes | `wave23b/` |
| `W24B` | 10/10 | Yes | Yes | `wave24b_fable/`, `wave26b/` |
| `W25B` | 9/9 | Yes | Yes | `wave25b/` |
| `W26A` | 6/6 | Yes | Yes | `wave26a_fable/`, `wave27b/` |
| `W26B` | 15/15 | Yes | Yes | `wave26b/`, `wave29a/` |
| `W27A` | 18/18 | Yes | Yes | `wave27a_fable/`, `wave31b/`, `wave33b/` |
| `W27B` | 5/5 | Yes | Yes | `wave27b/` |
| `W28B` | 12/12 | Yes | Yes | `wave28b/`, `wave30b/` |
| `W29A` | 4/4 | Yes | Yes | `wave29a/` |
| `W29B` | 6/6 | Yes | Yes | `wave29b/`, `wave31b/`, `wave33b/` |
| `W30B` | 8/8 | Yes | Yes | `wave30b/` |
| `W31A` | 17/17 | Yes | Yes | `wave31a_fable/`, `wave33b/` |
| `W31B` | 11/11 | Yes | Yes | `wave31b/`, `wave33b/` |
| `W32A` | 15/15 | Yes | Yes | `wave32a/`, `wave35a/` |
| `W33A` | 8/8 | Yes | Yes | `wave33a_fable/` |
| `W33B` | 8/8 | Yes | Yes | `wave33b/` |
| `W34B` | 4/4 | Yes | Yes | `wave34b/` |
| `W35A` | 10/10 | Yes | Yes | `wave35a/`, `wave36c/` |
| `W36B` | 4/4 | Yes | Yes | `wave36b_fable/`, `wave40c/` |
| `W37A` | 9/9 | Yes | Yes | `wave37a/`, `wave37a_p2/`, `wave38a/`, `wave40a/` |
| `W38D` | 4/4 | Yes | Yes | `wave38d/`, `wave38d_p2/`, `wave40c/`, `wave41c/` |
| `W39A` | 3/3 | Yes | Yes | `wave39a/`, `wave41a/` |
| `W39B` | 5/5 | Yes | Yes | `wave39b_fable/`, `wave41e/` |
| `W41B` | 6/6 | Yes | Yes | `wave41b/`, `wave42a/` |
| `W41D` | 3/3 | Yes | Yes | `wave41d/`, `wave42c/` |
| `W42B` | 6/6 | Yes | Yes | `wave42b/`, `wave43a/` |
| `W42D` | 7/7 | Yes | Yes | `wave42d/`, `wave43b/` |
| `W43C` | 4/4 | Yes | Yes | `wave43c/`, `wave44a/` |
| `W43D` | 6/6 | Yes | Yes | `wave43d/`, `wave44b/` |
| `W44C` | 6/6 | Yes | Yes | `wave44c/`, `wave45a/` |
| `W44D` | 5/5 | Yes | Yes | `wave44d/`, `wave45b/` |
| `W45C` | 2/2 | Yes | Yes | `wave45c/`, `wave46a/` |
| `W45D` | 8/8 | Yes | Yes | `wave45d/`, `wave46b/` |
| `W46C` | 4/4 | Yes | Yes | `wave46c/`, `wave46d/` |

## Unrecovered / Integration-Only Waves (`W10..W35`)

See coverage table above: 466/468 `_W\d+[A-Z]?_` claims appear in a rescued `delta*.jsonl` manifest, and all 56 prefixes have both blueprint and verifier/reproduce files in `native/replays/`. The 2 claims not listed inside a `delta*.jsonl` file are both backed on disk:

- **`THM_W22B_UNIFORM_GAP`** — backed directly by `native/blueprints/THM_W22B_UNIFORM_GAP.md` (Steps 1–9).
- **`OPEN_W22B_ASYMPTOTIC_RATIO`** — backed by `wave22b_fable/blueprint_phase2.md` (Steps 11, 14, 24; ledger B4, O2).

Note: `W17` prefix claims (`BARRIER_W17_CONDITIONING`, etc.) are covered by `wave17a/` and `wave18b/`.

The following wave labels appear in `source` strings in `native/claims.jsonl` as **cross-audit / merge integration waves** rather than standalone blueprint scratch folders (their verified upgrades are already merged into `native/claims.jsonl`, `native/oracle.py`, and the audited wave folders above):

- **`W12E`** — Integration/cross-audit commit `cbe85a8` (Waves 11C, 11D, 12B); no standalone `blueprint.md` scratch directory.
- **`W14A`** — Integration/cross-audit commit `39f79ed` (merged `w14a` [= `wave10a`], `w15a`, `w15b`; upgraded `THM_FINITE_CONDUCTOR_FULL_UNIT_SAT`, `THM_Q1_SLIVER_LT3`, `BARRIER_CASE1_MIXED_S1_B`, `OPEN_CONJ_TWO_SIDED_7D`); no standalone Wave 14A `blueprint.md` found in scratch.
- **`W14B`** — Integration/cross-audit commit `27d86ed` (`4da0e75f`, merging `w10`, `w12`, `w13a`, `w13c`); no standalone Wave 14B `blueprint.md` found in scratch.
- **`W16A`** — Integration/cross-audit commit `39f79ed` (`f36348f5`, merging `w14a`, `w15a`, `w15b`); no standalone Wave 16A `blueprint.md` found in scratch.
- **`W25A`** — Integration/cross-audit commit `25e8ee9` (no standalone Wave 25A `blueprint.md` found in scratch; `w23a` is preserved in `wave23a/`).
- **`W28A`** — Integration/cross-audit commit `29cbb41` (`b76d8147`, merging `w24a`, `w25`, `w26`); standalone `audit.py` was not copied as a full wave folder because it targets an ephemeral `repo_merge` layout.
- **`W30A`** — Integration/cross-audit commit `674f37d` (`c2c379bd`, merging `w24a`, `w27`, `w28`, `w29`); no standalone Wave 30A `blueprint.md` found in scratch.

Wave IDs not present in `native/claims.jsonl` or scratch (`W18A`, `W21A`) correspond to integration/merge passes (`bc1375f` / `46bff82`) with no standalone wave blueprint directory.

## Pre-Lever-1 Waves (`W4..W8`)

Pre-Lever-1 Fable strike notes (`fable_wave4_strike.md`, `fable_wave5_strike.md`, `fable_wave6_strike.md`, `fable_wave8_strike.md`) are archived in `research_index_notes/`. Older pre-Lever-1 review scratch directories (`4D`, `5A`, `6A`, `7A-1`, `8B`, `8D`) are outside the `W10..W35` Lever 1 replay scope.
