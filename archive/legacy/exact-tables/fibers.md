# Lifting over one coordinate

[Main results](README.md) · [Notation and joint law](colors.md#3-a-common-space)

## 1. The joint group

We supply the group details needed for [the color argument](colors.md#4-the-joint-law-on-the-forms). Use the weight grading and the groups $`F_n,H_n`$ there, and let $`\Delta_n=H_n\cap\Lambda_n^s`$. The Lie algebra of $`H_n`$ is rational and graded since the generators $`W_{i,I}`$ are integral and homogeneous in weight. It exponentiates to a closed connected simply connected subgroup by the finite nilpotent group law in exponential coordinates. The logarithm of $`\Delta_n`$ is exactly the intersection of this Lie algebra with $`(M_n L_n)^s`$. It is a full additive lattice, the direct sum of its weight components. In each component take an integral basis of this lattice and order the resulting basis by increasing weight.

The ordered exponential coordinates in this basis parametrize the group bijectively, and the lattice consists exactly of integral ordered coordinates. In fact modulo higher weights the leading coordinates add. Remove their exponentials on the left successively, staying inside the subgroup and also inside its lattice for a lattice input. This gives the coordinates and the integrality assertion by induction. Reduction by lattice elements on the right successively puts all coordinates in $`[0,1)`$, showing compactness of the quotient. Each basis tail is an ideal since brackets strictly increase weight. This supplies a rational Mal'cev basis adapted to the filtration in the equidistribution argument. The same reasoning applies to $`F_n,\Lambda_n`$. The map $`Y_n=H_n/\Delta_n\to X_n^s`$ is injective and is a homeomorphism onto its compact image.

The level projections $`F_l\to F_n`$ for $`l\ge n`$ induce surjections $`H_l\to H_n`$ since every generating vector downstairs lifts. They induce maps of the compact quotients since the lattices map into the corresponding lattices. These maps carry invariant probabilities to invariant probabilities by surjectivity. We use the associated inverse limits with their compatible probability laws.

For a vector $`v\in\mathbb R^d`$ define

```math
\Phi_v(h)=\left(\delta_{u_j(v)}h\right)_{j=1}^s
  \qquad(h\in F_n).
```

This is a homomorphism into $`H_n`$ since the image of the $`i`$th generator in the Lie algebra is $`\sum_I v^I W_{i,I}`$. It commutes with the projections, and if $`v`$ is integral it maps $`\Lambda_n`$ into $`\Delta_n`$. In particular for any slot $`j`$, choose an integer $`v`$ such that $`u_j(v)=1`$. Such a vector exists by the content-one hypothesis. Then $`\Phi_v`$ is a section of the $`j`$th projection at every level. Hence that projection carries the joint Haar law to the one-slot law and is a smooth submersion on the compact quotients.

## 2. The conditional law

Write $`\pi`$ for the projection from level $`l`$ to $`n`$ in either group. Set

```math
P=\pi^{-1}(\Lambda_n)\subset F_l,\qquad
R=\pi^{-1}(\Delta_n)\subset H_l.
```

The identity fibers of the quotient maps are $`P/\Lambda_l`$ and $`R/\Delta_l`$. These fibers are compact. The unique invariant probabilities on them include any disconnected sheets with their invariant weights. To justify this description, the groups $`P,R`$ are closed subgroups of simply connected nilpotent Lie groups and are unimodular. Indeed the adjoint action on their Lie algebras is unipotent. Since the stabilizers are discrete, Haar measure descends to locally finite invariant measure on the quotients, unique up to scale by lifting through the local charts. Translate the normalized probabilities to all other fibers by any group lift of a representative downstairs. This is well defined by invariance, with measurable choices available in local sections of the submersions. Integrating over the base gives the invariant probability upstairs, so these are conditional laws.

The $`j`$th projection maps $`R`$ **onto** $`P`$. To lift $`h\in P`$, use $`\Phi_v(h)`$ for the integral vector chosen in §1. Its projection to level $`n`$ belongs to $`\Delta_n`$, as required. Consequently the invariant law on $`R/\Delta_l`$ pushes to the invariant law on $`P/\Lambda_l`$. Left translation gives the same conclusion at every base point. Passing to all $`l`$ shows that, conditional on a joint point of $`Y_n`$, the law in a single slot of $`Y_\infty`$ is precisely the one-slot law conditional on the corresponding point of $`X_n`$. The argument with $`P,R`$ is needed because the connected kernels alone need not fill the fibers.

## 3. Residues and prime restrictions

Conditional on $`r`$ modulo $`Q`$ for the uniform profinite input $`r\in\widehat{\mathbb Z}^d`$, a single $`u_j(r)`$ is uniform in its prescribed class modulo $`Q`$. This follows by translating $`Q\widehat{\mathbb Z}^d`$ and using the same integral section. All primes not dividing $`Q`$ retain their unconditional laws on the input. In particular if the primes up to $`P_0`$ all divide $`Q`$, failure of any remaining primitivity test has conditional probability at most $`\sum_{p>P_0}p^{-d}`$ for $`d\ge2`$.

Combining these two facts with §2, condition on the entire real input, its residue vector modulo $`Q`$ and the point of $`Y_n`$. In each slot the remaining coordinates have exactly their one-slot conditional law given the corresponding real position, residue modulo $`Q`$ and $`X_n`$ coordinate. This assertion is for the product law **before** imposing the remaining prime tests. The latter will be charged separately, along with any failures in the slots.
