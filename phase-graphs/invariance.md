# Preserved subspaces from an absolutely continuous part

[Linearity](linear.md) · [Theorem](README.md)

## 1. The least dimension

Write $`V=A\oplus B`$ for all the rational rows at the interaction. For a rational linear subspace $`H\subseteq V`$ project the phases onto the compact group dual to $`H`$, meaning that we observe all characters with rows in $`H`$. Write $`\pi_H`$ for this projection. Let $`\sigma_H`$ be the lift of $`\pi_H\rho`$ which is Haar on each fiber. In coordinates given by any rational complement, this is the product of $`\pi_H\rho`$ and Haar on the complementary coordinates.

Call $`H`$ eligible if $`\rho`$ has a nonzero absolutely continuous part with respect to $`\sigma_H`$. By [Lemma 2](linear.md#3-fixed-rows) there is an eligible **proper** subspace. Indeed a nonzero restriction with Fourier support in $`H`$ is Haar along the fibers by Fourier uniqueness, so it is dominated by $`\sigma_H`$. Every eligible $`H`$ has nonzero projection onto each summand of $`V`$. Otherwise $`\pi_H\rho`$ is Haar by the proper marginal property, so $`\sigma_H`$ is Haar, contradicting singularity.

Consider all eligible $`H`$ of minimum dimension. They form a nonempty countable family. Their absolutely continuous parts of $`\rho`$ are mutually singular. To see this, suppose two distinct such spaces $`H_1,H_2`$ give parts with a common nonzero submeasure $`\lambda`$. Use the direct sum

```math
V=J\oplus B_1\oplus B_2\oplus B_3,\qquad
J=H_1\cap H_2,\quad H_i=J\oplus B_i\quad(i=1,2).
```

Since $`\lambda\ll\sigma_{H_2}`$, its marginal on $`J\oplus B_1`$ is absolutely continuous with respect to $`\pi_J\rho`$ times Haar on the $`B_1`$ coordinates. Since $`\lambda\ll\sigma_{H_1}`$ its conditional distribution in the remaining two sets of coordinates is absolutely continuous with respect to their joint Haar law. Thus $`\lambda\ll\sigma_J`$. This makes $`J`$ eligible, contradicting minimality.

The masses of these parts therefore sum to at most one. Take the spaces attaining the largest such mass to get a finite nonempty family $`\mathcal H_z`$ of proper subspaces. Every member has dimension at most $`r=\dim A`$ by Lemma 2 and minimality. The family is measurable. In measurable bases one just enumerates rational subspaces. The lifts are measurable using a chosen rational complement for each on the list, and the Lebesgue decompositions of the two kernels are measurable, for example by computing densities relative to their sum along refining finite partitions generating the Borel sets.

Recall that $`z`$ ranges over data with positive weight of this interaction. This event is preserved by the pair projections, which divide both real and finite coordinates by a prime $`p`$ after restriction to the residue of the first point. The phases change by that scalar up to translation, and the normalized law $`\rho`$ is carried to the target normalized law by [the joint transport and uniqueness](../phase-maps/proof.md#2-subspaces-on-a-singular-interaction). Every rational subspace is unchanged by scalar multiplication, and its projection and the Haar lifts commute with the corresponding affine changes. Thus $`\mathcal H_z`$ is preserved, in the common rational identification of the direction spaces.

## 2. Two finite-family observations

We spell out why the invariant-subspace argument of [Rational identifications](../phase-maps/proof.md#2-subspaces-on-a-singular-interaction) applies also to finite families which are preserved as sets. As there, work on the preserved event of positive weight of this interaction and allow further preserved restrictions. We can take all assertions simultaneously on bounded displacement windows by exhaustion.

* In a single row space $`U_i^*`$ there is no preserved finite family containing a proper nonzero rational subspace on positive measure. Indeed use [the cross pairing and its application](../phase-spans/lattice.md#3-a-cross-pairing), with all other phases disclosed as in [the interaction argument](../phase-maps/proof.md#2-subspaces-on-a-singular-interaction). The only change in the application is to choose for **each** proper nonzero member both an integral nonzero row in it and an integral nonzero vector annihilating it. The maximum of their norms is finite pointwise. Thus the same source and target marginal bounds put all the chosen rows and vectors in a sufficiently large fixed ball on positive weighted mass if any such member exists on positive mass. This uses finiteness almost surely only. At the two ends match any source member to the equal target member. The source row and target vector then have zero pairing, contrary to the cited estimate.
* Between two distinct blocks there is no preserved nonempty finite family of rational isomorphisms of the two direction spaces. To verify this, use the proof of [the map theorem](../phase-maps/README.md#2-results), testing [the two module equalities (5)](../phase-maps/local.md#2-comparing-a-module-with-its-enlargement) for **every** member simultaneously.
 The event of simultaneous success is preserved outside the identical exceptional list there, so the weight removal (6) there holds unchanged. The first module equality holds for all sufficiently large primes at each fixed datum for every map by finiteness. Hence the argument at both ends proves (7) there for simultaneous success. In [the passage to components](../phase-maps/lines.md#2-passing-to-almost-every-component) the resulting set of maps at the ordinary component therefore contains every member at almost every pair. The remaining proof of uniqueness up to scalar and [the real scaling argument](../phase-maps/proof.md#1-passage-to-the-real-directions) concerns this whole component set. Every map in our family must therefore identify the blocks, a contradiction.

## 3. End of the proof

Apply the first observation to the projections of the members of $`\mathcal H_z`$ onto each row space. They must all be full, since they are nonzero. Since each member has dimension at most $`r=\dim A`$, its projection to $`A`$ is an isomorphism. Thus each member is the graph of a rational map out of $`A`$. Its map to every other summand is surjective, and has zero kernel by the first observation applied to the family of these kernels for that summand.

Taking duals, we have a finite nonempty preserved family of rational isomorphisms from each other direction space to the first. The second observation shows that each such coset is in the same link block as the first, on the event of positive weight of this interaction. Here the link grouping is preserved by the pair changes, so this argument also applies to a grouping that varies over the data. This proves [Theorem 1](README.md#1-result).
