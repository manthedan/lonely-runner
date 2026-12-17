# A second equation from derivatives of the columns

[Main results and proof index](README.md)

We strengthen the [rectangle determinant](../height-cap/determinant.md) by perturbing each slope separately. Counting the orders of the resulting coefficient vectors gives an equation on fewer row positions. The argument allows arbitrary individual and total degrees of a first equation within the fixed degree bounds.

## 1. The statement

Use the [hypotheses of the rectangle determinant](../height-cap/determinant.md#1-setup), with $`[v]`$ denoting a limiting exponent $`\lim\log_N|v|`$. On $`k`$ fixed rows and their common columns consider

```math
A_{ij} X+B_{ij}Y_i=C_{ij} Z_j,\qquad R_{ij}=B_{ij}/C_{ij}.
```

The speeds are positive integers. On each triple the largest speed has exponent $`\mu`$ and agrees with the second largest up to a subpower factor. The integer coefficients have magnitudes $`N^{\alpha+o(1)}`$, and $`(X,Y_i),(X,Z_j)=N^{o(1)}`$ where parentheses denote gcds. Let $`P`$ have exponent $`u`$ and be coprime to $`X`$ and every $`B_{ij},C_{ij}`$. Assume one projective class modulo $`P`$, so $`R_{ij}\equiv r_i s_j\bmod P`$ for units $`r_i,s_j`$. The choice $`P=1`$ imposes no condition. Assume in addition $`(B_{ij},C_{ij}),(X,C_{ij})=N^{o(1)}`$, and write

```math
x=\mu+u>2\alpha,
  \qquad
b_k=\frac{\sum_{j=0}^{\lfloor k/2\rfloor}(-1)^j\binom kj(k/2-j)^{k-1}}{(k-1)!}.
```

Here $`b_k`$ is the limiting central coefficient divided by the width to the power $`k-1`$, including the factorial in its definition. All exponent estimates on entries are uniform.

**Derivative determinant lemma.** For every fixed $`k\ge4`$, if

```math
x>\sigma_k\alpha,\qquad
\sigma_k=\frac{k-2/k}{k/2-1/(2b_k)-1/k}, \tag{1}
```

the set of all columns is covered by a bounded list of sets of the following two types. All equations below are nonzero homogeneous polynomials in the rational slopes, of bounded degrees with integer coefficients of size $`N^{O(1)}`$. Bounds depend on the fixed parameters and margin in (1).

* A set obeying one equation on some $`k-1`$ of the $`k`$ coordinates.
* A set obeying two relatively prime equations on the $`k`$ coordinates and, for every choice of $`k-1`$ coordinates, a nonzero equation on those coordinates.

In particular each piece has a nonzero equation on at most $`k-1`$ positions. The omitted positions may differ between pieces. This is the conclusion used in [nested recovery](nested.md). An empty set of columns has the empty cover, so assume below that a column exists.

| $`k`$ | $`\sigma_k`$ | Decimal |
|---|---:|---:|
| 5 | $`1058/337`$ | $`3.139466`$ |
| 6 | $`374/127`$ | $`2.944882`$ |
| 7 | $`79054/28007`$ | $`2.822651`$ |
| 8 | $`9362/3421`$ | $`2.736627`$ |
| 9 | $`41036234/15357157`$ | $`2.672124`$ |

The denominator in (1) is positive for all $`k\ge4`$. The sum of $`k`$ independent uniforms on $`\{0,\ldots,D\}`$ has variance $`kD(D+2)/12`$. By Chebyshev, at least $`2/3`$ of its mass lies within $`\sqrt{kD(D+2)}/2`$ of its center. The central mass is maximal by unimodality, so passing to the limit gives $`b_k\ge2/(3\sqrt k)>1/(k-2/k)`$. The coefficient asymptotic and unimodality are recalled in §4.

## 2. An integer perturbation

Write $`\xi=[X]`$. Fix a column and suppress its label. Put $`g_i=(B_i,C_i)`$. For each coordinate choose integers $`B'_i,C'_i`$ with

```math
B'_i C_i-B_i C'_i=g_iXP,\qquad
|B'_i|,|C'_i|\le N^{x-\alpha+o(1)}.\tag{2}
```

Indeed solve $`B'_i(C_i/g_i)-(B_i/g_i)C'_i=XP`$ by coprimality. Take a representative with $`|C'_i|\le |C_i|/g_i`$, then use $`\xi+u\le x`$ and $`x>2\alpha`$. The original and perturbing pairs are independent. Regard

```math
\widetilde B_i=B_i+t_i B'_i,\qquad
\widetilde C_i=C_i+t_i C'_i
```

as polynomials in independent indeterminates $`t_i`$. At the modulus $`P`$, both coefficient pairs lie in the same congruence line $`B_i\equiv r_i s C_i\pmod P`$ because $`C_i`$ is a unit. For $`X`$ the original column has $`B_iY_i-C_iZ=-A_i X`$ and the perturbation has

```math
B'_iY_i-C'_iZ=X\frac{g_i P Y_i-A_i C'_i}{C_i}.\tag{3}
```

Consequently every coefficient of $`\widetilde B_iY_i-\widetilde C_iZ`$ is a multiple of $`X/(X,C_i)`$. Its coefficient of $`t_i`$ is at most $`N^{\xi+x-\alpha+o(1)}`$ in absolute value since $`[Y_i]\le\mu`$. The constant coefficient costs at most $`N^{\xi+\alpha+o(1)}`$.

Use the monomial set $`\mathcal E`$, number $`n`$ and order sum $`w`$ in the rectangle determinant with a fixed even integer $`D`$. Thus $`m=kD/2`$, $`0\le e_i\le D`$, $`|e|=m`$, and $`w=mn-((D+1)^k-n)/2`$. From each column take all the coefficient vectors in

```math
\left(\prod_i \widetilde B_i^{e_i}\widetilde C_i^{D-e_i}\right)_{e\in\mathcal E}
  =\sum_{a\in\{0,\ldots,D\}^k}T_a t^a.
```

Call $`|a|`$ the order of $`T_a`$. Already at a single column the vectors $`T_a`$ span the entire $`n`$-dimensional space. A linear combination of the row monomials vanishing identically on this perturbed column vanishes as a polynomial in the $`k`$ slopes, since each linear fractional map $`t_i\mapsto\widetilde B_i/\widetilde C_i`$ is nonconstant.

## 3. Bounds on any determinant of coefficient vectors

Choose any $`n`$ coefficient vectors from these columns with nonzero determinant. Write $`J`$ for the sum of their orders. The same divisibility and real estimates as in the rectangle determinant give

```math
xw\le kDn\alpha+(x-2\alpha)J.\tag{4}
```

Here and in the rest of the proof, inequalities between limiting exponents can be read after passing to a subsequence with the bounded integer $`J`$ fixed.

For detail, give the selected columns independent indeterminates even if several come from one original column. Multiply row $`e`$ by $`\prod_iY_i^{e_i}`$ and each column by its $`Z^m`$. Expand each entry as

```math
\prod_i(\widetilde B_iY_i)^{e_i}(\widetilde C_i Z)^{D-e_i}
  =\prod_i\left(\widetilde C_i Z+
  (\widetilde B_iY_i-\widetilde C_i Z)\right)^{e_i}
(\widetilde C_i Z)^{D-e_i}.
```

Each term indexed by $`b`$ is the binomial vector $`\big(\prod_i\binom{e_i}{b_i}\big)_e`$ multiplied by a scalar polynomial with $`|b|`$ difference factors. This remains true after extracting any coefficient. In each nonzero term of the resulting determinant the sum of these $`|b|`$ is at least $`w`$ by [the binomial rank bound](../height-cap/determinant.md#2-orders-in-an-integer-determinant). By (3), all terms have the asserted $`X^w`$ divisibility up to subpowers. Explicitly, one can use $`X`$ divided by the lcm of the $`(X,C_i)`$ over the finitely many selected entries. Removing the row and column factors costs subpowers by the gcd assumptions. At $`P`$ use the same expansion after aligning the congruence lines by the units $`r_i,s`$. No $`X`$-factors are used for this second divisibility. Thus the integer determinant has magnitude at least $`X^w P^w N^{-o(1)}`$.

For $`\xi=\mu`$ direct coefficient bounds give upper exponent $`kDn\alpha+(x-2\alpha)J`$. For $`\xi<\mu`$ the $`Y_i,Z`$ have exponent $`\mu`$. In the expansion just displayed each difference factor saves $`\mu-\xi`$ in its exponent, whether one takes its constant or linear term. Taking a linear term in any factor costs at most the additional $`x-2\alpha`$. The row and column multipliers have combined exponent $`kDn\mu`$. After removal the upper exponent is $`kDn\alpha+(x-2\alpha)J-w(\mu-\xi)`$. Comparison proves (4).

## 4. Multiplicities at the original columns

Write $`V_j`$ for the space of rational homogeneous polynomials supported on $`\mathcal E`$ vanishing to order at least $`j`$ at every original slope vector. This means that all partial derivatives of total order less than $`j`$ vanish. The vectors of orders below $`j`$ have annihilator exactly $`V_j`$. Indeed the pairing with the full perturbed column is the substitution of the $`k`$ nonconstant linear fractional functions into the polynomial, multiplied by $`\prod_i\widetilde C_i^D`$. The latter factor has nonzero constant term, and each substituting function has nonzero derivative at zero by (2). Hence the order of vanishing is unchanged.

Greedy selection of vectors in order of increasing $`|a|`$ now gives a basis with

```math
J=\sum_{j\ge1}\dim V_j.\tag{5}
```

At each step the vectors of all smaller orders have already spanned their full space. Only $`j\le m`$ contribute since a nonzero polynomial has order at most its total degree. For each $`j`$ take a basis of $`V_j`$ with integer coefficients bounded by $`N^{O(1)}`$ using minors of the matrix of the lower-order vectors. Let $`\mathcal H`$ consist of the nonzero derivatives of all these basis polynomials of orders less than $`j`$, including the polynomials themselves. All members vanish on every original column, and their coefficients have the same polynomial size bound.

We claim that for a sufficiently large fixed even $`D`$, $`\mathcal H`$ is nonempty and has no common irreducible factor depending on all $`k`$ variables. If the list is empty then $`J=0`$. Otherwise let $`F`$ be such a factor. Every polynomial in $`V_j`$ is divisible by $`F^j`$. To see this, if the multiplicity of $`F`$ in a basis polynomial were $`r<j`$, take its $`r`$th derivative in a variable in which $`F`$ is nonconstant. Modulo $`F`$ this derivative is $`r!`$ times the remaining quotient times the $`r`$th power of the corresponding first derivative of $`F`$. This product is nonzero modulo $`F`$ in characteristic zero, contradicting the definition of $`\mathcal H`$.

The factor $`F`$ is homogeneous because it divides a homogeneous polynomial. Each of its individual degrees is at least one. Thus $`V_j=0`$ for $`j>D`$, and for $`1\le j\le D`$ division by $`F^j`$ injects $`V_j`$ into a single homogeneous slice of the box with widths at most $`D-j`$. Its dimension is at most the central coefficient of $`(1+z+\cdots+z^{D-j})^k`$. This follows from symmetry and unimodality, preserved under convolution with a constant interval by differencing the sliding sums. The central coefficient for width $`d`$ is $`b_k d^{k-1}+O_k((d+1)^{k-2})`$ by inclusion-exclusion. Hence, also covering the empty-list case,

```math
J\le \frac{b_k}{k}D^k+O_k(D^{k-1}),\quad
  \frac{J}{Dn}\le\frac1k+O_k(D^{-1}),\quad
  \frac{w}{Dn}=\frac k2-\frac1{2b_k}+O_k(D^{-1}).
```

Using $`x>2\alpha`$, (4) contradicts (1) for sufficiently large fixed $`D`$. This proves the claim.

## 5. Passing to the cover

Take a member of $`\mathcal H`$ and split the columns by its irreducible factors over $`\mathbb Q`$. A factor missing some variable already yields the first type. For each irreducible factor $`F`$ using every variable choose $`H\in\mathcal H`$ not divisible by $`F`$ using the claim. On the columns of this piece $`F=H=0`$. For every coordinate eliminate that coordinate by the resultant of $`F,H`$ in this variable. It is nonzero by irreducibility and coprimality over the rational function field in the other coordinates. It vanishes at every projected column by the common finite root and is homogeneous by the homogeneity of the two inputs. If $`H`$ omits the eliminated variable, $`H`$ itself suffices. Any piece giving a nonzero constant equation is empty.

Finally, the integer factor and resultant bounds are polynomial in $`N`$. For the factors one may take primitive integral representatives by Gauss's lemma and then substitute $`R_i=t^{(D+1)^{i-1}}`$. This preserves every coefficient of each factor and the product since individual degrees are at most $`D`$. The univariate factor bound follows by bounding each root by one plus the coefficient maximum of the product and the factor's leading coefficient by that of the product. Resultants have bounded size determinants in the coefficients. This completes the proof.

All bounds apply simultaneously to arbitrary row tuples with the same uniform exponent bounds and fixed strict margin. Otherwise choose one failing tuple along a sequence of increasing $`N`$ and pass to a subsequence fixing the anchor exponent and bounded order sum as needed. The determinant size, order bound and coefficient bounds depend on the fixed parameters alone. In particular, the number of available columns never enters the degree or coefficient estimates.
