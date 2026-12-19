# Rational checks for all parameters

[Statement and proof index](README.md)

## 1. The two short checks

The [short-check script](check_small.py) uses the polynomial arithmetic of [the shortened-interval replay](../raw-common/check.py), with [its exact comparisons](../raw-common/checks.md#4-arithmetic). In [the large-indicator estimate](small.md#1-bounding-the-indicator) take, over the closed unit cube in four coordinates,

```math
\ell=2x/5,\quad r=2\ell y,\quad
a=1-\ell y+\ell(1-y)z,\quad t=\ell(1-y)(1-z)u.
```

This covers the range by (5) and $`a+r+t\le1+\ell`$. Use

```math
D/\ell=-y+(1-y)(z+(1-z)u)+2\ell y^2.
```

The test requires at least one strictly positive expression, omitting the face $`x=0`$. For the second check we use [the same local inequalities](../raw-common/checks.md#2-two-uses-of-the-same-local-inequality) and their global Bernstein verification at shortening $`3/20`$ on the two additional mean ranges $`[47/50,1]`$ and $`[1,21/20]`$. They need only the same assumptions as in that verification, supplied in [the small-mean proof](small.md#2-paying-for-omitted-labels).

## 2. The parameter boxes

The [main script](check.py) verifies (9), (10) and the strict reverse of (11) of [the comparison](comparison.md) from a [finite table](certificate.txt). The coefficients were found by linear optimization. Their verification uses just integer and rational arithmetic.

Use the seven consecutive intervals in the first row below. The second row gives lower bounds on $`a`$ at their endpoints, in units of $`10^{-4}`$.

```math
\begin{array}{c|rrrrrrrr}
  r&3/20&1/5&1/4&3/8&1/2&2/3&1&9/5\\
  \hline
  10^4 a_{\min}&9800&9656&9478&8887&8090&6666&5000&1000
\end{array}
```

Interpolate these lower bounds linearly in $`r`$. Indeed up through $`2/3`$ the condition $`(1-a)(a+r)\le r^2`$ implies

```math
a\ge\frac{1-r+\sqrt{1+2r-3r^2}}2
```

by $`a>0`$. This expression is concave and the endpoint lower bounds are checked by substitution. From $`2/3`$ on we use $`a\ge1-r/2`$. Use $`l=11/20,11/20,7/20,0,0,0,0`$ respectively on the seven intervals.

Number those intervals by $`k=0,\ldots,6`$. Up through $`r=1`$, assign box $`i=2k`$ to $`a_{\min}(r)\le a\le1`$, and box $`i=2k+1`$ to $`1\le a\le2-r-l`$. For $`1\le r\le9/5`$ use the single box $`i=12`$ with $`a_{\min}(r)\le a\le2-r`$. Use coordinates increasing linearly first in $`r`$, then in $`a`$ between its varying endpoints. Halve the second coordinate interval for $`i=1,7`$, and the first for $`i=12`$. In each half or undivided box rescale the coordinates to the unit square $`(x,y)`$. Both $`r,a`$ are now separately affine in the two coordinates, as is $`q=2(a-1)_+`$.

There are sixteen entries. Each begins with $`i`$ and the half index $`j=0,1`$ in increasing order, using $`j=0`$ for an undivided box. The next line gives the four corner values of $`z_0`$, then those of $`z_1`$, both in order $`(0,0),(0,1),(1,0),(1,1)`$. Use bilinear interpolation on the rescaled unit square. The same line ends with $`\theta,\beta,\gamma,\alpha`$ in this order. The next eight lines give vectors $`v`$ for consecutive ranges of $`\lambda`$ with endpoints

```math
0,\ \tfrac12,\ \tfrac34,\ 1,\ \tfrac32,\ 2,\ 3,\ 6,\ 12.
```

All coefficients in each entry have the same positive scale factor, immaterial to the signs. The script checks the nonnegativity of the four costs, $`\gamma\le3\alpha`$ and the restriction that $`\theta>0`$ is used only for $`r\ge3/8`$.

## 3. Integer states

For the first inequality in (10) test all allowed triples of integers from zero through six. Form $`v\cdot M+\theta J-C`$. Test that it and all its forward differences of total order at most three, taken only in coordinates already at six, are nonpositive. Further increases of those coordinates preserve the indicator $`J`$, so this is a polynomial of total degree at most three in their increments. Expansion in products of binomial coefficients using the tested forward differences gives nonpositivity on every allowed triple. The script collects identical coefficient rows before testing.

## 4. Local and global comparisons

For the second inequality in (10) the script checks that the last entry of $`v`$ is nonpositive. Therefore we may replace $`E`$ by $`D\min(1,\lambda)`$ since every line probability is at most $`\min(1,\lambda)`$. The resulting expression $`v\cdot U-z_0-z_1\lambda`$ is affine in $`D`$ and it suffices to check

```math
D=0,\qquad D=\min(\lambda,\lambda^2).
```

Each resulting polynomial has separate degrees at most $`2,2,3`$ in $`x,y,\lambda`$ on that interval. The script checks nonnegative Bernstein coefficients after linear rescaling. It applies the first two transformations to the four coefficients on $`1,\lambda,F,H`$ before the substitution, which commutes with these linear transformations.

For (9) and the four signs in (11) use degrees at most $`3,3`$ in $`x,y`$. Indeed at the endpoints $`t=0,p`$ the factor $`gt`$ vanishes. Use nonnegative Bernstein coefficients on the two differences in (9), and strictly positive ones on the four right sides of (11).

For completeness the quadratic transformation on values $`u,v,w`$ at $`0,1/2,1`$ gives

```math
(2u,4v-u-w,2w).
```

The cubic transformation on values $`u,v,w,z`$ at $`0,1/3,2/3,1`$ gives

```math
(6u,-5u+18v-9w+2z,2u-9v+18w-5z,6z).
```

These are respectively two and six times the coefficients in the Bernstein basis $`\binom{n}{j}x^j(1-x)^{n-j}`$ by substitution. That basis is nonnegative and sums to one, so the signs suffice also after taking products across coordinates.
