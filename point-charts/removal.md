# Allowing arbitrary volume factors in the removal theorem

[Statements](README.md) · [Components](components.md) · [Free Charts](../free-charts/README.md)

## 1. A constant volume factor

Work first with any countable family of charts in either coordinate satisfying the symmetries, invertibility and (3). We may condition on the affine-invariant field, as in [Components §1](components.md#1-applying-the-theorem-on-a-component). The original rates and product factorial pairs persist, and the positive volume factors $`C`$ are constants in that law. The same is true of the individual image process with original mark rate replaced by $`C\alpha`$, by [the conditional moments](reconstruction.md#3-the-conditional-intensities). This assertion uses the original input law, before changing the actions.

Use original translations $`T_a`$ subtracting $`a\in U`$. Set $`S_b=T_{J^{-1}(b)}`$ for the chart in question. For bounded nonnegative $`f`$ and an integrable nonnegative weight $`w`$ one has

```math
\begin{aligned}
  \mathbb E\int w(b) f(S_b\omega)\,db
  &= C^{-1}\mathbb E\int w(J(a)) f(T_a\omega)\,da\\
  &= C^{-1}\mathbb E\left[f(\omega)\int w(-J(-a))\,da\right]\\
  &=\mathbb E f\int w(b)\,db.
\end{aligned}
```

Indeed the reanchored value at $`-a`$ is $`-J(a)`$. The two cancellations only need (3). The rest of [Free Charts, Origins §§1–3](../free-charts/origins.md#1-actions-on-charts) uses equivalence of the two measures in changes of null sets. It gives probability-preserving translations for all fixed arguments, with the same invariant field, acting by ordinary subtraction on the image process. In particular $`J^{-1}`$ reanchors under $`S_b`$ and has volume factor $`C^{-1}`$. The other coordinate translations and all dilations are unchanged.

For $`U=\mathbb R`$ we may simply replace $`J`$ with $`CJ`$ from the start. This has unit factor and the same recurrent points by (10), since scaling the recorded differences by a fixed nonzero constant carries atoms to atoms.

## 2. Finite coordinates

We record the changes for $`U=F`$. Apply the finite ratio argument in [Free Charts, Locality](../free-charts/locality.md#1-the-ratio-of-two-displacements) in both directions, under their respective actions. It gives finite-adèlic ratios for both maps almost everywhere. Since input and output measure classes agree, the forward ratio is an idèle almost everywhere. Locality of each map follows as in [Reconstruction §3](reconstruction.md#3-the-conditional-intensities). The inverse local factors at each prime are inverse modulo null sets, with pushforwards proportional to local Haar. Indeed (3) still gives a product measure, so comparison on rectangles applies verbatim to the one-place factor and the complementary factor.

For the observation argument one needs the image of the uniform probability on $`p^{-1}\mathbb Z_p`$ at that prime to be close to uniform there, in mean variation distance as $`p\to\infty`$. Its image is uniform on the image set. Both it and the original uniform probability, conditioned on the intersection, agree whenever this is defined. Their respective masses outside the intersection are bounded in mean by the probabilities of a nonunit at $`p`$ for the forward and inverse ratios, by testing each map on $`p^{-1}K`$. Both bounds tend to zero by the idèle properties. In this comparison the normalization of the local Haar factor cancels.

## 3. The finite tests and the largest list

We detail the use of these changes in the proof of [Free Charts, Theorem 2](../free-charts/README.md#2-conclusions). Fix a countable family with fixed positive finite volume factors in a joint affine law. Take the union of points with recurrence in these charts, always recording the actual points before any change. For this union we claim [Aligned Pairs, Theorem 1](../aligned-pairs/README.md#1-finite-tests), with exactly its original intensities and pair bounds.

* Use finitely many lists and blocks at a time. [Averaging §1](../free-charts/averaging.md#1-allowed-observations) is entirely in the original law and the normalized real charts. Its approximation for observations on the finite maps uses just locality. The only comparison of prime averages on changed finite labels in [Averaging §2](../free-charts/averaging.md#2-a-phase-in-a-finite-chart) is the variation estimate just verified. The marginal phase theorem applies to each image process, which has product pairs at its own rate. The conditional first intensity of an equivariant selection in a box of finite-chart coordinates now costs $`C`$ times that box volume times the original mark rate. Indeed one tests the preimage under $`J`$ and uses (3).
* Use [the joint frames argument](../free-charts/frames.md#3-adding-the-finite-lists). The real family is unchanged. Each finite family uses its own components for the finite translations, with the original invariant field for those translations by §1. Its tests use the same real width and the same rational dilations. In the induction of [Mixed Frames](../mixed-frames/product.md) each single-index estimate comes from the corresponding stationary marginal on a compact range of widths. In particular, the local determinant comparisons use covolume-one normalized lattices. There is no equality of point rates between different indices in these hypotheses. The common dilations, projective comparisons, conditional Haar conclusions and exceptional user lists are unchanged.
* In [Transfer §1](../free-charts/transfer.md#1-fixed-boxes-under-random-changes) the volume of original inputs escaping a given enlargement is computed from the maps, exactly as there. This costs the original rate and decreases to zero as the enlargement grows. For the fixed enlarged boxes in §2, the small-mass contribution and the bound by the full rate use the factor $`C`$ above. For the large sites the bounded expected counts in the uniform phase are those in the image law with its own finite rate. There are only finitely many such constants before taking the radius small, so the disappearance proof with fixed volume and hidden bounds still applies.

* In [Transfer §3](../free-charts/transfer.md#3-keeping-the-pair-comparison) the product comparison is on **original** pairs. Only the real charts are tested at specified finite residues of the original sample. For the finite charts the lattice is unchanged under all the original finite translations, and dilations have their usual action. The pair comparison therefore has exactly the same normalization. The omitted selections are charged at the original rates, summable after assigning each point to the first list containing it. No uniform bound over all $`C`$ is needed.

The claim follows. The maximizing union argument of [Origins §3](../free-charts/origins.md#3-the-changed-process-and-the-union) applies without fixing the factors in advance. Join families independently given the original process, then maximize expected original counts on a unit box by a countable union. The rate is bounded by the original one. The recurrence of a point in an earlier test is unchanged on passing to this extension, by the averaging observation in [Components §1](components.md#1-applying-the-theorem-on-a-component) and (10). Thus the resulting maximal list dominates every test and is read on the original process by using two relatively independent copies. By [Components §2](components.md#2-an-identity-for-the-rates) this is also the largest graph list.

Apply the finite tests after disintegrating this realizing family by the full affine-invariant field, thereby fixing all the factors. The first intensity on the complement of the largest list is precisely the one read on the original affine-invariant data. Indeed the original selection is measurable downstairs, so its invariant rates agree on extension by the same broad averages. The finite tests on each such law are exactly the inputs for [Joint Removal, Sampling](../joint-removal/sampling.md) and [Limits](../joint-removal/limits.md). As there one can work within each conditional law and seek the replacement separately. The procedure applies also to the cluster laws in [the minimization step](../joint-removal/minimum.md), where nonempty recurrence on a positive set would strictly decrease the mean member rate. This proves Theorem 3 including the [interval bound](../joint-removal/bounds.md).
