# Curve families of small intersection on a row surface

[Main results and proof index](README.md)

Use [the surface setup](surface-blocks.md), with $`D=H^2\ge8`$. All geometric arguments are in characteristic zero. A group of positive exponent means $`N^{u+o(1)}`$ distinct row points for fixed $`u>0`$, with each point represented by $`N^{\rho+o(1)}`$ original rows of degree $`N^{1-o(1)}`$. The row open is chosen to be separated by generic ratio coordinates. We may require each generic tuple of the chosen number of reference columns to separate this open after excluding a proper exceptional locus in the row model depending on the tuple. For clarity at the level of moving curves we discuss that qualification below.

## 1. Which curves can carry groups?

Suppose a family of distinct irreducible curves of bounded degree occurs successively as supports of such groups, with their union carrying the full exponent in a parent list nonconcentrated on every bounded-degree proper subvariety of the surface. Suppose also that $`h=H\cdot C\le2`$ on the curves. The $`H`$-null curves are confined to a fixed finite union as in [Section 2](surface-blocks.md#2-ordinary-pairs). They can be discarded.

Use a moving irreducible family after a further restriction. More explicitly, the curves of bounded degree on the fixed projective model belong to finitely many Hilbert families, and their numerical class is constant in a connected flat family. Zero-dimensional parameter sets account only for a fixed bounded-degree subset and may be discarded. Alternatively take a generic curve using the labels in a component of their parameter closure and use the estimates below for its generic class. In each of the moving families $`C^2\ge0`$ by intersecting two generic members. The index theorem gives $`C^2\le h^2/D<1`$, so $`C^2=0`$. Thus generic members are disjoint and they are fibers of a morphism $`\pi:X\to B`$ to a smooth projective curve, by the graph argument of [Section 1](surface-blocks.md#1-model-assumptions). Write $`F`$ for the fiber class. Outside finitely many exceptional members these curves are smooth fibers.

A separable family of ratios of full relative exponent on the rows of a generic such group and the original columns is impossible. Indeed the power mean gives $`N^{2-o(1)}`$ column pairs with $`N^{u+\rho-o(1)}`$ common represented rows in that family. On $`N^{u-o(1)}`$ or more distinct points of $`C`$ the two rational functions are proportional. For a generic column neither its numerator nor denominator vanishes identically on $`C`$. This follows by avoidance of any one point on $`C`$ by a generic divisor. On a curve of bounded degree the proportionality therefore holds identically, by the bounded zero count. By nonconcentration of the column model it holds for generic column pairs. Proportionality on $`C`$ is closed on the open where the restrictions exist and are nonzero, by testing the two-by-two determinants of evaluations. Hence it also holds at the fixed references except on curves contained in their fixed exceptional loci. But the reference ratios separate the fixed row open, a contradiction. This argument permits taking the groups after any initial choice of references. It uses all original incident edges when restricting to a group.

If $`P\cdot C=0`$ or $`Q\cdot C=0`$, the restricted ratios or their reciprocals have ordinary rank at most three up to scalar factors, since one of the two restricted effective divisors is empty for a generic column. Indeed after a common rational trivialization on the curve the remaining functions are sections of one fixed line bundle of degree at most two. This gives a bounded-rank completion on the group. To justify using rational height here, work on the affine chart of the original kernel after removing common factors and discard the fixed exceptional rows or columns. The evaluations on that chart have polynomial height and are rational, and their rank over $`E`$ is detected by fixed minors. Alternatively take a fixed basis of generic columns and interpolate from their actual evaluations on the group. Thus the [ordinary bounded-rank reduction](../marker-lifts/curve.md#1-two-reductions) gives separability. This reduction allows any positive size exponent on the smaller side, since it uses only two-by-two minors, the divisor bound and the size of $`M`$.

Consequently $`P\cdot C=Q\cdot C=1`$ and $`h=2`$. In case the fibers are rational, this is a common binary linear presentation of the ratios, up to a row multiplier. The curve over $`E`$ contains a rational point from a row in the group and so is a projective line over $`E`$. Here a curve initially obtained geometrically is defined over $`E`$ since it contains a Zariski dense set of $`E`$-rational points. Take any coordinate on that line. All fixed presentations over $`E`$ supply polynomial-height rational coordinates, and one may also interpolate each fractional linear column up to a common row function from boundedly many values. By [the elementary asymmetric line theorem](asymmetric-line.md) we must have

```math
u+\rho\le1/2,\qquad u\le w/2. \tag{1}
```

Indeed $`u+\rho\le(1-\xi)/2`$ is necessary. A separate [refinement](tensor-line.md) gives $`7(u+\rho)+4\xi\le3`$, which will not be needed here.

## 2. A rational fibration

Suppose these fibers are rational. Then $`B`$ has positive genus, since $`X`$ has nonzero connected Picard variety, and all of $`\operatorname{Pic}^0(X)`$ comes from $`B`$. For detail take any line bundle $`L`$ in the family of the $`P_s`$. On the generic fiber $`L`$ has degree one. Hence that fiber has a rational point over the function field of the base and the surface is birational to a product with a projective line. The assertion follows from birational invariance of the Albanese or of the connected Picard variety for smooth projective surfaces. Equivalently resolve the birational map by point blowups and use the direct decomposition of the Picard group after each such blowup.

In particular the fibration is unique up to a base isomorphism. Any other rational fibration would map each of its fibers to a point of $`B`$. It can be taken over $`E`$ by using the Stein factorization of the Albanese map. Indeed an $`E`$-point from the row model gives the origin, and geometrically the Albanese morphism factors through $`B`$ with a nonconstant map from $`B`$ to the Albanese, recovering precisely this connected-fiber map. We shall use the one-variable expansions on this base only when a rational fibration of the indicated kind exists.

We claim that

```math
H-\tfrac32 F\ \text{ is nef}. \tag{2}
```

By [the initial reduction](parameters.md#2-the-test-and-the-split-case) the effective column parameter space has dimension at least two.

Work geometrically. For either class, say $`P`$, use a fixed member's line bundle $`L`$ and set $`V=\pi_*L`$. This is a vector bundle of rank two since it is torsion free on the smooth curve and the generic restriction has degree one. Other members' line bundles are $`L\otimes\pi^*\xi`$ for the nonconstant family of degree-zero twists $`\xi`$. The quotient $`\pi^*V\to L`$ is surjective. Indeed by projection formula each of these members comes from a section of $`V\otimes\xi`$, and there are no common base points. Thus $`L`$ is pulled back from the tautological bundle on $`\mathbb P_B(V)`$, in the quotient convention. The map is birational since it is an isomorphism on the generic line. In particular $`\deg V=P^2`$. Every line quotient of $`V`$ has degree at least one, since its section of the projective bundle meets some but is not contained in a general member, and a line of degree zero cannot have nonzero sections under a nonconstant family of twists. More explicitly on that section the tautological twists have a generically nonzero restriction by absence of common base points, so their degree is positive.

One has $`P^2\ge1`$. For example take one nonzero twisted section of $`V`$, saturate its image as a line subbundle of degree at least zero, and apply the quotient assertion. If $`P^2=1`$, every twisted nonzero section is nowhere zero. There is at most one up to scalar for each twist. Otherwise two independent ones generate generically by the degree bound on sublines and the degree-zero section bound. Their wedge has degree one, so they have dependent values somewhere, giving a vanishing section. Moreover the possible twists belong to a family of dimension at most one. Fix one such subline of degree zero. Every other distinct subline of degree zero maps nontrivially to its quotient of degree one. The new subline is therefore the quotient twisted down by a single point. If $`P^2=Q^2=1`$, both divisors are determined by the same twist parameter up to a fixed translation, and they determine the column function up to scalar. Its effective parameter dimension is thus at most one, excluded above.

On the projective bundle write $`A`$ for the tautological class. A horizontal irreducible curve $`Z`$ of degree $`l=Z\cdot F`$ has either $`l=1`$ or $`Z^2\ge0`$. Indeed the projective bundle formula gives $`A^2=\deg V`$ and $`K=-2A+(2g(B)-2+\deg V)F`$ numerically. Writing $`Z\equiv l A+c F`$ and using adjunction gives

```math
2p_a(Z)-2=l(2g(B)-2)+(1-1/l)Z^2.
```

Apply Riemann–Hurwitz to its normalization. When $`l=1`$ the curve is a section, by finiteness and normality of the base, so $`A\cdot Z\ge1`$. Otherwise $`Z^2\ge0`$ gives $`A\cdot Z\ge l\deg V/2`$. This proves nefness of

```math
P-\min(1,P^2/2) F
```

by pullback. Apply the same calculation to $`Q`$. Since the two squares are positive integers and are not both one, their two coefficients sum to at least $`3/2`$, proving (2).

## 3. Fibers of positive genus

In this case we have the stronger estimate

```math
H-(D/4)F\ \text{ is nef}. \tag{3}
```

For a general member of either moving system, say $`P_s`$, the horizontal part is a section of $`\pi`$, since the intersection with $`F`$ is one. It varies in an irreducible family after restricting the parameter open. The remaining components are general fibers, possibly repeated, since there are only finitely many non-smooth fibers and no common component.

The Albanese map of $`X`$ is nonconstant on the general fiber. Otherwise restriction of every connected Picard twist to the fiber would be trivial by duality of the connected Picard and Albanese varieties. On a positive-genus curve a line bundle of degree one has at most one effective representative. Hence the horizontal part of every general $`P_s`$ would be the very same section, impossible.

The horizontal sections of $`P_s`$ are pairwise disjoint for a generic pair. Indeed take any curve of parameters still giving variation and normalize its projective closure. Composing the rational evaluation of its sections on $`B`$ with the Albanese map gives a rational map from this smooth product of curves to an abelian variety. It extends to a morphism, for example by resolving and noting that the exceptional rational curves map to points. A morphism from the product to an abelian variety is a sum of maps from the factors up to translation, by the universal property of the Albanese. The parameter summand is nonconstant since on a general fiber we have a moving point and a nonconstant Albanese restriction. Thus two general sections never meet. This proves zero self-intersection for this section class. Its family gives another fibration as in [the square-zero argument](surface-blocks.md#1-model-assumptions), with general fibers the sections. The same is true for $`Q_s`$.

Together with $`\pi`$, the second fibration gives a birational morphism to the product $`B\times C_0`$, since the general fibers intersect once. Here $`C_0`$ is isomorphic to the general fiber of $`\pi`$ and has positive genus. The additional fibration from $`Q_s`$ also descends to this product. Indeed its base is again isomorphic to $`C_0`$, hence its map contracts every exceptional rational curve of the birational morphism to the product. Thus the classes of the moving divisors are pullbacks from the product. For $`g(C_0)>1`$, the morphism from the product to the additional base restricts on each general $`\{b\}\times C_0`$ to an isomorphism. These differ by the finite automorphism group of $`C_0`$, so they are the same. In this case $`H`$ is a sum of the two fiber classes on the product, with coefficient two for the class intersecting $`F`$ in one. This implies (3).

If $`C_0`$ is elliptic, every irreducible curve on the product has nonnegative square. Translate by the elliptic factor and compare distinct translates. An invariant curve is a fiber and also has square zero. The class $`H-(D/4)F`$ on the product has square zero and positive intersection with $`H`$. It therefore has nonnegative intersection with every curve by the index theorem. Pulling back proves (3).
