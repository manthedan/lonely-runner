# Lonely Runner Conjecture Research Repository

An active multi-agent mathematical research repository targeting the **Lonely Runner Conjecture** and its structural walls (linear-height stability, small-doubling rigidity, point-process clearance barriers, dual relation lattices, and normal coverings).

## LLM-Native Research Engine (`native/` — Start Here)

Query the current claims and run the exact counterexamples with the following commands (stdlib Python only — no PyYAML required for `objects.yaml`).

```bash
python3 native/lint_repo.py                                # verify repo hygiene, DAG & oracle
python3 native/query_graph.py --validate --assurance       # DAG check + transitive assurance summary
python3 native/query_graph.py --open --barriers --killed   # active open bridges & dead ends
python3 native/oracle.py                                   # exact Fraction adversarial battery
python3 native/test_regressions.py --fast                  # fast smoke regressions
```

- [`STATE.md`](STATE.md) — Honest <=5-page state of the project (Lean checks, transitive dependency caveats, and literature baselines).
- [`native/Lean-claims.md`](native/Lean-claims.md) & [`native/reproduce_all.py`](native/reproduce_all.py) — Full 25-package Lean verification map and single master reproducibility runner (`--fast`, `--manifests-only`, `--wave`, `--from-scratch`).
- [`native/replays/INVENTORY.md`](native/replays/INVENTORY.md) — Inventory through `wave46d/`. The [replay archive](native/replays/) now has 247 folders through `wave79d/`.
- [`native/PROTOCOL.md`](native/PROTOCOL.md) — Research workflow, review criteria and extended test instructions.
- [`native/objects.yaml`](native/objects.yaml) — Canonical mathematical objects, new proto-definitions, and killer counterexamples (JSON-compatible YAML).
- [`native/claims.jsonl`](native/claims.jsonl) — Machine-readable Implication & Obstruction DAG.
- [`native/blueprints/`](native/blueprints/) — Compact numbered proof blueprints for new claims.
- [`FRONTIER_INDEX.md`](FRONTIER_INDEX.md) — Concise human-readable narrative overview.
- [`CATALOG.md`](CATALOG.md) — Full historical catalog of all 731 archived preprint directories (721 legacy directories organized under [`archive/legacy/`](archive/legacy/), every existing link preserved).

## Latest results

[Sprint playbook](docs/SPRINT_PLAYBOOK.md) · 1435 claims and 1005 objects/counterexamples. The two `LITERATURE` inputs are `INPUT_SZEMEREDI` and `INPUT_FIVE_SPEEDS`.

The graph includes 842 `AUDITED` and 319 `DOUBLE_AUDITED` cards. Transitive assurance is `unconditional=1134`, `conditional=73`, `conditional_audited=39`, `invalid=0`.

**[External Sprints 4, 6, 7 and 8](STATE.md#external-sprints-4-6-7-and-8)** add 42 AI-audited results in 27 packages. [The two-replacement theorem](native/blueprints/sprint8_outliers.md) (`THM_S8_OUTLIERS_TWO`) resolves `OPEN_W20A_R2_CLASSIFICATION`. For $`n\ge9`$ it classifies equality after replacing two speeds in a scaled grid of $`n-1`$ speeds, with no upper bound on the insertions. The original question keeps its historical `OPEN` status.

**[External Sprints 1–2](STATE.md#external-sprints-12)** add 16 AI-audited theorems and two falsified packing claims. For $`n-1`$ distinct positive integer speeds through $`\lfloor9n/4\rfloor`$, $`n\ge3`$, [strict clearance](native/blueprints/sprint2_clearance.md) exceeds $`1/n`$ if at least 499 times as many labels are missing in the lower half of $`[1,n]`$ as in the upper half. [Find a rational time](native/replays/sprint2_clearance/find_time.py) by passing the speeds as integer arguments.

**[Wave 80E and Waves 82A–82D](STATE.md#wave-80e-and-waves-82a82d)** add 19 AI-audited results and three open questions. [82A](native/blueprints/wave82a.md) forces mass above 0.5365 for zero-miss charts with $`b=1`$ and height at most 17/5 at every conductor. [82C](native/blueprints/wave82c.md) excludes a single adelic lattice copy in dimensions six and seven at threshold 1.6049.

**[Waves 81A–81D](STATE.md#waves-81a81d)** add 15 AI-audited results and three open questions. [81A](native/blueprints/wave81a.md) extends the all-conductor height bound to 3 for zero-miss charts with $`b=1`$. [81B](native/blueprints/wave81b.md) proves the additive cylinder independently and gives a single-grid subcover of relative size at least $`211/400`$ in the bounded-rank regime described in the state report. [81C](native/blueprints/wave81c.md) excludes single adelic lattice copies in dimensions at least eight and tightens the four-count bound. [81D](native/blueprints/wave81d.md) gives a local exclusion test for heavy unit-height charts.

**[Wave 79E and Waves 80A–80D](STATE.md#wave-79e-and-waves-80a80d)** add 19 AI-audited results and four open questions. [80B](native/blueprints/wave80b.md) closes the grid assembly and promotes `THM_GRID_INPUT`, completing **4 of 4 foundational structure audits**. [79E](native/blueprints/wave79e.md) bounds Case 1 middle mass at $`C=7/3`$. [80A](native/blueprints/wave80a.md) bounds unit-cell spillover, [80C](native/blueprints/wave80c.md) proves contiguous support, and [80D](native/blueprints/wave80d.md) removes speed bands from the partial sweep bound.

**[Wave 79A–79D](STATE.md#wave-79a79d)** adds 18 AI-audited results and three open questions. [79A](native/blueprints/wave79a.md) bounds primitive-ray mass. [79B](native/blueprints/wave79b.md) proves the rough-composite sieve and label-cut spectrum. [79C](native/blueprints/wave79c.md) excludes the planar Haar lattice with an interval section. [79D](native/blueprints/wave79d.md) studies simultaneous chart avoidance and recurrent bursts.

**[Wave 78A–78C](STATE.md#wave-78a78c)** adds 15 AI-audited results, one unaudited proof and four open questions. [78A](native/blueprints/wave78a.md) studies zero-miss charts. [78B](native/blueprints/wave78b.md) proves a prime-modulus planar sieve and a polynomial-height dichotomy. [78C](native/blueprints/wave78c.md) separates the asymptotic and exact-LRC cases in the Master Reduction Theorem.

**[Wave 77A–77E](STATE.md#wave-77a77e)** adds 21 AI-audited results, one unaudited grid proof and three open questions. [77A](native/blueprints/wave77a.md) proves the dilation and finite atlas bounds without the twelve-speed input. [77B](native/blueprints/wave77b.md) shows why matching limiting single and pair moments can still leave a clearance deficit. [77C](native/blueprints/wave77c.md) bounds exceptional sizes uniformly across prime bands. [77D](native/blueprints/wave77d.md) rules out collective coverage by independent finite-mass charts when none covers alone. [77E](native/blueprints/wave77e.md) clears three legacy structure audits.

**[Wave 76A–76E](STATE.md#wave-76a76e)** adds eight AI-audited theorems, two AI-audited barriers and one open question. [Wave 76A](native/blueprints/wave76a.md) proves $`L(V)>1/(k+1)`$ for every $`k\ge3`$ when a strict majority of the distinct positive integer speeds share the highest 3-adic valuation. The threshold is sharp by $`\{1\}`$ and $`\{1,2\}`$.

**[Wave 75A–75E](STATE.md#wave-75a75e)** adds nine AI-audited theorems and five open questions. [Wave 75B](native/blueprints/wave75b.md) proves $`k`$ distinct positive integer speeds have $`L(V)>1/(k+1)`$ for $`k\ge2056`$ if at least $`\lceil k/2\rceil+2`$ speeds have 2-adic valuation within three of the maximum. [Wave 75C](native/blueprints/wave75c.md) excludes a stationary lift of the last of three projected contact tables from Wave 73C.

**[Wave 74A–74E](STATE.md#wave-74a74e)** adds nine AI-audited theorems and five open questions. [Wave 74B](native/blueprints/wave74b.md) settles the remaining odd sizes. For every $`k\ge16`$, if more than half of the $`k`$ distinct positive integer speeds have 2-adic valuation within two of the maximum, then $`L(V)>1/(k+1)`$.

**[Wave 73A–73E](STATE.md#wave-73a73e)** adds ten AI-audited results and five open questions. [Wave 73D](native/blueprints/wave73d.md) proves clearance of at least $`1/10`$ for any nine distinct positive integer speeds with seven zero starts, one half start and one arbitrary real start. [Wave 73B](native/blueprints/wave73b.md) proves strict clearance under a strict majority in the top three 2-adic levels for every even $`k\ge16`$ and every odd $`17\le k\le2^{33}-1`$.

**[Wave 72A–72E](STATE.md#wave-72a72e)** adds ten AI-audited results and five open questions. [Wave 72D](native/blueprints/wave72d.md) settles the remaining nine-speed case. For any nine distinct positive integer speeds with eight zero starts and one arbitrary start, some time gives clearance at least $`1/10`$.

**[Wave 71A–71E](STATE.md#wave-71a71e)** adds ten AI-audited results and six open questions. For odd $`17\le k\le32767`$, a strict majority in the top three 2-adic levels gave strict clearance except possibly at $`k=19`$.

**[Wave 69A–69E](STATE.md#wave-69a69e)** adds 13 AI-audited results and five open questions. Eight speeds with seven zero starts and one arbitrary start admit clearance at least $`1/9`$. For every $`k\ge16`$, a strict majority in the two highest adjacent 2-adic levels gives strict LRC. Other results address covering cuts, mixed speed bands, grid covers and edits to smooth seeds.

**[Wave 68A–68E](STATE.md#wave-68a68e)** adds 11 AI-audited results and five questions. Wave 68C resolves the mixed-band question for sufficiently large sets, and 68D proves clearance of at least $`1/8`$ for seven speeds with five zero starts, one half start and one arbitrary start. The other results bound the first covering closure, extend strict clearance to two dyadic levels under size conditions, and constrain grid covers and edits to smooth seeds.

**[Wave 67A–67E](STATE.md#wave-67a67e)** adds 12 AI-audited results and six open questions. For $`k\ge4`$ speeds, strict LRC holds when more than half have maximal 2-adic valuation. The wave also classifies affine grid covers and minimal blockers, constructs translated windows, and limits possible failures for edited progressions and selected nonzero starts.

**[Wave 66A–66F](STATE.md#wave-66a66f)** adds 15 AI-audited results and five open questions on general LRC. Short grid covers, 2-adic valuations and divisor grids give sufficient conditions for strict zero-phase clearance. The sprint also determines the sharp size bound for minimal blockers, treats selected half starts and proves LRC for edits confined to one smooth core under size and height restrictions. General LRC remains open.

**[Wave 65D](STATE.md#wave-65d)** determines the global free-shift constant $`a_6=48/35`$. Exactly the six-term arithmetic progressions attain it. The [proof and replay](native/replays/wave65d/blueprint.md) impose no diameter bound.

**[Wave 64](STATE.md#wave-64)** settles the unrestricted Fourier degree at $`\Theta(m/\log m)`$ for coordinate radii at most $`c/m`$ with fixed $`c>0`$. The sharp lower leading constant remains open.

**[Wave 62](STATE.md#wave-62)** proves clearance of at least $`1/7`$ for six distinct positive integer speeds when at most two starts are nonzero after a common time translation.

**[Waves 60–61](STATE.md#waves-6061)** give an explicit uniform free-shift margin and a counterexample of degree at most 111 to the proposed sign-free degree bound at 226 coordinates. Six distinct positive integer speeds with four zero starts, one half start and one arbitrary start attain clearance at least $`1/7`$.

**[Waves 58–59](STATE.md#waves-5859)** prove a uniform gap $`\inf_{k\ge3}a_k>1`$ for the free-shift problem and settle all sufficiently large square-order Singer lifts. Seven distinct positive integer speeds with at most one arbitrary start after translation attain clearance at least $`1/8`$.

**[Waves 56–57](STATE.md#waves-5657)** settle the five-speed first-arrival supremum and rule out rank-two crossing below one. After a time translation, five speeds with at most two nonzero starts attain clearance at least $`1/6`$, and six speeds with at most one attain at least $`1/7`$.

**[Waves 54–55](STATE.md#waves-5455)** add 22 AI-audited theorems and barriers. Five speeds attain clearance at least $`1/6`$ for every half start, even with one arbitrary phase change. The [coprime audit](native/replays/wave55g/blueprint.md) clears the remaining local draft inputs to the polynomial-height majority theorem.

**Waves 50, 56 and 58 · Rifford’s first-lap problem.** Let $`S_k`$ be the supremum of the first time all runners reach distance $`1/(k+1)`$ or more from the origin, measured in laps of the slowest runner.

- **Four speeds.** The supremum $`S_4=31/45`$ is unattained. The strict bound for real speeds in `THM_W50A_FOUR` resolves `OPEN_W50O_FOURTAIL`.
- **Five speeds.** The unrestricted supremum $`S_5=95/66`$ is unattained for both real and integer speeds (`THM_W56A_FIVE`).
- **Six speeds.** The supremum $`S_6=55/42`$ is unattained for both real and integer speeds. Three open intervals of fastest-to-slowest ratios permit arrival after $`6/7`$ (`THM_W58C_SIX`).
- **Nine speeds.** An explicit nine-speed set gives $`S_9\ge 5050/3077`$ (`THM_W50O_LOWER`).
- **General case.** `THM_W50A_DECIDE` decides finiteness for each fixed $`k\ge 2`$. `THM_W50O_GAP` gives a residue test for earliest possible arrival and an upper bound for separated speeds. Fixed additive perturbations of dilated consecutive speeds eventually arrive in less than one lap (`BARRIER_W50O_CONSECUTIVE`). Growth with $`k`$ remains open.

**Wave 51 · Integrity.** A 12-speed example gives $`k\bar L=6409391227/19884636200<32/99`$, refuting the proposed mean-window infimum (`FALSE_W51_MEAN_32_99`). Ten restored dependencies on six cards changed assurance. Validation now checks stated proof inputs against `depends_on`. The AST checker rejects inexact math and requires a visible `Fraction` operand for division in replays from Wave 51 onward.

**[Waves 52–53](STATE.md#waves-5253)** add 16 AI-audited theorems and barriers on exceptional lifts, shifted covers, Sidon cuts and marked dilation models. The corrected local replacement rule gives $`\limsup c_k\le 2888791/2916000`$. The [frontier index](FRONTIER_INDEX.md) lists all verification tiers.

## Best Current Verified & Audited Bounds

| Problem | Best Result | Verification |
| --- | --- | --- |
| All $`k \ge 2`$ moving speeds | Clearance $`> 0.5275/k`$ (measure $`> 10^{-14}`$) | **Lean 4.34** ([`gain55-preprint/`](gain55-preprint/)) |
| All sufficiently large $`k`$ | Clearance $`> 0.53565/k`$ ($`\eta = 0.0713`$) | **Conditional / Unaudited draft** (depends on DRAFT_REPLAYED gain71; see [STATE.md](STATE.md)) |
| Pairwise-coprime speeds, all sufficiently large $`n`$ | Clearance $`>(1+\eta)/n`$ on a set of measure at least $`n^{-B}`$ for absolute $`\eta,B>0`$ | **AI-audited**, unconditional in the graph after [Wave 55G](native/replays/wave55g/blueprint.md) ([dyadic intervals](native/blueprints/THM_COPRIME_SHELLS.md), [divisibility test](native/blueprints/THM_PRIME_FIBERS.md)) |
| Pairwise-coprime speeds, all sizes | Strict clearance $`>1/n`$ beyond an explicit single-exponential cutoff $`\lceil e^{10^{10007}}\rceil`$ (`THM_W39A_EFFECTIVE_COPRIME`, `THM_W39A_COPRIME_FINITE_REDUCTION`; earlier `THM_EFFECTIVE_COPRIME` triple-exp cutoff retained). | [Cutoff](native/blueprints/THM_EFFECTIVE_COPRIME.md), [Wave 39A/41A](native/replays/wave41a/blueprint.md), **unconditional** in DAG (AI-audited; not human-reviewed) |
| Full $`(k,M)`$ random Lonely Runner phase diagram (`THM_W41B_LINEAR`, `THM_W42D_PHASE`, `THM_W42D_INTERVAL`, `THM_W42D_SHIFT`, `THM_W41B_HEIGHT`, `THM_W46C_RATIONAL`, `THM_W46C_UPPER`, `THM_W46C_REGULAR`, `THM_W46C_WINDOW`) | Exact polynomial $`\max\{\frac{4}{3},\frac{\alpha+1}{2}\}\frac{\log k}{k}`$ transition at $`\alpha=5/3`$, linear $`\frac{4\log k}{3\lambda\log(\lambda/(\lambda-1))k}`$, and $`O_{\Pr}(1/k)`$ critical window; real speeds & fixed shifts $`\Pr(L>\frac{\log k}{32k})\ge1-\exp(-128\sqrt k/\log^2k)`$ | **Audited** (Waves 41B/42A, 42D/43B, 46C/46D; `unconditional`) |
| Perarnau–Serra Open Problems 4, 7, 8 & 10 (`THM_W45D_DROP`, `THM_W45D_SPARSE`, `THM_W43C_WINDOWS`, `THM_W44C_BOHR`, `THM_W44C_LAPS`, `THM_W42B_UNIFORM`, `THM_W43D_POWER`) | Translation stability & linear $`1.44\times10^{12}k`$ sparse bound; lacunary window/mixed-growth LRC; Bohr eq. (23) & $`39083/32088>1`$ first-arrival witness; Fourier uniformity $`L\le\min(1/2,24\eta^{2/3}+18/M)`$ & sublinear $`B_h`$ ($`h\ge k^{1-10^{-90}}`$) strict LRC | **Audited** (Waves 42B/43A, 43C/44A, 43D/44B, 44C/45A, 45D/46B; `unconditional`) |
| Deterministic short-relation strict LRC (`THM_W37A_SHORT_TRIPLES`, `THM_W41B_TRIPLES`, `THM_W41B_SIEVE`) | Pure 3-term short relations give $`p_{k+1}>1/300`$ and $`L>1/k`$ ($`k\ge64`$), plus bounded-order sieve $`L>\alpha/k`$ for all fixed $`\alpha\ge1`$ | **Audited** (Waves 37A-P2/40A, 41B/42A; `unconditional`) |
| Sufficiently small $`B_T`$ ($`n\ge2`$), including sufficiently large coprime lists | Clearance $`c/n`$ for every fixed $`c < 3/4`$ ($`0.70/n, 0.74/n, 0.749/n`$ explicit) | **Lean 4.37** ([`coprime-clearance/lean`](native/formalizations/coprime-clearance/lean/)) |
| Sufficiently small $`B_T+B_3`$, including typical uniform $`n`$-subsets of $`[1,H]`$ for $`H\ge n^3(\log n)^3`$ | $`L(V)>1.003/n`$ with probability tending to one in the random model | **Audited** (Wave 7B/8D) |
| Normalized clearance | $`\inf L/\bar L>2`$ outside $`\{g\},\{g,2g\}`$ | [Uniform gap](native/blueprints/THM_W22B_UNIFORM_GAP.md), audited |
| Stationary unit-window covers | The least intensity for $`g_2\le1`$ is computable and at most $`\nu\le19/12`$. The infimum for $`g_2=1`$ is exactly $`\nu`$. | [Word test](native/blueprints/THM_STATIONARY_WORDS.md), [complete positivity](native/blueprints/THM_CP_GAPS.md), audited |
| Almost covers with $`2k_{\mathrm{eff}}/N\le1.504+o(1)`$ | One grid of length $`NT_N`$ suffices for any $`T_N\to\infty`$, at arbitrary list size and height | [Effective cover](native/blueprints/THM_EFFECTIVE_COVER.md), audited |
| Arbitrary-height burst-penalty bridge (`THM_W37A_BURST_BRIDGE`, `THM_W37A_CLOCK_BURST`, `THM_W37A_ENERGY_BURST`, `THM_W41D_DIL_BOUND`) | Grid-sparse sets with $`\limsup Q_N\le1/8`$ (or $`<1/3`$ on all translates) satisfy eventual $`L(V)>1/N`$; dilation cover intensity $`m>1.6049`$ (`THM_W41D_DIL_BOUND`) | **Audited** (Waves 37A-P1/38A, 40D, 41D/42C; `unconditional` after `INPUT_VOID_EXCHANGE` audit) |
| Near $`g[1,n-1]`$ with $`r=o(n)`$ holes and at most $`n`$ speeds | $`p_n\gg ((r-\log^*n)/n)^2`$ when $`r-\log^*n\to\infty`$ | [Sharp isolation](native/blueprints/THM_QUADRATIC_ISOLATION.md), [examples](native/blueprints/THM_GRID_EDGE.md), audited |
| Two complete grids $`g_1[m_1] \cup g_2[m_2]`$ | **Exact LRC $`1/(\lvert V\rvert+1)`$ for ALL dilations & lengths** | **Lean 4.37** ([`two-grids/lean`](native/formalizations/two-grids/lean/)) |
| Arbitrary-height replacements omitting $`1`$ or $`d\le 2N/5`$ | Clearance $`>1/(N+1)`$ for $`m \le N/4`$ ($`1\notin V`$) & $`m \le N\varphi(d)/(20d)`$ | **Lean 4.37** ([`missing-replacements/lean`](native/formalizations/missing-replacements/lean/)) |
| Replace one speed of $`g[n-1]`$ for $`n\ge4`$, or $`101(1+\log_2 n)r\le n`$ replacements for $`n\ge10^8`$ | Uniform elementary exact LRC + sharp $`\log^* n`$ obstruction tower | **Lean 4.37** ([`replacement-rigidity/lean`](native/formalizations/replacement-rigidity/lean/)) |
| Hybrid $`G \cup R`$ & finite congruence engine | $`s^2/24 \le p_N \le 4\sqrt{s}`$, Band/Four-Set/One-Third/Doubling-Cover laws | **Lean 4.37** ([`mediant-hybrid/lean`](native/formalizations/mediant-hybrid/lean/), [`band-laws/lean`](native/formalizations/band-laws/lean/), [`window-forcing/lean`](native/formalizations/window-forcing/lean/)) |
| Small-doubling stability ($`\lvert V-V\rvert \le KN`$, any height) | **Reduces to linear-height stability $`[CN]`$** for every fixed $`C`$ | **Audited** (Wave 3B/4D) |
| Linear-height stability $`V \subset [CN]`$ | **Case 2 closed for every fixed $`C \ge 1`$**; macroscopic $`C=9/4`$ odd mod-4 strips closed through $`1/3`$ (`THM_W36B_MARGINAL_SATURATION`, `THM_W38D_ODD_EVEN_PRICE`, `THM_W38D_P2_NONCOPRIME`, `THM_W38D_P2_STRIP`) | **Double-Audited** (`<3N`, all fixed $`C`$) + **Audited** (Waves 36B/38D/40C/41C; `unconditional`) |
| Poisson pair correlations | $`\nu > 1.52016235`$; cyclic perfect difference step $`> 1.520148k`$ ($`k\ge 10^5`$) | **Lean 4.37** ([`poisson-gaps/lean`](archive/legacy/poisson-gaps/lean/)) |

## Active Open Walls (`native/claims.jsonl`)

1. **`OPEN_CASE1_3N` & `OPEN_CASE1_ALL_CN`:** Kill Case 1 (two-sided near-unit saturation approaching $`2N`$ from both sides) using Band 1 low + Band 2 blocked + Cut Doubling $`\implies`$ closes all fixed $`[1, CN]`$ and *all* unrestricted-height small-doubling stability!
2. **`OPEN_MU_STAR_G2`** asks whether the intensity optimum $`\mu_*`$ equals the deterministic Poisson pair gap optimum $`\nu`$. [Unequal lengths](native/blueprints/THM_VARIABLE_PALM.md) have a separate strict gap above $`3/2`$.
3. **`OPEN_STRUCT_VS_RAND_ALL_V`:** Global Structure-vs-Randomness dichotomy gluing low-$`B_T`$ (each fixed $`c<3/4`$ gives $`c/k`$) to high-energy grid/fiber conditioning for all $`V`$ (escaping `gain71`).
4. **`OPEN_COPRIME_EXACT_LRC`:** Prove $`1/(n+1)`$ for the remaining sizes of pairwise-coprime sets ($`\{1,3,4,7\}`$ attains $`1/5`$).
5. **`OPEN_DUAL_LATTICE_ODD`** concerns odd relations in the dual lattice. **`OPEN_ADELIC_JOINING`** asks whether one chart in the [arbitrary-height compactification](native/blueprints/THM_ADELIC_ATLAS.md) must carry an almost cover. The [single-chart description](native/blueprints/THM_ATLAS_CLOSURE.md) leaves the joint law with the remaining speeds open.

## Lean 4 verification

All 25 Lean packages have green CI runs. The root package, local Gain55 (both Lean 4.34) and OddCubes (Lean 4.37) have separate workflows. The other 22 passed [`lean-packages.yml` at `4a06bdb1`](https://github.com/manthedan/lonely-runner/actions/runs/51339918304) on 23 December 2026. Four packages in [native/formalizations](native/formalizations/) cover parts of Papers 1–3. See [STATE §8](STATE.md#8-all-ten-lean-verified-claims) for the ten claim cards. Gain55 also passed CI in [lonely-runner-formal](https://github.com/manthedan/lonely-runner-formal) ([Zenodo](https://doi.org/10.5281/zenodo.25406094)). Routine formalization remains paused.

### A two-percent gain in the Lonely Runner problem

The baseline 2% Lean 4.34.0 verification guide remains in [`CATALOG.md`](CATALOG.md#a-two-percent-gain-in-the-lonely-runner-problem) and [`docs/verification.md`](docs/verification.md).

## Standalone Preprints (`paper/`)

| Preprint | Verification |
| --- | --- |
| [The Sharp Phase Diagram of Random Lonely Runners](paper/phase-diagram/paper.pdf) | Exact finite checks and rational bounds for the survival product |
| [Quasirandomness, Sidon and $`B_h`$ Sets, and Short Relations in the Lonely Runner Conjecture](paper/sidon-triples/paper.pdf) | v3 · Poisson avoidance for short sums, Sidon translates and a triples criterion. Exact checks include Singer, Bose and Ruzsa families. |
| [Half-Integer Shifts and Collision Defects in the Shifted Lonely Runner Conjecture](paper/defect-shifts/paper.pdf) | v3 · Half-integer starts on consecutive speeds for every size and defect-at-most-two certificates on finite boxes. C01–C28 pass in both modes. |
| [A 5.5 percent gain in the Lonely Runner problem](gain55-preprint/gain55.pdf) | Lean 4 verification of the universal bound |

These AI-assisted papers await independent human review. `AUDITED` denotes an AI cross-audit. The finite checks leave the asymptotic proofs for human refereeing.

**Palomar.** Registered entries are `rank-three` ([PALOMAR-2026-12-19-000264](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000264&version=1)), `gain55` ([PALOMAR-2026-12-21-000093](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000093&version=1)), `uniform-count` ([PALOMAR-2026-12-22-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000003&version=1)) and `defect-shifts` ([PALOMAR-2026-12-24-000156](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000156&version=1)). See [STATE](STATE.md#preprints-and-registry) for the three newer manuscripts and hosted preflights.

## Credit and License

AI systems generated the arguments, formalizations, and exposition under Daniel Dubats' direction. The two-percent baseline builds on [Hu and Jing](https://arxiv.org/abs/2610.23790) and uses [Ali Uyar's Lean modules](LonelyRunner/) under their [original MIT license](LonelyRunner/LICENSE). The [MIT license](LICENSE) covers the repository's code; manuscripts, PDFs, READMEs, and prose documentation are outside that grant. See [`CATALOG.md`](CATALOG.md) for per-preprint provenance.
