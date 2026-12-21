# Projective identifications

[Result](README.md) · [Coordinates](coordinates.md) · [Product law](product.md)

## 1. An index that can be omitted

Work with integral representatives as in (3). For two indices $`i,j`$ of equal rank $`r`$ call a measurable projective real matrix $`B\in PGL_r(\mathbb R)`$ a **link** on an invariant event if it is invariant there and

```math
g_{j,\infty} B g_{i,\infty}^{-1}
\in PGL_r(\mathbb Q). \tag{7}
```

The condition is independent of the chosen integral representatives. It is measurable by countability of the rational projective matrices. Choose a primitive integral representative $`T`$ of (7), fixing the sign by the first nonzero entry. Under (1) this gives

```math
T'\sim C_j T C_i^{-1}, \tag{8}
```

where $`\sim`$ means equality up to a nonzero rational scalar.

Write $`n=|\det T|`$. The individual coordinates $`v_\ell(n)`$ are admissible. Indeed outside $`J_\ell\cup\{\ell\}`$ the two basis changes in (8) are integral invertible at $`\ell`$. Multiplication on either side by such a matrix preserves the minimum of the entry valuations, which is zero for a primitive integral matrix. The scalar in (8) is therefore a unit there, and the valuation is unchanged.

Include these coordinates and $`B`$ among the observations. They determine $`n`$ and $`\|B^{-1}\|`$, using any representative of $`B`$ of absolute determinant one and Euclidean operator norm. For each nonzero integral row $`v`$ the row $`v\operatorname{adj}(T)`$ is nonzero integral and

```math
\|v\operatorname{adj}(T) g_{j,\infty}\|
  \le n^{1-1/r}\|B^{-1}\|\,\|v g_{i,\infty}\|. \tag{9}
```

Indeed $`T=\pm n^{1/r}g_{j,\infty} B g_{i,\infty}^{-1}`$ in these representatives. Thus we can omit $`j`$ under the control of $`i`$ as in (2).

## 2. Dual identifications

In rank $`r\ge3`$ there cannot exist an invariant $`B\in PGL_r(\mathbb R)`$ on a positive invariant event with

```math
g_{j,\infty} B g_{i,\infty}^{\mathsf T}
\in PGL_r(\mathbb Q). \tag{10}
```

If it existed, the analogous primitive matrix would satisfy

```math
T'\sim C_j T C_i^{\mathsf T}.
```

In particular

```math
v_p(\det T')-v_p(\det T)
\equiv v_p(\det C_j)+v_p(\det C_i)\pmod r. \tag{11}
```

Sample on this event with $`1\le h\le2`$. Take the independent prime $`p`$ as in (5), restricting to $`P`$, then an independent uniform prime $`q`$ of $`P`$ in $`(p,2p]`$, ignoring any bounded initial range. Use (1) with $`d=q/p`$. At the first step $`D_{1/p}`$, (5) holds with probability tending to one. At the second step $`D_q`$, with probability tending to one both basis changes are integral invertible at $`p`$. Indeed $`q`$ need only avoid $`J_p`$ of bounded cardinality, and the number of choices tends to infinity. Thus the right side of (11) is two modulo $`r`$ with probability tending to one.

Both valuations on the left vanish with probability tending to one. In the source, the determinant is a nonzero integer and the test prime escapes every finite range. For each fixed pair of primes the target measure is bounded by the same normalized restriction extended to $`1\le h\le4`$ by invariance of the event and the full measure. Thus the same conclusion holds there after averaging the primes, by dominated convergence. The contradiction proves the claim.

## 3. Graphs of Lie algebras

Consider now an invariant subspace of the product of real matrix algebras which, in integral representatives, has the form

```math
\left(\prod_i\operatorname{Ad}(g_{i,\infty}^{-1})\right)
\mathfrak h_{\mathbb R} \tag{12}
```

for a possibly varying rational Lie subalgebra $`\mathfrak h\subseteq\bigoplus_i\mathfrak{sl}_{r_i}`$. Here $`\operatorname{Ad}(g)Z=g Z g^{-1}`$. Suppose on a positive invariant event some two projections jointly form the graph of a Lie algebra isomorphism between full special linear Lie algebras. The ranks agree by dimension.

We recall the elementary automorphism calculation over $`\mathbb Q`$. Every automorphism of $`\mathfrak{sl}_r`$ is conjugation by a rational matrix, possibly composed with $`Z\mapsto-Z^{\mathsf T}`$. Indeed the images of traceless diagonals are commuting matrices diagonalizable over $`\mathbb Q`$. Their adjoint operators are diagonalizable there, so the nilpotent Jordan part commutes with the full algebra and vanishes, and all eigenvalue differences are rational, hence so are the eigenvalues by the zero trace. After a rational conjugation the diagonal subalgebra is preserved.

The roots $`e_i-e_j`$ are now permuted. For $`r\ge3`$ the images of $`e_1-e_j`$, $`j>1`$, have pairwise differences that are roots, so they share the first index or all share the second. In fact two distinct roots with this property share the first or second index, and a third must share the same one with both. By a permutation and possibly the negative transpose, fix these roots individually and therefore fix every root. In rank two the two roots can already be fixed by a permutation. The resulting automorphism fixes traceless diagonals pointwise and multiplies the elementary off-diagonal matrices by scalars $`c_{ij}`$. Brackets give $`c_{ij}c_{ji}=1`$ and $`c_{ij}c_{jk}=c_{ik}`$ for distinct indices, so these scalars arise from diagonal conjugation. In rank two negative transpose itself is conjugation by the matrix with rows $`(0,1),(-1,0)`$.

Apply this calculation to the rational graph in $`\mathfrak h`$. That graph is rational since projection and the solving of the graph equations preserve rationality. In the real coordinates of (12) the resulting isomorphism has one of the forms

```math
Z\longmapsto B Z B^{-1},\qquad
Z\longmapsto -B Z^{\mathsf T} B^{-1}.
```

For either form the projective $`B`$ is unique when it exists, since only scalars commute with the entire algebra. It is recovered measurably by solving linear intertwining equations, and therefore is invariant. In rank above two the forms are disjoint since a conjugation implementing negative transpose would normalize the diagonal matrices and act on them by a permutation, which cannot give negation.

In the first case the rational conjugating matrix is projectively $`g_{j,\infty} B g_{i,\infty}^{-1}`$, giving (7). In the second it is $`g_{j,\infty} B g_{i,\infty}^{\mathsf T}`$, excluded in rank above two by §2. Thus on a positive invariant part there is a link.
