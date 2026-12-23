# Uniform separation for runners with a free common shift (Paper 2)

The [manuscript](manuscript.tex) studies the largest empty arc guaranteed
for arbitrary phases. Its worst-case length is `2a_k/k`, where
`a_k = inf k·Γ(V)` over sets of k distinct integer offsets.

| Result | Statement |
| --- | --- |
| Theorem 1.1 | a_k ≥ 1 + ½·10^-600 for every k ≥ 3 |
| Theorem 1.2 | Same infimum in every rank, ordinary-shift transfer with cost kD/(4m), and a 2×n grid bound |
| Theorem 1.3 | a₆ = 48/35 without a diameter restriction. Only six-term arithmetic progressions attain equality for real offsets or integer vectors. |
| Theorem 1.4 | Equal full-time shifted infima for real and integer speeds, and the sharp √2 − 1 floor on the first unit window |

Up to affine equivalence, the integer sets with 6Γ below 24/17 are
{0,1,2,3,4,5} at 48/35, {0,1,2,4,5,6} at 18/13, and {0,1,2,3,4,6}
and {0,1,2,3,4,7} at 7/5. The set {0,1,2,5,6,7} attains 24/17.

For non-collinear sets the sharp minima of kΓ for k = 3, 4, 5, 6 are
3/2, 3/2, 25/16, 3/2 respectively. The 2×3 grid attains 3/2.
Section 4 also settles four of the six primitive residue types modulo 3.
The minima for (4,2) and (4,1,1) remain in [3/2, 45/29] and
[3/2, 157/101], respectively. These results do not settle ordinary LRC.

## Reproduce the finite checks

Run the [standalone verifier](ancillary/verify_paper2.py) with Python 3.9+
from this directory. It needs only the standard library and also runs when
copied elsewhere on its own.

    python3 -OB ancillary/verify_paper2.py

Allow about 35–45 seconds on the test machine. Success exits with status 0
and ends with the following line.

    PASS: all checks passed. a_6 = 48/35, attained only by six-term progressions.

Appendix B supplies the witness and residue data. The script checks the
small four-sets, non-collinear case splits and planar witnesses, exact
six-set evaluations, and the residue trees for 6/13, 8/17 and 1/2.
It compares 28 collision tests with exhaustive search, reconstructs 60
rational phase vectors and tests 32 small sets directly. The manuscript
proves why the finite lift tests suffice at all larger diameters.
It also checks the numerical inequalities of Appendix A, and retains the
original checks of the coarse progression grid, colour estimates, Fourier
exclusion, shifted witness and first-window bounds.

## Lean 4 verification

The [Lean 4 package](../../native/formalizations/paper2_uniform_shift/README.md)
proves every main theorem of the manuscript (Theorems 1.1, 1.2, 1.3 and 1.4),
with Lean and Mathlib v4.37.0. It has 1,117 declarations in 54 modules, no
`sorry` and no `native_decide`, and uses only the standard axioms `propext`,
`Classical.choice` and `Quot.sound`. It is replayed by `leanchecker`; its 83
audited main results and their dependencies (55,433 declarations) are also
checked by Nanoda.

### What is machine-checked

Names are in the `Paper2` namespace.

| Manuscript | Lean declaration | Statement |
| --- | --- | --- |
| Theorem 1.1 | `uniform_separation` | a_k ≥ 1 + ½·10^-600 for every k ≥ 3, as printed |
| Theorem 1.1 | `one_lt_iInf_aConst` | inf over k ≥ 3 of a_k is greater than 1 |
| Theorem 1.1, other forms | `uniform_separation_rank`, `uniform_separation_real` | The 10^-600 margin for integer vectors of any rank and for distinct real speeds |
| Theorem 1.2 (i) | `aConst_le_rank`, `isGLB_rank` | Same infimum a_k in every rank |
| Theorem 1.2 (ii) | `shifted_lower_bound` | Lower bound for the ordinary shifted problem |
| Theorem 1.2 (iii) | `grid_lower`, `grid_lower_sharp` | 2×n grid lower bound, sharp at n = 2 |
| Theorem 1.3, value | `aConst_six_eq` | a₆ = 48/35 |
| Theorem 1.3, equality | `six_eq_iff`, `six_eq_iff_rank`, `six_eq_iff_real` | Only six-term arithmetic progressions attain 48/35: integers, any rank, real speeds |
| Theorem 1.3, classification | `six_lt_iff`, `classify`, `six_012345`, `six_012456`, `six_012346`, `six_012347` | The four integer sets with 6Γ < 24/17 and their values |
| Theorem 1.3, boundary | `six_012567` | 6Γ = 24/17 at 012567 |
| Theorem 1.3, not on a line | `isLeast_noncollinear_three`, `…_four`, `…_five`, `…_six` | Exact minima 3/2, 3/2, 25/16, 3/2 of kΓ for k = 3, 4, 5, 6 |
| Theorem 1.3, grid | `grid23` | 6Γ of the 2×3 grid is 3/2 |
| After Theorem 1.3 | `shifted_six` | The bound 8/35 − D/(4m) without the shift |
| Theorem 1.4 (i) | `sInf_real_eq_sInf_nat` | Real and integer speed infima coincide for all fixed phases |
| Theorem 1.4 (i), free shift | `isGLB_real` | a_k is also the infimum over distinct real speeds |
| Theorem 1.4 (ii), lower bound | `window_lower_bound`, `window_exists` | k·L₁ ≥ √2 − 1 on the first unit window, even with repeated speeds |
| Theorem 1.4 (ii), sharpness | `window_sharp_even`, `window_odd`, `window_odd_tendsto` | Equality of the infimum for even k; convergence along odd k |
| Lemma 2.2, Proposition 2.3 | `forest_lemma`, `one_le_aConst` | Forest lemma; a_k ≥ 1 for k ≥ 2 |

The statements of Theorem 1.3 are checked, but its finite steps are not the
printed ones. In place of the collision test and its stability argument, the
Lean kernel evaluates a checker, proved sound in Lean, on certificates that name
times and arcs (`decide +kernel`). The certificates were found by a randomised
search outside Lean; the proof does not depend on that program.

### Appendix A is the checked proof of Theorem 1.1

Appendix A writes out the Lean proof of `uniform_separation` lemma by lemma,
with the same constants. Its last subsection lists the Lean declaration behind
each lemma. It uses only Section 2 of the manuscript:

1. If all gaps are at most 2 + 10^-600, a window inequality with a small gain
   shows that adjacency of typical neighbours persists (A.2–A.4).
2. Persistence forces still faster runners to arrive from behind a runner that
   is faster than both its neighbours (A.5). Counting them gives the step from
   a set of fastest runners to many much faster ones (A.6–A.8).
3. Two steps produce a runner that must pass between two neighbours whose gap
   hardly changes, a contradiction (A.9).

The text shortens a few elementary arguments and treats null sets and
measurability briefly. Section 3 keeps a second, soft proof of inf a_k > 1
through a limiting line system. That proof is not machine-checked, and
Theorem 1.1 does not depend on it.

An earlier draft printed the margin ½·10^-300,000,000 with another proof. The
package still contains that weaker bound as `uniform_separation_paper`.

### What is not yet in Lean

None of these is part of Theorems 1.1–1.4.

- Section 3: the soft proof of inf a_k > 1 (limiting line system and infinite
  descent).
- Section 4: the table of minima by residue class modulo three, and the Fourier
  comparison that follows it.
- Lemma 4.2: the values w₃, w₄, w₅ as stated, and the bound ½ + 1/288 for five
  integers not in arithmetic progression. Lean proves the three lower bounds
  (`gathers_three`, `gathers_four`, `gathers_five`), but of the matching upper
  bounds only that for w₄ (`four_witness`).
- Remark 4.1.
- After Theorem 1.4: that the infimum of L₁ is zero without v_i ≥ 1.

For the finite computations in the printed proofs these rely on the manuscript
text and [`ancillary/verify_paper2.py`](ancillary/verify_paper2.py), an exact
computer check that is not a formal proof.

**The statements have not been independently reviewed.** The package metadata
records it as self-assessed, with no line-by-line human review. There is no
Challenge/Solution pair, so there has been no Comparator run;
`CheckStatements.lean` restates the main results with the package definitions
unfolded.

### Reproduce the Lean checks

From the repository root:

    cd native/formalizations/paper2_uniform_shift/lean
    lake exe cache get
    lake build
    lake env lean CheckStatements.lean
    lake env lean CheckAxioms.lean
    LEAN_NUM_THREADS=1 lake env leanchecker Paper2UniformShift

The Nanoda replay uses
[`scripts/verify_lean_package.py`](../../scripts/verify_lean_package.py). It
needs `leanexport`, `nanoda_bin`, the Python packages `jsonschema` and `PyYAML`,
and a local copy of the formalization.yaml v0.4 schema. From the repository
root:

    python3 scripts/verify_lean_package.py \
        native/formalizations/paper2_uniform_shift/lean SCHEMA_JSON

## Sources and review

| Manuscript | Repository source |
| --- | --- |
| §3 | native/replays/wave58d with the wave59d audit repairs |
| §4, small sets | native/replays/wave52b and wave54a, with a direct collision test for the 52 small four-sets |
| §4, six runners | native/replays/wave65d, with a Fourier comparison from wave60c |
| §5 | native/replays/wave64b, Steps 13–15 |
| Appendix A | The Lean modules `Deficit`, `Turnover`, `Maximal`, `Persistence`, `Blocking`, `Local`, `Crowd`, `Transport`, `Step` and `Separation` of native/formalizations/paper2_uniform_shift |

The six-runner results correspond to the audited claims THM_W65D_SIX_EXACT,
THM_W65D_NONCOLLINEAR and THM_W65D_COLOUR_TYPES. The earlier referee
review covered the previous draft. Section 3 reorganises its source using
a neighbouring-slopes lemma, a different limit construction and new
Borel–Cantelli events. Appendix A is new: it replaces the argument of
native/replays/wave60c, and its prose has had no independent review.

## Before submission

- [ ] Fill in the author line.
- [ ] Publish the Lean package and insert the public archive URL here and in the
      "Formal verification" paragraph of the manuscript: `[URL]`.
- [ ] Add the AI-assistance disclosure (`formalization.yaml` records that an AI
      agent produced the Lean code): `[disclosure]`.
- [ ] Have someone independent compare the Lean statements with the manuscript.
- [x] Build the PDF with TeX (36 A4 pages in `tectonic 0.15.0`). The bibliography is inline.
- [ ] Inspect the final PDF.
- [x] Bibliography checked on 2026-12-22 against arXiv, Crossref, zbMATH and native/literature.yaml.
- [x] Standalone ancillary script tested in isolation under Python optimization.

For arXiv, upload the contents of `ancillary/` as `anc/`.
