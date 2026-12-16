# Credit, related work and citation

## Preparation

OpenAI Codex and collaborating AI systems developed the arguments, formal supplement, calculations and exposition under human direction. Attribution to the Lonely Runner project identifies this package. Independent mathematical review is requested. We make no claim of historical priority.

## Related work

* [Xiyu Hu and Yifan Jing, *Near optimal gap in the Lonely Runner Conjecture*](https://arxiv.org/abs/2610.23790), 2026, prove an absolute multiplicative improvement over the elementary bound. Their treatment of excess multiplicity motivated this project.
* [Ali Uyar, *An Explicit Universal Lonely Runner Gap of 2⁻¹¹⁷ and a Machine-Checked Proof in Lean 4*](https://aliuyar.dev/math/lonely-runner-universal-gap/), 2026, gives an explicit estimate and a formalization. [Archived materials](https://doi.org/10.5281/zenodo.24852175).
* [Jiaxuan Ren, *Quantitative Bounds and Local Spectra for the Lonely Runner Problem*](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/1e0dd558a77ad718ff046ba786ff756b3c0e71a8), December 2026, describes related endpoint methods in [G1](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/paired-gap.tex) and [G3](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/large.tex).
* [Lonely Runner project, *A two-percent gain in the Lonely Runner problem*](https://github.com/manthedan/lonely-runner/tree/v0.1.1), 16 December 2026, includes a Lean proof at the smaller radius. The computational preprint uses more flexible inside–outside pairings, weighted prime restrictions and an Euler product whose small-prime factors depend on the position of each integer.

## Sources and terms

The [Lean supplement](../lean/README.md) imports the twelve needed `DoubleGap` modules from the [earlier release](https://github.com/manthedan/lonely-runner/tree/1b1d5d3a16df15e2575f278f7865e4c55f07f574). The new `Gain55` modules adapt its small-case estimate, translation arguments and common-divisor construction. The PDF build tools also adapt that release.

The ten [LonelyRunner modules](../lean/LonelyRunner/) originate in [Ali Uyar's repository, commit 446dcfe](https://github.com/aliuyar1234/verified-math-bounds/tree/446dcfe64dc98fa6cf2015844a116bbc12b0162e/161-lonely-runner-gap/lean/LonelyRunner). As in the earlier release, nine are unchanged. In [TwoRadius.lean](../lean/LonelyRunner/TwoRadius.lean) only the visibility of three lemmas was changed, making `integral_hitCount_on`, `pairMass_excess` and `excessMass_one` public. The floor-integral and lattice-count arguments in [ShiftCore.lean](../lean/DoubleGap/ShiftCore.lean) adapt [Overlap.lean](../lean/LonelyRunner/Overlap.lean). The [upstream license](../lean/LonelyRunner/LICENSE) is included verbatim.

The [MIT license](../LICENSE) covers project code only. The paper, illustration, prose and standalone data files have no separate license grant in this package. Lean, Mathlib, FLINT, python-flint, Pandoc and Typst retain their own terms.

## Suggested citation

Lonely Runner project. *A 5.5 percent gain in the Lonely Runner problem*. Computational preprint for independent review, 16 December 2026. AI-generated under human direction.

For a computational citation, identify the copy used by a repository commit or the SHA-256 checksum of the archive. The earlier two-percent theorem is a separate result.
