# Conditioning on the frames

[Results](README.md) · [Local changes](local.md)

## 1. Information in the local frames

At any finite place $`p`$, take the two partial subspaces of [Local changes](local.md) in coordinates of the basis $`F_{p,1}`$ of [the local frames](../real-hulls/modules.md#2-local-frames). Include their domains of definition. Their coordinates can be added to the base $`\theta`$ there with all histories. Indeed these data are unchanged at the given place by the allowed dilations outside $`J_p\cup\{p\}`$ since the frame itself is transported by the same scalar when its module scales. Explicitly, for $`\ell`$ outside that list, $`F_{p,\ell}=F_{p,1}`$ in the module construction. After $`D_{1/\ell}`$ the new basis is $`F_{p,1}/\ell`$.

In particular, in any integral representative of the lattice quotient, these directions in the reduction of the rational lattice are recovered using the local matrix of the representative. If this matrix is uniform given its determinant and the base including the direction coordinates, the hyperplane when defined is uniform and so is the line when defined. This follows from transitivity of $`SL_r(\mathbb F_p)`$ on each set of subspaces and lifting elementary operations. The assertion concerns the two separate marginals. One may fill an undefined direction by a fixed default in the coordinates of $`F_{p,1}`$ **before** reading the representative.

## 2. A class of observations

Integrate $`h`$ with $`dh/h`$ and restrict to any compact subinterval of $`(0,\infty)`$ when needed for finite measure. Allow as observations

* the width and the [residue observation](../residue-phases/README.md#2-conditional-bounds), including the finite translation component,
* the compensated real lattices up to isometries of the quotient coordinates, with the partial directions in their reductions,
* any countable list of measurable statistics of sample and width unchanged by $`(X,h)\mapsto(D_d X,dh)`$ for all positive rationals supported outside a finite set of primes fixed under all translations and dilations. The exceptional prime list itself may be observed.

Use only the intrinsic data in the second item, omitting defaults when directions are undefined. Each statistic can have its own exceptional set.

**Proposition 3.** The [first intensity and conditional bounds (2)–(3)](../residue-phases/README.md#2-conditional-bounds) still hold given these observations, with the original $`U_R(I),U_F(I)`$.

A statistic from the last item with exceptional set $`S`$ is invariant under finite translations outside $`S`$. For $`z`$ supported at $`\ell\notin S`$, take $`d_n\to1`$ positive rational supported outside $`S`$ with $`\nu_\ell(d_n)\to+\infty`$. Multiply $`\ell^n`$ by integer powers of two other primes outside $`S`$, using density of their generated log group. The mean absolute change of a bounded test under translation by $`z`$ on a bounded log-width interval equals that for $`d_n z`$ on the shifted interval. This tends to zero by continuity in mean of translations on a larger interval, since $`d_n z\to0`$. Such continuity follows by averaging the integral over an additional translation in a fixed compact open subgroup and using translation continuity on that subgroup for each sample. This proves invariance for one place and then for all the indicated translations by density. Work separately at each possible value of $`S`$.

A fixed local direction at $`\ell`$ is unchanged by translations in $`p^{-1}K`$ for $`p\notin J_\ell\cup\{\ell\}`$ in the common rational space. Apply $`D_p`$ to turn the change into a translation in $`K`$, then use [the scaling property](local.md#1-definitions-in-one-coset) in both samples. The same applies to the quotient metric at infinity outside its user list.

For the lattice itself and any fixed finite set of its reductions there is exact agreement under a uniform translation in $`p^{-1}K`$ with probability tending to one for an independent harmonic prime $`p\le P`$. In fact these are two children of $`D_p X`$ related by a change of residue. By [Local changes §2](local.md#2-an-ordinary-prime-step) the preimages of a fraction tending to one of all children use the same modules at **all** places and the same real metric. The original child is one of these with probability tending to one by translation invariance. All finitely many specified directions agree by the preceding paragraph with probability tending to one. This also proves the approximation for the whole lattice with directions by $`L^2`$ approximation using finite lists.

## 3. The projection argument

It suffices to test products of bounded functions of finitely many observations and to fix the exceptional lists used. Take the integer $`M`$ to be the product of sufficiently high powers of the finitely many exceptional primes in the last item. Each of the corresponding tests can be approximated in $`L^2`$ by averaging over the integral translations at those primes divisible by $`M`$, by continuity in mean. These approximations are unchanged under all translations in $`(M/p)K`$ for $`p`$ outside the exceptional sets used.

The other tests change in mean square by a vanishing amount on average under translations in this subgroup for a harmonic prime tending to infinity. For the lattices use §2, or the fact that the mean square change for a subgroup is no more than that for the whole compact group, by orthogonal projection. For the residue observation this is [the approximation (11)](../residue-phases/joint.md#1-the-observation). Telescope bounded products to get the assertion for the joint test after approximation.

Average the point counts of an equivariant selection over the same subgroup. They converge in mean square to the invariant intensity on bounded interval, compact open label and mark tests, by [the variance calculation](../pair-criteria/observations.md#2-components-and-translates-of-residue-observations). This uses fixed $`M`$ and the enlarged volume at least $`p/M`$. For the large-site indicators in either direction, use [the phase averages](../residue-phases/joint.md#2-a-single-phase-at-a-time). Both indicators are invariant under $`K`$ translations since the tests use the whole cell and the masses are intrinsic. Thus the smaller subgroup has the same averaging effect as $`p^{-1}K`$ for $`p\nmid M`$. The averages converge in mean square to the respective component probabilities. Self-adjointness now gives the stated conditional identities against the approximating products, then against the original tests by taking the approximation error to zero. Use the low-mass selections and the infima over thresholds as in the cited proof.
