# Response to the referee of Paper 1

The revision retains the theorem statements and changes the title to *The Sharp Phase Diagram of Random Lonely Runners*. Numbering below follows the report.

## Substantive revisions

**S1.** Theorem 1.2 now specifies the uniform subset. The following paragraph and Section 3 give the deterministic count for arbitrary phases. The slowest runner costs twice the radius, each other runner strictly less than four times the radius. The logarithmic threshold therefore holds through 2980. The report's 2981 cutoff compares with 1/(4k). Against 1/(4k−2) the first strict improvement is 2985, certified by rational log bounds at 2984 and 2985. In [Rifford, Proposition 1](https://arxiv.org/pdf/2111.13688#page=9), d = k−1 and one round ends when the slowest moving runner completes one lap. His zero-phase bound 1/(2k−1) wins through eight million. The probabilistic gain is asymptotic and allows arbitrary fixed phases and positive real speeds.

**S2.** Proposition 3.3 now identifies [Problem 8, display (23)](https://arxiv.org/pdf/2409.20160v3#page=35) as the survey's question. Reflection gives relative density at least δ^k/2 in every centered symmetric window for real speeds. Clipping to the unit period gives at least δ^k/4 relative to the full window at N = 1 for positive integers. The text cites Tao and distinguishes small norms from the large-distance conjecture.

**S3.** Six numbered arguments replace the compressed steps.

- Lemma 5.2 assigns each translated grid point its own lattice and covers the short-vector case by the all-time denominator event.
- Lemma 5.3 counts at most 4h+1 lines and bounds the error after halving by 2h+2.
- Lemma 5.4 proves an exterior gap of 1/20 using opposite floors.
- Lemma 6.4 unfolds the coefficients, proves uniqueness by product Fejér means and gives a shell constant of 4096 and geometric factor 128/127.
- Lemma 6.5 identifies the surviving characters, signed frequencies and multiplier, including disconnected fibers. The smoothing error is at most 28dσ.
- Lemma 6.6 replaces compactness by a grid translation with separation at least 1/3. The loss coefficient can be taken as min(w₀, 1/3).

## Minor revisions

1. “Sharp” reflects leading constants and the tight window. A limiting law remains open.
2. Section 1 brackets the branch reversal between powers 8 and 9 of ten at M = 2k and powers 40 and 60 at M = k^(3/2). Simulations at modest sizes cannot establish the asymptotic transition.
3. Theorem 1.1 specifies the limit, sample size and dependence on η and the bound for (log M)/k.
4. The note before Proposition 4.1 explains the role of the height cutoff in choosing the center.
5. The final table row marks the infinite-rate case as separate.
6. The endpoint count is now Remark 2.1, including in the appendix.
7. Removed the unused initial-interval estimate from Lemma 6.1.
8. Removed the unused aggregate strip estimate from Proposition 6.3.
9. The kernel is Δ, the lap exponent ρ, the test count W, the harmonic bound G₀, the hit set a calligraphic B and the phases ψ.
10. Section 1 adds the stationary observer to relate the two runner conventions.
11. Section 3 uses J > 8 throughout the probabilistic case.
12. The note before the one-lap proof explains why the orbit construction and adjustable threshold remain useful.
13. Reference [6] supplies the v3 date and journal.
14. Alon's result is located through Theorem 25 of the survey. The unconfirmed original theorem number was removed.
15. The integer-population extension cites Kravitz, Theorem 12.3.
16. The paragraph before Proposition 6.2 gives the fixed-dimensional shifted result of [Beck and Everett, Corollary 6](https://arxiv.org/pdf/2609.06259v3#page=9).
17. Reference [7] gives volume 180, Paper 15.
18. References [9] and [10] give Tao's Bohr-set context and the [Hu–Jing deterministic comparison](https://arxiv.org/abs/2610.23790).
19. The disclosure identifies Anthropic and OpenAI language models, explains cross-model AI auditing and records pending human review.
20. The companion adapts the independent audit. It checks 2981, 2982, 3000, 5000, 10000, 100000 and 1000000 at each of 2k, 2k+1 and 2k+5. Directed integer rounding bounds every survival factor and the harmonic sum. Additional tests cover the exponential and rank bounds, convexity through exhaustion, Hoeffding optimization, the Doob exponent, shell normalization, crossover algebra and finite branch order. At k = 10000 the center in millionths lies between 688 and 691 at M = 20000 and between 1143 and 1147 at M = 1000000.
21. Long Markdown paragraphs now break at sentence boundaries. No line exceeds 1000 characters.

## Production checks

Tectonic produced 17 pages without warnings. Normalized words and mathematical expressions agree across both sources. Repository Markdown and MathJax validation, the Typst compatibility build, optimized replay and the verifier AST check passed against commit 72ef57a65352ff03ba0a305393aad002138e5320. These finite checks leave the asymptotic arguments for independent human review.
