# A $`17/36`$ outside fraction from joint hits

[Main results and proof index](README.md)

Use the setting of [Small near groups](variance.md), with its condition (2) and the bound of $`o(N)`$ on each group in (1). If at most $`(17/36+o(1))N`$ speeds are outside, the measure of times missed by all the tests is bounded below away from zero.

This uses [the transformed profiles](profiles.md), in particular the joint hit estimate used there. Only the core groups need the individual size bound.

## 1. Normalization and cost

Suppose along a subsequence that the missed measure tends to zero. Use the preparation and notation $`n,c,\beta,Y_i`$ of [Small near groups §1](variance.md#1-the-two-counts), and $`B=1-\rho`$ and the heavy center set $`\mathcal B`$ of [the profile estimates](profiles.md). We have

```math
c+\beta\le2,\qquad B\ge1-\beta,\qquad
\beta\le b+o(1),\qquad b=\frac{17}{18}.
```

For each heavy center in direction $`i`$ set $`z_{ij}=\phi_B(w_{ij})/B`$ and let

```math
Z_i=(1-Y_i)\sum_j z_{ij},\qquad Z=\sum_i Z_i,\qquad
s=\mathbb E Z,\qquad v=\mathbb E\sum_{ij}z_{ij}^2.
```

In particular $`v`$ includes the unmasked weights. The profile estimates give

```math
\mathbb E[\mathbf1_{n=0}(1-Z)_+]=o(1),\qquad
\operatorname{Var} Z\le v+o(1). \tag{1}
```

For $`0\le w\le1`$ write $`z=\phi_B(w)/B`$, $`K=2-4B/3`$. The key individual cost estimate is

```math
-\log(1-w)\ \ge\ Bz+\frac{B^2}{K}z^2. \tag{2}
```

By monotonicity it suffices to consider $`0<w\le B`$ and $`w<1`$. The power series gives $`-\log(1-w)\ge w+w^2/(2-4w/3)`$, since $`1/(j+2)\ge (2/3)^j/2`$ for $`j\ge0`$. Put $`t=w/B`$. Subtract the right side of (2) from this lower bound, and multiply by $`K/w^2`$. The result is

```math
(1-t)\left(K+2w-w^2(1-t)-\frac{4B}{6-4w}\right)
\ \ge\ (1-t)\left(K+\frac74 w-\frac{4B}{6-4w}\right),
```

since $`w(1-t)\le1/4`$. The last bracket is concave in $`w`$ on $`[0,B]`$. Its value at zero is $`2-2B`$ and at $`B`$ is at least $`2+5B/12-2B`$. This proves (2).

Take subsequential limits of $`s,v,B,c,\beta`$, using the same symbols. Summing (2) and applying the profile cost inequality gives

```math
Bs+\frac{B^2}{K}v\le \beta-\rho=B-(1-\beta).
```

Thus $`s\le \beta`$ since $`B\le1`$. With $`d=\max(1-b,c-1)\le1-\beta`$ we have

```math
v\le (2/B-4/3)(1-s-d/B)
  \le V(s,c):=\frac{(1-s-2d/3)^2}{2d}. \tag{3}
```

The last bound is the maximum of a concave quadratic in $`1/B`$.

## 2. Mixed moments

We may assume $`\beta\ge9/10`$ by the proof of [Small near groups](variance.md), which uses only the resulting upper bound on $`\beta`$. Its mixed moment proof applies with $`Z`$ in place of $`F`$. Indeed $`Z_i`$ is supported off $`Y_i`$, has polynomially bounded variation, and $`\sum_i\int Z_i^2=O(1)`$ by domination by $`1/B`$ times the untransformed profiles. The trilinear estimates take the Fourier coefficient bound only on a core factor. This gives in the limit, with upper bounds interpreted as bounds on limsups,

```math
\begin{aligned}
  \mathbb E(n)_2&=c^2,&\qquad \mathbb E(n)_3&\le c^3,\\
  \mathbb E nZ&=cs,& \mathbb E(n)_2 Z&\le c^2s,&
  \mathbb E n Z^2&\le c(s^2+v).
\end{aligned} \tag{4}
```

The lower bound (7) in [Small near groups §3](variance.md#3-the-scalar-constraints) uses only (1) and (4), giving

```math
\frac35\le \frac23\min(2-c,1)\le s\le b,
  \qquad 0\le c\le\frac{11}{10}.
```

## 3. A four-row certificate

For each interval of $`s`$ use the indicated row of exact decimals.

| $`s`$ | $`A`$ | $`B_1`$ | $`C`$ | $`D`$ | $`H`$ | $`J`$ |
|---|---|---|---|---|---|---|
| $`[.60,.76]`$ | $`14.52`$ | $`-14.52`$ | $`5.082`$ | $`-.726`$ | $`13.615`$ | $`-3.404`$ |
| $`[.76,.82]`$ | $`8.5489`$ | $`-8.5584`$ | $`2.8368`$ | $`-.37492`$ | $`8.7389`$ | $`-2.0589`$ |
| $`[.82,.88]`$ | $`5.481`$ | $`-5.6337`$ | $`1.63846`$ | $`-.17363`$ | $`6.2612`$ | $`-1.2809`$ |
| $`[.88,17/18]`$ | $`2.5337`$ | $`-3.0187`$ | $`.64925`$ | $`-.04389`$ | $`3.9258`$ | $`-.55934`$ |

Put

```math
R(n)=A+B_1n+C(n)_2+D(n)_3,\qquad
L(n)=-A+Hn+J(n)_2.
```

For every positive integer $`n`$,

```math
4nR(n)+L(n)_+^2\le0.
```

This is direct for $`1\le n\le9`$. From nine onward $`R`$ and $`L`$ are negative and decreasing by first and second differences. Thus $`R(n)+L(n)Z-nZ^2\le0`$ for positive integers $`n`$ and real $`Z\ge0`$. At zero this expression equals $`A(1-Z)`$, so its expected positive part tends to zero by (1). Using (3) and (4) with the signs of the coefficients gives

```math
0\ge A+B_1 c+C c^2+D c^3+(-A+Hc+Jc^2)s-c\big(s^2+V(s,c)\big). \tag{5}
```

The right side is concave in $`s`$, so it suffices to show positivity at each row's two endpoints. There $`V(s,c)`$ is constant in $`c`$ up to $`c=2-b`$ and convex above, by the form $`(1-s)^2/(2d)-2(1-s)/3+2d/9`$. Majorize it by the chord on each of $`[0,2-b]`$ and $`[2-b,11/10]`$. This leaves a cubic lower bound $`p(c)`$ on each interval $`[u,v']`$. Its four Bernstein coefficients are

```math
p(u),\quad p(u)+(v'-u)p'(u)/3,\quad
p(v')-(v'-u)p'(v')/3,\quad p(v').
```

All 64 coefficients are positive. The [rational arithmetic check](check_scalar.py) verifies this and the integer inequalities, giving the minimum coefficient $`5444167/1458000000`$. Since the Bernstein basis is nonnegative and sums to one, this contradicts (5).
