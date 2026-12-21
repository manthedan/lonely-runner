# Closing the low-degree surface cases

[Main results and proof index](README.md)

Work in [the surface setup](surface-blocks.md#1-model-assumptions) with no lower bound on $`D=H^2`$. Assume both projective ratio spaces have dimension at least two, the row model is a surface, and the mixed Picard class is nonzero. We show the quadratic modular lifting conclusion under these hypotheses. Thus a remaining counterexample to the unrestricted lifting statement must have both projective ratio spaces of dimension at least three.

## 1. Effective parameters and squaring to one

Use the [projective ratio spaces](parameters.md#1-the-projective-ratio-spaces) and geometric models for divisor calculations. The effective column parameter is equivalently the pair of moving divisors $`(P_s,Q_s)`$ on the row surface. Indeed fixed components are independent of the column parameter, and two nonzero functions on a smooth projective variety with the same divisor differ by a scalar. These associations are rational on suitable opens, for example by taking the parameter maps to the Hilbert schemes of the zero and pole divisors on a flat open. A generically injective rational map is birational to its image here by characteristic zero. The dimension of either effective parameter space is at least two in an unresolved case by [the curve proof](../marker-lifts/projective.md#3-the-dimension-one-case).

The classes $`P,Q`$ are nef and nonzero, with the maps into the Picard scheme nonconstant and differing by translation. If $`D=0`$, both families are pulled back from one fibration by [the square-zero argument](surface-blocks.md#1-model-assumptions), since their mutual intersection also vanishes. Each ratio of two column functions would be constant on the generic fiber of that fibration, contrary to the dimension of the effective row space. When $`D>0`$ the two squares cannot both vanish, by the same section. Write

```math
x=P^2\le y=Q^2,\qquad z=P\cdot Q>0,
  \qquad D=x+y+2z
```

after reciprocating if necessary. Here positivity of $`z`$ follows from the index theorem and $`y>0`$.

We record two facts about a moving family $`A_s`$ with $`A^2=1`$ under these hypotheses. The line bundles vary in exactly one parameter, and a general one has exactly one independent section.

First the general member is integral. Its generic components after finite base change all move since there is no common component. Their squares and mutual intersections are nonnegative integers. One component has square one and multiplicity one. Any other component would be orthogonal to it with nonnegative square, impossible by the index theorem. On the normalization $`C`$ of one general member the restriction

```math
\operatorname{Pic}^0(X)\longrightarrow
\operatorname{Pic}^0(C)
```

has finite kernel. Indeed the induced homomorphism on Albanese varieties is surjective, since otherwise there is a nonconstant map from $`X`$ to an abelian variety contracting $`C`$. The pullback of an ample class then gives a numerically nonzero nef class orthogonal to $`A`$, again impossible. Duality proves the claim. In particular $`C`$ has positive genus.

The restrictions of the varying bundles to $`C`$ have degree one and are effective generically. Their variation has dimension at most one by the map from $`C`$ sending a point to its line bundle. The finite kernel gives the same bound before restriction. For a general $`s`$ restriction of global sections to $`C`$ is injective. Indeed its kernel would require an effective divisor linearly equivalent to $`A_s-A_{s_0}`$, with $`A_{s_0}`$ the chosen member. This is numerically trivial and the two line bundles are distinct. On the positive-genus curve a degree-one bundle has at most one independent section, proving both assertions.

## 2. A ruling of degree one against $`H`$

Assume

```math
P=aF,\qquad Q\cdot F=1 \tag{1}
```

numerically, where $`F`$ is the fiber class of the fibration supplied by the moving $`P_s`$ of square zero. Each $`P_s`$ is pulled back from an effective divisor of degree $`a\ge1`$ on the base. The base has positive genus since the Picard variation is nonconstant. On a general fiber all the $`Q_s`$ have the same line bundle since their twists are those of the $`P_s`$. They give a nonconstant linear system there, since the ratios separate the general fiber. A degree-one series giving a nonconstant map makes the fiber a projective line. This ruling can be taken over $`E`$ by [the Albanese argument](low-fibres.md#2-a-rational-fibration). It is the only rational ruling. If $`D=y+2a=3`$, then $`a=y=1`$. The $`P_s`$ are fibers, with their line bundles determining them because the base has positive genus and pullback is injective by connected fibers. The $`Q_s`$ are determined generically by the same twist by Section 1. This would give at most one effective column parameter. Thus $`D\ge4`$.

Use $`2m`$ ordinary pair sections and the fixed references from [the pair construction](surface-blocks.md#2-ordinary-pairs), without short four-slot sections. Those pair choices and [the rank argument](surface-blocks.md#3-almost-the-complete-section-space-from-ordinary-pairs) use only positive $`D`$, moving pairs and reference separation. The rank is $`h-o(h)`$ with $`h=2Dm^2`$, the class is $`2mH+B`$ with $`B`$ fixed, and the exponent cost divided by $`m`$ is at most

```math
2w-2\delta_0+o(1),
```

since at most two ordinary pairs are replaced and $`\delta_0>0`$ is fixed. A negative cost already contradicts nonzero integral rank.

Apply [the base-curve selection and hierarchy](surface-gain.md#1-row-selections-and-local-divisibility). Here the generic fiber rank is at most $`2m+O(1)`$ since $`H\cdot F=1`$, so the divisibility gain divided by $`mh`$ per exponent is $`D/2-o(1)\ge2-o(1)`$. Explicitly, at a prime $`p\asymp N^\gamma`$ there are $`O(p)`$ base residue classes and the least total order in a nonzero determinant is at least

```math
\frac{(h-o(h))^2}{2(2m+O(1))}-O(h)
  = (D/2-o(1))mh.
```

We check the possible losses on a drop to a family of curves $`C`$ as in that hierarchy. When $`H\cdot C\ge3`$, the [curve gain](surface-gain.md#3-ranks-and-divisibility-from-curves) is already at least two. When $`H\cdot C\le2`$ one still has $`C^2=0`$. The only extra possibility from the index theorem is $`D=4,\ H\cdot C=2,\ C^2=1`$. Equality would give $`H\equiv 2C`$, contradicting $`H\cdot F=1`$. Hence [the curve restrictions](low-fibres.md#1-which-curves-can-carry-groups) apply and force $`P\cdot C=Q\cdot C=1`$. Such curves are fibers of a second fibration and have positive genus by uniqueness of the rational ruling. Therefore [the positive-genus calculation](low-fibres.md#3-fibers-of-positive-genus) gives nefness of $`H-(D/4)C`$. That calculation uses no lower bound on $`D`$ once $`C^2=0`$ and both intersections are one. By [the corresponding gain](surface-gain.md#4-fiber-improvement-at-s2) we again obtain two per exponent. The total gain is at least $`2w-O_D(\gamma)-o(1)`$, impossible by taking $`\gamma`$ sufficiently small and then $`m`$ large.

## 3. The small intersection table

Assume now $`D\le7`$ and that (1) has not already finished the proof. We show that $`P_s`$ varies in one parameter and $`h^0(X,\mathcal O_X(Q_s))\le2`$ for a general $`s`$.

If $`x\ge1`$, the index inequality $`z^2\ge xy`$ and $`x\le y`$ give $`x=1`$, with either $`y=1`$ or $`(y,z)=(2,2)`$. In the first case Section 1 for both families gives an effective parameter space of dimension at most one. In the second case $`P_s`$ varies in one parameter by that section. Fix a general $`P_{s_0}`$ and restrict $`Q_s`$ to its normalization. Sections restrict injectively for general $`s`$. A nonzero kernel would require an effective divisor representing $`Q_s-P_{s_0}`$, of degree zero against $`Q`$. Since $`Q`$ is big and nef its null curves form a fixed finite set, as in [the null-curve observation](surface-blocks.md#2-ordinary-pairs). The possible effective divisors on that set of fixed degree against a very ample class are finite, contrary to nonconstant Picard variation. Thus we can bound the dimension of sections by that of a degree-two bundle on the positive-genus normalization. This is at most two, by subtracting one point and using the degree-one bound.

Suppose $`x=0`$. Write $`P=aF`$ numerically as in Section 2, with the moving divisors pulled back from the base $`B_0`$ of the fibration $`\pi:X\to B_0`$. Set $`q=Q\cdot F>0`$. Here $`q\ge2`$ and $`y+2aq\le7`$, so $`a=1`$ and $`q=2`$ or $`3`$. Again $`P_s`$ varies in one parameter and determines the twist. For $`y=1`$, including $`q=3`$, Section 1 gives at most one effective column parameter. It remains to bound $`h^0(Q_s)`$ when

```math
P=F,\qquad q=2,\qquad y=2\ \text{or}\ 3.
```

Write $`L=\mathcal O_X(Q_{s_0})`$ for a fixed general member. All other general bundles are $`L\otimes\pi^*\xi_s`$ for varying degree-zero $`\xi_s`$ on $`B_0`$. On a generic fiber the restricted sections, after trivializing the base twists, give a base-point-free degree-two system inducing a birational map. In fact ratios of its sections recover the generic fiber because the numerator divisors are vertical, and the original ratio coordinates give a birational map on the surface. Thus this fiber embeds as a plane conic. Its complete system has dimension three as a vector space, and the varying sections span the whole space, as two independent sections alone would give a map to a line of degree two.

Put $`V=\pi_*L`$, a vector bundle of rank three. The evaluation $`\pi^*V\to L`$ is surjective since it supplies the varying sections after twisting and these have no common base point. Thus $`X`$ maps birationally to a divisor on the projective bundle $`\mathbb P_{B_0}(V)`$ with quotient convention and tautological class $`A`$. The image has class $`2A+\pi^*J`$ for some line bundle $`J`$ of degree $`b`$ on $`B_0`$. By the projective bundle formula and pullback of the tautological class,

```math
y=2\deg V+b.
```

Its quadratic equation belongs to $`\operatorname{Sym}^2 V\otimes J`$. The determinant is a nonzero section of $`(\det V)^2\otimes J^3`$ since the generic conic is smooth. Consequently $`2\deg V+3b\ge0`$, or $`4\deg V\le3y`$, giving $`\deg V\le2`$.

Take three varying sections independent on the generic fiber. They give an injection $`\bigoplus_{i=1}^3\xi_{s_i}^{-1}\to V`$ with torsion quotient of length $`\deg V`$. After twisting by a further generic $`\xi_s`$ the source has no global sections. Hence

```math
h^0(X,L\otimes\pi^*\xi_s)
  =h^0(B_0,V\otimes\xi_s)\le\deg V\le2.
```

This proves the assertion in all surviving cases.

## 4. Interchanging the surfaces

The parameter $`t`$ of the varying $`P_s`$ belongs to a curve $`T`$, which we take smooth projective. Each $`t`$ determines the line bundle of $`Q_s`$, since $`P_s-Q_s`$ has fixed linear class. Over an open of $`T`$ the spaces of sections of these bundles form a vector bundle by generic base change, using the family of $`P_s`$ and the fixed line bundle difference. A general fiber has dimension exactly two as a vector space by Section 3 and the assumed dimension at least two of the effective column parameter space. The pairs of divisors therefore fill a dense open in the corresponding projective line bundle. Indeed their closure is irreducible, of dimension at least two, inside that surface on the chosen open. Thus the effective column surface is birational to this ruled surface over $`T`$.

Here is the moving divisor calculation after transposition. On the generic ruling fiber the parameter is the section of the fixed denominator line bundle up to scalar. Write that section in a basis as $`v_0Q_0+v_1Q_1`$. For general $`x`$ and a reference $`x_0`$, the normalized value of the original kernel on this line is

```math
\frac{R(x,t,v)}{R(x_0,t,v)}
  = c(x,t)\,
  \frac{v_0Q_0(x_0)+v_1Q_1(x_0)}
{v_0Q_0(x)+v_1Q_1(x)}
```

in rational trivializations. Here $`c(x,t)`$ is independent of $`v`$, since the numerator divisor is already fixed at $`t`$. The zero from $`x_0`$ is fixed as $`x`$ varies. The pole moves, because $`Q_0,Q_1`$ are independent. On removing fixed divisors and ignoring the reciprocal convention under transposition, the two moving families thus have respective intersections zero and one with the ruling fiber. This computation is unchanged after resolution, including resolution of common base points.

The mixed Picard class persists on the effective models or we are in the split case. Explicitly, multiplication by a function of one mode changes the zero and pole divisors only by fixed terms on the separate factors. On a smooth product the moving zero and pole families give the same class variation on either factor, transposed by the product decomposition of line bundles. On replacing the models by birational resolutions the two systems change only by pullback and fixed exceptional components for general parameters. Hence on the new surface the vertical moving family is still nontrivial. Each of its members for general parameters consists of general ruling fibers, since the finitely many exceptional components do not move. Thus we have exactly (1), with $`a\ge1`$.

The arithmetic argument of Section 2 applies on that side. The ruling is intrinsic over $`E`$ by the same Albanese argument even though the above calculation was geometric. If the reciprocal convention gives the opposite ordering, reciprocate ratios and both lists of unit labels. Both original lists retain their full size exponent throughout. This proves the claim for all $`D\le7`$. For $`D\ge8`$ use [the large-degree comparison](surface-gain.md#5-comparison), finishing the surface case.
