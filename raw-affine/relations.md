# Small integer vectors perpendicular to the coefficients

[Main results and proof index](README.md)

Let $`v=(x,y,z)`$ be nonzero labels from a rational vector space. An integer vector $`k=(a,b,c)`$ with no zero entry, $`\gcd(a,b,c)=1`$ and $`a>0`$ is a normal if $`ax+by+cz=0`$. Write $`h=\|k\|_\infty`$. We say $`t\in\mathbb Z^3\setminus\{0\}`$ is a **tag** if $`k\cdot t=0`$. A tag is proper for $`v`$ if $`v\ne(t_1 u,t_2 u,t_3 u)`$ for every vector $`u`$. Entries of tags may vanish.

## 1. Upper bounds

Use three sets of at most $`N`$ nonzero labels each. Count all pairs $`(v,k)`$ with one label from each set and some proper tag of norm at most $`T\ge1`$. Write $`W`$ for their sum of $`1/h`$. Then

```math
W\le T^4 N^{2+o(1)}.
```

If at least two sets have additive energy $`\le N^{3-\kappa}`$ there is a $`\tau=\tau(\kappa)>0`$ with

```math
W\ll_\kappa T^4 N^{2-\tau}. \tag{1}
```

For tags with three nonzero entries one such set suffices.

Fix $`t`$. We can reduce the labels to nonzero rationals, preserving all existing relations, the additive energies, membership distinctions within sets and all required failures of proportionality to $`t`$. Indeed in the rational span use a rational linear functional missing the finitely many hyperplanes corresponding to nonvanishing of labels, differences, additive defects and nonzero vectors $`t_i v_j-t_j v_i`$ to be preserved. The images of the required normals remain the same coefficient vectors.

If $`t_i\ne0`$ throughout, divide the three sets by their respective $`t_i`$. The scaled labels satisfy the affine relation with coefficients $`(a t_1,b t_2,c t_3)`$ summing to zero. They are pairwise distinct for every counted triple, since equality of two forces all three equal and violates properness. The primitive affine coefficient direction is unique up to sign, and fixes $`k`$ uniquely. Its height $`h'`$ is the height in [Theorem 1](ratios.md), with $`h'\le Th`$. Thus the cost for this $`t`$ is at most $`T`$ times the bound there.

Two zero entries are impossible. For one, permute entries and take the tag primitive in the form $`(p,q,0)`$, where $`pq\ne0`$. Then $`(a,b,c)=(dq,-dp,c)`$ with $`\gcd(d,c)=1`$, up to orientation, and

```math
(qx-py)/z=-c/d.
```

Again the normal is unique up to sign. With $`U`$ the nonzero values of $`qx-py`$, let $`r`$ count their representations. The height of the displayed ratio is at most $`h`$. Ratios of height $`>N^2`$ cost at most $`N`$ in total for the fixed tag. For the others the [kernel estimate](trace.md#1-a-kernel-estimate) on $`U`$ and the third set bounds the sum by

```math
N^{o(1)}\sqrt N\,\|r\|_2
  \le N^{1/2+o(1)}(E_+(X)E_+(Y))^{1/4}
```

using Cauchy on the difference counts of the first two sets $`X,Y`$. This saves a power if one of those two sets has the stated energy bound. Summing over $`O(T^3)`$ tags and decreasing $`\tau`$ gives (1).

## 2. Distinct hit centers in the original circle problem

For any three lists of at most $`N`$ positive integer speeds with the energy hypothesis of (1), use uniform time $`s\bmod1`$. Count triples with simultaneous hits $`|s v_i-m_i|\le1/N`$ at three different centers $`m_i/v_i`$ modulo one. Call the primitive direction of $`v\times m`$ the actual normal, oriented as before. It has no zero entry.

The expected number of these ordered triples for which the actual normal has a tag of norm $`\le T<N/2`$ is $`O_\kappa(T^4 N^{-\tau})`$, including all heights of the speeds and normals. Indeed any such tag is proper, since a proportional triple would have each pair height at most $`T`$. For a pair in reduced ratio $`a/b`$ of height $`<N/2`$, the corresponding linear combination of the two numerators has absolute value $`<1`$ and is zero, forcing equal centers.

For completeness the probability for one fixed actual normal is at most $`8/(N^2h)`$ by the [cross product count](../short-relations/README.md#2-the-contribution-of-a-triple). Write $`G`$ for the triple gcd and $`D`$ for the largest speed divided by $`G`$. The nonzero integral multiple $`(v/G)\times m`$ of the normal has norm at most $`2D/N`$, giving at most $`4D/(Nh)`$ possible multipliers. For each, numerator solutions differ by multiples of $`v/G`$ since this row is primitive. There are at most $`G`$ classes modulo $`v`$, each costing at most $`2/(NGD)`$ in time by the largest speed. Apply (1).
