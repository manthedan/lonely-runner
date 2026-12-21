# State of the Lonely Runner project

*Draft, 21 December 2026. Audited against `manthedan/lonely-runner` @ `40c60fd2` (832 claim cards in `native/claims.jsonl`) and `manthedan/lonely-runner-formal` @ `d4190ee`; updated on `main` after `6aed7951` (Lean package inventory) and `121e238d` (Wave 36A & 36C cross-audits). Section 9 says what was and was not checked.*

**Bottom line.** The Lonely Runner Conjecture is open and nothing here proves it. The project has one machine-checked theorem valid for every speed set (clearance $`>0.5275/k`$), one asymptotic theorem for pairwise coprime speeds whose graph dependencies are now all audited (`unconditional` after Wave 36A), partial stability results near the extremal examples, and a set of proved limitations on proof methods. No result has been reviewed by a human mathematician. AI systems produced the arguments, the audits and this summary.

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
| `DOUBLE_AUDITED` | Two separate AI model passes read the proof and accepted it. **Not** human review. | 244 |
| `AUDITED` | One AI cross-audit pass by a different model. | 385 |
| `PROVED_UNAUDITED` | A written proof exists, no cross-audit yet. | 33 |
| `DRAFT_MAIN_REPO` | An older prose draft in the repository, never audited in this system. | 37 |
| `DRAFT_REPLAYED` | Draft whose finite computations were rerun, argument not audited. | 1 |

Two cautions apply to every non-Lean tier.

1. **A card's tier is local.** It does not account for what the proof uses. Following `depends_on` transitively, **76 of 244** `DOUBLE_AUDITED` cards and **57 of 385** `AUDITED` cards rest on at least one `PROVED_UNAUDITED` or `DRAFT_*` ancestor. Four cards cause most of this: `INPUT_DISTINCT_UI`, `INPUT_MARKED_PAIRS`, `INPUT_SEPARATED_GRIDS` and `INPUT_GRID_MEAN` (58–60 dependants each). (`THM_VOLUME_ANCHOR` and `THM_DISPLACEMENT` were audited in Wave 36A.)
2. **Auditor reliability is unmeasured.** Cross-audits found proof-breaking errors in most waves, so pre-audit error rates are high. How many errors audits miss is not known.

A card with an empty `depends_on` list counts as unconditional in the graph only because nothing is listed. That is weaker than a checked dependency list.

## 3. Headline results at a glance

| # | Result (informal) | Tier | Transitive dependency check | Literature baseline | Main caveat |
|---|---|---|---|---|---|
| A | All $`V`$, $`k\ge2`$: $`L(V)>0.5275/k`$, on a set of $`t`$ of measure $`>10^{-14}`$ | `LEAN_VERIFIED` | No dependencies. Proof self-contained in Lean + Mathlib | Hu–Jing 2026: $`L(V)>(1+c)/(2k)`$, all $`k\ge2`$, $`c`$ not evaluated | Not the first constant-factor gain. An explicit constant for a known type of theorem |
| A′ | All $`V`$, $`k\ge k_0`$: $`L(V)>0.5355/k`$ (and $`0.53565/k`$) | `DRAFT_REPLAYED` (`AUDITED` add-on) | The `AUDITED` card depends on the unaudited draft | Same | $`k_0`$ and the measure are not evaluated. Not formalized |
| B | Pairwise coprime $`V`$, $`k\ge k_0`$: $`L(V)>1/k`$, which is stronger than LRC | `DOUBLE_AUDITED` | **All ancestors audited (`unconditional`)** after Wave 36A | None found for this class | $`k_0`$ is a triple exponential. Small $`k`$ untouched. No human review |
| B′ | Pairwise coprime $`V`$, $`k\ge k_0(c)`$: $`L(V)>c/k`$ for each $`c<3/4`$ | `LEAN_VERIFIED` | No dependencies | None found | $`k_0(c)`$ is not explicit. Below LRC |
| C | Near-extremal sets of height $`\le Ck`$ are close to a dilate of $`\{1,\dots,k\}`$, in a sub-case for all $`C`$, and fully only for $`C`$ slightly above 2 under a conductor hypothesis | `DOUBLE_AUDITED` / `AUDITED` | All ancestors audited; Wave 9B recovered in `native/replays/wave9b/` | None known | Height window shrinks to $`2`$. The general case is open |
| D | Structure theorems for hypothetical near-counterexamples of unbounded height | `DOUBLE_AUDITED` / `AUDITED` | **4–7 `DRAFT_MAIN_REPO` and 4 `PROVED_UNAUDITED` ancestors** on `THM_CLOCK_REMOVAL` / `THM_SPARSE_MEDIAN`; Wave 35A (`8/8`) audited in Wave 36C | None known | No theorem yet turns these into a statement about $`L(V)`$ |
| E | One multiplicative gap of size $`k^{o(1)}`$ near the middle of the sorted speeds implies strict LRC | `AUDITED` | All ancestors audited or Lean | Lacunary results need every consecutive ratio large | Constant about $`4\times10^{18}`$. Asymptotic in $`k`$ |
| F | Barriers: classes of arguments that provably cannot reach $`1/(k+1)`$ | `AUDITED` | Mostly clean, exceptions noted | Shifted LRC refuted for $`k\ge5`$ (arXiv:2603.24784) | The $`k=5`$ item is a replay of published work |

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
- Not done: I did not rebuild it locally (no Lean toolchain on the audit machine). Registry acceptance and human review are not claimed by the package itself.

**Literature position, stated carefully.**

| Source | Bound on $`L(V)`$, $`k=\vert V\vert`$ | Range |
|---|---|---|
| Union bound | $`1/(2k)`$ | all $`k`$ |
| Perarnau–Serra (arXiv:1407.3381) | $`1/(2k-2+o(1))`$ | large $`k`$ |
| Tao 2018 | $`\dfrac1{2k}+\dfrac{c\log k}{k^2(\log\log k)^2}`$ | large $`k`$ |
| Bedert (arXiv:2511.16636) | $`\dfrac1{2k}+k^{-5/3-o(1)}`$ | large $`k`$ |
| **Hu–Jing (arXiv:2610.23790, Oct 2026)** | $`\dfrac{1+c}{2k}`$, absolute $`c>0`$ | **all $`k\ge2`$** |
| Uyar 2026 (Lean) | explicit gap, reported as about $`2^{-117}`$ | all $`k\ge2`$ |
| This project, v0.1.1 (Lean) | $`0.51/k`$ | all $`k\ge2`$ |
| **Theorem A (Lean)** | $`0.5275/k`$ | all $`k\ge2`$ |

- Theorem A **does** beat Tao's bound by a constant factor. **It is not the first result to do so.** Hu and Jing proved a constant relative gain for all $`k\ge2`$ two months earlier. Their constant is explicit in principle and is not computed in the paper.
- The honest claim is: *the largest explicit constant we know of, and machine-checked.* The preprint itself says "We make no claim of priority." Uyar's Lean modules are reused under their MIT license, and the method builds on Hu–Jing.
- Other AI-assisted efforts are active (for example Ren's report states that early numerical bounds "have been matched or exceeded in other manuscripts"). A systematic search for a larger published constant was not done.

**Caveats.**
- $`0.5275/k`$ is $`52.75\%`$ of the conjectured $`1/(k+1)`$ asymptotically. The gap to LRC is essentially unchanged.
- For small $`k`$ the theorem is weaker than known results, since LRC itself is proved for small numbers of runners.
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
- $`k_0\approx 2^{10^{1.2\times10^{100006}}}`$. The theorem says nothing about any $`k`$ that will ever be computed.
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
| Case 1 excluded when $`r>1/2`$ (`THM_W30B_R_GT_HALF_CLOSURE`) | `AUDITED` | $`2<C\le 9/4`$, hypothesis $`(\mathrm D_S)`$ |
| Case 1 excluded for small height (`THM_W33B_SMALL_C_CLOSURE`) | `AUDITED` | $`2<C\le C(r)`$, hypothesis $`(\mathrm D_S)`$ |

Here $`S`$ is a set of odd primes, $`r=\prod_{p\in S}(1-1/p)`$, and

```math
C(r)=2+\frac{125\,r^4}{2048+2625\,r^4}\ \le\ 2+\tfrac{125}{4673}<2.027.
```

Hypothesis $`(\mathrm D_S)`$ is a detection condition on the limit profile near height 2. It holds automatically when the profile there depends on the residue only through its components at $`2`$ and at the primes of $`S`$ (a *finite conductor*). The cards are the authoritative statement of $`(\mathrm D_S)`$.

**Honest reading.**
- The window is **not uniform**: $`C(r)\to2`$ as $`r\to0`$. Each finite conductor is handled only up to its own height just above 2. No fixed $`C>2`$ is covered for all profiles.
- The unrestricted case ($`r=0`$, profiles depending on infinitely many primes) is **open** (`OPEN_CASE1_ALL_CN`, `OPEN_W34B_HIGH_CELLS`). An unaudited note (Wave 34B) exhibits a candidate profile, density $`1/4`$ on odd and $`3/4`$ on even residues over $`(0,2)`$, that passes every inequality currently used. It is not known to come from actual speed sets.
- Transitive check: all 27–30 ancestors are `AUDITED` or `DOUBLE_AUDITED`. Wave 9B (`805a1382`, backing `THM_CASE2_ALL_HEIGHT` and `THM_TWO_SIDED_NEAR_UNIT_SAT`) has been recovered into `native/replays/wave9b/` with SHA256 `manifest.json` and passing `reproduce.sh` (alongside `wave8a/` and `wave9d/`).
- A separate `AUDITED` reduction (`THM_SMALL_DOUBLING_REDUCTION`) says stability for all bounded heights is equivalent to stability for sets with $`|V-V|\le K|V|`$ of any height. It adds value only once Case 1 is closed.

**Literature baseline.** We know of no published stability theorem of this kind.

## 7. Results D, E, F: unbounded height, one gap, and barriers (Walls 3 and 4)

**D. Structure of near-counterexamples of arbitrary height (`THM_CLOCK_REMOVAL`, `THM_SPARSE_MEDIAN`).** Take at most $`N`$ speeds of any size with $`p_N\to0`$ and no concentration on arithmetic progressions of length $`O(N)`$. These theorems show that a limiting point process built from the "sparse" part of the speeds is invariant under rational rescalings of time, has exactly product pair correlations, and satisfies certain moment inequalities.

- **These are necessary conditions on a hypothetical counterexample. They are not lower bounds on $`L(V)`$.** The card for `THM_CLOCK_REMOVAL` says so itself.
- **Transitive check: not clean.** `THM_CLOCK_REMOVAL` has 4 `DRAFT_MAIN_REPO` and 4 `PROVED_UNAUDITED` ancestors out of 29. `THM_SPARSE_MEDIAN` has 7 and 4 out of 26. One draft (`INPUT_CLUSTER_RIGIDITY`) is a direct dependency.
- **No theorem of the form "these invariances imply $`L(V)>c/k`$ for class X" exists yet.** The connecting question (`OPEN_ADELIC_JOINING`) is open.
- Wave 32A (`AUDITED`) studies the abstract model: stationary families of intervals of mean total length $`m`$ covering the line, with pair correlations at most the product. Under invariance for dilations $`d\le48`$ and bounded length dispersion, coverage needs $`m>19/12`$. Without dilation invariance, coverage is possible at any $`m>8195/5184\approx1.581`$. Several Wave 32A cards inherit the unaudited inputs above.
- Wave 35A (`8/8` theorem/barrier cards) is now **`AUDITED`** by Wave 36C (`native/replays/wave36c/`): invariance under all integer dilations forces pair correlations to be exactly product (`THM_W35A_HARMONIC_COLLAPSE`, narrower corollaries), improves $`19/12`$ to $`8/5`$ (`THM_W35A_DILATION_LIMIT`), gives a lattice-based example showing these invariances do not force a Poisson process (`THM_W35A_ADELIC_LATTICE`, `FALSE_W35A_POISSON_RIGIDITY`), and repairs `THM_W35A_NO_CLUSTER_REPAIR` via a two-sided resampling argument. Seven of the eight audited cards are `unconditional`; `THM_W35A_ADELIC_LATTICE` remains `conditional` on `INPUT_AFFINE_COLORS` (`DRAFT_MAIN_REPO`, via `THM_W32A_ONE_LAYER`). `OPEN_W35A_DIL_EXISTENCE` remains open. Waves 33A and 34B remain unaudited.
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

**Did.** Read the Lean statement, solution and axiom checks for `gain55`. Scanned all Lean sources of `gain55` and of eight `formalize-*` branch tips for escape hatches. Confirmed CI results through the GitHub API. Read the cards for every result above and computed transitive dependency tiers over all 832 cards. Read the blueprint for Theorem B and located where the draft lemmas enter. Read the Hu–Jing abstract and introduction and the preprint's reference list.

**Did not.** Rebuild any Lean project. Check any non-Lean proof for correctness (outside the targeted Wave 36A/36C AI cross-audits below). Verify the value of Uyar's constant from the primary source. Conduct a full literature search. Paraphrases in Sections 6 and 7 compress technical hypotheses, and the cards are authoritative where they differ.

**Post-audit updates applied on `main`:** `PROTOCOL v3.0` (`6aed7951` and subsequent updates) added computed transitive assurance in `native/query_graph.py`, stdlib-only JSON-compatible `native/objects.yaml`, `native/check_verifier_ast.py`, fast smoke regressions, rescued Lever 1 proofs in `native/replays/` (including `wave9b/`, `wave8a/`, and `wave9d/`), wired `evidence_paths` on 403 claim cards (386/386 Lever 1 + 17 from `wave9b`/`wave8a`/`wave9d`), fixed the 16 mislabeled `novelty: "literature"` tags on internal repo-draft `INPUT_*` claims (keeping the 5 genuine external citations), and updated `README.md`'s `0.53565/k` wording. Wave 36A (`native/replays/wave36a/`) independently audited `THM_VOLUME_ANCHOR` and `THM_DISPLACEMENT`, flipping `THM_EFFECTIVE_COPRIME`, `THM_COPRIME_FINITE_REDUCTION`, and 52 other cards (including Wave 36C upgrades) to `unconditional` (`452 -> 506`, `conditional_audited: 177 -> 133`, `invalid=0`). Wave 36C (`native/replays/wave36c/`) independently audited all `8/8` Wave 35A proved claims (`PROVED_UNAUDITED -> AUDITED`).

## 10. Recommended wording and next actions

**Safe to say publicly.**
- "A Lean-verified proof that $`L(V)>0.5275/k`$ for all $`k\ge2`$, the largest explicit constant we are aware of, following Hu–Jing's theorem that a constant gain exists."
- "A Lean-verified proof that large pairwise coprime sets clear $`c/k`$ for every $`c<3/4`$."
- "A catalogue of proved obstructions to several natural proof strategies."

**Do not say yet.**
- "First constant-factor improvement over Tao." Hu–Jing has priority.
- "LRC proved for pairwise coprime speeds." It is asymptotic with an astronomical threshold, and AI-audited only (now `unconditional` in the graph after Wave 36A, not human-reviewed).
- "$`0.5355/k`$" or "$`0.53565/k`$" as established.
- "Stability past $`2N`$" without the qualifier that the height window collapses to 2.
- Anything from Waves 33A or 34B (still unaudited). Wave 35A is now AI-audited (`AUDITED`, Wave 36C; not human-reviewed), and `THM_W35A_ADELIC_LATTICE` still rests on `INPUT_AFFINE_COLORS`.

**Actions, in order of value.**
1. Audit the four `INPUT_*` cards that block about 58–60 audited results each. (`THM_VOLUME_ANCHOR` and `THM_DISPLACEMENT` are now done via Wave 36A.)
2. Run CI for the eight merged packages, or downgrade nine cards to "Lean, unbuilt in CI".
3. Send Theorem A, Result B and Result E to a human number theorist. Theorem A and Result E are short to state and have clean dependencies; Result B is now `unconditional` in the graph.

## References

- T. Tao, *Some remarks on the lonely runner conjecture*, Contrib. Discrete Math. 13 (2018).
- X. Hu, Y. Jing, *Near optimal gap in the Lonely Runner Conjecture*, [arXiv:2610.23790](https://arxiv.org/abs/2610.23790) (2026).
- B. Bedert, [arXiv:2511.16636](https://arxiv.org/abs/2511.16636). G. Perarnau, O. Serra, [arXiv:1407.3381](https://arxiv.org/abs/1407.3381).
- A. Uyar, *An Explicit Universal Lonely Runner Gap and a Machine-Checked Proof in Lean 4* (2026), [doi:10.5281/zenodo.24852175](https://doi.org/10.5281/zenodo.24852175).
- M. Blanco, F. Criado, F. Santos, [arXiv:2603.24784](https://arxiv.org/abs/2603.24784) (shifted LRC fails for $`k\ge5`$).
- Project preprint: `gain55-preprint/gain55.md`. Lean package: `manthedan/lonely-runner-formal/gain55`, Zenodo [10.5281/zenodo.25406094](https://doi.org/10.5281/zenodo.25406094).
