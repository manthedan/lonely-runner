# A quadratic threshold for dense families of short relations

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We bound the heights of triples of positive integers that satisfy a short integer relation. We consider families containing $`N^{3-o(1)}`$ triples from three lists of size at most $`N`$. For any two fixed labels, the coefficient of the third label must have small multiplicities. Under the gcd conditions below the largest label, after dividing out the common gcd, can have exponent at most two on such a family.

The proof represents the ratios of the three coefficients by rational functions in a bounded number of coordinates. The coefficients themselves carry additional arithmetic information in their common scale. We take alternating products on cubes to eliminate factors depending on any two labels. A modular sample then gives small rational numbers on an entire product of three sets. We differentiate these constraints, obtaining an obstruction from the infinitesimal motions of a projective line.

## 1. The result

Let $`N\to\infty`$. Use three lists of at most $`N`$ distinct positive integers each, all bounded by $`N^C`$ for some fixed $`C`$. On a set of ordered triples $`(x,y,z)`$ from their product, called edges, let

```math
\begin{gathered}
xA+yB+zC'=0,\qquad ABC'\ne0,\qquad
h=\max(|A|,|B|,|C'|)\le N^{1+o(1)},\\
g=\gcd(x,y,z),\qquad D=\max(x,y,z)/g.
\end{gathered}
```

Use one integral coefficient triple per edge. Assume the following bounds uniformly.

* Each pair of speeds has gcd at most $`gN^{o(1)}`$ on the edge. Each pair of coefficients has gcd $`N^{o(1)}`$.
* For fixed $`y,z`$, each value of $`|A|`$ occurs on at most $`N^{o(1)}`$ edges. Use the same assumption on $`|B|`$ at fixed $`x,z`$ and $`|C'|`$ at fixed $`x,y`$.

**Theorem.** For every fixed $`\mu_0>2`$ the edges with $`D\ge N^{\mu_0}`$ number at most $`N^{3-\delta}`$ for some $`\delta>0`$ and all sufficiently large $`N`$.

Equivalently there is no sequence of $`N^{3-o(1)}`$ such edges. The power saving can be made uniform for fixed $`C,\mu_0`$ with fixed sufficiently small positive exponents in place of the $`o(1)`$ losses. Indeed failure would give a diagonal sequence with the losses tending to zero and the edge exponent tending to three.

We can replace the pairwise coefficient gcd assumption by primitivity of $`(A,B,C')`$. Indeed $`\gcd(A,B)`$ then divides $`z/g`$. Fix $`y,z`$ and discard $`|A|`$ having gcd greater than $`N^\epsilon`$ with $`z`$. For any fixed $`\epsilon>0`$ these values number at most $`N^{1-\epsilon+o(1)}`$ by summing over divisors of $`z`$. The opposite multiplicity bound makes this loss negligible on any family with $`N^{3-o(1)}`$ edges. Apply this to the other two gcds and let $`\epsilon`$ decrease sufficiently slowly.

**Weighted consequence.** In the [weighted triple problem](../three-omissions/README.md#1-weighted-triples), for fixed $`\mu_0>2`$ there exists $`\delta>0`$ such that

```math
\sum_{\substack{D\ge N^{\mu_0}\\h\ge N^{1-\delta}}}
w(x,y,z)\le N^{2-\delta} \tag{2}
```

eventually, for a fixed polynomial bound on the speeds. To see this, suppose along a diagonal sequence that $`h=N^{1+o(1)}`$ and the weight on the indicated family is at least $`N^{2-o(1)}`$. Keep edges with weight at least $`N^{-1-o(1)}`$, choosing the exponent loss to tend to zero sufficiently slowly. There are $`N^{3-o(1)}`$ of them by $`w\le1/h`$. Each coefficient has absolute value $`N^{1+o(1)}`$ there. The opposite divisor bound with divisor equal to this absolute value shows its multiplicity at a fixed pair is subpower. The primitive form of the theorem gives a contradiction.

The saving in (2) is ineffective. This gives a quadratic threshold near the largest coefficient scale. The [earlier weighted estimate](../ordered-slots/README.md#1-weighted-triples) works across all coefficient exponents bounded away from zero with a larger height threshold. Extending (2) to those exponents remains a separate problem. Neither the grid exponent one nor the Lonely Runner Conjecture follows here.

## 2. Normalization and projective coordinates

Suppose the theorem fails on a sequence with $`N^{3-o(1)}`$ edges as above. We call this the full exponent. A restriction of a list or of a set of pairs has full exponent when its size is $`N^{1-o(1)}`$ or $`N^{2-o(1)}`$, respectively.

We may fix one common gcd $`g`$ for a full exponent of edges. Indeed for each integer $`g`$ let $`n_g`$ be the number of labels divisible by it, across all three lists. Then $`\sum_g n_g\le N^{1+o(1)}`$ by the divisor bound. The edges with $`n_g<N^{1-\epsilon}`$ number at most $`N^{3-2\epsilon+o(1)}`$ by summing $`n_g^3`$ there. Take $`\epsilon\downarrow0`$ sufficiently slowly and pigeonhole among the remaining $`N^{o(1)}`$ choices. Divide all speeds on this family by the resulting $`g`$. Pairwise speed gcds on edges are now subpower. We may also fix the common gcd of the three coefficients, since it is subpower, and divide them by it. This preserves the multiplicity bounds.

Use dyadic restrictions and subsequences to give the three speed lists fixed height exponents. The largest is $`\mu\ge\mu_0>2`$. Each absolute coefficient can be taken to have exponent one, by excluding smaller values using the multiplicity bound. Thus the largest two speed exponents coincide by the equation. In particular all hypotheses in [the rational chart theorem](chart.md) hold. We obtain a full-exponent family on which $`[A:B:C']`$ has a bounded multilinear rank representation. This means that a bounded number of rational coordinates can be attached to each label so that three trilinear forms yield the indicated ratios on edges. All data have polynomial height. The three outputs at an edge can differ from the specified coefficients by an arbitrary common nonzero scalar.

The step using $`\mu>2`$ is the [rectangle determinant](../height-cap/determinant.md) on short relations. Applied on a bounded but sufficiently long list of rows it bounds the transcendence degree of a family of slope records. The [finite extension argument](chart.md#3-the-finite-extension-argument) then uses auxiliary polynomials produced in small residue classes. It ensures that the algebraic extensions needed over a transcendence basis have bounded total degree. Interpolation across the three modes gives the representation above.

## 3. From a projective representation to a sample

For the rest of the proof use one nonprincipal ultrafilter along this sequence. In the ultraproduct of the rational numbers write $`E`$ for the field of elements of rational height $`N^{O(1)}`$ and $`K`$ for those of height $`N^{o(1)}`$. The height of a reduced rational number is the larger absolute value of numerator and denominator. These are ordered fields, and $`K`$ is relatively algebraically closed in $`E`$ by the rational root theorem. Fixed-degree polynomial expressions with data in $`E`$ have representatives at the finite indices, and equalities in $`E`$ mean equality along the ultrafilter. All limits and inequalities of exponents below are taken along it.

Use the coordinate models of [the pair factorization](pair.md), including the speeds among the label coordinates. These are smooth projective varieties $`V_1,V_2,V_3`$ over $`E`$, with suitable affine opens containing the retained labels. Coordinate functions for the speeds are denoted by $`x,y,z`$. They are nonzero there after restricting the opens. Any proper closed subset of a mode captures at most a power-saving number of labels, and the corresponding assertion holds on the product. In particular the representations $`G_1,G_2,G_3`$ chosen in [the modular sample](sample.md#1-extending-the-integral-tensor) are regular on the product of the chosen opens and satisfy

```math
xG_1+yG_2+zG_3=0 \tag{3}
```

identically. On the retained edges their values are proportional to $`A,B,C'`$. Equation (3) satisfies the hypotheses of [the rigidity lemma](rigidity.md), which proves that all replacement speeds given by single-mode rational functions are proportional to the original speeds.

On each mode augment a point by a scalar, denoted respectively by $`a,b,c`$. Use the function

```math
F=aG_1+bG_2+cG_3.
```

The [sample proposition](sample.md) supplies Zariski dense sets $`S_i`$ of points of $`V_i\times\mathbb A^1`$ over $`E`$. They have the following properties.

* The added coordinates are positive integers of subpower size. The original speeds are from the three lists, respectively. On every sampled triple the largest speed is $`N^{\mu+o(1)}`$ and each pair gcd is subpower.
* On the entire product, $`F\ne0`$, and every alternating ratio on a cube belongs to $`K`$. The ratio is the product of the four values of $`F`$ at even vertices divided by the corresponding product over odd vertices, using two choices from each set.
* On every such triple there are integers $`A',B',C''`$ of size at most $`N^{1+o(1)}`$ satisfying

```math
xA'+yB'+zC''=0,\qquad aA'+bB'+cC''\ne0. \tag{4}
```

For clarity, the sampled triples need not be original edges. The [factorization](pair.md) uses the theorem of the cube on a product of varieties and a [common divisor estimate](../dense-endpoint/contents.md) to build a larger array. Its polynomial entries represent the three coefficients together with three auxiliary projective points, one for each pair. The [height comparison](metric.md) gives nearly constant logarithmic heights of the auxiliary points outside power-saving sets of pairs. It uses the canonical height on an abelian variety and an elementary restriction by enclosing balls. The [integral extension](extension.md#1-making-the-full-tensors-integral) and [common residue sample](extension.md#2-a-common-residue-sample) then give the properties above. In particular (4) uses the integral coefficients obtained after separating the three primitive pair vectors. It is the alternating ratio that removes their contributions.

## 4. The contradiction

Apply the [descent proposition](descent.md) to $`F`$. It gives, on fixed nonempty opens in the augmented modes, that all projective cross ratios among distinct parameters

```math
a/x,\qquad b/y,\qquad c/z
```

from the samples belong to $`K`$. The proof starts by extending derivatives of sampled points to rational vector fields. On the zero set of $`F`$ such variations must preserve its equation. Rigidity in (3) first gives a common motion $`f(t)`$ of the three parameters, by setting all of them equal to $`t`$. The equation on the full zero set bounds its degree by three. A commutator with the simultaneous translation then excludes the cubic term, yielding invariance of the cross ratios.

There are infinitely many distinct parameters on these opens by Zariski density, since each is a free coordinate divided by a nonzero function. Choose one sampled point from each open giving three distinct values. The [denominator calculation](fraction.md#1-from-a-projective-chart-to-an-affine-one) shows that

```math
\frac{x/a-y/b}{x/a-z/c}\in K.
```

Thus there is a relation of subpower height among $`x,y,z`$ which also annihilates $`(a,b,c)`$. Indeed a linear relation on $`x/a,y/b,z/c`$ with coefficients in $`K`$ summing to zero is obtained by clearing this fraction. Divide the coefficients by $`a,b,c`$ respectively and clear the subpower denominators. The relation is independent of (4). The cross product of the two integral coefficient vectors is therefore a nonzero integer multiple of $`(x,y,z)/\gcd(x,y,z)`$, yet has size at most $`N^{1+o(1)}`$. This contradicts the exponent $`\mu>2`$ and proves the theorem.

## 5. Sharpness and finite checks

For each fixed integer $`M\ge1`$, [a single list of primes](sharpness.md) in $`[MN^2,2MN^2)`$ achieves total weight $`\gg_M N^2`$ with pairwise coprime coefficients and speeds on each edge. Thus even the weighted assertion cannot have a smaller exponent than two.

The [finite checks](check_descent.py) are independent of the asymptotic proof. From this directory run

```sh
python3 -IB check_descent.py
```

The script checks two symbolic Taylor identities, 2,401 polynomial commutators, 8,750 cross-ratio derivatives, 30,230 alternating cubes on a modular sample and the divisibility calculations for the affine ratios.
