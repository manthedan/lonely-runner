# A modular determinant with derivative rows

[Main results and proof index](README.md)

Use [the two-matrix hypotheses](../dense-endpoint/minors.md). Let $`B,C`$ be integer matrices of ranks $`r\ge s\ge1`$ with entries of magnitude at most $`H_B,H_C`$ respectively and with

```math
y_iB_{ij}\equiv z_j C_{ij}\pmod M
```

for units $`y_i,z_j`$. Write $`B=ULV^\top,\ C=PKQ^\top`$ as in the linked proof, using saturated integer bases of the two column and two row spaces for $`U,P,V,Q`$. The integral cores $`L,K`$ are square and nonsingular.

Fix a positive integer $`a`$ and set

```math
D(j,k)=\binom{j+k-1}{k-1},\qquad R=D(a,r)D(a,s)
```

for $`k\ge1,\ j\ge0`$, with $`D(j,0)=1_{j=0}`$ and $`D(j,k)=0`$ for $`j<0`$. Consider the monomials $`u^E p^F`$ of bidegree $`(a,a)`$ in $`r,s`$ variables respectively. For each monomial let $`\nu(E,F)`$ be the maximum number of disjoint matches of a factor $`u_j`$ with a factor $`p_i`$ for $`1\le i<j\le s`$. Write

```math
J=\sum_{E,F}\nu(E,F),\qquad A=\frac{aR}{r}(r-s)+2J.
```

We use two rank conditions over $`\mathbb Q`$.

1. The evaluations of the indicated monomials on the rows of $`(V,Q)`$ have full rank $`R`$.
2. On the rows of $`(U,P)`$ one can choose $`R`$ independent derivative evaluations of total order at most $`T`$, summing the orders over the chosen evaluations. These include order zero, ordinary evaluation. One can take any partial derivatives in all $`r+s`$ variables.

These conditions are unchanged by rational invertible linear substitutions within each alphabet, hence can be checked on any rational full-rank factorization. Indeed an evaluation of derivatives of order $`j`$ after substitution is a combination of evaluations of the same order before substitution. Selecting a basis greedily in increasing order gives minimum total order, determined by the dimensions through each order.

**Claim.** For fixed parameters under these conditions,

```math
M^{A-T}\ll_{r,s,a}(H_B H_C)^{aR}. \tag{1}
```

The order-zero calculation is a symmetric-power version of the linked lemma. The derivatives will allow a hypersurface condition on one side.

## 1. Proof

Let $`v_j,q_j`$ be the rows of $`V,Q`$. The usual matrix with entries $`B_{ij}^a C_{ij}^a`$ evaluates

```math
(u^\top L v_j)^a(p^\top K q_j)^a
```

at $`(u,p)=(U_i,P_i)`$, using row vectors as columns in these expressions. Instead apply the selected derivative functionals, multiplying each of order $`d`$ by $`M^d`$. We can use iterated directional derivatives along vectors $`(U_k,0),(0,P_k)`$ of the block. These directions span the whole space, so the derivative evaluations in the second rank condition are linear combinations of those of the same order using these directions. Multilinearity permits choosing independent ones from the latter with the same orders. All resulting entries are integers of magnitude

```math
O_a\bigl(M^d(H_BH_C)^a\bigr),
```

since every differentiation replaces a single linear factor by an entry of the corresponding matrix in the same column.

Select $`R`$ columns with nonsingular evaluation matrix in the first rank condition. The resulting determinant is nonzero. Indeed the matrix factors as the scaled derivative evaluations on the monomial basis, the tensor product of the two core coefficient matrices, and the transpose of the ordinary evaluations on those columns. The middle determinant is a nonzero integer multiple of

```math
(\det L)^{aR/r}(\det K)^{aR/s}.
```

For identity cores one has nonzero diagonal multinomial coefficients. Substituting a linear transformation on $`k`$ variables in degree $`a`$ gives determinant its determinant raised to $`aD(a,k)/k`$, by triangularization over $`\mathbb C`$ and symmetry of the exponents.

For each prime $`\pi^m\parallel M`$ use the [Smith argument](../dense-endpoint/minors.md#2-prime-powers). There are integers $`0\le e_1\le\cdots\le e_s\le m`$ with

```math
\operatorname{ord}_\pi\det L\ge (r-s)m+\sum_i e_i,\qquad
\operatorname{ord}_\pi\det K\ge \sum_i e_i.
```

After integral changes of coordinates on $`U,P`$ with determinants prime to $`\pi`$,

```math
y_i U_{ij}\equiv P_{ij}\pmod{\pi^{m-e_j}}\qquad(j\le s)
```

in those coordinates, and likewise on $`V,Q`$ with the appropriate units. The induced changes on the monomial bases preserve the valuations of the two outer determinants.

For each monomial choose a maximum matching. Replace each matched product $`u_j p_i`$ by $`u_jp_i-u_ip_j`$. This changes the monomial basis by a unitriangular matrix for an order comparing first the exponents of $`u_s,u_{s-1},\ldots,u_1`$. Each such factor contributes valuation at least $`m-e_j`$ at ordinary evaluations. At a derivative evaluation of order $`d`$ each term of the product rule loses the divisibility from at most $`d`$ factors. The multiplier $`M^d`$ pays for these losses, since the directions remain integral under the chosen substitutions.

Each outer determinant thus has valuation at least

```math
mJ-\sum_{E,F}\sum_{j\le s}e_jE_j=mJ-\frac{aR}{r}\sum_j e_j.
```

The core determinant covers both losses since $`1/r+1/s\ge2/r`$. The whole determinant is divisible by $`M^A`$. Its upper bound by the entry sizes proves (1).

## 2. Exact count

One has

```math
J=\sum_{u=0}^a D(a-u,r-s)
\sum_{h=0}^{u-1}
\bigl[D(u,s)D(a,s)-D(h,s)D(u+a-h,s)\bigr]. \tag{2}
```

Fix the first $`s`$ exponents of $`E`$ to have total $`u`$. The unmatched count among these $`u`$ factors in a maximum matching equals

```math
u-\nu=\max_{1\le i\le s}\left(\sum_{j\le i}E_j-\sum_{j<i}F_j\right),
```

by greedily matching from the smallest $`j`$ upwards. Indeed at each index all previously unused $`F`$ factors of strictly smaller index are available, so the unmatched count rises exactly when the displayed difference exceeds the previous maximum.

For $`h<u`$, $`\nu\le h`$ holds precisely when that maximum reaches $`d=u-h`$. At the first such $`i`$, swap the prefixes of $`E,F`$ of length $`i-1`$, and transfer $`d-\sum_{j<i}(E_j-F_j)`$ factors from $`E_i`$ to $`F_i`$. This is a positive transfer of at most $`E_i`$ by first occurrence. The two new totals are $`h,u+a-h`$. Conversely on any pair of these totals the reversed difference with $`F`$ first reaches $`d`$ at some index, since at the last index it is at least $`u+a-2h\ge d`$. The first such index and transfer undo the map, proving that the number with $`\nu\le h`$ is $`D(h,s)D(u+a-h,s)`$. Tail summation gives (2).
