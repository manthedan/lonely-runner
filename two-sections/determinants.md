# Two determinants on the same square

[Main results and proof index](README.md)

Use [the common rows](rows.md) in the square of side $`O(T)`$.

## 1. A bound with two divisors

Use a fixed symmetric set $`S`$ of $`m`$ different nonnegative integer pairs $`(i,j)`$, symmetric under exchanging coordinates. Let

```math
\begin{aligned}
  c&=\min_{S}(i+j), & B&=\sum_S(i+j),\\
  n_j&=\#\{i:(i,j)\in S\}, & L&=2\sum_j\binom{n_j}{2}.
\end{aligned}
```

For any $`m`$ of the rows consider the determinant $`\Delta`$ with columns $`U_1^i U_2^j`$. Each row is divisible by $`x^c`$.

As a formal polynomial in $`R_1,R_2,y_1,y_2`$ and the coordinate displacements of the rows, $`\Delta`$ is divisible by $`(y_1 y_2)^{L/2}`$. To see the $`y_1`$ order, expand only the $`U_1`$ powers by the binomial theorem. At fixed $`j`$, the exponents selected for $`w_1`$ must be distinct since equal exponents give identical columns after scalar factors are removed. Their sum is at least $`\binom{n_j}2`$. Expanding in the other order gives the $`y_2`$ assertion. In particular the product divides the determinant after specialization even when the two moduli have common factors.

In the full expansion discard the coefficients that vanish identically by this argument. Each remaining term has displacement columns $`w_1^k w_2^l`$ with $`k\le i,l\le j`$, and at least $`L/2`$ total powers in each coordinate. Use a bound

```math
|\det(w_1^k w_2^l)|\ll_S F T^{\sum(k+l)}.
```

We may always use $`F=1`$. In the second application we save a power on $`F`$.

If nonzero the determinant now satisfies

```math
D^{cm}(y_1 y_2)^{L/2}\lesssim |\Delta|
  \lesssim (y_1 y_2)^{L/2}(DH)^{B-L} T^L F. \tag{7}
```

Indeed the factors $`\prod_x x^c`$ have only subpower gcd with the modulus factor by (5) since $`m`$ is fixed. In the upper bound each additional $`y_i`$ paired with a displacement scale costs at most $`\lesssim D T\le D H`$, and each remaining $`R_i`$ costs $`\lesssim D H`$.

## 2. A curve of bounded degree

Take a fixed sufficiently large multiple $`M`$ of three and put

```math
c=2M/3,\qquad S=\{(i,j):0\le i,j\le M,\ i+j\ge c\}.
```

Then

```math
(B,L,cm)=(73,53,42)M^3/81+O(M^2).
```

For instance $`m=(M+1)^2-\binom{c+1}2`$, $`B=M(M+1)^2-\sum_{j<c}j(j+1)`$ and $`n_j=M+1-\max(0,c-j)`$.

With $`F=1`$, (7) would imply

```math
(cm+L-B)\xi+Ls/2\le B\alpha.
```

The coefficient of $`\xi`$ is positive and $`\xi\ge\mu`$, so (6) contradicts this inequality for sufficiently large fixed $`M`$. Hence all such minors vanish and all rows lie on the zero set of one nonzero polynomial in $`w_1,w_2`$ of bounded degree. Indeed a dependence in the columns gives a nonzero polynomial in the $`U_i`$, and each change $`U_i=R_i+y_i w_i`$ is invertible.

## 3. Divided differences on an arc

Fix a sufficiently small $`\epsilon>0`$. There are $`\gtrsim n^\epsilon`$ rows such that for any six of them we can use

```math
F=n^{-15(1-\epsilon)} \tag{8}
```

for any fixed bounded exponents in §1. We include the details to keep the estimate uniform in the coefficients of the curve.

The portion of the curve in the square is covered, apart from a bounded number of vertical lines and points, by boundedly many smooth graphs $`w_2=f(w_1)`$ on bounded intervals, with $`|f|\ll T`$ and each of the derivatives through order five monotone. Here and below constants can depend on $`M`$. To verify this, factor the polynomial over the reals and work on one irreducible factor $`Q`$ involving $`w_2`$. Use an enclosing rectangle with horizontal sides avoiding line components. Cut the first coordinate at the zeros of the leading coefficient in $`w_2`$ and of the resultant in $`w_2`$ of $`Q,Q_{w_2}`$, and where the curve meets the horizontal sides. For derivatives of orders one through six, implicit differentiation expresses each as a quotient with polynomial numerator and denominator a power of $`Q_{w_2}`$. For each numerator not divisible by $`Q`$, cut also at zeros of its resultant with $`Q`$. The nonzero univariate polynomials used here have bounded degrees. Between cuts the real roots in the rectangle are simple and give smooth graphs by ordering them and using the implicit function theorem. The derivatives have fixed signs or vanish identically. Cut abscissae, including rectangle ends, cost boundedly many rows by distinctness of first coordinates.

On such an interval separate the two halves and group points dyadically by distance to the nearer endpoint, discarding distances less than one, which again cost boundedly many rows. On a piece with distances between $`A`$ and $`2A`$, for $`1\le j\le5`$ we have

```math
|f^{(j)}(u)|\ll T A^{-j}.
```

Indeed take the length $`A/2`$ interval on the side of $`u`$ where $`|f^{(j)}|`$ is at least its value at $`u`$. The order $`j`$ divided difference at $`j+1`$ equally spaced points of this interval has size $`O(T A^{-j})`$, and equals a value of the derivative divided by $`j!`$. This also works on a one-sided limit by continuity.

There are only $`O(\log N)`$ pieces. On one holding $`\gtrsim n`$ rows, normalize the abscissa by translating and dividing by $`A`$. Then the functions $`w_1^k w_2^l/T^{k+l}`$ and their first five derivatives in this parameter are bounded. Take a subinterval of normalized length at most $`n^{-1+\epsilon}`$ with $`\gtrsim n^\epsilon`$ rows. For six distinct parameters there, dividing the determinant of function values by the Vandermonde product gives the determinant of successive divided differences of orders zero through five. This follows by the triangular row operations expressing the divided difference at the first $`j+1`$ parameters as a linear combination of those rows. Every entry is bounded by the derivative bounds and the mean value theorem for divided differences. The fifteen factors in the Vandermonde product give (8).

## 4. A relation with six terms

Now take

```math
S=\{(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)\}.
```

This gives $`m=6,c=2,B=16,L=8`$. Apply (7) on the rows of §3 with (8). A nonzero determinant would give

```math
4\mu\le4\xi\le16\alpha-4s-15(1-\epsilon)(\delta-s)
  =15-14\alpha+11s+15\epsilon(\delta-s).
```

This is impossible by (6) if $`\epsilon`$ is small enough. Thus we have a relation

```math
A U_1^2+B_0 U_1 U_2+C U_2^2
  +D_0 U_1^2 U_2+E U_1 U_2^2+F_0 U_1^2 U_2^2=0 \tag{9}
```

on polynomially many rows, with integer coefficients not all zero of polynomial size. Indeed use a maximal nonsingular minor of order at most five to solve for a dependence and clear its determinant. Dividing by $`U_1^2 U_2^2`$ shows why a conic in the reciprocals occurs.
