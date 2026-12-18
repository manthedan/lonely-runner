# Surfaces and rational curves

[Main results and proof index](README.md)

## 1. Bounded-degree curves account for the exceptions

Assume the field count (F) of [the covering theorem](README.md#1-main-theorem). Fix $`n,D`$ and $`\epsilon>0`$. Let $`W\subseteq\mathbb P^n_{\mathbb C}`$ have dimension at most two and be cut out set-theoretically by homogeneous forms of degree at most $`D`$. Suppose each irreducible surface component has a smooth projective birational model with infinite étale fundamental group over $`\mathbb C`$.

There is a constant $`C=C(n,D,\epsilon)`$ with the following property. For $`H\ge2`$, all but $`O_{n,D,\epsilon}(H^\epsilon)`$ rational points of $`W`$ of height at most $`H`$ lie on a union of $`O_{n,D,\epsilon}(H^\epsilon)`$ curves in $`W`$. Each curve has degree at most $`C`$ and a birational parametrization over $`\mathbb Q`$

```math
(s:t)\longmapsto (F_0(s,t):\cdots:F_n(s,t))
```

by integral binary forms of its degree, without common geometric zero and with coefficients of absolute value at most $`H^C`$. The points counted on these curves can all be taken at rational parameters of height at most $`H^C`$.

In particular points outside **all** rational curves number $`O_{n,D,\epsilon}(H^\epsilon)`$. Even the curves over $`\mathbb Q`$ of degree at most $`C`$ with a rational parametrization suffice for this exclusion. If no surface component is uniruled, the number of curves in the cover can be replaced by $`O_{n,D,\epsilon}(1)`$.

## 2. Reduction to genus zero

Apply the covering theorem and assign each point to a piece over its isomorphism open. Omit empty pieces. A two-dimensional piece would equal a surface component over $`\mathbb C`$. Its smooth projective model would have finite étale fundamental group, which is impossible.

Indeed if a smooth projective integral complex variety $`Y`$ has infinite étale fundamental group, then connected finite étale covers of $`Y`$ have unbounded degree. Let $`Y'`$ be a smooth projective birational model. The rational map $`Y'\dashrightarrow Y`$ is defined at every codimension-one point by properness and regularity. The pullback of each connected cover to this domain is generically integral since the function fields agree. Normalize $`Y'`$ in the resulting field. The normalization is finite and étale over the domain, so it is étale everywhere by [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB). This gives connected covers of $`Y'`$ of the same unbounded degrees.

Each zero-dimensional piece contributes at most one point. The smooth model of each remaining piece is a geometrically integral projective curve over $`\mathbb Q`$ of genus zero. In fact a smooth projective complex curve of genus $`g>0`$ has nonzero $`H^1_{\mathrm{ét}}(-,\mathbb Z/\ell)`$ for arbitrarily large primes $`\ell`$ by [the calculation for curves](https://stacks.math.columbia.edu/tag/03RQ). These give quotients of its étale fundamental group of order $`\ell`$. The model has a rational point by the lifting assertion of the covering theorem, so [it is isomorphic to the projective line](https://stacks.math.columbia.edu/tag/0C6U). For a piece of degree $`k`$, the pullback of the hyperplane bundle under the resulting birational parametrization has degree $`k`$. This gives the asserted forms over $`\mathbb Q`$ before the height estimate.

## 3. Controlling the parametrization

We give the height argument since an abstract isomorphism with the projective line need not record a small choice of coordinates. Write $`L=\max(3,k^2+1)`$. Charge pieces with fewer than $`L`$ assigned points to the exceptional points. The degrees $`k`$ are bounded, so this costs $`O_{n,D,\epsilon}(H^\epsilon)`$.

On each other piece choose $`L`$ assigned points $`P_i`$ in primitive integral coordinates. The first three have distinct rational preimages. Change the parameter by a rational projective transformation so that these preimages are $`0,1,\infty`$, respectively. Normalize one nonzero coefficient of the tuple of forms to be $`1`$.

The tuple and the remaining parameters are now determined by a bounded system of polynomial equations. At the first three parameters use the representatives $`(0,1),(1,1),(1,0)`$, and for the others write $`(u_i,1)`$ with $`u_i`$ unknown. Require

```math
F(s_i,t_i)=\lambda_i P_i,\qquad
\lambda_i\mu_i=1\qquad(1\le i\le L)
```

together with the chosen coefficient normalization. The system has a unique solution even over $`\mathbb C`$. Indeed, cancelling any common factor gives a nonconstant map with image of degree at most $`k`$ through all the points. Distinct integral projective curves of degrees at most $`k`$ meet in at most $`k^2`$ points by Bézout. Hence the image is the original curve. Its degree forces the map to be birational and the cancelled factor to be constant. Both parametrizations identify the projective line with the normalization. The three assigned smooth points fix the automorphism of the line. The coefficient normalization then fixes the tuple, and all other assigned points have unique preimages.

For clarity, in a bounded number of variables and equations of bounded degree with integral coefficients of size $`H^{O(1)}`$, a unique complex solution with rational coordinates has height $`H^{O(1)}`$. Otherwise pass along a sequence of counterexamples to a nonprincipal ultraproduct of $`\mathbb C`$, and use its subfield $`E`$ of rational sequences of polynomial height. Existence and uniqueness persist for the fixed system over the ultraproduct. A failure of uniqueness would give two distinct solutions on the finite indices along the ultrafilter. Its equations over $`E`$ have a solution over the algebraic closure of $`E`$ inside the ultraproduct by the Nullstellensatz. Thus each coordinate satisfies a nonzero polynomial over $`E`$. On the original indices the rational root bound after clearing denominators gives polynomial height, contradicting the choice of sequence.

This proves the required coefficient bounds after clearing a bounded number of denominators. Every further assigned parameter is a rational root in projective coordinates of a nonzero equation obtained from the tuple and the given point by cross multiplication. The same root bound applies.

## 4. When the surface is not uniruled

Fix $`k`$. Parametrizations by tuples of degree-$`k`$ forms without a common zero constitute an open set in a projective space of dimension $`(n+1)(k+1)-1`$. Mapping into $`W`$ imposes equations of degree at most $`D`$, by substitution and comparison of coefficients. There are only boundedly many required equations since one may take a basis in each degree before substitution. By Bézout the resulting locally closed set has $`O_{n,D,k}(1)`$ irreducible components.

Over each such component the closure of the union of the images is irreducible. If it is a surface, the evaluation map from the product of the component with $`\mathbb P^1`$ dominates that surface with nonconstant maps on the lines. This is uniruledness. Otherwise all images on the component give just one curve, since every map has positive degree. Summing over $`k\le C`$ proves the constant bound on the number of curves.

## 5. Points in a common number field

The conclusion of Section 1 also holds over any one number field $`K\subseteq\mathbb C`$ of degree at most $`b`$, allowing the constants to depend on $`b`$. Use absolute multiplicative projective height, take the forms over $`K`$ with the joint projective height of their coefficients at most $`H^C`$, and take parameters in $`\mathbb P^1(K)`$. The curves and their parametrizations can depend on the common field.

Encode the points by [the embedding with ordered conjugates](fields.md#2-encoding-the-ordered-conjugates) and apply the covering theorem to the resulting rational points on the linear image of the Segre product in [Section 3 there](fields.md#3-reduction-to-the-uniform-theorem). Use exponent $`\epsilon/(b+b^3)`$ as there. For each piece $`Z`$, let $`B`$ be its image in $`W`$ under projection to the first factor after inverting the embedding. Then $`B`$ is irreducible and closed. Its degree is at most $`\deg Z`$. Indeed on a dense open of $`Z`$ this projection is linear in projective coordinates, by choosing one nonzero first-factor slice. Intersect $`B`$ with general hyperplanes in number $`\dim B`$, avoiding the complement of the image of this open. The resulting $`\deg B`$ points each need a distinct component of the inverse linear section of $`Z`$ meeting the open, since each such component maps there to a single point. Successive hyperplane cuts give at most $`\deg Z`$ such components by Bézout, even if some components in the base locus are retained at a step.

Every smooth projective birational model $`B'`$ of $`B`$ has finite étale fundamental group over $`\mathbb C`$. To see this, the covering theorem gives a smooth projective integral complex variety $`Y`$ with finite étale fundamental group and a dominant rational map to $`B'`$. Take a transcendence basis $`\mathbf t`$ of $`\mathbb C(Y)`$ over $`\mathbb C(B')`$ and put

```math
r=[\mathbb C(Y):\mathbb C(B')(\mathbf t)]<\infty.
```

For a connected finite étale cover of $`B'`$ of degree $`e`$, its function field still has degree $`e`$ after adjoining $`\mathbf t`$. Its compositum with $`\mathbb C(Y)`$ therefore has degree at least $`e/r`$ over $`\mathbb C(Y)`$. This field gives a component of the pulled-back cover on the domain of the map. As in Section 2, that component extends to a connected finite étale cover of $`Y`$ by purity. So $`e`$ is bounded.

Consequently $`B`$ is a point or a curve of geometric genus zero. For each point image there is at most one original label. On a curve of degree $`k`$ there are at most $`(k-1)(k-2)/2`$ singular points. Here is a short verification. For the homogeneous coordinate ring let $`h(m)`$ be its Hilbert function. Cutting by a general hyperplane gives $`k`$ distinct points. Multiplication by its equation is injective, so

```math
h(m)-h(m-1)\ge \min(k,m+1)\qquad(m\ge1).
```

Indeed two linear forms can project the section injectively to the line, where binary forms give the stated evaluation rank. Summing and using $`h(m)=km+1-p_a`$ for large $`m`$ bounds the arithmetic genus $`p_a`$ by $`(k-1)(k-2)/2`$. The normalization exact sequence charges at least one to $`p_a`$ for every singular point, since the smooth model has genus zero.

Discard these singular labels and again discard curves with fewer than $`L`$ remaining labels. On each other curve run the system of Section 3 with coordinates of the $`P_i`$ normalized by a nonzero coordinate. A complex solution exists by genus zero and is unique for the chosen coefficient normalization. It is defined over $`K`$ since a solution exists over $`\overline K`$ by the Nullstellensatz and every conjugate over $`K`$ gives the same solution.

The height argument of Section 3 works with $`E`$ the field of elements of polynomial absolute height in the ultraproduct of the varying $`K`$. Indeed these elements form a field by the height inequalities. A root of a nonzero polynomial of bounded degree and coefficient heights $`H^{O(1)}`$ still has height $`H^{O(1)}`$. Divide through by the leading coefficient and use the local maximum of 1 and the absolute values of the resulting coefficients as a root bound, with an extra factor 2 at archimedean places. Taking the height product proves the claim. The same uniqueness and bound hold for the remaining parameters at smooth points. The argument of Section 4 was over $`\mathbb C`$ and applies unchanged.

## 6. Relation to sparsity results

For fixed varieties [Ellenberg, Lawrence and Venkatesh](https://arxiv.org/abs/2109.01043) obtain sparsity of integral points under a hypothesis on a variation of Hodge structure. [Brunebarbe and Maculan](https://arxiv.org/abs/2205.05436) obtain sparsity using largeness of the étale fundamental group. Their [definition and Remark 1.1](https://arxiv.org/pdf/2205.05436#page=3) require infinite **image** on fundamental groups for each nonconstant morphism from a normal integral variety. The surface statement here assumes infinity of the fundamental group of a smooth model of each surface component and treats rational curves separately.

[García-Fritz and Pastén](https://arxiv.org/pdf/2508.05560#page=2) call an open set xeric if the rational points are sparse over every finite extension of the ground field. For fixed smooth projective surfaces of general type, [their Theorems 5.2 and 5.4](https://arxiv.org/pdf/2508.05560#page=9) give a dense xeric open for étale irregularity at least two and, assuming their rank conjecture, for étale irregularity one. Positive étale irregularity implies infinite étale fundamental group, since a connected finite étale cover then has a nonconstant Albanese map and hence connected finite étale covers of unbounded degree by [the multiplication argument](../field-lifts/powers.md#1-a-bounded-degree-input).

Under (F) the estimates above are uniform in the surface equations and in the common field of bounded degree. In particular, for a smooth projective geometrically integral surface over a number field with infinite geometric étale fundamental group, conditions (1) and (2) in [their Conjecture 1.3](https://arxiv.org/pdf/2508.05560#page=2) are equivalent. Such a surface is xeric if and only if it contains no geometric rational curve.

Indeed absence of rational curves gives sparsity over every finite extension by Section 5. Existence of a geometric rational curve gives a map of some positive degree $`k`$ from the line over a finite extension. Even starting over $`\mathbb C`$, the parameter space in Section 4 is defined over the ground field, so nonemptiness gives a point over a finite extension. At integer parameters $`1\le t\le T`$ the image points have height $`O(T^k)`$ with fibers of size at most $`k`$. This precludes sparsity.

If there are only finitely many geometric rational curves, their complement is xeric. In general the degree cutoff can depend on $`\epsilon`$, and the argument does not produce a single dense xeric open when rational curves are Zariski dense.
