# Incidences on two-dimensional slices

[Main results and proof index](README.md)

## 1. Statement

Let $`d\ge2`$ be fixed. We can use $`11/6<s<2`$ in dimension two as explained at the end. In general use

```math
M=NX,\qquad X\to\infty,\qquad 13/7<s<2,\qquad
\det B=1/N,\qquad \|B\|\le X^{-s+o(1)},
```

with $`b=aB=b_0 b'`$ a nonzero integral row, $`b_0>0`$, $`b'`$ primitive, and $`\|a\|\ll M`$. Consider at most $`N`$ distinct positive integer speeds $`v\asymp M`$. Write

```math
\gamma_v=(v,b_0),\quad C_v=v/\gamma_v,\quad U_v=C_v/N,\quad
\Lambda_v=B\{j_0:b'j_0\equiv0\bmod C_v\},\quad \nu_v=a^\top/v.
```

Assume the shortest lengths of $`\Lambda_v`$ are bounded below by a positive constant. We take exponents $`[R]`$ to base $`X`$, so a positive quantity of exponent $`\alpha`$ has size $`X^{\alpha+o(1)}`$. In upper estimates the stated exponent is an upper bound. All subpower restrictions are uniform. Pass to a sequence with $`U_v`$ of common exponent $`u`$, and $`H`$ of exponent $`h`$, where $`0<h\le u\le1`$.

Count the solutions of

```math
g\sum_{i=1}^3 (m/c_i)a_i\xi_i=B^{-\top}j+r m\nu_v,\qquad
m=[c_1,c_2,c_3],\quad 0\ne j\in\mathbb Z^d, \tag{1}
```

where the brackets with multiple entries denote least common multiple. Require positive integral $`g`$, integral $`r`$ of absolute values $`\le X^{o(1)}`$, reduced fractions $`a_i/c_i`$ with

```math
1\le |a_i|\le H X^{o(1)},\qquad c_i=H X^{o(1)},\qquad
(C_v,c_i)=X^{o(1)},
```

and vectors $`\xi_i\in\Lambda_v^*`$ of length $`\le X^{o(1)}`$ with **nonzero projection perpendicular to $`\nu_v`$**.

In the first two slots require that the content of $`\xi_i`$ in the lattice $`\Lambda_v^*`$ be at most $`X^{o(1)}`$. This means the gcd of the integral coordinates in any lattice basis. The third vector can be arbitrary subject to the projection and length conditions.

**Claim.** The total cannot be $`\ge N X^{3h+2u-o(1)}`$. As usual this sequential statement gives a fixed power saving for fixed $`d,s`$ by taking limits of exponents. It also allows sufficiently small fixed power losses in place of the subpower allowances.

## 2. Denominators and multiplicity

Suppose the claim fails. Group by dyadic sizes and pass to limits as needed. Put

```math
\begin{gathered}
B_0=3h-[m],\qquad Q_i=m/[c_k,c_l]\quad(\{i,k,l\}=\{1,2,3\}),\\
q_i=[Q_i]=h-b_i,\qquad e=3h-s-B_0.
\end{gathered}
```

The $`Q_i`$ are pairwise coprime. We have $`0\le b_i\le B_0`$ and $`\sum b_i\le2B_0`$, by [the elementary valuation count](../slope-cubic/aliases.md#2-the-three-moduli). By (1), $`|j|\le X^{e+o(1)}`$, hence $`e\ge0`$. Reorder the slots to have $`b_1\le b_2\le b_3`$. Except in computing the multiplicity below, the original order of the two slots with the content restriction is irrelevant. In particular $`b_1+b_2\le4B_0/3`$, so

```math
q_1+q_2-e\ge s-h-B_0/3
  \ge4s/3-2h>0. \tag{2}
```

At fixed $`v,g,r`$, denominators and $`j`$, the tuple count has exponent at most

```math
p=2(u-h)+2B_0. \tag{3}
```

To check this, choose the two slots with the content restriction successively. After division by $`g`$ and removal of a product already chosen, divide also by $`m/m'`$, with $`m'`$ the lcm of the remaining denominators, requiring integrality in the lattice at each division. At either step the product $`a_i\xi_i`$ has prescribed residue modulo the ratio $`Q'`$ of successive lcm's, since $`m'/c_i`$ is prime to that ratio. The two ratios have product of exponent $`2h-B_0`$. Write $`q'=[Q']\le h`$.

At a prescribed residue, if the feasible vectors span rank at least two, [the box estimate (6)](../slope-cubic/aliases.md#3-estimates-for-a-single-slot) gives exponent at most $`u-q'+h-q'`$ for $`a_i,\xi_i`$. The coordinate box in [a reduced dual basis](../slope-shift/reduction.md#1-a-counting-statement) has volume exponent $`u`$. If the vectors are on a line through zero, their multipliers of its primitive vector are their contents up to sign, hence are subpower. The scalar then costs exponent at most $`h-q'`$ by the residue. These bounds give (3) since the last product is determined and factors in subpower many ways.

## 3. The shift set

There are at most $`X^{3h-B_0+o(1)}`$ denominator triples, by choosing $`m`$ first and then its divisors. Fix denominators and $`g,r`$ retaining at least $`NX^{2u+B_0-o(1)}`$ tuples. By dyadic grouping there is a sublist $`\mathcal V`$ of size $`NX^{-\alpha+o(1)}`$, for some $`\alpha\ge0`$, with at least

```math
X^{T-o(1)},\qquad T=2u+B_0+\alpha \tag{4}
```

tuples at each label. Indeed all counts at one label are polynomial in $`X`$. We also fix $`\gamma=\gamma_v`$ on this sublist. There are subpower many possible values since $`b_0\ll X`$ by [the local active vector](../slope-radial/local.md#1-basic-cuts) if we use its hypotheses. More directly, at a label with nonempty list the vector $`\nu_v/g_v`$ with $`g_v=b_0/\gamma_v`$ is primitive in $`\Lambda_v^*`$ by pairing with $`\Lambda_v`$. Its length is $`O(1/g_v)`$, so $`g_v\ll U_v`$ by the product of reciprocal minima and the shortest length assumption. This gives the same $`b_0\ll X`$.

Write $`g_*=b_0/\gamma`$, $`K=M g_*/\|a\|`$, $`\kappa=[K]`$. Then $`0\le\kappa\le u`$. As in [the change of reference label](../slope-shift/higher.md#2-changing-the-reference-label), there exist $`v\in\mathcal V`$ and a set $`\mathcal W`$ of integer shifts with

```math
v'=v+\gamma b'w\in\mathcal V,\qquad
|Bw|\ll K,\qquad
|\mathcal W|\ge NK^d X^{-u-\alpha-o(1)}. \tag{5}
```

Indeed count coincidences of sums of the labels and shifts $`\gamma b'w`$ with $`|Bw|\le K`$. These sums are multiples of $`\gamma`$ in an interval of size $`O(M)`$, hence have at most $`O(M/\gamma)=N X^{u+o(1)}`$ possibilities. The number of available shifts is comparable to $`NK^d`$. Apply Cauchy–Schwarz, divide by the maximum multiplicity of a difference of shifts and average over the first label.

At this reference label put $`y=\nu_v/g_*`$ and let $`P`$ be the matrix of $`B^{-\top}`$ in a lattice basis of $`\Lambda_v^*`$. In particular $`P`$ has determinant of absolute value $`C_v`$ and subpower kernel size modulo all $`Q_i`$. Pull the equations at $`v'`$ back by the transpose of $`I+Bw\, y^\top`$, of bounded norm and bounded inverse norm. As in the cited argument they become

```math
g\sum_i(m/c_i)a_i\xi_i
  = B^{-\top}j+(z+r m g_*)y,\qquad z=j\cdot w. \tag{6}
```

Here $`\xi_i`$ now denote the pulled-back vectors at the reference label. They have length $`\le X^{o(1)}`$ and nonzero image under the orthogonal projection along $`y`$, denoted by a bar. The projected lattice $`\Gamma=\overline{\Lambda_v^*}`$ has reciprocal covolume $`V=|y|U_v=X^{u-\kappa+o(1)}`$. Its successive minima are bounded above by projecting a bounded basis of the unprojected lattice.

## 4. A projection with two small integer rows

Use a dyadic band $`J\asymp |j_0|`$ where $`j=t j_0`$, $`j_0`$ primitive, $`t>0`$. We can keep average at least $`X^{T-o(1)}`$ tuples per shift in such a band. Write $`\lambda=[J]`$, so $`0\le\lambda\le e`$. We will fix an integral matrix $`R`$ of two independent rows with entries of size $`X^{o(1)}`$.

For a tuple, in each of the reordered slots $`i=1,2`$, let $`D_i`$ be a basis matrix of the rank-two subgroup of $`\Lambda_v^*`$ generated by $`y`$ and a lift of the primitive direction of $`\bar\xi_i`$. This subgroup is saturated, since the quotient by $`y`$ is the free lattice $`\Gamma`$. We write its coordinates in the same basis as $`P`$. We can fix $`R`$ retaining the same lower exponent with

```math
\begin{gathered}
|Rj_0|=X^{\lambda+o(1)},\qquad \gcd(Rj_0)\le X^{o(1)},\\
\gcd\big(Q_i,\det(R\,\operatorname{adj}(P)D_i)\big)\le X^{o(1)}
  \qquad(i=1,2).
\end{gathered} \tag{7}
```

Here are details of this selection, including the case when $`N`$ grows faster than any power of $`X`$. Take the entries of $`R`$ independently uniform in $`[1,L]`$ for an integer $`L\to\infty`$ of subpower size. Rank two holds with probability $`1-o(1)`$ by testing the first two columns. The first coordinate of $`Rj_0`$ has absolute value at least $`|j_0|/L`$ except with probability $`O_d(1/L)`$, by varying the entry corresponding to a largest coordinate. Given this nonzero integer $`n`$, the probability of divisibility of the second coordinate by $`p^a`$ is at most $`p^{-a}+1/L`$ for each prime power, by primitivity. Hence the expected logarithm of the gcd is bounded by

```math
\sum_{p\mid n}\frac{\log p}{p-1}+ \frac{\log|n|}{L}
  =o(\log X)
```

uniformly. The prime sum here and below is $`o(\log X)`$ for every nonzero integer of size $`X^{O(1)}`$, by cutting at $`\sqrt{\log X}`$ and bounding the tail with its total prime weight.

For the last conditions of (7) the gcd of all two-row minors of $`\operatorname{adj}(P)D_i`$ divides $`(\det P)^2`$ by multiplying by $`P`$ and using saturation of $`D_i`$. Its gcd with $`Q_i`$ thus has subpower size. At each $`p\mid Q_i`$ factor the common power of $`p`$ from the bilinear determinant in the two rows of $`R`$, up to the exponent in $`Q_i`$. Where levels remain, the resulting form has a unit coefficient modulo $`p`$. A remaining depth $`a`$ has probability at most $`2(p^{-\lceil a/2\rceil}+1/L)`$. Indeed either the corresponding linear coefficient after the first row has depth at least $`\lceil a/2\rceil`$, or the second-row variable is restricted to a single residue of at least this depth. Summing over levels with weights $`\log p`$ gives $`o(\log X)`$ as before, using only $`Q_i\le X^{O(1)}`$. Markov's inequality with a slowly vanishing relative threshold and averaging over the tuples give (7).

For every surviving tuple, given $`Rj`$ and $`\bar\xi_1,\bar\xi_2`$, there are at most $`X^{o(1)}`$ possibilities for $`j`$. In fact $`Pj\bmod Q_i`$ lies in the image of $`D_i`$ by (6). Writing $`Pj\equiv D_i n_i`$ and multiplying by $`R\operatorname{adj}(P)`$ determines $`n_i`$ up to subpower multiplicity by (7) and the adjugate identity in dimension two. Then $`j`$ has subpower many residues modulo $`Q_i`$. Combine the two coprime moduli and use (2) and $`|j|\le X^{e+o(1)}`$.

## 5. Counting the hyperplanes

For each normal $`j`$ and offset $`z`$ in (6) impose the hyperplane $`j\cdot w=z`$. Use multiplicity equal to the maximum number of surviving tuples at any one $`w`$ for this $`j,z`$, and ignore absent hyperplanes. By (3) its exponent is at most $`p`$. The multiplicity is also at most the number of distinct choices of data in (6), because the pullback at any fixed $`w`$ is injective.

For each fixed $`Rj`$ the total hyperplane multiplicity has exponent at most

```math
Z=2u+\kappa+B_0. \tag{8}
```

To prove this, choose $`\bar\xi_1,\bar\xi_2`$ in $`\Gamma`$. We then know $`j`$ up to subpower multiplicity. Projecting (6) removes the shift entirely. As in §2, recover each successive $`a_i\bar\xi_i`$ modulo the corresponding $`Q'`$ for $`i=1,2`$. At that position put $`D=\gcd(Q',\bar\xi_i)`$ in lattice coordinates. The scalar has at most $`O(D(1+H X^{o(1)}/Q'))`$ choices. In summing over projected vectors, the factor $`D`$ costs only a subpower. Indeed $`D\mid Q'`$ has subpower many possibilities, and at most $`X^{o(1)} V/D`$ nonzero vectors in the range are multiples of $`D`$. To see this last bound use reduced coordinates in $`\Gamma`$, with box radii $`X^{o(1)}S_l`$, $`S_l\gg1`$ and $`\prod S_l\asymp V`$, and count multiples on any one coordinate required nonzero. The two choices of $`Q'`$ depend only on the denominators, so these bounds apply even though $`j`$ was chosen after the vectors. The total exponent so far is at most $`2(u-\kappa)+B_0`$.

The remaining projected product is nonzero and determined. It has subpower many factorizations. Each projection has at most $`K X^{o(1)}`$ lifts, differing by integral multiples of $`y`$. All these choices then determine $`z`$ by (6), proving (8).

The primitive direction of $`Rj`$ has size $`X^{\lambda+o(1)}`$ by (7). There are at most $`X^{2\lambda+o(1)}`$ such directions, and at most $`X^{e-\lambda+o(1)}`$ values of $`Rj`$ in each. Thus the total number of hyperplanes, counting multiplicity, has exponent at most

```math
L_0=e+\lambda+Z. \tag{9}
```

For a single projected direction the corresponding bound is $`e-\lambda+Z`$. In contrast, hyperplanes identical over the original shift space have multiplicity exponent at most $`e-\lambda+p`$ even after grouping proportional normals, since only the $`X^{e-\lambda+o(1)}`$ multiples of a single primitive $`j_0`$ can occur, each with just one prescribed offset.

## 6. Coincident lines in the slices

Partition $`\mathbb Z^d`$ into cosets of $`R^\top\mathbb Z^2`$. On each coset use coordinates $`w=w_*+R^\top n`$ with $`n\in\mathbb Z^2`$. Partition these coordinates into squares of integer side $`D_0=X^{s+\kappa+o(1)}`$, taking $`D_0`$ so that $`D_0\|B\|\|R\|\le K`$. Keep all squares meeting $`\mathcal W`$, with their full grids. Each grid still lies in $`|Bw|\ll K`$, so the number of squares is

```math
O(S_0),\qquad S_0=NK^d/D_0^2,\qquad
S_0/|\mathcal W|\le X^{-P_0+o(1)},\quad
P_0=2s+2\kappa-u-\alpha \tag{10}
```

by tiling and (5).

On a square $`b`$, each hyperplane gives a line

```math
(Rj)\cdot n=z-j\cdot w_*,
```

with nonzero normal by (7). Let $`D_b(\ell)`$ be the total multiplicity of a line there, including lines not meeting the square. We claim

```math
\sum_b\sum_\ell D_b(\ell)^2\le S_0 X^{L_0+A_0+o(1)},\qquad
A_0=e-\lambda+\max(p,Z-s-\kappa). \tag{11}
```

Indeed count ordered pairs of hyperplanes projecting to the same line. Identical hyperplanes contribute at most $`O(S_0)X^{L_0+e-\lambda+p+o(1)}`$ by §5. Parallel distinct hyperplanes cannot give the same line. Take two nonparallel hyperplanes with proportional projected normals $`Rj'=c Rj`$. Their lines coincide only if

```math
(j'-cj)\cdot w_*=z'-cz.
```

This is a genuine affine hyperplane, and since $`R(j'-cj)=0`$ the entire grid then lies in that hyperplane. The number of its integer points with $`|Bw|\ll K`$ is $`O(N K^{d-1}\|B\|)`$. Indeed the cells of $`B\mathbb Z^d`$ there have volume $`1/N`$ and lie within distance $`O_d(\|B\|)`$ of a hyperplane inside an enlarged ball of radius $`O(K)`$. Divide by $`D_0^2`$ to obtain at most $`S_0 X^{-s-\kappa+o(1)}`$ such squares. There are at most $`X^{e-\lambda+Z+o(1)}`$ choices of the second hyperplane per first hyperplane by the projected direction bound. This proves (11).

## 7. The incidence bound

Use only the points of $`\mathcal W`$ inside each square and divide the total incidences by $`|\mathcal W|`$. The resulting average, with multiplicities, is at least $`X^{T-o(1)}`$ by the surviving tuple count.

Put the multiplicity threshold at $`X^{T-\varepsilon}`$ with $`\varepsilon>0`$ sufficiently small. A line in (11) contains at most $`X^{s+\kappa-\lambda+o(1)}`$ points of its square, since by (7) the primitive direction in the integer coordinate plane has length $`X^{\lambda+o(1)}`$. Here $`\lambda\le e\le3-s<s`$. By (10)–(11) the high multiplicities therefore give average exponent at most

```math
L_0+A_0-P_0+s+\kappa-\lambda-T+\varepsilon. \tag{12}
```

For the other lines use dyadic multiplicities $`D\le X^{T-\varepsilon}`$. If there are $`n_b`$ points and $`m_b`$ distinct such lines in square $`b`$, the [elementary point-line bound](../slope-shift/higher.md#5-reduction-to-lines-in-a-plane) gives

```math
O(D n_b+D m_b+D(n_bm_b)^{2/3})
```

incidences there. For the last term use

```math
D(n_bm_b)^{2/3}=n_b^{2/3}\big((D m_b)(D^2 m_b)\big)^{1/3}.
```

Apply $`D m_b\le X^{L_0+o(1)}`$, then Hölder across squares with (11) and $`\sum n_b=|\mathcal W|`$. The average exponent of the entire low part is at most

```math
\max\left(T-\varepsilon,\ L_0-P_0,\
  (2L_0+A_0-P_0)/3\right). \tag{13}
```

All counts in each square are polynomial in $`X`$, so summation over dyadic multiplicities has subpower cost even when $`N`$ is very large.

Here is the arithmetic giving the strict margins. Use $`\lambda\le e=3h-s-B_0`$, $`h\le u\le1`$ and $`B_0,\alpha,\kappa\ge0`$. The two alternatives for $`A_0`$ use $`p=2(u-h)+2B_0`$ and $`Z-s-\kappa=2u+B_0-s`$, respectively. Direct substitution gives

```math
\begin{aligned}
  L_0-P_0-T
  &\le 6h+u-4s-2B_0\le 7-4s,\\
  2L_0+A_0-P_0-3T
  &\le\max(10h+u-6s-3B_0,\ 12h+u-7s-4B_0)\\
  &\le\max(11-6s,\ 13-7s),\\
  L_0+A_0-P_0+s+\kappa-\lambda-2T
  &\le\max(4h+u-3s-B_0,\ 6h+u-4s-2B_0)\\
  &\le\max(5-3s,\ 7-4s).
\end{aligned}
```

These bounds are all strictly negative for $`s>13/7`$. With $`\varepsilon`$ fixed sufficiently small, (12) and (13) contradict the required average exponent $`T`$. This proves the claim.

**Dimension two.** Here $`R`$ has rank two on the entire space. Distinct hyperplanes cannot produce the same line on a slice, so (11) holds with $`A_0=e-\lambda+p`$. Consequently only the first alternative is needed in each maximum in §7. All three margins remain strict whenever $`s>11/6`$, and (2) still holds. This proves the stated improvement.
