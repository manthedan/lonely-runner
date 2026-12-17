# Saturated differences of lattice points in a zonoid

[Main results and proof index](README.md)

A zonoid is a Hausdorff limit of finite Minkowski sums of closed line segments, allowing translations. Its relative interior is taken in its affine hull. We call a lattice point a *site*. We prove a saturation statement by extending the [four-point reflection argument](../parity-limit/sites.md) to a family of matrices.

**Theorem 1.** Let $`S`$ consist of all sites of a lattice $`\Gamma`$ in a closed zonoid of dimension at most three, or in its relative interior. If $`S`$ is nonempty and $`x_0\in S`$, then

```math
D=\langle x-x_0:x\in S\rangle_{\mathbb Z}
  =\Gamma\cap\operatorname{span}_{\mathbb R}(S-S).
```

In particular, the lattice sites in the affine hull of $`S`$ form exactly $`x_0+D`$. Consequently a homomorphism $`\chi`$ on $`\Gamma`$ with a single value on $`S`$ has that same value on every lattice site in the affine hull of $`S`$.

## 1. A four-point transformation

**Lemma 2.** Let $`Z`$ be a zonoid of dimension at most three. Let $`T`$ be a real four-by-four matrix with row sums one. Write $`T_i`$ for row $`i`$. Suppose for all $`i\ne j`$,

```math
T_i+T_j\ge0\quad\text{coordinatewise},\qquad
\|T_i-T_j\|_1\le2.
\tag{1}
```

For any four $`x_i\in Z`$, at least one $`y_i=(Tx)_i`$ belongs to $`Z`$. The same holds for relative interior points.

**Proof.** Work in affine coordinates on the hull of $`Z`$. The row sums make the assertion independent of the origin, and one can project approximating sums of segments onto this hull. If a scalar vector $`a`$ satisfies $`\sigma\cdot a=0`$ with signs $`\sigma_i\in\{\pm1\}`$, it is a nonnegative linear combination of $`\sigma_i e_i-\sigma_j e_j`$ with no cancellation in $`\ell^1`$. Match the positive and negative masses of $`\sigma_i a_i`$ in any order. The total weight in the decomposition is $`\|a\|_1/2`$. For equal signs the corresponding pair maps under $`T^{\mathsf T}`$ to a signed row difference of norm at most two. For opposite signs the sum of the two rows is nonnegative with total two. Thus

```math
\|T^{\mathsf T}a\|_1\le\|a\|_1.
```

Write $`h_Z(f)=\max_{x\in Z}f(x)`$ for the support function.
If $`\sum_i\sigma_i f_i=0`$ for linear forms $`f_i`$, then

```math
\sum_i h_Z((T^{\mathsf T}f)_i)\le\sum_i h_Z(f_i).
```

For a centered segment $`[-v,v]`$ this is the scalar inequality for $`a_i=f_i(v)`$. A translation contributes equally on the two sides, since $`\sum_j(T^{\mathsf T}f)_j=\sum_i f_i`$. The conclusion follows by additivity of support functions and passage to limits.

If every $`y_i`$ misses the closed body, choose $`g_i`$ with $`g_i(y_i)>h_Z(g_i)`$. Four forms in dimension at most three admit a nontrivial dependence $`\sum_i b_i g_i=0`$. Take $`f_i=|b_i|g_i`$ and $`\sigma_i`$ the sign of $`b_i`$, choosing either sign at zero. At least one strict inequality survives. Then

```math
\sum_i h_Z(f_i)<\sum_i f_i(y_i)
  =\sum_i (T^{\mathsf T}f)_i(x_i)
  \le\sum_i h_Z((T^{\mathsf T}f)_i),
```

impossible. The relative interior version follows by first shrinking slightly about a relative interior point, retaining the four inputs.

## 2. Proof of saturation

Write $`\Lambda`$ for the lattice on the right of the theorem and $`s`$ for its rank. If $`D\ne\Lambda`$, choose a prime $`p`$ dividing its index. Select $`x_1,\ldots,x_s`$ so that $`x_i-x_0`$ give a basis of $`D/pD`$. They are therefore linearly independent over the reals. Their images in $`\Lambda/p\Lambda`$ are dependent since the determinant of the inclusion $`D\hookrightarrow\Lambda`$ is divisible by $`p`$. Thus there is a nonzero vector $`b`$ modulo $`p`$ with

```math
\sum_{i=0}^s b_i=0\pmod p,\qquad
\sum_{i=0}^s b_i x_i\in p\Gamma.
```

Take the least nonnegative residues after multiplying this relation by any nonzero scalar. If they sum to $`p`$, dividing the combination by $`p`$ gives a site by convexity. Subtract $`x_0`$ and multiply by $`p`$ to contradict the basis property in $`D/pD`$. The same applies to the negative relation. Since the two sums together are $`p`$ times the number of nonzero positions, this forces $`s=3`$, no zero position and sum $`2p`$ for every multiple.

For each position $`i`$ separately take the multiple with residue $`p-1`$ there, and denote the residue vector by $`b^{(i)}`$. Use rows

```math
T_i=p^{-1} b^{(i)}-e_i.
```

Each has sum one. Its entry at $`i`$ is $`-1/p`$ and all others are at least $`1/p`$. Any pair has nonnegative sum. Their coordinatewise minimum sums to at least zero, because the two $`-1/p`$ entries are offset by the two remaining coordinates. As both rows have sum one, subtracting twice the sum of the minima from two gives the norm of their difference. This proves (1). By Lemma 2 some $`y_i`$ belongs to the body with the required convention. It is integral by the congruence, so it belongs to $`S`$. But then

```math
\sum_j b^{(i)}_j(x_j-x_0)=p(y_i-x_0)+p(x_i-x_0)\in pD,
```

again a contradiction.

The proof relies on the dimension bound only at the four-point transformation and the residue count. The four row choices can require different multiples of the relation. No classification of empty simplices is needed.

## 3. Corollaries and boundary variants

Throughout this section $`\Gamma`$ has rank $`1\le r\le3`$. Boxes use a finite list of nonzero lattice columns $`v_i`$ with positive capacities $`\lambda_i`$.

**Two colors in every translate.** If $`\chi`$ is constant and nonzero on a nonempty $`S`$ as in Theorem 1, zero lies outside its affine hull. Hence a rational linear equation $`w(x)=1`$ holds on $`S`$, by rational elimination in lattice coordinates.

Suppose $`\sum_i\lambda_i>r+1`$ and every proper linear subspace $`U`$ has $`\sum_{v_i\in U}\lambda_i\le\dim U`$. Then in every translate of $`\sum_i(0,\lambda_i)v_i`$ the sites have at least two distinct values under any nonconstant character of $`\Gamma`$. Indeed the columns span by the mass conditions. The open sum is the interior of the closed zonotope, since any interior point may be moved a little farther from the center and then mixed back with the center. The [degree-one moment theorem](../lattice-trace/moments.md) gives full affine span. Theorem 1 now gives the full lattice of differences, ruling out a single value, including zero.

**Half-open boxes in a pointed cone.** Suppose the cone generated by the columns contains no line. Put

```math
B=\sum_i[0,\lambda_i)v_i.
```

The assertion of Theorem 1 holds for either $`S=B\cap\Gamma`$ or $`S=(B\cap\Gamma)\setminus\{0\}`$ when nonempty. In the first case shrink the upper bounds slightly and use the closed theorem. In the second case a convex combination of nonzero sites is still nonzero. At the four-row step shrink the upper bounds retaining the four chosen sites and separate all outputs outside the resulting closed zonotope strictly. If the only outputs in it equal zero, at most one output equals zero since the four inputs are affinely independent and the rows are distinct. Use a nonzero weak support at zero. Some strict separator has nonzero coefficient in the dependence, so the same contradiction applies.

In particular if all nonzero half-open sites have one nonzero color, then the total is at most $`r+1`$. To see this, write $`w=\ell/b`$ with $`\ell`$ integral and $`b`$ a positive integer, using the equation above. If the site set is empty take $`\ell=0`$ and $`b=1`$. For a large prime $`p\nmid b`$ take $`\lceil p\lambda_i\rceil-1`$ copies of each $`v_i`$. A nonempty subset summing to $`u\in p\Gamma`$ gives the nonzero site $`u/p\in B`$ and hence $`\ell(u)=bp`$. As in the [Boolean degree proof of Corollary 4](../parity-limit/sites.md#3-the-origin-as-an-allowed-exception), the function over $`\mathbb F_p`$

```math
\prod_{j=1}^r(1-u_j^{p-1})\left(1-b^{-1}\binom{\ell(u)}p\right)
```

on the subset indicators equals one at the empty selection and zero elsewhere. The binomial coefficient has Boolean degree at most $`p`$ by extracting the coefficient of $`z^p`$ from the product of the factors $`1+X_s((1+z)^{\ell(v_s)}-1)`$ over the copies $`s`$. This also works for negative values of $`\ell(v_s)`$ by formal expansion. At $`\ell(u)=bp`$ the binomial coefficient is $`b\bmod p`$. The degree bound $`r(p-1)+p`$ is smaller than the number of indicators for large $`p`$ if the total exceeds $`r+1`$. Every monomial of this degree omits an indicator, so the alternating sum over the Boolean cube vanishes. Yet only the empty selection contributes, a contradiction.

**Supported sites.** Suppose now the columns generate $`\Gamma`$. Take the nonzero sites of $`B`$ that belong to the integer span of the columns on their minimal cone face, allowing the whole cone. Call this set $`S`$, as in [the supported selection proof](../parity-limit/selection.md#1-auxiliary-primes-and-cost). It includes all interior sites. Suppose that there is an interior site and that any two distinct members of $`S`$ have interior midpoint. Then Theorem 1 holds for this $`S`$.

Take an interior site as $`x_0`$. A relation summing to $`p`$ has at least two positive residues. In its convex combination extract a positive weight on the midpoint of two such inputs, so the result lies in the interior. In the four-point step, if all outputs miss the interior, rescale weak separators as in Section 1. Equality forces $`(T^{\mathsf T} f)_i`$ to support at each input, hence to have support value zero. Indeed a positive value on any column would allow an increase because every upper endpoint is slack. Since $`0`$ belongs to the body, all support values are nonnegative. Equality of their sums now gives $`h(f_i)=0`$ individually, where $`h`$ is the support function of the closed box image. Thus each $`f_i`$ is nonpositive on the cone. At the interior input $`x_0`$ we have $`(T^{\mathsf T} f)_0=0`$, so $`f_0=p\sum_{j\ne0}T_{j0}f_j`$. For $`i\ne0`$, $`(T^{\mathsf T}f)_i`$ has coefficient at least $`1/p`$ on every $`f_j`$ with $`j\notin\{0,i\}`$ after this substitution. Its coefficient on $`f_i`$ is

```math
pT_{0i}T_{i0}-1/p\ge0.
```

Thus each $`f_j`$ for $`j\ne0`$ vanishes at two distinct inputs and hence at their interior midpoint. Each is zero, which also kills $`f_0`$ and gives the contradiction.
