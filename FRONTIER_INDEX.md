# Frontier Index · Daniel Dubats · 2026-12-20

## How agents should use this file
1. Read on Mac or Yukon with `curl -fsSL https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/FRONTIER_INDEX.md`
2. Check [live main](https://github.com/manthedan/lonely-runner/commits/main/) against [the indexed revision](https://github.com/manthedan/lonely-runner/blob/5accc9d255d2ed00737a09214426c7b7949cb28e/README.md) `5accc9d255d2ed00737a09214426c7b7949cb28e`.
3. Start with the bounds below, then check the counterexamples and the Yukon report before extending a claim.
4. For Lean work, use the pinned package and check its hypotheses, verification record and submission status separately.

## Current bounds

| Question | Best result in this index | Evidence |
| --- | --- | --- |
| All $k\ge2$ moving speeds | Clearance $>0.5275/k$ for measure $>10^{-14}$ | **Lean-4.37-verified** · [gain55](#seven-staged-packages) |
| Sufficiently large $k$ | $>0.5355/k$ for uniformly positive measure, with no explicit cutoff | **Draft / needs audit** · [gain71](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/gain71) |
| Exact $1/(k+1)$ | Known through $k=9$ · $k=10$ remains open here | [Trakulthongchai](https://arxiv.org/abs/2511.22427v2) · 2B shortens the certificate |
| Two complete grids | All dilations, all lengths, exact even at equality | **Audited** · [1B by 2A](#yukon-scratch-reports) |
| Near one grid | Exact after a small fixed proportion of arbitrary replacements | **Lean-4.37-verified** · [bounded-height/replacement.md](https://github.com/manthedan/lonely-runner/blob/5accc9d255d2ed00737a09214426c7b7949cb28e/bounded-height/replacement.md) |
| Poisson pair correlations | $\nu>1.52016235$ · earlier audited bound $1.51334$ | 2C · [14-result Lean update](https://github.com/manthedan/lonely-runner/tree/2784738fccfcf3e1474b98ec0e73f6a0100e003f/poisson-gaps/lean) |
| Formalization | **12** packages · 7 staged · 5 on branches · 1 registered · 2 awaiting review · 4 ready to resubmit | [Ledger](#lean-and-palomar) |

$k=\#V$ counts distinct positive integer speeds. Exact LRC asks for some $t$ with $\min_{v\in V}\lVert vt\rVert\ge1/(k+1)$.
$N$ is the scale in each source. An almost cover has miss probability $o(1)$ at radius $1/N$. Zero measure can still allow equality times.
**Audited** means a separate proof review. **Lean-4.37-verified** refers to the stated exports. Main preprints below are **Draft / needs audit** unless marked.

[Open questions](#open-questions) · [Counterexamples](#counterexamples-and-limits-of-the-methods) · [Yukon reports](#yukon-scratch-reports) · [In progress](#in-progress) · [Lean and Palomar](#lean-and-palomar)

## Clearance and concentration on one grid

| Source | Conclusion and scope |
| --- | --- |
| [gain71](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/gain71) | Auxiliary fractions and [entropy](https://github.com/manthedan/lonely-runner/blob/5accc9d255d2ed00737a09214426c7b7949cb28e/gain71/entropy.md) improve [gain68](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/gain68) and [gain70](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/gain70). The 7.1% gain is relative to $1/(2k)$. |
| [speed-cutoff](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/speed-cutoff) | Assuming LRC for $N-2$ speeds, failure or equality for $N-1$ requires normalized maximum $\le\exp(O((N\log N)^{2/3}))$. |
| [bounded-height/replacement.md](https://github.com/manthedan/lonely-runner/blob/5accc9d255d2ed00737a09214426c7b7949cb28e/bounded-height/replacement.md) | For $k=N-1$, at most $cN$ insertions outside $g[N-1]$ suffice for exact LRC. Any nonmultiple of $g$ gives strict clearance. |
| [bounded-height/height-mill](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/bounded-height/height-mill) | Through $2.001N$ with $o(N)$ outliers, almost covers approach $[N-1]$ or $2[N-1]$ within $o(N)$ edits. Eventual exact clearance follows. |
| [fixed-height](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/fixed-height) | At the original scale, some almost-covering sublist has $\max V/\gcd V\le N^C$ for absolute $C$. |
| [mixed-subcover](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/mixed-subcover) | Reduced height $\le N^{4/3+\xi}$ suffices for one almost-covering grid $g[NH_N]$ for every $H_N\to\infty$, for some $\xi>0$. |
| [many-grids](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/many-grids) | The same conclusion holds on at most $N^\xi$ grids of length $N^{1+\xi}$ with arbitrary steps for some $\xi>0$. |
| [grid-bessel](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/grid-bessel) | At most $0.752N$ speeds suffice for the near-linear subcover conclusion at arbitrary height. |
| [all-sole](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/all-sole) | Failure forces linearly many sole winners on one grid shorter than $N^{2.702}$ in a polynomial-length almost cover. |

## Sparse triples and mixed moments

Write $E(V)$ for the ordered equal-sum count. Hits have $\lvert vt-n\rvert\le1/N$ and center $n/v$.

| Source | What the hypotheses buy |
| --- | --- |
| [four-elevenths](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/four-elevenths) | **Current range** · $\#V\le N$, $E(V)\le N^{3-\kappa}$, speeds $\le N^{1+a}$, $0<a<4/11$. The ordered distinct-center third moment is $(2\#V/N)^3+o(1)$ and misses have positive measure uniformly. |
| [fixed-margin](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/fixed-margin) → [double-angles](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/double-angles) | Earlier height exponents $1+1/(3-10^{-12})$ and $<19/14$ are superseded by $<15/11$ under the power saving. |
| [box-mesh](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/box-mesh) | A rank-two box selection plus sparse rational enlargements of subpower height leaves positive measure under the stated scale conditions, including suitable $N^{3/2-\delta}$ examples. |
| [rough-planes](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/rough-planes) → [power-strips](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/power-strips) | Full-conductor sieve for rough squarefree moduli. With both sides $\ge H^{1+\epsilon}$ and Fourier power saving, the large-strip probability is $O(H^{1-c}/N)$ on the torus and specified windings. |
| [shifted-strips](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/shifted-strips) · [small-cells](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/small-cells) | Shared preimages constrain shifted boxes. Removing cells containing large Fourier values gives a power saving for the primitive-index remainder. |
| [prime-telescope](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-telescope) → [prime-broad](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-broad) | Typical $O(\log\log y)$ prime counts include ordinary $1/p$ profiles. The second result permits common factors in progression coefficients. |
| [prime-moving](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-moving) → [prime-growth](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-growth) | **Current range** · arbitrary heights and coefficient gcds. It suffices that almost every limiting profile has $O((\log y)^{10^{-20}})$ excess primes through $y$. |
| [prime-growth](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-growth) | For $E(W)=o(N^3)$, elected distinct-center pair $Y$ and selected progression count $T$ in horizontal dimension $\ge2$, $\mathbb E[YT]=m_1m_2\mathbb E[T]$ in the limit. |
| [phase-joint](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/phase-joint) · [phase-graphs](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/phase-graphs) | At a residual pair, selecting one phase per link block leaves at most one non-Haar factor per component. |
| [phase-returns](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/phase-returns) · [phase-coincidence](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/phase-coincidence) | Bounded nonzero dual rows return at $(1+o(1))\log\log T$ primes. Interacting rows share all but $o(\log\log T)$ returns in probability. |

An excess prime has $\nu_p(w)$ above the minimum valuation of the progression coefficients including the shift. The $m_i$ are limiting single means.

## Weighted integer relations

[critical-triples](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/critical-triples) forces order $N^2$ weight if single-grid concentration fails. The alternatives include shorter relations and $H=N^{1+o(1)}$ at $D=N^{2+o(1)}$.
For primitive $a\cdot x=0$, write $G=\gcd_i x_i$, $D=\max_i x_i/G=N^{\mu+o(1)}$, $H=\max_i\lvert a_i\rvert=N^{\alpha+o(1)}$.
The weighted bounds use three lists of at most $N$ polynomially bounded labels each, equal coefficient exponents, pair gcds $\le G N^{o(1)}$ and weight $\le N^{o(1)}/d$ for $d\mid a_i$ at each fixed opposite pair.

| Source | Range or restriction |
| --- | --- |
| [denominators](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/denominators) | Three difference sets of size $\le N^{1+o(1)}$ give weight $\le N^{2-\xi}$ for $0<\alpha<1/2$, $\mu>1+\alpha$ after normalization. |
| [relative-heights](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/relative-heights) | Removes small doubling for $0<\alpha<1/3$ and $1+\alpha<\mu<3-6/\lceil1/\alpha\rceil$ under its scale conditions. |
| [dense-completion](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/dense-completion) | **All fixed $\mu>1+\alpha$** for $0<\alpha\le1/3$. The equality line remains outside the estimate. |
| [branch-paths](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/branch-paths) · [branch-parity](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/branch-parity) | For each integer $n\ge3$, the latter saves a power for $0<\alpha<n/(3n-1)$ and $1+\alpha<\mu\le1+h_n$ with $h_n$ in (1). |
| [pairing](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/pairing) · [branch-parity](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/branch-parity) | Actual shorter hits with $D\ge N^{1+\epsilon}H$ have weight $o(N^2)$ for $H\le N^{5/14-\epsilon}$, or $H\le N^{4/11-\epsilon}$ if $D\le N^{16/11}$. |
| [prime-product](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-product) | Below $\alpha=1/2$ with a strict height gap, bounding the large-prime parts by the theorem’s cutoff saves a power. One restricted position suffices if its list saves a power in energy. |
| [prime-gap](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-gap) | Outside negligible time, reduced coefficients avoid primes between $\exp((\log\log N)^{10^7})$ and any fixed subunit power of the common displacement. |
| [incident-lists](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/incident-lists) · [inverse-sections](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/inverse-sections) | With a strict gap above $\alpha=1/2$, a subpower prediction list at one incident pair forces full exponent at the other. At $1/2$ two subpower lists fail. |

## Open questions

- **Exact LRC** · Close $k=10$ or improve the unrestricted asymptotic constant beyond $0.5355$. The general target remains $1/(k+1)$.
- **One grid** · Extract an almost cover on $g[NH_N]$ for every divergent $H_N$ with the full speed budget and no height restriction. Stability near $g[N]$ is a further step.
- **Critical triples** · At $\mu=1+\alpha$, use the actual miss law or excess over independent mass. Local divisor caps and positive hit weight alone are insufficient.
- **Quadratic height** · Exclude the full-size relation alternative in [critical-triples](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/critical-triples) without assuming short coefficient prediction lists.
- **Mixed counts** · Remove the excess-prime condition and control the pure sparse cubic at arbitrary height. The mixed identity alone gives neither conclusion.
- **Translated sets** · Resolve unbalanced shifted pairs and fixed families of translates with bounded step ratios. Extend the box result beyond quantitative separation.

## Counterexamples and limits of the methods

| Claim to avoid | Witness or limitation |
| --- | --- |
| Positive measure for two grids at every size | $2[2]\cup3[2]$ has zero measure at $1/4$. Exact LRC asks for $1/5$ here. **1B, executive verdict** |
| Equality-line exclusion from local data | A shifted interval attains the weight bound. Sparse examples with genuine hits and bounded scores can miss at least half the circle. **ATG B–C · 1C §2c** |
| Remove both height and pair-gcd controls freely | Counterexamples persist at finite reduced exponent. Exponentially large primitive coprime triples can carry $N^{2-o(1)}$ weight. **ATG A–B** |
| Energy $o(N^3)$ controls the raw cubic | Logarithmic divergence is possible. Conversely, vanishing distinct-center triples can coexist with positive misses. **ATG B §6 · 1A §4** |
| Small pair errors imply small triple errors | Vanishing cross-role absolute covariance errors coexist with bounded positive mixed-triple excess. **2C** |
| Tensor orbit detects coverage | A cover and a noncover have rationally equivalent $\mathrm{GL}^3$ hit tensors. EMW Theorem 6.6 uses valued-ring power scales, distinct from Fourier dilation. **ATG B–C** |
| Abstract prime symmetries force cancellation | [prime-swap](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-swap) allows frequency interchange at ordinary $1/p$ divisibility. Actual counts supply additional constraints in [prime-telescope](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-telescope). |
| Pairwise step separation suffices in higher rank | Even proper boxes can retain a short integer relation. **2A §6** |
| Further optimization of the same Poisson inequalities suffices | The 2C mesh optimum is in $(1.52016235,1.52016245)$. Its wider marking family cannot reach $1.52210$. Other marking rules remain open. |

## Yukon scratch reports

Paths are absolute on Yukon. Companion files are beside each report. **Draft / needs audit** applies to new deductions except where a separate audit is identified.

### Literature and arithmetic tensor geometry

- **Dec 18 · Literature** · `/home/ddbb/.t3/scratch/2026-12-18-act-as-the-research-sub-6e20ccfe/report.md` · `check.py`
  - Mixed-score entropy simplification, Kościuszko starting progression of rank $O(J^2)$ and Yi et al. odd signed rank $\ge0.51N-O(\log N)$ on exact-cover sequences after extraction.
- **Dec 20 · ATG A** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-c347956a/report.md` · `tests.py` · [abc-lean](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16)
  - At fixed reduced exponent remove raw height or relative pair gcd separately. Three small-doubling lists remove both above $\mu=1+\alpha$ with a fixed power gap.
  - Height-free mixed extension using existing incidence inputs. Height-free multiplier overlap is conditional on `erdos_szemeredi_three_sets`.
- **Dec 20 · ATG B** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-d75c56c3/report.md` · `prime_test.py`
  - Thin extension beyond $1/3$, sparse critical-line hit scores, exponential-height example, raw cubic divergence and rational tensor equivalence.
- **Dec 20 · ATG C** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-cc813ea0/report.md`
  - EMW frequency interpretation, three-bit orbit test and shifted-interval witness. The $0.38248/p$ criterion for independent divisibility is superseded by [prime-growth](https://github.com/manthedan/lonely-runner/tree/5accc9d255d2ed00737a09214426c7b7949cb28e/prime-growth).

### December 20 · Grids, covariance and Poisson gaps

- **1A · Draft / needs audit** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-7189915c/report.md` · `tables.md` · `reproduce.sh`
  - Positive miss bound for two unshifted grids of lengths $\le(1-\delta)N$ at large $N$, even for growing coprime steps. Farey limits **5.7491%** even extension and **1.6788%** odd extension are family-specific.
  - Critical-height examples have vanishing distinct-center triples. With each $g[\lfloor1.2N\rfloor]$ capped at $\lfloor0.6N\rfloor$, misses at $1/N$ are zero for $N=12$ and $113/100050$ for $N=20$. All 30 winners passed one-swap checks in $[6N]$.
- **1B · Audited by 2A** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-6d81e508/report.md` · `verify.py` · `audit_exact.py` · `finite.py`
  - Elementary exact LRC for $g_1[m_1]\cup g_2[m_2]$. About 1.33M finite checks cover 100,459 witnesses and 1,230,519 denominator cases. With length slack $\delta$, large $N$ gives positive measure at $(1+\delta/4)/N$.
  - Ratner’s theorem gives asymptotic independence for fixed $r$ arbitrary shifts, lengths $O(N)$ and pairwise $\max(g_i,g_j)/\gcd(g_i,g_j)\to\infty$.
- **1C · Audited by 2C for covariance and gaps** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-a4719b5a/report.md` · `coverage.tsv` · `verify_gap.py`
  - Screened 787 [openai/math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) directories, 214 topical and 15 proof finalists. Duffin–Schaeffer valuation-sensitive pair errors, $\nu>1.51334$ and a sparse half-circle miss example.
- **2A · Draft / needs audit** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-df157e7d/report.md` · `checks.txt` · Six scripts passed. Review assigned to 3B.
  - Exact for sufficiently large unions of fixed $r$ initial grids. Two arbitrary translates almost cover iff $o(N)$ substitutions give $g[N]$. Eventual exact LRC if both lengths are $\gg N$.
  - Stability for $N$-subsets of $g[\lfloor CN\rfloor]$ at fixed $C<2$. Quantitative equidistribution for separated generalized arithmetic progressions.
- **2B · Draft / needs audit** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-e8806aee/report.md` · `certificate.tsv` · `tests.out` · Review assigned to 3A.
  - Alternative nine-speed certificate using 29 primes from 11 to 137, lowering the sufficient ceiling from 401. Necessary maximum speed $\le15{,}773{,}235$ for a normalized failure.
- **2C · Draft / needs audit** · `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-31b38e41/report.md` · `replay.sh`
  - Exact rational certificate for $\nu>1.52016235$ at unit mean spacing with ordered off-diagonal pairs. Cyclic perfect difference sets have a step $>1.520148k$ for $k\ge100000$. Includes a Lean plan.
  - Valuation-jump products over $O(\log N)$ primes, exponentially rare near covers for random critical lists and mixed-triple excess despite vanishing pair errors.

## In progress

| Work | Status at handoff |
| --- | --- |
| 3A · Eleven runners | **In progress** · $k=10$ exact LRC and independent review of 2B. |
| 3B · Shifted grids | **In progress** · Audit 2A and extend Ratner and progression arguments to $r$ translates and small-doubling sets. |
| 3C · Poisson gaps | **In progress** · [Branch update](https://github.com/manthedan/lonely-runner/tree/2784738fccfcf3e1474b98ec0e73f6a0100e003f/poisson-gaps/lean) reports 14 results including both 2C bounds. Comparator ran without sandboxing. Confirm final verification before staging. |
| Mac · Claude Fable 5.2 | **In progress** · `fable_ideas_2026_12_20.md` in the Mac directory below. |
| Mac · Gemini Helium | **In progress** · `helium_ideas_2026_12_20.md` in the same directory. |
| Yukon · Helium benchmark | **In progress** · Exact LRC under $r(n)$ arbitrary-height replacements of $[n-1]$. Compare with the existing replacement theorem. |

## Lean and Palomar

**Lean-4.37-verified** · 12 baseline packages · Lean `4.37.0` · [Mathlib `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`](https://github.com/leanprover-community/mathlib4/tree/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
[Formal repository v1.0.0](https://github.com/manthedan/lonely-runner-formal/releases/tag/v1.0.0) · [Version DOI 10.5281/zenodo.25406094](https://doi.org/10.5281/zenodo.25406094) · [Concept DOI 10.5281/zenodo.25406093](https://doi.org/10.5281/zenodo.25406093).

### Seven staged packages

[`manthedan/lonely-runner-formal` · `main` at `d4190ee5299e48ffd871e5f87795281763ceada9`](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9)

| Package | Verified scope | Palomar |
| --- | --- | --- |
| [rank-three](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/rank-three) | Exact rank-three Davenport constant for prime base and uniformly large cofactor | **Palomar-registered** · `PALOMAR-2026-12-19-000264` · v1 |
| [gain55](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/gain55) | All $k\ge2$, $211/(400k)$ clearance with measure $>10^{-14}$ | `awaiting-review` · v2 |
| [uniform-count](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/uniform-count) | Full unconditional Theorems 1 and 2 · 40 exports · 263 files · 29,639 LOC | `awaiting-review` |
| [even-cubes](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/even-cubes) | Three unconditional results · even alternating liminf assumes `PrimitiveFourCycleTypes` | Fixed · 0 preflight warnings · ready to resubmit |
| [interval-cubes](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/interval-cubes) | Unconditional supersaturation, size bound and sharp terminal interval | Fixed · 0 preflight warnings · ready to resubmit |
| [odd-cubes](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/odd-cubes) | Three unconditional results · odd symmetric liminf assumes `PrimitiveFourCycleTypes` | Fixed · 0 preflight warnings · ready to resubmit |
| [coprime-thirds](https://github.com/manthedan/lonely-runner-formal/tree/d4190ee5299e48ffd871e5f87795281763ceada9/coprime-thirds) | Five unconditional · two exact alternating-group formulas assume Eberhard–Mellon Lemma 3.2 | Fixed · 0 preflight warnings · ready to resubmit |

### Five completed packages ready to stage

Links pin the verified baselines in [manthedan/lonely-runner](https://github.com/manthedan/lonely-runner). The Poisson upgrade is tracked separately above.

| Package and branch | Commit | Verified scope |
| --- | --- | --- |
| `formalize-odd-normal-coverings` | [`c5852e2529829c985e8761ab119358072b8a18ef`](https://github.com/manthedan/lonely-runner/tree/c5852e2529829c985e8761ab119358072b8a18ef/odd-normal-coverings/lean) | 5 unconditional $7/15$ results · `alternating_liminf` assumes `PrimitiveTypes` |
| `formalize-two-groups` | [`3dd6930914d905f034d01e70746031659ac1d16f`](https://github.com/manthedan/lonely-runner/tree/3dd6930914d905f034d01e70746031659ac1d16f/two-groups/lean) | 13/13 unconditional · Long–Wagner 1.7, nonabelian 2-groups and $C_{16}$ counterexample |
| `formalize-group-cubes` | [`ecfae888df1f9cb354bde8ef6a02b49c53a348ec`](https://github.com/manthedan/lonely-runner/tree/ecfae888df1f9cb354bde8ef6a02b49c53a348ec/group-cubes/lean) | 14/14 unconditional · finite abelian rigidity at $5/8$, $2/3$ and $3/4$ |
| `formalize-poisson-gaps` | [`f582f68313343e6fb711a07e80ce583a6e96ee09`](https://github.com/manthedan/lonely-runner/tree/f582f68313343e6fb711a07e80ce583a6e96ee09/poisson-gaps/lean) | 9/9 unconditional · $\nu>1.51004$ · 3C update at `2784738fccfcf3e1474b98ec0e73f6a0100e003f` |
| `formalize-bounded-height-replacement` | [`08a5181413af5e94fc589026ea4f6b4f63249bd3`](https://github.com/manthedan/lonely-runner/tree/08a5181413af5e94fc589026ea4f6b4f63249bd3/bounded-height/lean) | 5/5 unconditional · [bounded-height/replacement.md](https://github.com/manthedan/lonely-runner/blob/5accc9d255d2ed00737a09214426c7b7949cb28e/bounded-height/replacement.md) §§1–7, exact clearance and matching near arbitrary dilates |

### Mac reference files

- Directory `/Users/macthedan/.t3/scratch/2026-12-15-can-you-examine-the-recent-89ae3468/`
- `formalization_triage_2026_12_19.md` covers 466 entries. Its first five recommendations are complete. The general symmetric `coprime-odd` Fourier argument remains separate.
- `lonely-runner-formal/README.md` records the staged theorem statements and explicit classification assumptions.
