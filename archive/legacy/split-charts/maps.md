# Permutations on selected levels

[Examples](README.md) · [Separation](separation.md)

## 1. The map at one prime

Take a stationary random subset $`\mathcal D`$ of the integers, unbounded in both directions. In the first example use the even or the odd integers with equal probabilities. In the second use independent fair choices of membership at each integer.

View the cosets of $`2^d\mathbb Z_2`$ in $`\mathbb Q_2`$ as balls at depth $`d`$. Conditionally on $`\mathcal D`$ choose a Haar random homeomorphism $`W`$ fixing zero in the group preserving the partitions at all depths in $`\mathcal D`$. More explicitly, match the nested balls of zero to themselves at those depths. At consecutive selected depths $`d,d+L`$, each ball has $`2^L`$ children. Use independent uniform permutations of children at all balls, with the child containing zero matched to itself where applicable. One can order the children by additive residues after choosing an origin in each ball. The law does not depend on the ordering.

Every point lies in some selected ball at zero, and nested images on the finer levels specify its image uniquely. Inverting the permutations along the image balls gives a continuous inverse. The map preserves Haar measure since it matches balls of equal volume on generating partitions. The group is compact by the compatible finite actions between pairs of depths in the selected set, inside balls centered at zero. On these finite trees the stated construction is uniform on the stabilizer of zero by induction. In particular $`W^{-1}`$ has the same conditional law. Both maps are measurable in the construction, for instance by reading each image to successively higher selected depths.

Extend $`W`$ by the identity at all odd primes, keeping the same notation. For each $`a\in F`$ both

```math
b\mapsto W(a+b)-W(a),\qquad
b\mapsto W(W^{-1}(a)+b)-a \tag{2}
```

have the same conditional law as $`W`$. Indeed for the first identity the image of $`a_2`$ is uniform on its orbit, which for $`a_2\ne0`$ is the union of children outside the zero child at the split separating $`a_2`$ from zero. This is the same orbit as for $`-a_2`$. Given the image, translating both origins takes the uniform map with that constraint to a uniform map fixing zero and sending $`-a_2`$ to $`-W(a)_2`$. This follows by a bijection on the finite tree restrictions containing the two paths to the desired precision. Mixing over the orbit proves the claim. Applying it to the inverse gives the second identity.

For positive rational $`q`$ the map $`b\mapsto qW(b/q)`$ has the same law as $`W`$ without conditioning. Indeed it shifts all selected depths by $`\nu_2 q`$ and transports the uniform permutations. In the first example $`W`$ and its inverse have loss at most one, since for consecutive selected depths $`d,d+2`$ distances with valuation $`d`$ or $`d+1`$ have images in the same two levels.

## 2. The point process

Use one coset from [Four Cosets, Model §§1–2](../four-cosets/model.md#1-the-lattice). Its ambient space is $`\mathbb R^2\times F^2`$ with coordinates $`(s,y;z,\beta)`$.

Take the lattice

```math
\Gamma=\{(n g_\infty,n g_f): n\in\mathbb Q^2\}
```

where $`g_\infty`$ is a measurable representative of a Haar real unimodular lattice and $`g_f`$ is independently Haar in $`SL_2(K)`$. Choose an independent uniform translate given $`\Gamma`$, meaning a Haar point of the compact quotient. Retain precisely the points of this translate with

```math
|y|<c/2,\qquad \beta\in K.
```

Write $`X_0`$ for their physical coordinates $`(s,z)`$. Almost surely the projections of all nonzero lattice vectors to each of the two real entries and the physical $`2`$-adic entry are nonzero by [the lattice mean formula](../four-cosets/model.md#1-the-lattice) on a countable exhaustion. The raw process $`X_0`$ is simple. The cited calculation gives its product factorial pair law and full affine invariance. The joint law with the lattice is preserved by translations leaving the lattice fixed.

Independently use the [real map](../four-cosets/maps.md#1-on-the-line) $`J`$ and the map $`W`$ above, independent of one another. Set

```math
X=\{(J(s), W(z)):(s,z)\in X_0\}. \tag{3}
```

The maps preserve volume, so the first and ordered pair intensities are unchanged, by applying the maps on the one and two position variables respectively. They are defined at all the sampled points almost surely by independence and the first intensity. For real translations and scalings the reanchoring and scaling identities of the real map apply. For finite translations we can use (2).

For clarity, subtracting $`(t,a)`$ from the output of (3) uses the source translation by $`(J^{-1}(t), W^{-1}(a))`$. Given the maps this preserves the law of $`X_0`$, so the translated source is still independent of the recentered maps. Dilation likewise uses the dilation on the source and conjugates both maps. These identities prove full affine invariance. They also show that $`\Phi=W^{-1}`$ satisfies the joint requirements in [§1](README.md#1-the-tests), since inversion of the second map of (2) gives exactly (1) for this chart.

## 3. The positive and negative tests

The real map has a joint density on any tuple of distinct fixed nonzero inputs. Those conditions hold for the countable list of raw real times almost surely by the first two moments. This gives the real null-set assertion of Theorem 1, by conditioning on $`X_0`$ and taking a countable union. In particular no two different ordered pairs have the same real difference. By [the recurrence argument](../four-cosets/lists.md#2-no-other-recurrences) this proves $`Y_R=\varnothing`$.

After undoing $`W`$ all finite differences lie in the countable list of physical projections of lattice vectors. This list is fixed in the finite translation components of the extension retaining the lattice. Thus all observed pairs have recurring finite differences almost surely by [the countable-list argument](../four-cosets/lists.md#1-the-unchanged-coordinates). Indeed at fixed lattice every zero-rate value has no occurrences by a first moment argument, exhausting bounded time windows and initial finite cells. The components descend to components of the transformed process.

Every point indeed occurs in pairs and even in the stated collinear sets. At any retained point, given $`m\ge2`$, take a nonzero lattice increment from rows in $`2^d\mathbb Z^2`$ with real hidden coordinate sufficiently small that its first $`m`$ consecutive multiples starting at zero keep the point in the open strip. This is possible for each $`d\ge0`$ by density of the hidden coordinates of those rows, since no nonzero integer row has zero hidden coordinate. The finite hidden condition persists. For a point observed in $`K`$, take $`d`$ sufficiently large that its raw finite $`2`$-adic ball at depth $`d`$ maps into $`\mathbb Z_2`$. Then all $`m`$ observations remain in $`K`$. At every odd prime the differences are integer multiples of the same increment. Since every pair agrees at infinitely many primes almost surely by [Ratio Root](../ratio-root/README.md#1-the-stationary-model), so do all $`m`$ points together.

Finally fix a proposed covering radius. On an event of positive probability of the two maps, any observed point covering zero comes from a raw point with $`|s|\le M`$ and $`z\in 2^{-d}K`$ for fixed $`M,d`$. Indeed the inverse real map is bounded on compact sets up to null sets, and the finite map is a homeomorphism.

Enlarge the resulting box in $`\mathbb R^2\times F^2`$ including the hidden strip by one at each end of each real interval. Take an integer $`j`$ greater than its volume. With positive probability a nonzero integer row has real image of sup norm less than $`1/j`$, by full support of real lattice Haar measure. It has both finite entries integral. If a translate hits the initial box it then has at least $`j`$ points in the enlarged box, by adding this row successively. Given the lattice the expected count there is its volume by uniform translation. On the intersection of the two independent positive-probability events there is therefore a positive probability of no hit. This proves the coverage assertion.
