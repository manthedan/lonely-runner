# The square estimate on assigned points

[Main results](README.md#2-results) · [Reduction to these assignments](sampling.md)

Fix a sequence as in [Sampling (7)–(10)](sampling.md#2-an-upper-bound-on-the-denominators-times-the-width), so $`\xi`$ is bounded below by a fixed positive constant. At an assigned point take the sum (6) there, split by sign of $`m`$ and by $`d=(m,q)`$. Write

```math
m=\pm d n,\quad r=q/d,\quad(n,r)=1,\quad
L_d=M/d,\quad n>0.
```

There are subpower many divisors per denominator. On a subset still of measure $`\gtrsim M/N`$, one sign and a dyadic band $`d\asymp D`$ give a subsum of magnitude $`\gtrsim1`$ for some such $`d`$ at each point. Use

```math
L=M/D,\qquad R=Q/D,\qquad L_d\asymp L,\quad r\asymp R,
  \qquad n\asymp L
```

on the support. In particular $`1\ll L,R`$. The subsum has magnitude $`\lesssim L H^{-\xi}`$ by the taper, so $`L\gtrsim H^\xi`$.

For fixed $`q,d,a`$, with $`q=d r`$ and $`a`$ a unit modulo $`q`$, put

```math
B_n(u)=\psi(\pm n/L_d)
T_\xi\left(F_0\left(\pm n a/r\pm n u/(N L_d)\right)\right),
```

with consistent signs. As $`t`$ runs over the $`g`$ branches of $`s=a/q+u/(NM)`$, the selected subsum is

```math
W_{q,d,a,j}(u)=
  \sum_{n:\,(n,r)=1} B_n(u)
e\left(\pm\frac{b d n}{g}
  \left(\frac aq+\frac{u}{NM}+j\right)\right)
  \qquad(j\bmod g). \tag{11}
```

Only positive $`n`$ are used. The real lift of $`s`$ in this formula is harmless as it only permutes the branches.

Choose a fixed smooth nonnegative bump $`\rho`$ equal to one on $`[-1,1]`$ and supported in $`[-2,2]`$. Use $`\widetilde U\ge1`$ with $`\widetilde U\asymp_*U`$ covering the retained values of $`|u|`$, and set

```math
I_d=\sum_{r\asymp R}\sum_{a\in(\mathbb Z/d r\mathbb Z)^\times}
\int_{\mathbb R}\rho(u/\widetilde U)
  \frac1g\sum_{j\bmod g}|W_{d r,d,a,j}(u)|^2\,du.
```

Then

```math
\sum_{d\asymp D} I_d\gtrsim M^2. \tag{12}
```

Indeed the assigned set in $`t`$ contributes measure $`\gtrsim M/N`$ and the sum-integral has factor $`NM`$ relative to that measure. Enlarge the nonnegative sum to all $`r`$ in the indicated range.

## 1. Separated reduced fractions

For each $`d`$ define

```math
J_d=\sum_{r\asymp R}\sum_{a\in(\mathbb Z/d r\mathbb Z)^\times}
\sum_{n\asymp L,\ (n,r)=1}
\int_{|u|\le2\widetilde U}
(|B_n(u)|^2+|B'_n(u)|^2)\,du.
```

We claim

```math
J_d\lesssim D L. \tag{13}
```

By (10) of [Sampling](sampling.md) and $`\zeta=1/10`$,

```math
R^2\widetilde U/N
  \lesssim H^{2\zeta} L^2/(N U)
  \lesssim H^{2+2\zeta}/N
```

saves a fixed power. At fixed $`n`$, each reduced fraction $`\pm n a/r\bmod1`$ has multiplicity at most $`d`$ from the lifts to modulus $`d r`$. The different reduced fractions have spacing $`\gg1/R^2`$.

Thus the integration ranges in the argument of $`F_0`$ for these distinct fractions are disjoint. We have $`|B_n|\lesssim |F_0|`$, $`|B'_n|\lesssim |F'_0|/N`$ at the indicated arguments by the bounded derivative of $`T_\xi`$ and $`n/L_d\asymp1`$. Changing variables from $`u`$ to that argument costs $`O(N)`$. Hence for each $`n`$ the total in (13) is at most

```math
\lesssim D N \int_{\mathbb T}
(|F_0|^2+N^{-2}|F'_0|^2)
  \lesssim D
```

by Parseval, since the frequencies in $`F_0`$ have magnitude $`\lesssim N`$. This proves (13).

## 2. Averaging the branches

By (1),

```math
\frac hg\,\frac{g}{(g,b)}\ge H^\kappa.
```

First suppose $`c=g/(g,b)\ge H^{\kappa/2}`$. On expanding the square in (11), the average over $`j`$ vanishes unless

```math
c\mid d(n-n'),\qquad
  \frac c{(c,d)}\mid n-n'.
```

Each such residue class of $`n`$ contains $`O(1+L(c,d)/c)`$ integers on the support. By Cauchy–Schwarz,

```math
I_d\ll (1+L(c,d)/c)\,J_d.
```

Since $`c`$ is polynomially bounded, the divisor estimate gives

```math
\sum_{d\asymp D}(c,d)\le
  \sum_{e\mid c} e\#\{d\asymp D:e\mid d\}
  \lesssim D.
```

Using (13) and $`D L=M`$ yields

```math
\sum_{d\asymp D}I_d
  \lesssim M^2(1/L+1/c),
```

contradicting (12) by a fixed power.

## 3. Integrating the real offset

Otherwise $`h/g\ge H^{\kappa/2}`$. Work at fixed $`q,d,a,j`$. Write

```math
b_n^2=\int_{|u|\le2\widetilde U} (|B_n(u)|^2+|B'_n(u)|^2)\,du
```

with $`b_n\ge0`$. The diagonal contribution to the integral of the square is $`O(\sum b_n^2)`$. For $`n\ne n'`$ the phase in $`u`$ has frequency of absolute value

```math
\frac{|b|\,|n-n'|}{g N L_d}
\asymp \frac{h\,|n-n'|}{g L}
```

since $`b\in[Y/2,Y]`$. Integrating once by parts and using Cauchy–Schwarz bounds the absolute contribution by

```math
O\left(\frac{g L}{h\,|n-n'|} b_n b_{n'}\right).
```

The derivative on the bump costs $`O(1/\widetilde U)=O(1)`$. Sum by the difference $`n-n'`$ using $`2 b_n b_{n'}\le b_n^2+b_{n'}^2`$. This gives

```math
I_d\lesssim(1+g L/h)\,J_d,\qquad
\sum_{d\asymp D}I_d\lesssim M^2(1/L+g/h).
```

This again contradicts (12), proving Theorem 1.
