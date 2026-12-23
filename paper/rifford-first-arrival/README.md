# How late can the first lonely time be?

Self-contained LaTeX manuscript on the first arrival time `τ(v)`, measured in laps of the slowest
runner, and its supremum `S_k`.

Main results: `S_5 = 95/66` and `S_6 = 55/42`, both unattained; exact supremum `26433/17672` for
seven speeds of ratio at most 32; the arithmetic-progression barrier `min(k/(k+1), 1/2 + 5/k)`;
the `k^(-2/3)` dispersion theorem and its individual-train barrier; the exact outlier law.
Unrestricted `S_7`, and boundedness of `S_k`, remain open and are stated as such.

## Build

`manuscript.tex` needs only `geometry`, `amsmath`, `amssymb`, `amsthm` and `hyperref`. Run
`pdflatex manuscript.tex` two or three times.

## Reproduce the finite checks

From this directory, with Python 3.9 or later (tested on 3.11 and 3.12) and nothing else (the file also runs when copied
elsewhere on its own):

```bash
python3 -OB ancillary/verify_paper3.py        # one worker process per processor
python3 -OB ancillary/verify_paper3.py 4      # four worker processes
```

It needs about six minutes of processor time (53 seconds on 24 processors), prints
`All 17 checks passed.` and exits with status 0. It covers C1–C11 with the node counts of the
manuscript's table, the explicit families for `k ≤ 7`, the table of vectors for `k = 8..16`,
Bonfioli's `k = 8` family, and the constants of the hand proofs. Checks titled `sample` test
hand-proved statements on finitely many examples and are not part of a proof. The upper bound
`S_4 ≤ 31/45`, which the manuscript only quotes, is not checked. For arXiv, upload the contents of
`ancillary/` as `anc/`.

## Where each result comes from

Paths are relative to `native/replays/`. The ancillary script is a standalone port of the `verify.py`
files next to each source. Labels C1–C11 refer to the table in the manuscript's appendix.

| Manuscript | Source | Computation |
|---|---|---|
| Thm 1.1 (five speeds) | `wave56a`, steps 1–13 | C1–C3 |
| Thm 1.2 (six speeds) | `wave58c`, steps 1–15 | C4–C9 |
| Thm 1.3 (seven speeds, ratio ≤ 32) | `wave64c`, steps 13–15 | C11 |
| Thm 1.4 (progressions) | `wave58c`, steps 16–21 | none |
| Thm 1.5, Cor 1.6 (dispersion) | `wave64c`, steps 6–12; `wave62g`, step 8 | C10 |
| Thm 1.7 (individual-train barrier) | `wave64c`, steps 2–5 | C10 |
| Thm 1.8, Prop 4.11 (outliers) | `wave62g`, steps 10–14 | none |
| Thm 4.8, Prop 4.9 (shifts) | `wave62g`, steps 3–9 | none |
| Intro, `S_4 = 31/45` (quoted, not reproved) | `wave50_astra`, FOUR; audit `wave50_audit_opus` | not in the ancillary script |
| Sec. 6, lower bounds for `k = 8..16` | `wave50_opus` §2, `THM_W50O_LOWER`; audit `wave50_audit_astra` | exact finite checks |

Two items come from outside the replays. The merging proposition in Sec. 5 is Bonfioli's Theorem C,
with a proof written out in the manuscript. The `k = 8` family with no ratio cutoff is Bonfioli's
(`doi:10.5281/zenodo.24953580`, unrefereed); its four first-lap times and the eighth runner's lap
counts were rechecked in exact arithmetic.

## Differences from the sources

- Speeds are indexed from 1. For six speeds the two largest are written `e < f` (the source has `f < e`).
- Six-speed ratio intervals have lower end `1/A_16`. The source takes a maximum with a second term,
  which is redundant at a late node: there `u > 6`, so `u A_1i > 6`, and `A_1i <= 1` then gives
  `A_16 <= A_1i A_i6 < u A_i6 / 6`. Both facts are needed.
- An explicit integer family approaching `95/66` was added (Remark 3.4).
- The six- and seven-speed chains were recomputed, so intermediate jumps may differ from those in the
  source programs. The speed families and final endpoints are the same. The ancillary script checks
  the chains printed in the manuscript, with the manuscript's speed order.
- The constant `320` in Thm 1.7(ii) makes the source's `Ω(δ^(2/3))` explicit.

## Before submission

- [ ] Supply author names and affiliations (placeholder in `\author`).
- [ ] Build the PDF with a TeX installation and read the log. This has not been done.
- [x] Bibliography checked entry by entry on 2026-12-22 against arXiv, Crossref, Zenodo, zbMATH and
      `native/literature.yaml`. The Bonfioli and Henriksson items were unrefereed announcements on
      that date.
- [x] Programs bundled as one standalone file, `ancillary/verify_paper3.py`. It does not import the
      repository module `oracle`, and it runs from an isolated copy (2026-12-22).
