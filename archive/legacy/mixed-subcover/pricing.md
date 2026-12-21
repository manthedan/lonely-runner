# Global prices with the added indicator

[Statement and proof index](README.md)

## 1. The conditional law

Take the notation of [Setup](setup.md) and the remaining parameter range of [the preliminary bounds](edges.md). We have

```math
m\ge1,\quad t=r+g\ge5/9,\quad m+t\le2,\quad 0\le g\le3/5,
  \qquad s=1/5-b,\quad u=1/5-2b,\quad 0\le b\le1/10.
```

Write $`Y_*=T+e`$. Use [the return-pair pricing argument](../return-pairs/price.md) with structural endpoint count $`Y_*`$. We detail all changes to the prices and laws. Keep the same [certificate](../return-pairs/certificate.txt), [coefficient order](../return-pairs/schema.md), endpoint score $`S(x,y)`$, angular function $`J(y)`$ and displacement variables $`R=(H,B,C,D,E,F)`$ given by [the construction](edges.md#3-choosing-the-times) with $`ee'`$.

Append $`e`$ as the probability of one extra line as in [Last departures §1](impulses.md#1-required-deficit-bound). Retain $`e`$ in $`Z`$ even if the same sorted sequence could arise without an added one. Write $`\lambda,G_2,G_3,G_4`$ for the sums of first, second, third and fourth powers in the appended sequence. Write $`d=\mathbb E G_2=f+g`$. Thus $`0\le d\le t`$, so [the original parameter cover](../return-pairs/global.md#3-coverage) gives a box for $`(m,b,d,\Delta)`$ with $`\Delta=2-m-t`$.

With the reference $`t_0`$ and prices $`z=z(m,b)`$ in that box, put

```math
\begin{aligned}
  U&=(1,\lambda,\lambda^2-G_2,G_2,(\lambda-t_0)G_2-G_3,G_2^2-G_4),\\
  U_0&=(1,t,t^2-g^2,d,(t-t_0)d-g^2,d^2-g^2),\\
  U_1&=(1,1+r,2r+r^2,1+f,r-t_0+(1+r-t_0)f,2f+f^2).
\end{aligned}
```

Then $`\mathbb E U=U_0`$ and $`\mathbb E[eU]=gU_1`$ by the weighted pair identities in [Setup §2](setup.md#2-counts-and-conditioning). Indeed distinct products of powers of the original probabilities use their product of means, and cross terms with $`e`$ also factor. Pairing $`e`$ with itself is impossible, explaining the three subtractions $`g^2`$. Also $`\mathbb E[(X)_2Y_*]=m^2 t`$ by (5) and (7) there.

The conditional identities (11) in [the original prices](../return-pairs/price.md#1-moments) still hold given $`Z`$. In fact any three different lines are conditionally independent, the added indicator being known. The conditional first sparse moment given any two lines stays $`m`$, and its conditional factorial second moment given $`Z`$ stays $`m^2`$. The remaining requirements are precisely the deficit inequalities of [Last departures](impulses.md), using the cost $`I_h`$ in (19).

## 2. Angular and independent costs

Let $`c,\beta_\gamma`$ be the nonnegative prices in $`J`$ in [Return pairs §3](../return-pairs/price.md#3-limiting-angular-and-independent-costs). The changed angular and independent bound is

```math
\mathbb E J(Y_*)\le c\big((2\sigma)^3+3gr^2\big)
  +\frac{\pi^2}{12}r^2\sum_\gamma\beta_\gamma\gamma^3.
```

Indeed, at a finite merger in $`P`$ regard the added singleton as a point in a separate factor. It adds no pair in any one plane, with the convention of using size two when no plane has even two points. The [occupied-lines bound](../projective-tail/lines.md#1-occupied-lines) therefore uses only the structural winning mean from $`P`$. All triples consisting of this singleton and two distinct occupied lines are independent in the geometric sense of [the independent triple inequality](../projective-tail/README.md#4-independent-triples). Thus, in addition to the old bound by the raw mean cubed in $`P`$, their expected count is $`3\mathbb E[e(T)_2]=3gr^2`$ with the mean $`r`$ at this finite stage. This gives the displayed bound by exactly the argument of (14) in the original prices. Apply Fatou on exhausting the parts in $`P`$.

We can jointly replace $`2\sigma`$ by $`r`$ in this bound if using the upper bound $`U(m,t)`$ of [Edges §1](edges.md#1-an-upper-bound-on-the-one-dimensional-hit-probability) for the sparse cubic. Explicitly, writing $`\mathcal C=(X)_3`$, we have

```math
\mathbb E[\mathcal C+J(Y_*)]\le
  (2-t)^3-6(m-1)\Delta+c(r^3+3gr^2)
  +\frac{\pi^2}{12}r^2\sum_\gamma\beta_\gamma\gamma^3.
\tag{22}
```

To see this, (6) of [Setup](setup.md#2-counts-and-conditioning) uses the raw sparse mean $`w\le2-2\sigma-g`$. The derivative of $`w^3-6(m-1)(w-m)`$ is at least three for $`w\ge m\ge1`$. Hence increasing $`w`$ to $`2-t`$ costs at least $`3(2\sigma-r)`$ in that upper bound, and $`c((2\sigma)^3-r^3)\le3(2\sigma-r)`$ since $`2\sigma\le1`$ and $`0\le c\le1`$ in every certificate box.

## 3. An extra inequality for the active grid

Write $`\omega`$ for the vector of 38 prices on the displacement products, $`-w_*`$ for the nonpositive price on $`H+D=0`$, and $`w_h`$ for the nonnegative prices for the deficits. Keep $`a`$ for the signed coefficient of $`(X)_2Y_*`$. Define

```math
\Phi(x,y)=(x)_3-a(x)_2y+J(y)-S(x,y).
```

The original [integer checks](../return-pairs/integer.md) and [profile checks](../return-pairs/profiles.md) establish (16)–(17) in [Return pairs §4](../return-pairs/price.md#4-a-sufficient-collection-of-inequalities) with zero error. Applying them to the conditional law in §1 gives

```math
\mathbb E[\Phi(X,Y_*)\mid Z]+\sum_h w_h W_h\ge z\cdot U.
\tag{23}
```

These are pointwise inequalities in the conditional laws. The only conditional third moment in the proof whose integral might be infinite is used locally, as in the original argument.

For each box, the corresponding line of [active.txt](active.txt) consists of an unscaled count and that many vectors $`v`$ of length seven with entries scaled by $`10^8`$. For every such vector we verify

```math
\Phi(x,n+1)\ \ge\
v\cdot(1,x,(x)_2,n,(n)_2,xn,x(n)_2),\qquad x,n\in\mathbb Z_{\ge0}.
\tag{24}
```

On $`e=1`$ apply (24) at $`x=X,n=T`$, using (7) of [Setup](setup.md#2-counts-and-conditioning) and $`W_h=0`$. The resulting lower bound after integration over $`e=1`$ is $`g\,v\cdot B_1`$, where

```math
B_1=(1,m,m^2,r,r^2,mr,mr^2).
```

Consequently averaging (23) and taking the best bound on $`e=1`$ gives

```math
\mathbb E\Phi(X,Y_*)+\sum_h w_h I_h
  \ge z\cdot U_0+g\max\left(0,\ \max_v(v\cdot B_1-z\cdot U_1)\right),
\tag{25}
```

where we used (19).

For the verification of (24), [check_active.py](check_active.py) reads $`a,S,c,\beta_\gamma`$ from the original certificate in [the stated order](../return-pairs/schema.md#3-bases-and-constants). It takes $`0\le x\le16`$, $`1\le y=n+1\le48`$, using $`J(y)`$ for $`y<48`$ and the quadratic lower bound (15) of the original prices for $`y\ge48`$. Its hypothesis at 48 is checked. For each coordinate at its cap take every forward difference of total order at most three in the capped coordinates, including order zero. All must be nonnegative after subtracting the right side. This suffices by binomial expansion since the difference with the stated lower bound used in the tail is a polynomial of total degree at most three in those coordinates. Arithmetic is integral, with overall scale $`10^8\cdot 2\cdot200^2`$.

## 4. The resulting global inequality

Let $`P_*`$ be the vector in [the 38-term order](../return-pairs/schema.md#3-bases-and-constants), with each term given by (16) of [Edges §4](edges.md#4-the-smaller-structural-means). The unchanged deterministic endpoint inequality (13) of [Return pairs §2](../return-pairs/price.md#2-integral-prices-at-two-endpoints), averaged and using [the common-interval bound (17)](mesh.md), gives

```math
\mathbb E S(X,Y_*)\ge\omega\cdot P_*-w_* M_*.
```

Using $`\mathbb E[(X)_2Y_*]=m^2t`$, (22) and (25), we have proved that

```math
\begin{aligned}
  &z\cdot U_0+g\max\left(0,\ \max_v(v\cdot B_1-z\cdot U_1)\right)
    +a m^2 t+\omega\cdot P_*\\
  &\quad -w_* M_*-\sum_h w_h I_h
    -c(r^3+3gr^2)-\frac{9869605}{12000000}r^2\sum_\gamma\beta_\gamma\gamma^3\\
  &\quad -(2-t)^3+6(m-1)\Delta \ \le\ 0.
\end{aligned}
\tag{26}
```

Here $`\pi^2<9869605/10^6`$ is [the earlier rational bound](../return-pairs/global.md#2-the-strict-inequality). But the left side of (26) is **strictly positive** throughout the allowed domain in every box. The verification follows. This contradiction proves the theorem as explained in [the proof index](README.md#2-the-limit-case).

## 5. Verifying positivity

[check_transfer.cpp](check_transfer.cpp) reads the same 319 boxes and supplementary vectors. Its remaining task is arithmetic. In a box use the four intervals for $`(m,b,d,\Delta)`$, and put

```math
t=2-m-\Delta,\quad g\in[0,3/5],\quad q\in[0,1],\quad k=qg,
  \quad r=t-g,\quad f=d-g,\quad u_0=1/5-2b-k.
```

The new ranges include $`g=0`$, in which case $`k=0`$. It is enough to check

```math
9t\ge5,\quad t\ge d,\quad d\ge g,\quad g+k\le1,\quad
0\le u_0\le t-g.
```

Indeed $`k=\Pr(e=0,e'=1)\le1-g`$, and residual departures in $`P`$ have mean between zero and $`r`$.

After resolving the maxima and minimum by a choice of terms, the expression in (26) is polynomial of separate degrees at most $`(3,3,3,2,3,4)`$ in coordinate order $`(q,g,b,d,\Delta,m)`$. The checker constructs this polynomial by arithmetic on power coefficients on unit intervals, using [the interpolation](../return-pairs/schema.md#2-the-controls-in-each-box) for $`z`$ and checking the degree limits during conversion to Bernstein coefficients. The operation follows the displayed formula, with these conventions.

* Each candidate lower bound from the first maximum, including the zero bonus, gives one main polynomial. The two terms of $`-w_* M_*`$ give a maximum of two polynomials, of which either one is a lower bound.
* The subtracted impulse charges have negative sign. The common part

```math
-w_h b\big(k(1-b/2)Q+g(hb/2+u_0)\big)
```

is included in each main polynomial. For the rest use the **minimum** of the two coefficient arrays, coordinate by coordinate, after multiplying by $`-w_h b u_0`$. This is a lower bound since both competing polynomials then have at least these coefficients. This uses $`u_0\ge0`$ on the required domain.
* The mesh terms and the two competing terms of each impulse depend only on the first three coordinates. Repeating their controls on the other axes gives the six-dimensional controls. A cell passes if some single choice of main polynomial and of mesh term gives strictly positive summed lower controls at all indices, including the lesser impulse controls.

All arithmetic bounds in the global proof are directed at fixed scale $`10^{12}`$. Power coefficients are held in enclosing intervals. Product endpoints use the minimum and maximum of the four endpoint products with outward division by the scale. Since the variables are nonnegative, lower power coefficients suffice subsequently. The power $`x^k`$ has Bernstein controls $`\binom{i}{k}/\binom{n}{k}`$ at indices $`0\le i\le n`$, with zero for $`i<k`$. All denominators in this conversion divide 12. Hence we can convert on each axis using lower controls throughout and integer division rounded down.

If a cell has not passed, bisect an axis, using the midpoint Bernstein averaging rule of [the earlier global checker](../return-pairs/global.md#2-the-strict-inequality), always rounding lower controls down. Bounds on physical coordinate intervals in a subdivision are rounded outwards. Discard only cells for which these enclosures violate one of the listed necessary inequalities throughout. The choice of which axis to subdivide is a search heuristic. Both halves must pass or be discarded. Hitting any limit on search gives a failure.

The checker uses signed 64-bit stored coefficients and signed 128-bit intermediates. Each product of two stored coefficients fits the wider type. Conversion, averaging and comparison sums there use at most a fixed small multiple of the 64-bit range. Narrowing results in coefficient arithmetic is checked. The remaining arithmetic on physical domain bounds uses nonnegative coordinates at most twice the scale, with small integer multipliers. Search limits bound the recursion and the counters. There are no floating point tests.

The verification has 3,235 certified leaves and 951 discarded leaves, with depth at most 35. The minimum positive lower control is $`4024898/10^{12}`$.
