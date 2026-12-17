# A finite reduction at total four

[Main results and proof index](README.md)

**Proposition.** Let $`n\ge8`$ distinct nonzero vectors $`v_i`$ generate a rank-three lattice $`\Gamma`$. Suppose a linear functional is strictly positive on all of them. Give them capacities $`0<\lambda_i<1`$ summing to four and fix a nonzero character $`\chi:\Gamma\to\mathbb Z/2`$. Write

```math
B=\sum_i[0,\lambda_i)v_i,\qquad
Z=\sum_i[0,\lambda_i]v_i.
```

Assume there is no supported even site. That is, there are no real $`0\le t_i<\lambda_i`$, some positive, and integers $`n_i`$ such that

```math
\sum_i t_i v_i=\sum_i n_i v_i\in\ker\chi,
  \qquad n_i=0\text{ whenever }t_i=0.
```

Then a fixed finite set $`W\subset\Gamma\setminus\{0\}`$, a real translation vector $`u`$, real numbers $`d_i`$ and nonnegative $`e_w`$ exist with

```math
\sum_i d_i+\sum_{w\in W}e_w>0
```

such that for every sufficiently small $`s>0`$ the zonotope

```math
su+\sum_i[0,\lambda_i+s d_i]v_i+\sum_{w\in W}[0,s e_w]w
```

has no even lattice point in its interior.

Thus a proof excluding such nearby translated perturbations yields a supported even selection. The only computational input below is [the integer verifier](check_compress.py).

## 1. A norm from boundary contacts

Suppose the asserted perturbation is impossible. All even lattice points of $`Z`$ lie on its boundary. Indeed an interior point of $`Z`$ has a representation with all coefficients in $`(0,\lambda_i)`$, by extending the segment from the center slightly past that point and mixing with the central representation. Since the columns generate $`\Gamma`$, an even interior point would give the forbidden selection.

For every even lattice point $`x`$ of $`Z`$ choose one nonzero integral supporting covector $`f_x`$ attaining its maximum at $`x`$. At zero take a covector strictly negative on every column, possible by rational approximation and scaling. At other points use a primitive outward facet normal, preferring one with positive maximum whenever available. Such normals are the two signs of primitive cross products of pairs of independent columns in lattice coordinates, since the directions of the maximizing face are spanned by the columns annihilated by the normal.

There are nonnegative weights $`\alpha_x`$ satisfying

```math
\sum_x\alpha_x f_x=0,\qquad
N(v)=\sum_x\alpha_x|f_x(v)|,\qquad
N(v_i)=1,\qquad N(w)\ge1\quad(0\ne w\in\Gamma). \tag{1}
```

Here is a separation proof. First impose the inequalities only on any finite set $`W`$ of new vectors. Describe the zonotope by its center and symmetric segments. Change the center by $`s b`$, change the old capacities by $`s d_i`$, and give new columns capacities $`s e_w`$ with $`e_w\ge0`$. This gives the stated form by taking $`u=b-(\sum_i d_i v_i+\sum_w e_w w)/2`$. The inequalities

```math
2f_x(b)+\sum_i d_i|f_x(v_i)|+\sum_{w\in W}e_w|f_x(w)|\le0
```

ensure every contact stays outside the interior for small $`s>0`$, since each left side is twice the rate of change of the support function at $`f_x`$. All even lattice points outside $`Z`$ remain outside for sufficiently small $`s`$, by compactness and discreteness. The assumption against the perturbation therefore implies

```math
\sum_i d_i+\sum_{w\in W}e_w\le0.
```

By Farkas' lemma this last linear form is a nonnegative combination of the contact rows and the rows $`-e_w\le0`$. Comparison of coefficients gives (1) for $`W`$. Each $`\alpha_x`$ is bounded by one since some $`|f_x(v_i)|\ge1`$. Compactness gives simultaneous weights for all finite $`W`$. The nonzero-weight covectors span the dual space since their common kernel is rational and contains no nonzero lattice vector. Thus $`N`$ is a norm.

All columns are shortest lattice vectors, hence primitive, and no two are equal up to sign. If distinct shortest directions $`u,v`$ have the same class modulo $`2\Gamma`$, then both $`(u+v)/2`$ and $`(u-v)/2`$ are nonzero lattice vectors of norm one. Equality in both triangle inequalities gives

```math
f_x(u)f_x(v)=0\qquad\text{whenever }\alpha_x>0. \tag{2}
```

There are only seven nonzero classes modulo two and $`n\ge8`$. Thus (2) excludes the strictly negative covector at zero. All remaining active covectors are signed facet normals. The same midpoint test applies repeatedly to the new shortest directions. There are at most thirteen shortest directions up to sign, because two distinct such directions congruent up to sign modulo $`3\Gamma`$ would yield a nonzero lattice vector of norm at most $`2/3`$.

## 2. Bounding all determinants

For an independent triple $`T`$ of columns let $`d=|\det T|`$. In coordinates in $`T`$, the lattice modulo $`\mathbb Z^3`$ has $`d`$ elements. Write $`\|t\|`$ for the distance to the nearest integer. Every nonzero residue $`q`$ satisfies

```math
\sum_{j=1}^3\|q_j\|\ge1. \tag{3}
```

Indeed its centered lift is a nonzero lattice vector, and the triangle inequality gives the upper bound on its norm by the left side. Each coordinate is uniformly distributed on a cyclic subgroup of the circle. The mean distance is $`1/4`$ for even order and $`(1-1/k^2)/4`$ for odd order $`k`$, by summation. Thus $`d-1\le3d/4`$ and $`d\le4`$.

Take a triple of maximal determinant $`d`$. Up to permuting and negating its vectors, the possible residue groups are as follows. For $`d=2`$ the generator has two or three halves. For $`d=3`$ it has three thirds. For $`d=4`$ all coordinate orders must be even by equality in the mean bound. A cyclic generator then has two quarters and one half, since its double needs at least two halves and three quarters violate (3). A noncyclic group is the even-weight binary plane scaled by $`1/2`$, since it contains no singleton half. The trivial group corresponds to $`d=1`$.

The following table gives a representative triple for each group, using $`e_1,e_2,e_3`$ for the standard basis. The last column lists numerator vectors $`q`$ whose residues $`q/d`$ generate the group. In each row $`Tq`$ is divisible by $`d`$ and the indicated group has order $`d=\det T`$, proving the correspondence.

| Seed | $`d`$ | Columns of $`T`$ | Numerators |
| --- | ---: | --- | --- |
| 1 | 1 | $`e_1,e_2,e_3`$ | $`0`$ |
| 2 | 2 | $`e_1,(1,2,0),e_3`$ | $`(1,1,0)`$ |
| 3 | 2 | $`e_1,e_2,(1,1,2)`$ | $`(1,1,1)`$ |
| 4 | 3 | $`e_1,e_2,(-1,-1,3)`$ | $`(1,1,1)`$ |
| 5 | 4 | $`e_1,(-1,4,-2),e_3`$ | $`(1,1,2)`$ |
| 6 | 4 | $`e_1,(1,2,0),(1,0,2)`$ | $`(2,2,0),(2,0,2)`$ |

Equality of the residue groups identifies the two lattices in triple coordinates, so the change of lattice basis is unimodular. With the corresponding seed matrix $`T`$, every other direction takes the form

```math
Tq/d,\qquad q\in\mathbb Z^3,\quad |q_j|\le d,\quad \sum_j|q_j|\ge d.
```

The coordinate bounds follow from maximality by Cramer's rule and the final inequality from the norm. Keep one sign per direction until the orientation test.

## 3. Exact finite reduction

The standard-library script [check_compress.py](check_compress.py) uses only integer arithmetic. Run it with

~~~sh
python3 -IB check_compress.py
~~~

Its five counts per seed are given below.

| Seed | Systems | Midpoints and generation | Unsigned norm | Pointed orientations | Balanced |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 39 | 39 | 39 | 800 | 32 |
| 3 | 34 | 34 | 34 | 696 | 48 |
| 4 | 95 | 84 | 3 | 63 | 0 |
| 5 | 766 | 24 | 0 | 0 | 0 |
| 6 | 2783 | 7 | 7 | 144 | 0 |

Here are details of the checks.

1. Enumerate all primitive candidate vectors of Section 2. Extend the seed in increasing candidate order, recording every system of size at least eight and rejecting any triple violating the determinant bound $`d`$ or (3). For an independent triple $`A`$ of absolute determinant $`k`$ the test tries every $`q\in\{0,\ldots,k-1\}^3`$ with $`0<\sum_j\min(q_j,k-q_j)<k`$. It rejects the triple if $`Aq`$ is divisible by $`k`$. This is exhaustive since the residue group has order $`k`$.
2. Starting from all projective facet normals, close the shortest directions under the two midpoint operations and discard normals violating (2). Reject if there are more than thirteen shortest directions, the remaining normals fail to span, or the columns do not generate the lattice. The last test uses the gcd of the maximal minors.
3. For all recorded shortest vectors $`v`$ impose $`\sum_f\beta_f|f(v)|=1`$ with $`\beta_f\ge0`$, one variable per unsigned remaining normal. Retain the union of the supports of the vertices of this polytope, requiring it to span the dual space. In all systems reaching this point the verifier also checks that the columns on **every** spanned plane generate the saturated plane lattice, by taking the gcd of all two-row minors there.
4. Try all signs of the original columns up to simultaneous reversal. Pointedness is equivalent to each column having positive evaluation at some facet normal nonnegative on all columns. Indeed the extreme rays of the dual cone are such normals and their sum is strictly positive in the pointed case.
5. By the saturation check, all nonzero lattice sites of $`B`$ are supported. To see this, take the minimal face of the column cone containing the site. Every box representation uses only its columns. There is also a representation positive on all of them, obtained by subtracting a small positive multiple of their sum from the site while remaining in the face. Mix a sufficiently small amount of this representation into a box representation to retain upper slack. The face columns generate its entire lattice by primitivity on rays, the check on facets, and generation in the full cone. Thus every nonzero even contact admits a normal with positive maximum. Otherwise all its incident facet inequalities have right side zero, so a slight scaling up remains in $`Z`$, putting the contact in $`B`$ by scaling back. The chosen normal therefore has positive integral maximum

```math
f(x)=\sum_i \lambda_i\max(0,f(v_i)).
```

Since each $`\lambda_i<1`$, retain only signs with $`\sum_i\max(0,f(v_i))\ge2`$. Repeat the vertex calculation on these signed rows with the additional balance equation $`\sum_f\beta_f f=0`$. Again the union of feasible supports must span.

For the generation checks, the gcd of maximal minors gives the index in the saturated lattice. Indeed in a basis extending a basis of that lattice, all nonzero maximal minors use its rows. They are multiples of the index, and by multilinearity the determinant of a basis of the generated subgroup is an integer combination of the minors. Unimodular row operations preserve their gcd.

For the vertex calculations, after row reduction choose all bases of the column space of the equation matrix, solve on each basis with the other variables zero and check nonnegativity. This suffices because every variable occurs with a positive coefficient in a norm equation. A dependence on the support of a solution must have both signs. Moving along it in either direction until a variable vanishes expresses the solution as a convex combination of two solutions with smaller support. Repeating gives solutions with independent support, each extendible to a column basis. Consequently a variable positive somewhere is positive at some listed vertex.

All eighty remaining orientations are equivalent to the single ordered list below, allowing reordering. The verifier compares sorted coordinate lists in unimodular column bases, minimizing over the ordered bases. Equality of two such lists explicitly identifies an integral change of basis.

```math
\begin{pmatrix}
0&0&0&0&-1& 1& 1&1\\
0&1&1&1& 1&-1& 0&0\\
1&-2&-1&0&0&1&-1&0
\end{pmatrix}. \tag{4}
```

For (4) every vertex of the signed balanced system has exactly the same support

```math
(0,-2,-1),\quad(-1,0,1),\quad(-1,0,-1),\quad(2,2,1).
```

Hence each of these normals must occur at an even contact.

## 4. The last orientation

Write $`a,b,c,d,e,f,g,h`$ for the capacities in (4). At a maximizing point set the positive columns to their full capacities and the negative ones to zero, calling the free coefficients $`t_i\in[0,\lambda_i]`$.

The first normal has maximal value $`f+g`$, an integer in $`(0,2)`$, so $`f+g=1`$. Its even contact has coordinates

```math
(1+t_8,-f+t_2,f-g-2t_2).
```

Integrality forces $`t_8=0`$ and $`t_2=f`$, giving $`(1,0,-1)`$. The second normal similarly gives $`a+e=1`$ and the even contact

```math
(-e+t_6,e+t_4-t_6,a+t_6)=(0,0,1).
```

Here the first two coordinates force $`t_6=e`$ and $`t_4=0`$. Thus $`\chi`$ kills the first and third basis directions. Since $`\chi`$ is nonzero, it is the second coordinate modulo two.

At a contact for the last normal the first coordinate is $`1+h-t_5`$, forcing $`t_5=h`$. Since $`b+c+d+h=2`$, the second coordinate is

```math
c+d-f+t_2+h=2-b-f+t_2.
```

This is strictly between zero and two, contradicting the required even parity. This proves the proposition.
