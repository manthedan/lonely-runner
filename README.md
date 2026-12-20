# Lonely Runner Conjecture Research Repository

An active multi-agent mathematical research repository targeting the **Lonely Runner Conjecture** and its structural walls (linear-height stability, small-doubling rigidity, point-process clearance barriers, dual relation lattices, and normal coverings).

## LLM-Native Research Engine (`native/` — Start Here)

Instead of parsing hundreds of prose preprints, ingest the live frontier in ~3k tokens and run exact-arithmetic falsification in <1s:

```bash
python3 -m pip install PyYAML  # in a virtual environment, for DAG validation
python3 native/lint_repo.py                                # verify repo hygiene, DAG & oracle
python3 native/query_graph.py --open --barriers --killed   # active open bridges & dead ends
python3 native/oracle.py                                   # exact Fraction adversarial battery
```

- [`native/PROTOCOL.md`](native/PROTOCOL.md) — 5 hard rules (Barrier-First Gate, Oracle-First Falsification, Compressed Proof DAGs, zero bound-grinding).
- [`native/objects.yaml`](native/objects.yaml) — Canonical mathematical objects, new proto-definitions, and killer counterexamples.
- [`native/claims.jsonl`](native/claims.jsonl) — Machine-readable Implication & Obstruction DAG.
- [`native/blueprints/`](native/blueprints/) — Compact numbered proof blueprints for new claims.
- [`FRONTIER_INDEX.md`](FRONTIER_INDEX.md) — Concise human-readable narrative overview.
- [`CATALOG.md`](CATALOG.md) — Full historical catalog of all 731 archived preprint directories (every existing link preserved verbatim).

## Best Current Verified & Audited Bounds

| Problem | Best Result | Verification |
| --- | --- | --- |
| All $`k \ge 2`$ moving speeds | Clearance $`> 0.5275/k`$ (measure $`> 10^{-14}`$) | **Lean 4.37** ([`gain55-preprint/`](gain55-preprint/)) |
| All sufficiently large $`k`$ | Clearance $`> 0.53565/k`$ ($`\eta = 0.0713`$) | **Audited** ([`gain71/`](gain71/) + Wave 7B/8D) |
| Pairwise-coprime speeds, all sufficiently large $`n`$ | Clearance $`>(1+\eta)/n`$ on a set of measure at least $`n^{-B}`$ for absolute $`\eta,B>0`$ | **Audited proof drafts** ([dyadic intervals](native/blueprints/THM_COPRIME_SHELLS.md), [divisibility test](native/blueprints/THM_PRIME_FIBERS.md)) |
| Sufficiently small $`B_T`$ ($`n\ge2`$), including sufficiently large coprime lists | Clearance $`c/n`$ for every fixed $`c < 3/4`$ ($`0.70/n, 0.74/n, 0.749/n`$ explicit) | **Lean 4.37** (`formalize-coprime-clearance`) |
| Low-$`(B_T + B_3)`$ & random $`n`$-subsets ($`H \ge n^3(\log n)^3`$) | **$`L(V) \ge 1.003/n`$** (crosses full asymptotic LRC $`1/n`$!) | **Audited** (Wave 7B/8D) |
| $`g_2 \le 1`$ covering example | Exact $`g_2(r) \equiv 1`$ process with all gaps $`\le 1`$ at $`\mu \to 2`$ ($`c \to 1`$) | **Audited** (Wave 7B/8D) |
| Two complete grids $`g_1[m_1] \cup g_2[m_2]`$ | **Exact LRC $`1/(\lvert V\rvert+1)`$ for ALL dilations & lengths** | **Lean 4.37** (`formalize-two-grids`) |
| Arbitrary-height replacements omitting $`1`$ or $`d\le 2N/5`$ | Clearance $`>1/(N+1)`$ for $`m \le N/4`$ ($`1\notin V`$) & $`m \le N\varphi(d)/(20d)`$ | **Lean 4.37** (`formalize-missing-replacements`) |
| Replace one speed of $`g[n-1]`$ for $`n\ge4`$, or $`101(1+\log_2 n)r\le n`$ replacements for $`n\ge10^8`$ | Uniform elementary exact LRC + sharp $`\log^* n`$ obstruction tower | **Lean 4.37** (`formalize-replacement-rigidity`) |
| Hybrid $`G \cup R`$ & finite congruence engine | $`s^2/24 \le p_N \le 4\sqrt{s}`$, Band/Four-Set/One-Third/Doubling-Cover laws | **Lean 4.37** (`formalize-mediant-hybrid`, `formalize-band-laws`, `formalize-window-forcing`) |
| Small-doubling stability ($`\lvert V-V\rvert \le KN`$, any height) | **Reduces to linear-height stability $`[CN]`$** for every fixed $`C`$ | **Audited** (Wave 3B/4D) |
| Linear-height stability $`V \subset [CN]`$ | **Case 2 closed for every fixed $`C \ge 1`$** (conductor-free), **Nonlinear Hunter–Worsley** survives all 8 trees; **only Case 1 open** | **Double-Audited** (`<3N`) + Waves 9B and 10A (all fixed $`C`$) |
| Poisson pair correlations | $`\nu > 1.52016235`$; cyclic perfect difference step $`> 1.520148k`$ ($`k\ge 10^5`$) | **Lean 4.37** (`formalize-poisson-gaps`) |

## Active Open Walls (`native/claims.jsonl`)

1. **`OPEN_CASE1_3N` & `OPEN_CASE1_ALL_CN`:** Kill Case 1 (two-sided near-unit saturation approaching $`2N`$ from both sides) using Band 1 low + Band 2 blocked + Cut Doubling $`\implies`$ closes all fixed $`[1, CN]`$ and *all* unrestricted-height small-doubling stability!
2. **`OPEN_MU_STAR_G2`:** Pin down the exact universal $`g_2 \le 1`$ extremal constant $`\mu_* \in [3/2, 2]`$ for unit intervals. Transferring this bound to unequal interval lengths is a separate question.
3. **`OPEN_STRUCT_VS_RAND_ALL_V`:** Global Structure-vs-Randomness dichotomy gluing low-$`B_T`$ (each fixed $`c<3/4`$ gives $`c/k`$) to high-energy grid/fiber conditioning for all $`V`$ (escaping `gain71`).
4. **`OPEN_COPRIME_EXACT_LRC`:** Prove $`1/(n+1)`$ for the remaining sizes of pairwise-coprime sets ($`\{1,3,4,7\}`$ attains $`1/5`$).
5. **`OPEN_DUAL_LATTICE_ODD` & `OPEN_SCALE_FREE_ADELIC`:** New unifying definitions via the dual relation lattice $`\Lambda_v = v^\perp \cap \mathbb{Z}^k`$ / zonotope covering / sign-definite odd-relation Poisson duality and scale-free adelic compactification.

## Lean 4.37.0 Verification Archive

19 completed Lean 4.37.0 packages (7 staged at [`manthedan/lonely-runner-formal`](https://github.com/manthedan/lonely-runner-formal) — Zenodo DOI [`10.5281/zenodo.25406094`](https://doi.org/10.5281/zenodo.25406094) — and 12 on `formalize-*` feature branches; routine Lean formalization is paused while focus stays on open mathematical walls).

### A two-percent gain in the Lonely Runner problem

The baseline 2% Lean 4.34.0 verification guide remains in [`CATALOG.md`](CATALOG.md#a-two-percent-gain-in-the-lonely-runner-problem) and [`docs/verification.md`](docs/verification.md).

## Credit and License

AI systems generated the arguments, formalizations, and exposition under Daniel Dubats' direction. The two-percent baseline builds on [Hu and Jing](https://arxiv.org/abs/2610.23790) and uses [Ali Uyar's Lean modules](LonelyRunner/) under their [original MIT license](LonelyRunner/LICENSE). The [MIT license](LICENSE) covers the repository's code; manuscripts, PDFs, READMEs, and prose documentation are outside that grant. See [`CATALOG.md`](CATALOG.md) for per-preprint provenance.
