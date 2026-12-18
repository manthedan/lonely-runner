# Recovering the same pairing from two samples

[Main results and proof index](README.md)

## 1. A sample criterion

Let $`E`$ be the field of polynomial-height rational elements in a nonprincipal ultraproduct as in [the chart setting](../cube-charts/pair.md#1-choosing-the-geometric-setting), and $`K`$ its subfield of elements of subpower height. Here the logarithm of the larger absolute value of reduced numerator and denominator, divided by $`\log N`$, must be bounded for $`E`$ and tend to zero for $`K`$. These definitions allow the bounds to depend on the element. The field $`K`$ is relatively algebraically closed in $`E`$ by the rational root theorem after clearing denominators. All asymptotics in this chapter are along the ultrafilter.

Let $`M`$ be a positive integer sequence of exponent $`\mu>2`$. Consider two sets of points indexed by $`i,j`$. To each $`i`$ attach nonzero vectors $`U_i\in E^r,P_i\in E^s`$, and to each $`j`$ attach nonzero vectors $`V_j\in E^r,Q_j\in E^s`$, with each of the four lists spanning. Use column vectors and put

```math
B_{ij}=U_i^\top V_j,\qquad C_{ij}=P_i^\top Q_j.
```

Suppose that on the entire product these entries are integers in the ultraproduct, bounded in magnitude by $`N^{1+o(1)}`$. They may vanish. Assume there are positive integer markers $`a_i,b_j`$ of size $`N^{\mu-1+o(1)}`$, each divisible by a prime greater than $`N`$, distinct across the markers on its own side. Assume that for a single integer $`u`$ coprime to $`M`$,

```math
a_i B_{ij}\equiv u b_j C_{ij}\pmod M.
```

This allows the two [samples](sample.md) to use different units, as $`u`$ can represent the ratio of the units modulo $`M`$.

Take the Zariski closures over $`E`$ of the lists of direction pairs $`([U_i],[P_i])`$ and $`([V_j],[Q_j])`$ in $`\mathbb P^{r-1}\times\mathbb P^{s-1}`$. Assume they are geometrically integral. In the projective space on $`E^r\oplus E^s`$, each pair gives the line joining the two corresponding points in the complementary blocks. Assume that the marked lists

```math
[a_i U_i:P_i],\qquad [V_j:b_j Q_j] \tag{1}
```

are Zariski dense in the respective varieties swept out by these lines as the pairs range over the two closures. Equivalently the closures of (1) are unchanged if one allows the markers to vary freely.

**Proposition.** The fractions $`B_{ij}/C_{ij}`$ satisfy the rectangle identities identically on the direction varieties. Precisely,

```math
B_{ij}B_{kl}C_{il}C_{kj}=B_{il}B_{kj}C_{ij}C_{kl}
```

as a polynomial identity on two copies of each variety, with any representatives for the four pairs of directions.

## 2. Small coordinates by taking determinants

The lists in (1) each span the whole projective space by the hypotheses on closures and spanning in the separate blocks. Choose bases from the two sets of actual marked vectors, of size $`n=r+s`$, keeping their original scalings. Let $`X,Y`$ have the corresponding vectors of (1) as rows. Thus the matrices of the two pairings in these bases are

```math
T=X\operatorname{diag}(I_r,0)Y^\top,\qquad
D=X\operatorname{diag}(0,I_s)Y^\top.
```

All their entries are integral of magnitude at most $`N^{\mu+o(1)}`$. In particular

```math
\det(T-zD)=(-z)^s\det(T+D),\qquad
\Delta=\det(T+D)=\det X\det Y\ne0.
```

At $`z=u`$ each entry of the left matrix is divisible by $`M`$. Since $`u`$ is a unit, $`M^n\mid\Delta`$. The upper bound $`|\Delta|\le N^{n\mu+o(1)}`$ gives $`\Delta/M^n\in K`$. This remains true upon replacing any one basis vector by any sampled vector, even with zero determinant. Hence by Cramer's rule every sampled vector has coordinates in $`K`$ in its own basis.

Write $`u_i,v_j`$ for these coordinate columns, and $`W,W'`$ for the two swept-out varieties in these coordinates. Both varieties are defined over $`K`$, since in each degree the forms vanishing on a list of $`K`$-points have a basis over $`K`$ by linear algebra. Both are geometrically integral by the corresponding property of the direction varieties. Each has dimension at least one.

Let $`J,J'`$ be the projectors onto the first original blocks, expressed in the new coordinates. We have

```math
\ker T^\top=\ker J,\qquad \ker D=\ker(I-J').
```

Indeed the rows of $`X`$ and $`Y`$ represent bases in the original blocks. Also $`T^\top u_i`$ has integral entries divisible by $`a_i`$ since it gives the values $`a_i B_{ij}`$ against the column basis. Similarly $`D v_j`$ has integral entries divisible by $`b_j`$.

## 3. A divisor in each swept-out variety

We show

```math
W\cap\mathbb P(\ker J)
  \quad\text{has codimension one in }W. \tag{2}
```

It is proper by spanning. Suppose its codimension is at least two, allowing the empty set. Write $`m=\dim W`$ and choose a finite linear projection $`\pi:W\to\mathbb P^m`$ defined over $`K`$, by projective Noether normalization over this infinite field. The image of the common zero locus of the entries of $`T^\top u`$ has dimension at most $`m-2`$. Thus there exist relatively prime nonzero homogeneous polynomials $`P,Q`$ over $`E`$ of positive degrees vanishing there. Indeed in a sufficiently high degree the common ideal of this projected set has no fixed hypersurface, so after choosing one form we may avoid its finitely many irreducible factors when choosing the other. For the empty set take two coordinates. Pull back and take fixed positive powers so that both forms belong to the ideal generated by the entries of $`T^\top u`$ and equations of $`W`$ on the affine cone. This uses the Nullstellensatz, and the membership descends from the algebraic closure by linear algebra. Powers preserve coprimality.

Take integral representatives for the matrix of $`\pi`$, of subpower height, and for $`P,Q`$, of polynomial height. These forms may be taken coprime on the finite systems along the ultrafilter. For instance use a variable direction of nonzero top coefficient for both after a fixed rational coordinate change, and a nonzero coefficient of the resultant as witness. After multiplying the two ideal identities by a common positive integer $`H_0`$ of polynomial magnitude their coefficients are integral. For each sampled row clear the denominators of $`u_i`$ by a subpower integer, and let $`w_i`$ be its projected integer vector, of subpower magnitude. Then

```math
a_i\mid H_0 P(w_i),\qquad a_i\mid H_0 Q(w_i). \tag{3}
```

This uses the divisibility of $`T^\top u_i`$ on the sampled points and homogeneity.

For every sufficiently large fixed $`L`$ there is a nonzero integral homogeneous form $`F`$ in $`m+1`$ variables of degree $`L`$, with all coefficients of magnitude at most $`N^{C/L+o(1)}`$, and a positive integer sequence $`H_1`$ of polynomial magnitude such that

```math
H_1 F\in(P,Q)\mathbb Z[w_0,\ldots,w_m]. \tag{4}
```

The constant $`C`$ is independent of $`L`$. Indeed use [the simultaneous auxiliary form proof](../dense-endpoint/contents.md#1-a-common-divisor-theorem) for just one pair of forms. For $`m=1`$ there are no constraints for large $`L`$. For $`m\ge2`$ the two successive remainders there impose at most $`O(L^{m-2})`$ integral linear constraints of coefficient magnitude at most $`N^{O(L)}`$ on $`\binom{L+m}m`$ unknowns. The constants depend on the fixed pair and dimension only. Testing coefficients between zero and $`\lfloor N^{C/L}\rfloor`$ gives more input vectors than outputs once $`C`$ is a sufficiently large fixed constant and $`L`$ is sufficiently large, by comparing exponents. Subtraction gives $`F`$ with the asserted height and the same ideal membership after clearing denominators.

Choose $`L`$ with $`C/L<1`$. Only boundedly many sampled rows have their designated prime divisor $`p_i>N`$ of $`a_i`$ dividing $`H_0H_1`$, by distinctness and the polynomial bound. We can therefore take a row avoiding this loss and satisfying $`F(w_i)\ne0`$. Indeed the list is dense in $`W`$, of positive dimension, and $`\pi`$ is dominant. By (3) and (4), its nonzero integer $`F(w_i)`$ is divisible by $`p_i`$, impossible by the upper bound $`N^{C/L+o(1)}`$. This proves (2).

Use the column argument with $`D`$ and $`I-J'`$ in place of $`T^\top`$ and $`J`$ to prove

```math
W'\cap\mathbb P(\ker(I-J'))
  \quad\text{has codimension one in }W'. \tag{5}
```

Also, neither $`\ker J`$ nor $`\ker(I-J')`$ is defined over $`K`$. Indeed if $`\ker J`$ were defined there, some nonzero $`K`$-linear form $`\ell`$ would vanish on it. Express $`\ell`$ as an $`E`$-linear combination of the rows of $`T^\top`$. After clearing the coefficient denominators by a common integer $`H`$ of polynomial magnitude, the value $`H\ell(u_i)`$ is integral and divisible by $`a_i`$. Choose a sampled row with $`p_i\nmid H`$ and $`\ell(u_i)\ne0`$. The reduced numerator of $`\ell(u_i)`$ is a nonzero subpower integer divisible by $`p_i`$, impossible. Use $`D`$ on the column side.

## 4. Differentiating the two projectors

Write $`Z`$ for the row direction variety, the closure of $`([U_i],[P_i])`$. The variety $`W`$ has dimension $`\dim Z+1`$, since a point with both blocks nonzero determines its direction pair and has one free projective ratio on the joining line. The intersection in (2) is exactly the image of $`Z`$ under projection onto its second direction, embedded in the second block. Indeed the union of the projective lines over $`Z`$ is closed, being the projection of a closed incidence variety over a projective base. Hence by (2) the map of $`Z`$ to its second direction is generically finite. Its differential at a general point is injective, by separability in characteristic zero. Likewise the column direction variety maps generically finitely to its first direction by (5).

Take a derivation $`\partial`$ of $`E`$ over $`K`$. In the new coordinates, for any homogeneous polynomial $`f`$ over $`K`$ vanishing on $`W`$,

```math
\sum_\nu f_{w_\nu}(w)(Jw)_\nu
```

vanishes on $`W`$, because rescaling the first block preserves $`W`$. Differentiating the coefficients of this polynomial by $`\partial`$ preserves its vanishing. Indeed the space of vanishing forms of its fixed degree has a basis over $`K`$. Thus $`\partial J`$ acts tangentially to $`W`$.

The block

```math
J(\partial J)(I-J)
```

is nonzero for some such derivation. Otherwise $`\ker J`$ would be stable under every $`\partial`$. Indeed differentiating $`J^2=J`$ gives $`(\partial J)(I-J)=J(\partial J)(I-J)`$, and differentiating $`Jw=0`$ for $`w`$ in the kernel then gives $`J(\partial w)=0`$. A subspace stable under every derivation over $`K`$ is defined over $`K`$. Write a basis in reduced echelon form. Its derivatives belong to the same space and vanish in all pivot positions, so all are zero. Every coordinate killed by every derivation over $`K`$ belongs to $`K`$, by relative algebraic closure and extension of derivations from transcendence bases in characteristic zero. This contradicts Section 3.

Fix such a derivation. Express the linear map $`\partial J`$ in the **original** row blocks. This is an ordinary change of basis applied after differentiation. Both diagonal blocks vanish by $`J^2=J`$, so its matrix there is

```math
\begin{pmatrix}0&L\\ L_1&0\end{pmatrix},
  \qquad L\ne0.
```

The separate off-diagonal blocks act tangentially. Indeed conjugation by the automorphism rescaling the first block by any nonzero scalar preserves tangency and scales these two blocks by inverse scalars. Thus we can separate them by linear combinations.

In particular at a general row point $`[U:P]`$ the variation $`(LP,0)`$ is tangent to the swept-out variety in the original coordinates. Its image on $`Z`$ is killed by projection to the second direction. By the injective differential just proved, the first direction is unchanged as well. Thus $`LP`$ is proportional to $`U`$. The image $`LP`$ is generically nonzero by $`L\ne0`$ and spanning. The map is surjective, since these directions span the first block.

Repeat the argument on the column side, using the projector $`I-J'`$. This gives a surjective map $`L'`$ from the first block to the second with $`L'V`$ proportional to $`Q`$ generically. Thus $`r=s`$ and $`L,L'`$ are isomorphisms. Change coordinates in the original blocks over $`E`$ using these two isomorphisms so the paired directions coincide on each side. By closure the coincidence holds throughout. Each swept-out variety now consists of the points

```math
[h\otimes x],\quad [h]\in\mathbb P^1,\quad
[x]\in Z_0,
```

where $`Z_0`$ is the corresponding irreducible spanning direction variety in $`\mathbb P^{r-1}`$. In this description $`T,D`$ use the first and second marker coordinates respectively, with possibly different invertible forms on the two copies of $`E^r`$.

## 5. Tensor coordinates over the small field

Apply the following observation first to the row change of coordinates from the sampled basis to the tensor coordinates just obtained, then to its column analogue.

Suppose the row coordinates $`u_i`$ over $`K`$ are sent by an invertible matrix $`H`$ over $`E`$ to pure tensors $`z_i\otimes p_i`$ spanning $`E^2\otimes E^r`$, and that the projective list of pairs $`([z_i],[p_i])`$ is dense on $`\mathbb P^1\times Z`$ for some irreducible spanning $`Z\subseteq\mathbb P^{r-1}`$. Then after multiplying $`H`$ on the left by $`S\otimes R`$ for some $`S\in\operatorname{GL}_2(E)`$ and $`R\in\operatorname{GL}_r(E)`$ it has entries in $`K`$.

Here is a direct proof. Let $`\partial`$ be any derivation of $`E`$ over $`K`$ and write $`L=(\partial H)H^{-1}`$. Then $`L`$ sends $`z_i\otimes p_i`$ into the tangent space of the cone of pure tensors, since $`\partial u_i=0`$. Thus this holds at every $`z\otimes p`$ with $`[p]\in Z`$ by density, using the differentiated order-two minors. In two by two block form $`L=(L_{ab})`$, taking $`z=(1,0),(0,1),(1,1)`$ shows

```math
L_{21}p,\quad L_{12}p,\quad(L_{11}-L_{22})p
  \quad\text{are proportional to }p.
```

Indeed at $`(1,1)`$ the difference of the blocks must be proportional to $`p`$, and the other two cases give the separate off-diagonal terms. All three matrices are therefore scalar. A nonscalar matrix has its eigenvectors in a finite union of proper linear subspaces. Hence

```math
L=L_0\otimes I+I\otimes L_1.
```

Now choose $`S,R`$ sending three of the $`[z_i]`$ and $`r+1`$ of the $`[p_i]`$ to standard projective frames. Such choices exist by irreducibility and spanning, and need not use the same indices. In rank one no choice is required for the second frame. Apply the preceding argument from the start with $`(S\otimes R)H`$ instead of $`H`$. The new $`L_0,L_1`$ have all the corresponding standard frame lines as eigenlines because these lines are constant under $`\partial`$. A matrix with this property is scalar. Thus the new $`L`$ is scalar for every $`\partial`$. Every ratio of two nonzero entries of the new matrix is killed by all derivations over $`K`$, hence belongs to $`K`$. Absorb a common scalar into $`S`$ to obtain the assertion.

## 6. Recovering the common form

Make the changes of basis over $`K`$ on both sides and clear all denominators with one subpower integer, retaining the notation $`T,D`$. The new matrices still have integral entries bounded in magnitude by $`N^{\mu+o(1)}`$ and satisfy $`T\equiv uD\bmod M`$. They have the form

```math
T=f g^\top\otimes A,\qquad D=h k^\top\otimes B,
```

where $`f,h`$ are independent, as are $`g,k`$, and $`A,B`$ are invertible $`r`$ by $`r`$ matrices over $`E`$.

For a fixed integral $`r`$ by $`r`$ matrix $`c`$, write $`A_c=\sum c_{ij}A_{ij}`$ and similarly for $`B`$. Apply this linear combination to each marker block of the congruence. The determinant of the resulting two-by-two matrix

```math
f g^\top A_c -u h k^\top B_c
```

is divisible by $`M^2`$. It is $`u`$ times the same determinant at $`u=1`$, which is integral. Thus

```math
-\det(f,h)\det(g,k) A_c B_c/M^2\in K
```

by coprimality and the archimedean size bound at $`u=1`$. Testing standard basis vectors and their pairwise sums shows that the entire quadratic in $`c`$ has coefficients in $`K`$. Its two linear factors are individually defined projectively over $`K`$. Indeed their coefficient ratios lie in the algebraic closure of $`K`$ by factorization over that closure and uniqueness after extending scalars, and $`K`$ is relatively algebraically closed in $`E`$.

Choose representatives $`A,B`$ over $`K`$, absorbing scalars in the marker vectors. If $`A,B`$ are linearly independent choose an integral $`c`$ of subpower height with $`B_c=0`$ and $`A_c\ne0`$, by linear algebra over $`K`$. Then every entry of $`f g^\top A_c`$ is divisible by $`M`$ and bounded by $`N^{\mu+o(1)}`$. This puts $`f g^\top A_c/M`$ and hence $`T/M`$ over $`K`$. Reversing the two changes of basis over $`K`$ puts the original $`T/M`$ over $`K`$, contrary to the conclusion about $`\ker T^\top`$ in Section 3.

Thus $`A,B`$ are proportional. In tensor coordinates this says that the two pairings use the same form in the direction factors. Their ratio therefore separates into the ratio of the two row marker coordinates times a corresponding column ratio and a constant, wherever defined. The changes of tensor coordinates preserve this conclusion in the original coordinates, proving the proposition.
