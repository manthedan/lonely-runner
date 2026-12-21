# Combining marginal counts with the mesh bound

[Theorem](README.md) · [Mesh](mesh.md) · [Exact check](check.py)

## 1. Three counts

Use indices $`0,1,2`$. Let $`H_i,s_i\ge0`$ satisfy

```math
\sum H_i=8/5,\qquad \sum s_i=2/5,\qquad H_i+s_i\le 1.
```

Permute the indices so that $`s_0`$ is largest and $`H_1\ge H_2`$. Put $`S_i=2/5-s_i`$, $`U(x)=x-x^2/2+x^3/6`$, acting componentwise on vectors.

Suppose $`X_i`$ are nonnegative integer counts of means $`h_i\le H_i`$, with $`b_i=1_{\{X_i>0\}}`$ and $`q_i=\mathbb E b_i`$. Assume

```math
\begin{aligned}
  h_i-h_i^2/2&\le q_i\le h_i-h_i^2/2+H_i^3/6,\\
  \mathbb E X_iX_j&=h_i h_j,\qquad
    \mathbb E X_i b_j=h_i q_j\quad(i\ne j).
\end{aligned}
```

We prove these conditions are incompatible with [the last-departure bound (3)](mesh.md#3-charging-one-family) when $`Q_i\le U(H_i+s_i)`$. Thus we need no estimate on $`\mathbb E X_0 X_1 X_2`$.

Take a symmetric matrix $`T`$ with zero diagonal, entries between zero and one, and sum two above the diagonal. It is a convex combination of the three trees with two edges on the three indices. Since $`(X_i-b_i)(X_j-b_j)\ge0`$,

```math
\mathbb E b_i b_j\ge h_i q_j+q_i h_j-h_i h_j.
```

For a tree the number of occupied vertices minus the number of edges between them is at least the indicator of a nonempty occupied set. Consequently

```math
\Pr\left(\sum X_i=0\right)\ge
  1-\sum q_i+q\cdot Th-\tfrac12 h\cdot Th.
```

The difference between this lower bound and the mesh upper bound with $`Q`$ replaced by $`U(H+s)`$ must be nonpositive. We show that for some $`T`$ and $`\lambda\in\{0,1\}`$ it is positive.

## 2. Allowing for lost centers

Write $`z=H-h`$, $`D=U(H)-q`$, $`d=H-U(H)`$. All three vectors are nonnegative. We have

```math
(1-H_i)z_i\le D_i\le (1-H_i/2)z_i+H_i^3/6
```

by the marginal bounds and $`0\le z_i\le H_i`$. Put

```math
\begin{aligned}
  a_i&=1-(TH)_i-S_i/2,\\
  c_i&=(Td)_i/2-\lambda 1_{\{i=1\}}s_0^2/6,\\
  B&=1-H\cdot TH/2-a\cdot U(H)-S\cdot U(H+s)/2\\
  &\qquad -s\cdot s/2+\lambda(H_1 s_0^2/6-H_1^3/72).
\end{aligned}
```

Here $`B`$ is the difference at $`h=H`$, $`q=U(H)`$. The change to the actual difference equals

```math
a\cdot D+c\cdot z+
  \tfrac12 z\cdot T(d+D-z)+\tfrac12 z\cdot TD.
```

The last two terms are nonnegative since $`d+D-z=h-q\ge0`$. Bounding $`D_i`$ on the appropriate side according to the sign of $`a_i`$ and then taking endpoints in $`z_i`$, it suffices to have

```math
B+\sum_i \min\left\{
0,\ (a_i(1-H_i)+c_i)H_i,\
a_iH_i^3/6,\ a_iU(H_i)+c_iH_i\right\}>0. \tag{1}
```

## 3. Exact verification

The [check](check.py) proves (1) with $`6T_{ij}`$, $`i\ne j`$, read at the third index of one of the vectors

```math
(4,4,4),\quad
\text{permutations of }(6,3,3)\text{ or }(0,6,6).
```

It allows either value of $`\lambda`$. Here are the details for reproduction.

Before imposing $`H_i+s_i\le1`$, restrict $`H_i\le1`$. In units of $`1/30`$ the $`H`$ and $`s`$ polygons in cyclic order have vertices

```math
\begin{aligned}
  &(0,24,24),(0,30,18),(18,30,0),(30,18,0),(30,9,9),\\
  &(12,0,0),(6,6,0),(4,4,4),(6,0,6).
\end{aligned}
```

These follow by intersecting the two planes of fixed sum with the coordinate bounds and order inequalities. Triangulate each from its first vertex. For each product of two triangles use the six simplices obtained by moving through the two vertex lists in order, advancing one list at each step. Indeed sort the two interior cumulative barycentric sums for each triangle together, then use the five lengths between the ordered cuts including the two endpoints. These are weights on the five successive vertex pairs, with the required marginals.

Discard a simplex if one fixed inequality $`H_i+s_i\le1`$ fails strictly at every vertex. For each remaining simplex test the ten polynomials in (1), counting $`B`$ and the nine nonzero choices. The routine `evaluate` homogenizes to degree four with scale $`d_*=\sum_i(H_i+s_i)/2`$ on the input coordinates, returning $`72 d_*^4`$ times the expressions evaluated at the coordinates divided by $`d_*`$. The tuples use a common positive integer scale.

For four possibly repeated vertices $`v_1,\ldots,v_4`$ and each resulting homogeneous polynomial $`P`$ form

```math
\sum_{\varnothing\ne A\subseteq[4]}(-1)^{4-|A|}
P\left(\sum_{i\in A}v_i\right).
```

Expanding leaves exactly the terms using all four slots. This is a symmetric multilinear form with diagonal $`24P`$. At every vertex quadruple apply the same minima and addition as in (1) to these values. If all results are positive for one fixed choice of $`T,\lambda`$, every polynomial obtained by selecting one term from each minimum has positive multilinear evaluations at all vertex quadruples. Substituting any convex combination in all slots proves (1) throughout the simplex. Otherwise bisect a longest edge and repeat. The check finishes with 179 leaves including discarded simplices.
