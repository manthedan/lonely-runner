# Matching fibers and forcing a finite fundamental group

[Main results and proof index](README.md)

## 1. The geometric lemma

We assume [the field count (F)](README.md#1-main-theorem). Fix a sequence of positive integers $`N\to\infty`$ and a nonprincipal ultrafilter on its indices. All limiting statements in this chapter may be taken along that ultrafilter. Write $`E`$ for the subfield of the ultraproduct of the rationals consisting of elements represented by rationals of height at most $`N^{O(1)}`$. Here height means the maximum of the absolute numerator and positive denominator in lowest terms. The constant may depend on the element. An assertion on a **full** list refers to $`N^{1+o(1)}`$ labels. In a list of rational points of uniformly polynomial height, all sequences of label choices give $`E`$-points in the corresponding projective space.

**Lemma.** Let $`X/E`$ be a smooth, geometrically integral projective variety with a full list of polynomial-height rational coordinates giving points on $`X`$. Suppose every full sublist gives a Zariski dense set of $`E`$-points in $`X`$. Then

```math
\pi_1^{\mathrm{\acute et}}(X_{\overline E})
  \quad\text{is finite}.
```

Moreover after restricting to a full sublist there is a geometrically connected finite étale cover over $`E`$ with trivial geometric étale fundamental group, on which the labels lift to polynomial-height rational coordinates.

We will use the [small-cover obstruction and interpolation argument](../field-lifts/README.md#5-an-obstruction-to-small-covers) for a fixed list. The new step is to put the points on high-degree covers, with no group law required on the variety.

## 2. Finite covers and the fields of their fibers

Take a finite étale cover $`Y\to X`$ of degree $`s`$. We use covers with several components when convenient. All geometric components will have degree at least $`e`$ over $`X`$. Both numbers are fixed at this step. Choose projective embeddings over $`E`$.

We make explicit our convention on specialization. A finite collection of coefficients in $`E`$ generates a finitely generated $`\mathbb Z`$-algebra $`R`$ after adjoining any further finitely many required coefficients and inverses of nonzero elements of $`E`$. It is finitely presented. Rational representatives of the generators satisfy its relations along the ultrafilter, since there are only finitely many relations to impose. The product $`b_N`$ of the positive denominators of these representatives has size $`N^{O(1)}`$. Thus there are specializations

```math
R\longrightarrow\mathbb Z[1/b_N].
```

Fixed projective schemes, morphisms, open charts and identities over $`E`$ spread to such a ring by [finite presentation](https://stacks.math.columbia.edu/tag/01ZM). We can keep the cover finite étale of degree $`s`$. For example on a finite affine open cover of the base take bases of the finite locally free algebras, their multiplication tables, the inverses of their trace discriminants and the identifications on overlaps. All identities witnessing the descriptions and the covering property hold after enlarging $`R`$. These data suffice after any base change. In enlargements for a fixed finite collection one uses the same representatives for the old coefficients. No bound on the exponent of $`b_N`$ independent of the cover is needed.

The labels give rational points of the specialized $`X_N/\mathbb Q`$ simultaneously, since otherwise a sequence of violating choices would contradict an equation over $`E`$. Each point extends over $`\mathbb Z[1/b_N]`$ by taking primitive integral coordinates. Its fiber is finite étale over this ring. The generic fiber algebra is a product of number fields of total degree $`s`$, all unramified at primes outside $`b_N`$. Indeed at every other prime the trace pairing is perfect, and passing to the maximal order can only decrease the discriminant valuation. By (F) there are at most $`N^{o(1)}`$ possible isomorphism types of these algebras. Consequently a full sublist has mutually isomorphic fibers over $`\mathbb Q`$.

For countably many fixed covers this can be done simultaneously along the ultrafilter. Apply the selection successively within the preceding full list. Take a diagonal full list contained eventually in each fixed stage, in the ultrafilter sense. For instance impose the first $`j`$ selections with all their finite conditions whenever they hold and the remaining cardinality is at least $`N^{1-1/j}`$, taking the largest such $`j\le N`$. This tends to infinity. All assertions below about one fixed cover need only its own fixed data, including any additional choices made after taking this diagonal list.

## 3. A cover with rational lifts

Choose a sequence of labels in the final list giving $`x_0\in X(E)`$. Put $`B=Y_{x_0}`$, a finite étale $`E`$-scheme. Form

```math
Z=\operatorname{Isom}_X(B\times_E X,Y).
```

This is finite étale over $`X`$. It represents all isomorphisms of the two covers after pullback, with no group action prescribed. One can use [finite étale internal Hom](https://stacks.math.columbia.edu/tag/0BL7) in both directions and impose the inverse identities, or trivialize the covers étale locally where this is the set of all bijections on $`s`$ letters. The construction commutes with base change.

Every geometric connected component of $`Z`$ has degree at least $`e`$. Indeed over $`\overline E`$ evaluate a bijection at any fixed point of $`B`$. This gives a map $`Z_{\overline E}\to Y_{\overline E}`$ of finite étale covers. The restriction to each component is finite étale and maps onto a component of the target, as can also be seen on the corresponding transitive finite sets of the geometric fundamental group by [the classification of covers](https://stacks.math.columbia.edu/tag/0BND). Degrees multiply. If each geometric component of $`Y`$ is simply connected for finite étale covers, the components of $`Z_{\overline E}`$ are therefore simply connected as well.

By construction the selected labels all lift to rational points of the specialized $`Z_N`$ for each fixed cover. Indeed the specialized fiber over the chosen label $`x_{0,N}`$ is isomorphic over $`\mathbb Q`$ to every selected fiber. Spreading out the construction of $`Z`$ with this point produces exactly the required isomorphism scheme. Each lift can be taken of polynomial height, with constants depending on the cover. To check this, over finitely many affine charts of $`X`$ trivialize the finite locally free algebra of $`Z`$ as a module. On principal opens in the preimages express projective coordinate ratios by quotients of elements of this algebra. The values of these elements satisfy the monic characteristic equations of their multiplication matrices. The matrices at the selected base points have entries of polynomial height by the fixed formulas on the affine charts. At a rational lift the rational root bound gives polynomial height for those values, hence for their coordinate ratios. The same proof works after adding $`x_0`$ to the finite data.

## 4. Ruling out arbitrarily large degrees

If the geometric étale fundamental group of $`X`$ is infinite it has finite quotients of arbitrarily large order, being profinite. Choose geometrically connected finite étale covers of $`X_{\overline E}`$ of degrees tending to infinity. Each descends to a finite extension $`E'/E`$ by finite presentation. Compose the descended cover with $`X_{E'}\to X`$. This is finite étale over $`E`$ since $`E`$ has characteristic zero. Each geometric component is a conjugate of the chosen cover, so its degree is the original large degree $`e`$. Apply Sections 2 and 3 to this countable collection. We now have a single full list admitting polynomial-height lifts to covers with minimum geometric degree arbitrarily large.

Here are details of the interpolation contradiction, to specify the uniformity in the degrees. We may assume $`d=\dim X>0`$. Fix a finite dominant linear projection of $`X`$ onto $`\mathbb P^d`$. On an affine chart its coordinates $`T_i`$ on the final list have heights at most $`N^C`$ with $`C`$ independent of all the covers. A fixed proper closed exception costs a power saving, since a full sublist would be dense. By [the obstruction to small covers](../field-lifts/README.md#5-an-obstruction-to-small-covers) there is a fixed $`\delta>0`$ such that the $`T_i`$ cannot be covered, apart from a power-saving exception, by $`N^\delta`$ proper algebraic sets of any fixed bounded degree. This uses the density hypothesis on **every** full sublist. For each fixed degree an evaluation matrix of deficient rank would give an equation over $`E`$ by minors. Uniformity of the covering exponent in the degree follows by intersecting two covers of minimal possible component dimension, as in that proof.

Fix $`0<\gamma<\delta/(2d)`$. For one large cover partition the lifts among the finitely many components over $`E`$, retaining all pieces of full exponent. The components are smooth. Any one with an $`E`$-point is geometrically integral, since distinct geometric components are disjoint and the one through that point is Galois invariant. Its projection to $`\mathbb P^d`$ is finite dominant of degree $`l\ge e`$. The lifts on a full piece are dense in it by finiteness and density downstairs. By the [primitive element step](../field-lifts/README.md#4-large-extension-degrees) they give polynomial-height rational values $`v_i`$ with

```math
P(T_i,v_i)=0,\qquad P\in E[t_1,\ldots,t_d,s],
  \quad \deg_s P=l,
```

using an absolutely irreducible equation, also absolutely irreducible after specialization along the ultrafilter. We may remove the zeros of the leading coefficient and discriminant by the same density argument. The height exponent $`C'`$ for the $`v_i`$ is allowed to depend on this cover.

Apply [the local determinant estimate](../field-lifts/README.md#6-interpolation-and-conclusion). At one of boundedly many primes $`p\asymp N^\gamma`$ per piece the denominators and the nonzero discriminant and leading coefficient at each point can be taken to be units, choosing the prime by point. Each prime gives at most $`l p^d`$ residue classes. In one class the determinant of evaluations on $`n_0=l(L+1)^d`$ points of the monomials

```math
T^\nu v^j,\qquad 0\le\nu_a\le L,\quad 0\le j<l
```

has valuation at least $`c_d n_0^{1+1/d}`$ for $`n_0`$ large. The bound comes from distinct Taylor monomials in the $`d`$ local increments, using the unit derivative in $`s`$. Clearing denominators by units at $`p`$ gives absolute value at most $`n_0!N^{n_0(dCL+l C')}`$. Choose $`e`$ with $`\gamma c_d e^{1/d}>2dC`$, then $`L`$ sufficiently large after fixing the piece. The determinant vanishes. On each class we get a nonzero polynomial of degree less than $`l`$ in $`s`$ vanishing on the class, also when the class has fewer than $`n_0`$ points. Its resultant with $`P`$ gives a proper hypersurface in the $`T`$ coordinates. The total number is $`N^{d\gamma+o(1)}`$ and the degrees are bounded for this fixed cover. This is impossible by the choice of $`\delta`$.

## 5. Lifting to a simply connected cover

The geometric fundamental group is therefore finite. Over $`\overline E`$ take the connected cover corresponding to its trivial subgroup. As in Section 4 descend it to a finite extension and compose with the map to $`X`$. Apply Sections 2 and 3 once more. Every geometric component of $`Z`$ is simply connected by evaluation at a point of the reference fiber. Keep one component over $`E`$ carrying a full sublist of the rational lifts. It has an $`E`$-point, hence is geometrically connected. It is a finite étale cover of $`X`$, and the polynomial-height lifting property has already been proved. This completes the lemma.
