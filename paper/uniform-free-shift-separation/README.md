# Uniform separation for runners with a free common shift (Paper 2)

The [manuscript](manuscript.tex) studies the largest empty arc guaranteed
for arbitrary phases. Its worst-case length is `2a_k/k`, where
`a_k = inf k·Γ(V)` over sets of k distinct integer offsets.

| Result | Statement |
| --- | --- |
| Theorem 1.1 | a_k ≥ 1 + ½·10^-300000000 for every k ≥ 3 |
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

Allow about 45 seconds on the test machine. Success exits with status 0
and ends with the following line.

    PASS: all checks passed. a_6 = 48/35, attained only by six-term progressions.

Appendix B supplies the witness and residue data. The script checks the
small four-sets, non-collinear case splits and planar witnesses, exact
six-set evaluations, and the residue trees for 6/13, 8/17 and 1/2.
It compares 28 collision tests with exhaustive search, reconstructs 60
rational phase vectors and tests 32 small sets directly. The manuscript
proves why the finite lift tests suffice at all larger diameters.
The original checks of the coarse progression grid, colour estimates,
Fourier exclusion, shifted witness, first-window bounds and effective
exponents are retained.

## Lean 4 scope

The [Lean 4 package](../../native/formalizations/paper2_uniform_shift/README.md)
machine-checks the first-window √2 − 1 result, forest lemma, a_k ≥ 1
for k ≥ 2, the exact 2×2 grid value 4Γ = 3/2 and the witness giving
a₆ ≤ 48/35. It also checks the 2×3 grid upper bound. The sharp six-runner
lower bound, classification, non-collinear theorem and uniform margin
are outside that formalisation. The package README gives build and
axiom-checking commands.

## Sources and review

| Manuscript | Repository source |
| --- | --- |
| §3 | native/replays/wave58d with the wave59d audit repairs |
| §4, small sets | native/replays/wave52b and wave54a, with a direct collision test for the 52 small four-sets |
| §4, six runners | native/replays/wave65d, with a Fourier comparison from wave60c |
| §5 | native/replays/wave64b, Steps 13–15 |
| Appendix A | native/replays/wave60c |

The six-runner results correspond to the audited claims THM_W65D_SIX_EXACT,
THM_W65D_NONCOLLINEAR and THM_W65D_COLOUR_TYPES. The earlier referee
review covered the previous draft. Section 3 reorganises its source using
a neighbouring-slopes lemma, a different limit construction and new
Borel–Cantelli events.

## Before submission

- [ ] Fill in the author line.
- [ ] Run `pdflatex manuscript.tex` twice and inspect the PDF. The bibliography is inline.
- [x] Bibliography checked on 2026-12-22 against arXiv, Crossref, zbMATH and native/literature.yaml.
- [x] Standalone ancillary script tested in isolation under Python optimization.

For arXiv, upload the contents of `ancillary/` as `anc/`.
