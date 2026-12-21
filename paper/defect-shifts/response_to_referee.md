# Response to the referee report on Paper 3

**Manuscript.** *Half-Integer Shifts and Collision Defects in the Shifted Lonely Runner Conjecture* (version 2, 21 December 2026). Version 1 was titled *Half-Integer Shifts, Collision Defects, and Signed Relations in the Shifted Lonely Runner Conjecture*.

**Report answered.** Referee report "MAJOR_REVISIONS · 3 major issues, 7 minor issues".

**Outcome.** All 3 major and all 7 minor issues are accepted and resolved. No numerical conclusion of Theorems A to D changed. Theorem E is withdrawn as a claimed result and Section 6 is now an attributed exposition with three new, smaller items. One reported count changed in its description (845, see Minor 1) and is now pinned by the verifier.

Numbers below refer to version 2. `Cnn` are the checks of `verify_paper.py`.

## Summary of changes

| Item | Status | Where in version 2 | Verifier |
|---|---|---|---|
| M1 Theorem E is in [YGKB26] | Resolved, claim withdrawn | Title, Abstract, §1.2, §1.3, §6, Appendix A, Bibliography | C19 |
| M2 Projected cube scale | Resolved | Remark 2.4 | C02 |
| M3 Reflection converse | Resolved, proof added | Proposition 2.9 (new §2.7), Abstract, §1.1 | C20 (new) |
| m1 Sampling description | Resolved | Theorem 5.8, Method | C16 |
| m2 Weak inequality | Resolved | Example 6.5, Tables 7 and 8 | C19 |
| m3 Copied command | Resolved | Appendix A, `paper.md`, `verify_paper.py`, `reproduce.sh` | argument check |
| m4 Small k and cap wording | Resolved | Theorem B, Theorem D, remark after Theorem 3.3, Example 3.4 | — |
| m5 Verifier scope | Resolved | `verify_paper.py`, Appendix A | C05, C10, C19 |
| m6 Terminology and quantifiers | Resolved | Table 2, Prop. 2.5, §2.5–2.6, Theorem 3.8, §5.2–5.3 | — |
| m7 Source and status presentation | Resolved | Transparency note, §1, Table 6, §7, Bibliography | — |

## Major issues

### M1. Theorem E is already in the cited literature

*Accepted in full.* The referee is right: the phase criterion and its parity specialisation are Theorem 1.18 and Remark 17.2 of Yi, Gill, Kim and Bu (arXiv:2610.40694v3), and the weighted identity is the computation of their Lemmas 16.1, 16.2 and 17.1 with $`w=\tan^2(\pi\delta)`$, which gives $`(1-kw)P+2wJ`$. We checked these locations against the v3 PDF.

Changes:

1. **Title.** "Signed Relations" is removed from the title, since it read as a priority claim.
2. **Abstract.** The final part now states the criterion with the credit "due to Yi, Gill, Kim and Bu (arXiv:2610.40694v3, Theorem 1.18 and Remark 17.2)" and says "The criterion is theirs", followed by what is new here.
3. **Introduction.** Theorem E is deleted from the list of main theorems. The main theorems are A to D. §1.3 "What is new" has a paragraph "Signed relations: what is not new, and what is", which withdraws the version 1 claim explicitly and credits Beck–Everett for short relations and [YGKB26] for the criterion. Contribution (4) of version 1 is removed.
4. **Section 6** is retitled "Signed relations: the criterion of Yi, Gill, Kim and Bu". Its two statements are now Proposition 6.1 and Proposition 6.3, both headed with the attribution. A paragraph "Relation to [YGKB26]" gives the dictionary between their notation and $`P,J`$, including the multiplier $`1+(2s-k)w`$ noted by the referee, and ends "We claim no priority for any part of Proposition 6.1". The proof is kept as a self-contained derivation, and a paragraph "Derivation from [YGKB26]" gives the contraposition with all thresholds $`\delta=1/(k+1)`$.
5. **Bibliography.** The [YGKB26] entry lists the cited statements and pages (Theorem 1.14, p. 12; Theorems 1.17 and 1.18, p. 13; Lemmas 16.1, 16.2, 17.1, pp. 85–86; Remark 17.2, p. 87).
6. **Appendix A.** The repository card `THM_W44D_SIGNED` is described as superseded in its novelty claim.

What Section 6 now presents as new, each verified in C19:

- **Example 6.5 (necessary, not sufficient).** On $`[9]`$ with runner 1 started at $`\tfrac12`$, $`J=-\tfrac5{32}<0`$ and $`L=\tfrac2{11}>\tfrac1{10}`$. Full justification is given: Table 7 lists the signed counts $`H_s`$ by support size, from which $`P=\tfrac{117}{128}`$ and $`J=-\tfrac5{32}`$; the lower bound is the single time $`t=\tfrac1{11}`$; the upper bound is the seven-arc cover of Table 8 together with evenness.
- **Example 6.6 (phase data at the census failures).** Tables 9 and 10 give $`P`$, $`J`$ and the weighted mean support at the origin and at the failing half-integer start for the eight failing sets of the census of Theorem A, for $`k=6`$ and $`k=8`$, which is below the range $`k\ge 9`$ of the criterion. This is the application of the criterion to our half-integer census.
- **Proposition 6.7 (coordinate circles).** Along a coordinate circle through a half-integer start, the phase data interpolate linearly in $`\cos(2\pi a)`$ between the two half-integer ends. This ties the phase data to the defect hierarchy of Theorems B to D: on a defect-one circle $`P`$ and $`J`$ are determined by the two end points, while $`L`$ is controlled by the fold of Theorem B.

### M2. The projected cube has the wrong scale

*Accepted.* Remark 2.4 is rewritten. It now states that $`N(y)=\min_t\max_i|y_i-tv_i|`$ is the gauge of $`\pi([-1,1]^k)`$, that $`2N`$ is the gauge of $`\pi([-\tfrac12,\tfrac12]^k)`$, and that the targets are the images of the half-lattice points taken modulo the projected lattice $`\pi(\mathbb{Z}^k)`$, giving $`2^{k-1}`$ classes. The referee's test case is added to C02: for $`v=(1,2)`$ the gauge of the image of $`(1,-1)`$ is 1. Proposition 2.3 is unchanged.

### M3. The lower envelope needs a reflection converse

*Accepted; we inserted the proof rather than weakening the statement.* A new §2.7 "Reflection symmetry" contains Proposition 2.9: $`f_\alpha(-t)=f_\alpha(t)`$ for all $`t`$ if and only if $`2\alpha\in\mathbb{Z}^k`$. The proof follows the referee's outline: take the slowest runner $`v`$ with non-half start, produce a zero $`p`$ of exact order $`dv`$ (any zero when the start is irrational, a unit lift when it is $`b/d`$ with $`d>2`$), observe that no slower runner vanishes at $`p`$, read off the slope $`v`$ of the envelope at $`p`$, and transport it to $`-p`$ by evenness. Distinct speeds force the same runner to vanish at $`-p`$, so $`2a\equiv0`$, a contradiction. The Abstract and §1.1 now cite Proposition 2.9. The fold (Theorem B) still uses sufficiency only.

New check **C20** tests the statement exhaustively on small rational starts through the slope-weighted zero sets of $`\alpha`$ and $`-\alpha`$, and constructs the zero of exact order $`dv`$ used in the proof.

## Minor issues

### 1. Sampling description changes a reported count

*Accepted.* We reproduced the referee's finding: with the complete sample, all 3900 pairs pass by the strip test alone. The Method of Theorem 5.8 now describes exactly what the code does. In (a): first 10, then first 30, then the whole sample. In (b): the first 40 sample times exclude 3055 pairs; the remaining 845 are all excluded by the whole sample; the contact procedure is run on those 845 in addition, in both orders, as an independent confirmation. Under `--full`, C16 checks the triple (3900, 845, 0) explicitly. The default run of C16 is stated to cover only the four sets with $`k\in\{5,6\}`$, $`m\in\{2,3\}`$, $`i=2`$ (50 pairs).

### 2. A weak inequality cannot refute sufficiency

*Accepted.* Example 6.5 now proves $`L([9];\beta_{\{1\}})=\tfrac2{11}`$ exactly, with strict inequality $`\tfrac2{11}>\tfrac1{10}`$, as described under M1. C19 checks the signed counts, $`P`$, $`J`$, the positions at $`t=\tfrac1{11}`$, the arc chain of Table 8, and the exact value $`\tfrac2{11}`$ by the exact evaluator.

### 3. A copied command silently loses coverage

*Accepted.* The Markdown now has the ASCII flag `--full` in every code span (the converter no longer turns double hyphens into dashes inside code). `verify_paper.py` rejects any argument other than `--full` with exit status 2, so the en-dash form fails loudly. Appendix A and `reproduce.sh` say so. The comment and docstring of the default C16 now state its true scope.

### 4. Small k and cap wording

*Accepted.* The remark after Theorem 3.3 now says that for $`k=1`$ the theorem is true but not sharp, with the values the referee gives. Theorem B and Example 3.4 say that the term $`\tfrac14`$ "cannot be deleted" and that we do not determine the best constant; the example shows only that it is at most $`\tfrac3{10}`$. Theorem D is stated for $`k\ge3`$, with a sentence referring $`k=2`$ to the known shifted result.

### 5. Verifier scope

*Accepted, all four points.*

- C10 has an explicit branch `if k <= 4` with a counter, and reports "1500 cases, … tested on the 595 of them with k <= 4". Appendix A states this scope.
- C05 under `--full` checks all six deep counts: 997, 1745, 367616, 228486, 31788, 12869.
- The half-start helper of C19 now rejects every start that is not 0 or $`\tfrac12`$. A separate helper handles general rational starts with rational cosines. The referee's example $`V=(1,2,3)`$, $`\alpha=(\tfrac14,0,0)`$ is a check and gives $`(P,J)=(1,0)`$; it is also quoted at the end of §6.
- Every instance of C19 now has its exact $`L`$ checked against the threshold: four tight instances with $`k\ge9`$ and $`L\le1/(k+1)`$, where the conclusion of Proposition 6.3 is verified, and three non-failing $`k=9`$ instances with $`J<0`$ and exact $`L>\tfrac1{10}`$ (values $`\tfrac2{11},\tfrac3{22},\tfrac3{22}`$), which are labelled as such.

### 6. Terminology and quantifiers

*Accepted, all six points.* Table 2 says position radius $`\tfrac3{22}`$ and time radius $`\tfrac3{22v}`$. Proposition 2.5(a) says $`m\ge1`$ is an integer. The subsection is "The first known failure". The comparison with $`[k]`$ now cites the precise source, Proposition 5.14 of [BCS26], for $`5\le k\le17`$, and says that Table 6 replays only $`k=5`$ and $`k=6`$. Theorem 3.8 defines "saddle" by opposite directional changes and the word "strict" is dropped in Table 1. The radius of Lemma 5.5, Theorem 5.6 and Remark 5.7 is renamed $`z_0`$, with a note on the letters $`z`$, $`z_0`$, $`d`$. Remark 5.7 says $`b=0`$ if no gap is left.

### 7. Source and status presentation

*Accepted.*

- Table 6 has a column "Ref." and its caption cites Propositions 5.11(1), 5.12(1) and 5.12(2) of [BCS26], pp. 37–38. Citation labels are now letters ([BCS26], [YGKB26], …), so a citation can no longer be read as a set of speeds; §1.4 also fixes $`[k]=\{1,\dots,k\}`$.
- Poliakova's bound is quoted as $`\lfloor k/287\rfloor`$. Beck–Everett is credited for short relations including shifts. Perarnau–Serra [PS25] and Hu–Jing [HJ26] are added as context.
- §1 states the counting convention: $`k`$ moving runners, $`k+1`$ in the standard formulation.
- §5.4 and Problem 7.2 say that the two defect-three examples give an upper bound only on the least failing defect at six speeds, with no minimality claim.
- The transparency note identifies the Anthropic drafting models and the independent OpenAI review. It explains that AUDITED denotes an AI cross-audit and that human review is pending.

## Other changes

- `\raggedbottom` and a reworded repository entry remove the last box warnings. The PDF has 24 pages (version 1 had 19).
- Appendix A: timings updated, checks C01–C20, map table extended (Remark 2.4 → C02, Proposition 2.9 → C20, Section 6 → C19).

## Gates on version 2

| Gate | Result |
|---|---|
| `paper.pdf` (tectonic 0.15.0, built from scratch) | 24 pages; 0 undefined references, 0 overfull or underfull boxes, 0 warnings |
| `paper.md` regenerated from `paper.tex` | 54 of 54 displays and 2410 of 2410 inline formulas identical in order; no local path |
| `lint_math.py --check` and `--check --mathjax` | 2464 expressions, 0 errors, both |
| `bash reproduce.sh` | exit 0, C01–C20 PASS, 23 s |
| `bash reproduce.sh --full` | exit 0, C01–C20 PASS, 70 s |
| `check_verifier_ast.py verify_paper.py` | exit 0 |
