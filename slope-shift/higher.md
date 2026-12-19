# The incidence estimate for moving anchors

[Main results and proof index](README.md)

## 1. Critical input

Use the notation of [the reduction](reduction.md#1-a-counting-statement) with $`d\ge2`$. We finish the contradiction under its remaining assumptions

```math
H=X^{1+o(1)},\qquad Q_i,c_i=X^{1+o(1)}
  \quad(1\le i\le3).
```

At fixed $`v`$, denominators, $`g,r`$ and $`j`$, assume we count at most $`X^{o(1)}`$ tuples. We need no further conditions on which individual vectors are off the first axis.

Suppose there are at least $`NX^{5-o(1)}`$ tuples. By pigeonholing, fix the three denominators and $`g,r`$ with at least $`NX^{2-o(1)}`$ tuples. At each individual $`v`$ there are at most $`X^{2+o(1)}`$ tuples by the estimates at [the critical moduli](reduction.md#3-reduction-to-three-nearly-full-moduli). Set $`\gamma_v=(v,b_0)`$ and $`C_v=v/\gamma_v`$ as before. We may take a sublist $`\mathcal V`$ of size $`\ge NX^{-o(1)}`$ with $`\ge X^{2-o(1)}`$ tuples apiece and common $`\gamma=\gamma_v`$, since $`\gamma_v=X^{o(1)}`$ by $`U_v=X^{1+o(1)}`$. In particular $`(C_v,Q_i)=X^{o(1)}`$ for **every** label in the sublist. The order of these choices ensures this at the reference label as well as at the moving label.

Write $`g_*=b_0/\gamma`$ and use the vector

```math
y_v=\nu_v/g_*\in\Lambda_v^*.
```

It is primitive since on $`Bj_0\in\Lambda_v`$ its pairing is $`b'j_0/C_v`$, ranging over all the integers. At any label, tuples where a vector $`\xi_i`$ is parallel to $`y_v`$ can be discarded. Indeed as in [the congruence bounds](reduction.md#2-standard-congruences) a fixed line for a single vector leaves at most $`X^{1+o(1)}`$ choices of $`j`$. Use the assumed subpower multiplicity per $`j`$.

We record a lattice estimate used below. Suppose a subgroup of $`\mathbb Z^d`$ has at most $`Q^l X^{o(1)}`$ residues modulo $`Q`$. If its vectors in a box of radius $`R`$ span dimension $`s\ge1`$, their number is

```math
\ll_d X^{o(1)} R^s Q^{-(s-l)_+}. \tag{1}
```

Indeed project onto $`s`$ coordinates injectively on the span. The projected lattice of the vectors in this span has index at least $`Q^{s-l}X^{-o(1)}`$ in $`\mathbb Z^s`$, and also at least one. Triangulate the hull of the projected points, using all of them as vertices. Each simplex has volume at least the index divided by $`s!`$, and at least a fixed multiple of the point count in simplices are needed. This proves (1).

## 2. Changing the reference label

Put $`K=M g_*/\|a\|`$. Thus $`K\gg1`$, $`|y_v|\asymp1/K`$ and $`K\le X^{1+o(1)}`$ by the product bound on reciprocal minima. There exist $`v\in\mathcal V`$ and a set $`\mathcal U`$ of integer vectors $`u`$ with

```math
v'=v+\gamma b'u\in\mathcal V,\qquad
|Bu|\ll K,\qquad |\mathcal U|\ge N K^d X^{-1-o(1)}. \tag{2}
```

Indeed there are $`\asymp NK^d`$ vectors with $`|Bu|\le K`$, by tiling with cells of diameter $`O_d(\|B\|)`$. The sums of labels and shifts by $`\gamma b'u`$ all lie in an interval of length $`O(M)`$, since $`\gamma b'u=aBu/g_*`$. Count equal sums by Cauchy–Schwarz. On taking differences of the vectors, each difference costs at most $`O(NK^d)`$ preimages. Averaging over the first label gives (2). Distinct $`u`$ are counted as different points even when they give the same $`v'`$.

Fix this reference label $`v`$ and abbreviate $`y=y_v`$. The matrix $`A_u=I+Bu\, y^\top`$ takes $`\Lambda_v`$ onto $`\Lambda_{v'}`$. Indeed it sends the index $`j_0`$ with $`b'j_0=k C_v`$ to $`j_0+k u`$, with $`b'(j_0+k u)=k C_{v'}`$. The inverse on indices subtracts $`k u`$. The norm and inverse norm are bounded by (2) and $`v'/v\asymp1`$. Pull each dual vector $`\xi_i'`$ back to $`\xi_i=A_u^\top \xi_i'\in\Lambda_v^*`$, of length $`\le X^{o(1)}`$. We have $`A_u^\top\nu_{v'}=\nu_v`$. Thus the equation at $`v'`$ becomes

```math
g\sum_i(m/c_i)a_i\xi_i
  =B^{-\top}j+\big(j\cdot u+r m g_*\big)y. \tag{3}
```

All three $`\xi_i`$ have nonzero image modulo the real line of $`y`$. We still have $`0<|j|\le X^{1+o(1)}`$. There are at least $`X^{2-o(1)}`$ tuples per $`u`$.

Here and below congruences in $`\Lambda_v^*`$ use its integer coordinates, with $`P`$ denoting the matrix of $`B^{-\top}`$ in that basis. This matrix has subpower kernel size modulo each divisor of $`Q_i`$, since its determinant has absolute value $`C_v`$.

## 3. Projected directions

Project orthogonally along $`y`$ and denote projections by bars. The projected lattice $`\Gamma=\overline{\Lambda_v^*}`$ has rank $`d-1`$ with reciprocal covolume

```math
V=|y|U_v\asymp U_v/K,
```

since $`y`$ is primitive. Its successive minima are bounded above by a constant, by projecting a basis of $`\Lambda_v^*`$ of bounded length. As before use a basis comparable to its minima, with coordinate ranges $`X^{o(1)}S_l`$ where $`S_1\ge\cdots\ge S_{d-1}\gg1`$ have product comparable to $`V`$.

For a nonzero projection write its direction as a primitive $`w\in\Gamma`$, up to sign. Group the parameters $`\max(1,1/|w|)`$ of the first two projections dyadically at sizes $`L_1,L_2`$, reordering the two slots so $`L_1\le L_2`$. The number of directions in the second group is at most

```math
X^{o(1)}(1+V/L_2^2). \tag{4}
```

In fact $`|w|\le X^{o(1)}/L_2`$. If it lies on the first axis there is just one primitive direction. Otherwise $`S_2\ge L_2 X^{-o(1)}`$ and we may shrink the first two coordinate ranges by $`L_2`$ in counting the possible $`w`$. In rank one only the first case occurs. Also $`L_i\le V X^{o(1)}`$.

At fixed $`j`$ the number of choices of $`a_i,\bar\xi_i`$ for $`i=1,2`$ is at most $`X^{o(1)} L_i`$ each. Indeed project (3), so the shift vanishes, then divide by $`g`$ requiring integrality and reduce modulo $`Q_i`$. This prescribes $`a_i\bar\xi_i\bmod Q_i`$. If the feasible vectors in the group have rank at least two, [the single-slot bound (6)](../slope-cubic/aliases.md#3-estimates-for-a-single-slot) gives a subpower bound since $`V\le X^{1+o(1)}`$ and $`Q_i=X^{1+o(1)}`$. That proof needs just the product residue, the numerator unit condition and the coordinate box. In rank one write $`\bar\xi_i=l w`$ with $`0<|l|\le L_i X^{o(1)}`$. The product $`a_i l`$ is prescribed modulo $`Q_i`$, with at most $`X^{o(1)}L_i`$ choices, each with subpower many factorizations. The third projected product is fixed by the other two and is nonzero, so its factorizations cost $`X^{o(1)}`$.

Each projected vector has at most $`K X^{o(1)}`$ lifts in the length range, differing by integral multiples of $`y`$. Every choice of all the vectors and scalars specifies $`j\cdot u`$ by (3). Thus at a fixed $`j`$ we have at most

```math
X^{o(1)}L_1 L_2 K^3 \tag{5}
```

possible values of $`j\cdot u`$.

## 4. The primitive part of the normal

Write $`j=t j_0`$, $`t>0`$, with $`j_0`$ primitive, $`|j_0|`$ dyadically at $`J`$. At a given projected direction in the second slot, the possible $`j`$ number at most

```math
X^{1+o(1)}J. \tag{6}
```

Indeed $`Pj`$ modulo $`Q_2`$ lies in the reduction of the rank-two subgroup generated by $`y`$ and a lift of the projected primitive direction, by (3). This subgroup is saturated since $`y`$ and the projected direction are primitive. Set $`D=(Q_2,t)`$, which has subpower many choices. Passing to the free quotient by the subgroup shows $`Pj_0`$ is in its reduction modulo $`Q_2/D`$. This modulus is at least $`J X^{-o(1)}`$ since $`tJ\le X^{1+o(1)}`$. The kernel bound and (1) with $`l=2`$ give at most $`X^{o(1)}J^2`$ choices of $`j_0`$. Finally $`t`$ has at most $`X^{1+o(1)}/J`$ choices. This proves (6).

For each specified value of $`j\cdot u`$ the fraction of $`\mathcal U`$ on that hyperplane is at most

```math
\frac{X^{-1+o(1)}}{KJ}. \tag{7}
```

In fact the difference lattice $`\{Bu:j_0\cdot u=0\}`$ has covolume $`\|B^{-\top}j_0\|/N\ge X^{2-o(1)}J/N`$ in its span. One can complete a basis of the integral kernel of $`j_0`$ by an integral vector pairing to one and compute the height of the last column after applying $`B`$. The difference lattice has covering radius $`O_d(\|B\|J)=o(1)`$, using independent integral kernel vectors of size $`O_d(J)`$ from the two-coordinate solutions through a fixed nonzero coordinate of $`j_0`$. Thus the numerator count in (7) is at most $`O_d(N K^{d-1}X^{-2+o(1)}/J)`$ by using its nearest-point cells in the hyperplane. Divide by (2).

Keep dyadic groups for $`J,L_1,L_2`$ with average at least $`X^{2-o(1)}`$ tuples per $`u`$. This is possible since all ranges are polynomial. Combining (4)–(7), including the subpower multiplicity per $`j,u`$, bounds the average by

```math
X^{o(1)}K^2 L_1 L_2(1+V/L_2^2)
  \le X^{o(1)}(K^2L_1L_2+K^2V).
```

Since $`V=X^{1+o(1)}/K`$ and $`L_i\le VX^{o(1)}`$, the required size forces

```math
L_1=L_2=V X^{o(1)} \tag{8}
```

in the sense of exponents. Indeed if $`K^2V=X^{2+o(1)}`$ then $`V=X^{o(1)}`$ and (8) is automatic. Otherwise the first term must have full exponent, after passing to limiting exponents. By (4) both projected directions have subpower many possibilities. Fix them, retaining the same lower exponent for the average.

## 5. Reduction to lines in a plane

For each of the first two slots the projected direction gives a rank-two subgroup as in §4. The allowed normals $`j`$ now lie in a single lattice of residue size at most $`X^{o(1)}(Q_1 Q_2)^2`$ modulo $`Q_1 Q_2`$ by the kernel bound and coprimality of $`Q_1,Q_2`$. Intersect it with the box of radius $`X^{1+o(1)}`$ containing all the normals. If the span has rank $`s\ge3`$, (1) bounds the number by $`X^{4-s+o(1)}`$. If it has rank at most one the count is at most $`X^{1+o(1)}`$ as well. Both contradict the required average by subpower multiplicity. Its rank is therefore two.

Take independent integral vectors $`b_1,b_2`$ spanning this plane and send $`u`$ to the point

```math
p(u)=(b_1\cdot u,b_2\cdot u)\in\mathbb R^2.
```

Give the points mass from the uniform measure on $`\mathcal U`$. Each point has mass at most $`X^{-3+o(1)}/K^2`$. Indeed the preimages $`Bu`$ belong to an affine subspace of codimension two in a ball of radius $`O(K)`$. The cells of the lattice $`B\mathbb Z^d`$ attached to them have volume $`1/N`$ each and lie in a tube of volume $`O_d(K^{d-2}\|B\|^2)`$. Apply (2). This argument does not require a size estimate on the basis of the plane.

For each $`j`$ and each possible value of $`j\cdot u`$ in (5) draw the corresponding straight line in this point plane. The number of primitive normals of length $`O(J)`$ in the integral plane is $`O(J^2)`$ by unit separation. Thus there are at most $`X^{1+o(1)}J`$ normals in the dyadic group including multiples. By (5) and (8) there are at most

```math
\mathcal L=X^{3+o(1)}J K
```

lines with repetitions. Count each value once for each $`j`$. The maximum repetition is $`\mathcal D\le X^{1+o(1)}/J`$, since coinciding lines must have proportional normals.

We use the following elementary consequence of the point-line incidence bound. For points of total mass one and individual mass at most $`1/P_0`$, the total incidence mass with at most $`\mathcal L`$ lines of maximum repetition $`\mathcal D`$ is

```math
\ll \mathcal D+\mathcal L/P_0+
  (\mathcal L^2\mathcal D/P_0)^{1/3}. \tag{9}
```

For clarity, with $`n`$ ordinary points and $`m_0`$ distinct lines the incidence count is $`O(n+m_0+(nm_0)^{2/3})`$. Draw edges between consecutive incident points on each line. The resulting simple graph has at least the incidence count minus $`m_0`$ edges, and at most $`m_0^2`$ crossing pairs of edges with four distinct endpoints. Sampling vertices independently with probability $`p`$ and deleting an edge per surviving crossing pair, the planar edge bound gives $`p^2 |E|\le3pn+p^4m_0^2`$. Take $`p=\min(1,(n/m_0^2)^{1/3})`$ when both sets are nonempty. For (9) sample each point with probability $`P_0`$ times its mass. Split lines into multiplicity layers, in layer $`k`$ taking once every line of multiplicity at least $`k`$. Apply the distinct-line bound, then Jensen for the random point count and Hölder over layers. Dividing by $`P_0`$ gives (9).

Here we can take $`P_0=X^{3-o(1)}K^2`$. The three terms of (9) have sizes at most $`X^{1+o(1)}`$, $`X^{1+o(1)}`$ and $`X^{5/3+o(1)}`$, respectively, since $`1\le J\le X^{1+o(1)}`$. Each tuple yields an incidence with multiplicity at most $`X^{o(1)}`$ beyond these line and point weights. This follows for each $`u,j`$ separately from the initial multiplicity assumption. The average cannot reach $`X^{2-o(1)}`$, a contradiction.
