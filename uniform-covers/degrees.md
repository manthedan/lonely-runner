# Defining degrees growing with the height

[Main results and proof index](README.md)

## 1. An explicit exponent

Put $`A_m=m(m+1)/2`$. In [the main theorem](README.md#1-main-theorem) under (F), one may allow arbitrary defining degrees $`D\ge1`$ with the bound

```math
O_{n,\epsilon}(D^{A_n} H^\epsilon). \tag{1}
```

This applies to the number of pieces in the cover and hence to the number of distinct images outside the exceptional union. The bounds for individual pieces are those of the fixed-degree theorem with inputs depending only on $`n,\epsilon`$. In particular for $`n\ge1`$ one can retain $`O_{n,\epsilon}(H^\epsilon)`$ throughout if

```math
D\le H^{\epsilon/(2A_n)},
```

by applying (1) with $`\epsilon/2`$. No bound on the coefficient heights is required.

We use the following unconditional reduction. Fix $`n,B`$ and $`\eta>0`$. Let $`Z\subseteq\mathbb P^n_{\mathbb C}`$ be irreducible of dimension $`m`$ and degree at most $`B`$. Let $`W\subseteq Z`$ be cut out on $`Z`$ by homogeneous forms of degrees at most $`D`$. All rational points of $`W`$ of height at most $`H`$ are covered by

```math
O_{n,B,\eta}(D^{A_m}H^\eta) \tag{2}
```

irreducible closed subvarieties of $`W`$, each of degree bounded solely in terms of $`n,B,\eta`$. Degrees here are geometric projective degrees. The pieces in (2) need not be defined over $`\mathbb Q`$.

For (1) start with $`Z=\mathbb P^n`$ and $`\eta=\epsilon/2`$. Use [projection to hypersurfaces](../field-lifts/abelian.md#1-statement) to bound the defining degrees of the pieces of (2). Apply the main theorem at exponent $`\epsilon/2`$ on each piece, restricting the given morphism when counting images. Its target and exceptional union are unchanged. The resulting covers map into $`W`$ and retain their isomorphism opens on the respective pieces.

## 2. A determinant estimate with varying degree

Here is the needed form of the $`p`$-adic determinant method. For related estimates with polynomial degree dependence see [Castryck, Cluckers, Dittmann and Nguyen](https://arxiv.org/abs/1904.13109). Fix an integer $`d\ge1`$ and constants $`c\ge1`$, $`\tau>0`$. Consider rational points in $`\mathbb P^d`$ of height at most $`cH`$ lying on one nonzero complex homogeneous equation of degree at most $`cD`$. They are covered by

```math
O_{d,c,\tau}(D^d H^{d\tau}) \tag{3}
```

proper hypersurfaces of bounded degree, with the bound depending only on $`d,c,\tau`$.

The case $`d=1`$ follows by counting roots. We can assume $`H`$ large, $`D\le H^{d+1}`$, and the set nonempty. For bounded $`H`$ or larger $`D`$ one hyperplane through each point suffices by counting primitive coordinates. Work separately on each of the $`d+1`$ affine charts. Write the affine coordinates as $`t_i=a_i/q`$ with $`a_i,q`$ integral of absolute value at most $`cH`$ and $`q\ne0`$. Take $`L=\lceil cD\rceil`$.

We first find a nonzero integer polynomial $`F`$ vanishing at these points with

```math
\deg F\le2L,\qquad
\log\|F\|_\infty\ll_{d,c} L\log H. \tag{4}
```

Use the matrix of evaluations of the $`h=\binom{d+2L}{d}`$ monomials of total degree at most $`2L`$, multiplying each row by $`q^{2L}`$. Its kernel over $`\mathbb C`$ contains all multiples of the original dehomogenized equation by polynomials of degree at most $`L`$. Thus the integer matrix has rank $`r`$ with

```math
h-r\ge\binom{d+L}{d}\ge2^{-d}h.
```

Keep $`r`$ independent rows. Vectors of integers in $`[0,U]^h`$ have at most $`(3hU(cH)^{2L})^r`$ possible images for $`U\ge1`$. Taking $`U`$ to be the ceiling of $`(3h(cH)^{2L})^{2^d}`$ gives a collision by the rank bound. A nonzero difference gives (4).

At each point let $`l`$ be the least order of a nonzero derivative of $`F`$ there, so $`1\le l\le2L`$. Choose one such derivative. After multiplying its value by $`q^{2L}`$ the result is a nonzero integer of logarithmic size $`O_{d,c}(L\log H)`$, using (4) and $`\log L\ll_{d,c}\log H`$ for the derivative factors. Call a prime good for this point if it divides neither this integer nor $`q`$.

Choose a bounded number of primes $`p`$ in $`[D H^\tau,2D H^\tau]`$ so that every point has at least one good prime among them. Indeed the prime number theorem and the logarithmic size bound show that the bad fraction for each point is $`O_{d,c,\tau}(H^{-\tau}\log H)`$. Since there are $`O_{d,c}(H^{d+1})`$ points, a fixed number of independent choices suffices by a union bound.

For each chosen prime group the points for which it is good by the residue of $`t=(t_1,\ldots,t_d)`$ modulo $`p`$. Within such a class $`l`$ is the least order of a derivative nonzero modulo $`p`$, hence is common to the class. Choose one multi-index $`\alpha`$ of order $`l`$ whose derivative is nonzero there modulo $`p`$ and one $`i`$ with $`\alpha_i>0`$. Then

```math
G=\partial^{\alpha-e_i}F
```

vanishes **exactly** at every point in the class and $`\partial_iG`$ is a unit modulo $`p`$ there. This gives a single equation per class even at singular points of $`F`$.

Take all $`h_0=\binom{d+J}{d}`$ monomials through degree $`J`$, where $`J`$ will be fixed independently of $`D,H`$. On any $`h_0`$ points of the class their evaluation determinant has $`p`$-adic valuation at least

```math
c_d h_0^{\,1+1/(d-1)} \tag{5}
```

for $`J`$ sufficiently large, with $`c_d>0`$. Indeed around the first point, increments in the $`d-1`$ coordinates other than $`i`$ determine the remaining increment by an integral $`p`$-adic power series. Equate successive degrees in $`G=0`$ using the unit derivative. The series converges on increments divisible by $`p`$, and the root in the given residue is unique by taking a difference. Expand the evaluation vectors by monomials in these increments. A nonzero determinant term uses $`h_0`$ distinct monomials because repeated ones contribute proportional vectors. There are $`O_d((1+j)^{d-1})`$ through degree $`j`$. Summing the smallest possible degrees gives (5). The expansion may equally be truncated modulo each power of $`p`$.

Clearing each row by $`q^J`$ preserves (5) and gives an integer of absolute value at most $`h_0!(cH)^{Jh_0}`$. Choose $`J`$ so large that

```math
\tau c_d h_0^{1/(d-1)}>2J,
```

possible since $`h_0`$ grows as $`J^d`$ up to constants. As $`p\ge H^\tau`$, the integer vanishes for all sufficiently large $`H`$. Thus the class satisfies one nonzero polynomial of degree at most $`J`$, also if it has fewer than $`h_0`$ points. Homogenize and count at most $`p^d`$ classes per chosen prime. This proves (3).

## 3. Projection and iteration

We prove (2) by induction, taking a common $`\tau=\eta/A_n`$ when $`n\ge1`$. The cases $`Z\subseteq W`$ and $`m=0`$ are immediate. Otherwise choose one defining equation $`f`$ of $`W`$ of degree at most $`D`$ that does not vanish identically on $`Z`$.

There is a linear projection $`\pi:Z\to\mathbb P^m`$ defined everywhere and finite, given by $`m+1`$ linear forms with integer coefficients bounded in terms of $`n,B`$. Indeed choose the forms successively so each cuts properly every component of the preceding section, starting with $`Z`$. Their total degree is at most $`B`$ by Bézout, so at most $`B`$ proper linear conditions on the next form need to be avoided. This is possible on the coefficient grid $`\{0,\ldots,B\}^{n+1}`$, since one hyperplane takes at most a $`1/(B+1)`$ fraction of it. After $`m+1`$ cuts the common zero set on $`Z`$ is empty. On a fiber at least one of the forms never vanishes, so no fiber has positive dimension. Projectivity gives finiteness, and dimension then gives surjectivity. The height of each projected rational point is $`O_{n,B}(H)`$ by the integral coefficient bound.

If the section $`Z\cap\{f=0\}`$ is nonempty, its components have dimension $`m-1`$ and sum of degrees at most $`BD`$. Each projects onto a hypersurface of degree at most the degree of that component. Indeed pull back a general complementary linear section through the finite map, obtaining linear cuts and at least one point above each image point in the section. The product of the image equations therefore gives an equation of degree at most $`BD`$ on all projected labels. Apply (3) with $`d=m`$ and $`c`$ depending only on $`n,B`$.

Pull the resulting hypersurfaces back to $`Z`$. Each cuts properly by surjectivity. The components now have dimension $`m-1`$ and bounded total degree per hypersurface by Bézout. Retain the original defining equations for the next restriction on each component. The labels at every step are still the original rational points of height at most $`H`$. In particular the next projection can again be chosen with bounded coefficients, even though the equations of the intermediate components can have arbitrarily large coefficients.

At a stage of dimension $`d`$ the number of children per component is $`O(D^d H^{d\tau})`$, with constants depending only on $`n`$, the current degree bound and $`\tau`$. All successive degree bounds thus depend only on $`n,B,\eta`$, since there are at most $`m`$ stages. Summation of $`d`$ from 1 to $`m`$ gives $`A_m`$ and $`A_m\tau\le\eta`$, proving (2).

## 4. A common number field

In [the common-field corollary](fields.md#1-uniformity-in-the-field) one can likewise replace the bound by

```math
O_{n,b,\epsilon}(D^{A_{nb}} H^\epsilon).
```

Indeed for a finite list take the ordered-conjugate embedding there, with $`r\le b`$ embeddings. Start (2) on the linear image of the entire Segre product $`(\mathbb P^n)^r`$, of dimension $`nr`$ and degree bounded in terms of $`n,b`$. On it the first-factor equations have degree at most $`D`$ by the slice construction. Use the rational height bound $`O_b(H^{b+b^3})`$, taking $`\eta=\epsilon/(2(b+b^3))`$. The resulting pieces have bounded degree. Apply the fixed-degree rational theorem with the same exponent on each piece, using the original morphism after projection to the first factor. This proves the bound since $`A_{nr}\le A_{nb}`$.

## 5. A finite check

[The accompanying calculation](check_degrees.py) uses two intersecting graphs of multiplicities two and three in each of dimensions two and three. It finds residue classes mixing exact multiplicities before filtering, verifies that every retained class has a common active derivative, and checks the determinant divisibility from (5) with the exact sum of the smallest distinct monomial degrees.
