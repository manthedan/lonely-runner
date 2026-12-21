# A line outside a rational plane

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Color every horizontal index in a moving progression by an arbitrary rule, varying with the size parameter. Given the limiting lattice, the colors on any one line are independent of the colors on **an entire rational plane** not containing it. Thus three independent columns have conditionally independent colors. We require no bound on the speed height or the rate at which the horizontal mesh shrinks.

## 1. Conditional independence

Use finitely many noncomparable factors in the [presentation setup](../pair-incidence/README.md#1-presentations-and-observations). In each factor take horizontal dimension $`d\ge2`$, $`D=d+1`$, any fixed number $`r`$ of offsets and original columns

```math
M_N(t)(j,n,k)=(Bj,N(vt+n),k),\qquad
v=aBj+h^Tk,\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Thus $`\det B=1/N`$, the basis columns shrink, the speed row $`(aB,h^T)`$ is integral and the shortest nonzero relation in $`(Bj,k)`$ tends to infinity in norm. Use uniform time modulo $`N!`$. Work in local frame charts, where each column has a fixed integral index in the new frame, a real position and its original coordinates at finite primes.

Let $`Z`$ record the ordinary lattices at **all principal levels**. We can also take $`Z`$ to include [polynomial coefficient observations](../nil-marks/coefficients.md#2-the-observation) satisfying the same assumptions as in [pair incidence](../pair-incidence/README.md#1-presentations-and-observations). The assertions below apply to either choice of $`Z`$.

Associate to each primitive column on a rational line a countable collection of bits determined by its original horizontal index $`j`$ and its fixed layer $`k`$. They can be arbitrary deterministic functions depending on $`N`$, with no access to the original vertical integer $`n`$. This includes recording values at every fixed rational multiple of the index with a fixed convention when it is nonintegral. Vertical integrality at a multiple is visible from $`Z`$.

Take a pair of columns $`b_1,b_2`$ and a primitive column $`c`$, requiring that in each factor the columns used there are independent as extended columns. Across different factors impose no further test. Take a joint limiting law on charts with the indicated observations and marks. Let $`\mathcal A`$ contain the bits on every line in the rational span of the pair in their factor. For a pair in separate factors, take all the bits on the two lines. Write $`\mathcal C`$ for the bits on the line of $`c`$.

**Theorem.** In every such joint limiting law, $`\mathcal C`$ and $`\mathcal A`$ are conditionally independent given $`Z`$. Explicitly, for bounded functions $`F`$ of the first collection and $`G`$ of the second,

```math
\mathbb E[FG\mid Z]=\mathbb E[F\mid Z]\mathbb E[G\mid Z].
\tag{1}
```

For fixed chart columns we may use in place of $`G`$ any joint limit of bounded deterministic weights on the pair of original horizontal indices of $`b_1,b_2`$. In particular the three individual line collections are mutually independent given $`Z`$ by the [two-column result](../pair-incidence/README.md#2-conditional-independence). The choices of lines and plane in (1) can depend measurably on $`Z`$.

Using the [observation enlargement for plane colors](../plane-colors/limits.md#1-building-one-system-of-observations) we may additionally obtain mutual independence of the line collections *within* the plane. Thus on a common further extraction with these observations the line collections on the plane together with one line outside it are all mutually independent. Statement (1) itself holds already with the ordinary observations.

## 2. Proof map

To prove (1), center the function on $`c`$ against its own position and finite data, including line coefficients when observed. We show that the centered value has zero mean even beside a simultaneous test of the two other horizontal indices and the whole observation.

* [Centering and limits](centering.md) identifies the centered functions. An integral dilation of the third column retains their zero conditional mean, which lets us use the two-column theorem on pairs of such dilates.
* [Rational shifts](shifts.md) remove unused observations if they supply all the units modulo a prime. If the third column alone supplies a unit, two different shifts give independent columns and hence cancellation.
* [Simultaneous lifts](lifts.md) use primes at which at least one member of the pair supplies a unit. Only the pair is lifted to integral columns. Pull the third test back as a rational column of denominator $`p`$ and clear that denominator before comparing different primes. Proportional pullbacks at $`p`$ and $`q`$ force a rare horizontal congruence.
* [Position and residue laws](moments.md) deduces independent triple intensities, including an application to winner elections under a dimension condition.

## 3. Horizontal dimension one

The theorem also allows factors of horizontal dimension one with the following two conditions.

* If both anchors are in the same such factor, at least one anchor uses a nonzero layer.
* If the distinguished third line is in such a factor, its layer is nonzero.

Indeed [the pair input](../pair-incidence/README.md#2-conditional-independence) applies to the anchors under the first condition, and to independent pairs of pulled-back third columns under the second. The shift projection preserves the layers in question, with a fixed invertible change of coordinates if necessary. In the [content deletion](lifts.md#2-the-third-column) use the product intensity when $`l=b-s\le d`$ in each factor, as in [the position calculation](moments.md#1-real-positions). If $`l>d`$, Smith reduction instead gives $`D=d+1`$ independent linear lattice columns, or independence is impossible. The reduction uses fixed matrices, so vertical sizes are $`O(1/p)`$ and horizontal positions bounded. The determinant excludes this case at large $`p`$. Finally the only estimate in the [comparison of different primes](lifts.md#3-comparing-different-primes) requiring $`d\ge2`$ concerns a third column with zero layer. The plane argument uses a plane not contained in the zero layer in dimension one, as in [the affine extension](../plane-colors/limits.md#2-passing-to-the-conditional-law). This proves the extension.

In particular the [counting results](moments.md#3-arbitrary-index-tests) include arbitrary nonzero layers in horizontal dimension one under their stated condition $`b-s\le d`$. For the election argument with these factors take all participating labels in their nonzero layers.

## 4. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_pullbacks.py
python3 -IB check_residues.py
```

* [The pullback check](check_pullbacks.py) tests 97,768 anchor pairs, 18,712 simultaneous lifts, 31,290 rational shifts, 28,350 third-column pullbacks and 932 proportional pairs across primes.
* [The residue check](check_residues.py) enumerates 62,202 matrices in 74 row subgroup orbits, checking the containment law and transitivity by elementary row operations.

These check finite identities only. The proofs of the limiting assertions are independent of these computations.
