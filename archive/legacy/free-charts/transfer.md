# Suppression on the original points

[Theorems](README.md) · [Averaging](averaging.md) · [Frames](frames.md)

## 1. Fixed boxes under random changes

We extend [Aligned Pairs, Theorem 1](../aligned-pairs/README.md#1-finite-tests) with $`Y`$ the largest union here, $`Z=X\setminus Y`$. Order a realizing family as in [Averaging](averaging.md#1-allowed-observations). Use its real blocks pooled as in [Frames](frames.md#1-real-blocks), and the usual blocks within each finite list. All pairs and single point counts in the theorem, including the tests on $`Z`$, are taken in the original coordinates.

Take finitely many blocks $`A`$ from finitely many lists, using just the portions in the chosen lists. Such unions exhaust $`Y`$ and can be specified by invariant index data. In the construction of [the averaging law](../aligned-pairs/means.md#1-the-finite-pieces) use one representative for each real block and the finite representatives as in [Frames §3](frames.md#3-adding-the-finite-lists). This gives the pieces, the base $`\Theta`$, the width $`h`$ and the conditional Haar laws used there. The original positive affine-invariant event and mark rates are included throughout.

For fixed $`R`$ sufficiently large and $`e^{3R}\le h\le e^{4R}`$, the ordinary box after allowing for the translations in (3) of that proof is contained before translation in

```math
W=I\times K,\qquad I=[-D-e^{2R},D+e^{2R}]
\subset [-h/2,h/2].
```

Here $`D`$ is the time radius of the requested test. The image of $`W`$ need not lie in any bounded box. For an integer $`n\ge1`$, use instead

```math
W_{J,n}=
\begin{cases}
  [-n,n]\times K &\text{in a real chart},\\
  I\times(n!)^{-1}K &\text{in a finite chart}.
\end{cases}
```

The volume $`v_{J,n}`$ of points of $`W`$ mapping outside that test decreases to zero almost surely. It can be read from $`h,\Theta`$ by adding the following admissible coordinates before the partition.

* For a real chart include the function $`t\mapsto J(ht)/h`$ modulo null sets. This is invariant under simultaneous dilation of sample and width.
* For a finite chart include, for every $`p,n`$, the fraction of $`a\in\mathbb Z_p`$ whose image $`J_p(a)`$ belongs to $`(n!)^{-1}\mathbb Z_p`$. This is invariant under dilations by all primes except $`p`$, by local conjugation by units. The product of these fractions gives the volume of inputs in $`K`$ mapped into $`(n!)^{-1}K`$, by [locality](locality.md#2-local-dependence).

On each piece the sampling density before translation, at fixed prime $`l`$ and radius parameter $`\lambda`$, uses the normalized short-vector event

```math
\frac{l^b}{B(\lambda)}1_{E_l(\lambda)}
```

of [Aligned Pairs](../aligned-pairs/means.md#1-the-finite-pieces), writing $`b`$ for the number of retained factors. Its conditional expectation given $`h,\Theta`$ is at most one by (2) there. On the ordered data alone the density of the piece before this test relative to the original restricted law is bounded and invariant in the width action outside the fixed exceptional list, as in [Mixed Neighbors](../mixed-neighbors/measure.md#1-a-restricted-measure). It belongs to the observation field of Averaging. So does the **intrinsic** short-vector test, using only defined directions. Indeed the real frames up to isometries with those directions are observed. The finite frames needed for the intrinsic test are read on $`\mathcal I_F`$. Any dependence of the partition on extra frames is integrated out in this assertion, with the retained indices fixed on the piece.

Condition first on the observation field, which also contains the maps. By conditional first intensity, the chance of any such escaping point costs at most $`\alpha(\text{all marks})\,v_{J,n}`$. Now condition this bound times the normalized short-vector test on $`h,\Theta`$. We obtain the same bound in the integral on the piece, uniformly in $`l,\lambda`$. Integrating over the fixed compact width range and sending $`n\to\infty`$ makes it arbitrarily small. This uses the two conditioning assertions in succession. We do not require conditional first intensities given all auxiliary frames.

## 2. Points in the enlarged tests

For fixed $`n,R`$ the normalized probability of seeing any selected point of the corresponding chart in $`W_{J,n}`$ tends to zero as the radii shrink, uniformly in $`l`$ on each piece. We detail the changes to [the disappearance estimate](../mixed-neighbors/measure.md#3-disappearance-in-a-box).

For a selected coset bound the conditional probability given the observation field by the component probability of a candidate of mass at least $`\tau`$ in that test plus the volume of the test times the low-mass rate. This follows from [Averaging §§1–2](averaging.md), and holds with any positive reciprocal integer threshold. Both summands may be evaluated on the auxiliary extension. The bound by the volume times the full rate also holds by using conditional first intensity on the preimage.

There are finitely many lists, each with summable rates. The rates and their low-mass portions are invariant data. We can truncate the cosets, then choose $`\tau`$ small to make the low-mass cost small, outside a set of arbitrarily small mass in the base and width. Take the [comparison, covolume and hidden box cuts](../joint-hulls/windows.md#2-cuts-in-the-two-families) for the remaining cosets. Again this loses arbitrarily little mass, since we have all their admissible coordinates and the comparisons of [Frames](frames.md). After normalization the losses are still small by the conditional bound of one.

On the cuts the short-vector test gives arbitrarily short nonzero vectors in all the required ordinary lattices as $`\lambda\to\infty`$. All comparison constants are fixed and the compensation and its inverse have bounded norms over the width range. Use [the translated-site count](../joint-hulls/windows.md#3-counting-translated-sites) in **each chart separately**. The probability of a large site is at most the component probability of an actual point divided by $`\tau`$. The latter probability is bounded by a term tending to zero with the hidden box error and a fixed constant divided by the number of translates tested. Indeed inside the chosen hidden box one adds consecutive multiples of a short vector, while all sites in the enlarged test have bounded expected count under the uniform phase in this component.

For the real charts the argument uses $`[-n,n]`$ enlarged by one at both ends, irrespective of the width used for compensation. For the finite charts the centered time window of width $`h`$ suffices, and all the finite position shifts belong to $`K\subset(n!)^{-1}K`$. Replacing the finite cell by that subgroup multiplies the finite volume bounds by $`n!`$. These are fixed changes of constants. Choose the hidden error small and then enough translates, with the radii finally small enough to permit them all. This proves the disappearance estimate. With §1 it gives the required loss of the selected lists in the original box.

## 3. Keeping the pair comparison

We check the rest of [Aligned Pairs](../aligned-pairs/README.md#1-finite-tests) in these coordinates.

* The original first intensity of every equivariant selection given the invariant field survives on the averaging measure, since it is unchanged given the observation field of Averaging before translation. Subsequent translations are in original time. The total mass and invariant data estimates use only conditional Haar and the marginal probability that a real direction is undefined. With several real charts the latter is bounded by summing the single-chart errors.
* The change at a prime of agreement uses an original finite translation, the simultaneous dilation of sample and width, and a second original finite translation. In every real chart these are exactly the usual finite translations and dilations. In every finite chart the finite lattice is unchanged by the translations. Its dilation is the specified diagonal action.
  Thus local transport and the [alignment argument](../aligned-neighbors/alignment.md#1-pair-measures-and-transport) apply with **original** pair endpoints. The test of a rational line against its local hyperplane travels under the same exchanges outside the same finite user lists. The original pair bound with bounded densities on each piece supplies the required displacement moments. The conditional estimates for fresh lines use just the law from Frames.
* In the [local tests at a residue](../aligned-neighbors/tilts.md#3-local-tests-at-a-residue) require success in all retained real charts. The fraction failing is still observable on the lattice base, since the same permutation of residues acts in every real chart. Include the individual failures in the conditioning used for first intensity. The cited proof gives exactly the approximation (5) for each finite truncation of the local tests, hence also for these additions. The small mean failure estimate again follows by summing marginal estimates.
* For the [equal-residue test](../aligned-pairs/common.md) the sequence of successors and its gaps concern original points and original times. Their transport at a ratio of primes is therefore exact. Likewise for the [different-residue test](../aligned-pairs/distinct.md) the changes in the two times are in the original coordinates. The proof never tests a gap in a real chart against the time shift in the original points.

This verifies all inputs of the two pair comparisons and the completion by truncating the selected lists. In particular the omitted rates tend to zero by exhaustion of the maximizing union, counting overlaps only once.

Apply [sampling and passage to the limit](../joint-removal/sampling.md) with this extension of the finite tests. The input to that argument is precisely the first intensity, the suppression in an original box, the invariant rates and the clipped pair comparison. Apply the same extension to the cluster processes in [the minimization](../joint-removal/minimum.md). A nonempty maximizing list on a positive part again strictly reduces the total member rate. The argument by outer measure there requires no joint measurable choice of charts across laws. This proves Theorem 2 with the [same numerical consequences](../joint-removal/bounds.md).
