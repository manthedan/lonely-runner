# An asymmetric quadratic threshold on rational lines

[Main results and proof index](README.md)

## 1. Statement

Let $`0<\rho\le1`$ and $`\xi>0`$. Suppose $`N^{\rho+o(1)}`$ distinct row labels $`y_i`$ and at most $`N`$ distinct column labels $`z_j`$ are units modulo $`M\ge N^{2+\xi}`$. Suppose

```math
y_i B_{ij}\equiv z_j C_{ij}\pmod M,\qquad
|B_{ij}|,|C_{ij}|\le N^{1+o(1)}
```

on $`N^{\rho+1-o(1)}`$ edges, where $`B,C`$ are nonzero integers prime to $`M`$. On these edges suppose

```math
B_{ij}/C_{ij}=w_i F_j(x_i)/G_j(x_i), \tag{1}
```

where $`x_i`$ are rational projective points on a line, $`F_j,G_j`$ are binary linear forms, and all evaluations and $`w_i`$ are nonzero. Take representatives with polynomial-height rational coefficients and entries throughout.

**Proposition.** If $`2\rho+\xi>1`$, then on $`N^{\rho+1-o(1)}`$ edges the ratios factor into a row term and a column term. In particular they have common rational lifts at $`M`$, in the sense of [marker-lifts](../marker-lifts/README.md#1-statement).

The same proof applies if each matrix initially has rank two and its projective row directions are identified by a projective isomorphism. The improvement over the elementary binary quadratic comparison below comes from using a common determinant divisor and then counting directions on the larger side.

Call an edge family of size $`N^{\rho+1-o(1)}`$ dense. Use subsequences freely, arguing towards a contradiction with the failure of the conclusion by a fixed power. If the ratios factor on a dense family, there are $`N^{2\rho+2-o(1)}`$ rectangles there by the power mean. Choose one edge in $`N^{\rho+1-o(1)}`$ such rectangles. The opposite edges give the lifts by the [usual rectangle construction](../marker-lifts/curve.md#1-two-reductions). If $`M>N^5`$ those rectangle identities already follow from the size bound on the two cross products. Thus we may assume $`M\le N^5`$.

## 2. Making the matrices integral

First consider the possibility of proportional coefficient rows $`(F_j,G_j)`$ in the sense that $`F_j`$ and $`G_j`$ are proportional linear forms for $`N^{1-o(1)}`$ columns of full degree $`N^{\rho-o(1)}`$. This gives the rational product immediately. Prune to minimum degree $`N^{1-o(1)}`$ on the rows and $`N^{\rho-o(1)}`$ on the columns, and discard all proportional columns. This preserves density. We can also assume all $`B,C`$ relatively prime in each entry by reduction.

Clear coefficient denominators to take $`x_i,F_j,G_j`$ integral, using primitive $`x_i`$ and a common scaling on each pair of forms, and write $`w_i=p_i/q_i`$ in lowest terms. For every edge the gcd of $`p_i F_j(x_i),q_i G_j(x_i)`$ divides

```math
p_i q_i [F_j,G_j],
```

by the adjugate and primitivity of $`x_i`$. Here brackets denote the determinant of the two coefficient vectors. Split the gcd into a divisor of the row integer and a divisor of the column integer. By the divisor bound fix the former per row and then the latter per column on a dense restriction. Choose signs consistently by a further restriction. Thus the edge representatives admit polynomial-height rational completions of rank at most two each, whose rows are obtained by evaluating the two coefficient systems on the same $`x_i`$, with separate row factors.

Apply [integral extension](../cube-charts/extension.md#1-making-the-full-tensors-integral) to these matrices and the matrix $`(y_i B_{ij}-z_j C_{ij})/M`$, taking representatives for residues between $`1`$ and $`M`$. For the unequal side lengths one may repeat every row $`\lceil N^{1-\rho}\rceil`$ times and add the dummy third mode of $`N`$ identical copies. Use the larger of $`N`$ and the repeated row count as the common size parameter. It equals $`N^{1+o(1)}`$, and projecting any dense retained set back down loses at most the duplication factors. Hence after a dense restriction and multiplication of all three matrices by one $`d_0=N^{o(1)}`$ we have

```math
|B_{ij}|,|C_{ij}|\le N^{1+o(1)},\qquad
y_i B_{ij}\equiv z_j C_{ij}\pmod M
```

on the entire product, with integral entries. Each retained row and column has an original edge after pruning. At original edges the two entries have gcd with $`M`$ at most $`d_0`$.

Any two proportional rows in one matrix are proportional in the other, since the corresponding minors of the latter vanish modulo $`M`$ and are smaller in magnitude. This holds for columns as well. Rank one of either matrix thus gives the conclusion. We can assume both ranks are two on every dense restriction. In particular the paired row directions are related by a projective isomorphism.

## 3. A lattice of parameters

Use saturated row lattices of the two matrices, namely the intersections of their rational row spaces with the full integral lattice. Each has a basis of polynomial height. For instance project to two independent columns, take a Hermite basis of the projected lattice, and recover the remaining coordinates by linear equations of polynomial height from the given rows. The projected lattice has polynomial index because it contains a pair of independent projected rows of polynomial height.

Write the rows as $`m_i`$ and $`n_i`$ times primitive integral row vectors of the two lattices, respectively, with $`m_i,n_i`$ the positive row gcds. In these bases the primitive vectors have primitive two-vector coordinates $`t_i,p_i'`$. There is a fixed projective linear isomorphism between the two, given by an invertible integral matrix $`T`$ of polynomial size, by interpolation on three distinct directions. Three are available since concentration on at most two directions gives a dense restriction of rank one. By the adjugate

```math
p_i'=\pm Tt_i/D_i,\qquad D_i\mid |\det T|.
```

Fix $`D_i`$ and the sign on a dense restriction by the divisor bound. Also fix limiting exponents $`a,b`$ of $`m_i,n_i`$ respectively, writing $`[w]=\lim \log_N|w|`$ for uniform limiting exponents, after dyadic selections and passage to subsequences.

Let $`u_i`$ denote the coordinates of the retained $`t_i`$ in a basis of the lattice they generate. They are still primitive. The two primitive row systems are now integral linear functions of $`u_i`$ since the fixed rational map $`t_i\mapsto p_i'`$ takes the generators to integral vectors. We have

```math
B_{ij}=m_i f_j(u_i),\qquad
C_{ij}=n_i g_j(u_i) \tag{2}
```

with integral linear forms $`f_j,g_j`$. Choose the retained restrictions before making the final basis change so as to minimize the exponent of

```math
\Delta=\max_{i,l}|\det(u_i,u_l)|.
```

In the minimization always use the lattice generated by the retained vectors. A diagonal choice attains the infimum since these determinants are between one and a fixed power of $`N`$. After pruning to minimum degree, every $`N^{\rho-o(1)}`$ remaining rows generate a sublattice of index $`N^{o(1)}`$ in these coordinates. Indeed such a sublist retains density with its incident edges, and changing to its lattice divides its largest pair determinant by its index. This would contradict minimality if the index saved a fixed power.

In particular any primitive $`u_i`$ has determinant with gcd $`\le N^{o(1)}`$ against $`M`$ with almost all other $`u_l`$. For each fixed $`\epsilon>0`$ the exceptions with gcd $`>N^\epsilon`$ are power-saving, uniformly in $`i`$. Otherwise a single divisor of $`M`$ larger than $`N^\epsilon`$ would divide $`\det(u_i,u_l)`$ for $`N^{\rho-o(1)}`$ choices of $`l`$, by the divisor bound. Primitivity of $`u_i`$ puts all those $`u_l`$ in a lattice of that divisor's index. Choose three rows with all three pair determinants having gcd $`N^{o(1)}`$ with $`M`$, by taking $`\epsilon`$ slowly to zero.

We also have

```math
\Delta\ge N^{\rho-a-b-o(1)}. \tag{3}
```

Indeed a fixed direction together with $`m_i,n_i`$ determines both rows up to signs and then the residue $`y_i`$ up to $`d_0`$ choices, using a common entry with gcd at most $`d_0`$ with $`M`$. Thus there are at least $`N^{\rho-a-b-o(1)}`$ directions. For integral vectors with maximal pair determinant $`\Delta`$, there are at most $`O(\Delta)`$ distinct directions. Choose the maximizing pair as a real basis, making each coordinate at most one in absolute value by Cramer's rule. Separate by largest coordinate. The resulting slopes in either chart are bounded by one and separated by at least $`1/\Delta`$.

## 4. The common divisor of the two column directions

For any two columns the binary quadratic

```math
Q_{jk}=z_k f_jg_k-z_j f_kg_j
```

satisfies $`M\mid m_i n_i Q_{jk}(u_i)`$ on every row by (2). Each of $`m_i,n_i`$ has gcd at most $`d_0`$ with $`M`$ by incidence with an original edge at the time of normalization. The determinant of the three selected rows on the three quadratic monomials is up to sign the product of the three pair determinants. Hence by the adjugate there exists one $`M'\mid M`$, of size $`M/N^{o(1)}`$, dividing all coefficients of every $`Q_{jk}`$.

Evaluate at vectors perpendicular to $`f_j`$ and $`g_j`$, respectively. Since the residues are units,

```math
M'\mid [f_j,g_j][f_j,f_k],\qquad
M'\mid [f_j,g_j][g_j,g_k]. \tag{4}
```

On any dense family of columns where $`[f_j,g_j]=0`$ the ratios separate by (2). Discard these if necessary and fix a common

```math
d=\gcd([f_j,g_j],M'),\qquad
G=M'/d=N^{\lambda+o(1)}
```

on a dense family by the divisor bound. Evaluating on the pair attaining $`\Delta`$ gives

```math
d\le |[f_j,g_j]|\le N^{2-a-b+o(1)}/\Delta
  \le N^{2-\rho+o(1)}.
```

Thus $`\lambda\ge \rho+\xi`$. Both sets of pair determinants on the right of (4) are divisible by $`G`$ after removing the common factor $`[f_j,g_j]`$ there.

## 5. Counting the longer side

Fix exponents $`c,e`$ of the positive coefficient gcds of $`f_j,g_j`$, respectively, on a further dense family of columns. Each such gcd has gcd at most $`d_0`$ with $`M`$, by the original edge in that column. After taking primitive representatives, each nonzero pair determinant of the first family is at least $`G/N^{o(1)}`$ in magnitude by (4). Its maximum is at most

```math
N^{2-2a-2c+o(1)}/\Delta,
```

again by evaluating on the maximizing pair of rows. The same slope spacing argument as in (3) bounds the number of its distinct directions by

```math
N^{2-2a-2c-\lambda+o(1)}/\Delta.
```

There is an identical bound with $`a,c`$ replaced by $`b,e`$ on the other family. Both families still have rank two, so the additive constants from counting spaced slopes can be absorbed into these bounds.

Two columns proportional in either family are proportional in both. Hence the number of paired directions is at most the geometric mean of these two bounds. Given both directions and both coefficient gcds, the full columns are fixed up to signs. This determines $`z_j`$ up to at most $`d_0`$ possibilities by the congruence at any row with the needed gcd bound. Such a row exists by the original edge. Multiplying by the $`N^{c+e+o(1)}`$ choices of the gcds gives

```math
N^{1-o(1)}
  \le N^{2-a-b-\lambda+o(1)}/\Delta
  \le N^{2-\rho-\lambda+o(1)}.
```

Since $`\lambda\ge\rho+\xi`$, this requires $`2\rho+\xi\le1`$.
