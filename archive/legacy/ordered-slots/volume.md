# Exact section means

[Main results and proof index](README.md)

## 1. Sections

Use the notation $`k,d,\ell,m,a_i,S,H_b,W`$ of [the determinant](widths.md#1-the-normal-inequality). For a monotone binary word $`s`$ of length $`d+1`$, define $`M`$ as the mean of $`c_s`$ in (3) there on the section $`\sum x_i=m`$ of $`\prod_i[0,a_i]`$, uniform in the first $`k-1`$ coordinates. All positions and bits are numbered from zero.

Use the following symmetries, applying them to both the word and the shape.

* Reversing the slots reverses the word and the list of widths.
* Replacing each $`x_i`$ by $`a_i-x_i`$ complements all bits and replaces $`m`$ by $`S-m`$.

They preserve the section measure, $`M,W,S`$ and the set of costs up to relabeling. Include all these shapes in the determinant tests. It suffices to take

```math
s=(1^u,0^v),\qquad u+v=d+1,\qquad u\le v.
```

For $`u<\lfloor(d+1)/2\rfloor`$ use all widths two and $`m=k`$. Otherwise use the following shapes.

```math
\begin{array}{c|cl|r}
  k &u& (a_i)&m\\ \hline
  7&2&(200,200,175,196,205,205,205)&690\\
  8&3&(100,100,100,93,93,100,100,100)&393\\
  10&3&(100,100,100,92,90,98,102,102,102,102)&493
\end{array}
```

The [exact calculation](check_volume.py) gives $`0\le M<W`$ and

```math
\begin{array}{c|cc}
  k&\dfrac{S-(2+1/\ell)M}{W-M}
  &\dfrac{M}{\ell(W-M)}\\ \hline
  7 &<2.973012&<0.15\\
  8 &<2.820075&<0.11\\
  10&<2.71739&\text{unused}
\end{array}
```

The two columns multiply $`\alpha`$ and $`\alpha-a`$ respectively in the [local assertion](widths.md#2-the-local-assertion).

## 2. The polytope

Take an extra coordinate $`z`$ with $`0\le z\le S`$. Impose $`z`$ at most every placement cost. The $`k`$-dimensional volume in $`x_0,\ldots,x_{k-2},z`$ is the integral of $`c_s`$, using $`x_{k-1}=m-\sum_{i<k-1}x_i`$. Divide by $`H_{k-1}/(k-1)!`$ to get $`M`$.

For exactly $`j`$ extra slots billed to the one bits, choose $`j`$ positions from $`0,\ldots,u+j-2`$ and $`\ell-j`$ positions from $`u+j,\ldots,k-1`$. This is precisely the gap condition, since the sequence of gap indices is nondecreasing. The costs of the two choices are the sums of $`a_i-x_i`$ and $`x_i`$ respectively. If $`u=0`$, only $`j=0`$ is possible.

The first $`u`$ positions have equal widths and whenever $`j>0`$ they are all eligible for the first choice, none for the second. Similarly the last $`v`$ positions have equal widths and are all eligible for the second whenever it is needed, none for the first. Thus we sort the first $`u`$ in decreasing order of $`x_i`$ and the last $`v`$ in increasing order, multiplying the volume by $`u!v!`$. In each sorted group it suffices to allow prefixes in the placement, since these minimize cost for the same number chosen. This is the list of inequalities used in the calculation. The final polytope has interior, since we can perturb the point $`x_i=ma_i/S`$ in the section to make the order inequalities strict, then choose $`z>0`$ sufficiently small.

## 3. Exact volume algorithm

Start with the box in the first $`k-1`$ coordinates and $`z`$, then apply the remaining inequalities one at a time. Store vertices in homogeneous integer coordinates with positive denominator first. The tight inequalities at each vertex are kept as a bit mask. A cut keeps all the vertices on its closed side and adds the intersections of the cutting plane with edges having endpoints on opposite open sides. Indeed a point in the relative interior of a face of dimension at least two cannot become a vertex by one cut. Two vertices are adjacent exactly when the face defined by their common tight inequalities has just those two vertices. An edge needs at least $`k-1`$ common tight inequalities. This gives the edge test in the program. A cut satisfied by every vertex adds no needed information and is discarded.

For a face $`F`$ of dimension $`r`$ keep a matrix $`B`$ of $`k-r`$ independent normals to its affine span. Compute

```math
V_B(F)=\frac{\operatorname{vol}_r(F)}
{\sqrt{\det(BB^T)}}.
```

The initial matrix is empty, and at a vertex the value is $`1/|\det B|`$. For positive dimension enumerate the facets of $`F`$ by taking the maximal proper intersections of its vertex set with individual tight-inequality sets. Every facet occurs in this list and contains at least $`r`$ vertices. Cone from a vertex $`x`$ of $`F`$ over the facets not containing it. Use for each such facet $`F'`$ a defining inequality $`c+bX\ge0`$ with row $`b`$. Then

```math
V_B(F)=\frac1r\sum_{F'}(c+bx)\,
V_{\left(\begin{smallmatrix} B\\ b\end{smallmatrix}\right)}(F').
```

Indeed the pyramid height is the slack divided by the length of the projection of $`b`$ to the direction space of $`F`$, and this length is the ratio of the two Gram square roots. This proves the recurrence.

For reuse of a face value, store an index set $`I`$ giving a nonsingular square minor $`B_I`$. If the same face recurs with normal basis $`B'`$, multiply by $`|\det B_I|/|\det B'_I|`$. This is the inverse absolute determinant of the change of basis. All operations are rational, using fraction-free elimination with exact division for the determinants.
