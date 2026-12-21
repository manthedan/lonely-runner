# Lean Verification Map & Explicit Inputs

*Inventory based on `manthedan/lonely-runner` `main` @ `1a964885` (21 Lean 4 packages total: 9 covering the 10 `LEAN_VERIFIED` claim cards in [`native/claims.jsonl`](claims.jsonl), plus 12 additional merged packages). Inspired by `gbdl/ds-frontier`’s `Lean-equations.md` and explicit-input audit.*

**Lockstep invariant.** [`native/check_state_sync.py`](check_state_sync.py) verifies that the exact set of claim IDs in Table 1 equals `{c["id"] for c in claims if c["status"] == "LEAN_VERIFIED"}` and that linked package locations exist in the checkout or sparse index.

**Axiom standard.** The target for the checked declarations is at most the three standard Lean/Mathlib axioms (`propext`, `Classical.choice`, `Quot.sound`). A source scan cannot certify axiom dependencies. Scans of the Lean sources found zero `sorry`, `admit`, `axiom` declarations, `native_decide`, or `unsafe` outside intended statement placeholders in `Challenge.lean` (comment-only mentions of `admit`/`axiom` in docstrings/comments are excluded).

**CI legend.**
- `CI-built`: A GitHub Actions workflow in `.github/workflows/` builds the package and runs its statement/axiom checks on `main`.
- `static-scan only`: Package is merged on `main` with `CheckSignatures.lean` and `CheckAxioms.lean` (plus `CheckStatements.lean` where present), but has no dedicated Lean build workflow on `main`.

## 1. All 10 `LEAN_VERIFIED` Claims in `native/claims.jsonl`

| Claim ID | Statement ($`k = \lvert V\rvert`$ unless noted) | Exact Lean Path on `main` | Toolchain | Key Declaration(s) | Build / CI Evidence | What remains an input |
| --- | --- | --- | --- | --- | --- | --- |
| `THM_GAIN55` | For every finite $`V \subset \mathbb{Z}_{>0}`$ with $`k \ge 2`$, $`\operatorname{meas}\{t \in [0,1] : \lVert vt \rVert > 211/(400k)\ \forall v \in V\} > 10^{-14}`$ (so $`L(V) > 0.5275/k`$). | [`gain55-preprint/lean/`](../gain55-preprint/lean/) (170 files, 42,682 lines) | `v4.34.0` | `LonelyRunner.Gain55.general` (`Gain55/Comparison.lean`, exported by `Gain55.lean`, checked by `Verify.lean`) | `CI-built` (`.github/workflows/gain55-lean.yml`; separate external package `lonely-runner-formal/gain55`) | None beyond standard axioms (`propext`, `Classical.choice`, `Quot.sound`); Mathlib v4.34.0. |
| `THM_COPRIME_3Q` | For each $`c < 3/4`$, there exist $`T, \varepsilon, \delta > 0`$ such that $`B_T \le \varepsilon \implies \operatorname{meas}\{t\in[0,1]:\forall v\in V,\ \lVert vt\rVert>c/n\}\ge\delta`$ for all $`n \ge 2`$. Applies to pairwise coprime $`V`$ for all $`n \ge k_0(c)`$ (explicit $`\delta`$ at $`c = 0.70, 0.74, 0.749`$). | [`native/formalizations/coprime-clearance/lean/`](formalizations/coprime-clearance/lean/) (26 files, 2,423 lines) | `v4.37.0` | `CoprimeClearance.low_ratio_clearance`, `CoprimeClearance.pairwise_coprime_clearance` (17 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; has `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | The general theorem gives existential $`k_0(c)`$ and $`\delta(c)`$ (no numerical cutoff stated); standard axioms only. |
| `THM_TWO_GRIDS` | For $`V = g_1[1, m_1] \cup g_2[1, m_2]`$ with any positive steps and lengths, $`L(V) \ge 1/(\lvert V\rvert + 1)`$. Also gives an explicit positive measure lower bound when $`m_i \le (1-\varepsilon)N`$. | [`native/formalizations/two-grids/lean/`](formalizations/two-grids/lean/) (27 files, 2,581 lines) | `v4.37.0` | `TwoGrids.two_grids_lonely_runner`, `TwoGrids.two_grids_measure` (7 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; exact LRC for two dilated intervals (measure part uses explicit parameters $`0<\varepsilon\le1/2`$, $`B=2^{124}/\varepsilon^{10}`$ and threshold $`N \ge (384 B^2/\varepsilon)^2`$). |
| `THM_MISSING_1_D` | For nonempty $`V \subseteq [1, H]`$ with $`m = \lvert V \setminus [1,N]\rvert`$, if $`1 \notin V`$ and $`4m \le N`$, or some positive $`d \notin V`$ has $`5d \le 2N`$ and $`20dm \le N\varphi(d)`$, then $`p_{N+1}(V) > 0`$ (so $`L(V) > 1/(N+1)`$). | [`native/formalizations/missing-replacements/lean/`](formalizations/missing-replacements/lean/) (13 files, 817 lines) | `v4.37.0` | `MissingReplacements.missing_one_strict`, `MissingReplacements.missing_d_strict` (12 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; structural hypothesis $`1 \notin V`$ or $`d \notin V`$ with given density bound. |
| `THM_REPLACEMENT_RIGIDITY` | Replace $`r`$ distinct elements of $`g[1, n-1]`$ by distinct positive speeds outside the grid: $`L(V) \ge 1/n`$ if $`r=1`$ ($`n \ge 4`$), or if $`n \ge 10^8`$ and $`101(1 + \log_2 n)r \le n`$. | [`native/formalizations/replacement-rigidity/lean/`](formalizations/replacement-rigidity/lean/) (38 files, 4,257 lines) | `v4.37.0` | `ReplacementRigidity.single_replacement`, `ReplacementRigidity.elementary_replacement` (20 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; applies only within the stated $`r`$ and $`n`$ range. |
| `THM_MEDIANT_HYBRID` | Explicit lower bound for $`p_N(G \cup R)`$ with $`G \subseteq g[1, m]`$, $`1\le m\le N-2`$ and arbitrary finite $`R`$; exact miss length on a Farey interval $`(a/q, b/r)`$. | [`native/formalizations/mediant-hybrid/lean/`](formalizations/mediant-hybrid/lean/) (23 files, 2,156 lines) | `v4.37.0` | `MediantHybrid.hybrid_grid_lower`, `MediantHybrid.mediant_gap_formula` (27 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; the lower bound is positive iff $`\sum_{r\in R}(1+\eta_r) < N/2`$. Gap formula requires `top N V q r` and $`bq-ar=1`$ (see `Challenge.lean`). |
| `THM_WITNESS_DENSITY_EQ` | For integers $`H \ge N \ge 2`$ and nonempty $`V \subseteq [1, H]`$, $`s^2/24 \le p_N(V) \le 4\sqrt{s}`$ where $`s = K(V; 2H)/H^2`$. | [`native/formalizations/band-laws/lean/`](formalizations/band-laws/lean/) (31 files, 3,235 lines) | `v4.37.0` | `BandLaws.witness_density` (34 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; bounded-height hypothesis $`V \subseteq [1, H]`$. |
| `THM_BAND_FOURSET_ONETHIRD` | Exact four-set criterion for rational time $`b/M`$ ($`bx \equiv 1 \pmod M`$) to clear; if $`H < 3N`$, $`1 \notin V`$, and $`p_N(V) = 0`$, then $`3\lvert V \cap (N, H]\rvert \ge N - 2`$. | [`native/formalizations/band-laws/lean/`](formalizations/band-laws/lean/) (shared package with `THM_WITNESS_DENSITY_EQ`) | `v4.37.0` | `BandLaws.four_set`, `BandLaws.one_third_law` | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; four-set requires coprime positive $`x,z`$, $`M=2x+z>H`$, $`2N\le M<3N`$. One-third requires $`N\ge3`$ and the stated hypotheses. |
| `THM_WINDOW_FORCING_6C` | Counting inequalities forcing elements of $`V \subseteq [1, H]`$ into windows when $`p_N(V)`$ is small and $`2N - 1 \le H < 3N`$. | [`native/formalizations/window-forcing/lean/`](formalizations/window-forcing/lean/) (27 files, 2,841 lines) | `v4.37.0` | `WindowForcing.strip_count`, `WindowForcing.two_thirds` (35 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; both require $`N\ge3`$. See `strip` for the modulus range and `two_thirds` in `Challenge.lean` for the missing-prime and parity bounds, $`\lvert V\rvert\le N`$ and $`p_N(V)=0`$. |
| `THM_POISSON_GAPS_152016` | Non-runner companion: unit-spacing sequences with Poisson pair correlations have $`\limsup`$ gap $`> 152016235/100000000`$; cyclic perfect difference sets of size $`k \ge 10^5`$ have a step $`d`$ with $`250000 d > 380037 k`$. | [`archive/legacy/poisson-gaps/lean/`](../archive/legacy/poisson-gaps/lean/) (31 files, 3,109 lines) | `v4.37.0` | `PoissonGaps.poisson_gap_numeric`, `PoissonGaps.perfect_difference_gap` (14 theorems in `comparator.json`) | `static-scan only` (no Lean build workflow on `main`; `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean`) | None beyond standard axioms; abstract point-process / difference-set hypotheses. |

None of the 10 `LEAN_VERIFIED` claims has any `depends_on` edge in [`native/claims.jsonl`](claims.jsonl); these are separate Mathlib projects. CI labels describe configured builds, not a fresh replay. Speeds are distinct positive integers unless otherwise specified.

## 2. Additional Merged Lean 4 Packages on `main`

These 12 Lean 4 packages are also present on `main` @ `1a964885` and are not tied to one of the 10 `LEAN_VERIFIED` cards in Table 1:

| Package | Exact Lean Path on `main` | Toolchain | Files / Lines | Check Files | Build / CI Evidence |
| --- | --- | --- | ---: | --- | --- |
| `DoubleGap` / `LonelyRunner` / `IntegerRace` (2% baseline) | [`DoubleGap.lean`](../DoubleGap.lean) (root `lakefile.toml`) | `v4.34.0` | root package | `Verify.lean` | `CI-built` (`.github/workflows/lean.yml`) |
| `OddCubes` | [`odd-cubes/lean/`](../odd-cubes/lean/) | `v4.37.0` | 68 / 8,212 | `CheckSignatures.lean`, `CheckAxioms.lean` | `CI-built` (`.github/workflows/odd-cubes-lean.yml`) |
| `Replacement` (`bounded-height`) | [`archive/legacy/bounded-height/lean/`](../archive/legacy/bounded-height/lean/) | `v4.37.0` | 23 / 2,490 | `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `CoprimeOdd` | [`archive/legacy/coprime-odd/lean/`](../archive/legacy/coprime-odd/lean/) | `v4.37.0` | 107 / 12,236 | `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `CoprimeThirds` | [`archive/legacy/coprime-thirds/lean/`](../archive/legacy/coprime-thirds/lean/) | `v4.37.0` | 146 / 14,116 | `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `EvenCubes` | [`archive/legacy/even-cubes/lean/`](../archive/legacy/even-cubes/lean/) | `v4.37.0` | 107 / 11,694 | `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `GroupCubes` | [`archive/legacy/group-cubes/lean/`](../archive/legacy/group-cubes/lean/) | `v4.37.0` | 30 / 3,131 | `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `IntervalCubes` | [`archive/legacy/interval-cubes/lean/`](../archive/legacy/interval-cubes/lean/) | `v4.37.0` | 38 / 3,619 | `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `OddNormalCoverings` | [`archive/legacy/odd-normal-coverings/lean/`](../archive/legacy/odd-normal-coverings/lean/) | `v4.37.0` | 78 / 7,805 | `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `RankThree` | [`archive/legacy/rank-three/lean/`](../archive/legacy/rank-three/lean/) | `v4.37.0` | 117 / 9,653 | `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `TwoGroups` | [`archive/legacy/two-groups/lean/`](../archive/legacy/two-groups/lean/) | `v4.37.0` | 20 / 1,655 | `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |
| `UniformCount` | [`archive/legacy/uniform-count/lean/`](../archive/legacy/uniform-count/lean/) | `v4.37.0` | 263 / 29,639 | `CheckStatements.lean`, `CheckSignatures.lean`, `CheckAxioms.lean` | `static-scan only` |

## 3. Verification Commands

To build and inspect the exported axioms of any `static-scan only` package locally (with `elan` installed):

```bash
cd "$PACKAGE_LEAN_DIR"  # set this to the package path first
lake exe cache get
lake build
if test -f CheckStatements.lean; then lake env lean CheckStatements.lean; fi
lake env lean --run CheckSignatures.lean
lake env lean CheckAxioms.lean
```

Inspect the printed axiom lists against the standard above. From the repository root, for the three `CI-built` packages:

```bash
# Gain55 (THM_GAIN55)
bash gain55-preprint/lean/verify.sh --replay

# Root 2% baseline (DoubleGap / LonelyRunner / IntegerRace)
bash scripts/verify.sh --replay

# OddCubes
(cd odd-cubes/lean && lake exe cache get && lake build && lake env lean --run CheckSignatures.lean && lake env lean CheckAxioms.lean)
```
