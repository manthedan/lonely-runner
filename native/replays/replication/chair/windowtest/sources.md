# Reading map and checks for the phase-four synthesis

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

**Status as at 31 December 2026.** These are chair drafts written after the closing assignments were frozen. The independent decisions on the earlier statements do **not** certify these new proofs. No claim of priority or of unrestricted Lonely Runner is made.

## Three questions that can be separated

| Question | Read in this order | Main dependencies | What remains if the external interval argument fails |
|---|---|---|---|
| Can very high speeds or speeds outside the progression do better near the last m positions? | [W1–7](blueprint.md), [K1](compact.md) | Original grid cells, residual count and assignment cost, all reproduced | The finite approximation with a bounded multiplier at every hole, and a positive floor for any dense terminal pattern |
| Where do the safe times lie? | [I](inverse.md), [J](local.md), [R](strips.md), [E](boundary.md) | W, elementary inverse fraction estimate, common direction count | The arc and simultaneous tests, robustness and obstructions, including special evaluations if A and D are retained |
| What if we optimize the locations as well? | [K2–8](compact.md), [V](limit.md), [O](orbits.md) | W, U6, prefix sieve, shell lemma. The limiting constant also needs the transfer in O or V2 | The bounded placement approximation and one-sided set estimate in K. Convergence of the bounded problem would need another proof |

The special applications use the reviewed [even result](../beyond/blueprint.md), [consecutive result](../consecutive/blueprint.md) and [placement result](../placement/blueprint.md), subject to [both rounds of corrections](../../checked4/REVISIONS.md). The strict comparison in (10) needs only the placement improvement and the all-double coefficient. The numerical evaluation of $`\Gamma`$ is open even assuming the limit argument.

## Predecessors and distinctions

1. The [group copying project](https://github.com/SauersML/group-approximation/blob/main/research/copying-prices-multiply.md) motivates charging one action across many sites. See [the earlier comparison](../../references/METHODS.md) for why its group theorem cannot be imported. The actual mechanism in W3–5 is charging one central site per speed and bounding what can be lost by dropping the remaining contacts. It gives absolute integral error and works under selections of time. The route bookkeeping is inspired by [Cairn](https://github.com/SauersML/Cairn).
2. [Pezzullo's stability preprint](https://hexagonmath.org/2612.11205v1) treats the order of the least strict length over a substantial range of edit counts, with arbitrary dilation. The [terminal review §21](../../r4/terminal/blueprint.md) gives precise precedents for the upper construction and for ordinary clearance. The current review could read the landing page but the direct PDF endpoint was unavailable on one web request. We rely on no theorem from that preprint here.
3. The internal project already has [quadratic isolation](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/native/blueprints/THM_QUADRATIC_ISOLATION.md) with the iterated logarithm correction, and [sharp examples](../../../../blueprints/THM_GRID_EDGE.md). K2–7 takes up the **bounded** price case to recover the actual set from a smaller bounded problem. It uses [U6–9](../scattered/blueprint.md), [the prefix sieve](../../../../blueprints/LEM_PREFIX_SIEVE.md), and [the shell lemma](../../../../blueprints/LEM_SHELL_TOWER.md). Those last two are imported project proofs. W3 uses the [original one-sided estimate](https://github.com/manthedan/lonely-runner/blob/5d5344fa8a36202d880a752c02ae01cbb322809e/archive/legacy/bounded-height/replacement.md#2-a-bound-for-nonzero-residues). Prefixes are taken in order of increasing depth. The no-interference argument is extended to the two-failure cells. It would be invalid to use the single-failure test alone to compare the whole set.
4. [Bettin–Chandee, Theorem 1](https://arxiv.org/pdf/1502.00769v1#page=2) gives a quantitative estimate for trilinear sums with separate coefficients. [Pouly, Theorem 1.1](https://hexagonmath.org/pdf/2612.09287v1#page=2) allows bounded weights on general integral linear forms in a box with the two variables of comparable sizes. The earlier 30 December Atlas dossier developed a quantitative variant for comparable ranges. I uses a short interval for n at arbitrary distance from zero, fixed linear forms, a condition on primes missing from the frequency and no rate. We use the differencing idea, but the proof here is by a small divisor of the varying modulus and a direct bound at many primes. We do not assert an improvement to either paper's quantitative estimate.
5. The common direction for all greatest-common-divisor classes in R3–4 was inspired by the 30 December Atlas review supplement on translated grids. The argument is given in full here. The application controls arbitrary test centers on the selected part of the **actual strict set**, at all integer heights. The supplementary tests keep the original radius.
6. The [OpenAI Codex argument for Cinna Davis](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/transfer/) is a particularly close match for the remaining bounded problem. We give the exact translation of this problem into its hypotheses, and [a shorter derivation for this use only](orbits.md). The latter still uses the same split into structured and uniform functions and the same orbit calculation. It needs the [Green–Tao–Ziegler inverse theorem](https://arxiv.org/pdf/1009.3998#page=4) and [Green–Tao Theorem 2.9](https://arxiv.org/pdf/0709.3562#page=13). Compare [the source audit](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/audit/) before attaching any formal-verification claim.
7. For prime sums, products and exponential estimates for primorials one can use [Rosser–Schoenfeld, 1962](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf) or the [prime number theorem](https://dlmf.nist.gov/27.12) and partial summation. E3 needs a positive reciprocal sum on each fixed range of powers, for which the prime number theorem suffices.

## Arithmetic controls and their limits

Run in this directory with Python 3.10 or later and the indicated relative tree. No installed packages are needed.

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict verify.py
python3 -OB -S verify.py | cmp - results.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~

[Exact replay](verify.py) and [saved output](results.txt) compare 36 races and their projections against the project oracle, verify the inverse identities, rational mixed differences and local histogram bound, and exercise the strip count. The extra tests check exclusion of later partners on 27,075 singles and 2,765 pair intervals, the exceptional-site example, divisor counts, 765 sieved score comparisons across residue repetitions, 32 whole-list evaluations, and two extra depths in the tower construction. The comparison of limiting and physical scores on 32 lists is a finite error test at $`N=71`$. It does not certify an asymptotic error coefficient.

The first trial took the integer representative zero when $`F=1`$ in E4, even though the positive chart is close to one. The exact check failed. The corrected test uses k as the closest mapped integer for that endpoint. No theorem changed. There is no numerical test of a nilmanifold transfer or of the value of $`\Gamma`$.
