# Curve points over all extensions of bounded degree

[Main results and proof index](README.md)

## 1. A uniform bound outside pencils

Assume (F) as in [the uniform theorem](README.md#1-main-theorem). Fix positive integers $`n,D,b,r`$ and $`\epsilon>0`$. Let $`K\subseteq\mathbb C`$ be a number field of degree at most $`b`$ and let $`C\subseteq\mathbb P^n_K`$ be a smooth projective geometrically integral curve of degree at most $`D`$. A bound on the degrees of set-theoretic defining equations also suffices, by Bézout with $`n`$ fixed. Write $`H`$ for a bound on absolute multiplicative projective height, with $`H\ge1`$.

For $`1\le s\le r`$, take **all** closed points $`P`$ of degree $`s`$ over $`K`$ and height at most $`H`$. This height means that of any geometric point above $`P`$, the same for all its conjugates. Regard $`P`$ also as a prime divisor of $`C`$. The following two counts are each

```math
\ll_{n,D,b,r,\epsilon} H^\epsilon.
```

1. The number of distinct geometric linear equivalence classes $`[P]`$.
2. The number of $`P`$ that are not the fiber above a $`K`$-rational value of **any** degree-$`s`$ morphism $`C\to\mathbb P^1`$ over $`K`$.

In the second assertion one allows the morphism to depend on the point. Equivalently these are the $`\mathbb P^1`$-isolated points. One can count geometric points in place of closed points there at a cost of at most $`r`$. The constants are uniform in the coefficients of $`C`$, the field $`K`$ and the residue fields of the points. There is no requirement that the latter lie in one extension of bounded degree.

In particular if the $`K`$-gonality of $`C`$ exceeds $`r`$, then

```math
\#\{x\in C(\overline K):[K(x):K]\le r,\ H(x)\le H\}
  \ll_{n,D,b,r,\epsilon} H^\epsilon. \tag{1}
```

Here gonality means the least degree of a nonconstant morphism to the projective line defined over $`K`$. For a fixed $`C/K`$ the threshold in (1) is exact.

## 2. A bounded embedding of the symmetric power

For an ordered tuple $`x_1,\ldots,x_s`$ of geometric points of $`C`$, use the projective coefficient vector of

```math
\prod_{i=1}^s\left(\sum_{j=0}^n x_{ij}T_j\right). \tag{2}
```

This gives a morphism with closed image $`W_s`$ in projective space of dimension $`\binom{n+s}s-1`$. By unique factorization two ordered tuples have the same image exactly when their multisets agree.

Over $`\mathbb C`$ this is a projective model of $`\operatorname{Sym}^s C`$. Here are details to ensure the morphisms used below are regular on the image. Work on a chart where all the points avoid one hyperplane and normalize its linear form to 1. Such charts cover since the field is infinite. After changing coordinates these are the charts where the coefficient of $`T_0^s`$ is nonzero. Put $`T_0=1`$ and denote the other affine point coordinates by $`v_{ij}`$. The coefficients of

```math
\prod_i(1+v_{i1}T_1+\cdots+v_{in}T_n)
```

generate the permutation-invariant coordinate ring. Indeed for a nonzero multi-index $`\alpha`$, the coefficient of $`T^\alpha`$ in the formal logarithm is a nonzero rational multiple of the power sum $`\sum_i v_i^\alpha`$. Each coefficient of this logarithm is polynomial in the product coefficients. Products of power sums give the sums over distinct slots by subtracting terms with coincident indices, inductively on the number of slots. These sums span the invariant polynomials by averaging monomials. Averaging representatives also gives all invariants after passing to the equations of the affine curve in each slot. This proves the claim on each chart by the affine finite-group quotient construction.

The degree of $`W_s`$ is at most $`s!D^s`$. Indeed (2) is a linear projection of the Segre embedding of $`C^s`$ without base points on that product. Its pullback hyperplane class is the sum of the $`s`$ hyperplane classes from the factors. Its top self-intersection is $`s!(\deg C)^s`$, and the map has finite fibers. Thus $`W_s`$ has equations of bounded degree by [linear projection to hypersurfaces](../field-lifts/abelian.md#1-statement).

## 3. Counting classes and points

For a closed point $`P`$ of degree $`s`$ take the tuple of its $`s`$ conjugates over $`K`$. The image $`w_P`$ in (2) is $`K`$-rational. Indeed start with one representative in the residue field and use all its conjugates. The factors are permuted by Galois. At each place of a common normal closure the maximum coefficient norm is at most the product of the maximum coordinate norms of the factors, with an additional factor $`(n+1)^s`$ allowed at the archimedean places by expansion. Taking the absolute height product yields

```math
H(w_P)\le(n+1)^s H^s. \tag{3}
```

Apply the [common-field bound](fields.md#1-uniformity-in-the-field) on $`W_s`$ with exponent $`\epsilon/r`$ to the [Abel–Jacobi morphism](https://arxiv.org/pdf/2406.14353#page=8) over $`\mathbb C`$

```math
\operatorname{Sym}^s C\longrightarrow\operatorname{Pic}^s C,
  \qquad E\longmapsto [E].
```

Over $`\mathbb C`$ translation by a fixed degree-$`s`$ class identifies the target with the Jacobian. The exceptional union for this target is empty by the [component-degree argument for multiplication maps](../field-lifts/powers.md#1-a-bounded-degree-input). A nonconstant morphism from a smooth connected projective variety into an abelian variety would give connected finite étale covers of the source of unbounded degree. The bounds in Section 2 and (3) now give the first assertion.

For the second assertion recall the [pencil criterion of Viray and Vogt, Lemma 4.1.1 and Corollary 4.1.3](https://arxiv.org/pdf/2406.14353#page=11). If $`P`$ has any other effective representative in its geometric class, then

```math
\dim_K H^0(C,\mathcal O_C(P))\ge2,
```

since global sections commute with extension of the ground field. The space contains the constants, so it contains a nonconstant function over $`K`$ with pole divisor at most $`P`$. This divisor is nonempty by projectivity and equals $`P`$ because $`P`$ is prime over $`K`$. The function is the required map of degree $`s`$ with fiber $`P`$ at infinity. Conversely distinct fibers of such a map are linearly equivalent. Thus each class contributes at most one point to the second count. Summing over $`s`$ gives (1).

To see the converse to (1), suppose $`C`$ has a map $`u`$ of degree at most $`r`$ over $`K`$. For each positive integer $`a`$ take one closed point in the fiber $`u=a`$. Its degree is at most $`r`$. Outside finitely many $`a`$ the points have height at most $`c(1+a)^c`$, with $`c`$ depending on the fixed curve, embedding and map. Indeed choose an affine coordinate chart meeting $`C`$ and discard the finitely many images of its complement in $`C`$. Each coordinate satisfies a polynomial over $`K[u]`$ with nonzero leading coefficient. Discard the finitely many values where a leading coefficient vanishes. Specialization and the [elementary height bound for roots](surfaces.md#5-points-in-a-common-number-field) give the estimate. Distinct $`a`$ yield distinct points, so their count grows at least as a positive power of $`H`$.

## 4. Scope and related work

The symmetric power and the pencil criterion are classical. For a fixed curve and field one can already bound the number of classes by a power of $`\log(2H)`$ depending on the Mordell–Weil rank. Indeed the height of the Abel–Jacobi image for a fixed symmetric ample bundle is $`O(1+\log H)`$ in logarithmic notation by functoriality, translating by a fixed $`K`$-rational class when the list is nonempty. The canonical height differs by a bounded amount, and its positive definite quadratic form modulo torsion gives the count by the [Mordell–Weil argument](https://arxiv.org/pdf/2508.05560#page=2). See also [Alvarado](https://arxiv.org/pdf/2505.04219#page=1) for a related count imposing a residue-field condition relative to a chosen gonality map. Here (F) gives a bound uniform across the whole bounded family without a rank parameter.

The second count includes points that are parameterized by abelian varieties. In the [terminology of Viray and Vogt](https://arxiv.org/pdf/2406.14353#page=19), **isolated** points exclude those families as well. Their finiteness for each fixed curve follows from Faltings's theorem. A recent [preprint of Goel](https://hexagonmath.org/pdf/2612.00905v1#page=1) announces uniform bounds independent of height for that smaller set on curves of genus at least two, using further arithmetic inputs. We use neither bound. [Frey's finiteness criterion](https://math.mit.edu/~poonen/papers/dyn_gonality.pdf#page=9) for gonality greater than $`2r`$ also concerns counts without a height cutoff.

One cannot infer finiteness from (1). For example an elliptic curve of positive rank has gonality two and infinitely many rational points. The [quadratic points in the common-field example](fields.md#4-why-the-common-field-matters) illustrate the other limitation. They all occur in fibers of the degree-two coordinate map and already give growth by a positive power. The first count controls complete linear systems represented by the listed points. A moving system may contain infinitely many effective divisors and, in dimension at least two, infinitely many pencils.
