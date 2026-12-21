# Reducing the dimension of a box of sums

[Main results and proof index](README.md)

Continue with the final tuple from [the arc test](arcs.md). The dimension $`j`$ is bounded once $`\beta`$ is fixed. The constants in lattice estimates below may depend on $`j`$.

## 1. Counting the sums

Use the linear map $`L(m)=b\cdot m`$ on $`\mathbb R^j`$, where $`b=(b_1,\ldots,b_j)`$ is the nonzero tuple of integer differences. In the rank $`j-1`$ lattice

```math
\Lambda=\ker L\cap\mathbb Z^j
```

write $`\lambda_1,\ldots,\lambda_{j-1}`$ for the successive minima of the Euclidean unit ball, and set $`\lambda_j=\infty`$. We have

```math
|B_T|\asymp_j\prod_{h=1}^j\min(T,\lambda_h)
  \qquad(T\ge1). \tag{17}
```

Here are details of the lattice estimates we use. In a lattice of rank $`m\le j`$ and covolume $`\Delta`$ take independent vectors of lengths the successive minima $`\sigma_h`$. We have

```math
\Delta\le\prod_{h=1}^m\sigma_h\ll_j\Delta
```

by Hadamard's bound and Minkowski's second theorem. These vectors generate a sublattice of index $`I\ll_j1`$. For any lattice element of length at most $`T`$, its coordinates on the chosen vectors multiplied by $`I`$ are integers of absolute values at most

```math
T\frac{\prod_{l\ne h}\sigma_l}{\Delta}\ll_j T/\sigma_h
```

by Cramer's rule, as in [projection and integral coordinates](../local-coordinates/lifting.md#4-projection-and-integral-coordinates). Thus the point count in the Euclidean ball is $`\ll_j\prod_h\max(1,T/\sigma_h)`$. There is a matching lower bound by taking integer combinations with coefficients at most $`T/(j\sigma_h)`$ in absolute value. These formulas include rank zero by empty products.

Apply these counts to $`\Lambda`$, also for sup norm balls by norm comparison. Two representatives of one sum in the integer $`T`$ box differ by a lattice point in the $`2T`$ box, giving the lower bound of (17). For the upper bound choose one representative of each sum. Adding every lattice point in the $`T`$ box gives disjoint translates inside the $`2T`$ box. This proves (17).

## 2. The quotient

Let $`r`$ count the $`\lambda_h>X^{3/4}`$, including $`\lambda_j`$. The ratio of (17) at $`Q`$ and at $`2q`$ is at least a constant times $`X^{r/4}`$ because $`Q>X^{3/4}`$ eventually. By (14) and (16),

```math
\frac r4\le 13i+11+(j+1)\kappa/i+o(1),\qquad
1\le r\le 200(i+\kappa/(\beta i)). \tag{18}
```

In the last estimate use $`j<R=\lceil 10/\beta\rceil`$.

Let $`W`$ be the real span of all vectors in $`\Lambda`$ of length at most $`X^{3/4}`$. This has dimension $`j-r`$, and $`W\cap\mathbb Z^j`$ has the first $`j-r`$ successive minima above. In $`W^\perp`$ consider the orthogonal projection $`\Gamma`$ of $`\mathbb Z^j`$. This is a lattice and

```math
(\det\Gamma)^{-1}=\operatorname{covol}(W\cap\mathbb Z^j)
\asymp_j\prod_{h\le j-r}\lambda_h.
```

Indeed $`W\cap\mathbb Z^j`$ is primitive, so a basis extends to a basis of $`\mathbb Z^j`$. The projections of the complementary vectors form a basis of $`\Gamma`$, and multiplying their volume by that of the original basis in $`W`$ gives one.

The successive minima of $`\Gamma`$ are at most one by the projections of the standard basis. Project the integer $`2q`$ box to $`\Gamma`$, obtaining vectors of length $`O_j(q)`$. Use the integral coordinates of §1, so the coordinate vectors for the whole projection lie in a symmetric box with product of numbers of integer choices at most

```math
O_j\left(q^r/\det\Gamma\right)
  \ll_j q^r\prod_{h\le j-r}\lambda_h\ll_j |B_Q|. \tag{19}
```

The last bound uses (17). The original scalar map factors through the projection since $`W\subset\ker L`$. Its generators on these coordinates are rational, as each is the value of $`L`$ on an integer lift of a projected lattice vector divided by the integer index of §1.

Thus $`B_{2q}`$ is contained in a symmetric rational generalized arithmetic progression of rank $`r`$ and volume bounded by (19), where volume means the product of the numbers of digit choices. No injectivity of its presentation is needed. By (15) and the fixed $`e`$ there, at least $`N X^{-3i-1}`$ elements of $`U`$ belong to a translate of such a progression, scaling the generators by $`1/e`$. Its volume is at most

```math
N^{1+40\beta i+20\kappa/i} \tag{20}
```

for large $`N`$, absorbing the constants using the slack in (14).
