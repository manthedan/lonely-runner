# Independent representatives for recurring classes

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The direction lattice of one recurring class has Haar law. If several classes are observed together, their lattices may be related. We identify which classes need to be grouped together in order to use a product of Haar laws. A single short vector at each representative then suffices for the simultaneous coverage estimate.

## 1. Result

Use the [all-prime process](../prime-directions/README.md#1-result) of real intervals with finite marks and speed labels. As in [the marked lattice construction](../prime-contact/lattice.md#1-the-data-in-a-real-component), mark a fixed finite tuple of positive-weight recurring classes, condition on color intensity measures and make the indicated invariant restrictions. For each color we have a real unimodular row lattice $`\Gamma_i`$ in dimension $`r_i\ge2`$ with first coordinate physical, and a system of finite-index changes $`\Gamma_i(t)`$ for positive rational $`t`$. All the assertions at fixed color intensities are for almost every choice of those intensities in the marked law.

Two colors are **linked** if their dimensions agree and some invertible block diagonal map for the splitting $`1+(r_i-1)`$ takes one lattice to a lattice commensurable with the other. Here commensurability means that the intersection has finite index in both.

**Theorem.** The partition into linked blocks is invariant under the rational changes of scale of the process. One may fix the partition and a constant $`M<\infty`$ on a further invariant restriction of positive probability, and choose one representative of each block. On this restriction the following hold.

1. If a representative has a nonzero vector of Euclidean length below $`u`$, every member of its block has one of length below $`M u`$. This is true simultaneously at every rational index.
2. The representatives' ordinary real lattices and entire systems of finite-index changes have product Haar law as defined in [Flags §3](flags.md#3-independence-between-the-representatives). In particular the real lattices and the independent uniform flags at the primes have their product law even across blocks.

The first assertion follows by normalizing the linking maps [using recurrence](flags.md#1-a-relation-preserved-by-the-whole-action). The second uses [the Lie algebra comparison](flags.md#2-comparing-factors-of-a-joining) and [the joining argument](flags.md#3-independence-between-the-representatives). The grouping is made at the fixed parameters of the direction construction.

Here is one consequence. Given $`\gamma>0`$, make the preliminary choices as in [the simultaneous coverage proof](../prime-directions/joining.md#2-applying-coverage) so the selected classes cover the origin with probability at most $`\gamma`$ in each real component where every selected lattice has a sufficiently short nonzero vector. Then it suffices that all **representatives** have a nonzero vector shorter than one new fixed threshold. Their joint probability of this is positive by part 2. Moreover we can require specified divisibility tests on the short vectors at any fixed finite set of primes, whenever these tests are feasible in the individual flags.

## 2. Checks

Run [check.py](check.py) with assertions enabled and Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~

The checks enumerate the families of matrix roots in the Lie algebra argument and test primitive determinant changes in both directions of the prime action. These finite checks do not verify the dynamical inputs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
