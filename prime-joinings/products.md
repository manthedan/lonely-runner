# Several lattice factors

[Overview](README.md) · [Averaging](pairs.md)

## 1. Product flags

Use a fixed finite number of lattices $`L_i`$ of ranks $`r_i\ge2`$. Use the [same hypotheses](README.md#2-hypotheses) with the following changes.

* In the absolute continuity condition, use the joint data of the real lattices and all flags, relative to the **product** of their Haar laws.
* In the transport, apply $`T_{q/p}`$ to every factor, with one common displacement $`h`$.

**Product theorem.** Almost surely there is at most one aligned direction in the entire list. For such a direction retain its index $`i`$ as part of $`W`$. Then $`h`$ is independent of $`(b,W)`$ in the sense of the product measure in [the single-factor theorem](README.md#3-the-joint-law). Given these data the lattice laws are independent. Their conditional laws are Haar, except at the indicated index if present, where the primitive vector and marking from (4) there are prescribed.

Indeed the alignment proof applies to each individual factor, as do all descriptions of the invariant rows. For fixed primitive directions of two factors, given their real lattices, the probability under product Haar of both hyperplane tests succeeding at a prime $`p`$ is at most $`1/p^2`$. This follows since the probability of a fixed nonzero vector lying in a uniform hyperplane modulo $`p`$ in dimension $`r`$ is $`(p^{r-1}-1)/(p^r-1)`$. Countably many directions, Borel–Cantelli and absolute continuity give the assertion by the cofinite alternative. Invariance and the same ergodicity argument as in [the normalization](alignment.md#3-propagation-and-normalization) apply to the joint data $`(b,W)`$.

Use products of bounded continuous finite-level tests, taking a common level. For fixed $`p`$ under the reference Haar law, condition on all the real lattices and the hyperplanes at $`p`$. Then for each $`q\ne p`$ the tuple of lines at $`q`$ has the product of uniform line laws, independently for distinct $`q`$. Repeat [the simultaneous concentration estimate](pairs.md#1-sampling-the-new-lines), using all possible tuples of initial markings at the common level. For $`q\ne p`$ the mean replacing the observed test is exactly the product of the individual line means. Consequently the [individual limits](pairs.md#2-individual-samples) and [integrated identity](pairs.md#3-averaging-the-identity) now give the asserted conditional product, since finite products of tests determine probability measures on a finite product of these spaces.
## 2. An invariant marginal

Suppose a probability law of $`(L_i)_i`$ with extra labels $`b`$ has the same absolute continuity on product flags, and is invariant under applying $`T_t`$ simultaneously for every positive rational $`t`$, leaving $`b`$ unchanged. The full marked lattice law is then the product of Haar laws, independent of $`b`$.

To see this, adjoin $`h`$ independently with measure $`dh`$. The change of scale on $`h`$ takes Lebesgue measure to $`p/q`$ times Lebesgue measure and Haar restricted to $`pK`$ to $`q/p`$ times Haar restricted to $`qK`$. Thus the two factors in the transported measure cancel. For each primitive direction, under independent Haar displacement and reference lattice law the probability of agreement at a prime is at most $`1/p^2`$. Absolute continuity and Borel–Cantelli exclude all alignment, and the product theorem gives the claim.

In particular no extra uniformity assumption on the finite coordinates within a flag is required for this conclusion.
