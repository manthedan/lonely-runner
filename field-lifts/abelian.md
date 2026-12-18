# Uniform counting for varieties finite over their image in an abelian variety

[Main results and proof index](README.md)

## 1. Statement

Assume [the field count (F)](README.md#1-the-conditional-result). Fix positive integers $`n,D`$ and a real $`\epsilon>0`$. Let $`V\subseteq\mathbb P^n_{\mathbb C}`$ be a closed algebraic set defined set-theoretically by homogeneous forms of degrees at most $`D`$. Suppose $`V`$ admits a finite morphism to an abelian variety over $`\mathbb C`$. For $`H\ge1`$ one has

```math
\#\{x\in V\cap\mathbb P^n(\mathbb Q):H(x)\le H\}
  \ll_{n,D,\epsilon} H^\epsilon,
```

where $`H(x)`$ is the maximum absolute value of primitive integral coordinates. The estimate is uniform in the coefficients of the defining forms, in the finite morphism and in the abelian variety, including its dimension.

The same estimate holds if the sum of the degrees of the irreducible components of $`V`$ is at most $`D`$. Indeed for each point outside an irreducible component of dimension $`r`$ and degree $`d`$, a linear projection to $`\mathbb P^{r+1}`$ separates the point from the component and maps the component onto a hypersurface of degree at most $`d`$. To see this, when $`r=n-1`$ use the identity. Otherwise choose a general center of dimension $`n-r-2`$ whose span with the point misses the component. Such a span exists by dimension counting. The projection is finite on the component, since a positive-dimensional projective fiber would meet the center. Intersecting with general hyperplanes gives the degree bound. Pull the equation back and take the product over components to separate the chosen point by a form of degree at most $`D`$. These forms cut out $`V`$ set-theoretically. In the mixed-dimensional case the degree sum here counts all components, including isolated points.

## 2. A fixed model detected by the points

Suppose the estimate fails. Take a sequence with $`H\to\infty`$ and lists of $`N\ge H^\epsilon`$ distinct such points on the respective $`V_N`$. Use the field $`E`$ of polynomial-height rational elements from [the geometric lemma](README.md#2-rational-points-on-a-varying-model), along a nonprincipal ultrafilter. The points have height at most $`N^{1/\epsilon}`$. Restrict to a full sublist for which the Zariski closure $`Y\subseteq\mathbb P^n_E`$ has least possible dimension. As in [the choice of models](../cube-charts/pair.md#1-choosing-the-geometric-setting) we can take $`Y`$ geometrically integral. Indeed one irreducible component over $`E`$ retains full exponent, and a dense set of $`E`$-points gives geometric integrality in characteristic zero. Every further full sublist is dense in $`Y`$. Its dimension is positive since any fixed number of distinct points can be selected from the list over $`E`$.

Take a smooth projective resolution $`f:X\to Y`$ over $`E`$ as in the same construction. Discard points outside its isomorphism open with a power saving and lift the remaining points to $`X`$. Their heights in a fixed embedding of $`X`$ are polynomial by the rational formulas. Every full sublist is Zariski dense on $`X`$. By the geometric lemma every morphism from $`X`$ to an abelian variety over $`E`$ is constant. In particular

```math
H^0(X,\Omega^1_{X/E})=0. \tag{1}
```

Indeed use the Albanese map based at an $`E`$-point. Its constancy forces the Albanese variety to be trivial by the universal property. Formation of the Albanese commutes with extension to the algebraic closure by [Albanese base change](https://arxiv.org/pdf/2210.05017#page=1). In characteristic zero the dimension of the Albanese of a smooth projective variety equals the dimension of its space of regular one-forms, by [the Picard and Albanese dimension formulas and Hodge symmetry](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=168).

## 3. Specializing the resolution

For each $`1\le j\le D`$ take a basis over $`\mathbb Q`$ of the degree-$`j`$ forms vanishing on the retained list in $`\mathbb P^n`$ at each finite index. The basis cardinality is constant along the ultrafilter, and its coefficients may be taken of polynomial height by minors of bounded size on the evaluation matrix. The same basis over $`\mathbb C`$ spans all complex forms of that degree vanishing on the list. The resulting forms over $`E`$ vanish on $`Y`$ by density. Thus their pullbacks under the composite $`X\to Y\hookrightarrow\mathbb P^n_E`$ vanish identically.

Spread the smooth projective $`X`$, this composite, the basis forms and the vanishing identities over a finitely generated $`\mathbb Q`$-subalgebra of $`E`$, using [finite presentation](https://stacks.math.columbia.edu/tag/01ZM) and [descent of smoothness](https://stacks.math.columbia.edu/tag/081C). Include two $`E`$-points of $`X`$ with distinct images and preserve this inequality by inverting a nonzero minor. We can require the geometric fibers $`X'`$ to satisfy

```math
h^0(X',\mathcal O_{X'})=1,\qquad h^0(X',\Omega^1_{X'})=0.
```

Indeed these equalities hold over $`E`$ by geometric integrality, projectivity and (1). Both sheaves in the smooth projective family are flat over the base. Upper semicontinuity gives the required bounds after shrinking the base, with nonemptiness supplied by the two sections. Equivalently, [cohomology and base change, Remark 36.30.2](https://stacks.math.columbia.edu/tag/0A1G) gives finite complexes computing fiber cohomology. The rank lower bounds at the generic point persist after inverting finitely many nonzero elements. The first equality and smoothness give geometric integrality of the fibers.

Specialize the ring generators to their rational representatives and then extend scalars to $`\mathbb C`$. These specializations exist along the ultrafilter since the ring is finitely presented. The basis forms specialize to the chosen finite bases. The resulting morphism $`X_N\to\mathbb P^n_{\mathbb C}`$ is nonconstant by the two sections and its image is contained in $`V_N`$. Indeed every defining equation of $`V_N`$ lies in the complex span of a corresponding basis, so its pullback vanishes. The equations of $`V_N`$ themselves were never required to have bounded coefficients.

Compose with the finite morphism from $`V_N`$ to its abelian target. The composite is nonconstant since the latter map has finite fibers. Its differential is nonzero somewhere by characteristic zero. Translation-invariant regular one-forms span every cotangent space of an abelian variety, so one of them pulls back to a nonzero regular one-form on $`X_N`$. This contradicts the second equality above and proves the estimate.
