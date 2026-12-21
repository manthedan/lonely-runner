# Which classes can be located from another observation?

[Results](README.md) · [Visible sites](visible.md) · [Deleting a block](deletion.md)

## 1. A dichotomy in real components

Use the [full extension](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) of a stationary all-prime process with product factorial pairs, with optional extra marks. Order the positive-rate cosets of the classes for recurring real gaps as explained below. The order is part of the sample. Choose an affine-invariant observation $`\mathcal D`$ including the real ergodic component of this whole sample. It can for instance contain the whole nonrecurring process, or all processes outside one block.

Fix an index of an occupied coset $`A`$. Use its direction space $`U`$ and drift $`u`$, with

```math
H_A=\{a(u):a\in U^*\}\subseteq\mathbb R
```

where $`U^*`$ is the rational dual. Write $`S_\omega`$ for the group of all real eigenfrequencies of $`\mathcal D`$ in component $`\omega`$, using the convention $`e^{2\pi i s t}`$ for frequency $`s`$. This includes frequencies of nonlinear observations.

**Dichotomy.** In almost every real component where the coset occurs, one of the following holds.

* $`H_A\cap S_\omega=\{0\}`$. The lattice phase of the coset is independent of $`\mathcal D`$ within the component. Given $`\mathcal D`$, the first intensity of the actual coset, including marks, is its ordinary component first intensity.
* $`H_A\cap S_\omega`$ has full rational rank $`\dim U`$. The observations in $`\mathcal D`$ locate all actual points of the coset in a countable list of positions, including the finite coordinates. This list can be obtained from the real Kronecker factor of $`\mathcal D`$.

In the first case every candidate of that coset at any positive atom threshold is invisible to $`\mathcal D`$ in the terminology of [visible sites](visible.md#1-candidate-positions-visible-from-the-residual). In the second case every such candidate is visible. This means the sites are listed, with no claim of knowing all occupancies.

## 2. Ordering on the full extension

Here are details of using [the direction and coset data](../prime-decoding/setting.md#1-the-component-data) at all finite coordinates. The regions with finite coordinates in $`(n!)^{-1}K`$, $`n\ge1`$, give an exhaustion. After simultaneous multiplication by $`n!`$ the process there has the translated ordinary law. Going to an earlier region is a residue projection in these scaled coordinates. There is a bijection of the classes and their positive cosets on restriction, preserving rates per unit volume, rational spaces and drifts in physical units. In particular these objects give consistent point selections on the whole space. They are intrinsic using the marked real components, as in [the construction for prediction](../prime-peaks/prediction.md#3-all-the-selected-locations-are-predicted).

The selections are carried to the corresponding ones by every fixed translation and positive rational dilation. For a finite translation compare in sufficiently large regions stable under it, where the real times do not change. For a dilation use consistency in a region and its scaled image, taking common larger regions as necessary. At each fixed element only countably many identifications are needed. Rational rescaling does not change the rational subspace in the time line.

Order the cosets by decreasing positive rate with ties ordered uniformly on a stationary extension. Each tie is finite and these choices can be carried with the cosets under the actions. Every prescribed index is now equivariant. As in [the passage to ordered components](../prime-decoding/means.md#3-passing-to-all-the-blocks), one can use earlier almost sure results from finite markings at these indices by exhaustion over positive rate thresholds. Indeed the law restricted to such a threshold and projected to the ordinary process with this marking is dominated by a constant times the sum over eligible choices. Almost every real component projects to an ergodic component of that marked law.

## 3. The common frequencies

The group $`S_\omega`$ is a measurable countable family. Indeed one can list the atoms of the component spectral measures of a countable family of bounded generating tests, dense as a family after rational linear combinations. This is the [construction of the Kronecker factor](../prime-peaks/prediction.md#1-the-factor). Since $`\mathcal D`$ includes the component, we use the ordinary spectral data of its image separately in each component.

On translating the sample the group is unchanged in the new component. On dilating by $`q`$ it becomes $`q^{-1}S_\omega`$. This uses the invertible full-space action on the observation and the rescaling of time. Consequently

```math
W=\operatorname{span}_{\mathbb Q}
(H_A\cap S_\omega)
```

is unchanged, as $`H_A`$ is an unchanged rational space.

The [invariant subspace argument](../prime-peaks/rotations.md#2-two-restrictions-from-scaling) gives $`W=0`$ or $`H_A`$. To verify the use of extra component data, take the real quotient body $`K_\infty`$ for $`A`$ from the ordinary cell. Under $`q=1/p`$ the ordinary cell changes by projection to residue zero. Hence $`K_\infty`$ becomes $`K_\infty/p`$ for all sufficiently large primes in each typical component. This is [the real norm scaling](../prime-ratios/maps.md#2-a-real-norm-that-contracts-under-projection) and uses only the marginal marked process.

If $`W`$ is proper and nonzero, pull it back to the rational dual and take the real span $`V`$ there. With $`L`$ the physical evaluation and $`\|\cdot\|_*`$ the dual norm on forms on the quotient by $`u`$, the number

```math
\sup_{0\ne a\in V}
  \frac{|a(u)|}{\|a-a(u)L\|_*}
```

is finite and positive. Indeed $`V`$ annihilates a nonzero rational vector which $`L`$ cannot annihilate, so the denominator vanishes only at zero. A nonzero rational row cannot kill $`u`$. Set this statistic equal to zero off the case considered. It multiplies by $`p`$ under the stated change for every sufficiently large prime, but has the same distribution by the full-space symmetry. This forces it to vanish, proving the assertion about $`W`$. All computations are intrinsic under rational basis change and can be done with measurable rational bases.

## 4. From frequencies to locations

Within a real component, take the [lattice phase](../prime-decoding/setting.md#2-lattice-phases) for the selected coset in the ordinary cell, in an ergodic extension if necessary. In rational coordinates this is a Haar point

```math
\Phi\in(\mathbb R^r\times\mathbb A_f^r)/\mathbb Q^r,
  \qquad r=\dim U,
```

with time direction $`u`$. The frequency of the character indexed by $`a\in\mathbb Q^r`$ as a row is $`a(u)`$ with a common choice of sign. Each possible time is the physical evaluation of the real representative shifted by a rational vector.

If the intersection is zero, every nontrivial phase character is orthogonal to the observation. In fact the conditional expectation of an eigenfunction is either zero or an eigenfunction at the same frequency. Thus the Haar phase is independent of the observation, by character completeness. The same reasoning holds on every larger region of §2, where the group $`H_A`$ in unscaled time is still the same rational subspace.

It follows in the zero case that any specified countable list of times determined by $`\mathcal D`$ almost surely misses every point of $`A`$. For fixed such list, the countable possible times given by the independent phase avoid it almost surely by the continuous real representative. Apply this in all the regions. In particular the conditional intensity given $`\mathcal D`$ has no atoms in time.

To identify this intensity, apply [the conditional count argument](visible.md#2-a-conditional-count-measure) with $`A`$ itself as a point process, first without its extra marks. For this application one does not need $`A`$ to be known to the full Kronecker factor. Only the argument for white covariance and the diffuse part is used, and it applies to any equivariant process with bounded factorial pair density and bounded real component rate. Both hold by domination by the original process. Since the conditional measure is diffuse, it is constant in position with the component rate, the latter known from $`\mathcal D`$. Apply the same argument on each set of extra marks in a countable determining family.

In the full rank case choose $`r`$ linearly independent rational rows whose frequencies lie in $`S_\omega`$. For each, the value of the corresponding phase character is measurable on the real Kronecker factor of $`\mathcal D`$ in the component. Indeed the chosen frequency has an eigenfunction there and the eigenspace is one-dimensional in the joint ergodic extension. The ratio of unit eigenfunctions is constant. The [character formula (1)](../prime-decoding/setting.md#2-lattice-phases) gives the real pairings of these rows with the real representative modulo rational numbers, since the finite fractional parts are rational. The invertible matrix of the rows therefore leaves only countably many possibilities for that representative. This gives a countable list of times including all points of $`A`$ in the region. Again take all regions. The assertion means that the conditional time measure given that Kronecker factor is purely atomic. It can be checked separately in almost every component since the component itself belongs to the factor. Choices of constant phase offsets within an ergodic extension do not affect this conclusion on the projected law.

In this case the conditional intensity given the real Kronecker factor of $`\mathcal D`$ is purely atomic also on full positions. Indeed its second measure off the diagonal has a product Haar bound by the same conditional count argument. Hence equal real times with different finite coordinates have zero mass there. At each time atom there can be only one finite coordinate. The resulting position atoms give the desired measurable list.

Finally, define the candidates of $`A`$ from the atoms of $`\mathbb E[A\mid\mathcal K]`$ on full positions, with positive thresholds as before. In the full rank case these measures are supported on the list just obtained since it is $`\mathcal K`$-measurable. In the zero case no candidate belongs to the atom list of its own conditional carrier intensity given $`\mathcal D`$. Indeed this list is measurable on the real Kronecker factor of $`\mathcal D`$ by [§2 of the visibility proof](visible.md#2-a-conditional-count-measure), whereas an actual point cannot fall on such a list. Every listed candidate would give positive conditional mass to that event. These implications hold on the corresponding component events, which are measurable in the observation. This proves the dichotomy.
