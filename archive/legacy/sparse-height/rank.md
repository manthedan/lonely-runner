# Sparse rational families

[Main results and proof index](README.md)

Work on the graph and with the constants of [the comparison](comparison.md). In particular $`X=N^{\mu+o(1)}`$ is fixed. Every edge has a nonzero rational slope given by $`B_{ij}/C_{ij}`$ with integer entries of absolute value at most $`N^{1+o(1)}`$. Their gcds are subpower, and $`Y_iB_{ij}\equiv Z_j C_{ij}\pmod X`$. The labels $`i,j`$ index the speeds.

## 1. Rank obstruction

Consider a subgraph on at most $`N`$ rows and $`N^{1-v_0+o(1)}`$ columns with relative density at least $`N^{-T-o(1)}`$, where $`0\le v_0\le10T`$. In this statement count the rows against a full list of size $`N`$, padding with isolated rows if necessary. Suppose each slope on it has a representation

```math
\frac{A_i\cdot V_j}{P_i\cdot Q_j}
```

with nonzero rational vectors of polynomial height, where the two alphabets have respective dimensions $`l,s\ge1`$ with $`l+s\le7`$. Both dot products are nonzero on the subgraph. We show this is impossible.

### Choosing the rectangle

Take $`\kappa=2/49`$. Restrict to a rectangle maximizing the density times the $`\kappa`$th power of relative product size. Write its row and column sizes as $`N^{1-u+o(1)}`$, $`N^{1-v+o(1)}`$ and its density as $`N^{-r+o(1)}`$. Then

```math
u+v\le v_0+24.5(T-r)\le34.5T-24.5r,\qquad 0\le r\le T.
```

Both sides have minimum degree at least $`1-\kappa`$ times the density times the opposite side size. Indeed deleting a single vertex on a side of size $`n`$ removes at least the fraction $`1-(1-1/n)^{1-\kappa}\ge(1-\kappa)/n`$ of the edges. In particular both lists admit the displayed rational representation, as isolated rows have disappeared.

Set $`h=r+T/100`$, $`D=\lceil N^{3h}\rceil`$. We claim $`l+s=7`$, and on each list every nonzero bihomogeneous rational equation of bidegree $`(D,D)`$ holds on less than the fraction $`N^{-14h}`$.

Suppose one side is restricted to labels satisfying such an equation, in at least that fraction. Use this side as the columns and the other as the rows. If needed invert the slopes and interchange the two alphabets. By the minimum degree bound the relative density still has lower bound $`N^{-r-o(1)}`$. Use $`u',v'`$ for the two size losses in this orientation after restriction. We have $`v'\le v+14h`$ in the original orientation and $`v'\le u+14h`$ after transposing. Thus

```math
\begin{aligned}
  u'+v'+r&\le34.5T-23.5r+14h\le35T,\\
  2.26u'+v'+14.26r+7(3h)&\le2.26(34.5T-24.5r)+14.26r+35h\le78.4T.
\end{aligned}
```

The same estimates apply without restriction when $`l+s<7`$.

For any six row labels, central monomials on their slopes of width $`2D'`$ and total degree $`6D'`$ give, on clearing the product of the six denominators to powers $`2D'`$, forms of bidegree $`(6D',6D')`$ on the restricted column variables. There are $`\gg (D')^5`$ formal slope monomials. For $`l+s<7`$ the dimension of the form space is $`O((D')^4)`$. For $`l+s=7`$, the dimension modulo multiples of the equation is at most

```math
F(6D')-F(6D'-D)=O(D(D')^4),\qquad
F(n)=\binom{n+l-1}{l-1}\binom{n+s-1}{s-1}.
```

Take $`D'`$ a sufficiently large fixed multiple of $`D`$. In each case this gives a nonzero homogeneous equation on the slopes holding at all common columns, of degree $`O(D)`$. This contradicts [the criterion for six labels](spread.md#1-a-criterion-for-varying-degrees) with $`\eta=3h`$, proving the claim.

### Extracting a complete block

Clear denominators by a common scalar in each pair $`(A_i,P_i)`$ and each pair $`(V_j,Q_j)`$. Apply [the sparse common-divisor estimate](orthogonal.md) with $`t=h`$ on the maximizing rectangle, using its nonprimitive extension. If one alphabet has dimension one use the elementary content argument there. For any fixed small $`\epsilon>0`$ we can retain at least the fraction $`N^{-\epsilon-o(1)}`$ of the edges so that

```math
\gcd(A_i\cdot V_j,P_i\cdot Q_j)=F_i H_j
```

for positive integers depending separately on the row and column. Keep also a single value of $`(B_{ij},C_{ij})`$ and a common sign in the comparison of the two reduced pairs, at subpower loss. Take $`\epsilon<h-r`$ so the surviving density is at least $`N^{-h}`$. On these edges $`B,C`$ now have rational factorizations of ranks at most $`l,s`$, given by the original vector pairs up to nonzero row and column scalings. In particular these scalings preserve linear independence of the tensor rows $`A_i\otimes P_i`$ and $`V_j\otimes Q_j`$.

Write $`R=ls\le12`$. One can select a complete $`R`$ by $`R`$ rectangle on which both sets of tensor rows are independent. Indeed the expected fraction of common columns on $`R`$ independently selected rows is at least $`N^{-Rh}`$ by convexity. The probability of a dependent tuple is at most $`R N^{-14h}`$ by the polynomial bound, selecting at each step any nonzero bilinear form vanishing on the preceding tensor rows. Thus some independent tuple has at least the fraction $`N^{-Rh}/2`$ of common columns. From this set the same bilinear bound permits selecting $`R`$ independent columns.

The resulting two integer matrices have ranks $`l,s`$ and their entrywise product has rank $`ls`$, by the factorization. Use [the unit reduction](../conditional-lifts/applications.md#1-dense-weighted-triples), fixing the four subpower gcds before starting as in [the preparation](comparison.md#1-one-graph-and-both-orientations). This gives integral matrices differing by fixed nonzero scalings from the original two, still of entry heights at most $`N^{1+o(1)}`$, with the required unit congruences modulo a divisor of $`X`$ of exponent $`\mu`$. Take $`l\ge s`$ by interchanging the two if necessary. Since $`l+s=7`$, we have $`l\ge4`$. The [two-matrix determinant](../dense-endpoint/minors.md) now implies $`\mu\le8/3`$, impossible.

## 2. Marked incidences on eight labels

Work on a band of $`N^{1-v+o(1)}`$ columns with degrees $`N^{1-r+o(1)}`$ and $`v+r\le T`$. On $`m`$ ordered distinct positions, $`8\le m\le11`$, designate six base positions, a reference position, a variable position, and $`m-8`$ fillers.

An incidence consists of the $`m`$ row labels and one common column. Write $`t_1,\ldots,t_6`$ for six independent variables. For each tuple of labels allow a bounded list of pairs of rational functions $`\phi,\psi`$ of these variables with the following properties.

* Each function has relatively prime homogeneous multiaffine numerator and denominator of consecutive degrees $`h,h-1`$, with rational coefficients of polynomial height. The degrees may differ between the functions.
* Every six of $`t_1,\ldots,t_6,\psi,\phi`$ generate $`\mathbb Q(t_1,\ldots,t_6)`$.
* The list of possible $`\psi`$ given the reference, base and filler labels is bounded independently of the variable label.

Call the incidence marked if some such pair gives the variable and reference slopes respectively on substituting the six base slopes at the column, with both denominators nonzero.

**Claim.** A count of $`N^{1-v+m(1-r)-o(1)}`$ marked incidences is impossible.

Suppose such a count is attained. Group by the first $`m-1`$ labels, meaning all but the variable one, and by the common column. There are at most $`N^{1-v+(m-1)(1-r)+o(1)}`$ groups, each of size at most $`N^{1-r+o(1)}`$. Hence we can retain the indicated total exponent with every group of size $`N^{1-r+o(1)}`$, by taking a dyadic band. Fix the $`m-1`$ labels by averaging among at most $`N^{m-1}`$ possibilities. The number of remaining common columns has exponent $`1-v_0`$ with

```math
0\le v_0\le v+(m-1)r\le10T.
```

We now have a graph of variable labels $`i`$ and columns $`j`$, with at least $`N^{2-v_0-r-o(1)}`$ edges. By the last list condition, first choose one reference function $`\psi`$ on a constant fraction of the edges. For each $`i`$ retain one function $`\phi_i`$ at another bounded cost. Keep also one numerator degree for the $`\phi_i`$ and one dyadic band of row degrees, with no further loss in the exponent.

Apply [the pencil argument](../dense-endpoint/pencils.md) with $`\psi`$ as reference. On a constant fraction of the rows the dimensions of the spans of the numerators and denominators of $`\phi_i`$ sum to at most seven. The number of rows tends to infinity since each row can contain at most $`N^{1-v_0+o(1)}`$ edges. The degree band therefore leaves at least $`N^{2-v_0-r-o(1)}`$ edges on the retained rows. Choose bases from the corresponding forms and evaluate them at the column vectors of base slopes. Expressing each numerator and denominator in its basis gives a representation as in Section 1. All coordinates have polynomial height by Cramer's rule in bounded dimension and evaluation of bounded-degree forms. The relative density is at least $`N^{-T-o(1)}`$ against the padded list of rows and the same set of columns, contradicting that section.
