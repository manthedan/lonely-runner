# Frontier Index · Daniel Dubats · Updated 2026-12-21 (LLM-Native Engine Live!)

## LLM-Native Research Pack (FASTEST START — fetch in 1 command!)
- `https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/native/PROTOCOL.md` (5 hard anti-grind & oracle-first rules)
- `https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/native/objects.yaml` (25 canonical objects, proto-definitions & killer counterexamples)
- `https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/native/claims.jsonl` (44-node machine-readable Implication & Obstruction DAG — ingest entire frontier in ~3k tokens!)
- `https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/native/query_graph.py` (`--validate --open --barriers --killed --deps <ID>`)
- `https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/native/oracle.py` (stdlib-only exact `Fraction` adversarial oracle — test any conjectured lemma in <2s!)

## How agents should use this file
1. Read on Mac or Yukon with `curl -fsSL https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/FRONTIER_INDEX.md`
2. Check [live main](https://github.com/manthedan/lonely-runner/commits/main/) against recent preprints (`parallel-classes`, `phase-dilates`, `reciprocal-factors`, `tree-charts`, `bounded-height/height-mill`, `height-gap`).
3. Start with the bounds and double-audited theorems below, then check the **Counterexamples and dead ends** table BEFORE attempting a proof so you never repeat a killed path.
4. Mirrored Mac striker memos on `origin/research-index`:
   - `fable_ideas_2026_12_20.md` · `helium_ideas_2026_12_20.md`
   - `fable_wave4_strike.md` · `fable_wave5_strike.md` · `fable_wave6_strike.md`

## Current bounds (best verified / audited)

| Question | Best result | Evidence |
| --- | --- | --- |
| All $`k \ge 2`$ moving speeds | Clearance $`>0.5275/k`$ for measure $`>10^{-14}`$ | **Lean-4.37-verified** · `gain55` |
| Finite-$`n`$ universal spectral/knapsack | $`>0.5450/n`$ ($`n\ge 55`$), $`>0.5475/n`$ ($`n\ge 110`$), $`>0.5500/n`$ ($`n\ge 550`$) | **Audited (6A exact `__int128`)** · 5D + 6A |
| All sufficiently large $`k`$ | $`>0.5355/k`$ (uniformly positive measure, no explicit cutoff) | Draft · `gain71` (replayed byte-for-byte in 6A) |
| Pairwise-coprime / all-prime / low-$`B_T`$ ($`n \ge 2`$) | **Clearance $`c/n`$ for every fixed $`c < 3/4`$** (explicit $`0.70/n`$, $`0.74/n`$, $`0.749/n`$) | **Lean-4.37-verified** · `formalize-coprime-clearance` (`5409b1ce`) |
| Exact $`1/(k+1)`$ for fixed $`k`$ | Fixed $`k \le 15+`$ already solved in 2026 lit (`arXiv:2604.23906`, `2609.02604`); our 2B/3A certificates slash prime ceilings to $`137`$ ($`k=9`$) & $`157`$ ($`k=10`$) | Audited 2B/3A (focus now strictly on all-$`N`$ theorems) |
| Two complete grids $`g_1[m_1]\cup g_2[m_2]`$ | **Exact LRC for ALL dilations and ALL lengths** + uniform slack measure bound | **Lean-4.37-verified** · `formalize-two-grids` (`2bf20272`) |
| Arbitrary-height replacements of $`[N]`$ omitting $`1`$ or $`d`$ | Strict exact LRC for **$`m \le N/4`$** ($`1\notin V`$) and **$`m \le N\varphi(d)/(20d)`$** ($`d\le 0.4N`$), NO height bound, NO $`N_0`$ cutoff | **Lean-4.37-verified** · `formalize-missing-replacements` (`6731bc26`) |
| Arbitrary-height replacements of $`g[n-1]`$ (general) | Exact LRC for $`r \le 10^{-6}n`$ ($`n \ge 10^{2650}`$) + elementary variant + sharp $`\log^* n`$ strict-clearance failure tower | **Audited (4D)** · Yukon `c2d8d043` (Lean #18 in progress!) |
| Hybrid sets $`G \cup R`$ ($`G \subset g[m]`$, arbitrary $`R`$, incl. $`g=1`$) | Conditional positive measure bound + `<3N` top-layer mediant law + folded-residue first-lobe sign classification | **Lean-4.37-verified** · `formalize-mediant-hybrid` (`7232667e`) |
| Finite witness-density & Band/Four-Set/One-Third engine | $`s^2/24 \le p_N(V) \le 4\sqrt{s}`$ + Universal Band, Four-Set, Extended Mediant, Parity, `<3N` Translation, One-Third Law, Residue Walls, $`\alpha=1/2`$ coprime-pair budget | **Lean-4.37-verified** · `formalize-band-laws` (`2c5fbd61`) |
| Small-doubling stability ($`\lvert V-V\rvert \le KN`$, unrestricted height) | **Reduces to linear-height stability $`V \subset [CN]`$** for every fixed $`C`$ (no high-rank GAP obstruction); unrestricted stability proved for $`\lvert V-V\rvert \le 3N-4`$ and maximal energy | **Audited (4D)** · Wave 3B (`2ddfb030`) |
| Linear-height stability $`V \subset [CN]`$ | Soft stability through $`2.001N`$ (`bounded-height/height-mill`) & soft separation at $`7N/3`$ (`height-gap` Thm 2, main repo). Below $`3N`$: **Case 2 CLOSED** (conductor 360 + 4-sheet Fourier + residue descent), **Unit-Coset-Free Rigidity** proved through $`C<4`$, **Nonlinear Hunter–Worsley** survives all 8 trees, $`\int f \ge 1 + \kappa/36 - \Delta`$, **ONLY Case 1 remains open below $`3N`$!** | **Double-Audited (7A-1 + 7C)** · `a89d00f2` + `7171feed` |
| Poisson pair correlations | **$`\nu > 1.52016235`$** · cyclic perfect difference step $`>1.520148k`$ ($`k \ge 10^5`$) | **Lean-4.37-verified** · `formalize-poisson-gaps` (`2784738f`) |
| Formalization tally | **17 completed Lean 4.37.0 packages** (7 staged, 10 on branches; #18 `replacement-rigidity` in progress) | [Lean & Palomar ledger](#lean-and-palomar) |

## Main repository frontiers (live `manthedan/lonely-runner` `main`)
- **Single-grid almost-covering:** Cleared ordinary $`1/p`$ prime-divisibility (`prime-telescope`), pushed single-grid height exponent up to **every fixed exponent $`< 11/8 = 1.375`$** (`parallel-classes`), extended small-doubling phase test to $`< 1/3`$ (`phase-dilates`), excluded 3-speed relations at critical lengths (`reciprocal-factors`, `tree-charts`), and active work removing 2-factor requirement via Poisson–Dirichlet $`PD_2`$.
- **Linear height (`main` preprints):** `bounded-height/height-mill` states soft stability through $`2.001N`$ ($`o(N)`$ outliers $`\implies o(N)`$ edit distance to $`[N-1]`$ or $`2[N-1]`$); `height-gap` Theorem 2 states soft separation at $`7N/3`$ (not yet re-audited by Lever 1).
- **Weighted integer relations (`critical-triples` → `dense-completion` / `branch-parity` / `prime-product`):** All fixed $`\mu > 1 + \alpha`$ for $`0 < \alpha \le 1/3`$; equality line $`\mu = 1 + \alpha`$ remains outside local estimates.

## Decisive open walls (active targets)
1. **Close Case 1 below $`(3-\kappa)N`$ (SOLE remaining wall below $`3N`$!):**
   - Double-audited Wave 7A-1 + 7C closed **Case 2 below $`3`$** (conductor 360, four-sheet Fourier, residue descent on all 96 units mod 360) and proved **Two-Sided Unit-Coset Rigidity through $`C < 4`$** (and $`q \mid 6Q`$).
   - **Case 1** (= Fable 6C's **Case B**): asymptotic saturation $`f = 1`$ a.e. on $`(2-\varepsilon_0, 2) \times \Omega_{\delta_0}`$ for arbitrarily small unknown $`\varepsilon_0, \delta_0 > 0`$.
   - **Wave 7C `f_KILL` separation theorem (`Theorem C2(a)`):** For every $`C \in (8/3, 3)`$, an explicit $`\{0,1\}`$ function of mass $`11/12 + (3-C)/4 < 1`$ satisfies Band 0, Band 1 high $`(C/2, 2)`$, and all 8 Hunter–Worsley trees on $`(C, 3]`$ — proving **Band 1 low ($`(1, C/2]`$) and/or Band 2 blocked ($`(2, C]`$) are strictly necessary**!
   - **Conjecture 7D (`g = 1 - f` reformulation):** Weighted primitive-sum-free law / $`\text{MAXSAT} = 1/2`$ ($`\min \text{mass} = 1 + (\varepsilon_0/2)\mu(\Omega)`$).
   - **Bonus target:** $`3 < C < 4`$ Case 2 residue descent at conductor $`166{,}320`$ (verified by 7C; descent open).
2. **Improve on `3/(4n)` on low-$`B_T`$ / pairwise-coprime sets (toward `4/5` or `1 - ε`) AND break `gain71` (`0.5355/n`) for ALL finite $`V`$:**
   - Wave 6E kernel-verified $`c < 3/4`$ for low-$`B_T`$ / pairwise-coprime / all-prime ($`n \ge 2`$). Endpoint $`3/4`$ remains open; raw Bonferroni-3 diverges on primes & prime APs (6A).
   - For all $`V`$, `gain71` ($`0.5355/n`$) remains unbroken (dense small-reduced-ratio composite pairs with positive slack beyond $`\mu = 1.071`$; capped score $`1.023458`$ on composite example).
3. **General linear height `[CN]` (unlocks ALL small-doubling stability $`\lvert V-V\rvert \le KN`$ at unrestricted height via audited Wave 3B + 5A!).**

## Counterexamples and dead ends (DO NOT REPEAT!)

| Claim to avoid | Witness or audited falsification |
| --- | --- |
| Positive measure for two grids at every size | $`2[2]\cup 3[2]`$ has zero measure at $`1/4`$ (**1B**) |
| Equality-line ($`\mu=1+\alpha`$) exclusion from local data / signed first-lobe triple cancellation / Dedekind bias | Shifted-interval & sparse half-circle witnesses (**ATG B–C, 1C**); all relations $`< N/3`$ have positive first lobe & 3rd cumulant is blind to covering (**4B**, audited PASS 5A) |
| Remove raw height & pair-gcd controls simultaneously | Exponential-height primitive coprime triples carry $`N^{2-o(1)}`$ weight (**ATG A–B**) |
| 3-way $`\mathrm{GL}^3`$ tensor orbits or EMW frequency intervals unlock LRC | Cover & noncover share rational $`\mathrm{GL}^3`$ orbit; EMW uses valued-ring power scales, not Fourier dilation (**ATG B–C**) |
| Uniform fixed-$`r`$ minimum order for replaced $`[n-1]`$ | Primorial $`n`$ disproves uniform singleton minimum (**4D FAIL**) |
| Farey outer-wing inference | Explicit counterexample at $`N=101, M=91, q=96, r=1632`$ (**4D FAIL**) |
| Pure $`F_1 = \mathrm{Unif}[1,2]`$ isolating composite-gcd region $`V_1`$ | Sharp kernel maximum is $`9/8 = 1.125`$ (**5A kills 4A Prop C**) |
| Unqualified singleton theorem in `coprime-clearance` | Singletons have $`\max \lVert vt\rVert = 1/2 < 3/4`$; theorems properly require $`n \ge 2`$ (**5F/6E**) |
| Band-1-only proof on $`[1, 3N]`$ | $`V_6'' \subset [1, 3N]`$ has $`K_{[2,2N]}(V_6'') = 0`$ identically; odd numbers $`< 2N`$ also evade (**5C**, audited 6A) |
| Band 0 + Band 1 high $`(C/2, 2)`$ + Band 2 free $`(C, 3]`$ HW alone for Case 1 | `f_KILL` ($`\{0,1\}`$, mass $`11/12+(3-C)/4 < 1`$ for $`C \in (8/3,3)`$) passes all three (**7C Thm C2(a)**); MUST include Band 1 low and/or Band 2 blocked! |
| Proportional partial-bin substitutions in measurable LP certificates | Wave 7A-1 built a bounded measurable counterexample of mass **$`239/240`$** satisfying all 7,920 interval cells in Wave 6B Thm 3 (**7A-1 FAIL**); use ONLY exact aligned bin integrals or pointwise/analytic bounds! |
| Raw Bonferroni-3 on pairwise-coprime / prime sets | $`f_3 \to +\infty`$ on first $`n`$ primes & actual prime APs (**5D + 6A replacement proof**) |
| Further optimization of 2C fixed-mesh Poisson marking | Mesh optimum lies in $`(1.52016235, 1.52016245)`$; broader marking family ceiling $`1.52210`$ (**2C**) |

## Yukon scratch reports & Mac memos (strictly read-only references)

### Waves 1–3 (Dec 18–20)
- **ATG Trio:** `c347956a` (A), `d75c56c3` (B), `cc813ea0` (C) — arithmetic black boxes, counterexamples, EMW/tensor audit.
- **Wave 1:** `7189915c` (1A: 2-grid Farey floors `5.7491%`/`1.6788%`, cap-constrained $`N=12`$/$`N=20`$ champions), `6d81e508` (1B, **Audited 2A & Lean-verified**: exact 2-grid LRC + Ratner), `a4719b5a` (1C: 787 `openai/math` sweep + Duffin–Schaeffer).
- **Wave 2:** `df157e7d` (2A, **Audited 3B**: $`r`$ unshifted grids, shifted-pair stability, `<2N` dense stability), `e8806aee` (2B, **Audited 3A**: $`k=9`$ prime ceiling `137`), `31b38e41` (2C, **Audited & Lean-verified**: $`\nu > 1.52016235`$ + valuation-jump DS).
- **Wave 3:** `46953963` (3A: $`k=10`$ ceiling `157`), `2ddfb030` (3B, **Audited 4D PASS**: all small-doubling stability $`\implies [CN]`$ linear height; $`\lvert V-V\rvert\le 3N-4`$ & maximal-energy stability).

### Waves 4–7 (Dec 20–21 · 3-Model Striker + Ruthless Auditor Pipeline)
- **Helium Wall-C (`c2d8d043`, Audited 4D):** Explicit arbitrary-height replacement exact LRC ($`r \le 10^{-6}n`$, $`n\ge 10^{2650}`$, uniform in $`g`$) + elementary variant + sharp $`\log^* n`$ strict-clearance failure tower.
- **Wave 4D Astra Audit (`6e26b003`):** Certified Wall-C & 3B; caught 4 bugs; **upgraded Helium's $`N/18`$ theorem 4.5× to $`N/4`$ ($`1\notin V`$) & $`N\varphi(d)/(20d)`$** (now Lean-verified!).
- **Wave 4A Helium (`a9d843f8`, Audited 5A):** Pure-analytic $`1/\sqrt{2}`$ clearance on low-$`B_T`$/coprime/prime sets + finite spectral bounds.
- **Wave 4B Fable (`fable_wave4_strike.md`, Audited 5A — 23/23 ZERO FAILs!):** Hybrid `G ∪ R` lower bound, Thm A (works at $`g=1`$), `<3N` mediant law + equality (Thm B), first-lobe sign law (Thm C), `N=32` outlier (`2879/12019968`) — **all Lean-verified in Wave 6D!**
- **Wave 4C Helium (`52f35ad5`, Audited 5A):** Ratner-free Rank-$`d`$ GAP stability (A2 strengthened by 5A dropping $`(\log N)^2`$; A3 repaired under `NR1+NR2`; C1 prime-band forcing PASS Lean 5/5).
- **Wave 5A Astra Audit (`de88b45d` — 54 entries: 33 PASS, 15 MINOR-FIX, 6 FAIL):** Proved **finite witness-density equivalence `s^2/24 <= p_N(V) <= 4 sqrt(s)`** (now Lean-verified!), folded-residue sign classification (now Lean-verified!), killed 4A Prop C (`9/8`).
- **Wave 5B Fable (`fable_wave5_strike.md`, Audited 6A — 17/18 PASS/MINOR-FIX):** Universal Band Law, Four-Set Law, Extended Mediant Law, Robust Transfer, Parity & `<3N` Translation Laws, One-Third Law (`|V\cap(N,H]| \ge (N-2)/3`), **§8.1 Lemma G reduction PASS** — **all finite laws Lean-verified in Wave 6F!**
- **Wave 5C Helium (`0ab2d526`, Audited 6A):** Free `((2-\varepsilon)N, 2N)` window rigidity for all $`C\ge 1`$ (repaired in 6A via factorial moduli), finite residue walls, Band-$`(C+1)`$ witnesses, $`V_6''`$ obstruction, coprime-pair budget (strengthened to $`\alpha=1/2`$ in 6A; Lean-verified in 6F!).
- **Wave 5D Helium (`85b89417`, Audited 6A GO):** Pure-analytic **`(3/4 - \varepsilon)/n`** clearance on low-$`B_T`$/coprime/prime (**Lean-verified in Wave 6E!**), `(3/4)m/n` scale-gap amplification, `__int128` knapsack bounds (`0.5500/n` $`n\ge 550`$, tightened in 6A), Bonferroni-3 divergence on primes (prime-AP proof completed in 6A).
- **Wave 6A Astra Audit (`ce89e193` — 49 entries: 26 PASS, 19 MINOR-FIX, 4 FAIL):** Shorter deterministic `3/4` proof, tightened all 18 knapsack bounds, $`\alpha=1/2`$ coprime-pair budget, factorial-moduli repair for 5C T1, confirmed 5B §8.1 Lemma G reduction.
- **Wave 6B Helium (`adf7d79c`, Audited 7A-1):** Unit-Coset-Free Rigidity below `3N` (Cor 1A $`g\ge 2`$ & Cor 1B truncated 3-grids survive), **Nonlinear Hunter–Worsley Four-Set Law (all 8 trees survive!)**, `Case 1 / Case 2` dichotomy, `{0,1}` MILP atlas (zero non-grid survivors for $`Q\in\{1..9,12\}, C\in[2.5,2.9]`$). *(Thm 3 two-height measurable cert killed by 7A-1's `239/240` counterexample.)*
- **Wave 6C Fable (`fable_wave6_strike.md`, awaiting 8B audit):** Free-strip count formula, **sharp `1/3` doubling-graph forcing** ($`T(n) = \#\{v\le n:\nu_2(v)\text{ odd}\}`$), Band-2 Half Law, Four-Window Budget, Three-Window Top-Strip Conservation Law ($`\le 2/3`$ top-strip density below $`12N/5`$), Three-Prime Rigidity below $`2N`$.
- **Wave 7A-1 Astra Audit (`a89d00f2`, DOUBLE-AUDITED PASS by Wave 7C!):** Killed 6B Thm 3 (`239/240`), proved replacement **$`\int f \ge 1 + \kappa/36 - \Delta`$** + aligned Band 0 width-1 elimination at $`C=5/2`$, proved **Case 2 Closure Below $`3`$** (conductor 360 + 4-sheet Fourier + descent on 96 units), proved **Two-Sided Unit-Coset Rigidity through $`C < 4`$**, and Single-Modulus Criterion.
- **Wave 7C Helium (`7171feed`, awaiting 8A/8B check):** Independently certified all four Wave 7A-1 proofs PASS (zero gaps; sharpened $`q\mid 6Q`$; verified $`3<C<4`$ Case 2 conductor $`166{,}320`$); proved Thm C1 ($`d`$-grid dichotomy), Thm C2(a) (`f_KILL`), Thm C2(b–c), and formulated Conjecture 7D ($`g = 1-f`$ / $`\text{MAXSAT}=1/2`$).

## Active in-progress fronts (2026-12-21)
- **Wave 7B (Helium `xhigh`, Yukon scratch):** Shatter Lean-verified `3/4` on low-$`B_T`$ / pairwise-coprime sets & attack `gain71` (`0.5355/n`) all-$`V`$.
- **Wave 7D (Astra `persistent`, Yukon repo):** 18th Lean 4.37.0 package (`formalize-replacement-rigidity`).
- **Wave 8A (Astra `ultra`, Yukon scratch):** Close Case 1 below $`3N`$ (or breach $`2N`$ unconditionally) via `g = 1 - f`, Band 1 low & Band 2 blocked + test $`3<C<4`$ Case 2 descent at conductor $`166{,}320`$.
- **Wave 8B (Astra `ultra`, Yukon scratch):** Launching — ruthless audit of Wave 6C Fable + Wave 7C Theorems C1–C2(c).
- **Wave 8C (Fable 5.2 `xhigh`, Mac):** Launching — concave truncation / `k_eff` attack on `gain71` (`0.5355/n`) + finite-$`N`$ Band-1-low / Band-2-blocked attack on Case 1 (= Fable Case B).

## Lean and Palomar

**17 completed Lean 4.37.0 packages** · Lean `v4.37.0` · Mathlib `b19a33db3379b26e9dd8e640ee93c4f0548fca0a` · strictly `[propext, Classical.choice, Quot.sound]` · Nanoda + Lake Comparator + Palomar v0.4 verified.
[Formal repo v1.0.0](https://github.com/manthedan/lonely-runner-formal/releases/tag/v1.0.0) · [Version DOI 10.5281/zenodo.25406094](https://doi.org/10.5281/zenodo.25406094) · [Concept DOI 10.5281/zenodo.25406093](https://doi.org/10.5281/zenodo.25406093).

### Seven staged packages (`manthedan/lonely-runner-formal` `main` @ `d4190ee5`)
1. `rank-three` — **Palomar REGISTERED:** `PALOMAR-2026-12-19-000264` (v1)
2. `gain55` — Palomar `review-ready`, **0 blocking / 0 warnings** (awaiting register confirmation)
3. `uniform-count` — 40/40 unconditional (263 files, 29,639 LOC), Palomar `review-ready` (0 blocking / 2 minor README warnings)
4–7. `even-cubes`, `interval-cubes`, `odd-cubes`, `coprime-thirds` — fixed, 0 preflight warnings on `d4190ee5` (awaiting resubmission confirmation)

### Ten completed feature-branch packages on `manthedan/lonely-runner` (ready to stage)
| # | Branch | Commit | Scope (all 100% unconditional unless noted) |
| --- | --- | --- | --- |
| 8 | `formalize-odd-normal-coverings` | `c5852e25` | 5 uncond $`7/15`$ + `alternating_liminf` (`PrimitiveTypes`) |
| 9 | `formalize-two-groups` | `3dd69309` | 13/13 · Long–Wagner 1.7, nonabelian 2-groups, $`C_{16}`$ |
| 10 | `formalize-group-cubes` | `ecfae888` | 14/14 · finite abelian rigidity at $`5/8, 2/3, 3/4`$ |
| 11 | `formalize-bounded-height-replacement` | `08a51814` | 5/5 · bounded-height exact replacement & matching |
| 12 | `formalize-poisson-gaps` | `2784738f` | 14/14 · **$`\nu > 1.52016235`$** & cyclic step $`>1.520148k`$ (44,452 Nanoda) |
| 13 | `formalize-two-grids` | `2bf20272` | 7/7 · **exact LRC for every 2-grid union** + slack measure (35,977 Nanoda) |
| 14 | `formalize-missing-replacements` | `6731bc26` | 12/12 · **strict exact LRC for $`m \le N/4`$ ($`1\notin V`$) & $`m \le N\varphi(d)/(20d)`$** (34,721 Nanoda) |
| 15 | `formalize-mediant-hybrid` | `7232667e` | 27/27 · **Fable 4B `<3N` mediant, folded sign, hybrid `G ∪ R`** (45,327 Nanoda) |
| 16 | `formalize-coprime-clearance` | `5409b1ce` | 17/17 · **every fixed $`c < 3/4`$ ($`0.70/n, 0.74/n, 0.749/n`$)** for low-$`B_T`$/coprime/prime (44,999 Nanoda) |
| 17 | `formalize-band-laws` | `2c5fbd61` | 34/34 · **$`s^2/24 \le p_N \le 4\sqrt{s}`$ + Band/Four-Set/Parity/Translation/One-Third laws + Residue Walls + $`\alpha=1/2`$ budget** (44,743 Nanoda) |
