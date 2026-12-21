# Components and masses

[Results](README.md) · [Residue classes](siblings.md)

## 1. Ordering

For real recurrence the positive classes and their occupied direction cosets correspond under every projection to a residue, preserving their rates and time direction spaces. See [the class correspondence](../prime-hidden/profiles.md#2-real-classes-and-marking) and [the coset statement](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). Use these identifications in $`\mathbb R\times (n!)^{-1}K`$ by scaling that region to the ordinary one. In particular each positive coset corresponds to one in every cell $`a+K`$, by looking inside a common larger region. The identifications compose, since they are given by membership on the retained points. Two nested regions with positive rational scalings can likewise be compared in a common enlargement. This gives the ordered cosets in the whole process, transporting the order under translations and positive rational dilations. Uniform random orders on finite sets of ties preserve all the symmetries.

We use the [same ordering construction on the finite side](../finite-blocks/components.md#1-rates-and-ordering). Components of an extension project to ergodic components of a factor. The input results for each individual marked coset apply on this extension. Indeed after imposing a positive rate threshold the marginal with a specified index is dominated by summation over the finitely many eligible choices. This domination passes to almost sure statements on components by disintegration. On the real side the class containing any such coset also meets the threshold. When needed one may include the marked class.

For any fixed selection equivariant under the affine action on this extension we use the [component rate formula](../finite-blocks/components.md#1-rates-and-ordering). Its rate on every mark test is unchanged by all translations and dilations. Its counts on enlarged finite cells, divided by their volume, converge in mean square to the product of the rate and the time length. Equivalently the variance about the random rate times volume equals mean count. The calculation uses domination by the ambient pair measure, so applies also to selections using the additional orderings.

## 2. The real mass

Work in a component for real translations. For one ordinary coset use the [stationary hidden coordinates](../prime-hidden/coordinates.md), so the pairs $`(s,y)`$ belong to a translate of a lattice $`\mathcal D`$ of covolume one in $`\mathbb R\times H`$. Write $`T`$ for the quotient by this lattice. Its Haar probability gives the law of the translate. Each candidate $`(s,y)`$ specifies the entire translate, namely its own class in $`T`$. Therefore the mean given the translate has the mass $`w=c_i f(y)`$ at this site. In detail, integrating a test of the site and translate against the joint intensity gives

```math
\int \phi(s,y,[(s,y)])\,c_i f(y)\,ds\,dy.
```

Integrating first over a uniform translate then summing over its sites with those masses gives exactly the same expression. Null changes of $`f`$ affect no candidates almost surely.

These assertions can use an ergodic extension of the real component. The masses on actual points and the large-site events $`g_i`$ already have intrinsic versions. To see this, join any two such extensions independently given the original sample and take ergodic components, as in [uniqueness of coordinates](../prime-hidden/coordinates.md#2-stationary-coordinates). In each joining component the two hidden locations, in common coordinates, differ by a fixed translation. Their marginal laws are the two original ergodic laws, so their densities correspond by this translation. Their full candidate translates correspond too, using one actual point. This proves equality of the masses and events including under two copies of the same extension. A variable whose conditional independent copies agree is measurable on the base. All the constructions can use measurable disintegrations and countably many tests. For instance the large sites in a bounded window have finite expected number, bounded by $`c_i|I|/\tau`$.

Under projection to label $`j\bmod d`$, the new coordinates are $`(s/d,y/d)`$ on retained points. The full lattice maps to itself in the rational identification. In pulled-back coordinates the new density is exactly

```math
f^{(j)}(y/d)=f(y)1_{\{F(y)\equiv j\bmod d\}}, \tag{5}
```

where $`F(y)`$ here denotes the finite label function of the real hidden coordinate. See [the partition identity](../prime-hidden/partitions.md#1-a-partition-by-residues). The rate stays $`c_i`$, proving preservation of the mass on every retained point. The intrinsic definition gives the same result after passing down from the extensions. In particular marking each actual point by this mass gives an equivariant selection at every threshold. The argument with enlarged cells in §1 gives equivariance on the full group. Translating by a member of $`K`$ leaves the ordinary time configuration unchanged and preserves the large-site event as well.

## 3. The finite mass

For a component for translations in $`F`$ use [the hidden positions](../finite-blocks/components.md#2-the-lattice-of-one-coset) and [the prediction formula](../prime-dual/prediction.md#2-prediction-of-both-coordinates). The same joining argument, now with [uniqueness for the finite action](../prime-dual/coordinates.md#2-stationary-positions), gives intrinsic masses and events. The total mass function $`w(y)`$ there is the increasing limit of the densities on growing time windows. It vanishes off the used domain. The time $`S(y)`$ is specified almost everywhere on $`\{w>0\}`$. A translation or rational dilation carries this formula to the corresponding one in the image component. Indeed it transports the translate as well as the observed points, preserves uniformity of the translate and carries the lattice isomorphically to the new lattice. Hence this selection too is equivariant.

For each direction the mass on an actual point is strictly positive almost surely by the intensity formula. Consequently $`b_i(1/n)\to0`$ almost surely by monotonicity and intensity. The rate of a coset outside the first $`m`$ indices tends to zero in sum as $`m\to\infty`$. All rate variables are in $`\mathcal I_G`$.
