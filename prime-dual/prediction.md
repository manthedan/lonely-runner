# Conditional prediction

[Results](README.md) · [Coordinates](coordinates.md)

Let $`\mathcal K_F`$ be the Kronecker factor for $`F`$ in its ergodic components, including the component itself. It is generated within each component by the eigenfunctions of translations by $`F`$. Let $`Y`$ be the points in nonsingleton finite-displacement classes and $`Z=X-Y`$.

## 1. The residual conditional mean

As in [the real factor argument](../prime-peaks/prediction.md#1-the-factor), conditional expectation in $`L^2`$ is the projection onto the pure point subspace. This follows in each component since eigenfunctions have constant modulus and are closed under products and conjugates. For measurability use a countable dense family of bounded observables, list atoms of their spectral measures in each component, and take modulated averages over the exhausting compact subgroups $`A_n`$ to obtain each eigenprojection. The spectral theorem or projection onto the decreasing invariant subspaces after modulation gives convergence. These conditional expectations commute with passing to a stationary extension. Almost every ergodic component of the extension projects to an ergodic component, and in each such component the subspace from the factor reduces translations, hence also spectral projections.

The selection $`Z`$ is equivariant. Conditional on its rate $`w_Z>0`$, the process $`Z`$ has the original symmetries and product pairs by [the marking argument](classes.md#2-restrictions-and-component-laws). In the original component every nonzero atom of a displacement measure of $`Z_I`$ would also be one for $`X_I`$. There are no observed pairs in $`Z_I`$ at the latter countable set, almost surely for rational windows by [the partition](classes.md#1-marking-classes). Thus no such atom can occur for $`Z_I`$, also in its own components after the conditioning. Indeed the conditional components are obtained from the original ergodic components since the conditioning is invariant, and projection to $`Z`$ carries ergodic laws to ergodic laws.

By [the Wiener test](scales.md#3-a-finite-coordinate-wiener-test), there are no peaks for $`Z_I`$. Applying the factor property to its centered counts and exhausting the rational windows gives

```math
\mathbb E[Z\mid\mathcal K_F]
  =w_Z\,ds\,dz. \tag{13}
```

This includes the immediate case of zero rate.


## 2. Prediction of both coordinates

Use a positive lower threshold for the rate of the occupied [rational cosets](cosets.md). There are finitely many above the threshold by (5). Their union is measurable in the original process by the intrinsic component constructions. Pass to a stationary extension ordering this finite list uniformly and giving each coset the positions of [the coordinate theorem](coordinates.md#2-stationary-positions). Indeed one can fix the number first and take a conditionally independent product of the extensions given the ordered process. Each marginal on one coset is dominated by a constant times its single-marking law. Its density relative to that law is invariant, so the ergodic component description is unchanged.

In a typical ergodic component of this extension, for each listed coset the lattice translate in $`F\times H`$ is $`\mathcal K_F`$-measurable. Indeed the quotient characters generate its Borel field and pull back to eigenfunctions. Its points can be enumerated measurably using the indicated fundamental domain. Each candidate $`(z,y)`$ has only one possible time $`S(y)`$ by [the position rule (12)](coordinates.md#3-time-is-a-function-of-position), extending the function arbitrarily on the unused set. Thus the conditional mean of the selected process on $`\mathcal K_F`$ is purely atomic on $`G`$. This holds in the original process by the factor property. Decrease the threshold to zero along a sequence. The positive cosets exhaust $`Y`$, so the increasing limit gives a purely atomic conditional mean for $`Y`$.

Combining with (13),

```math
\Theta=\mathbb E[X\mid\mathcal K_F]
  =\mathbb E[Y\mid\mathcal K_F]+w_Z\,ds\,dz. \tag{14}
```

Actual points of $`Y`$ all lie at atoms of $`\Theta`$, and no points of $`Z`$ do. Indeed one may enumerate the atoms of $`\Theta`$ on the conditioning factor and apply the two conditional means on compact exhaustions.

There is also a formula for the prediction of a single selected coset given just its own lattice translate in an ergodic extension. Write $`\mathcal D+b`$ for this translate. Its conditional mean on $`G`$ is

```math
\sum_{(z,y)\in\mathcal D+b}
f_\mathbb R(y)\delta_{(S(y),z)}. \tag{15}
```

To verify it test against any bounded function of the translate. At each position $`(z,y)`$ that translate is already determined, so (11) and (12) give exactly the expectation of the candidate sum by the fundamental domain formula. The larger factor in (14) could give additional information on the occupancies.


## 3. The component conclusion

Fix a bounded time window $`I`$ of positive length. In almost every $`F`$-component, if $`Y`$ has positive rate then $`\Theta_I`$ has atoms almost surely by (14). Indeed some positive class is present, and meets every rational subinterval of $`I`$ in infinitely many points. Thus the conditional mean differs from $`m_I\,dz`$, and there is a nonconstant eigenprojection in the linear counts on $`I`$, giving a peak of $`\sigma_I`$. Moreover a pair of distinct members of that class in $`I`$ gives an atom of $`\gamma_I`$ at a nonzero displacement.

Conversely in a component where $`Y`$ has rate zero, it is empty almost surely by the first moment. Then $`\Theta_I=m_I\,dz`$ by (13), ruling out every centered peak. A nonzero displacement atom is impossible, since any observed pair at such a displacement would belong to $`Y`$. This proves the almost sure equivalences. They are simultaneous for all rational windows. Statements for additional fixed windows follow by the same argument, using the definition of the component spectrum from a countable family of cell tests.
