# Integer jets close to the radial direction

[Main results and proof index](README.md)

The [derivative determinant](../jet-height/second.md) uses derivatives of evaluation columns, which we call jets. At almost every weighted incidence we can use integer combinations of those jets with smaller size in the determinant. The main point is to project the directions only after establishing divisibility.

## 1. A restriction on the row labels

Start with the large family and initial deletions in [the weighted argument](../height-cap/main.md#1-reduction-to-a-large-family). We work throughout $`\mu>5/2`$, using the estimates (2) there as verified over this range in [the earlier frontier](../height-frontier/frontier.md#1-varying-the-number-of-rows). Write $`[v]`$ for the limiting exponent of $`|v|`$ on a family in simultaneous dyadic bands. With $`G=\gcd(x,y,z)`$, write $`X=x/G,Y=y/G,Z=z/G`$ and $`A=a,B=b,C=-c`$, so $`AX+BY=CZ`$. In particular the scaled weights $`g`$ are at most one, and at fixed anchor, gcd and column $`x,G,z`$ their sum over the rows $`y`$ with $`n\mid B`$ is at most $`N^{\alpha+o(1)}/n`$. The coefficients $`B,C`$ satisfy $`[B]=[C]=\alpha`$ and $`(B,C)=N^{o(1)}`$. Write

```math
g_i^*=(B_i,C_i),\qquad h_i=B_i C_i/g_i^*
```

at the entries of an ordered row tuple and a common column. These signed integers have exponent $`2\alpha`$. Given $`x,G,z`$ and any one value of $`h_i`$, the corresponding row weight is at most $`N^{o(1)}`$. Indeed $`|B_i|`$ is a divisor of $`|h_i|`$, hence has subpower many choices, and the opposite bound applies with $`n=|B_i|`$.

Take a fixed number $`K`$ of row positions. The total incidence weight, using the product of the entries $`g`$, is at least $`N^{2+K\alpha-o(1)}`$ by the power mean over $`x,G,z`$. We can restrict to incidences with the following property simultaneously for every subtuple of $`k\ge2`$ positions:

```math
\sum_{i=1}^k a_i h_i=0,\quad a_i\in\mathbb Z,\quad a\ne0
  \quad\Longrightarrow\quad
\|a\|_\infty \ge N^{\alpha/(k-1)-o(1)}.\tag{1}
```

To see this, fix a positive margin $`\epsilon<\alpha/(K-1)`$, a subtuple and a position $`j`$ of a nonzero $`a_j`$. Hold $`x,G,z`$ and all other row entries fixed. There are at most $`N^{\alpha-(k-1)\epsilon+o(1)}`$ choices for the other $`k-1`$ coefficients of a violation with margin $`\epsilon`$. Their sum $`S=\sum_{i\ne j}a_i h_i`$ is nonzero because $`a_jh_j\ne0`$. Thus $`a_j`$ divides $`S`$ and has only $`N^{o(1)}`$ choices, each fixing $`h_j`$. The preceding single-value bound makes the total weight of violations at most

```math
N^{2+(K-1)\alpha+\alpha-(k-1)\epsilon+o(1)}.
```

Here we used $`G\mid x`$ and the opposite bound with $`n=1`$ for the other row positions. Taking the margin to zero sufficiently slowly proves (1), keeping the stated incidence lower bound. Once the margin is fixed, the test on a subtuple depends only on its entries at the given column.

## 2. A lattice observation

Let $`h\in\mathbb Z^k\setminus\{0\}`$ satisfy (1) and let $`\pi`$ denote orthogonal projection onto $`h^\perp`$. Put $`\lambda=\alpha/(k-1)`$. There exist $`k-1`$ integer vectors $`v_1,\ldots,v_{k-1}`$ such that

```math
\pi v_1,\ldots,\pi v_{k-1}\text{ are independent},\qquad
\|\pi v_i\|\le N^{-\lambda+o(1)}.\tag{2}
```

Only the projected lengths are being bounded.

Indeed $`\Lambda=\pi\mathbb Z^k`$ is a lattice in $`h^\perp`$ because the projection matrix is rational, and its dual there is exactly $`\mathbb Z^k\cap h^\perp`$. The shortest nonzero dual vector has length at least $`N^{\lambda-o(1)}`$ by (1). Choose a basis of $`\Lambda`$ successively by taking a shortest nonzero vector in the projection orthogonal to the preceding basis vectors and then lifting it. This is possible at every step. A shortest vector is primitive, can be completed to a lattice basis by the integer Euclidean algorithm, and projecting the remaining basis vectors gives a basis in the next quotient. Let $`b_i^*`$ denote the successive orthogonal vectors and $`b_i`$ their lifts in $`\Lambda`$. By subtracting earlier basis vectors in reverse order, we can ensure that in $`b_i=b_i^*+\sum_{j<i}c_{ij}b_j^*`$ all $`|c_{ij}|\le1/2`$.

We have $`\|b_i^*\|^2\ge(3/4)\|b_{i-1}^*\|^2`$ for $`i>1`$, since $`b_i^*+c_{i,i-1}b_{i-1}^*`$ was a nonzero candidate when $`b_{i-1}^*`$ was chosen. The vector $`b_{k-1}^*/\|b_{k-1}^*\|^2`$ belongs to the dual, so $`\|b_{k-1}^*\|\le N^{-\lambda+o(1)}`$. As $`k`$ is fixed, all the $`b_i^*`$ and all the $`b_i`$ satisfy the same upper bound. Lift the $`b_i`$ to integer vectors $`v_i`$ to obtain (2).

## 3. Using these directions in the determinant

Use the notation of [the derivative determinant](../jet-height/second.md). In this calculation $`x=\mu+u`$ denotes the combined exponent of height and modulus, with $`[P]=u`$. We use $`D`$ for its even degree parameter. The monomial slice

```math
\mathcal E=\{e\in\{0,\ldots,D\}^k:\textstyle\sum_i e_i=m\},\qquad
m=kD/2,\quad n=|\mathcal E|,\quad w=mn-\big((D+1)^k-n\big)/2
```

has $`n`$ monomials in the slopes $`R_i=B_i/C_i`$. At a fixed choice of $`k`$ rows take **only** common columns satisfying (1) for these rows. Any further restriction, such as a projective class modulo $`P`$, is also allowed. For this collection write $`V_j`$ for the spaces of row polynomials vanishing to order at least $`j`$ and $`J=\sum_{j\ge1}\dim V_j`$ as there. We claim the stronger inequality

```math
\boxed{\displaystyle
  x w\le kDn\alpha+\left(x-2\alpha-\frac{\alpha}{k-1}\right)J.}\tag{3}
```

At one original column let $`\mathcal T(t)`$ be the polynomial vector generating the coefficient columns $`T_a`$ of [Section 2](../jet-height/second.md#2-an-integer-perturbation). For $`j\ge1`$ use the $`j`$th differential

```math
T[v_1,\ldots,v_j]=
  \partial_{v_1}\cdots\partial_{v_j}\mathcal T(0).
```

This is multilinear, and is an integer combination of the $`T_a`$ with $`|a|=j`$ for integer directions. Standard basis directions with repetitions give the original order-$`j`$ columns up to factorials. Keep the order-zero column unchanged.

**Radial dependence.** At this one original column, any $`T[h,v_2,\ldots,v_j]`$ belongs to the real span of the columns of orders less than $`j`$. Take any linear functional annihilating that span, corresponding to a homogeneous polynomial $`F`$ of degree $`m`$ in the $`k`$ slopes. Then $`F`$ vanishes to order at least $`j`$ at $`R=(B_i/C_i)_i`$ by the invertible local substitution of [the multiplicity argument](../jet-height/second.md#4-multiplicities-at-the-original-columns). The paired generating polynomial is

```math
\prod_i \widetilde C_i(t_i)^D\,
F\big((\widetilde B_i(t_i)/\widetilde C_i(t_i))_i\big).
```

Its $`j`$th differential uses only the constant value of the prefactor and the $`j`$th differential of $`F`$ applied to the first derivatives of the slope map. Every term involving a lower derivative of $`F`$ vanishes. From $`B'_i C_i-B_i C'_i=g_i^*XP`$, the derivative of this map in direction $`h`$ is

```math
\left(h_i\frac{g_i^*XP}{C_i^2}\right)_i=XP R.
```

By homogeneity, contracting the $`j`$th differential of $`F`$ with $`R`$ gives $`m-j+1`$ times the $`(j-1)`$st differential, which vanishes. This follows by differentiating Euler's identity $`\sum_i R_i\partial_i F=mF`$. Thus every annihilating functional vanishes on the indicated column, proving the dependence.

**Selecting and estimating the determinant.** Independently at each original column, take all differentials with directions from the $`k-1`$ integer vectors in (2), allowing repetitions. Together with $`h`$ these vectors span $`\mathbb R^k`$. The radial dependence implies inductively that at every order the span through that order is unchanged from the original columns. Greedy selection therefore gives an integer determinant with the same total order $`J`$ as in [the derivative argument](../jet-height/second.md#4-multiplicities-at-the-original-columns). Since it uses integer combinations of the original jets at each column, its nonzero determinant has the same lower bound $`X^wP^wN^{-o(1)}`$ by divisibility. In this comparison, the subpower loss depends only on the gcds at the bounded number of chosen original entries.

For the real upper estimate, replace every direction $`v`$ by $`\pi v`$. The difference in any column of order $`j`$ lies in the span of lower-order columns, hence in the span of selected earlier columns by greediness. These replacements preserve the determinant. Each resulting column is a real combination of the initial order-$`j`$ jets $`T_a`$ with all coefficients at most $`N^{-j\lambda+o(1)}`$ by multilinearity and (2). Expand the determinant in those jets. By [the real bound](../jet-height/second.md#3-bounds-on-any-determinant-of-coefficient-vectors), with $`\xi=[X]`$, every determinant in the expansion has upper exponent

```math
kDn\alpha+(x-2\alpha)J-w(\mu-\xi).
```

There are boundedly many terms, and their coefficients together save $`\lambda J`$ in the exponent. Comparison proves (3).

The small directions need not enter any bound for coefficients of equations. The spaces $`V_j`$ are identical to those computed from the original, polynomially bounded jets.

## 4. Consequences

Since $`x>5/2`$ and $`\alpha\le1`$, the coefficient of $`J`$ in (3) is positive for $`k\ge4`$. Thus all the multiplicity arguments apply with the revised cost. In [the derivative determinant](../jet-height/second.md#1-the-statement) replace $`\sigma_k`$ by

```math
\sigma_k=\frac{k-(2+1/(k-1))/k}{k/2-1/(2b_k)-1/k}.
```

Here $`b_k`$ is the central coefficient constant, with the factorial as in the derivative determinant. Indeed if all vanishing equations in its derivative list share one irreducible factor involving every position, then $`J/(Dn)\le1/k+O_k(1/D)`$, a bound also true if that list is empty. Using $`w/(Dn)=k/2-1/(2b_k)+O_k(1/D)`$ in (3) gives a contradiction when $`x>\sigma_k\alpha`$ and the fixed even degree parameter is sufficiently large. The remaining factoring and projection steps are unchanged.

Thus when $`x>\sigma_k\alpha`$, the common columns satisfying the local tests in their specified projective class are covered by a bounded list of homogeneous equations, each involving at most $`k-1`$ positions. The degrees are bounded and the integer coefficients are of polynomial height. The values needed for [the row comparison](nine.md) are

```math
\sigma_6=\frac{1859}{635},\qquad
\sigma_7=\frac{236321}{84021},\qquad
\sigma_8=\frac{65383}{23947}.
```

In every application impose (1) on all subtuples of the initial incidence before constructing lists. A local list uses all common columns in the given class passing the tests for its own positions and their subsets. The list therefore depends only on the stated labels and class, and every globally retained incidence is included. In particular, the [two-omission argument](compatible.md) can apply (3) on both the full tuple and every subtuple of one fewer position.
