# State of the Lonely Runner project

*Draft, 22 December 2026. Audited against `manthedan/lonely-runner` @ `40c60fd2` and `manthedan/lonely-runner-formal` @ `d4190ee`; updated through Wave 64 (base `3fd664f30d04ef48908888a880c6805dbee77a37`). The graph contains 1069 claim cards in `native/claims.jsonl` and 691 objects/counterexamples in `native/objects.yaml`. With Wave 64, `native/replays/` has 178 folders. Section 9 says what was and was not checked.*

**Bottom line.** The Lonely Runner Conjecture is open and nothing here proves it. The project has one machine-checked theorem valid for every speed set (clearance $`>0.5275/k`$), an unconditional single-exponential asymptotic theorem for pairwise coprime speeds ($`k_0=\lceil e^{10^{10007}}\rceil`$, Wave 39A/41A), a complete unconditional $`(k,M)`$ random Lonely Runner phase diagram sharpened to the exact polynomial transition $`\max\{\frac{4}{3},\frac{\alpha+1}{2}\}\frac{\log k}{k}`$ at $`\alpha=5/3`$ and $`O_{\Pr}(1/k)`$ critical window (Waves 46C/46D), advances on four Perarnau–Serra (`arXiv:2409.20160v3` §11) open problems (4, 7, 8, and 10), deterministic short-relation strict LRC theorems, macroscopic Wall 2 ($`C=9/4`$) odd mod-4 strip closures plus the enriched $`223/224`$ binary survivor and $`33/224`$ $`L^1`$ repair bound, an unconditional Wall 3 burst-penalty bridge, and Wall 4 defect-1/2 residue survival and signed ternary Fourier theorems. No result has been reviewed by a human mathematician. AI systems produced the arguments, the audits and this summary.

## 1. Notation and normalization

Throughout, $`V`$ is a finite set of $`k`$ **distinct positive integers** (the speeds of the *moving* runners). The stationary observer is **not** counted, so there are $`k+1`$ runners in total. $`\|x\|`$ is the distance from $`x`$ to the nearest integer and $`t`$ is uniform on $`\mathbb R/\mathbb Z`$.

```math
L(V)=\max_{t}\min_{v\in V}\|vt\|,\qquad p_N(V)=\operatorname{meas}\{t:\ \min_{v\in V}\|vt\|>1/N\}.
```

- **Conjecture (LRC):** $`L(V)\ge 1/(k+1)`$. Equality holds for $`V=\{1,\dots,k\}`$.
- **Trivial bound:** $`L(V)\ge 1/(2k)`$ (each speed is within $`\delta`$ of an integer for a $`2\delta`$ fraction of the time).
- Some cards write $`n`$ or $`N`$ for the number of speeds. This document always uses $`k=|V|`$ unless stated.

This is the same normalization as Tao (2018) and Hu–Jing (2026): their $`n`$ is our $`k`$.

## 2. Verification tiers

| Tier | What it means here | Cards |
|---|---|---:|
| `LEAN_VERIFIED` | A Lean 4 proof exists with no `sorry` and only the three standard axioms. Evidence strength differs by claim, see Section 8. | 10 |
| `DOUBLE_AUDITED` | Two separate AI model passes read the proof and accepted it. **Not** human review. | 319 |
| `AUDITED` | One AI cross-audit pass by a different model. | 551 |
| `LITERATURE` | A published, peer-reviewed theorem from outside the project, cited by journal reference. The repository did not check its proof. It counts as a verified input. Internal drafts and preprints do not qualify. | 2 |
| `PROVED_UNAUDITED` | A written proof exists, no cross-audit yet. | 15 |
| `DRAFT_MAIN_REPO` | An older prose draft in the repository, never audited in this system. | 20 |
| `DRAFT_REPLAYED` | Draft whose finite computations were rerun, argument not audited. | 1 |

The other cards comprise 61 open questions and 90 falsified claims. The two `LITERATURE` inputs are `INPUT_SZEMEREDI` and `INPUT_FIVE_SPEEDS`.

Two cautions apply to every non-Lean tier.

1. **A card's tier is local.** It does not account for what the proof uses. Following `depends_on` transitively, **17 of 319** `DOUBLE_AUDITED` cards and **31 of 551** `AUDITED` cards rest on at least one `PROVED_UNAUDITED` or `DRAFT_*` ancestor. Overall: `unconditional=834`, `conditional=84`, `conditional_audited=48`, `invalid=0`. Before Wave 51 these counts were `702`, `97`, `54` and `0`, with 19 and 35 conditional cards in the two tiers. The earlier unconditional count was too high because `THM_POLYNOMIAL_HEIGHT_MAJORITY` listed no dependencies, although its audit named several draft inputs. Restoring them moved 21 cards from `unconditional` to `conditional`. Wave 55G clears the four draft inputs on that route.
2. **Calibration is limited.** The Wave 52 Two-Sided Blind Calibration Benchmark (§9) reports 6/6 planted errors detected and 0/6 false alarms. The missed-error rate on new proofs remains unknown.

A card with an empty `depends_on` list counts as unconditional in the graph only because nothing is listed. That is weaker than a checked dependency list. Since Wave 51 validation fails when a card's `source` says the proof uses another card that `depends_on` omits. It cannot find a dependency that the text never mentions.

## 3. Headline results at a glance

| # | Result (informal) | Tier | Transitive dependency check | Literature baseline | Main caveat |
|---|---|---|---|---|---|
| A | All $`V`$, $`k\ge2`$: $`L(V)>0.5275/k`$, on a set of $`t`$ of measure $`>10^{-14}`$ | `LEAN_VERIFIED` | No dependencies. Proof self-contained in Lean + Mathlib | Hu–Jing 2026: $`L(V)>(1+c)/(2k)`$, all $`k\ge2`$, $`c`$ not evaluated | Not the first constant-factor gain. An explicit constant for a known type of theorem |
| A′ | All $`V`$, $`k\ge k_0`$: $`L(V)>0.5355/k`$ (and $`0.53565/k`$) | `DRAFT_REPLAYED` (`AUDITED` add-on) | The `AUDITED` card depends on the unaudited draft | Same | $`k_0`$ and the measure are not evaluated. Not formalized |
| B | Pairwise coprime $`V`$, $`k\ge k_0`$: $`L(V)>1/k`$, stronger than LRC; cutoff collapsed to single-exponential $`\lceil e^{10^{10007}}\rceil`$ (`THM_W39A_EFFECTIVE_COPRIME`) | `DOUBLE_AUDITED` / `AUDITED` | **All ancestors audited (`unconditional`)** after Waves 36A & 39A/41A | None found for this class | Cutoff still far beyond computation. Small $`k`$ untouched. No human review |
| B′ | Pairwise coprime $`V`$, $`k\ge k_0(c)`$: $`L(V)>c/k`$ for each $`c<3/4`$ | `LEAN_VERIFIED` | No dependencies | None found | $`k_0(c)`$ is not explicit. Below LRC |
| C | Near-extremal sets of height $`\le Ck`$: Case 2 closed for all $`C`$; at $`C=9/4`$, odd mod-4 strips closed through $`1/3`$ (`THM_W36B_MARGINAL_SATURATION`, `THM_W38D_ODD_EVEN_PRICE`, `THM_W38D_P2_NONCOPRIME`, `THM_W38D_P2_STRIP`) | `DOUBLE_AUDITED` / `AUDITED` | All ancestors audited (`unconditional`) | Fei Peng (`arXiv:2612.20846v1`, Dec 2026) solved qualitative $`(2+\varepsilon)n`$ ($`\varepsilon\le1/20`$) | Macroscopic $`C=9/4`$ general Case 1 remains open |
| D | Structure theorems, burst-penalty LRC bridges (`THM_W37A_BURST_BRIDGE`, `THM_W37A_CLOCK_BURST`), and dilation bound $`m>1.6049`$ (`THM_W41D_DIL_BOUND`) for unbounded height | `DOUBLE_AUDITED` / `AUDITED` | **`THM_W37A_BURST_BRIDGE`, `THM_W37A_CLOCK_BURST`, `THM_W35A_ADELIC_LATTICE`, `THM_W41D_DIL_BOUND`, `THM_W41D_EXCESS`, `THM_W41D_VOID` are `unconditional`** after Waves 40B/40D/41D/42C; `THM_TIGHT_DILATIONS` and `THM_RATIONAL_DILATIONS` remain `conditional` on `INPUT_TWELVE_SPEEDS` | None known | `THM_W37A_BURST_BRIDGE` requires $`\limsup Q_N\le1/8`$ (or $`<1/3`$ under all-translate sparsity) |
| E | One multiplicative gap of size $`k^{o(1)}`$ near the middle of the sorted speeds implies strict LRC | `AUDITED` | All ancestors audited or Lean | Lacunary results need every consecutive ratio large | Constant about $`4\times10^{18}`$. Asymptotic in $`k`$ |
| F | Barriers & Wall 4 defect-1/2 fold, residue survival, signed ternary Fourier (`THM_W39B_ONE_DEFECT_FOLD`, `THM_W39B_COLLISION_COUNT_MIN`, `BARRIER_W39B_ZERO_SCALE_TWO_DEFECT`, `THM_W44D_RESIDUE`, `THM_W44D_CONTACT`, `THM_W44D_BOX`, `THM_W44D_LEDGER`, `THM_W44D_SIGNED` from Yi–Gill–Kim–Bu (arXiv:2610.40694v3, Theorem 1.18 and Remark 17.2)) | `AUDITED` | All ancestors audited (`unconditional`) | Shifted LRC refuted for $`k\ge5`$ (arXiv:2603.24784) | `FALSE_W39B_TWO_DEFECT_FOLD` falsified; `OPEN_W39B_DEFECT_NUMBER` open |
| G | Full $`(k,M)`$ random Lonely Runner phase diagram (`THM_W41B_LINEAR`, `THM_W42D_PHASE`, `THM_W42D_INTERVAL`, `THM_W42D_SHIFT`, `THM_W41B_HEIGHT`, `THM_W46C_RATIONAL`, `THM_W46C_UPPER`, `THM_W46C_REGULAR`, `THM_W46C_WINDOW`) | `AUDITED` | All ancestors audited (`unconditional`) | Sharpens Alon 2013 $`\log_3 M`$ constant for $`1/3`$ | Exact $`\max\{\frac{4}{3},\frac{\alpha+1}{2}\}\frac{\log k}{k}`$ transition at $`\alpha=5/3`$, $`O_{\Pr}(1/k)`$ window; worst-case LRC open |
| H | Perarnau–Serra Open Problems 4, 7, 8 & 10 (Waves 42B/43A, 43C/44A, 43D/44B, 44C/45A, 45D/46B) & deterministic short-relation LRC (`THM_W37A_SHORT_TRIPLES`, `THM_W41B_TRIPLES`, `THM_W41B_SIEVE`) | `AUDITED` | All ancestors audited (`unconditional`) | Contrasts with Beck–Everett (`2609.06259v3`) and Yi–Gill–Kim–Bu (`2610.40694v3`) | `OPEN_W42B_SIDON`, `OPEN_W43D_SIDON`, `OPEN_W45D_PRIMITIVE` open; `F_W45D_MONO`, `F_W45D_ASYM` falsified |

## 4. Result A: a universal bound with an explicit constant

**Theorem A (`THM_GAIN55`).** For every finite set $`V`$ of $`k\ge2`$ distinct positive integers,

```math
\operatorname{meas}\Bigl\{t\in[0,1]:\ \|vt\|>\frac{211}{400\,k}\ \text{for all }v\in V\Bigr\}>10^{-14}.
```

In particular $`L(V)>0.5275/k`$, which is $`1.055`$ times the trivial bound.

The external Lean statement, from `lonely-runner-formal/gain55/Challenge.lean`, is exactly this:

```lean
theorem LonelyRunner.gain55 {V : Finset ℕ} (h2 : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v) :
    1 / 100000000000000 <
      volume.real {t ∈ Set.Icc (0 : ℝ) 1 | ∀ v ∈ V,
        211 / (400 * V.card) < |(v : ℝ) * t - (round ((v : ℝ) * t) : ℝ)|}
```

Reading of the hypotheses: `Finset ℕ` gives distinctness, `hp` gives positivity, `V.card` is $`k`$ (moving runners only), and there is no upper bound on $`k`$ or on the speeds. $`|x-\operatorname{round}(x)|=\|x\|`$. Both inequalities are strict.

**What was checked in the external package.**
- No `sorry`, `admit`, `axiom` declaration, `native_decide` or `unsafe` appears in the 174 Lean files (43,452 lines) of `gain55/`, apart from the intended placeholder in `Challenge.lean`.
- `Solution.lean` proves the identical statement. `CheckSignatures.lean` compares the elaborated types and `CheckAxioms.lean` pins the axioms to `propext`, `Classical.choice`, `Quot.sound`.
- An externally pinned CI pipeline (Palomar preflight: build, comparator, axiom audit, about 31 minutes) passed on commits `58e5171d` and `a4c2a96d`. The Lean sources have not changed since `58e5171d`. An earlier Lean 4.34 version passed the main repository's own workflow on `4de72981`.
- Not done: I did not rebuild it locally (no Lean toolchain on the audit machine). Palomar has since registered gain55. Independent human review remains pending.

**Literature position, stated carefully.**

| Source | Bound on $`L(V)`$, $`k=\vert V\vert`$ | Range |
|---|---|---|
| Union bound | $`1/(2k)`$ | all $`k`$ |
| Perarnau–Serra (arXiv:1407.3381) | $`1/(2k-2+o(1))`$ | large $`k`$ |
| Tao 2018 | $`\dfrac1{2k}+\dfrac{c\log k}{k^2(\log\log k)^2}`$ | large $`k`$ |
| Bedert (arXiv:2511.16636) | $`\dfrac1{2k}+k^{-5/3-o(1)}`$ | large $`k`$ |
| **Hu–Jing (arXiv:2610.23790, Oct 2026)** | $`\dfrac{1+c}{2k}`$, absolute $`c>0`$ | **all $`k\ge2`$** |
| Uyar 2026 (Lean) | explicit gap $`c=1/(2^{117}-1)`$ (`doi:10.5281/zenodo.24852175`) | all $`k\ge2`$ |
| This project, v0.1.1 (Lean) | $`0.51/k`$ | all $`k\ge2`$ |
| **Theorem A (Lean)** | $`0.5275/k`$ ($`c=11/200=0.055`$, ~34 orders of magnitude above Uyar) | all $`k\ge2`$ |

- Theorem A **does** beat Tao's bound by a constant factor. **It is not the first result to do so.** Hu and Jing proved a constant relative gain for all $`k\ge2`$ two months earlier. Their constant is explicit in principle and is not computed in the paper.
- The honest claim is: *the largest explicit constant we know of, and machine-checked.* The preprint itself says "We make no claim of priority." Uyar's Lean modules are reused under their MIT license, and the method builds on Hu–Jing.
- Other AI-assisted efforts are active (for example Ren's report states that early numerical bounds "have been matched or exceeded in other manuscripts"). A systematic search for a larger published constant was not done.

**Caveats.**
- $`0.5275/k`$ is $`52.75\%`$ of the conjectured $`1/(k+1)`$ asymptotically. The gap to LRC is essentially unchanged.
- For small $`k`$ the theorem is weaker than known results, since LRC itself is proved for small numbers of runners (Allikvere `arXiv:2609.02604v2`: 15 runners; Zhang `arXiv:2608.13599v3`: one/two-entry tight census to $`n=140`$).
- The measure bound $`10^{-14}`$ is tiny and enters later results as a factor $`10^{14}`$ (Result E).

**Result A′ (`THM_GAIN71`, `THM_GAIN713`).** There are $`k_0`$ and $`\delta_0>0`$ with $`\Pr_t(\|vt\|>1.071/(2k)\ \forall v\in V)\ge\delta_0`$ for all $`k\ge k_0`$, so $`L(V)>0.5355/k`$. A refinement claims $`0.53565/k`$. Neither $`k_0`$ nor $`\delta_0`$ is evaluated. The argument uses a height reduction from another unaudited draft. `THM_GAIN71` is `DRAFT_REPLAYED`. The card `THM_GAIN713` is marked `AUDITED` but says "assuming gain71 height reduction" and depends on that draft. Treat both as **unverified**.

## 5. Result B: pairwise coprime speeds (Wall 1)

**Theorem B (`THM_EFFECTIVE_COPRIME`).** Put $`J=10^{100000}`$, $`A_j=(10^6J)^{j+1}`$ and $`k_0=2^{A_{J+1}^{12}}`$. For every $`k\ge k_0`$ and every set $`V`$ of $`k`$ distinct pairwise coprime positive integers,

```math
\Pr_t\Bigl(\min_{v\in V}\|vt\|>\tfrac1k+e^{-k/100}\Bigr)\ge e^{-200k}.
```

Hence $`L(V)>1/k>1/(k+1)`$: LRC holds with room to spare for this class once $`k\ge k_0`$.

**Corollary (`THM_COPRIME_FINITE_REDUCTION`).** The exact conjecture for *all* pairwise coprime sets reduces to a terminating decision procedure over $`2\le k<k_0`$.

**Transitive dependency check: clean (`unconditional` after Wave 36A).** Both former `DRAFT_MAIN_REPO` dependencies in the 16-step blueprint (`native/blueprints/THM_EFFECTIVE_COPRIME.md`) were independently cross-audited and promoted to `AUDITED` in Wave 36A (`native/replays/wave36a/`):
- `THM_VOLUME_ANCHOR` (lower bound for the measure of a torus avoiding arcs, `torus-lines/volume.md` App. A), used in Step 6 — self-contained proof A.1–A.3 audited; Step 6 interface verified (disjoint maximal closed arcs per primitive covector $`u`$).
- `THM_DISPLACEMENT` (hit counts cannot be concentrated on $`\{1,4\}`$, `polynomial-height/displacement.md`), used in Step 16 — all 7 routines of legacy `check.py` replayed without `assert`s or floats, and the omitted justification $`s+d\le 167/1050<1/2`$ for all $`N\ge20`$ is proved explicitly in `wave36a/blueprint.md` Step 9.

All remaining ancestors are `DOUBLE_AUDITED`, `AUDITED`, or Theorem A (`LEAN_VERIFIED`), so **both `THM_EFFECTIVE_COPRIME` and `THM_COPRIME_FINITE_REDUCTION` are now transitively `unconditional`** in the claim graph. No human mathematician has reviewed the proof or the audit.

**Other caveats.**
- **Wave 39A/41A cutoff collapse (`THM_W39A_EFFECTIVE_COPRIME`, `THM_W39A_COPRIME_FINITE_REDUCTION`, `BARRIER_W39A_SINGLE_EXP_PIGEONHOLE`, all `AUDITED` & `unconditional`).** The full triple-exponential cutoff $`k_0\approx 2^{10^{1.2\times10^{100006}}}`$ above collapses to the single-exponential bound $`\lceil e^{10^{10007}}\rceil`$. Both cutoffs still say nothing about any $`k`$ that will ever be computed.
- The older form with clearance $`(1+\eta)/k`$ on a set of measure at least $`k^{-B}`$ (`THM_COPRIME_SHELLS`, `THM_PRIME_FIBERS`) is now unconditional in the claim graph. Wave 55G audited the remaining local inputs to `THM_POLYNOMIAL_HEIGHT_MAJORITY`, including the scale-mass estimate used in packing. Theorem B has a separate proof.
- The finite reduction has not been run and cannot be. It does not assert the conjecture for small $`k`$.
- The bound $`1/k`$ cannot hold for all $`k`$: $`\{1,3,4,7\}`$ is pairwise coprime with $`L=1/5`$.

**Result B′ (`THM_COPRIME_3Q`, Lean).** For each $`c<3/4`$ there are $`k_0(c)`$ and $`\delta(c)>0`$ such that every pairwise coprime $`V`$ with $`k\ge k_0(c)`$ has $`\operatorname{meas}\{t:\min\|vt\|>c/k\}\ge\delta(c)`$. The Lean statement is existential in $`k_0`$ and $`\delta`$. Explicit measures are given at $`c=0.70,\,0.74,\,0.749`$, still with existential $`k_0`$. This is the solid part of the coprime story, and it is below LRC.

**Literature baseline.** A short search found no published theorem for the pairwise coprime class. This was not a full literature review.

## 6. Result C: stability near the extremal sets (Wall 2)

**Setting.** Fix $`C\ge1`$. Let $`V_N\subset[1,CN]`$ with $`|V_N|\le N+o(N)`$ and $`p_N(V_N)\to0`$ (the sets almost fail to clear $`1/N`$). The model example is $`M\cdot\{1,\dots,N\}`$ for an integer $`M\le C`$.

**Stability conjecture.** $`\min_{1\le M\le C}|V_N\,\triangle\,M\{1,\dots,N\}|=o(N)`$.

Pass to a limit density $`f(x,r)`$ on $`[0,C]\times\widehat{\mathbb Z}`$ recording the proportion of speeds at height $`x=v/N`$ and residue $`r`$. Write $`F(x,r)=f(x,r)+f(-x,-r)`$. **Case 2** means that for some unit $`s\in\widehat{\mathbb Z}^\times`$ the translates tile exactly, $`\sum_{j\in\mathbb Z}F(x+2j,r+js)=1`$ almost everywhere. **Case 1** means no such $`s`$ exists.

| Statement | Tier | Scope |
|---|---|---|
| Case 2 implies stability (`THM_CASE2_ALL_HEIGHT`) | `DOUBLE_AUDITED` | every fixed $`C\ge1`$ |
| Case 1 cannot occur for $`C\le2`$ (`THM_TWO_SIDED_NEAR_UNIT_SAT`) | `DOUBLE_AUDITED` | so stability holds for $`C\le2`$ |
| Case 1 excluded without a conductor hypothesis (`THM_W58A_CONTACT`) | `AUDITED` | $`2<C≤2+81224483961/25088742400000`$ |
| Case 1 excluded when $`r>1/2`$ (`THM_W30B_R_GT_HALF_CLOSURE`) | `AUDITED` | $`2<C\le 9/4`$, hypothesis $`(\mathrm D_S)`$ |
| Case 1 excluded for small height (`THM_W33B_SMALL_C_CLOSURE`) | `AUDITED` | $`2<C\le C(r)`$, hypothesis $`(\mathrm D_S)`$ |

Here $`S`$ is a set of odd primes, $`r=\prod_{p\in S}(1-1/p)`$, and

```math
C(r)=2+\frac{125\,r^4}{2048+2625\,r^4}\ \le\ 2+\tfrac{125}{4673}<2.027.
```

Hypothesis $`(\mathrm D_S)`$ is a detection condition on the limit profile near height 2. It holds automatically when the profile there depends on the residue only through its components at $`2`$ and at the primes of $`S`$ (a *finite conductor*). The cards are the authoritative statement of $`(\mathrm D_S)`$.

**Honest reading.**
- The finite-conductor window shrinks to 2 as $`r`$ tends to zero. Wave 58A gives a separate uniform interval above 2 for all profiles.
- Beyond that interval the unrestricted case ($`r=0`$, profiles depending on infinitely many primes) is **open** (`OPEN_CASE1_ALL_CN`, `OPEN_W34B_HIGH_CELLS`). Wave 34B (`3/3` proved cards: `BARRIER_W34B_PARITY`, `THM_W34B_BINARY_LIFTS`, `THM_W34B_MOD6_PRESSURE`) is now **`AUDITED`** (Wave 37C, `native/replays/wave37c/`, all `unconditional`); it exhibits a candidate profile, density $`1/4`$ on odd and $`3/4`$ on even residues over $`(0,2)`$, that passes the inequalities tested in Wave 34B. It is not known to come from actual speed sets.
- Transitive check: all 27–30 ancestors are `AUDITED` or `DOUBLE_AUDITED`. Wave 9B (`805a1382`, backing `THM_CASE2_ALL_HEIGHT` and `THM_TWO_SIDED_NEAR_UNIT_SAT`) has been recovered into `native/replays/wave9b/` with SHA256 `manifest.json` and passing `reproduce.sh` (alongside `wave8a/` and `wave9d/`).
- A separate `AUDITED` reduction (`THM_SMALL_DOUBLING_REDUCTION`) says stability for all bounded heights is equivalent to stability for sets with $`|V-V|\le K|V|`$ of any height. It adds value only once Case 1 is closed.

**Literature baseline and Wave 36B/38D/45C/46A ($`C=9/4`$) advances.** Fei Peng (`arXiv:2612.20846v1`, Dec 13, 2026) solved qualitative stability up to $`(2+\varepsilon)n`$ (tiny $`\varepsilon\le1/20`$). Independently cross-audited Waves 36B/38D/40C/41C (`THM_W36B_MARGINAL_SATURATION`, `THM_W36B_STRIP_KILL`, `BARRIER_W36B_SAT_WINDOW`, `THM_W38D_ODD_EVEN_PRICE`, `THM_W38D_P2_NONCOPRIME`, `THM_W38D_P2_STRIP`, `BARRIER_W38D_P2_INTEGRATED`, all `AUDITED` & `unconditional`) work at macroscopic $`C=9/4`$ and close all constant odd mod-4 strips through $`1/3`$. Waves 45C/46A (`native/replays/wave45c/`, `wave46a/`) add `BARRIER_W45C_PURE` and `THM_W45C_REPAIR` (both `AUDITED`, `unconditional`): the enriched binary survivor `EX_W45C_BITS` (mass $`223/224`$) passes across 6 heights ($`9/4, 11/5, 17/8, 19/9, 21/10, 41/20`$) and all 1,420 O-triangles, forcing at least $`17/224`$ added mass, $`1/14`$ removed mass, and $`L^1\ge 33/224`$ repair distance from its support (though failing 386 further full-line O-frames). `OPEN_W36B_SATURATED_WINDOW` remains open.

## 7. Results D, E, F: unbounded height, one gap, and barriers (Walls 3 and 4)

**D. Structure of near-counterexamples of arbitrary height (`THM_CLOCK_REMOVAL`, `THM_SPARSE_MEDIAN`).** Take at most $`N`$ speeds of any size with $`p_N\to0`$ and no concentration on arithmetic progressions of length $`O(N)`$. These theorems show that a limiting point process built from the "sparse" part of the speeds is invariant under rational rescalings of time, has exactly product pair correlations, and satisfies certain moment inequalities.

- **These are necessary conditions on a hypothetical counterexample. They are not lower bounds on $`L(V)`$.** The card for `THM_CLOCK_REMOVAL` says so itself.
- **Transitive check: clean for `THM_CLOCK_REMOVAL`, `THM_SPARSE_MEDIAN`, `THM_PACKET_PAIRS`, `THM_DIFFUSE_PACKETS`, and `THM_W37A_ENERGY_BURST` (`unconditional`).** All 5 Wall 3 `INPUT_*` bottlenecks (`INPUT_DISTINCT_UI`, `INPUT_MARKED_PAIRS`, `INPUT_SEPARATED_GRIDS`, `INPUT_GRID_MEAN`, `INPUT_CLUSTER_RIGIDITY`), `INPUT_AFFINE_COLORS`, `INPUT_AFFINE_WITNESS`, and the final 5 draft ancestors (`INPUT_AFFINE_AVERAGES`, `THM_COLOR_RECORD_INPUT`, `THM_PRIME_COLOR_INPUT`, `THM_PROGRESSION_PARTS_INPUT`, `THM_SLOPE_MOMENTS_INPUT`) were independently audited in Waves 37B (`native/replays/wave37b/`), 38B (`native/replays/wave38b/`), and 38C (`native/replays/wave38c/`). `THM_POLYNOMIAL_HEIGHT_MAJORITY`, also audited in Wave 38B, is `conditional` and is not an ancestor of these five.
- **First audited arbitrary-height strict LRC burst bridge — now `unconditional` (Waves 37A-P1/38A/40D/41D/42C).** Using the burst penalty $`Q_N=\mathbb E[T(Z)]`$ (`OBJ_W37A_BURST`), `THM_W37A_TWO_TIME` and `THM_W37A_ENERGY_BURST` turn low-energy structure into positive burst lower bounds. After Wave 40D audited `INPUT_VOID_EXCHANGE`, `INPUT_FIBER_TILT`, and `INPUT_RAY_CHANGE` (`3/3 AUDITED`, `unconditional`), **`THM_W37A_BURST_BRIDGE` and `THM_W37A_CLOCK_BURST` are now `unconditional`**: if $`V`$ ($`|V|\le N`$) is $`o(N)`$ sparse on centered grids of length $`CN`$ and $`\limsup Q_N\le1/8`$ (or $`<1/3`$ if sparse on all translates), then $`\liminf p_N(V)>0`$, hence eventually $`L(V)>1/N`$ with no height restriction. Waves 41D/42C (`native/replays/wave41d/`, `wave42c/`) add `THM_W41D_DIL_BOUND` ($`m>1.6049`$), `THM_W41D_EXCESS`, and `THM_W41D_VOID` (all `AUDITED`, `unconditional`). Waves 40B/40D also cleared `INPUT_RAY_MARKS`, `INPUT_GRID_BESSEL`, and `INPUT_NIL_COEFFICIENTS`. Note that in the live DAG, `THM_TIGHT_DILATIONS` remains `conditional` on `INPUT_TWELVE_SPEEDS`, and so does `THM_RATIONAL_DILATIONS` through `THM_PRIME_DILATIONS`. Their other external input `INPUT_SZEMEREDI` is now `LITERATURE`. The connecting question (`OPEN_ADELIC_JOINING`) remains open.
- **Half starts and defect two ([48A](native/replays/wave48a/blueprint.md), [49A audit](native/replays/wave49a/blueprint.md)).** All seven theorem and barrier cards are `AUDITED` and `unconditional`.
  - `THM_W48A_HALF_CONSECUTIVE` proves $`L_{\mathrm{half}}([k])=1/(k+1)`$ for every $`k\ge1`$, settling part (i) of `OPEN_W31A_HALF_RANGE`. Parts (ii) and (iii) remain open. `THM_W48A_HALF_PLUS_ONE` allows one arbitrary real shift for $`k\ge3`$. `THM_W48A_HALF_CLASSES` gives sufficient residue tests beyond consecutive speeds.
  - For $`k\ge5`$, every start on $`[k]`$ with at most two runners displaced after a time change attains clearance $`1/(k+1)`$. The zero start makes this sharp (`THM_W48A_CONSECUTIVE_TWO`).
  - For even $`q=k+1\ge6`$ and complete nonzero residues modulo $`q`$, E1–E4 describe exactly when all grid times $`r/q`$ fail in the two-shift gauge (`THM_W48A_EVEN_RESIDUE_TWO`, `BARRIER_W48A_GRID_TIMES`). Thus all such systems survive for $`k\equiv1,9\pmod{12}`$, $`k\ge9`$. For odd $`k\ge13`$, $`\max V\le3\min V`$ also suffices (`THM_W48A_SPREAD_TWO`). The audit certifies entire real-shift rectangles up to reflection, covering 295,245 for $`k=5`$ with speeds through 53 and 49,152 for $`k=7`$ through 31. Unrestricted exceptional lifts remain open.
- **Sidon and $`B_h`$ sets ([48B](native/replays/wave48b/blueprint.md), [49B audit](native/replays/wave49b/blueprint.md)).** All eight theorem and barrier cards are `AUDITED` and `unconditional`.
  - `THM_W48B_WALK`, `THM_W48B_RELATIONS` and `THM_W48B_AVOID` lower the order threshold from $`k^{1-10^{-90}}`$ to $`h\ge k^{1/b}`$, where $`b=\lfloor\frac{\log\log k}{10000\log\log\log k}\rfloor`$. This covers $`h\ge k^\varepsilon`$ for every fixed $`\varepsilon>0`$ eventually. Uniformly for $`1\le\lambda\le b/10`$, $`p_{2k/\lambda}=(1+o(1))e^{-\lambda}`$ even with arbitrary fixed phases. Hence $`L(V)>b/(20k)`$ eventually without a height bound.
  - For $`V\subseteq[1,M]`$ with maximum nonprincipal cyclic Fourier bias $`\eta`$, `THM_W48B_SUMSET` gives $`L(V)\le8\eta/(1+\eta)+4/M`$, hence $`O(k^{-1/2})`$ for Singer, Bose–Chowla and Ruzsa. At $`M\sim k^2`$, a fraction $`1-o(1)`$ of cyclic Sidon translates have $`L>1/k`$ at a reciprocal time (`THM_W48B_CUTS`). Canonical Bose–Chowla and Ruzsa lifts satisfy LRC at $`1/(k+1)`$ (`THM_W48B_RESIDUES`).
  - `BARRIER_W48B_RECIPROCALS` exhibits lifts missed by every reciprocal test with $`2\le q<k`$. For $`k\ge3`$ and speeds at most $`120000(k+1)^2+600(k+1)`$, `BARRIER_W48B_TRIPLES` gives mean short-relation count $`R_3(400(k+1))\ge2`$, ruling out the $`1/30`$ test.
- **Wave 44-Int-A & Wave 47-Int random, Perarnau–Serra, short-relation, and Wall 4 breakthroughs (all `AUDITED` & `unconditional` except noted `OPEN`/`FALSIFIED`).**
  - *Full $`(k,M)`$ random Lonely Runner phase diagram* (Waves 41B/42A, 42D/43B, 46C/46D): `THM_W41B_LINEAR`, `THM_W42D_PHASE`, `THM_W42D_INTERVAL`, `THM_W42D_SHIFT`, and `THM_W41B_HEIGHT` prove $`L(V)=\Theta(\min\{1,\frac{\log M}{k}\})`$ uniformly for $`M\ge2k`$, exact intermediate $`(1+o_{\Pr}(1))\frac{\log M}{2k}`$, exact exponential phase transition $`L(V)\xrightarrow{\Pr}\frac{1-e^{-c}}{2}`$ (recovering Alon 2013's $`\log_3 M`$ constant for $`1/3`$ sharply), and arbitrary real speeds & fixed shifts with $`\Pr(L>\frac{\log k}{32k})\ge1-\exp(-128\sqrt k/\log^2 k)`$. Waves 46C/46D (`native/replays/wave46c/`, `wave46d/`) sharpen this with `THM_W46C_RATIONAL`, `THM_W46C_UPPER`, `THM_W46C_REGULAR`, and `THM_W46C_WINDOW`: exact polynomial constant $`\max\{\frac{4}{3},\frac{\alpha+1}{2}\}\frac{\log k}{k}`$ with a sharp three-class rational phase transition at $`\alpha=5/3`$, exact linear constant $`\frac{4\log k}{3\lambda\log(\lambda/(\lambda-1))k}`$ for $`M/k\to\lambda>1`$, and exact $`O_{\Pr}(1/k)`$ critical window (no deterministic centering has smaller probabilistic order).
  - *Perarnau–Serra (`arXiv:2409.20160v3` §11) Open Problems 4, 7, 8, and 10:*
    - **Problem 4 (Translation Stability, Waves 45D/46B):** `THM_W45D_DROP` (LRC equivalence & primitive infimum ratio), `THM_W45D_WINDOW` (endpoint/quantile conditions), `THM_W45D_PHASE` (exact eventual deficit $`(q\bmod 2)D/(2q(2x+D))`$), `THM_W45D_ALL` (height-independent $`m^{k-1}/h^2`$ bound), `THM_W45D_SPARSE` (linear $`1.44\times10^{12}k`$ balanced-sparse bound), `F_W45D_MONO` & `F_W45D_ASYM` (`FALSIFIED`: primitive monotonicity and asymptotic $`1/2-D/(4a)+O(a^{-2})`$ refuted), and `OPEN_W45D_PRIMITIVE` (`OPEN`).
    - **Problem 7 (Lacunary LRC, Waves 43C/44A):** `THM_W43C_DELAY` (delay-history survival), `THM_W43C_WINDOWS` (circle/interval window thresholds), `THM_W43C_MIXED` (mixed-growth strict measure bound), and `BARRIER_W43C_PACK` (packing counterexample to the delay certificate and short-triple mean).
    - **Problem 8 (Rifford's Conjecture & Bohr eq. 23, Waves 44C/45A):** `THM_W44C_BOHR` (eq. 23 solved with $`b^k/2`$ / $`b^k/4`$ local density), `THM_W44C_LAPS` (first-arrival $`39083/32088>1`$ lap witness for $`k=5`$, sharp $`k=1,2,3`$, $`77/120`$ for $`k=4`$), `THM_W44C_SAMPLE` (1-lap random bound $`\log(k)/(32k)`$), `THM_W44C_TRIPLE` ($`100\lceil\log_2 k\rceil`$ laps for arbitrary fixed phases), `THM_W44C_ONE` (strict $`>1/(2k)`$ before $`1-1/(2k)`$ laps), and `THM_W44C_PEAK` (perturbation criterion for bounded-lap failure).
    - **Problem 10 (Sidon & $`B_h`$ Sets, Waves 42B/43A & 43D/44B):** `THM_W42B_UNIFORM`, `THM_W42B_DENSE`, `THM_W42B_COVER`, `THM_W42B_PRODUCT`, and `BARRIER_W42B_GRID` refute the strong form ($`L(V)\le\min(1/2,24\eta^{2/3}+18/M)`$) while proving $`B_h`$ ($`h\ge k, k\ge33`$) gives strict LRC $`L(V)\ge\sqrt{\frac{2}{7\pi^2 k}}`$. Waves 43D/44B add `THM_W43D_POWER` (sublinear $`h\ge k^{1-10^{-90}}\implies p_k>1/25`$), `THM_W43D_CUTS` (cyclic Sidon translates), `BARRIER_W43D_PRIME` (Singer mod-31 grid obstruction `EX_W43D_PRIME`), `BARRIER_W43D_FOURTH` (4th-moment divergence at $`M\asymp k^2`$), `THM_W43D_SAMPLE` (18 Singer orders through 32), and `OPEN_W43D_SIDON` (`OPEN`, alongside `OPEN_W42B_SIDON`).
  - *Deterministic short-relation strict LRC* (Waves 37A-P2/40A, 41B/42A): `THM_W37A_SHORT_TRIPLES`, `THM_W41B_TRIPLES`, and `THM_W41B_SIEVE` prove pure 3-term short relations ($`400N`$, $`\le\binom{k}{3}/30`$) imply $`p_{k+1}>1/300`$ and $`L>1/k`$ ($`k\ge64`$), plus bounded-order sieve $`L>\alpha/k`$ for all fixed $`\alpha\ge1`$ — contrasting with Beck–Everett (`2609.06259v3`) and Yi–Gill–Kim–Bu (`2610.40694v3`, proving no $`\{-1,0,1\}^n`$ Fourier certificate gives 3-term relations).
  - *Wall 4 defect-1/2 fold, residue survival, & signed ternary Fourier* (Waves 39B/41E, 44D/45B): `THM_W39B_ONE_DEFECT_FOLD`, `THM_W39B_COLLISION_COUNT_MIN`, and `BARRIER_W39B_ZERO_SCALE_TWO_DEFECT`; plus Waves 44D/45B adding `THM_W44D_RESIDUE` (infinite defect-1/2 residue survival), `THM_W44D_CONTACT` (closed bad-comb criterion), `THM_W44D_BOX` (exact continuous & half-integral box searches for $`5\le k\le10`$), `THM_W44D_LEDGER` (Wave 31A 11-start defect ledger), and `THM_W44D_SIGNED` (signed criterion and half-start parity from Yi–Gill–Kim–Bu (arXiv:2610.40694v3, Theorem 1.18 and Remark 17.2) for $`k\ge9`$). `FALSE_W39B_TWO_DEFECT_FOLD` is `FALSIFIED`; `OPEN_W39B_DEFECT_NUMBER` remains `OPEN`.
- Wave 32A (`AUDITED`) studies the abstract model: stationary families of intervals of mean total length $`m`$ covering the line, with pair correlations at most the product. Under invariance for dilations $`d\le48`$ and bounded length dispersion, coverage needs $`m>19/12`$. Without dilation invariance, coverage is possible at any $`m>8195/5184\approx1.581`$.
- Waves 33A (`6/6`), 34B (`3/3`), and 35A (`8/8`) are now all **`AUDITED`** (Wave 36C in `native/replays/wave36c/` and Wave 37C in `native/replays/wave37c/`), clearing the pre-sprint Lever 1 unaudited backlog to zero. All Wave 35A audited cards including `THM_W35A_ADELIC_LATTICE` (whose ancestor `INPUT_AFFINE_COLORS` was audited in Wave 38B), all 6 Wave 33A theorem/barrier cards, and all 3 Wave 34B theorem/barrier cards are now `unconditional`. `OPEN_W35A_DIL_EXISTENCE`, `OPEN_W34B_HIGH_CELLS`, and `OPEN_W33A_UNSATURATED_LONG_GAPS` remain open.
- An actual almost-cover has $`m\le2`$, so the target is to show that $`m<2`$ is impossible. Current bounds sit near $`1.6`$.

**E. A single gap suffices (`THM_W27A_SUBPOLY_SINGLE_GAP`, `AUDITED`).** Sort the speeds and split $`V=S\sqcup F`$ with $`S`$ the $`r`$ smallest and $`F`$ the $`s=k-r`$ largest, where $`k\ge3`$, $`r\ge2`$, $`2r\ge k`$ and $`400r<211(k+1)`$. Define

```math
\Gamma_1(F)=\sum_{v,v'\in F}\frac{\min F}{\operatorname{lcm}(v,v')},\qquad C_1(k,r)=\frac{800\,r\,(k+1)(10^{14}-1)}{(2r-k+1)^2\,(211(k+1)-400r)}.
```

If $`\min F/\max S>C_1(k,r)\,\Gamma_1(F)`$ then $`L(V)>1/(k+1)`$. Moreover $`\Gamma_1(F)\le s\,\Theta(s)`$ with $`\Theta(s)=\exp(O(\sqrt{\log s\,\log\log s}))=s^{o(1)}`$ for **every** $`F`$, by an elementary gcd-sum bound proved in the same wave.

*Consequence.* For large $`k`$, take $`r=\lceil0.51834(k+1)\rceil`$. If the $`(r+1)`$-st smallest speed exceeds the $`r`$-th by a factor $`4.052\times10^{18}\,\Theta(k)=k^{o(1)}`$, then LRC holds strictly for $`V`$. No condition is placed on any other ratio or on arithmetic structure.

- Ancestors: six `AUDITED` cards and Theorem A (which supplies the $`10^{14}`$).
- Baseline: published lacunary results require a lower bound on *every* consecutive ratio. Whether a one-gap statement of this strength is new was not checked.
- Limits: the theorem is asymptotic and its constant is astronomically large. A companion barrier shows $`\Gamma_1(F)/s`$ is unbounded, so this route cannot give an $`O(1)`$ gap. Sets with no gap at all exist (`BARRIER_W29A_SUPEREXP_NO_GAP`, which has unaudited ancestors).

**F. Barriers: what cannot prove LRC.** All `AUDITED` unless noted. Ancestors are clean for the first three.

1. **Low-order certificates (Wave 29B).** Consider certificates $`G`$ on the torus $`\mathbb T^k`$ with $`\widehat G(0)>0`$, $`G\le0`$ wherever some coordinate is within $`\delta`$ of an integer, and Fourier support on frequencies with at most $`r`$ nonzero coordinates. The largest $`\delta`$ such a certificate can prove is exactly $`1/(2k)`$ for $`r=1`$ and exactly $`1/(2(k-1))`$ for $`r=2`$ ($`k\ge3`$), and lies in $`(1/(k+1),\,1/(k-1)]`$ for $`r=3`$ ($`k\ge4`$). So **any such proof of LRC must use at least three-way interactions among runners**, and pairwise methods stop at the Perarnau–Serra level.
2. **Radial linear-programming bounds (Wave 29B).** In the lattice formulation, Cohn–Elkies-type test functions that are radial (or ellipsoidal with bounded eccentricity) cannot certify even $`L(\{1,\dots,k\})>0`$ for $`k\ge7`$.
3. **Shift-invariant arguments (Wave 31A).** Let $`L_{\mathrm{shift}}(V)`$ be the minimum of $`\max_t\min_i\|v_it+\alpha_i\|`$ over all starting positions $`\alpha`$. Then $`L_{\mathrm{shift}}(\{1,\dots,5\})=15/94<1/6`$. So no argument that works for all starting positions proves LRC for $`k\ge5`$. **This is a replay of Blanco–Criado–Santos, arXiv:2603.24784, not a new result.** The contribution is an independent exact verification engine.
4. **Symmetric starts, $`k=6`$ (Wave 31A).** Five explicit 6-sets, for example $`\{1,2,3,4,6,9\}`$, have a start with every runner at $`0`$ or $`1/2`$ where the best clearance is $`3/22<1/7`$. So an argument using only time-reversal symmetry cannot prove LRC at $`k=6`$: the conjecture depends on all runners starting at the *same* point. No such failure exists among the searched 5-sets and 7-sets. Novelty against the literature was not checked.
5. **Lattice-geometry and Gaussian methods (Waves 26B, 29A).** Bounds on speed sizes obtained from determinant, Minkowski or Gaussian-mass (reverse Minkowski) arguments alone are matched by explicit lattice families, so they cannot be improved without new input. Two of these cards have `PROVED_UNAUDITED` ancestors.
6. **Second-moment methods (`BARRIER_W23B_ALLV_AMPLIFY`).** Using only the first two moments of the hit count cannot give any fixed constant-factor gain over $`1/(2k)`$.

## 8. All ten Lean-verified claims

For the external Gain55 package and the eight comparator packages, "static scan" means: no `sorry`, `admit`, `axiom`, `native_decide` or `unsafe` outside the statement file, and a `CheckAxioms.lean` is present. Only the first row has a build confirmed from CI. The other nine live in eight Lean packages merged into `main` (see [`native/Lean-claims.md`](native/Lean-claims.md) for the full 21-package Lean map, exact theorem names, and explicit inputs). Fable found **no GitHub CI run** for those eight packages at audit time. They were not rebuilt for this audit, and except for `THM_COPRIME_3Q` their card text was not compared line by line with the Lean statements.

| Card | Statement ($`k=\vert V\vert`$ unless noted) | Location | Evidence |
|---|---|---|---|
| `THM_GAIN55` | Theorem A | [`gain55-preprint/lean/`](gain55-preprint/lean/) (local `Verify.lean` checks `LonelyRunner.Gain55.general`) | External `lonely-runner-formal/gain55` static scan, CI pass, statement read |
| `THM_COPRIME_3Q` | Result B′. Also a general version for sets with few pairs $`(u,v)`$ of small $`\max(u,v)/\gcd(u,v)`$ | [`coprime-clearance/lean`](native/formalizations/coprime-clearance/lean/) (5409b1ce) | Static scan, statement read |
| `THM_TWO_GRIDS` | $`V=g_1\{1..m_1\}\cup g_2\{1..m_2\}`$ implies $`L(V)\ge1/(k+1)`$: exact LRC for unions of two dilated intervals | [`two-grids/lean`](native/formalizations/two-grids/lean/) (2bf20272) | Static scan |
| `THM_MISSING_1_D` | $`V`$ with $`m`$ speeds above $`N`$: if $`1\notin V`$ and $`4m\le N`$, or some $`d\notin V`$ has $`5d\le2N`$ and $`20dm\le N\varphi(d)`$, then $`L(V)>1/(N+1)`$ | [`missing-replacements/lean`](native/formalizations/missing-replacements/lean/) (6731bc26) | Static scan |
| `THM_REPLACEMENT_RIGIDITY` | Replace $`r`$ elements of $`g\{1..n-1\}`$ by distinct positive speeds outside the grid: $`L\ge1/n`$ if $`r=1`$ and $`n\ge4`$, or if $`n\ge10^8`$ and $`101(1+\log_2n)\,r\le n`$ | [`replacement-rigidity/lean`](native/formalizations/replacement-rigidity/lean/) (3fc1c5be) | Static scan |
| `THM_MEDIANT_HYBRID` | Explicit lower bound for $`p_N(G\cup R)`$, $`G\subseteq g\{1..m\}`$, $`R`$ arbitrary. Exact miss length on a Farey interval | [`mediant-hybrid/lean`](native/formalizations/mediant-hybrid/lean/) (7232667e) | Static scan |
| `THM_WITNESS_DENSITY_EQ` | For $`V\subseteq[1,H]`$: $`s^2/24\le p_N(V)\le4\sqrt s`$, with $`s`$ the density of rational times of denominator $`\le2H`$ that clear $`1/N`$ | [`band-laws/lean`](native/formalizations/band-laws/lean/) (2c5fbd61) | Static scan |
| `THM_BAND_FOURSET_ONETHIRD` | Exact criterion for a specific rational time to clear. If $`H<3N`$, $`1\notin V`$, $`p_N(V)=0`$ then $`3\,\vert V\cap(N,H]\vert \ge N-2`$ | [`band-laws/lean`](native/formalizations/band-laws/lean/) (same package) | Static scan |
| `THM_WINDOW_FORCING_6C` | Counting inequalities forcing elements of $`V`$ into windows when $`p_N(V)`$ is small and $`2N\le H<3N`$ | [`window-forcing/lean`](native/formalizations/window-forcing/lean/) (aede8e1d) | Static scan |
| `THM_POISSON_GAPS_152016` | Not about runners. Sequences with Poisson pair correlations have $`\limsup`$ gap $`>1.52016235`$. Cyclic perfect difference sets of size $`k\ge10^5`$ have a gap $`>1.520148k`$ | [`poisson-gaps/lean`](archive/legacy/poisson-gaps/lean/) (2784738f) | Static scan |

None of the ten depends on another card. Only `THM_GAIN55` and `THM_COPRIME_3Q` bound $`L(V)`$ for a broad class. The rest are exact results for structured families or tools for the stability programme.

## 9. What this audit did and did not do

**Did.** Read the Lean statement, solution and axiom checks for `gain55`. Scanned all Lean sources of `gain55` and of eight `formalize-*` branch tips for escape hatches. Confirmed CI results through the GitHub API. Read the cards for every result above and computed transitive dependency tiers over all 1069 cards. Read the blueprint for Theorem B and located where the draft lemmas enter. Read the Hu–Jing abstract and introduction and the preprint's reference list.

**Did not.** Rebuild any Lean project. Check any non-Lean proof for correctness (outside the targeted AI cross-audits in Waves 36A/36C/37B/37C/38A/38B/38C below). Verify the value of Uyar's constant from the primary source. Conduct a full literature search. Paraphrases in Sections 6 and 7 compress technical hypotheses, and the cards are authoritative where they differ.

**Post-audit updates applied on `main`:** `PROTOCOL v3.0` (`6aed7951` and subsequent updates) added computed transitive assurance in `native/query_graph.py`, stdlib-only JSON-compatible `native/objects.yaml`, `native/check_verifier_ast.py`, fast smoke regressions, rescued Lever 1 proofs in `native/replays/`, wired `evidence_paths` on claim cards, fixed the 16 mislabeled `novelty: "literature"` tags on internal repo-draft `INPUT_*` claims, and updated `README.md`'s `0.53565/k` wording. Waves 36A/36C and 38-Int raised `unconditional` to `588`. Wave 44-Int-A integrated 10 independently cross-audited sprint packages (21 replay folders, `wave36b_fable/`..`wave43b/`), raising `unconditional` from `588` to `656` (`conditional: 126 -> 97`, `conditional_audited: 77 -> 54`, `invalid=0`). Wave 47-Int integrated the final 7 independently cross-audited sprint packages (14 replay folders, `wave43c/`..`wave46d/`, 99 folders total), raising total claims from `879` to `914` (`objects/counterexamples: 539 -> 547`, `AUDITED: 456 -> 487`, `FALSIFIED: 81 -> 83`, `OPEN: 45 -> 47`, `unconditional: 656 -> 687`, `conditional: 97`, `conditional_audited: 54`, `invalid=0`), landing the exact $`\max\{\frac{4}{3},\frac{\alpha+1}{2}\}\frac{\log k}{k}`$ transition at $`\alpha=5/3`$ and $`O_{\Pr}(1/k)`$ window, Perarnau–Serra Problems 4/7/8/10 advances, Wall 2 `223/224` enriched survivor & `33/224` $`L^1`$ repair bound, and Wall 4 defect-1/2 residue survival and signed ternary Fourier theorems.

**Waves 50, 56 and 58 · Rifford’s first-lap problem.** Let $`S_k`$ be the supremum of the first time all runners reach distance $`1/(k+1)`$ or more from the origin, measured in laps of the slowest runner.

- **Four speeds.** The supremum $`S_4=31/45`$ is unattained. The strict bound for real speeds in `THM_W50A_FOUR` resolves `OPEN_W50O_FOURTAIL`.
- **Five speeds.** The unrestricted supremum $`S_5=95/66`$ is unattained for both real and integer speeds (`THM_W56A_FIVE`).
- **Six speeds.** The supremum $`S_6=55/42`$ is unattained for both real and integer speeds. Three open intervals of fastest-to-slowest ratios permit arrival after $`6/7`$ (`THM_W58C_SIX`).
- **Nine speeds.** An explicit nine-speed set gives $`S_9\ge 5050/3077`$ (`THM_W50O_LOWER`).
- **General case.** `THM_W50A_DECIDE` decides finiteness for each fixed $`k\ge 2`$. `THM_W50O_GAP` gives a residue test for earliest possible arrival and an upper bound for separated speeds. Fixed additive perturbations of dilated consecutive speeds eventually arrive in less than one lap (`BARRIER_W50O_CONSECUTIVE`). Growth with $`k`$ remains open.

**Wave 51 (`native/replays/wave51_integrity/`).** Restored ten omitted dependency edges on six cards, added the source check and the `LITERATURE` tier described in Section 2, and extended `native/check_verifier_ast.py` to integer division and inexact `math` functions over every replay script. From Wave 51 onward, division needs a visible `Fraction` operand. The assertions of `wave10a/verify_wave10a.py` and `verify_phase2.py` never ran in the recorded replay, because `reproduce.sh` calls them with `-O`. Both pass when run without it. The wave also refutes $`\inf_V k\bar L(V)=32/99`$ (`FALSE_W51_MEAN_32_99`): a 12-set has $`k\bar L=6409391227/19884636200\approx0.32233`$, where $`\bar L(V)=\int_0^1\min_{v\in V}\|vt\|\,dt`$. The question whether the infimum exceeds $`0.26775`$ stays open (`OPEN_W22B_MEAN_WINDOW`).

### Waves 52–53

The four independent offline Claude Opus 5.6 (`xhigh`) reviews requested minor revisions. Wave 53 records the corrections alongside the unchanged Wave 52 proofs. All 16 theorem and barrier cards have unconditional graph assurance. A second independent offline review by Claude Sonnet 5.6 (`xhigh`) brings the four Wave 52B cards to `DOUBLE_AUDITED`.

- [52A/53A](native/replays/wave53a/blueprint.md) covers E1–E4 lifts at q = 6, 8 without a speed bound, a single half-defect under the stated modular restrictions, and arbitrary dilates of 4,673 primitive stationary cores with two unrestricted additional speeds.
- [52B/53B](native/replays/wave53b/blueprint.md) gives the project's reported world record $`\limsup c_k\le 2888791/2916000`$, improving the cited Fang bound. Requiring $`q\mid 4v`$ repairs the local rule and preserves all 2,188 rows. At k = 4 the unique rank-two minimizer up to affine equivalence is {0,1,3,4}. The second-speed PSD test alone has asymptotic ceiling 1/2.
- [52C/53C](native/replays/wave53c/blueprint.md) bounds exceptional Sidon cuts by fewer than $`M/k^{1/24}`$ and $`M/k^{1/2048}`$ for short and full windows respectively in the stated near-quadratic height ranges. Of 5,881,956 Singer, Bose and Ruzsa dilation-cut pairs, only four give equality, all at {1,2}. Paired $`B_h`$ sets obstruct the bounded-offset test at larger heights.
- [52D/53D](native/replays/wave53d/blueprint.md) shows that zero unit void probability in the product-dominated dilation model forces past–future mutual singularity against the product law and at least linear prediction rank. The six-cell system admits m = 19/10 and cap B = 5, the minimum cap over m < 2. Its witness fails full vector-law dilation.

**Wave 52 Two-Sided Blind Calibration Benchmark.** The project reports blind reviews of 12 anonymized C-foundation manuscripts by `gpt-6.3-astra` (`xhigh`) and offline `claude-opus-5-6` (`xhigh`). Six were pristine and six contained subtle planted errors spanning boundary or quantifier mistakes, constants or signs or scaling, and probabilistic, combinatorial or measure arguments. The reported result was **6/6 (100%) planted-error recall and 0/6 (0%) false alarms on valid theorems**. This finite exercise cannot guarantee detection of every error in novel asymptotic proofs. AI audits do not constitute human peer review.

### Waves 54–55

The [Wave 54 proofs](native/replays/) remain unchanged. Companion records document the independent AI reviews and the corrected statements.

- [55A](native/replays/wave55a/blueprint.md) double-audits the five-offset minimum, gap law and two barriers. The quarter-row estimates bound savings for certified replacements only.
- [55B](native/replays/wave55b/blueprint.md) settles part (ii) of `OPEN_W31A_HALF_RANGE`. All five-speed half starts survive at 1/6, including one arbitrary phase change by folding. Parts (i) and (iii) remain open.
- [55C](native/replays/wave55c/blueprint.md) covers all sufficiently large Bose and Ruzsa lifts and all but the stated exceptional cuts for square Singer orders. The general Sidon question remains open.
- [55D](native/replays/wave55d/blueprint.md) separates the cap-five grid witness already at refinement 1/11. The information theorem assumes a process whose existence is open.
- [55E](native/replays/wave55e/blueprint.md) excludes Case 1 through height 2+1/2048. At 9/4 the full-line LP gives sharp repair cost 31/112 against the specified reference. Actual feasibility remains unresolved.
- [55F](native/replays/wave55f/blueprint.md) gives finite ratio tests and radix barriers. The graph counts `THM_W54F_CLASSIFIED` as an audited implication. Its conclusion for five through seven speeds assumes the Yi et al. preprint classification.
- [55G](native/replays/wave55g/blueprint.md) promotes four coprime inputs and adds `THM_W55G_SCALE_MASS` for §§1–3 only. Sonnet’s independent blind review brings all five Wave 52A cards to `DOUBLE_AUDITED`.

### Waves 56–57

Independent AI reviews by Gemini Neon (A–B) and Gemini Helium (C–F) support 17 new audited theorems and barriers. The graph also records the resolved crossing question as an audited theorem under its original ID. All 18 are unconditional in the graph. The companion audits preserve the original Wave 56 files.

- [57A](native/replays/wave57a/blueprint.md) removes the speed-ratio restriction on the five-speed first-arrival result and determines attainment on the late-arrival interval. Wave 58C now settles six speeds. Growth with k remains open.
- [57B](native/replays/wave57b/blueprint.md) gives a positive miss probability under retained-band mass control. Eight sufficiently separated blocks give strict shifted clearance above $`1/k`$ with density above 1/100 under the card hypotheses. The seven-block scalar argument fails.
- [57C](native/replays/wave57c/blueprint.md) links mean clearance to the atlas decomposition. In a factor-two band up to $`o(k)`$ exceptions, a limiting normalized mean at most 1071/4000 requires a positive chart of mass above 8/9. That case remains open.
- [57D](native/replays/wave57d/blueprint.md) settles one arbitrary defect at six speeds and two at five. Higher cases of `OPEN_W39B_DEFECT_NUMBER` remain open. The exceptional grid families require unbounded dyadic depth.
- [57E](native/replays/wave57e/blueprint.md) resolves `OPEN_W54A_CROSSING`. The minimum of $`k\Gamma`$ exceeds one for each fixed $`k\ge3`$. Wave 58D now supplies a uniform gap. The saving bound below 1/10 applies only to the specified endpoint test with distinct speeds.
- [57F](native/replays/wave57f/blueprint.md) proves a conditional Poisson decomposition under prime dilation invariance and exact product pairs. Without dilation invariance the phase example has zero entropy and a spatial eigenfunction despite exact product pairs.

### Waves 58–59

The six original proofs and eight audit bundles add 14 theorem and barrier cards and resolve one open bridge. All reviews here are AI reviews. The replays check finite certificates and do not establish the limiting arguments by themselves.

- [59A](native/replays/wave59a/blueprint.md) verifies the two-block price and strict triple barrier. At $`b=1/300`$ the price is below budget, so this argument excludes Case 1 only through the root in Section 6. A separate pressure argument for the full interval through $`2+1/300`$ awaits independent review.
- [59B](native/replays/wave59b/blueprint.md) resolves `OPEN_W54C_RESIDUAL` by strict clearance for all sufficiently large square-order Singer cuts. The Sidon packing bound controls exceptional cuts separately.
- [59C](native/replays/wave59c/blueprint.md) verifies the six-speed projection and the arithmetic progression barrier. [59D](native/replays/wave59d/blueprint.md) proves $`\inf_{k\ge3} a_k>1`$ without a numerical margin. All four cards are `DOUBLE_AUDITED`.
- [59E](native/replays/wave59e/blueprint.md) handles one arbitrary start at seven speeds. The exceptional-lift survival box is closed, while base-grid delay uses the open box.
- [59F](native/replays/wave59f/blueprint.md) distinguishes location recovery from the entropy construction without a cap. The minimum level-one cap over intensities below two is five.
- [59G](native/replays/wave59g/blueprint.md) promotes the theta sieve, lift tail and raw projection inputs. [59H](native/replays/wave59h/blueprint.md) records second opinions on 30 earlier results. `THM_W45D_SPARSE` remained `AUDITED` until Wave 61F and `FALSE_W56B_SEVEN` stays `FALSIFIED`.

### Waves 60–61

Five proofs add eleven cards. Ten have independent AI audits and unconditional dependency chains. The original bundles preserve the submitted proofs. The companion notes below give the corrections.

- [61A](native/replays/wave61a/blueprint.md) corrects the primitive ternary choice in the exterior product test. The cutoff $`b>11/95`$ applies only to the specified window family and tests.
- [61B](native/replays/wave61b/blueprint.md) separates the Singer projection obstruction from the cut count. When $`M\le 2k^2`$ each selected numerator has at most $`O_C(k\log k)`$ exceptional cuts.
- [61C](native/replays/wave61c/blueprint.md) gives $`a_k\ge 1+10^{-300000000}/2`$ for $`k\ge3`$ and $`101/100\le a_6\le48/35`$. Only progressions minimize among six offsets of normalized diameter at most eleven. `BARRIER_W60C_UNALIGNED` remains `PROVED_UNAUDITED` pending cross-provider review.
- [61D](native/replays/wave61d/blueprint.md) verifies clearance at least $`1/7`$ for six speeds with starts $`(0,0,0,0,1/2,a)`$ after time translation. The escape obstruction includes the endpoint $`|x|=H-m\eta`$.
- [61E](native/replays/wave61e/blueprint.md) records the weighted extension and refutes part (2) of `OPEN_W20B_HIGHER_DEGREE_RESIDUAL`. At 226 coordinates the taper has degree at most 111 against a proposed minimum of 114. Parts (1) and (3) remain open.
- [61F](native/replays/wave61f/blueprint.md) records independent second opinions on 28 earlier cards, including `THM_W45D_SPARSE`. The Wave 32A review covered only its original blueprint.

### Wave 62

Nine bundles add 17 audited results and four open questions. The graph reports unconditional dependency chains for all 17. The recorded reviewers were Codex gpt-6.2-sol xhigh and Gemini Helium high, with Claude Opus 5.6 high in place of Gemini for 62G.

- [62C](native/replays/wave62c/blueprint.md) extends the six-speed result to two arbitrary offsets after a common time translation. Consecutive speeds at zero starts attain the bound $`1/7`$.
- [62E](native/replays/wave62e/blueprint.md) excludes Case 1 through $`C=2+1/256`$ without conductor or divisor hypotheses.
- The four new questions concern [degree bounds](native/replays/wave62d/blueprint.md), [weighted and grid laws](native/replays/wave62f/blueprint.md), and [compatibility across scales](native/replays/wave62i/blueprint.md).

### Wave 64

Three bundles add seven audited results with unconditional dependency chains and one open question. Codex gpt-6.2-sol xhigh reviewed all three alongside Claude Opus 5.6 high for 64A and 64C and Gemini Helium high for 64B.

- [64A](native/replays/wave64a/blueprint.md) uses weighted signs to construct positive Haar cubature on coordinate hyperplanes. For fixed $`c>0`$ and radii at most $`c/m`$, `THM_W64A_UNRESTRICTED` closes the Wave 62D logarithmic gap at $`\Theta(m/\log m)`$. `OPEN_W62D_DEGREE_GAP` now asks for the sharp lower leading constant.
- [64B](native/replays/wave64b/blueprint.md) proves that under the scale and anchor hypotheses, vanishing uncovered density forces almost all labels into a bounded-radius contact ball even after limited edge deletions. The probe-tail condition rules out vanishing density under the same scale condition.
- [64C](native/replays/wave64c/blueprint.md) gives a dispersion criterion for early arrival and proves a first-arrival supremum of $`26433/17672`$ slowest laps for seven speeds at radius $`1/8`$ with speed ratio at most 32. `OPEN_W64C_TAIL` asks whether larger ratios can exceed it.

## 10. Recommended wording and next actions

**Safe to say publicly.**
- "A Lean-verified proof that $`L(V)>0.5275/k`$ for all $`k\ge2`$, the largest explicit constant we are aware of, following Hu–Jing's theorem that a constant gain exists."
- "A Lean-verified proof that large pairwise coprime sets clear $`c/k`$ for every $`c<3/4`$."
- "A catalogue of proved obstructions to several natural proof strategies."

**Do not say yet.**
- "First constant-factor improvement over Tao." Hu–Jing has priority.
- "LRC proved for pairwise coprime speeds." It is asymptotic with an astronomical threshold, and AI-audited only (now `unconditional` in the graph after Wave 36A, not human-reviewed).
- "$`0.5355/k`$" or "$`0.53565/k`$" as established.
- "Stability past $`2N`$" without specifying the proven height range and hypotheses.
- Anything from Waves 33A–59H as human-reviewed (all are AI-audited; `THM_TIGHT_DILATIONS` and `THM_RATIONAL_DILATIONS` remain `conditional` on `INPUT_TWELVE_SPEEDS`).
- "Clearance $`(1+\eta)/k`$ for large pairwise coprime sets" as formally verified. This result has AI audits only.

**Actions, in order of value.**
1. Audit the top remaining blockers (`THM_STRUCT_DUAL_FREIMAN`, `THM_GRID_INPUT`, `INPUT_TWELVE_SPEEDS`, and `THM_DENSE_GRAPH_INPUT`).
2. Run CI for the eight merged packages, or downgrade nine cards to "Lean, unbuilt in CI".
3. Send Theorem A, Result B and Result E to a human number theorist. Theorem A and Result E are short to state and have clean dependencies; Result B, `THM_CLOCK_REMOVAL`, and `THM_SPARSE_MEDIAN` are now `unconditional` in the graph.

## Standalone Preprints (`paper/`)

| Preprint | Verification |
| --- | --- |
| [The Sharp Phase Diagram of Random Lonely Runners](paper/phase-diagram/paper.pdf) | Exact finite checks and rational bounds for the survival product |
| [Quasirandomness, Sidon and $`B_h`$ Sets, and Short Relations in the Lonely Runner Conjecture](paper/sidon-triples/paper.pdf) | v3 · Poisson avoidance for short sums, Sidon translates and a triples criterion. Exact checks include Singer, Bose and Ruzsa families. |
| [Half-Integer Shifts and Collision Defects in the Shifted Lonely Runner Conjecture](paper/defect-shifts/paper.pdf) | v3 · Half-integer starts on consecutive speeds for every size and defect-at-most-two certificates on finite boxes. C01–C28 pass in both modes. |
| [A 5.5 percent gain in the Lonely Runner problem](gain55-preprint/gain55.pdf) | Lean 4 verification of the universal bound |

These AI-assisted papers await independent human review. `AUDITED` denotes an AI cross-audit. The finite checks leave the asymptotic proofs for human refereeing.

**Palomar.** Registered entries are `rank-three` ([PALOMAR-2026-12-19-000264](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000264&version=1)), `gain55` ([PALOMAR-2026-12-21-000093](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000093&version=1)) and `uniform-count` ([PALOMAR-2026-12-22-000003](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000003&version=1)). The `defect-shifts` submission (`a8muobu1oo4l`) is `awaiting-review`.

## References

- T. Tao, *Some remarks on the lonely runner conjecture*, Contrib. Discrete Math. 13 (2018).
- X. Hu, Y. Jing, *Near optimal gap in the Lonely Runner Conjecture*, [arXiv:2610.23790](https://arxiv.org/abs/2610.23790) (2026).
- B. Bedert, [arXiv:2511.16636](https://arxiv.org/abs/2511.16636). G. Perarnau, O. Serra, [arXiv:1407.3381](https://arxiv.org/abs/1407.3381).
- A. Uyar, *An Explicit Universal Lonely Runner Gap and a Machine-Checked Proof in Lean 4* (2026), [doi:10.5281/zenodo.24852175](https://doi.org/10.5281/zenodo.24852175).
- M. Blanco, F. Criado, F. Santos, [arXiv:2603.24784](https://arxiv.org/abs/2603.24784) (shifted LRC fails for $`k\ge5`$).
- Project preprint: `gain55-preprint/gain55.md`. Lean package: `manthedan/lonely-runner-formal/gain55`, Zenodo [10.5281/zenodo.25406094](https://doi.org/10.5281/zenodo.25406094).
