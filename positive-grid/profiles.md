# The common counts cannot have so few misses

[Main results and proof index](README.md)

We finish the argument at $`s=1/8`$. The entire certificate consists of [ten parameter boxes](common.txt) and is checked by [a Python script](check_common.py) using integer and rational arithmetic.

## 1. Inputs

Write $`x=H`$, $`y=D`$ for the common sparse and structural counts of [the displacement argument](basic.md), with means $`h,t`$. Put $`K=15/8`$. We have

```math
\begin{gathered}
7/8\le h\le11/8,\qquad 1/2\le t\le K-h,\qquad
\Pr(x+y=0)\le1/128,\\
\mathbb E(x)_3\le(K-t)^3,\qquad \mathbb E (x)_2 y=h^2 t,\qquad
\Pr(y=0)\ge 5/8-t/2.
\end{gathered} \tag{1}
```

The last inequality uses [structural turnover](turnover.md).

Use the [common line law](common.md) with its decreasing sequence of probabilities $`Z=(p_i)_{i\ge1}`$ and indicators $`I_i`$ summing to $`y`$. Set

```math
\lambda=\sum_i p_i,\quad g=\sum_i p_i^2,\quad e=\sum_i p_i^3,\quad
f=\sum_i p_i^4,\qquad d=\mathbb E g.
```

Using the product formula on distinct lines with weights $`1`$ and $`p_i`$ gives

```math
\begin{aligned}
  U&=(1,\lambda,\lambda^2-g,g,(\lambda-1)g-e,g^2-f),\\
  \mathbb E U&=U_0=(1,t,t^2,d,(t-1)d,d^2).
\end{aligned} \tag{2}
```

In particular $`0\le d\le t`$ and $`\lambda^2`$ is integrable.

Distinguish the first indicator $`i=I_1`$ and put $`j=y-i`$, $`p=p_1`$, $`r=\lambda-p`$. The remaining line probabilities have second and third factorial sums

```math
\tau=r^2-g+p^2,\qquad
\sigma=r^3-3r(g-p^2)+2(e-p^3).
```

By the conditional moments on at most three lines,

```math
\begin{aligned}
  L&=(1,x,(x)_2,j,(j)_2,(j)_3,xj,x(j)_2,i,ij,i(j)_2,xi,xij),\\
  \mathbb E[L\mid Z]&=A=(1,h,h^2,r,\tau,\sigma,hr,h\tau,p,pr,p\tau,hp,hpr).
\end{aligned} \tag{3}
```

These identities need only conditional finiteness of $`\sigma`$, automatic since $`\lambda<\infty`$ almost surely.

## 2. A sufficient system

Take nonnegative $`\alpha,\beta,\omega`$ and a vector $`z\in\mathbb R^6`$, all depending only on the parameters. Define

```math
\Phi(x,y)=1_{\{x+y=0\}}+\alpha(x)_3+\beta(x)_2y-\omega1_{\{y=0\}}.
```

For each possible $`Z`$ it suffices to find a vector $`v\in\mathbb R^{13}`$ satisfying

```math
v\cdot L\le \Phi(x,i+j)
  \quad (x,j\in\mathbb Z_{\ge0},\ i=0,1), \tag{4}
```

```math
v\cdot A\ge z\cdot U. \tag{5}
```

We call such a choice of $`v`$ a selector. We also require

```math
z\cdot U_0+\omega(5/8-t/2)-\alpha(K-t)^3-\beta h^2t-1/128>0. \tag{6}
```

Indeed, work pointwise in the conditional law at $`Z`$. Then (3)–(5) give $`\mathbb E[\Phi\mid Z]\ge z\cdot U`$. Both sides of this last inequality are integrable, so by (1)–(2) its expectation contradicts (6). No integration of a third power of $`\lambda`$ is needed.

## 3. The file and the integer checks

Parametrize (1)–(2) by

```math
(h,q,u)\in[7/8,11/8]\times[0,1]^2,\qquad
t=1/2+u(K-h-1/2),\qquad d=qt.
```

The first integer in the file gives the number of closed boxes. For each box the lines are

1. Lower and upper endpoints in $`h,q,u`$ order, in units of $`10^{-3}`$.
2. Three successive six-vectors giving the quadratic Bernstein controls of $`z`$ on the $`h`$ interval, then the three constants $`\alpha,\beta,\omega`$, all in units of $`10^{-8}`$.
3. The number of selectors, followed by that many lines each giving the thirteen entries of $`v`$ in units of $`10^{-8}`$.

All vectors are indexed from zero. The routine `coverage` subdivides at all supplied endpoints and checks containment of each resulting closed cell in a certified box.

For (4), test $`\Phi-v\cdot L`$ on $`0\le x\le8`$, $`0\le j\le12`$ at both values of $`i`$. At each tested point also require all forward differences of total order up to three in the coordinates at their upper caps to be nonnegative. Indeed when increasing those coordinates the indicators stay fixed and the result is a polynomial of total degree at most three. Expand in products of binomial polynomials from the point with those coordinates capped. Their coefficients are the checked differences, so this covers all integers. The routines `states` and `local` implement this with the negative sign, testing $`v\cdot L-\Phi`$ and its differences for nonpositivity.

## 4. Controls for the profile inequality

On a normalized interval write the degree $`n`$ Bernstein basis as $`\binom nj x^j(1-x)^{n-j}`$. Its weights are nonnegative with sum one, so any lower bound on the coefficients, called controls, holds throughout the interval. The same holds on a rectangle using products of the bases.

For $`r>0`$ use a random variable $`X`$ taking $`p_i`$ with probability $`p_i/r`$ for $`i>1`$. Write $`\langle\cdot\rangle`$ for this auxiliary average. At $`r=0`$ take $`X=0`$. Then

```math
0\le X\le\min(p,r),\qquad
g=p^2+r\langle X\rangle,\quad e=p^3+r\langle X^2\rangle,\quad
f=p^4+r\langle X^3\rangle.
```

We first take the three Bernstein controls in $`h`$ in (5), using the corresponding $`z`$ vectors of the file. At the two endpoints $`h_0,h_1`$ use ordinary values. For the middle control replace $`(h,h^2)`$ by $`((h_0+h_1)/2,h_0h_1)`$. For each such control the routine `subst` forms

```math
(a,b,c,d',e',f',g')=
  (v_0+hv_1+h^2v_2,\ v_8+hv_{11},\
v_3+hv_6,\ v_9+hv_{12},\ v_4+hv_7,\ v_{10},\ v_5)
```

with these substitutions. Expanding $`v\cdot A-z\cdot U`$ now gives

```math
C_0+C_1\langle X\rangle+C_2\langle X^2\rangle+
  C_3\langle X^3\rangle+R\langle X\rangle^2,
```

where

```math
\begin{aligned}
  C_0={}&a-z_0+p(b-z_1)+p^2(z_4-z_3)\\
  &+r(c-z_1+p(d'-2z_2)-p^2z_4)
    +r^2(e'-z_2+pf')+r^3g',\\
  C_1={}&r(-e'+z_2-z_3+z_4-p(f'+z_4)-2p^2 z_5)+r^2(-3g'-z_4),\\
  C_2={}&r(2g'+z_4),\qquad C_3=r z_5,\qquad R=-r^2 z_5.
\end{aligned}
```

The checker covers $`0\le p\le1`$, first with $`0\le r\le8`$, then with $`0\le1/r\le1/8`$. It bisects rectangles, accepting only if both children pass whenever the parent cannot be certified. For the first range choose a scale $`l=p`$ or $`l=r`$ on each rectangle. Allow any law of $`X=lY`$ with $`Y\in[0,1]`$, which includes every required case. Use degrees $`(3,3)`$ in $`(p,r)`$ if $`l=p`$ and $`(3,4)`$ if $`l=r`$. For the second range take $`l=p`$ and only selectors with $`g'=0`$. Multiply the expression by $`1/r^2`$ and use degrees $`(3,2)`$ in $`(p,1/r)`$, including the limiting endpoint at $`1/r=0`$.

The routine `coefficients` computes the controls of

```math
(C_0,\ l C_1,\ l^2 C_2,\ l^3 C_3,\ l^2 R)
```

with this common multiplier in the second range. For $`j\le n`$, the control at position $`i`$ of the $`j`$th power on $`[a_0,a_1]`$ in degree $`n`$ is

```math
\sum_{k=0}^j
  \frac{\binom ik\binom{n-i}{j-k}}{\binom nj}a_1^k a_0^{j-k}.
```

This follows by homogenizing the $`j`$th power of the affine interpolation to degree $`n`$. The routine `powers` uses endpoints in units of $`1/T`$, $`T=2^{22}`$, and scales every control on an axis by $`12T^n`$ to clear denominators. In the reciprocal range the $`r`$ axis uses the reversed list for degree two, as the powers $`1,r,r^2`$ become $`1/r^2,1/r,1`$. All control tests are homogeneous under the resulting positive scaling.

## 5. Testing one control

For each rectangle the routine `profile` needs one selector for which every control $`(a,b,c,d,H)`$ from §4 satisfies

```math
a+\langle P(Y)\rangle+H\langle Y\rangle^2\ge0,\qquad
P(x)=bx+cx^2+dx^3 \tag{7}
```

for every probability law on $`[0,1]`$. Here letters are local to this test. Fixing the law, the Bernstein combination then proves the desired inequality on the entire rectangle.

The routine `positive` checks $`d\le0`$, $`H\ge0`$ and the values for $`Y`$ identically zero and identically one. If $`b\ge0`$ and $`c+d\ge0`$, (7) follows immediately.
 Otherwise use the lower convex envelope of $`P`$. It follows $`P`$ up to

```math
s=\min(1,\max(0,(c+d)/(-2d)))\quad(d<0)
```

and then uses the chord to one. At $`d=0`$ take $`s=1`$ if $`c\ge0`$ and zero otherwise. For $`0<s<1`$ the cubic is convex up to the join, and subtracting the chord gives $`(-d)(1-x)(x-s)^2`$. At $`s=0`$ subtraction gives $`x(x-1)(c+d(1+x))\ge0`$, and at $`s=1`$ the cubic is convex throughout.

Write $`x=\langle Y\rangle`$. By Jensen it suffices to add $`a+Hx^2`$ to this envelope and prove nonnegativity for $`0\le x\le1`$. On $`[0,s]`$ use the cubic Bernstein controls of $`a+bx+(c+H)x^2+dx^3`$. In degree three these are

```math
a,\quad a+bs/3,\quad a+2bs/3+(c+H)s^2/3,\quad
a+bs+(c+H)s^2+ds^3.
```

The routine `cubic` uses repeated midpoint subdivision with a common positive scaling, checking both children whenever needed. On $`[s,1]`$ the remaining test is a quadratic with slope contribution $`b+c(1+s)+d(1+s+s^2)`$ from the chord. The endpoints were already checked. If the derivative changes from negative to positive inside the interval, the checker requires the discriminant to be nonpositive. This proves (7).

## 6. The global contradiction

On each parameter box the left side of (6) has degrees at most $`(4,3,2)`$ in $`(h,u,q)`$, since $`t`$ is separately affine in $`h,u`$, $`d=qt`$ and $`z`$ is quadratic in $`h`$. The global test computes every Bernstein control by interpolation. In one normalized coordinate of degree $`n`$, the cardinal polynomial at the node $`j/n`$ is

```math
\prod_{m\ne j,\ 0\le m\le n}
  \frac{(n-m)x-m(1-x)}{j-m}.
```

The routine `interpolation` expands in $`x`$ and $`1-x`$, dividing the coefficient of $`x^i(1-x)^{n-i}`$ by $`\binom ni`$. Applying these matrices on the three axes recovers the controls from the exact node values.

The checker accepts the ten boxes with 256 selectors. It checks 372 integer inequalities per selector, uses 1,459 profile rectangles and obtains strictly positive values at all 600 global controls. The minimum is

```math
\frac{1887852583193}{6400000000000000}.
```

Thus (6) holds everywhere. By §2 this proves the contradiction.
