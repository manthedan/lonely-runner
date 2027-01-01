# State of the Lonely Runner project

*Draft, 1 January 2027, through Wave 82D and selected results from External Sprints 1–10, both replication sprints and the overnight sprint. There are 1615 claim cards in `native/claims.jsonl`, 1106 objects/counterexamples in `native/objects.yaml` and 367 replay folders in `native/replays/`. The Lean audit of Section 9 used `manthedan/lonely-runner` @ `40c60fd2` and `lonely-runner-formal` @ `d4190ee`.*

This page says what is true now. [HISTORY.md](HISTORY.md) records what each wave and sprint added.

**Bottom line.** The Lonely Runner Conjecture (LRC) is open and nothing here proves it. The strongest universal result is machine-checked: clearance $`>0.5275/k`$ for every speed set. No result has been reviewed by a human mathematician. AI systems produced the arguments, the audits and this summary. The cards are authoritative where this summary paraphrases.

## 1. Notation and normalization

$`V`$ is a set of $`k`$ distinct positive integers (the moving runners, so $`k+1`$ runners in total), $`\|x\|`$ is the distance to the nearest integer, and

```math
L(V)=\max_{t}\min_{v\in V}\|vt\|,\qquad p_N(V)=\operatorname{meas}\{t:\ \min_{v\in V}\|vt\|>1/N\}.
```

LRC says $`L(V)\ge1/(k+1)`$, with equality at $`V=\{1,\dots,k\}`$. The trivial bound is $`1/(2k)`$. Tao's and Hu–Jing's $`n`$ is our $`k`$.

## 2. Verification tiers

| Tier | What it means here | Cards |
|---|---|---:|
| `LEAN_VERIFIED` | Lean 4 proof, no `sorry`, three standard axioms. Build evidence differs, see Section 8. | 10 |
| `DOUBLE_AUDITED` | Promoted after a second AI review (definition below). **Not** human review. | 319 |
| `AUDITED` | AI cross-audit, not promoted further. | 1006 |
| `LITERATURE` | Published peer-reviewed external theorem (`INPUT_FIVE_SPEEDS`, `INPUT_KMY_VARIANCE`, `INPUT_SIEGEL_WALFISZ`, `INPUT_SZEMEREDI`). Proof not checked here. | 4 |
| `PROVED_UNAUDITED` | Written proof awaiting audit clearance. | 15 |
| `DRAFT_MAIN_REPO` | Older prose draft, never audited in this system. | 18 |
| `DRAFT_REPLAYED` | Finite computations rerun, argument not audited. | 1 |

The other cards are 131 open questions, 12 superseded questions (answered, kept as history) and 99 falsified claims. Six theorems counted in the table are marked superseded because a later theorem contains them.

**What `DOUBLE_AUDITED` records.** A card's audit record promoted it after a second AI review. In the companion bundles checked for this definition (Waves 53B, 55A, 55G, 59C, 59D, 59H, 61F), two AI reviewer runs accepted the result, usually from two different models, with amendments recorded there. Waves 59H and 61F say the original second-review text was not preserved. Two limits apply.

- The tier is not a count of reviewers. Many Wave 61–64 results accepted by two cross-provider reviewers are recorded as `AUDITED` (for example `THM_W60C_EFFECTIVE_MARGIN` and `THM_W64A_UNRESTRICTED`).
- On older cards the record is often not on the card: 241 of the 319 `source` fields do not mention an audit. Those histories were not re-verified for this document.

**A tier is local.** Following `depends_on` transitively over all 1615 cards, **16 of 319** `DOUBLE_AUDITED` and **23 of 1006** `AUDITED` cards rest on a `PROVED_UNAUDITED` or `DRAFT_*` ancestor. Overall: `unconditional=1300`, `conditional=73`, `conditional_audited=39`, `invalid=0`. An empty `depends_on` counts as unconditional only because nothing is listed, and validation cannot find a dependency that the card text never mentions.

**Calibration is limited.** The Wave 52 blind benchmark reports 6/6 planted errors found and 0/6 false alarms on 12 manuscripts (OpenAI and Anthropic language models). The missed-error rate on new proofs is unknown.

## 3. Headline results at a glance

"Clean" means all ancestors are audited, Lean or `LITERATURE`.

| # | Result (informal) | Tier | Dependencies | Literature baseline | Main caveat |
|---|---|---|---|---|---|
| A | All $`V`$, $`k\ge2`$: $`L(V)>0.5275/k`$ on a set of measure $`>10^{-14}`$ (`THM_GAIN55`) | `LEAN_VERIFIED` | None | Hu–Jing $`(1+c)/(2k)`$, $`c`$ not evaluated | Explicit constant for a known type of theorem |
| A′ | $`k\ge k_0`$: $`L(V)>0.5355/k`$ and $`0.53565/k`$ (`THM_GAIN71`, `THM_GAIN713`) | `DRAFT_REPLAYED` / `AUDITED` | Conditional | Same | Treat as **unverified**; $`k_0`$ not evaluated |
| B | Pairwise coprime $`V`$, $`k\ge\lceil e^{10^{10007}}\rceil`$: $`L(V)>1/k`$ (`THM_W39A_EFFECTIVE_COPRIME`) | `AUDITED` | Clean | None found | Astronomical cutoff; small $`k`$ untouched |
| B′ | Pairwise coprime, large $`k`$: $`L(V)>c/k`$ for every $`c<3/4`$ (`THM_COPRIME_3Q`) | `LEAN_VERIFIED` | None | None found | Threshold not explicit; below LRC |
| C | Stability near extremal sets of height $`\le Ck`$: Case 2 for all $`C`$; Case 1 excluded to $`C\le2+1/256`$ (`THM_W62E_TRANSFER`) | `AUDITED` / `DOUBLE_AUDITED` | Clean | Peng solves LRC to height $`(2+\varepsilon)n`$ | Qualitatively superseded just above 2; $`C=9/4`$ open |
| D | Arbitrary-height burst bridge and dilation intensity $`m>1.6049`$ (`THM_W37A_BURST_BRIDGE`, `THM_W41D_DIL_BOUND`) | `AUDITED` / `DOUBLE_AUDITED` | Clean | None known | Bridge needs $`\limsup Q_N\le1/8`$ (or $`<1/3`$ on all translates) |
| E | One multiplicative gap $`k^{o(1)}`$ near the middle of the sorted speeds gives strict LRC (`THM_W27A_SUBPOLY_SINGLE_GAP`) | `AUDITED` | Clean | Lacunary results need every ratio large | Constant about $`4\times10^{18}`$; novelty unchecked |
| F | Barriers to low-order, radial, shift-invariant and second-moment methods | `AUDITED` mostly | See Section 7 | Shifted LRC fails for $`k\ge5`$ (Blanco–Criado–Santos) | Obstructions, not bounds |
| G | Random runners: full $`(k,M)`$ phase diagram (`THM_W46C_WINDOW` and companions) | `AUDITED` / `DOUBLE_AUDITED` | Clean | Sharpens Alon 2013 | Average case only |
| H | Advances on Perarnau–Serra Problems 4, 7, 8, 10 and short-relation strict LRC (`THM_W41B_TRIPLES`) | `AUDITED` / `DOUBLE_AUDITED` | Clean | Beck–Everett; Yi–Gill–Kim–Bu | Sidon and primitive questions open |
| I | First arrival: $`S_4=31/45`$, $`S_5=95/66`$, $`S_6=55/42`$ laps (`THM_W58C_SIX`); $`S_9\ge5050/3077`$ (`THM_W50O_LOWER`) | `AUDITED` / `DOUBLE_AUDITED` | Clean | Rifford; Bonfioli (integer lap count for six) | Growth with $`k`$ open |
| J | Free shift: $`a_k\ge1+\frac{1}{2}\cdot10^{-600}`$ for $`k\ge3`$, and $`a_6=48/35`$ (`THM_W65D_SIX_EXACT`) | Lean 4 verified ([Paper 2](native/formalizations/paper2_uniform_shift/README.md)) | Clean | None found | The uniform margin is tiny |
| K | Unrestricted Fourier degree $`\Theta(m/\log m)`$ for radii $`\le c/m`$ (`THM_W64A_UNRESTRICTED`) | `AUDITED` | Clean | Cubature literature not yet checked | Sharp lower constant open |
| L | Strict LRC when more than half of the speeds lie in the top three 2-adic levels, $`k\ge16`$ (`THM_W74B_THREE_LEVELS`), or in the top 3-adic level, $`k\ge3`$ (`THM_W76A_MAJORITY`) | `AUDITED` | Clean | None found | Needs that majority |
| M | Any one start arbitrary, the rest zero: clearance at least $`1/(k+1)`$ for $`k=7,8,9`$ (`THM_W58E_ONE_SEVEN`, `THM_W69D_DEFECT1_EIGHT`, `THM_W72D_DEFECT1_NINE`) | `AUDITED` | Clean | Search incomplete for $`k=8,9`$ | General $`k`$ is `OPEN_W39B_DEFECT_NUMBER` |
| N | Two speeds of $`g\{1,\dots,n-1\}`$ replaced at any height, $`n\ge9`$: $`L\ge1/n`$, with every equality case classified (`THM_S8_OUTLIERS_TWO`) | `AUDITED` | Clean | Search incomplete | Two replacements only |
| O | At most $`n-1`$ speeds of any height that contain all but $`\eta n`$ of the first half $`G\{1,\dots,\lfloor n/2\rfloor\}`$ of a progression, $`n\ge n_0`$: $`L\ge1/n`$ (`THM_S9_HALF_SAFE`) | `AUDITED` | Clean | Not searched | $`\eta`$ and $`n_0`$ not effective |
| P | At most $`n-1`$ speeds of any height whose arcs hardly overlap just below a quarter of the radius $`1/n`$, $`n\ge n_0`$: $`L\ge1/n`$ (`THM_S10_CLOSED_TIME`) | `AUDITED` | Clean | Not searched | Not effective; the overlap of an arbitrary list is not controlled |

[Paper 2, Appendix A](paper/uniform-free-shift-separation/manuscript.tex) supersedes the margin $`10^{-300000000}/2`$ in `THM_W60C_EFFECTIVE_MARGIN`. The [Lean statements](native/formalizations/paper2_uniform_shift/lean/CheckStatements.lean) cover both results in J. Both historical cards remain `AUDITED`.

## 4. Result A: the universal bound

**Theorem A (`THM_GAIN55`).** The external Lean statement, from `lonely-runner-formal/gain55/Challenge.lean`:

```lean
theorem LonelyRunner.gain55 {V : Finset ℕ} (h2 : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v) :
    1 / 100000000000000 <
      volume.real {t ∈ Set.Icc (0 : ℝ) 1 | ∀ v ∈ V,
        211 / (400 * V.card) < |(v : ℝ) * t - (round ((v : ℝ) * t) : ℝ)|}
```

**Checks on the external package.** No `sorry`, `admit`, `axiom`, `native_decide` or `unsafe` in its 174 Lean files apart from the challenge placeholder. `Solution.lean` proves the identical statement and axioms are pinned to `propext`, `Classical.choice`, `Quot.sound`. A pinned CI pipeline passed on `58e5171d` and `a4c2a96d`. It was not rebuilt locally. Palomar has registered it; human review is pending.

| Source | Bound on $`L(V)`$ | Range |
|---|---|---|
| Union bound | $`1/(2k)`$ | all $`k`$ |
| Perarnau–Serra (arXiv:1407.3381) | $`1/(2k-2+o(1))`$ | large $`k`$ |
| Tao 2018 | $`\dfrac1{2k}+\dfrac{c\log k}{k^2(\log\log k)^2}`$ | large $`k`$ |
| Bedert (arXiv:2511.16636) | $`\dfrac1{2k}+k^{-5/3-o(1)}`$ | large $`k`$ |
| **Hu–Jing (arXiv:2610.23790)** | $`(1+c)/(2k)`$, absolute $`c>0`$ | all $`k\ge2`$ |
| Uyar 2026 (Lean) | gap $`c=1/(2^{117}-1)`$ | all $`k\ge2`$ |
| This project, v0.1.1 (Lean) | $`0.51/k`$ | all $`k\ge2`$ |
| **Theorem A (Lean)** | $`0.5275/k`$ ($`c=0.055`$) | all $`k\ge2`$ |

Theorem A beats Tao's bound by a constant factor but **is not the first to do so**: Hu and Jing did. The honest claim is the largest explicit constant we know of, machine-checked, with no priority claim. The method builds on Hu–Jing and reuses Uyar's Lean modules (MIT). The gap to LRC is essentially unchanged, and for small $`k`$ known LRC cases are stronger (15 runners: Allikvere, arXiv:2609.02604). The measure $`10^{-14}`$ enters Result E as a factor $`10^{14}`$.

## 5. Result B: pairwise coprime speeds (Wall 1)

- **Audited.** For $`k\ge k_0`$ and pairwise coprime $`V`$, $`L(V)>1/k`$ (`THM_EFFECTIVE_COPRIME`, clean after Wave 36A). Wave 39A/41A collapses the triple-exponential cutoff to $`\lceil e^{10^{10007}}\rceil`$. `THM_W39A_COPRIME_FINITE_REDUCTION` reduces the remaining sizes to a finite procedure that cannot be run in practice.
- **Lean.** `THM_COPRIME_3Q` gives $`c/k`$ for every $`c<3/4`$ on a set of measure $`\ge\delta(c)`$, with $`k_0(c)`$ existential.
- **Older form.** Clearance $`(1+\eta)/k`$ on measure $`\ge k^{-B}`$ (`THM_COPRIME_SHELLS`, `THM_PRIME_FIBERS`) is unconditional after Wave 55G.
- $`1/k`$ cannot hold for all sizes: $`\{1,3,4,7\}`$ has $`L=1/5`$. The remaining sizes are `OPEN_COPRIME_EXACT_LRC`. A short search found no published theorem for this class.

## 6. Result C: stability near the extremal sets (Wall 2)

For $`V_N\subset[1,CN]`$ with $`\vert V_N\vert\le N+o(N)`$ and $`p_N\to0`$, the conjecture is that $`V_N`$ is within $`o(N)`$ of some $`M\{1,\dots,N\}`$ with $`M\le C`$. Case 2 is exact tiling of the limit profile; Case 1 is its failure.

| Statement | Tier | Scope |
|---|---|---|
| Case 2 implies stability (`THM_CASE2_ALL_HEIGHT`) | `DOUBLE_AUDITED` | every fixed $`C\ge1`$ |
| Case 1 impossible (`THM_TWO_SIDED_NEAR_UNIT_SAT`) | `DOUBLE_AUDITED` | $`C\le2`$, so stability holds there |
| Case 1 excluded (`THM_W62E_TRANSFER`) | `AUDITED` | $`2<C\le2+1/256`$, no conductor or divisor hypothesis |
| Case 1 excluded when $`r>1/2`$ (`THM_W30B_R_GT_HALF_CLOSURE`) | `AUDITED` | $`2<C\le9/4`$, finite-conductor hypothesis |
| Case 1 excluded (`THM_W33B_SMALL_C_CLOSURE`) | `AUDITED` | $`2<C\le C(r)<2.027`$, finite-conductor hypothesis |

- **Superseded.** Peng (arXiv:2612.20846v1) proves LRC to height $`(2+\varepsilon)n`$ with tiny absolute $`\varepsilon`$, which covers the qualitative targets just above $`2n`$.
- **At $`C=9/4`$.** Odd mod-4 strips are closed through $`1/3`$ (Waves 36B/38D). A binary survivor of mass $`223/224`$ passes the O-triangle tests and needs $`L^1\ge33/224`$ repair (`THM_W45C_REPAIR`). The full-line LP has sharp repair cost $`31/112`$ against its reference (Wave 55E). Feasibility is unresolved (`OPEN_W36B_SATURATED_WINDOW`).
- **With constant rates, below height 3.** Fix $`C<3`$. If the share of omitted labels among the evens and among the odds converges on all of $`(0,1)`$, and the share of selected labels likewise on $`(1,2)`$, then $`p_N\to0`$ puts $`V_N`$ within $`o(N)`$ of $`\{1,\dots,N\}`$ or its double (`THM_S5_HOMOGENEOUS_GRIDS`, `AUDITED`). At height $`3N-3`$ the triple of the progression shows that 3 is the limit.
- **At any height, with one more hypothesis.** If $`\vert V_N\vert\le N+o(N)`$ and $`p_N\to0`$, then $`V_N`$ contains almost all of a progression $`D\{1,\dots,N-1\}`$ as soon as it contains almost all of the first half of some progression (`THM_S9_HALF_RECOVERY`). The same holds for $`\vert V_N\vert\le N`$ if the overlap of the arcs at a quarter of the radius also tends to zero (`THM_S10_TWO_RADIUS`). Results O and P follow from these. Nothing yet forces either hypothesis on an arbitrary sequence with $`p_N\to0`$.
- **All $`C`$.** `OPEN_CASE1_ALL_CN` is open. `THM_SMALL_DOUBLING_REDUCTION` shows bounded-height stability is equivalent to stability for small-doubling sets of any height.

**Six-term equations near a progression.** Count the stationary observer in n. For all sufficiently large n, take n−1 distinct positive integer speeds obtained by replacing at most a sufficiently small fixed fraction of g, 2g, …, (n−1)g, with g any positive integer. The new speeds have no height limit. Ordinary clearance here was known (`THM_NEAR_DILATES`). The [two arguments](native/blueprints/midnight_near.md) (`THM_MIDNIGHT_NEAR_TRIPLES` and `THM_MIDNIGHT_LOCAL_REJECTION`) give a stronger guarantee. Every block of $`L\ge n^{1-1/1600}`$ successive retained upper-half indices contains at least a constant times $`L/\log\log n`$ deletions that make the real six-term equations inconsistent. This lower bound has sharp order in the worst case. For each such deletion, every positive integer replacement can attain distance at least 1/6 while all remaining movers clear 1/n. The time may depend on the replacement. The constants and starting size are ineffective. The unrestricted question remains open.

**Attainable distances in the same regime.** On the unchanged list [at least $`(5/6-o(1))n`$ different movers](native/blueprints/midnight_clearance.md) can each reach distance at least 1/6 at a time when all movers clear 1/n. These times may differ. The leading proportion is sharp even with one replacement.

**After actual changes to a progression.** [The two replacement theorems](native/blueprints/replication.md) (`THM_REPLICATION_TERMINAL` and `THM_REPLICATION_EVEN`) give the sharp leading strict length for $`m\to\infty`$, $`m=o(N)`$ omissions at the last $`m`$ indices or at indices $`N-2i`$ for even $`N`$. The inserted speeds may have arbitrary height and must lie outside the entire original progression. For free locations and $`\log^* N=o(m)`$, [the free-location theorem](native/blueprints/replication_limit.md) (`THM_FRONTIER_REPLICATION_LIMIT`) identifies the optimal leading coefficient $`\Gamma_2`$, strictly below that for the last $`m`$ positions. Doubling suffices to leading order. Two near minimizers at common $`N,m,Q`$ differ by $`o(m)`$ omissions and insertions. At $`N=13`$ a mixed pair beats every pair of doubles. The [exact search](native/blueprints/frontier_paired_search.md) solves the paired problem for $`N>4m`$ and the unrestricted problem at every sufficiently large N for fixed m. The bit cost at fixed m is polynomial in the number of digits of N.

**Ordinary races.** The [sorted-prefix test](native/blueprints/frontier_cutoff.md) applies to at most $`N`$ distinct positive integer speeds at arbitrary heights. When their strict safe length at $`1/N`$ is sufficiently small, either the speeds in many pair-sum equalities already cover to prescribed accuracy or a fixed set of majority ranks detects excess simultaneous hits. The upper bound for such hits at a fixed cutoff remains open.

## 7. Unbounded height, one gap and barriers

**D (Wall 3).** `THM_CLOCK_REMOVAL` and `THM_SPARSE_MEDIAN` give necessary conditions on a hypothetical counterexample, not lower bounds on $`L`$. `THM_W37A_BURST_BRIDGE` and `THM_W37A_CLOCK_BURST` give $`L>1/N`$ for grid-sparse sets of any height under a burst condition. `THM_TIGHT_DILATIONS` and `THM_RATIONAL_DILATIONS` stay conditional on `INPUT_TWELVE_SPEEDS`, but `THM_W77A_BLOCK_DILATIONS` derives the rational-dilation and finite-atlas conclusions without it. In the abstract covering model, full integer selection invariance, unit lengths and almost-sure coverage force $`m>16049/10000`$ (`THM_W41D_DIL_BOUND`), and the target is to rule out $`m<2`$.

**E.** With $`S`$ the $`r\approx0.51834(k+1)`$ smallest speeds, a factor $`4.052\times10^{18}\,\Theta(k)=k^{o(1)}`$ between the next speed and $`\max S`$ implies strict LRC. It cannot give an $`O(1)`$ gap.

**F. Barriers.**

1. Certificates with interactions among at most two runners stop at $`1/(2(k-1))`$; any LRC proof of this form needs three-way interactions (Wave 29B).
2. Radial or bounded-eccentricity Cohn–Elkies tests cannot certify even $`L(\{1,\dots,k\})>0`$ for $`k\ge7`$ (Wave 29B).
3. No argument valid for all starting positions proves LRC for $`k\ge5`$: $`L_{\mathrm{shift}}(\{1..5\})=15/94`$. This replays Blanco–Criado–Santos (arXiv:2603.24784).
4. Starts in $`\{0,1/2\}`$ already break $`k=6`$ (clearance $`3/22`$), so time-reversal symmetry alone is not enough (Wave 31A).
5. Determinant, Minkowski and Gaussian-mass cutoffs are matched by lattice families (Waves 26B, 29A).
6. Two hit-count moments give no constant-factor gain over $`1/(2k)`$ (`BARRIER_W23B_ALLV_AMPLIFY`).

**G, H (Waves 36–48).** Random speeds have $`L=\Theta(\min\{1,\log M/k\})`$ for $`M\ge2k`$, at height about $`k^\alpha`$ the constant $`\max\{\frac43,\frac{\alpha+1}2\}\frac{\log k}{k}`$ with a transition at $`\alpha=5/3`$, and an $`O_{\Pr}(1/k)`$ window. Perarnau–Serra: translation stability (`THM_W45D_SPARSE`), lacunary windows (`THM_W43C_WINDOWS`), Bohr equation (23) (`THM_W44C_BOHR`), and Sidon/$`B_h`$ results. Waves 48A/B prove the half-start value $`1/(k+1)`$ on consecutive speeds (`THM_W48A_HALF_CONSECUTIVE`) and, for $`B_h`$ sets with $`h\ge k^\varepsilon`$, that $`kL\to\infty`$. Wall 4 adds defect-1/2 residue survival and signed ternary Fourier criteria (Waves 39B, 44D); the two-defect fold is falsified and `OPEN_W39B_DEFECT_NUMBER` remains open. The proposed value $`\inf k\bar L=32/99`$ is refuted (`FALSE_W51_MEAN_32_99`).

## 8. All ten Lean-verified claims

"Static scan" means no `sorry`, `admit`, `axiom`, `native_decide` or `unsafe` outside the statement file, with a `CheckAxioms.lean`. Gain55 has its own CI workflow. The other nine cards span eight packages that passed a local build, axiom check and Nanoda replay on 22 December 2026. Of those nine, only `THM_COPRIME_3Q` was compared line by line with its card text.

On 23 December 2026 [GitHub Actions run 51339918304](https://github.com/manthedan/lonely-runner/actions/runs/51339918304) passed all 22 standalone Lean 4.37 packages at `4a06bdb1`, including those eight. Four of the 22 formalize results from Papers 1–3 without adding claim cards. The [verification map](native/Lean-claims.md) lists all 25 packages, including the three with separate workflows.

| Card | Statement | Location | Evidence |
|---|---|---|---|
| `THM_GAIN55` | Theorem A | [`gain55-preprint/lean/`](gain55-preprint/lean/) | External static scan, CI pass, statement read |
| `THM_COPRIME_3Q` | Result B′, also for sets with few small-ratio pairs | [`coprime-clearance/lean`](native/formalizations/coprime-clearance/lean/) | Static scan, local build and CI pass, statement read |
| `THM_TWO_GRIDS` | Exact LRC for unions of two dilated intervals | [`two-grids/lean`](native/formalizations/two-grids/lean/) | Static scan, local build and CI pass |
| `THM_MISSING_1_D` | $`L>1/(N+1)`$ for replacements above $`N`$ omitting $`1`$ or some $`d\le2N/5`$, with few new speeds | [`missing-replacements/lean`](native/formalizations/missing-replacements/lean/) | Static scan, local build and CI pass |
| `THM_REPLACEMENT_RIGIDITY` | $`L\ge1/n`$ after one, or $`O(n/\log n)`$ for huge $`n`$, replacements in $`g\{1..n-1\}`$ | [`replacement-rigidity/lean`](native/formalizations/replacement-rigidity/lean/) | Static scan, local build and CI pass |
| `THM_MEDIANT_HYBRID` | Lower bound for $`p_N(G\cup R)`$ with $`G`$ in a dilated grid | [`mediant-hybrid/lean`](native/formalizations/mediant-hybrid/lean/) | Static scan, local build and CI pass |
| `THM_WITNESS_DENSITY_EQ` | $`s^2/24\le p_N\le4\sqrt s`$ for the rational witness density $`s`$ | [`band-laws/lean`](native/formalizations/band-laws/lean/) | Static scan, local build and CI pass |
| `THM_BAND_FOURSET_ONETHIRD` | Rational-time clearing criterion and a one-third band law | [`band-laws/lean`](native/formalizations/band-laws/lean/) | Static scan, local build and CI pass |
| `THM_WINDOW_FORCING_6C` | Counting inequalities forcing speeds into windows when $`p_N`$ is small | [`window-forcing/lean`](native/formalizations/window-forcing/lean/) | Static scan, local build and CI pass |
| `THM_POISSON_GAPS_152016` | Not about runners: Poisson pair correlations force $`\limsup`$ gap $`>1.52016235`$ | [`poisson-gaps/lean`](archive/legacy/poisson-gaps/lean/) | Static scan, local build and CI pass |

None of the ten depends on another card.

## 9. Audit, CI and novelty status

**Checked for the Lean audit.** The `gain55` statement, solution and axiom files; escape-hatch scans of `gain55` and eight formalization branches; CI results through the GitHub API; transitive tiers over the whole graph. **Not done in that audit:** rebuilding Lean projects, human checking of any proof, or a full literature search. A later local pass on 22 December rebuilt the 18 Lean 4.37 packages that lacked a workflow. Green CI runs exist for the root package, local Gain55 (both Lean 4.34) and OddCubes (Lean 4.37). The subsequent green run of [`lean-packages.yml`](.github/workflows/lean-packages.yml) at `4a06bdb1` covered all 22 remaining packages (Section 8). Routine formalization is paused.

**Novelty of 25 flagship cards** (`novelty` field, checked 22 December 2026 against `native/literature.yaml` and a shallow `lit_radar` search). `new` means no prior statement of the headline was found. It is **not** a priority claim. `unknown` means a neighbouring literature has not been searched adequately. Other cards were not reviewed in this pass.

- **`new` (11):** `THM_W56A_FIVE`, `THM_W58C_SIX`, `THM_W64C_SEVEN`, `BARRIER_W58C_AP`, `THM_W58E_ONE_SEVEN`, `THM_W62C_TWO_SIX`, `THM_W58B_SQUARE`, `THM_W60B_NUMERATORS`, `THM_W62I_CUTS`, `THM_W58D_UNIFORM_SEPARATION`, `THM_W60C_EFFECTIVE_MARGIN`.
- **`unknown` (14):** `THM_W64A_UNRESTRICTED` and `THM_W62A_CUBATURE` (external cubature literature unconfirmed), `THM_W64A_WEIGHTED_SIGNS`, `THM_HARMONIC_TAPER`, `THM_WEIGHTED_SPARSE_EXTENSION`, `THM_W62A_AFFINE_CORE`, `THM_W62D_LOCAL_SUMS`, `THM_W64B_CONTACT_CHAINS`, `BARRIER_W64B_TIME_DOMAIN`, `THM_W62G_CONCENTRATION`, `THM_W64C_DISPERSION`, `BARRIER_W64C_DENSITY`, `THM_W62H_FINITE`, `THM_W62E_TRANSFER` (Peng covers the qualitative statement just above height 2).

**Recent external work to read.** Rifford (arXiv:2111.13688) already bounds five speeds by two laps. Bonfioli (doi:10.5281/zenodo.24953580, unrefereed) states two laps for six speeds. Bonfioli and Henriksson (doi:10.5281/zenodo.24752117) state finiteness criteria overlapping `THM_W50A_DECIDE`, whose `novelty` is `literature`.

## 10. Open bridges, wording and next actions

**Flagship questions.** Six open cards carry `open_tier: flagship`.

- `OPEN_CASE1_ALL_CN`: exclude Case 1 for every fixed height $`C>2`$. Known: excluded for $`2<C\le2+1/256`$ without conductor or divisor hypotheses (`THM_W62E_TRANSFER`, `AUDITED`); Case 1 at $`C=7/3`$ forces mass $`\ge1/1600`$ on $`(1,16/9)`$ (`THM_W79E_C73_MIDDLE`, `AUDITED`); all 15 mod-6 middle support pairs are excluded at $`C\in\{9/4,7/3\}`$ and 14 of 15 at $`C=12/5`$ (`THM_W80E_MIDDLE_AND_MOD6`, `THM_SPRINT5_MIDDLE_THREE_CLASSES`, `AUDITED`); at $`C=9/4`$ all five nonzero classes must carry middle mass (`THM_S6_ACTUAL_FIVE`, `AUDITED`). Missing: any unconditional exclusion past $`2+1/256`$, the pair $`\{1,5\}`$ at $`C=12/5`$, six support triples at $`C\in\{7/3,12/5\}`$ and mixed profiles.
- `OPEN_COPRIME_EXACT_LRC`: $`L\ge1/(k+1)`$ for every pairwise coprime size. Known: $`c/k`$ for each $`c<3/4`$ and $`k\ge k_0(c)`$ (`THM_COPRIME_3Q`, `LEAN_VERIFIED`); clearance above $`1/k`$ for $`k\ge\lceil e^{10^{10007}}\rceil`$ (`THM_W39A_EFFECTIVE_COPRIME`, `AUDITED`); smaller sizes reduce to a finite procedure that has not been run here (`THM_W39A_COPRIME_FINITE_REDUCTION`, `AUDITED`). Missing: the remaining sizes below that cutoff.
- `OPEN_STRUCT_VS_RAND_ALL_V`: prove $`L>c/k`$ for each $`c<3/4`$ and large $`k`$ when the pair energy $`B_T`$ stays above a fixed $`\varepsilon`$. Known: small $`B_T`$ gives clearance at some fixed $`c>3/4`$ for all $`k\ge2`$, and at $`c=94/125`$ small miss forces $`B_T>1-\rho`$ for large $`k`$ (`THM_W77E_RANDOM`, `AUDITED`); after extraction, a primitive sequence with $`L\le c/k`$, $`c\le94/125`$, has a unique tight almost-covering chart of raw mass in $`[51/100,c]`$ (`THM_W78C_REGIME1_CHART`, `AUDITED`). Missing: excluding that chart.
- `OPEN_W78B_POLY_SUPERCRITICAL_COVER`: can a polynomial-height almost cover have $`\limsup m_{\mathrm{eff}}>1504/1000`$? Known: at or below that cutoff, almost-covering sublists of size $`\ge(1/2-o(1))N`$ lie on grids of length $`NT_k`$ (`THM_W78B_POLY_HEIGHT_DICHOTOMY`, `AUDITED`); bounded-rank tight mass $`1/2\le c\le94/125+d`$ gives a single-grid subcover of relative size $`\ge211/400`$ (`THM_W81B_ALL_RANK_SWEEP`, `AUDITED`); almost covers within $`o(N)`$ of a full injective rank-two box are within $`o(N)`$ of $`g[1,N]`$ (`THM_W82B_FULL_RANK_TWO`, `AUDITED`). Missing: general supercritical sequences.
- `OPEN_ADELIC_JOINING`: must one positive-mass chart of an arbitrary-height almost cover have zero miss alone? Known: independent charts of finite total mass cover a gate only through one heavy chart (`THM_W77D_SHEPP`, `AUDITED`); if the overlap of the arcs at a fixed fraction of the radius also tends to zero, some sublist on one grid of length $`O(N)`$ is an almost cover (`THM_S10_HEIGHT_CAP`, `AUDITED`); if the progression-tight part has limiting size $`cN`$ and positive limiting miss $`P`$, then $`c<1/2`$ and $`4c-1\le(1-P)^2`$ (`THM_W80D_PARTIAL_SWEEP`, `AUDITED`). Missing: how the sparse remainder depends on the charts, including `OPEN_W82C_RESIDUAL_COUNT_JOIN`.
- `OPEN_W35A_DIL_EXISTENCE`: does a dilation-invariant unit-interval covering process exist at finite intensity $`m`$? Known: $`m>16049/10000`$ (`THM_W41D_DIL_BOUND`, `DOUBLE_AUDITED`); a unit-window multiplicity bound $`B\le4`$ is impossible (`THM_W35A_BOUNDED_MULT`, `AUDITED`); covering at finite intensity is equivalent to voids tending to zero at bounded intensity (`THM_W77D_VOID_GAP`, `AUDITED`). Missing: existence or exclusion at any finite $`m`$ above that bound, in particular $`m<2`$.

**Flagship questions now answered.** `OPEN_W78B_GRID_CLOSURES` and `OPEN_W79B_GRID_ASSEMBLY` asked what the ordinary one-list route still needed. `THM_W80B_GRID_INPUT_COMPLETE` (`AUDITED`) proves `THM_GRID_INPUT` (`AUDITED`) on that route, and `THM_W80B_PRIME_PATH_GRAPH` (`AUDITED`) covers the branch-parity and prime-path graphs. Not covered: the weighted completion of the archived argument, whose Poisson estimate fails (`BARRIER_W78B_WEIGHTED_POISSON`, `AUDITED`).

**Other open questions.** `python3 native/query_graph.py --topics` lists the broad ones, and `--topic ID --open` lists what is filed under one of them. Fully answered questions are marked superseded and left out. A listed question can still be partly answered, so read the newest theorems under it before working on it.

**Safe to say.** "A Lean-verified proof that $`L(V)>0.5275/k`$ for all $`k\ge2`$, the largest explicit constant we are aware of, following Hu–Jing." "A Lean-verified proof that large pairwise coprime sets clear $`c/k`$ for every $`c<3/4`$." "A catalogue of proved obstructions to several proof strategies."

**Do not say.** "First constant-factor improvement over Tao." "LRC proved for coprime speeds" (asymptotic and AI-audited only). "$`0.5355/k`$" or "$`0.53565/k`$" as established. "Stability past $`2N`$" without the height range and Peng's priority. Anything as human-reviewed. "New" results as priority claims.

**Actions.**

1. Audit `INPUT_TWELVE_SPEEDS`, which older proofs still cite.
2. Send Theorem A, Result B and Result E to a human number theorist.
3. Search the cubature and probability literature for the `unknown` cards, and compare the first-arrival cards with the works named in Section 9.

## Preprints and registry

All seven manuscripts are AI-assisted, unrefereed and awaiting independent human review. The earlier four are [phase diagram](paper/phase-diagram/paper.pdf), [Sidon and short relations](paper/sidon-triples/paper.pdf), [shifts and defects](paper/defect-shifts/paper.pdf) and [the 5.5 percent gain](gain55-preprint/gain55.pdf).

Three further manuscripts have Lean 4 proofs of selected results. The [verification map](native/Lean-claims.md) records the scope and omissions for each.

1. [The Fourier degree of slab-avoiding tests on the torus](paper/fourier-degree-theta-m-over-log-m/manuscript.tex)
2. [Uniform separation for runners with a free common shift](paper/uniform-free-shift-separation/manuscript.tex)
3. [How late can the first lonely time be?](paper/rifford-first-arrival/manuscript.tex)

Palomar has registered `rank-three` (PALOMAR-2026-12-19-000264), `gain55` (PALOMAR-2026-12-21-000093), `uniform-count` (PALOMAR-2026-12-22-000003) and `defect-shifts` (PALOMAR-2026-12-24-000156).

The Palomar registration for `uniform-free-shift` is live as [PALOMAR-2026-12-25-000152](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000152&version=1).

In `manthedan/lonely-runner-formal`, `fourier-degree-threshold` ([`cfd06788`](https://github.com/manthedan/lonely-runner-formal/commit/cfd06788)) and `rifford-first-arrival` ([`873f853b`](https://github.com/manthedan/lonely-runner-formal/commit/873f853b)) both passed hosted Palomar preflight and editorial review with 0 blockers and 0 warnings. Registration consent has been submitted for both, and both registrations are queued.

## References

- T. Tao, *Some remarks on the lonely runner conjecture*, Contrib. Discrete Math. 13 (2018).
- X. Hu, Y. Jing, [arXiv:2610.23790](https://arxiv.org/abs/2610.23790). B. Bedert, [arXiv:2511.16636](https://arxiv.org/abs/2511.16636). F. Peng, [arXiv:2612.20846](https://arxiv.org/abs/2612.20846).
- A. Uyar, [doi:10.5281/zenodo.24852175](https://doi.org/10.5281/zenodo.24852175). M. Blanco, F. Criado, F. Santos, [arXiv:2603.24784](https://arxiv.org/abs/2603.24784).
- Full ledger: `native/literature.yaml`. Lean package: `manthedan/lonely-runner-formal/gain55`, [10.5281/zenodo.25406094](https://doi.org/10.5281/zenodo.25406094).
