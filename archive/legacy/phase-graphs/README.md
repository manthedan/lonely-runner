# A singular phase interaction can involve only one link block

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [joint phase law](../phase-joint/README.md) gave a mixture of Haar measure and singular interactions at a residual pair. We rule out every interaction that meets two or more link blocks. The proof first isolates part of the measure on which each Fourier row in one phase has at most one partner among the other rows. Then the abundance of short rows at one prime forces this correspondence to be rational linear.

## 1. Result

Use [the experiment of Coinciding returns](../phase-coincidence/README.md#1-setup) for a stationary all-prime process with product factorial pairs. Take a finite or countable list of positive-rate cosets of real recurrent classes in the ordered full extension. Assume their phases at time zero have independent Haar law in the real ergodic components. This holds for cosets in distinct [link blocks](../prime-ratios/coverage.md#1-the-classes-to-be-removed) by [the rotation result](../prime-peaks/rotations.md#3-relations-between-several-spaces). Use the same indexing, rate and rank conventions as in the cited experiment, exhausting finite lists and thresholds.

Take ordered pairs of distinct points in the ordinary cell per unit real time of the first point, on bounded windows in the displacement. The first point is residual, meaning that it has no recurring real gap. Condition on the same data $`z`$ as there, including the real ergodic component, the first finite label and the displacement. The same optional extra marks and preserved selections are allowed.

**Theorem 1.** Almost everywhere in the data each singular interaction of positive conditional mass involves only cosets in a single link block. In particular, for cosets in distinct blocks, the conditional law of the phases at the first point is

```math
\alpha_\varnothing(z)\bigotimes_i m_i
  +\sum_i \tau_{i,z}\otimes\bigotimes_{j\ne i}m_j, \tag{1}
```

where $`m_i`$ is Haar probability on phase $`i`$, $`\tau_{i,z}\perp m_i`$ is a finite positive measure and the masses add to one. In particular the conditional expectation of a product of bounded functions on phases in distinct blocks is zero if at least two functions have Haar mean zero.

We do not exclude the individual terms $`\tau_{i,z}`$. The proof uses no covering assumption.

## 2. Proof guide

By the joint phase law it suffices to consider on a finite list any singular interaction $`S`$ with $`|S|\ge2`$ of positive integrated mass. We work with its normalized law $`\rho_z`$ in the notation of [Coinciding returns](../phase-coincidence/README.md#1-setup). It is singular and all its proper projections are product Haar.

1. [Input at a prime](grids.md) gives arbitrarily large sets of short rows of one phase, of almost full size in a lattice box. Conditional on the other phases, each row gives an almost constant character on some event of positive probability.
2. [A positive restriction](limits.md) uses the common return sets to promote this conclusion to a joint one. A weak limit of shifted characters has modulus one on a set of positive probability. On a positive restriction two nearly constant joint characters force uniqueness and rational homogeneity of Fourier partners.
3. [Linearity](linear.md) uses simultaneous differences in the short sets to place the Fourier support of this restriction on a rational graph.
4. [Invariant choices](invariance.md) extracts an intrinsic finite collection of proper subspaces from the existence of such a restriction and proves the membership in a common block. This gives (1).

## 3. Finite checks

Run `python3 -IB check.py` in this directory for [exact small examples](check.py).

* Scalar graph mixtures over three finite fields give 98 events where a conditional character is constant, 39,360 shifts and 56,448 partner tests. These check the single frequency calculation and the homogeneous partner argument where the shifted graph is present.
* In dimension two, periodic subsets of a box give 88,894 simultaneous difference tests, eight choices of primes with complete small differences and 59,536 extensions to larger rational rows.
* On smaller boxes all nonempty subsets give 948 residue energy bounds and 630 complete difference sets in the complementary case.
* Interpolation on rational nodes gives 2,875 evaluations recovering the first moment from a finite run of later moments.

These checks illustrate finite parts of the proof. They do not verify the limiting or measure-theoretic assertions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
