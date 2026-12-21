# Closing the exponent inequalities

[Main results and proof index](README.md)

Here we give the algebra at the end of the finite estimate. We normalize **all** exponents in the following argument by division by $`l=1-w`$ of [the finite chapter](finite.md). For example $`p`$ in this chapter denotes the old $`p/l`$. We write

```math
a=\alpha/l,\qquad u=(t-\xi_0)/l,\qquad
x=\xi_0/l,\qquad z=w/l,\qquad
p=1-a,\qquad s=2-3a+u,\qquad d=C-s,
```

where $`C`$ on the right of the last equality is already normalized. Thus $`s\ge\sigma`$ and the normalized multiplier length exponent is $`\ell=1-e+f\le1+f`$.

## 1. The available inequalities

Let $`\omega`$ be the normalized loss on the squared norm of the original input. We work in the case

```math
\begin{gathered}
a,z,x,\omega\ge0,\qquad
\omega\le\tfrac12-a-z/2,\qquad
\omega\le2C-3-3z-u-x,\qquad u+x\le 1+z.
\end{gathered} \tag{1}
```

The two upper bounds on the loss come respectively from counting exceptional intervals and from the ordinary spacing bound. In the second one we used $`r^2 U\le(rU)^2`$ before normalization. The last bound is $`t\le1`$ in the original scales. The good hybrid estimate, the number of denominators, the physical square and the angular square give respectively

```math
d\ge1-u,\qquad d\le 2a,\qquad
d\ge a+(u-\omega)/2,\qquad d\le 2u-2a. \tag{2}
```

Indeed the corresponding inequalities with favorable terms dropped are

```math
3p\le C,\qquad C\le 2-a+u,\qquad
p\le C/2-3u/4+\omega/4,\qquad p\le(3s-C)/4.
```

Several simple bounds follow. From $`d\le\min(2a,2u-2a)\le u`$ and $`d\ge1-u`$ we have $`u\ge1/2`$. The physical inequality now yields

```math
u\le2a+\omega\le a+\tfrac12,\qquad
d\ge\tfrac32 a+\tfrac12(u-\tfrac12),\qquad
0<a\le\tfrac12,\quad s\le\tfrac52-2a. \tag{3}
```

Indeed $`u\ge1-2a`$ forces $`a>0`$. Also $`d>3a/2`$, since equality would force $`u=1/2`$ and then $`d=1/2`$, $`a=1/4`$ by (2).

Add the bound on $`u+x`$ in (1) three times to the second upper bound on $`\omega`$, rearranged as a bound on $`u+x`$. This gives

```math
x\le C/2-u-\omega/4.
```

Hence

```math
p-x\ge(a+u-d)/2+\omega/4\ge a/2>0. \tag{4}
```

This proves $`p+f>\xi_0`$ in the old notation. No factored kernel estimate has been used in this section.

## 2. The common divisor in the factored test

Apply [the raw input argument](raw.md) with any short factor exponent $`0<\zeta<a`$ in the present normalization. Write $`h=\gamma_0`$ for the normalized exponent of the common divisor and $`h_0`$ for that of $`L\gcd(n',r)/X`$ as there. Thus

```math
0\le h\le h_0\le\ell,\qquad
C-h_0\le C'\le C-h.
```

The physical argument gives a point set of exponent at most $`C'-u-x-y+\beta`$ with normalized path count of exponent at least $`p+f-x+\beta`$, for some $`\beta\ge0`$. Its multiplier length exponent is $`\ell-h_0\le1-h_0+f`$. In particular $`1-h_0\ge p-x+\beta>0`$ by [the path bound](../speed-energy/paths.md#statement).

Put $`b_*=1-h_0`$ and $`A=p-x+\beta`$. The point set exponent is at least

```math
\begin{cases}
  C'-2b_*+2A,                 & C'<3b_*,\\
  C'/2-b_*/2+2A,              & C'\ge3b_*.
\end{cases} \tag{5}
```

To see both cases directly, (1) of the path bound gives a parameter $`s_0\in[A+f,b_*+f]`$ usable at every length $`j`$. Replace it by $`s_1=\min(s_0,b_*)`$, using at most $`jf`$ of the exponent. For $`C'<3b_*`$ and $`s_1\ge C'/4`$, use $`j=2`$. In all other cases round $`C'/(2s_1)`$ to the nearest integer, resolving ties upward, to obtain $`j\ge2`$. The rounding loss is at most $`b_*/2`$, giving the second lower bound, which also suffices when $`C'<3b_*`$.

We claim that

```math
h\le a+(x-u)/2. \tag{6}
```

In the first case of (5), comparison to the upper exponent gives $`2h_0\le2a+x-u`$. In the second case,

```math
h_0+h\le C+1-2u-4p+2x,\qquad
3h_0-h\ge3-C,
```

where we used $`C'\le C-h`$ twice.
Subtract the second inequality from three times the first to obtain $`h\le C-3u/2-3p+3x/2`$. This is strictly stronger than (6), since the difference between the right sides is $`d-2a+x-p<0`$ by (2) and (4).

We also have

```math
2p-2h\ge 2-4a+u-x
  \ge 1-\tfrac52a+\tfrac32u-\tfrac12d
  \ge 1-\tfrac32a+\tfrac12u
  \ge \tfrac12>s/6. \tag{7}
```

The second inequality uses the bound on $`x`$ before (4), and the third uses $`d\le2u-2a`$. Thus $`p+f-h>0`$, as needed for the angular count.

## 3. Choosing the short factor

The angular square bound in §1 before dropping favorable terms gives $`p+f\le(3\sigma-C)/4`$. By (7) of the finite chapter, $`C\ge3(p+f)`$. Hence $`\sigma\ge7(p+f)/3>\ell`$, since $`p\ge1/2`$. In the raw angular calculation the point exponent $`m_*=\sigma-h_0`$ is positive and $`C'-m_*\ge C-\sigma\ge d`$.

Write $`A_1,A_2`$ for the normalized gains on the two squared intervals of the raw argument. Their length exponents are $`2\zeta`$ and at most $`2\ell-2\zeta-2h_0`$ respectively. We have

```math
\begin{aligned}
  2(p+f-h)&\le A_1+A_2,\\
  A_1&\le\max(s/(2m),\,2\zeta-d/m),\\
  A_2&\le\max(0,\,(2s-d-2h)/4,\,2+2f-2\zeta-2h-d)
\end{aligned} \tag{8}
```

for each fixed positive integer $`m`$. Indeed for $`A_1>0`$ apply the path inequality at length $`m`$. Its minimum yields either $`2m A_1\le m_*`$ or $`m A_1\le 2m\zeta-(C'-m_*)`$. The last estimate of (8) follows from [bound (A)](../speed-energy/paths.md#consequences-for-the-interval-count).

Choose

```math
m=\begin{cases}
  4,&d>8a/5,\\
  3,&d\le8a/5.
\end{cases}
```

Then

```math
d>\max\big(s/(2m),\, 2am/(m+1)\big). \tag{9}
```

For $`m=4`$ we need $`d>s/8`$. At $`a\ge1/4`$ this follows from $`d>3a/2`$ and $`s\le5/2`$. At $`a<1/4`$ use $`d\ge1-u\ge1/2-a>(5/2-2a)/8`$. For $`m=3`$ we know $`d>3a/2`$. Also (3) and $`d\le8a/5`$ give $`u\le1/2+a/5`$. Thus $`8a/5\ge d\ge1-u\ge1/2-a/5`$, forcing $`a\ge5/18`$, and $`d>5/12\ge s/6`$.

We require one last strict comparison, uniform in the factor sizes allowed by (6):

```math
2p-\frac{s}{2m}-\frac{2s-d}{4}-\frac32h>0. \tag{10}
```

For $`m=4`$, use (6) and $`x\le C/2-u-\omega/4`$. The left side is at least

```math
\tfrac12(u-a)-d/8+3\omega/16>0
```

by $`0<d\le2(u-a)`$.
For $`m=3`$ subtract $`s/24`$ from that lower bound. After multiplication by 48 we get

```math
24(u-a)-6d+9\omega-2s\ge31u-24d-4
```

using $`\omega\ge 2a+u-2d`$. Since $`u\ge d/2+a\ge9d/8`$ and $`d>5/12`$, the result is at least $`87d/8-4>0`$.

Finally take $`\zeta`$ slightly below

```math
\zeta_*=\min\big(a,(s+2d)/(4m)\big).
```

This gives $`A_1\le s/(2m)`$. None of the three entries of the maximum bounding $`A_2`$ in (8) can now suffice. The first is excluded by (7), the second by (10), and the third would require

```math
0\le 2a+s/(2m)-2\zeta-d.
```

At $`\zeta_*`$ the right side is the maximum of $`s/(2m)-d`$ and $`2a-d(1+1/m)`$, strictly negative by (9). These comparisons are uniform over the parameters that can depend on the short factor. This proves the contradiction.
