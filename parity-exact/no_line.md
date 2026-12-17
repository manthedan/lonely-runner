# Excluding the case with no line of mass one

[Main results and proof index](README.md)

Suppose a limiting configuration from [the full-rank reduction](../parity-fibers/) has mass strictly below one on every line through zero. Use [the finite reduction](finite.md) to obtain a finite list of nonzero vectors $`v_i`$ generating a rank-three lattice $`\Gamma`$, with positive capacities $`\lambda_i`$ summing to four. We retain a nonzero character $`\chi`$ of $`\Gamma`$ modulo two and the following properties.

* The cone is pointed. Line masses are below one, linear plane masses below three and the mass of even columns below two.
* There is no nonempty supported even selection.
* The ordinary interior lattice points of $`\sum_i[0,\lambda_i]v_i`$ are collinear.

Merge equal columns. By [the endpoint argument](endpoint.md) every two proportional columns have now been merged, and at least eight directions remain. By [the three-plane theorem](three_planes.md) at most two planes have mass at least two.

## 1. A nearby translated sum

By [the perturbation proposition](perturb.md) there must be a sequence of sums

```math
Z'=u+\sum_i[0,\lambda'_i]v_i
```

with total mass strictly greater than four and no even lattice point in their interiors, with $`u\to0`$ and $`\lambda'_i\to\lambda_i`$. We use a fixed finite list of vectors, allowing new nonzero vectors of $`\Gamma`$ with limiting capacity zero. All capacities are nonnegative and we omit zeros at each step. The lattice and character stay fixed. For all large steps the strict line, plane and even mass bounds persist. Also at most two planes can have mass strictly above two. Indeed all such planes are spanned by pairs of columns so the candidate list is finite, and any plane recurring infinitely often has limiting mass at least two.

Pass to a subsequence on which the set of planes of mass strictly above two is fixed. Write $`S'=\Gamma\cap\operatorname{int}Z'`$ and $`D'=\operatorname{span}(S'-S')`$. By the [interior difference theorem](../lattice-trace/trace.md),

```math
D'\supseteq\bigcap_{\lambda'(P)>2}P,
```

intersecting only linear planes and taking the whole space for an empty intersection. The points of $`S'`$ are odd, so $`\dim D'\le2`$ by the [one-parity theorem](../parity-limit/sites.md). Also

```math
\chi=0\quad\text{on }D'\cap\Gamma.
```

In dimension one this follows by taking a primitive step between consecutive sites. In dimension two, [the common-plane lemma](../parity-fibers/parallel.md#1-a-common-plane-for-differences) gives exactly this vanishing on the saturated lattice.

There must be at least one plane of mass above two. If there were just one then $`D'`$ would equal that plane, impossible since the total even mass is below two. Thus there are two such planes $`P,Q`$. Put $`E=P\cap Q`$ and choose a primitive lattice step $`e`$ on $`E`$. In particular $`E\subseteq D'`$ and $`\chi(e)=0`$.

Take primitive integral normals $`x`$ of $`Q`$ and $`y`$ of $`P`$. The image of $`S'`$ under $`(x,y)`$ is a point or lies on a line on which both coordinates vary. Indeed the kernel $`E`$ is contained in $`D'`$, and if the image were one-dimensional with a constant coordinate, then $`D'`$ would be $`P`$ or $`Q`$, contradicting the even mass bound again.

## 2. Matching levels in one residue class

In the unperturbed list $`P`$ and $`Q`$ each have mass at least two. By [the plane-site argument](three_planes.md#1-sites-and-heights) there are supported sites $`b`$ using only $`P`$ and $`c`$ using only $`Q`$, and some column lies on $`E`$. Both sites are odd, so neither lies on $`E`$.

Let $`g`$ be the index of the image of $`\Gamma`$ in $`\mathbb Z^2`$ under $`(x,y)`$. Its intersection with each coordinate axis has step $`g`$, by surjectivity on the other coordinate. In particular $`x(b)`$ and $`y(c)`$ are nonzero multiples of $`g`$. Label the columns in $`P\setminus E`$ by $`X`$, those in $`Q\setminus E`$ by $`Y`$ and those outside both planes mixed. Then $`x(b)`$ is strictly inside the range of $`x`$ on the original $`X`$ sum. Indeed any nonzero endpoint would require a positive capacity to be used in full. Likewise $`y(c)`$ is strictly inside the original $`Y`$ range.

Take a sufficiently late perturbed sum and let $`\alpha,\beta,\gamma`$ denote its masses on $`E,X,Y`$ respectively. Thus

```math
0<\alpha<1,\qquad \beta+\alpha>2,\qquad\gamma+\alpha>2.
```

Let $`M`$ be the translation $`u`$ plus the sum from fixed sufficiently small open counts on the mixed columns. Use only levels in $`g\mathbb Z`$ for both heights. List those $`x`$ levels strictly inside the range from $`M`$ and $`X`$, and similarly the $`y`$ levels from $`M`$ and $`Y`$. The lists contain $`x(b)`$ and $`y(c)`$ respectively by the strict margins above.

Each listed $`x`$ occurs in $`S'`$ for the chosen mixed counts. Indeed choose open $`X`$ counts realizing the level, then complete by strict covering in $`Q`$ with the $`Y`$ and $`E`$ columns, in the lattice $`\Gamma\cap Q`$. Their mass is above two and all line masses are below one. The resulting $`y`$ must be a listed multiple of $`g`$. Likewise each $`y`$ occurs. By the projection property of $`S'`$ in Section 1, these two lists form a matching, say of size $`m`$.

We recall the interval argument in [Section 3 of the three-plane theorem](three_planes.md#3-matching-two-varying-heights). Fix a coordinate along $`E`$ taking $`e`$ to one. Each listed $`x`$ has an open interval in this coordinate in the $`X`$ sum, and likewise for $`y`$ in the $`Y`$ sum. These intervals are nonempty because both groups have mass above one and hence rank two. Correct them by subtracting lattice lifts of the respective axis points, put the offset of $`M`$ on the first family, and add half the open $`E`$ interval to both families, then negate the second. Viewed modulo one, two intervals intersect precisely for a matched pair. If $`m\ge2`$ the sum of all their lengths is at most two. In fact, marking one intersection per pair, in each cyclic gap the forward part of the first arc in one family and the backward part of the next arc in the other family cannot overlap or pass the opposite mark. Interchanging the two families and summing gives the bound.

The [slice bound](three_planes.md#2-a-planar-slice-estimate) gives total length at least $`\beta-1`$ for the $`X`$ slices before adding the half interval, and similarly $`\gamma-1`$ for $`Y`$. Here $`x/g`$ is a primitive coordinate on $`\Gamma\cap P`$, and an integral second coordinate equal to one on $`e`$ measures the same lengths. Reverse individual columns to positive first coordinate, accounting for the resulting translation of the grid. The perturbed list can have unequal parallel multiples. In that case, from the common lower endpoint replace each group along one direction by its primitive step of capacity the sum of the capacities on that line. This is below one and gives a contained segment since each multiple has length at least one in primitive units. Each slice length on the original grid dominates that of the smaller sum, to which the bound for nonparallel vectors applies. The same reasoning works for $`Y`$.

The open $`E`$ interval itself has length at least $`\alpha`$. Thus if $`m\ge2`$ the sum after addition is at least

```math
\beta+\gamma-2+m\alpha>2+(m-2)\alpha\ge2,
```

a contradiction. Hence $`m=1`$. In particular $`x(b)`$ and $`y(c)`$ occur together at some $`s'\in S'`$. But $`s'-b-c\in\mathbb Ze`$, an even step times an integer. Both $`b,c`$ are odd, so $`s'`$ is even. This final contradiction rules out a limit with every line mass below one.
