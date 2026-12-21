# Uniform counting by finite étale covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

This paper uses one arithmetic input, the count of number fields in [Field lifts](../field-lifts/README.md#1-the-conditional-result). We obtain bounds uniform over projective algebraic sets specified only by ambient dimension and defining degrees. The defining equations can have complex coefficients of arbitrary size.

The main conclusion describes where rational points of small height can accumulate. Up to a subpower number of pieces they lie on subvarieties that have smooth projective models with **finite geometric étale fundamental group**. The degrees of those pieces are bounded independently of the height limit. This also gives bounds for images of rational points under maps of unrestricted complexity.

## 1. Main theorem

**Arithmetic input (F).** For fixed $`d\ge1`$ and $`\eta>0`$, the number of degree-$`d`$ subfields of $`\overline{\mathbb Q}`$ unramified at all finite primes outside the divisors of a positive integer $`b`$ is $`O_{d,\eta}(b^\eta)`$. We state this hypothesis explicitly throughout. See [the precise statement, proof source and verification record](../field-lifts/README.md#1-the-conditional-result) for its provenance in the Alpöge–Anonymous–Claude release.

Fix positive integers $`n,D`$ and a real $`\epsilon>0`$. Let $`W\subset\mathbb P^n_{\mathbb C}`$ be any closed algebraic set cut out set-theoretically by homogeneous equations of degrees at most $`D`$. The sum of its component degrees being at most $`D`$ is sufficient, by [the projection argument](../field-lifts/abelian.md#1-statement). Write $`W(\mathbb Q,H)`$ for its rational points of height at most $`H\ge2`$, where height is the maximum absolute value of relatively prime integral coordinates.

**Covering theorem under (F).** There is a constant $`C=C(n,D,\epsilon)`$ such that $`W(\mathbb Q,H)`$ can be assigned to at most $`C H^\epsilon`$ pieces, with the following properties.

* A piece is a geometrically integral projective subvariety $`Z`$ over $`\mathbb Q`$ of degree at most $`C`$, contained after extension of scalars in $`W`$. It can be a point.
* Each $`Z`$ has a smooth geometrically integral projective model $`X`$ over $`\mathbb Q`$ with a birational morphism $`\pi:X\to Z`$. The geometric étale fundamental group of $`X`$ is finite of order at most $`C`$. Every point assigned to this piece lies in an open set over which $`\pi`$ is an isomorphism.
* In addition there is a geometrically connected finite étale cover $`\widetilde X\to X`$ over $`\mathbb Q`$ with trivial geometric étale fundamental group. Each assigned point lifts to a rational point of $`\widetilde X`$.
* These models, morphisms and rational inverses on the isomorphism opens have bounded complexity and polynomial height. Concretely we may bound by $`C`$ the projective dimensions, the numbers and degrees of defining equations, charts and formulas, and by $`H^C`$ the absolute values of their integral coefficients after clearing denominators. We may take all assigned lifts to have projective height at most $`H^C`$.

The constants are not made effective. All arithmetic bounds are uniform over the indicated $`W`$.

**Image theorem under (F).** For a complex projective variety $`T`$ let $`\mathcal E(T)`$ be the union of the images of all nonconstant morphisms to $`T`$ from smooth connected projective complex varieties with finite étale fundamental group. Equivalently one may require trivial étale fundamental group on the sources, by taking their connected universal finite étale covers. No closedness of the union is assumed. For any morphism $`f:W\to T`$ one has

```math
\#\big(f(W(\mathbb Q,H))\setminus\mathcal E(T)\big)
  \ll_{n,D,\epsilon} H^\epsilon. \tag{1}
```

Indeed on each smooth model in the covering theorem the map to $`T`$ is either constant or has image in $`\mathcal E(T)`$. There is no bound required on the target or the map. In particular, whenever every nonconstant morphism from a smooth connected projective variety to $`W`$ has source with infinite étale fundamental group, the entire count is $`O_{n,D,\epsilon}(H^\epsilon)`$.

For an abelian variety $`T`$ the exceptional union is empty. A nonconstant map would lift to every multiplication cover from a simply connected source. Restrict to a curve on which the map is nonconstant. The degree of the pullback of a symmetric ample line bundle would be positive and divisible by every square by [the multiplication formula](https://stacks.math.columbia.edu/tag/0BF9), which is impossible. This recovers [the finite map corollary](../field-lifts/abelian.md) and allows arbitrary fibers when counting distinct images.

## 2. Context and proof map

For fixed varieties [Ellenberg, Lawrence and Venkatesh](https://arxiv.org/abs/2109.01043) obtain sparsity of integral points using variations of Hodge structure. [Brunebarbe and Maculan](https://arxiv.org/abs/2205.05436) prove a subpolynomial estimate for integral points under largeness of the étale fundamental group. Their argument combines covers and the determinant method. In the projective case we obtain the estimate under the source condition in Section 1, which only asks for infinitude of the fundamental group of the source of each nonconstant map. We also allow the variety, its equations and even the field of bounded degree to vary. Our uniformity uses (F).

Here are the steps.

1. [The geometric lemma](covers.md) uses (F) to give few isomorphism types for the fibers of any fixed étale cover on a varying list of points. Matching them with a single fiber gives rational lifts on a new cover without losing the large geometric degrees. Interpolation then forces the geometric fundamental group of a nonconcentrated model to be finite.
2. [Specializing the model](models.md) gives the covering theorem, including its rational lifts. The same proof controls complex equations of unbounded coefficient size by a basis of rational equations detected by the points.
3. [Growing degrees](degrees.md) extends the result to defining degrees bounded by a small power of the height bound. Its preliminary estimate for coverings by varieties of bounded degree is independent of (F).
4. [A common number field](fields.md) proves the image bound for points over one arbitrary number field of bounded degree, uniformly even in its discriminant.
5. [Surfaces](surfaces.md) gives coverings by parametrized rational curves, and [pencils on curves](pencils.md) treats points of bounded degree allowing the residue fields to vary.

## 3. Finite checks

The [ordered conjugate check](check_fields.py) tests the rational encoding and its inverse for fields of degrees two, three and four. The [local determinant check](check_degrees.py) tests derivative selection on residue classes and determinant divisibility. Neither calculation is needed for the proofs. From this directory run the following with Python 3.10 or later.

```sh
python3 -IB check_fields.py
python3 -IB check_degrees.py
```
