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
recurrence, the grid cubature and the shifted witness `15/94 < 1/6`. The
asymptotic theorems are proved by hand in the manuscript. For arXiv, upload the
contents of `ancillary/` as `anc/`.

**Before submission.**

- [ ] Insert author data (placeholder in `\author`).
- [ ] Build the PDF with a TeX installation and read the log. This has not been done.
- [x] Bibliography checked entry by entry on 2026-12-22 against arXiv, Crossref,
      zbMATH and `native/literature.yaml`.
- [x] Ancillary script runs from an isolated copy (2026-12-22).

**Build.** `pdflatex manuscript.tex` (three passes) with `amsmath`, `amssymb`, `amsthm`,
`geometry`, `hyperref`. Do not commit build products.
