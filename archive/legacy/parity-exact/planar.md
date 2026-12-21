# Missing lattice points in a planar sum of mass two

[Main results and proof index](README.md)

Let $`\Lambda`$ be a rank-two lattice in a real plane. Give nonzero columns $`v_i\in\Lambda`$ positive masses $`\lambda_i`$ of total two, with mass strictly below one on every line through zero. Allow repetitions and arbitrary signs. The columns may be finite or countable, with $`\sum_i\lambda_i\|v_i\|<\infty`$. For a translation $`u`$ put

```math
Z=u+\sum_i[0,\lambda_i]v_i,\qquad
c=u+\tfrac12\sum_i\lambda_i v_i.
```

The weight of a direction is the total mass on its line, counting both signs.

**Lemma.** If $`\operatorname{int}Z\cap\Lambda=\varnothing`$, all columns are primitive. In some lattice basis $`e_1,e_2`$ every column is, up to sign, one of

```math
e_1,\qquad e_2,\qquad e_1+e_2,\qquad e_1-e_2.
```

If all four directions occur, the two diagonals have equal weights and

```math
c\equiv (e_1+e_2)/2\pmod{\Lambda}.
```

**Proof.** The mass assumptions force the columns to span the plane. Apply the construction in [Gao, Geroldinger, Wang and Zeng, v5, Lemma 4.6](https://arxiv.org/pdf/2611.24775v5#page=10) to the untranslated sum with missing target $`-u`$ modulo $`\Lambda`$. It gives a positive definite metric $`Q`$ such that every column is a difference of two lattice points nearest to $`c`$ in this metric and

```math
Q^{-1}=\sum_i\frac{\lambda_i v_i v_i^{\mathsf T}}{v_i^{\mathsf T}Qv_i}.
```

The identity holds in any linear coordinates by change of basis.

Let $`S`$ be the set of these nearest lattice points. It spans the plane affinely since its differences include the columns. Strict convexity of the squared distance makes every proper convex combination of distinct nearest points strictly nearer. Thus every chord between them is primitive, and no two points are congruent modulo $`2\Lambda`$, since otherwise their midpoint would be a lattice point. Hence $`3\le |S|\le4`$.

Any three points of $`S`$ form a triangle whose two edges from one vertex are a lattice basis. Indeed, translate that vertex to zero and call the other two vertices $`a,b`$. They are independent by strict convexity. If they generated a proper sublattice, reducing the coordinates of a point outside it modulo integers would give a nonzero lattice point $`w=sa+tb`$ with $`0\le s,t<1`$. For $`s+t\le1`$ use $`w`$, and for $`s+t>1`$ use $`a+b-w`$. Either gives a lattice point in the triangle other than a vertex, which is impossible.

With three points, their chord directions already have the asserted form. With four, the points are the vertices of a convex quadrilateral. Translate one vertex to zero, moving $`c`$ by the same lattice vector, and take the two adjacent vertices as the basis $`e_1,e_2`$. The opposite vertex has two positive coordinates by convexity. Each coordinate equals one by applying the triangle result to zero, the opposite vertex and one adjacent vertex. Thus the four points are

```math
0,\quad e_1,\quad e_2,\quad e_1+e_2.
```

Their differences give the claimed list.

Four distinct column directions require this quadrilateral. Equidistance from $`c`$ to zero and the two adjacent vertices gives $`2\langle c,e_j\rangle_Q=\|e_j\|_Q^2`$ for $`j=1,2`$. The equality for $`e_1+e_2`$ then gives $`\langle e_1,e_2\rangle_Q=0`$. Thus $`c=(e_1+e_2)/2`$ in the translated coordinates. In this basis $`Q^{-1}`$ is diagonal. The two diagonal directions have the same squared length $`Q_{11}+Q_{22}`$, so the off-diagonal entry in the metric identity is the difference of their weights divided by this common value. It vanishes, proving equality of the weights. $`\square`$
