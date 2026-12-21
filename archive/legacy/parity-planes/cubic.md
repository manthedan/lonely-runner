# Odd sign products and cubic concentration

[Main results and proof index](README.md)

This strengthens the forced-plane conclusion in [Theorem E](affine.md). No inverse theorem is used.

**Theorem F.** Keep the notation of Theorem E. Fix a positive integer $`k`$ with $`3k<p`$. Put $`u=r-1`$ and $`b=\lceil u/k\rceil`$. If

```math
A=M-p-2u-b+1=p+3-\eta-q-b>0,
```

some affine plane curve of degree at most $`k+2`$ contains at least $`A`$ positions of $`H`$. A curve is the zero set of a nonzero plane polynomial and may be reducible. Concentration counts multiplicities. More precisely, either a line contains at least $`M-p+1`$ positions or both $`u>0`$ and a curve as above contains at least $`A+3`$ positions. This proof concerns a filtration of sign products, and the concentration bound can itself be weak when $`q`$ is large.

## 1. A filtration on sign products

Use the ring $`R`$, ideal $`I`$ and elements $`F,T_i`$ of Theorem E. Choose a basis $`e_0,e_1,e_2`$ with $`L(e_j)=\mathbf1_{j=0}`$. Use as truncated polynomial generators

```math
Z_j=\frac{1-g_{e_j}}{1+g_{e_j}},\qquad N=Z_0,\qquad U=Z_1,\qquad V=Z_2.
```

These generators have $`p`$th powers zero and generate by the inverse fractional transformation. The truncated polynomial quotient has dimension $`p^3`$, so there are no further relations. Inversion negates each generator, hence all $`T_y=(1-g_y)/(1+g_y)`$ contain only odd degrees. Their expansion through degree three is

```math
T_y=\ell_y+\frac{\sum y_j Z_j^3-\ell_y^3}{3}+\text{terms of degree }\ge5,
  \qquad \ell_y=\sum y_j Z_j.
```

For instance this follows from $`T_{x+y}=(T_x+T_y)/(1+T_x T_y)`$ by repeated addition.

For a position in $`H`$ write $`y=e_0+a e_1+b e_2`$. A linear combination of its sign variables with zero first-degree part has cubic part $`-\sum_y\lambda_y\ell_y^3/3`$, with $`\sum\lambda_y=\sum\lambda_y a=\sum\lambda_y b=0`$. If the remaining labels $`(a,b)`$ are not all on a cubic, the ten coordinate functions

```math
1,a,b,a^2,ab,b^2,a^3,a^2b,ab^2,b^3
```

are linearly independent on them. We can therefore prescribe zero linear part and any cubic supported on monomials with at least two factors from $`U,V`$. In particular this supplies all seven monomials

```math
NU^2,\ NUV,\ NV^2,\ U^3,\ U^2V,\ UV^2,\ V^3.
```

If instead we need only a first-degree term, it can be prescribed as long as the remaining labels do not lie on a line.

## 2. A determinant of sign products

Consider a block parameter $`1\le t\le k`$. Suppose on the available positions the evaluations of all polynomials of degree at most $`t+2`$ have full rank. We will produce linear combinations of products of $`t`$ distinct sign variables, each combination supported on only $`3t+1`$ positions, whose initial forms span all degree-$`3t`$ monomials with at least $`2t`$ factors from $`U,V`$. Each such combination has no terms below degree $`3t`$, and its value at all sign variables equal to one is zero.

For any $`3t+1`$ distinct positions make a square matrix with those columns. The first $`2t+1`$ rows are the monomials of degrees $`t-1`$ and $`t`$ in $`a,b`$. The last $`t`$ rows are the monomials $`f`$ of degree $`t-1`$ multiplied columnwise by $`T_y`$. Expand the determinant along its last rows. This is a linear combination of products of $`t`$ distinct sign variables. Setting them all to one gives repeated rows.

Subtract from the last rows the corresponding first-order terms $`f\ell_y`$ using the first rows. The remainder starts in degree three. Up to the nonzero factor $`-1/3`$ the degree-three residual in each row, modulo those first rows, is

```math
f(a,b)\left(3N(aU+bV)^2+(aU+bV)^3\right).
```

In particular, the determinant has order at least $`3t`$. By full evaluation rank we may, **for calculating this leading component only**, take arbitrary linear combinations of columns to extract individual polynomial coefficients through degree $`t+2`$. By multilinearity of determinants the resulting components are combinations of those on actual distinct positions. This argument requires no claim that the higher unknown coefficients are independent of these choices.

To obtain $`N^{t-i} U^{2t+i}`$ for $`0\le i\le t`$, first take the columns of all low monomials constituting the initial rows. In the last $`t`$ columns take, for each $`f=a^{t-1-j}b^j`$, either the coefficient of $`a^2f`$ or that of $`a^3f`$, with the latter choice made $`i`$ times. The lower right block is triangular in $`j`$ since the $`b`$-degree cannot decrease. Its determinant is a nonzero multiple of the required monomial. Changing the tangent basis gives all powers of linear forms of the same degree. These span the binary forms since $`3t<p`$ by Vandermonde interpolation. This proves the claim.

## 3. Successive elimination

Suppose neither alternative of Theorem F holds. For any $`0\le j\le u`$, we can span in degree $`p+2j`$ all monomials with at least $`2j`$ tangent factors by leading parts of combinations of $`p`$ distinct sign variables of order at least $`p+2j`$. When $`j>0`$ all these combinations evaluate to zero at all ones. To prove this, take $`p-j`$ ordinary slots, prescribing a linear monomial in each. Partition the remaining $`j`$ into blocks of parameters at most $`k`$, using $`\lceil j/k\rceil`$ blocks. Use the determinant construction in each block. This realizes the required monomials since we can first allocate two tangent factors per cubic slot and distribute the remaining $`p`$ factors freely.

Evaluation at all ones always means the coefficient sum in a formal polynomial in variables indexed by positions, before substituting the elements $`T_i`$ of the truncated ring. Here is the precise order of choices. First express each desired ordinary linear factor as a combination of actual individual linear forms. Expand and delete the chosen position in each branch before continuing in it. The no-line hypothesis guarantees this until $`p-1`$ deletions. For each determinant block express the desired leading component as a combination of actual determinants. In each branch delete the entire set of $`3t+1`$ positions used by the chosen determinant before the next block. Choose the continuation once for the entire determinant, so that its zero at all ones is preserved. Before any such block the number of deletions is at most

```math
p-j+3j+\lceil j/k\rceil-4 \le p+2u+b-4.
```

Thus at least $`A+3`$ positions remain, sufficient for the full evaluation rank under the stated curve exclusion. Each individual determinant has the required order regardless of all its higher terms. The prescribed linear combination of leading terms is therefore valid. For $`j=0`$ the evaluation at ones of the combination producing $`N^p`$ is one, since every ordinary linear combination producing $`N`$ has coefficient sum one.

Take that last combination producing $`N^p`$. Its leading term vanishes in the truncated ring, so its order is at least $`p+2`$. All the products have only odd degrees. At each successive degree $`p+2j`$, $`1\le j\le u`$, a surviving monomial has at least $`2j+1`$ tangent factors by $`N^p=0`$. Cancel the entire component by the combinations constructed above, without changing the evaluation at ones. Eventually the order is at least $`p+2r`$. Upon multiplication by $`F`$ the order is at least $`h+p+2r\ge3p-2`$. But (1) of Theorem E requires identity coefficient two. This proves Theorem F.
