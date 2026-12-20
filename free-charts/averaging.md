# Averaging in both sets of coordinates

[Theorems](README.md) · [Reanchoring](origins.md) · [Frames](frames.md)

Use a countable admissible family realizing the largest union. Order the cosets on all its lists with the [uniform choices](../tree-charts/several.md#1-a-common-observation) independently given the data. We use each list in its own coordinates. The ordinary finite cell for a real list is always $`K`$, and the times for a finite list are always the original times.

The order labels travel on the actual points. Indeed the coset correspondences are equivariant in their own actions, and hence in the original ones by the [change of translation variable](origins.md#2-the-inverse-action). These are assignments to the same points, so their composition is consistent. Uniform order laws are preserved by all these identifications. The integration in (4) of that chapter still works on the ordered extension. In particular all chart actions in a given coordinate share its invariant field. Denote the finite translation field by $`\mathcal I_F`$, and the field invariant for the full affine action by $`\mathcal I`$.

## 1. Allowed observations

Take a width $`h`$ with measure $`dh/h`$. For mean square statements weight this coordinate on an arbitrary compact interval. Sample a prime $`p\le P`$ with probability proportional to $`1/p`$, letting $`P\to\infty`$. Denote averaging over the original finite translations in $`(M/p)K`$ by $`P_{M,p}`$ for a positive integer $`M`$.

Use the following observation field.

* Take $`\mathcal I_F`$, width, and all chart maps.
* For every real chart take the [residue observations and intrinsic real lattices](../real-flags/observations.md#2-a-class-of-observations) used there, including the defined directions.
* Include any countably many statistics of ordered sample and width invariant under $`(D_d, h\mapsto dh)`$ outside a finite list of primes, possibly a different list for each, with each list itself affine-invariant. Include the affine-invariant field.

For a bounded test $`B`$ on these observations one can attain arbitrarily small

```math
\limsup_{P\to\infty}
\mathbb E_p\|P_{M,p}B-B\|_2^2 \tag{5}
```

by the choice of a fixed $`M`$. The bound persists for multiples of $`M`$, by orthogonal projection.

For the first two items except finite charts, use [Real Flags, Observations §§2–3](../real-flags/observations.md#2-a-class-of-observations) with each real chart separately. Its finite translations are unchanged. The last item follows exactly as there by invariance under translations outside the exceptional places and approximation on those places by averages over small subgroups. For a finite chart use [locality](locality.md#2-local-dependence) to test finitely many places. Once again those tests are invariant under translations at all other places, so the same approximation works. The mean continuity here follows by joint measurability and stationarity, by averaging the difference over a compact open subgroup before taking the limit. These arguments work first for bounded generators. Twice the error in (5) before taking the upper limit is mean squared change under the corresponding random translations. Thus telescoping works for bounded products, and $`L^2`$ approximation proves (5).

As in [the projection argument](../real-flags/observations.md#3-the-projection-argument) it follows that, given these observations,

* the first intensity of every equivariant selection $`W`$ of original points is $`dg\,\alpha_W(dx)`$, with the mark rate on $`\mathcal I`$,
* a large-site indicator on a real list for a fixed bounded interval and cell $`K`$ has its real component mean in that chart.

Indeed use self-adjointness against $`B`$ and let the error in (5) decrease to zero. For each fixed $`M`$ the average of the count converges in mean square by the [rate variance bound](../pair-criteria/observations.md#2-components-and-translates-of-residue-observations), since $`p/M\to\infty`$ in probability. For the indicator the average is unchanged from $`M=1`$ for $`p\nmid M`$ by invariance under $`K`$. Use [the sibling estimates](../residue-phases/joint.md#2-a-single-phase-at-a-time). Component means in that assertion are included among the real observations. These results concern the original measure. One may then weight by bounded nonnegative densities on the observations.

## 2. A phase in a finite chart

Fix a finite chart $`J`$, a time interval and one finite coset with its large-site indicator $`G_0`$, now allowing any fixed compact open subgroup of $`F`$ in place of $`K`$ for the finite test. Use the component for its own finite translations $`S_b`$. Let $`u`$ be the component mean. Write $`Q_p`$ for averaging $`S_b`$ over $`p^{-1}\mathbb Z_p`$ **at that place alone**, all other entries zero. Then

```math
\mathbb E_p\|Q_p G_0-u\|_2^2\to0. \tag{6}
```

Indeed on an ergodic extension of the component the indicator is a function on the compact phase space of that coset. For any nonconstant character of this space the frequency $`\xi`$ satisfies $`\sum_{p:\xi_p\in p\mathbb Z_p}1/p<\infty`$, by the [single phase argument](../residue-phases/joint.md#2-a-single-phase-at-a-time). The use of a local coordinate instead of $`\xi\in pK`$ changes at most finitely many primes because $`\xi\in F`$. Thus the character is killed with probability tending to one. Approximate by sums of characters and apply bounded convergence on components. The large-site indicator is intrinsic as in [Components](../residue-phases/components.md), and changing the finite test leaves the phase space unchanged.

For $`p\nmid M`$ compare $`P_{M,p} G_0`$ with $`P_{M,p}Q_p G_0`$. At a fixed sample the first expression averages $`G_0(S_b\omega)`$ with $`b=J(a)`$ for uniform $`a\in(M/p)K`$. This law of $`b`$ has density with respect to Haar. By locality its $`p`$-coordinate is independent of the rest with law $`(J_p)_*{\mathrm{Unif}}(p^{-1}\mathbb Z_p)`$. The second expression uses the same law convolved at $`p`$ with uniform measure on $`p^{-1}\mathbb Z_p`$. The group identities here hold after integration by Fubini, since the first shift has a density and the independent second shift uses a fixed distribution.

The difference is bounded by twice the variation distance in [Locality (1)](locality.md#3-local-volumes), by comparing both laws with the one using a uniform coordinate. This tends to zero in mean square. Since $`u`$ belongs to $`\mathcal I_F`$, (6) and contraction now give

```math
\mathbb E_p\|P_{M,p}G_0-u\|_2^2\to0
```

for every fixed $`M`$. By (5) and self-adjointness, the conditional mean of $`G_0`$ given all the observations in §1 equals $`u`$.

In both directions the low-mass selection is still equivariant, by the mass transport in Components and [reanchoring](origins.md#2-the-inverse-action). Its count in any box in changed coordinates has conditional mean given by the original first intensity of this selection evaluated on the preimage. Indeed the observations include the chart and §1 gives the entire conditional intensity measure. The count thus costs the volume of the changed box times this rate. This also proves equality of the two versions of each such rate by integration against invariant events.
