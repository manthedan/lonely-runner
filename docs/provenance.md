# Prior work and provenance

## Scope and credit

OpenAI Codex and collaborating AI systems generated the mathematical arguments, Lean formalization, checks and exposition under human direction. Independent human review of the arguments, the correspondence between the manuscript and the formal statements, and the literature comparison is welcome.

This release treats distinct integer velocities and common starting positions. The main theorem and the moving-observer corollaries are formalized in Lean. We make no claim of priority or independent peer review.

## Earlier estimates

* [Xiyu Hu and Yifan Jing, *Near optimal gap in the Lonely Runner Conjecture*](https://arxiv.org/abs/2610.23790), 2026, proved an absolute multiplicative improvement over $`1/(2n)`$. Their excess-dilation argument is the starting point for this project.
* [Ali Uyar](https://aliuyar.dev/math/lonely-runner-universal-gap/), “An Explicit Universal Lonely Runner Gap of $`2^{-117}`$ and a Machine-Checked Proof in Lean 4”, 2026, gives an explicit bound and a formalization. Uyar lists the DOI [10.5281/zenodo.24852175](https://doi.org/10.5281/zenodo.24852175).
* [Jiaxuan Ren, *Quantitative Bounds and Local Spectra for the Lonely Runner Problem*](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/1e0dd558a77ad718ff046ba786ff756b3c0e71a8), December 2026, states $`0.504/n`$ for every $`n\ge2`$ in [G1](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/paired-gap.tex) and $`0.508/n`$ for $`n\ge\exp(\exp(1000))`$ in [G3](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/large.tex). Both give a lower bound of $`10^{-18}`$ on good time. These are comparisons of stated results. This project has not audited Ren's proofs.

All three comparisons count the other runners only. The proof here uses interval endpoint estimates, prime-power translations, division of a large subset by a common divisor, and a multiplicative moment to reach $`0.51/n`$ with good-time measure greater than $`10^{-6}`$. This list is a guide to related work, with no assertion of historical priority.

## Reused sources and terms

The ten modules in [`LonelyRunner/`](../LonelyRunner/) come from [Ali Uyar's repository at commit `446dcfe`](https://github.com/aliuyar1234/verified-math-bounds/tree/446dcfe64dc98fa6cf2015844a116bbc12b0162e/161-lonely-runner-gap/lean/LonelyRunner). Nine are byte-for-byte copies. In [TwoRadius.lean](../LonelyRunner/TwoRadius.lean), the only changes make `integral_hitCount_on`, `pairMass_excess` and `excessMass_one` public. The lattice count and floor integrals in [ShiftCore.lean](../DoubleGap/ShiftCore.lean) adapt the arguments of [Overlap.lean](../LonelyRunner/Overlap.lean). Uyar's final numerical bound is not a hypothesis of our theorem.

The [upstream license](../LonelyRunner/LICENSE) is reproduced verbatim. Its closing note on research manuscripts concerns Uyar's papers. Lean and Mathlib retain their own terms.

## License scope

The [MIT license](../LICENSE) covers the new code, including the Lean proofs, scripts, workflow, build configuration and [Typst template](../paper/style.typ). It excludes the [paper source](../paper/two-percent.md), [PDF](../paper/two-percent.pdf), README and prose documentation. This release grants no separate license for those texts.

## Suggested citation

*A two-percent gain in the Lonely Runner problem*. Lonely Runner project, version 0.1.1, 16 December 2026. Manuscript and Lean 4 formalization.

When citing a copy, include the repository URL and tag `v0.1.1` or the specific commit used.
