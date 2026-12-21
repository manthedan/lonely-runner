# A short list or a selection of cost one

[Main results and proof index](README.md)

Let nonzero vectors $`v_i`$ of a lattice $`\Gamma`$ of rank three have positive capacities $`\lambda_i`$ of total three, with finite first absolute moment. Assume every line through zero has mass below one and every plane through zero has mass below two. Assume also no finite nontrivial nonnegative combination vanishes. Merge identical vectors and suppose the sum

```math
R=\sum_i[0,\lambda_i]v_i
```

is hollow, meaning that its interior misses $`\Gamma`$.

**Proposition.** The list is finite, with primitive vectors and no two proportional. Either there are at most five vectors, or some three distinct indices $`i,j,k`$ have

```math
v_i+v_j=2v_k,\qquad
2\lambda_i+\lambda_k>1,\qquad 2\lambda_j+\lambda_k>1.
\tag{1}
```

In the latter case $`v_k`$ has a representation on these columns with positive counts strictly below capacity, summing to one. Indeed choose the two equal outer counts strictly between $`(1-\lambda_k)/2`$ and $`\min(1/2,\lambda_i,\lambda_j)`$ and take the remaining count on $`k`$. The site also has an integer representation on this support.

## 1. Nearest lattice points

Write $`c=\frac12\sum_i\lambda_i v_i`$. By [Gao, Geroldinger, Wang and Zeng, v5, Lemma 4.6 and its proof](https://arxiv.org/pdf/2611.24775v5#page=10), in a positive definite inner product every column is a difference of two lattice points nearest to $`c`$. In particular the list is finite, each column is primitive by strict convexity of squared distance, and the nearest points span affinely. Proportional columns coincide by primitivity and the dependence assumption.

That proof supplies, for every nearest point $`w`$, the representation

```math
w=\sum_i \lambda_i\left(\frac12+
  \frac{\langle w-c,v_i\rangle}{\langle v_i,v_i\rangle}\right)v_i.
```

The parenthesis lies in $`[0,1]`$ by comparison with $`w\pm v_i`$. It is one exactly when $`w-v_i`$ is nearest, and zero exactly when $`w+v_i`$ is nearest. Thus for each nearest $`w`$ and each linear form $`f`$ satisfying

```math
f(v_i)>0\ \Longrightarrow\ w-v_i\text{ is nearest},\qquad
f(v_i)<0\ \Longrightarrow\ w+v_i\text{ is nearest}, \tag{2}
```

we have

```math
f(w)=\sum_i\lambda_i\max(0,f(v_i)). \tag{3}
```

At least one such nonzero $`f`$ exists for each $`w`$. Indeed $`w`$ belongs to the boundary by hollowness, and any supporting form maximized there satisfies (2) by the displayed representation. We can take a facet normal, a signed primitive cross product of two independent columns, since the maximizing face is a translate of the sum on columns in the kernel of $`f`$.

## 2. Coordinates

An obtuse superbase gives lattice coordinates in which the nearest set is an integer translate $`t+S`$ of a subset $`S`$ of $`\{0,1\}^3`$. We include the reduction. Among superbases $`b_0,b_1,b_2,b_3`$ summing to zero with any three a lattice basis, minimize the sum of squared norms. Such a minimum exists by discreteness. If two members $`a,b`$ had positive inner product, replace the superbase $`a,b,d,e`$ by $`-a,b,d+a,e+a`$. This is again a superbase, decreasing the sum by $`2\langle a,b\rangle`$.

Represent any point by four real potentials $`u_i`$ modulo common translation, meaning the vector $`\sum_i u_i b_i`$. Integral potentials represent exactly the lattice. Then

```math
\left\|\sum_i u_i b_i\right\|^2
  =\sum_{i<j}p_{ij}(u_i-u_j)^2,\qquad p_{ij}=-\langle b_i,b_j\rangle\ge0.
```

The graph of positive $`p_{ij}`$ is connected by positive definiteness. For two nearest points, round the average of their integral potentials componentwise down and up. On each edge the resulting two differences have the same sum as before and differ by at most one. Hence the sum of squared distances of the two points from $`c`$ cannot increase. A previous difference of two or more between the two values on any positive edge would give a strict decrease. Thus on any spanning tree of positive edges the edge differences give the desired coordinates. They are integral lattice coordinates since potentials can be recovered modulo a common shift by summing along the tree.

All columns are therefore ternary vectors, with entries in $`\{-1,0,1\}`$. The coordinates of each nearest site have magnitude at most three by the representation in Section 1. As each coordinate varies, $`-3\le t_i\le2`$. A generic linear form is positive on all the columns, by strict separation from zero. By permuting and reversing coordinates we can make its coefficients strictly decreasing and positive, preserving the translated cube description. On ternary vectors the resulting signs agree with either $`(4,2,1)`$ or $`(6,5,4)`$, according as the largest coefficient exceeds the sum of the other two or falls below it.

## 3. Finite check

We use [an integer enumeration](check_shell.py) for lists of six or more vectors. The following is the complete procedure.

1. For each affinely spanning subset $`S`$ of the binary cube enumerate subsets of at least six unoriented chord directions. Discard sets with at most one direction outside a plane spanned by a pair, since the off-plane mass must exceed one.
2. At each $`z\in S`$ collect all signed primitive normals from pairs that are maximized on $`S`$ at $`z`$ and satisfy (2) for $`w=t+z`$ with nearest set $`t+S`$. This test is independent of orientation and translation. Require a nonempty collection at every site. These are the direction sets counted in the table.
3. For each of the two orientations and each of the $`6^3`$ possible translations test the following necessary conditions on every collected normal. Put $`a_i=\max(0,f(v_i))`$ and $`u=f(t+z)`$. By (3), $`u=\sum_i a_i\lambda_i`$, which lies between the sums of the three smallest and three largest $`a_i`$ since $`0<\lambda_i<1`$ and the total is three. Both inequalities are strict when these sums differ, since then a small transfer of mass can move the weighted sum either way.
4. Every surviving configuration has six columns. The checker finds a midpoint as in (1). To certify each inequality $`2\lambda_i+\lambda_k>1`$ it finds a collected equation with $`a_i\ge2`$, $`a_k\ge1`$, $`\sum a_j>3`$ and $`u-\sum a_j+3\ge1`$. Indeed subtract $`2\lambda_i+\lambda_k`$ from the equation and bound the nonempty remainder strictly by the sum of its coefficients. The equation for $`j`$ may be different.

| Nearest points | Spanning sets | Direction sets | Surviving chamber and translation tests, all with (1) |
| ---: | ---: | ---: | ---: |
| 4 | 58 | 58 | 0 |
| 5 | 56 | 96 | 36 |
| 6 | 28 | 556 | 8 |
| 7 | 8 | 32 | 0 |
| 8 | 1 | 206 | 0 |

This proves the proposition. The last column counts configurations passing necessary tests without asserting their realizability.
