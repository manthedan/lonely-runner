# Wave 37B: Wall 3 Unconditional Foundation Audit

Pinned base: `manthedan/lonely-runner` @ `121e238df94b8b520137b3c5b7943770e2189af0`.
Scope: adversarial line-by-line cross-model audit of 4 root `PROVED_UNAUDITED` cards plus 1 `DRAFT_MAIN_REPO` direct dependency of `THM_CLOCK_REMOVAL`.
Result: **5/5 `AUDITED`** (no unrepairable gaps, no counterexamples; 3 surgical clarifications recorded below). Assurance delta: `unconditional` `452 -> 477` (`+25`), `conditional` `258 -> 233`, `conditional_audited` `177 -> 157`.

## 1. Audit Scorecard

1. **`INPUT_MARKED_PAIRS`** — `PROVED_UNAUDITED -> AUDITED` (with surgical clarifications)
   - Sources checked: `archive/legacy/scale-mass/README.md` §§1–3, §6, and fixed-residue appendix; `scale-mass/check.py` (passed under `python3 -IB`).
   - External citation: Green–Walker Lemma 2.1 (`arXiv:2012.02078`). Re-verified directly for $`q = 5/2, q' = 5/3`$: Schur bound $`9 \cdot 1000^{-2/5} < 1`$ eliminates $`p \le P`$, and Hölder splitting yields $`\delta_x + \delta_y \le (8q'\lambda)^q`$ and tail $`\ll \lambda^{2q-2} = \lambda^3`$ (since $`q + 1 = 7/2 > 3`$).
   - Key checks: $`\lambda_p \le 4/5`$ uniformly for $`y = 0`$ or $`y \ge 20`$ ($`2^{-9/25} < 4/5`$, and for $`p \ge 23`$, $`23^{-9/25} e^{9/25} < 4/5`$), $`\lambda_p^3 \le e^{27/25} p^{-27/25} < 3 p^{-27/25}`$, $`W_y(n)^2`$ product bound via $`e^t - 1 \le e^2 t`$ on $`[0,2]`$, factorization $`F_y h_{A,y}(a) h_{B,y}(b) = T_y(a,b)`$, unimodular change $`(D,k) \mapsto (uD+ak, zD+bk)`$ with $`az-bu=1`$, and equal-marginal TV bound $`\le 2(\mathbf 1_{p\mid D}/p + p^{-2})`$.
   - Interface check: `LEM_ADELIC_PREFIX` Step 6 uses §3 + appendix on speeds $`mv`$ with $`n \bmod p^{k+v_p(M)}`$; `THM_ADELIC_ATLAS` Step 7 uses §2 internal-mass deletion; `INPUT_DISTINCT_UI` uses §§2–3. Exact match.
   - Surgical clarifications: (a) §2's divisor-density bound controls the *internal* winning mass $`M_{W_t}(W_t)`$ of each deleted block (not just $`M_{V_{t-1}}(W_t)`$), so subadditivity gives $`M_D(D) \le \sum_t M_{W_t}(W_t) = o(1)`$; (b) in the affine appendix, $`m \equiv bdn \pmod v`$ gives $`v_p(\gcd(n,v)) = v_p(\gcd(m,v))`$ for all $`p \nmid bd`$, while $`p \mid bd`$ is recovered from $`\min(v_p(m+bcv), v_p(bdv)) - v_p(bd)`$; (c) the large-prime cutoff $`y = j^2 \ge 20`$ holds after discarding bounded $`j < 5`$.

2. **`INPUT_DISTINCT_UI`** — `PROVED_UNAUDITED -> AUDITED` (adds explicit `depends_on: ["INPUT_MARKED_PAIRS"]`)
   - Sources checked: `archive/legacy/cluster-pairs/{README,process,translation,dilation,scales}.md`; `cluster-pairs/check_cluster.py`; supporting `archive/legacy/fixed-height/scales.md` and `archive/legacy/return-history/README.md` §3.
   - External citation: Koukoulopoulos–Maynard–Yang Theorem 2 (`arXiv:2404.14628`) via `fixed-height/scales.md` (1).
   - Key checks: quantile cuts are clopen in $`\mathbb Z \cup \{-\infty,+\infty\}`$; ultrametric valuation window $`A \subseteq A^*`$ holds for $`\nu_p(a'_p) \ge -d - h + \min(0,\nu_p(b))`$; Chebyshev prime-pair blocks $`[x,16x]`$ and $`[16Rx,256Rx]`$ are disjoint with geometric step $`512R`$ and divergent $`\sum 1/q_j`$; stopping ratios satisfy $`|D|/d \ge R/(R+1) \ge 1/2`$ and $`|E|/d \le 1/R`$; separated-scale shift $`h = (NB\sqrt R)^{-1}`$ gives same-center loss $`\le NBh = R^{-1/2}`$ and $`L_*/(2h) \le R^{-1/2}`$; grid bound $`O_{K,C}(1)`$ holds for $`N > 2K`$.
   - Surgical clarification: in `fixed-height/scales.md` (1), applying Cauchy–Schwarz as $`\mathbb E[Z^{3/2}] \le (\mathbb E Z)^{1/2}(\mathbb E Z^2)^{1/2}`$ yields $`O(wM + w^{1/2}M^{3/2})`$ for *all* $`M/w > 0`$ (avoiding the $`M/w < 1`$ gap of $`(\mathbb E Z^2)^{3/4}`$). Also added the missing DAG edge `depends_on: ["INPUT_MARKED_PAIRS"]` (no cycle).
   - Interface check: `LEM_ADELIC_PREFIX` Step 2 ($`t' = dt, K = dR`$), `THM_ADELIC_ATLAS` Step 6, `THM_AFFINE_PAIRS`, `THM_AFFINE_TRACE`, `THM_PACKET_PAIRS`, `THM_COMPLETE_FIBERS`. Exact match.

3. **`INPUT_SEPARATED_GRIDS`** — `PROVED_UNAUDITED -> AUDITED`
   - Sources checked: `archive/legacy/grid-independence/{README,rational,separate,entropy-shifts}.md`, `archive/legacy/grid-lines/{pairs,jitter}.md`, and supporting `archive/legacy/nil-marks/{coefficients,reduction}.md`, `archive/legacy/polynomial-marks/polynomial.md` §§1–2, `archive/legacy/progressions/bases.md` §§1–3; all 6 legacy `check_*.py` scripts passed under `python3 -IB`.
   - External citations: Mozes–Shah Theorem 1.1(2)–(3) and Green–Tao–Ziegler cyclic inverse / linear forms theorems (`nil/{inputs,residues,mixing}.md`).
   - Key checks: unimodular frame completions mod $`m`$ are bijective for $`\gcd(j,k) = 1`$; adjugate test $`v \in A\mathbb Z^2 \iff \operatorname{adj}(A)v \equiv 0 \pmod{|\det A|}`$ cancels Jacobian $`|\det A|`$; prime-cut probabilities $`1 - 1/(p+1)`$ (unit), $`1/p`$ (same grid, $`p > |\det(c_*,c_e)|`$), and $`1/(p+1)`$ (other grid) hold exactly in $`\mathbb F_p^2 \setminus \{(0,0)\}`$; denominator obstruction forbids parallel target columns across shifts $`0 \le s < s' < P`$ with $`\gcd(g_{i_0}mjj', P) = 1`$; matrix precision $`mP^3`$ determines integrality and residues mod $`mP`$ of $`U_{-u}\gamma C`$; distinct-column list has expected length $`O(P/R)`$ via $`p`$-fold repetition; Bernoulli entropy bound $`h''(x) = -1/(x(1-x)) \le -4`$ yields $`\sqrt{H(D\mid\mathcal Z)/(2P)} \to 0`$.
   - Note on upstream card: `nil-marks/coefficients.md` §3, `nil-marks/reduction.md`, and `polynomial-marks/polynomial.md` §§1–2 were audited directly above, so no unverified gap blocks `INPUT_SEPARATED_GRIDS`; however, the separate card `INPUT_NIL_COEFFICIENTS` remains `PROVED_UNAUDITED` in `claims.jsonl` (recommended as a quick follow-up audit wave).
   - Interface check: `THM_ADELIC_ATLAS` Steps 3–4 (zero phases, profinite colors, rational columns $`c/b`$), `THM_RANKED_PREFIX`, `INPUT_GRID_MEAN`, `LEM_CHART_JOININGS`. Exact match.

4. **`INPUT_GRID_MEAN`** — `PROVED_UNAUDITED -> AUDITED`
   - Sources checked: `archive/legacy/grid-remainder/moment.md` §§1–4; `grid-remainder/check_remainder.py`; supporting `archive/legacy/progressions/{coincidence,external}.md`, `archive/legacy/nil-marks/prime.md` §§1–4, `archive/legacy/ray-colors/primes.md` §§1–3.
   - Key checks: sparsity (1) matches the card's rational-enlargement condition exactly; coincidence identity $`v/(gj) = r/(cq)`$ with $`(r,cq)=1`$, $`c = g/\gcd(g,v) \mid g`$, $`r \mid v`$, and row-charge bound $`(2LR/p)\sum_{q>T} q^{-2}`$; ordinary cutoff $`R = L = \epsilon\sqrt p`$ gives $`4RL/p^2 = 4\epsilon^2/p`$; sixth-moment graph bound $`n^l Q^{-(l-c)} \le n^c \le n^3`$ ($`c \le 3`$) with dyadic subdivision yields $`\limsup_N \|M_Q\|_6 \ll \sqrt Q`$; Hölder ($`6/5, 6`$) with $`\mathbb E[A_{Q/K}^{6/5}] \le \mathbb E[A_{Q/K}^2] = O_K(Q^{-1})`$ gives summable block bound $`O_K(Q^{-1/3})`$ over dyadic $`Q`$.
   - Surgical clarification: `nil-marks/prime.md` §1 states $`E_+(W) = o(N^3)`$, but §§2–4 only use $`W`$'s size, election, and the linear-grid small-window bound (3) of `moment.md` (with fixed $`R, L`$), matching `moment.md` §3 verbatim.
   - Interface check: `LEM_ADELIC_PREFIX` Step 5 (extends 1 label/center to $`\le j+1`$ via downward-retaining mask $`R_v(n)`$), `THM_AFFINE_MEDIAN` Step 3, `THM_W32A_SPLIT`. Exact match.

5. **`INPUT_CLUSTER_RIGIDITY`** — `DRAFT_MAIN_REPO -> AUDITED` (bonus 5th card)
   - Sources checked: `archive/legacy/cluster-rigidity/README.md` §§1–5 (131 lines, completely self-contained); `cluster-rigidity/check.py` (passed under `python3 -IB`).
   - Key checks: scaling $`\tau(pA) = \tau(A)/p`$, $`K(pE) = K(E)/p`$; simple-process variance gives $`K(\mathbb R \times U \times U) \le u`$; first-moment bound gives $`\#(C \cap V) < \infty`$ a.e. and image law of $`da(C)`$ bounded by $`M = d\sigma(B)`$ times Haar on $`\widehat{\mathbb Z}`$; Borel ordering on standard Borel $`V`$ gives measurable $`a(C)`$; $`A_p \subseteq pU \subseteq U`$ and $`A_p \cap A_q \subseteq pqU`$; CRT independence yields $`\sum_{p\in S}\tau(pU \setminus A_p) \le \sqrt{uMH}`$; Bonferroni gives $`bH \le u + 2|I|u\sqrt{uMH} + |I|u^2 \sum_{p<q} (pq^2)^{-1}`$, forcing $`b = 0`$ as $`H \to \infty`$; exhaustion over $`I, B, d`$ gives $`K = 0`$.
   - Interface check: `THM_CLOCK_REMOVAL` Step 11 (tight part $`0 < x_i < \infty`$, $`u = z/x`$, $`\sigma = x_i \xi_i`$, $`\mathcal P =`$ all primes) and `THM_JOINT_REMOVAL`. Exact match.

## 2. Exact Assurance Delta (`query_graph.py --validate --assurance`)

- Baseline (`121e238d`): `832` claims, `525` objects/counterexamples, `unconditional=452`, `conditional=258`, `conditional_audited=177`, `invalid=0`.
- After Wave 37B merge: `832` claims (`AUDITED`: `375 -> 380`, `PROVED_UNAUDITED`: `41 -> 37`, `DRAFT_MAIN_REPO`: `39 -> 38`), `unconditional=477` (`+25`), `conditional=233` (`-25`), `conditional_audited=157` (`-20`), `invalid=0`.
- Newly unconditional downstream highlights: `LEM_ADELIC_PREFIX`, `THM_ADELIC_ATLAS`, `THM_RANKED_ATLAS`, `THM_RANKED_PREFIX`, `THM_ADELIC_FAREY`, `THM_ADELIC_POSTERIOR`, `THM_ADELIC_SPECTRUM`, `THM_ADELIC_TANGENT`, `THM_ATLAS_PAIRS`, `THM_ATLAS_RECONSTRUCTION`, `THM_ATOMIC_INPUTS`, `THM_POSTERIOR_COPIES`, `THM_POSTERIOR_SPECTRUM`, `THM_SPARSE_POSTERIOR`, `LEM_ADELIC_ROW`, `LEM_CHART_JOININGS`, `LEM_CHART_SPECTRUM`, `THM_W32A_FIRST`, `THM_W32A_RAW_DILATION`, `THM_W32A_STRIP`.

## 3. Verification Artifacts

```math
\text{Exact replay: }\quad \mathtt{bash\ reproduce.sh}\ \longrightarrow\ \mathtt{python3\ -OB\ verify.py}
```

- `blueprint.md`: this scorecard (`<= 150` lines, GitHub protected math).
- `verify.py`: stdlib-only exact `int`/`Fraction` verifier (0 asserts, 0 binary floats, `-OB` safe).
- `reproduce.sh`: runs `python3 -OB verify.py` cleanly and exits `0`.
- `delta_claims.jsonl`, `delta_objects.yaml`, `manifest.json`: Protocol v3.0 delta cards and SHA256 manifest.
