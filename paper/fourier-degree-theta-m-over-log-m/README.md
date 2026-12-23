# The Fourier degree of slab-avoiding tests is Θ(m / log m)

Self-contained manuscript: [`manuscript.tex`](manuscript.tex).

`d*(m,r)` is the least total degree of a real trigonometric polynomial on the
`m`-torus with positive mean that is nonpositive whenever some `‖x_i‖ ≤ r_i`.

| Result | Statement |
|---|---|
| Theorem 1.1 | `d*(m,r) ≥ c₀ m/log m` for all `m ≥ 2` and all radii; `d*(m,r) ≤ (1+ε) m/log m` for `0 ≤ r_i ≤ c/m`, `m ≥ m₀(c,ε)`. Equivalently for the lower bound: positive cubature on the coordinate hyperplanes through degree `c₀ m/log m`. |
| Theorem 1.2 | `E[F Σ_j j S_j²/h_j] ≤ C₀(Δ+J) E F` for nonnegative `F` of weighted degree `≤ Δ` on signs of dyadic weights `j ≤ J`. |
| Theorem 1.3 | Square-minus-majorant tests cost `(1+o(1)) m/log m`, and no less; explicit example `m = 226`, `r_i = 1/227`, `(D,B,M) = (9,50,14)`, degree `≤ 113` (actually `111`). |
| Corollary 1.4 | For large `k`: the shifted lonely runner property holds when `λ₁(v) > (1/2+ξ) k/log k`; hence every large counterexample has `≥ (1/2−ξ)k` independent relations of `ℓ¹`-length `≤ (1/2+ξ) k/log k`. |
| Proposition 5.4 | `d*(2,0) = d*(3,0) = 2`, `d*(6,0) = d*(7,0) = 4`, `d*(4,0), d*(5,0) ∈ {2,3}`. |

**Scope.** This settles the order of a *method*, not the lonely runner
conjecture. Corollary 1.4(i) says nothing about structured speeds: `1,…,k` has
`λ₁ = 3`. The leading constant of the lower bound, `c_* ∈ (0,1]`, is open.

**Context.** The unrestricted shifted conjecture is false for `5 ≤ k ≤ 17`
(Blanco–Criado–Santos, arXiv:2603.24784) and for all `k ≥ 95` (Poliakova,
arXiv:2609.23952). When `Σ tan²(π r_i) < 1`, the least degree of a test obeying a
parity sign condition on its coefficients is exactly `k` (Yi–Gill–Kim–Bu,
arXiv:2610.40694v3); without that condition it is `O(k/log k)` for `r_i ≤ c/k`.

**Sources.** Consolidates `native/replays/wave60e` (harmonic taper, sparse
extension), `native/replays/wave62a` (cubature reduction only) and
`native/replays/wave64a` (weighted signs, unrestricted degree). Their
`verify.py` scripts hold the exact finite checks of those waves. The `m = 226`
parameters and the certificates for `d*(7,0)` and `d*(5,0)` are newer than the
replays; the manuscript prints every number needed to recheck them in rational
arithmetic, and the ancillary script below does so.

**Reproduce the finite checks.** From this directory, with Python 3.9 or later (tested on 3.11 and 3.12)
and nothing else (the file also runs when copied elsewhere on its own):

```bash
python3 -OB ancillary/verify_paper1.py
```

It takes about a second, prints `All 8 checks passed.` and exits with status 0.
It covers the `m = 226` example, the tests for `d*(2,0)`, `d*(3,0)`, `d*(5,0)`
and `d*(7,0)`, the cubature behind `d*(6,r) ≥ 4`, the Beta moments and
recurrence, the grid cubature and the shifted witness `15/94 < 1/6`. The script
does not check the asymptotic theorems; those are proved in the manuscript and
machine-checked in Lean (next section). For arXiv, upload the contents of
`ancillary/` as `anc/`.

## Lean 4 verification

Every numbered theorem, proposition and corollary of the manuscript is
machine-checked in Lean 4 + Mathlib `v4.37.0`, in two packages that do not depend
on each other. Neither contains `sorry`, `axiom` or `native_decide`; the only
axioms are `propext`, `Classical.choice` and `Quot.sound`. Not every lemma is
formalized verbatim, and the remarks and open problems are not formalized (see
*Caveats*).

| Package | Namespace | Declarations (axiom audit) | Audited main results |
|---|---|---|---|
| [`paper1_weighted_signs`](../../native/formalizations/paper1_weighted_signs) | `Paper1Signs` | 1,040 | 95 |
| [`paper1_fourier_certificates`](../../native/formalizations/paper1_fourier_certificates) | `Paper1` | 626 | 86 |

`CheckAxioms.lean` audits every declaration in `paper1_weighted_signs` and every exported declaration in `paper1_fourier_certificates` (using `module` mode); "main results" are those
listed in `formalization.yaml`. Each package README maps the manuscript to Lean
names in detail.

### `paper1_weighted_signs`: lower bound and sign inequality

| Manuscript | What is checked | Lean (`Paper1Signs.`) |
|---|---|---|
| Theorem 1.1(i) | `d*(m,r) ≥ c₀ m/log m`, `c₀ = 10⁻¹⁸`, all `m ≥ 2`, all `r ≥ 0` | `dStar_lower_bound` |
| Theorem 1.1(iii) | positive cubature on the hyperplanes, `1 ≤ d ≤ c₀ m/log m` | `hyperplane_cubature`, `hyperplane_cubature_finite` |
| Theorem 1.2 | every `F ≥ 0` on the cube, `C₀ = 2^17` | `weighted_sign_inequality` |
| Lemma 2.1 | Beta moments and the integral formula for `Λ_m` | `gam_eq_integral`, `gam_averaging`, `supportFunctional_eq_integral` |
| Proposition 2.2 | three-way equivalence and the additional assertions | `criterion`, `criterion_supplement` |
| Proposition 2.3 | grid cubature, `d*(m,r) ≥ d+1`, `d*(m,r) ≥ ⌊√m⌋` | `gridLaw_cubature`, `succ_le_dStar_of_grid`, `sqrt_le_dStar` |
| Lemmas 3.1, 3.2 | logarithmic drop, two integrals | `log_drop`, `integral_sin_sq_div`, `integral_log_cos_div` |
| Proposition 3.3 | simultaneous dilation | `dilation_proposition` |
| Lemmas 3.4–3.6 | binomial weight, moment matching, pattern polynomials | `b_recursion`, `hasProd_bbar`, `b_log_drop'`, `moment_matching_signs`, `patternPoly_pos`, `patternPoly_tail`, `patternPoly_truncated` |
| Lemmas 4.1–4.4 (grid forms) | kernels, key estimate, generating polynomial | `sum_mul_gker`, `tilt_bound`, `tilt_bound_bootstrap`, `gen_eq_psi`, `gen_bounds` |
| Lemma 4.5 (polynomials in `cos θ`) | growth off the interval | `growth` |
| Lemma 4.6 | bounds for `Ψ_f` | `abs_psi_le`, `le_psi`, `abs_eval_le_pow` |
| Proposition 4.7 | `Λ_m(f) ≥ (2/5)∫f` | `supportFunctional_ge` |
| Proposition 5.4(ii) | the `m = 6` quarter-grid witness, `d*(6,r) ≥ 4` | `quarterLaw_moment`, `four_le_dStar_six` |

The package also proves statements that are not in the manuscript, such as smaller
constants for squares in Theorem 1.2.

### `paper1_fourier_certificates`: upper bound and applications

| Manuscript | What is checked | Lean (`Paper1.`) |
|---|---|---|
| Theorem 1.1(ii) | `d*(m,r) ≤ (1+ε) m/log m`, `0 ≤ r_i ≤ c/m`, large `m` | `dStar_upper_asymptotic` |
| Theorem 1.3(i) | `sqm(m,r) ≤ (1+ε) m/log m` | `sqm_upper_asymptotic` |
| Theorem 1.3(ii) | `sqm(m,r) ≥ (1−ε) m/log m` | `sqm_lower_asymptotic` |
| Theorem 1.3(iii) | `sqm(226, 1/227) ≤ 111`, hence `d*(226, 1/227) ≤ 111` | `Taper.sqm_226_le_111`, `dStar_226_le_111` |
| Corollary 1.4(i) | threshold `(1/2+ξ) k/log k` | `lonely_of_lambda1` |
| Corollary 1.4(ii) | `≥ (1/2−ξ)k` independent short relations | `short_relations_of_not_lonely` |
| Theorem 5.5 | the weighted sparse extension | `exists_clear_extension` |
| Lemmas 5.1, 5.2 | taper norms and slab majorant | `Taper.integral_T_sq`, `Taper.integral_U_sq`, `Taper.integral_V_sq`, `Taper.T_sq_le_R`, `Taper.integral_R` |
| Proposition 5.3 | the taper test | `Taper.test_isTest`, `Taper.isSqm` |
| Proposition 5.4(i)–(iv) | all small values stated | `dStar_two`, `dStar_three`, `four_le_dStar_six`, `dStar_six`, `dStar_seven`, `dStar_four_five` |
| Lemmas 5.8–5.11 | few short completions, separated sets, orbit coefficients, mass near a slab | `exists_pivots`, `separated_le`, `Taper.norm_orb_coef_le`, `Taper.Core.integral_trigSum_le`, `Taper.Core.integral_T_sq_le` |
| §1.1 | transfer from tests to clear times | `IsTest.exists_clear`, `exists_clear_of_dStar_lt` |
| §1.1 | shifted 5-runner counterexample, maximum `15/94 < 1/6` | `shifted_five_counterexample`, `shifted_five_max` |

### Caveats

- **Two definitions of `d*`.** `Paper1Signs.dStar` and `Paper1.dStar` are declared
  independently, with the same text. No Lean theorem combines Theorem 1.1(i) and
  (ii) into `d* = Θ(m/log m)`.
- **Different proofs and lemma forms.** In particular:
  - Lemmas 4.1–4.4 replace torus integrals by averages over a finite grid and are
    stated for the grid; `η = 1/100` replaces `1/(4C₁)`.
  - Lemma 4.5 follows from Chebyshev extremality, for polynomials in `cos θ` only.
  - Lemma 3.6 is proved with `N = 1024 H`, `H ≥ max(h,1)`.
  - Proposition 2.2 (certificate direction, in the upper-bound package) uses an
    explicit symmetrised test instead of convex separation.
  - The sets in Lemma 5.8 and Corollary 1.4(ii) are chosen greedily, not as pivot
    columns.
  - In Section 5.5 some parameters differ (kernel order `m⁵` for `m³`,
    `s₀ = ⌈8 log m⌉` for `⌈20 log m⌉`), Lemma 5.11(ii) computes no variance, and
    Lemmas 5.6 and 5.7 are absorbed into the proof of Theorem 5.5.

  So the Lean proofs certify the results, not each line of the text.
- **No independent statement-alignment review.** Both `formalization.yaml` files
  record `review: self-assessed`. There is no Challenge/Solution pair, hence no
  Comparator run. `CheckStatements.lean` restates the main results for a reader to
  compare with the manuscript.

### Re-check

In each package's `lean/` directory (`Paper1WeightedSigns` or
`Paper1FourierCertificates` as `<Library>`):

```bash
lake exe cache get
lake build
lake env lean CheckStatements.lean
lake env lean CheckAxioms.lean
LEAN_NUM_THREADS=2 lake env leanchecker -v <Library>   # kernel replay
```

The Nanoda replay of the main results is run by
[`scripts/verify_lean_package.py`](../../scripts/verify_lean_package.py)
(arguments: the `lean/` directory and a local copy of the `formalization.yaml`
v0.4 schema).

**Before submission.**

- [ ] Insert author data (placeholder in `\author`).
- [x] Build the PDF with TeX and read the log (29 pages in both `tectonic 0.15.0` and `pdfTeX`, zero warnings or overfull boxes).
- [x] Bibliography checked entry by entry on 2026-12-22 against arXiv, Crossref,
      zbMATH and `native/literature.yaml`.
- [x] Ancillary script runs from an isolated copy (2026-12-22).
- [ ] Publish the two Lean packages and insert the public archive URL here and in
      the "Formal verification" paragraph of the manuscript: `[URL]`.
- [ ] Add the AI-assistance disclosure (both `formalization.yaml` files record
      that an AI agent produced the Lean code): `[disclosure]`.
- [ ] Have someone independent compare the Lean statements with the manuscript.

**Build.** `pdflatex manuscript.tex` (three passes) with `amsmath`, `amssymb`, `amsthm`,
`geometry`, `hyperref`. Do not commit build products.
