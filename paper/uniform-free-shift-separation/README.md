# Uniform free-shift separation (Paper 2 draft)

`manuscript.tex` is a self-contained draft on the lonely runner problem with a
freely chosen shift. It normalises the best guarantee to `a_k = inf k·Γ(V)`,
so `a_k = 1` is the trivial value.

| Result | Statement |
| --- | --- |
| Theorem 1.1 | `a_k ≥ 1 + ½·10^-300000000` for every `k ≥ 3` |
| Theorem 1.2 | The same floor in every rank; ordinary-shift transfer with cost `kD/(4m)`; `2×n` grid bound |
| Theorem 1.3 | `101/100 ≤ a_6 ≤ 48/35` |
| Theorem 1.4 | Real and integer full-time shifted infima agree; sharp `√2 − 1` floor on the first unit window |

None of these proves ordinary shifted or unshifted LRC.

## Review status

- The paper passed an Opus 5.6 `xhigh` referee review. The requested fixes are
  applied in this copy.
- `THM_W60C_EFFECTIVE_MARGIN` (effective margin) and `THM_W60C_SIX` (six
  runners) are `AUDITED` in `native/claims.jsonl`.

## Build

Run `pdflatex manuscript.tex` twice. The bibliography is inline. Appendix B
holds a standard-library Python program that checks the six-offset upper bound
and the one finite case, `{0,…,5}`, left in the lower bound. It prints
`verified`. It uses `assert`, so run it without `-O`; the ancillary script does
not have this restriction.

## Reproduce the finite checks

From this directory, with Python 3.9 or later (tested on 3.11 and 3.12) and nothing else (the file also
runs when copied elsewhere on its own):

```bash
python3 -OB ancillary/verify_paper2.py
```

It takes about a second, prints `All 12 checks passed.` and exits with status 0.
It covers both checks of Appendix B, the exclusion at frequency `(3, 15)`, the
colour margins, the `2×2` grid, the shifted witness `15/94 < 1/6`, the exact
fibre sums and Pell approximants for `√2 − 1`, and the exponent in Appendix A.
The general arguments are proved by hand in the manuscript. For arXiv, upload
the contents of `ancillary/` as `anc/`.

## Sources

| Manuscript | Repository source |
| --- | --- |
| §3 | `native/replays/wave58d`, with the `wave59d` audit repairs |
| §4 | `native/replays/wave58d`, `native/replays/wave60c` |
| §5 | `native/replays/wave64b`, Steps 13–15 |
| Appendix A | `native/replays/wave60c` |

## Differences from the repository proofs

- §3 is reorganised relative to the audited proof: one neighbouring-slopes
  lemma, a different limit construction and new Borel–Cantelli events.
- The six-offset lower bound uses a Fourier reduction to the single set
  `{0,…,5}` in place of the source's exhaustive search. The set `{0,2,3,4,5,7}`
  is excluded analytically at frequency `(3, 15)`.
- The baseline bound `a_k ≥ 1` and the triple-colour estimate are proved in the
  text.

## Before submission

- [ ] Fill in the author line.
- [ ] Compile with a full TeX installation. No PDF has been built yet.
- [x] Bibliography checked entry by entry on 2026-12-22 against arXiv, Crossref,
      zbMATH and `native/literature.yaml`.
- [x] Ancillary script runs from an isolated copy (2026-12-22).
