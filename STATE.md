# State of the Lonely Runner project

*Draft, 26 December 2026, through Wave 82D and selected results from External Sprints 1–2, 4 and 6–8. There are 1435 claim cards in `native/claims.jsonl`, 1005 objects/counterexamples in `native/objects.yaml` and 299 replay folders in `native/replays/`. The Lean audit of Section 9 used `manthedan/lonely-runner` @ `40c60fd2` and `lonely-runner-formal` @ `d4190ee`.*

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
| `AUDITED` | AI cross-audit, not promoted further. | 842 |
| `LITERATURE` | Published peer-reviewed external theorem (`INPUT_SZEMEREDI`, `INPUT_FIVE_SPEEDS`). Proof not checked here. | 2 |
| `PROVED_UNAUDITED` | Written proof awaiting audit clearance. | 15 |
| `DRAFT_MAIN_REPO` | Older prose draft, never audited in this system. | 18 |
| `DRAFT_REPLAYED` | Finite computations rerun, argument not audited. | 1 |

The other cards are 136 cards marked `OPEN` and 92 falsified claims.

**What `DOUBLE_AUDITED` records.** A card's audit record promoted it after a second AI review. In the companion bundles checked for this definition (Waves 53B, 55A, 55G, 59C, 59D, 59H, 61F), two AI reviewer runs accepted the result, usually from two different models, with amendments recorded there. Waves 59H and 61F say the original second-review text was not preserved. Two limits apply.

- The tier is not a count of reviewers. Many Wave 61–64 results accepted by two cross-provider reviewers are recorded as `AUDITED` (for example `THM_W60C_EFFECTIVE_MARGIN` and `THM_W64A_UNRESTRICTED`).
- On older cards the record is often not on the card: 241 of the 319 `source` fields do not mention an audit. Those histories were not re-verified for this document.

**A tier is local.** Following `depends_on` transitively over all 1435 cards, **16 of 319** `DOUBLE_AUDITED` and **23 of 842** `AUDITED` cards rest on a `PROVED_UNAUDITED` or `DRAFT_*` ancestor. Overall: `unconditional=1134`, `conditional=73`, `conditional_audited=39`, `invalid=0`. An empty `depends_on` counts as unconditional only because nothing is listed, and validation cannot find a dependency that the card text never mentions.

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
- **All $`C`$.** `OPEN_CASE1_ALL_CN` is open. `THM_SMALL_DOUBLING_REDUCTION` shows bounded-height stability is equivalent to stability for small-doubling sets of any height.

## 7. Unbounded height, one gap, barriers and recent waves

**D (Wall 3).** `THM_CLOCK_REMOVAL` and `THM_SPARSE_MEDIAN` give necessary conditions on a hypothetical counterexample, not lower bounds on $`L`$. `THM_W37A_BURST_BRIDGE` and `THM_W37A_CLOCK_BURST` give $`L>1/N`$ for grid-sparse sets of any height under a burst condition. `THM_TIGHT_DILATIONS` and `THM_RATIONAL_DILATIONS` stay conditional on `INPUT_TWELVE_SPEEDS`. In the abstract covering model, current bounds on intensity sit near $`1.6`$ (Wave 32A: $`m>19/12`$), and the target is to rule out $`m<2`$.

**E.** With $`S`$ the $`r\approx0.51834(k+1)`$ smallest speeds, a factor $`4.052\times10^{18}\,\Theta(k)=k^{o(1)}`$ between the next speed and $`\max S`$ implies strict LRC. It cannot give an $`O(1)`$ gap.

**F. Barriers.**

1. Certificates with interactions among at most two runners stop at $`1/(2(k-1))`$; any LRC proof of this form needs three-way interactions (Wave 29B).
2. Radial or bounded-eccentricity Cohn–Elkies tests cannot certify even $`L(\{1,\dots,k\})>0`$ for $`k\ge7`$ (Wave 29B).
3. No argument valid for all starting positions proves LRC for $`k\ge5`$: $`L_{\mathrm{shift}}(\{1..5\})=15/94`$. This replays Blanco–Criado–Santos (arXiv:2603.24784).
4. Starts in $`\{0,1/2\}`$ already break $`k=6`$ (clearance $`3/22`$), so time-reversal symmetry alone is not enough (Wave 31A).
5. Determinant, Minkowski and Gaussian-mass cutoffs are matched by lattice families (Waves 26B, 29A; two cards have unaudited ancestors).
6. Two hit-count moments give no constant-factor gain over $`1/(2k)`$ (`BARRIER_W23B_ALLV_AMPLIFY`).

**G, H (Waves 36–48).** Random speeds have $`L=\Theta(\min\{1,\log M/k\})`$ for $`M\ge2k`$, at height about $`k^\alpha`$ the constant $`\max\{\frac43,\frac{\alpha+1}2\}\frac{\log k}{k}`$ with a transition at $`\alpha=5/3`$, and an $`O_{\Pr}(1/k)`$ window. Perarnau–Serra: translation stability (`THM_W45D_SPARSE`), lacunary windows (`THM_W43C_WINDOWS`), Bohr equation (23) (`THM_W44C_BOHR`), and Sidon/$`B_h`$ results. Waves 48A/B prove the half-start value $`1/(k+1)`$ on consecutive speeds (`THM_W48A_HALF_CONSECUTIVE`) and, for $`B_h`$ sets with $`h\ge k^\varepsilon`$, that $`kL\to\infty`$. Wall 4 adds defect-1/2 residue survival and signed ternary Fourier criteria (Waves 39B, 44D); the two-defect fold is falsified and `OPEN_W39B_DEFECT_NUMBER` remains open. Wave 51 restored ten dependency edges and refuted $`\inf k\bar L=32/99`$ (`FALSE_W51_MEAN_32_99`).

### Waves 52–53

16 audited theorems and barriers: lifts at $`q=6,8`$ without speed bound; the corrected replacement rule giving $`\limsup c_k\le2888791/2916000`$ (improves Fang); Sidon cut exceptions; marked dilation models.

### Waves 54–55

22 audited theorems and barriers. All five-speed half starts survive at $`1/6`$, even with one phase change. Case 1 excluded through $`2+1/2048`$ (later extended). The Wave 55G audit clears the last local inputs to the polynomial-height majority theorem.

### Waves 56–57

$`S_5=95/66`$ unattained (`THM_W56A_FIVE`). Positive miss probability under retained-band control (eight separated blocks exceed $`1/k`$). Six speeds with one nonzero start reach $`1/7`$, five with two reach $`1/6`$. `OPEN_W54A_CROSSING` resolved: $`\min k\Gamma>1`$ for each $`k`$. Conditional Poisson decomposition under prime dilation invariance.

### Waves 58–59

$`S_6=55/42`$ unattained (`THM_W58C_SIX`); arithmetic progressions cannot force late arrival (`BARRIER_W58C_AP`). Uniform gap $`\inf_{k\ge3}a_k>1`$ (`THM_W58D_UNIFORM_SEPARATION`). All large square-order Singer lifts clear $`1/k`$ strictly (`THM_W58B_SQUARE`). Seven speeds with one arbitrary start reach $`1/8`$ (`THM_W58E_ONE_SEVEN`).

### Waves 60–61

Earlier free-shift bounds (since sharpened in Result J): an explicit margin and $`101/100\le a_6\le48/35`$. Singer numerators have $`O_C(k\log k)`$ exceptional cuts (`THM_W60B_NUMERATORS`). A degree-111 test at 226 coordinates refutes part (2) of `OPEN_W20B_HIGHER_DEGREE_RESIDUAL` (`THM_HARMONIC_TAPER`, `THM_WEIGHTED_SPARSE_EXTENSION`). Six speeds with four zero, one half and one arbitrary start reach $`1/7`$. `BARRIER_W60C_UNALIGNED` stays `PROVED_UNAUDITED`.

### Wave 62

17 audited results with clean dependencies. Six speeds with two arbitrary starts reach $`1/7`$ (`THM_W62C_TWO_SIX`). Hyperplane cubature and sparse affine cores (`THM_W62A_CUBATURE`, `THM_W62A_AFFINE_CORE`), local $`B_h`$ sums (`THM_W62D_LOCAL_SUMS`), majority concentration for late arrival (`THM_W62G_CONCENTRATION`), finite decision for fixed-residue shifted lifts (`THM_W62H_FINITE`), Sidon cut bounds (`THM_W62I_CUTS`), and `THM_W62E_TRANSFER` (Section 6).

### Wave 64

7 audited results with clean dependencies and one new question. Weighted signs give positive hyperplane cubature, closing the logarithmic degree gap (`THM_W64A_WEIGHTED_SIGNS`, Result K; `OPEN_W62D_DEGREE_GAP` now asks for the leading constant). Vanishing uncovered density forces contact concentration (`THM_W64B_CONTACT_CHAINS`), while time-domain reductions have limits (`BARRIER_W64B_TIME_DOMAIN`). Dispersion forces early arrival (`THM_W64C_DISPERSION`, `BARRIER_W64C_DENSITY`). For seven speeds with ratio $`\le32`$ the first-arrival supremum is $`26433/17672`$ (`THM_W64C_SEVEN`; `OPEN_W64C_TAIL`).

### Wave 65D

For six distinct offsets the global free-shift minimum is $`a_6=48/35`$, attained exactly by arithmetic progressions (`THM_W65D_SIX_EXACT`). The [proof](native/replays/wave65d/blueprint.md) uses collision times and a residue tree to classify every integer set with $`6\Gamma<24/17`$ without a diameter cutoff. For $`3\le k\le6`$, the least largest-gap value off a line equals $`w_{k-1}`$ (`THM_W65D_NONCOLLINEAR`).

`THM_W65D_COLOUR_TYPES` proves attainment for all six residue types modulo 3 and determines four minima. The values for (4,2) and (4,1,1) remain open (`OPEN_W65D_COLOUR_MINIMA`), as does the noncollinear bound for $`k\ge7`$ (`OPEN_W65D_NONCOLLINEAR_SEVEN`). The [audit report](native/replays/wave65d/audit_report.md) records the three revisions. Run `python3 native/reproduce_all.py --wave wave65d` for the isolated replay.

### Wave 66A–66F

The general LRC sprint adds 15 audited results with clean dependencies and five open questions. A Google language model reviewed A, B, E and F. An OpenAI language model reviewed C and D in a second pass. The general zero-phase problem remains open.

- [66A](native/replays/wave66a/blueprint.md) shows that for fixed $`0<\varepsilon<1`$ and large $`N=k+1`$, any set with $`L(V)\le1/N`$ needs $`\Omega_\varepsilon(N/\log N)`$ dilates of $`[1,\lfloor(1-\varepsilon)N\rfloor]`$ to cover it.
- [66B](native/replays/wave66b/blueprint.md) bounds inclusion-minimal blockers on $`[1,CN-1]`$ by $`3C-2`$, sharply for $`N\ge8C`$. At $`C=3,N=13`$ the fractional cover costs less than 12 while the integral minimum is 13. Stability remains open.
- [66C](native/replays/wave66c/blueprint.md) gives strict LRC for primitive sets when more than $`(3k-1)/4`$ speeds have maximal 2-adic valuation. For fixed nonempty even sector $`E`$, the infimum over finite odd sectors is the reciprocal of the least positive even integer dividing no member of $`E`$.
- [66D](native/replays/wave66d/blueprint.md) proves strict LRC for $`k\ge4`$ speeds in $`\bigcup_{d\mid q}d[1,\lfloor(k+1)/4\rfloor]`$ when $`2\le q<(k+1)/2`$. A family with a tail of large primes defeats several bounds based on a single modulus.
- [66E](native/replays/wave66e/blueprint.md) proves zero-phase LRC for eight speeds when none is divisible by 32 after gcd normalization. The same condition allows one arbitrary start. Further divisibility tests treat selected half starts for seven through ten speeds.
- [66F](native/replays/wave66f/blueprint.md) proves LRC for $`k\ge15`$ and height at most $`20k`$ when all edits to $`g[1,N]`$ ($`N\ge k`$, $`g\in\{2,4,6,12\}`$) share one core after removing factors of 2, 3, 5 and 7. Edits across cores remain open.

### Wave 67A–67E

An OpenAI language model reviewed all five bundles, including a second pass on 67E. The graph adds 12 audited results with unconditional dependencies and six open questions. General LRC remains open.

- [67A](native/replays/wave67a/blueprint.md) gives a finite test for fixed families of affine grids with residue restrictions. A gap forces $`\Omega(N/\log N)`$ grids when $`L(V)\le1/N`$. Otherwise polylogarithmically many grids cover the consecutive set.
- [67B](native/replays/wave67b/blueprint.md) generates minimal blockers at $`C=3`$ from 25 potentially overlapping Farey types. At $`N=13`$, the pitch-two bound rounds up to 11 against an integral minimum of 13. A six-row cut excludes every pitch-two optimum.
- [67C](native/replays/wave67c/blueprint.md) proves strict LRC for $`k\ge4`$ when more than half the speeds have maximal 2-adic valuation. Exactly half suffices when $`k`$ is a power of two.
- [67D](native/replays/wave67d/blueprint.md) exhibits strict clearance where every admissible prefix average exceeds one. Translated windows certify clearance for selected cubic-height families even when every denominator through $`k+1`$ divides a speed.
- [67E](native/replays/wave67e/blueprint.md) shows that failure at $`k\ge15`$ and height at most $`20k`$ requires linearly many distinct hole cores in each Wave 66F seed. It also characterizes equality for simultaneous top-interval replacements and reduces eight speeds with one half start and seven with two to finite cases.

### Wave 68A–68E

All 11 new AI-audited results have unconditional dependencies in the graph. Five new questions remain open.

- [68A](native/replays/wave68a/blueprint.md) gives a mass-12 point surviving every first-round Chvátal–Gomory cut at $`N=13`$, where the integral minimum is 13. A five-cycle packing raises the asymptotic lower bound for first-closure mass above $`3N/4`$.
- [68B](native/replays/wave68b/blueprint.md) proves strict LRC for even $`k\ge16`$ when the two highest adjacent 2-adic levels carry a majority. It also covers part of the odd range and characterizes feasibility of uniform slack in periodic transport.
- [68C](native/replays/wave68c/blueprint.md) resolves `OPEN_W67D_MIXED_BAND`, retained under its original graph status. For sufficiently large $`k`$, completing the integers in $`(k/4,k/2]`$ to $`k`$ speeds arbitrarily in $`[M,2M]`$ with $`M\ge k+1`$ gives a uniform positive measure of strict clearance times.
- [68D](native/replays/wave68d/blueprint.md) proves clearance of at least $`1/8`$ for seven speeds with five zero starts, one half start and one arbitrary start. This settles the seven-speed part of `OPEN_W67E_FINITE_DEFECT`. Wave 69D treats the eight-speed case.
- [68E](native/replays/wave68e/blueprint.md) uses missing orders near $`2(k+1)`$ to constrain affine grid covers. At height at most $`20k`$, strict failure for large $`k`$ requires a smooth seed longer than $`(2+\varepsilon)(k+1)`$ under the per-core budgets. The finite replay proves LRC for $`15\le k\le45`$ with core 1 fixed and the four specified seed steps.

### Wave 69A–69E

All 13 new AI-audited results have unconditional dependencies in the graph. Five new questions remain open.

- [69A](native/blueprints/wave69a.md) determines the first Chvátal–Gomory round forcing mass above $`N-1`$ on speeds below $`3N`$ for $`8\le N\le13`$. At $`N=13`$ the second round forces at least $`913/76`$, while the first admits mass 12.
- [69B](native/blueprints/wave69b.md) completes the odd case of the two-level majority theorem for $`k\ge16`$. With three protected levels, nine outside speeds are necessary and sufficient to cover the directed samples for $`16\le k\le20`$.
- [69C](native/blueprints/wave69c.md) gives uniform positive measure of strict clearance for sufficiently large $`N=k+1`$ with up to $`39N/50`$ speeds in $`[M,2M]`$, $`M\ge N`$, and the rest in $`[cN,CN]`$ for fixed $`0<c\le1`$ and $`C\ge2`$. The sharp tail budget remains open.
- [69D](native/blueprints/wave69d.md) proves clearance at least $`1/9`$ for eight distinct positive integer speeds with seven zero starts and one arbitrary start, settling the eight-speed part of `OPEN_W67E_FINITE_DEFECT`.
- [69E](native/blueprints/wave69e.md) shows that under strict failure, any fixed number of dilates of $`[2n]`$ misses $`\Omega(n/\log n)`$ speeds for $`n=k+1`$. It also proves LRC for simultaneous smooth-core edits under height, divisibility and divisor-closure conditions.

### Wave 70A–70E

All ten new AI-audited results have unconditional dependencies in the graph. Five new questions remain open.

- [70A](native/blueprints/wave70a.md) determines the first Chvátal–Gomory round forcing mass above $`N-1`$ for speeds below $`4N`$ through $`N=9`$. The first case requiring two rounds is $`N=8`$, where the second round forces mass at least $`43/6`$.
- [70B](native/blueprints/wave70b.md) proves strict LRC for a strict majority in the top three 2-adic levels for odd $`17\le k\le32767`$, except possibly $`k=2B+3`$ for powers of two $`B`$. It also classifies the two patterns of nine outsiders that cover the directed samples at $`k=19,20`$. Continuous failure for arbitrary lifts remains open.
- [70C](native/blueprints/wave70c.md) balances endpoint losses and recoveries by numerator class. Under the Wave 69C mixed-band hypotheses this gives uniform positive measure of strict clearance with up to $`633N/800`$ speeds in $`[M,2M]`$. The projected contact equations alone admit witnesses at tail proportions $`13/16`$ and $`7/8`$.
- [70D](native/blueprints/wave70d.md) proves clearance at least $`1/9`$ for eight distinct positive integer speeds with six zero starts, one half start and one arbitrary start after a common time translation. This includes every pair of half starts.
- [70E](native/blueprints/wave70e.md) extends the $`\Omega(n/\log n)`$ bound on uncovered speeds under strict failure to families of dilates with a fixed majority margin on boundedly many steps and controlled growth in ratio height. It also proves LRC for smooth-core edits under local multiplier restrictions that allow violations of divisor closure.

### Wave 71A–71E

All ten new AI-audited results have unconditional dependencies in the graph. Of the six questions added in Wave 71, Wave 72D resolves `OPEN_W71D_EIGHT_LIGHTS`.

- [71A](native/blueprints/wave71a.md) proves that for speeds below $`3N`$, every first-round Chvátal–Gomory cover pays a linear penalty in excess mass plus distance from the 108-class profiles. For speeds below $`4N`$ at $`N=10`$, round two first forces mass above $`N-1`$.
- [71B](native/blueprints/wave71b.md) removes the height bound for $`k=2B+3`$ with $`B\ge16`$ a power of two. Together with Wave 70B this proves strict LRC for a strict majority in the top three 2-adic levels for every odd $`17\le k\le32767`$ except possibly 19.
- [71C](native/blueprints/wave71c.md) matches recovered endpoints to earlier losses. Under the Wave 69C mixed-band hypotheses, the tail proportion can reach $`321/400`$ at ratio two and $`3/4+1/20000`$ at every fixed ratio. A periodic mixture shows why the projected matching tests alone cannot exclude cost $`13/8`$.
- [71D](native/blueprints/wave71d.md) proves clearance at least $`1/10`$ for nine distinct positive integer speeds with one arbitrary start and eight zero starts unless exactly one primitive speed is divisible by 25. In a failing zero- or half-start corner that speed must be stationary and divisible by 125.
- [71E](native/blueprints/wave71e.md) bounds the number of speeds outside dense families of dilates from below by $`\Omega(n/\log n)`$ under strict failure, a fixed majority margin and restrictions on reduced numerators. It also proves LRC for edits satisfying the top-order tests and the allowance for speeds outside multiples of $`G`$, without per-core budgets or seed-length bounds.

### Wave 72A–72E

All ten new AI-audited theorems have unconditional dependencies in the graph. Five new questions remain open. The graph retains the original `OPEN` card for the question resolved by 72D.

- [72A](native/blueprints/wave72a.md) gives $`\limsup \gamma_0/N\le743/936`$ for speeds below $`3N`$. Every first-round cover pays a linear penalty in excess mass plus the discrepancy of clipped weights on residue intervals. The bound on excess mass alone remains open.
- [72B](native/blueprints/wave72b.md) shows that for a strict majority in the top three 2-adic levels, at most $`B^{o(1)}`$ odd values of $`k`$ per dyadic block $`2B<k+1\le4B`$ can cover all tested shells. In the two nine-outsider orbits at $`k=19,20`$, continuous failure requires at least eight speeds of valuation two or three.
- [72C](native/blueprints/wave72c.md) extends the Wave 69C mixed-band conclusions to tail proportions up to $`6009/8000`$ at every fixed ratio and $`1601/2000`$ at ratio $`5/2`$. The specific contact table `EX_W71C_MATCH` cannot arise from a covering packet law. Other tables at cost $`13/8`$ remain possible.
- [72D](native/blueprints/wave72d.md) resolves `OPEN_W71D_EIGHT_LIGHTS`. For any nine distinct positive integer speeds, eight zero starts and one arbitrary start, clearance reaches at least $`1/10`$. A grid of denominator $`10H`$ handles both remaining corners with stationary speed $`H`$ divisible by 125. The replay checks all 7,035 slope orbits.
- [72E](native/blueprints/wave72e.md) counts unions of divisibility events to handle shared denominators in dense grid families. Under the majority, load and resonance hypotheses, strict failure forces $`\Omega(n/\log n)`$ speeds outside the family. For edited grids meeting the extremal order tests, up to 15% of insertions may lie outside the multiples of $`G`$.

### Wave 73A–73E

The nine new AI-audited theorems and one AI-audited barrier have unconditional dependencies in the graph. Five new questions remain open.

- [73A](native/blueprints/wave73a.md) gives $`\limsup \gamma_0/N\le4457/5616`$ for speeds below $`3N`$. For odd $`N`$ with $`\varphi(N)/N`$ bounded away from zero, even near-optimal fractional covers have linear interval discrepancy. In four finite cases, deleting speed $`2N`$ forces $`\gamma_2>N-1`$.
- [73B](native/blueprints/wave73b.md) rules out both nine-outsider orbits at $`k=19,20`$ by testing through denominator 1024. A strict majority in the top three 2-adic levels gives strict clearance for every even $`k\ge16`$ and every odd $`17\le k\le2^{33}-1`$. The replay checks 1,193 terminal certificates and leaves 117 possible cells at depth 32 for larger odd sizes.
- [73C](native/blueprints/wave73c.md) extends the mixed-band conclusions to tail proportions through $`15053/20000`$ uniformly, $`101/125`$ at ratio two and $`397/500`$ at ratio three. Projected contact tables pass the incidence tests at costs $`13/8`$ and $`8/5`$ respectively. Wave 74C excludes stationary covers realizing these two tables.
- [73D](native/blueprints/wave73d.md) proves $`L(V;e_i/2+\alpha e_j)\ge1/10`$ for any nine distinct positive integer speeds, distinct indices $`i,j`$ and real $`\alpha`$, without height or divisibility restrictions. The quinary argument settles the two-half corner. Wave 72D and the one-coordinate fold give the arbitrary second start.
- [73E](native/blueprints/wave73e.md) uses shared-center energy to extend the $`\Omega(n/\log n)`$ outsider bound to dispersed loads under the new partition tests. For edits through height $`20k`$ satisfying the order tests, up to 20% of insertions may lie outside multiples of $`G`$, or 25% for $`G=4`$.

### Wave 74A–74E

All nine new AI-audited theorems have unconditional dependencies in the graph. Five new questions remain open. The graph retains the original `OPEN_W73B_ODD_TAIL` card resolved by 74B.

- [74A](native/blueprints/wave74a.md) gives $`\limsup \gamma_0/N\le746741/940992`$ for speeds below $`3N`$. For odd $`N`$ with $`\varphi(N)/N`$ bounded away from zero, near-optimal covers have linear discrepancy in both profile tests. At $`(3,13)`$ a first-round cover has mass $`215/18`$. The four unrestricted second-round crossings remain open.
- [74B](native/blueprints/wave74b.md) excludes all 117 surviving cells from Wave 73B by tracking periodic endpoint phases. For every $`k\ge16`$, if more than half the speeds have 2-adic valuation within two of the maximum, then $`L(V)>1/(k+1)`$.
- [74C](native/blueprints/wave74c.md) extends the uniform mixed-band tail proportion to $`15061/20000`$. Consecutive gaps and marked windows rule out stationary lifts of the first two tables in `EX_W73C_COUPLED`. Wave 75C excludes the third table.
- [74D](native/blueprints/wave74d.md) reduces possible failures of $`1/11`$ clearance for ten speeds with one arbitrary start to primitive sets of maximum at most 15,487,963,315,898 with exactly one or two multiples of 25 and at least seven units modulo 11. Wave 75D excludes the case of two multiples. The unrestricted case remains open.
- [74E](native/blueprints/wave74e.md) forces linearly many speeds outside a grid family under the compact coverage and majority hypotheses. For edits through height $`20k`$, up to $`6/17`$ of insertions may lie outside multiples of $`G\in\{2,4,6,12\}`$ when all holes count. A separate test for $`G=2`$ removes several score requirements.

### Wave 75A–75E

All nine new AI-audited theorems have unconditional dependencies in the graph. Five new questions remain open. The unrestricted order question stays under `OPEN_W74E_COMPACT_LOADS`.

- [75A](native/blueprints/wave75a.md) forces 27 positive coordinates for every second-round cover of mass at most ten at $`(C,N)=(4,11)`$. It gives $`\gamma_1(13)\le859/72`$ at $`C=3`$ and $`\limsup\gamma_0/N\le3360235/4234464`$. The unrestricted gap between ranks zero and one remains open.
- [75B](native/blueprints/wave75b.md) proves $`L(V)>1/(k+1)`$ for $`k\ge2056`$ if at least $`\lceil k/2\rceil+2`$ speeds lie in the top four 2-adic levels. With only a strict majority, at most $`B^{o(1)}`$ sizes per dyadic block $`2B<k+1\le4B`$ remain possible exceptions.
- [75C](native/blueprints/wave75c.md) tracks successive contacts to exclude a stationary lift of the maximizing ratio-two table in `EX_W73C_COUPLED`. The mixed-band tail proportions reach $`809/1000`$ at ratio two and $`159/200`$ at ratio three.
- [75D](native/blueprints/wave75d.md) rules out two multiples of 25 in the ten-speed reduction. At a failing corner the sole multiple of 25 must have zero start and be divisible by 125. The case of nine remaining speeds is open.
- [75E](native/blueprints/wave75e.md) proves a sharp worst-case uncovered count of order $`n/\log(2M)`$ for fixed apertures and $`1\le M\le cn/\log n`$ grids. For edits of multiples of 12 through height $`20(n-1)`$, clearance $`1/n`$ holds for large $`n`$ with at most $`n/25`$ holes regardless of insertion type. Two further ranges allow more holes under restrictions on insertions.

### Wave 76A–76E

The eight new AI-audited theorems and two AI-audited barriers have unconditional dependencies in the graph. One new question remains open.

- [76A](native/blueprints/wave76a.md) proves strict unshifted clearance $`L(V)>1/(k+1)`$ for every $`k\ge3`$ when more than half the speeds have maximal 3-adic valuation. At $`k=7`$ four ternary shells always suffice and three can fail.
- [76B](native/blueprints/wave76b.md) forces mass at least $`1/360`$ in $`(1,13/8)`$ for actual Case 1 profiles at $`C=9/4`$. With support above one confined to $`(7/4,2)`$, full even marks and a fixed admissible odd mask, the combined strip and four-direction tests cost at least $`9/8`$. Each test separately admits a profile of mass below one.
- [76C](native/blueprints/wave76c.md) clears any fixed number of full lower grids simultaneously with a fast tail on a uniformly positive measure of times for large $`N`$. The earlier tail proportions still apply, even when the tail touches the highest grid.
- [76D](native/blueprints/wave76d.md) forces the unique multiple of 25 in a failing ten-speed corner to be divisible by 15,125. No eight other speeds can agree up to sign modulo 125. `OPEN_W76D_DEEP_ORBITS` asks whether all nine remaining powers of eleven can be excluded.
- [76E](native/blueprints/wave76e.md) shows that either unrestricted outsider bound in `OPEN_W74E_COMPACT_LOADS` is equivalent to asymptotic clearance for the designated grid majority with arbitrary complement. A three-gate example preserves the separate rescaled laws and pair moments but violates joint dilation on a gate void and a fringe hit.

### Wave 77A–77E

All 21 new AI-audited results have unconditional dependencies in the graph. Three new questions remain open. The grid proof `THM_W77E_GRID` is unaudited and the separate proof of `THM_GRID_INPUT` was audited in Wave 80B.

- [77A](native/blueprints/wave77a.md) replaces the twelve-speed premise for the dilation and finite atlas conclusions with a ten-speed estimate of $`4/69`$. The block scores alone admit positive-miss examples. `OPEN_W77A_HIGHER_INTERACTIONS` asks how actual gate coverage restricts them.
- [77B](native/blueprints/wave77b.md) gives the conditional fiber law for separated blocks. For aligned three-term progressions every conditional single and pair moment tends to its Poisson value while the clearance deficit tends to $`p_G(2/N^2)(1-4/N)>0`$ for $`N`$ at least six.
- [77C](native/blueprints/wave77c.md) bounds exceptional sizes for strict clearance uniformly across prime valuation bands. `OPEN_W77C_SUBLATTICE` retains the unrestricted majority question.
- [77D](native/blueprints/wave77d.md) proves that independent charts of finite total mass cover only if one covers alone. `OPEN_W77D_COUNT_JOIN` asks whether coupling a dilation-invariant remainder count to chart miss forces cost above $`16049/10000`$.
- [77E](native/blueprints/wave77e.md) clears `THM_STRUCT_DUAL_FREIMAN`, `BARRIER_LOW_DET_NOT_ADDITIVE` and `THM_DENSE_GRAPH_INPUT`. For actual runner sets, small pair energy gives an all-size improvement past $`3/4`$ via Palm and an asymptotic implication at $`94/125`$.

### Wave 78A–78C

Gemini Helium xhigh authored the bundles. After the Codex gpt-6.2-sol xhigh review, 15 results are AI-audited, one proof remains unaudited and four questions remain open. Three audited results retain conditional dependencies through the twelve-speed input.

- [78A](native/blueprints/wave78a.md) reduces independent-bit coverage to the Boolean core. The mass floor for general marked charts remains open. The marginal-repair barrier and rough-conductor bounds are conditional.
- [78B](native/blueprints/wave78b.md) establishes the prime-modulus planar sieve and a polynomial-height dichotomy at effective intensity 1.504. The ordinary spectrum lemma remains unaudited and Wave 80B proves `THM_GRID_INPUT` via the label cut. The weighted Poisson estimate fails.
- [78C](native/blueprints/wave78c.md) gives a unique tight covering chart for hypothetical failures at fixed $`c\le94/125`$ and classifies the remaining exact-LRC cases. The finite-atlas refinement is conditional. The Master Reduction leaves both the tight-chart and remainder questions open.

### Wave 79A–79D

After Sol’s AI review and revisions, all 18 new theorems and barriers are `AUDITED` with unconditional dependencies in the graph. Of the three questions added here, Wave 80B resolves the grid assembly.

- [79A](native/blueprints/wave79a.md) forces more than 0.1960 mass outside each half-length primitive ray under zero miss. The conductor bound exceeds 0.5427 for at most six distinct primes under the stated layer hypotheses. A uniform floor outside the fixed screens remains open.
- [79B](native/blueprints/wave79b.md) proves the rough-composite planar sieve, direction concentration and the ordinary spectrum estimate with a label cut. Wave 80B completes the downstream assembly.
- [79C](native/blueprints/wave79c.md) characterizes count coupling and excludes the Haar-averaged planar lattice with interval section at 1.6049. The remaining count laws and their connection to the effective-cover argument still require proof.
- [79D](native/blueprints/wave79d.md) uses a joint affine action to test simultaneous chart avoidance. Recurrent bursts alone do not guarantee that a single profinite mark can encode every division decision.

### Wave 79E and Waves 80A–80D

Sol’s AI review cleared 19 new theorems and barriers. Four new questions remain open. Wave 80B received an unconditional acceptance without revisions and explicit approval to promote `THM_GRID_INPUT`.

- [79E](native/blueprints/wave79e.md) forces middle mass at least $`1/1600`$ at $`C=7/3`$ and excludes parity-only four-band Case 1 profiles at $`C=9/4`$. General unit tiling remains open.
- [80A](native/blueprints/wave80a.md) forces mass above 0.5375 under zero miss when $`s_1(\rho)\ge99/200`$. A uniform floor outside the conductor screens remains open.
- [80B](native/blueprints/wave80b.md) closes `OPEN_W79B_GRID_ASSEMBLY` via `THM_W80B_GRID_INPUT_COMPLETE`, now the sole dependency of `THM_GRID_INPUT`. The historical question retains its `OPEN` card and therefore still appears in the generated index. The separate prime-path extension is also audited.
- [80C](native/blueprints/wave80c.md) proves contiguous support and excludes two independent identical adelic lattice copies at 1.6049 in dimensions above two for bounded measurable sections and in dimension two for the default interval. Residual count-law exclusion and realization of the globally elected count both remain open.
- [80D](native/blueprints/wave80d.md) bounds the chart proportion without speed bands in branch IIb-2. For fixed bands, completion by a single mark has a sharp intensity cost. Whether almost coverage forces zero splits remains open.

### Waves 81A–81D

Sol’s AI reviews cleared 15 theorems and barriers after revisions, including a second pass on 81C. Three new questions remain open.

- [81A](native/blueprints/wave81a.md) forces mass above 0.5364 for zero-miss $`C\le3`$ charts with $`b=1`$ at every conductor. The taller unscreened case remains open in `OPEN_W81A_TALL_UNSCANNED_FLOOR`.
- [81B](native/blueprints/wave81b.md) gives a single-grid almost subcover of lower limiting relative size at least $`211/400`$ for polynomial-height almost covers with bounded-rank tight mass $`1/2\le c\le94/125+d`$, where $`d`$ is the internal ownership deficit fraction. The independent additive cylinder proof leaves the historical `THM_ADDITIVE_CYLINDER` at `DOUBLE_AUDITED`. The sparse sample question is `OPEN_W81B_POWER_SPARSE_SAMPLE`.
- [81C](native/blueprints/wave81c.md) excludes one adelic lattice copy in dimensions at least eight at threshold 1.6049. Under fourth-level transport and the budget, the $`B=4`$ mass cutoff is $`m<14244/10000`$ for unit lengths and $`m<14354/10000`$ for variable lengths with exact pairs. `OPEN_W81C_RESIDUAL_COUNT_JOIN` records the remaining count laws and realization gap.
- [81D](native/blueprints/wave81d.md) excludes heavy unit-height charts in IIb-2 under positive limiting translated-part miss, monotone total and even densities, and prime predecessor closure through 31 up to negligible exceptions. It also bounds completion cost by packet spread and proves a strict burst gap for sufficiently narrow bands.

### Wave 80E and Waves 82A–82D

Sol’s AI reviews cleared 19 theorems and barriers. Three new questions remain open.

- [80E](native/blueprints/wave80e.md) excludes 14 of 15 residue pairs and 6 of 20 triples modulo 6 for middle support at heights 9/4, 7/3 and 12/5. The exterior doubling bound reaches 12/5. The pair {1,5} and mixed profiles remain among the cases in `OPEN_W80E_S15_AND_MIXED`.
- [82A](native/blueprints/wave82a.md) combines two-line tests with the ray bound to force mass above 0.5365 for zero-miss charts with $`b=1`$ through height 17/5 at every conductor. Taller candidates remain in `OPEN_W82A_TALL_UNSCANNED_FLOOR`.
- [82B](native/blueprints/wave82b.md) shows that polynomial-height almost covers agreeing up to $`o(N)`$ speeds with a full proper symmetric rank-two box with growing sides agree up to $`o(N)`$ speeds with one dilated initial interval. The sparse sample existence question remains open.
- [82C](native/blueprints/wave82c.md) excludes one adelic lattice copy in dimensions at least six at threshold 1.6049. `OPEN_W82C_RESIDUAL_COUNT_JOIN` retains windows in dimensions three through five and the realization problem.
- [82D](native/blueprints/wave82d.md) extends the heavy chart exclusion through height 201/200 under positive translated-part miss, predecessor closure through prime 31 up to negligible exceptions and two prefix comparisons. [81D](native/blueprints/wave81d.md) Step 9 now takes both residues odd, so odd cell indices give even differences.

### External Sprints 1–2

These 11 packages add 16 AI-audited theorems and two falsified claims. Here $`n`$ counts all runners and the speed ceiling is $`H=\lfloor9n/4\rfloor`$ unless stated otherwise.

- **Strict clearance.** For $`n-1`$ distinct positive integer speeds, let $`a,b`$ count missing labels in $`[1,n/2]`$ and $`(n/2,n]`$. For $`n\ge3`$ and $`a\ge499b`$, the [strict window proof](native/blueprints/sprint2_clearance.md) gives at least $`M=\max(1,(a-499b)^2/12000000)`$ reduced fractions of denominator strictly between $`n`$ and $`3n`$ with clearance above $`1/n`$, and $`p_n(V)\ge M^2/(40an^3)`$. The [ordinary packing proof](native/blueprints/sprint2_ranges.md) supplies the analytic bounds. [Parity and mixed packing](native/blueprints/sprint2_packing.md) includes counterexamples to requiring every row to meet a lower-half omission or requiring one uniform choice.
- **Structure away from the grids.** For lists of size at most $`n+o(n)`$ a fixed linear distance from both grids, [four populations](native/blueprints/sprint2_mixed.md) must each have linear size if the ordinary and shifted tests miss only $`o(n^2)`$ indices. The proof combines the [first grid gap](native/blueprints/sprint2_high.md), [paired upper omissions](native/blueprints/sprint2_exterior.md), [modulo-four count](native/blueprints/sprint2_four.md), [even omissions](native/blueprints/sprint2_even.md) and [odd interior speeds and second grid gap](native/blueprints/sprint2_odd.md).
- **Alternative tests.** The [parity proof](native/blueprints/sprint_astra_parity.md) is accompanied by an [ordinary-fraction reformulation](native/replays/sprint_astra_parity/triangle.md) for $`2n\le H\le18n/7`$. The [stationary profile](native/blueprints/sprint_stationary.md) and [six-step counting proof](native/replays/sprint_stationary/elementary.md) exclude sublinear periods across the full window. The [periodic margin](native/replays/sprint_stationary/periods.md) also allows translations, dilations and sparse edits.

### External Sprints 4, 6, 7 and 8

These 27 packages add 42 AI-audited theorems and 22 objects. The replays check finite computations and certificates. The analytic steps rely on the arguments in the blueprints.

**Two replacements at arbitrary heights.** [Sprint 8](native/blueprints/sprint8_outliers.md) proves `THM_S8_OUTLIERS_TWO`. For $`n\ge9`$, remove $`gq_1,gq_2`$ from $`g[1,n-1]`$ and insert two distinct positive integers outside the grid. Then $`L(V)\ge1/n`$. Write $`d_i=n-q_i`$. Equality holds exactly when the insertions can be paired with the holes as $`gk_iq_i`$, where each integer $`k_i\ge2`$ satisfies $`2k_id_i<n`$ and $`[d_i,k_id_i)`$ contains no integer coprime to $`q_i`$. Taking $`g=1`$ and $`n=k+1`$ resolves `OPEN_W20A_R2_CLASSIFICATION` for every $`k\ge8`$. Both holes exceed $`k/2`$ and satisfy the acceleration criterion. The original card retains its historical `OPEN` status.

- **Sprint 4** gives an [exact cubic for clear measure](native/blueprints/sprint4_cubic.md) when selected upper-half speeds are doubled, and [grid stability with few upper odd omissions](native/blueprints/sprint4_wide.md).
- **Sprint 6** combines a [unit-class estimate](native/blueprints/sprint6_floor.md) with a [repaired certificate](native/blueprints/sprint6_support.md) to force five middle residue classes away from both grids at height $`9/4`$ under the stated tests.
- **Sprint 7** relates [a single free order to grid stability](native/blueprints/sprint7_edge.md) under two bands of tests below height three. The [corrected gap proof](native/blueprints/sprint7_gap.md) uses a uniform lower bound in Step 10 and allows the equality threshold to depend on the limiting profile.
- **Sprint 8** also compares [clear measure and reduced fractions](native/blueprints/sprint8_farey.md) and proves [coverage equivalences for periodic masks](native/blueprints/sprint8_mesh.md).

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
- **`unknown` (13):** `THM_W64A_UNRESTRICTED` and `THM_W62A_CUBATURE` (external cubature literature unconfirmed), `THM_W64A_WEIGHTED_SIGNS`, `THM_HARMONIC_TAPER`, `THM_WEIGHTED_SPARSE_EXTENSION`, `THM_W62A_AFFINE_CORE`, `THM_W62D_LOCAL_SUMS`, `THM_W64B_CONTACT_CHAINS`, `BARRIER_W64B_TIME_DOMAIN`, `THM_W62G_CONCENTRATION`, `THM_W64C_DISPERSION`, `BARRIER_W64C_DENSITY`, `THM_W62H_FINITE`.
- **`literature` (1):** `THM_W62E_TRANSFER`, qualitatively superseded by Peng.

**Recent external work to read.** Rifford (arXiv:2111.13688) already bounds five speeds by two laps. Bonfioli (doi:10.5281/zenodo.24953580, unrefereed) states two laps for six speeds. Bonfioli and Henriksson (doi:10.5281/zenodo.24752117) state finiteness criteria overlapping `THM_W50A_DECIDE`, whose novelty has not been assessed.

## 10. Open bridges, wording and next actions

**Flagship questions.**

- `OPEN_CASE1_ALL_CN`: exclude Case 1 for every height $`C`$.
- `OPEN_COPRIME_EXACT_LRC`: $`L\ge1/(k+1)`$ for all pairwise coprime sizes.
- `OPEN_STRUCT_VS_RAND_ALL_V`: a structure-versus-randomness dichotomy giving $`c/k`$ for all $`V`$.
- `OPEN_ADELIC_JOINING`: must one chart of the arbitrary-height compactification carry an almost cover?
- `OPEN_W35A_DIL_EXISTENCE`: does a dilation-invariant covering process exist at finite intensity?

**Bridges.** `OPEN_CASE1_3N`, `OPEN_MU_STAR_G2`, `OPEN_DUAL_LATTICE_ODD`, `OPEN_W11A_BRIDGE`, `OPEN_FREE_CUTOFF_LARGE_N`, `OPEN_CONJ_TWO_SIDED_7D`, `OPEN_MARKED_GAP_EQUALITY`, `OPEN_W62F_WEIGHTED`, `OPEN_W62F_GRID`, `OPEN_W66F_CROSS_CORE`.

**Other open cards without a tier.** `OPEN_W42B_SIDON`, `OPEN_W43D_SIDON`, `OPEN_W45D_PRIMITIVE`, `OPEN_W48B_PRESCRIBED`, `OPEN_W50A_GROWTH`, `OPEN_W50O_GROWTH`, `OPEN_W52C_TWO`, `OPEN_W54D_REFINEMENT`. The other 72 open cards are wave-local (`python3 native/query_graph.py --open`).

**Safe to say.** "A Lean-verified proof that $`L(V)>0.5275/k`$ for all $`k\ge2`$, the largest explicit constant we are aware of, following Hu–Jing." "A Lean-verified proof that large pairwise coprime sets clear $`c/k`$ for every $`c<3/4`$." "A catalogue of proved obstructions to several proof strategies."

**Do not say.** "First constant-factor improvement over Tao." "LRC proved for coprime speeds" (asymptotic and AI-audited only). "$`0.5355/k`$" or "$`0.53565/k`$" as established. "Stability past $`2N`$" without the height range and Peng's priority. Anything as human-reviewed. "New" results as priority claims.

**Actions.**

1. **4 of 4 foundational structure blockers are now `AUDITED`.** Wave 80B cleared `THM_GRID_INPUT` after Wave 77E cleared `THM_STRUCT_DUAL_FREIMAN`, `BARRIER_LOW_DET_NOT_ADDITIVE` and `THM_DENSE_GRAPH_INPUT`. The separate audit of `INPUT_TWELVE_SPEEDS` remains open for older proofs that still cite it.
2. **Done.** Confirmed that the eight packages covering nine cards passed CI at `4a06bdb1` (Section 8).
3. Send Theorem A, Result B and Result E to a human number theorist.
4. Search the cubature and probability literature for the `unknown` cards, and compare the first-arrival cards with the works named in Section 9.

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
