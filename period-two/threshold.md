# Counting large centers as hits

[Main results and proof index](README.md)

We allow $`(12/25+o(1))N`$ outside speeds when every grouped direction is small.

More precisely take the speeds, near criterion and $`L_N`$ of [Small near groups](variance.md). Assume condition (2) there, with $`o(N)`$ rows on each of the rational directions counted in (2). If at most $`(12/25+o(1))N`$ speeds are outside, the measure of times missed by all the tests is bounded below away from zero.

Use [the profile estimates](profiles.md) with the preparation of [Small near groups §1](variance.md#1-the-two-counts). In particular the number of prepared directions is $`o(N/L_N^2)`$, and each has $`o(N)`$ rows. Work toward a contradiction along a subsequence with missed measure tending to zero. Write

```math
b=24/25,\qquad d=1-b,\qquad B=1-\rho\ge1-\beta,\qquad
\beta\le b+o(1),
```

where $`\beta`$ is the far mass and $`\rho`$ is the constant in the profile estimates. We may assume the limiting $`\beta`$ is at least $`9/10`$ by the proof of [Small near groups](variance.md).

## 1. Two parts of the profiles

Use the heavy centers of [the profile estimates](profiles.md). Call such a center large when its weight $`w`$ is at least $`4B/5`$. Write $`H`$ for the expected number of large centers. For each direction $`i`$ let $`Y_i`$ indicate that either a core hit or a large center occurs in that direction. Put

```math
n=\sum_i Y_i,\qquad c=\mathbb E n\le 2-\beta+H.
```

The other heavy centers receive transformed weights

```math
t=w/B,\qquad h=(1-t)(1+Bt^2/2),\qquad z=t-Bt^2 h.
```

In particular $`0\le z\le1`$. Let $`Z_i`$ be the sum of these weights in direction $`i`$, set to zero on $`Y_i=1`$. Write

```math
Z=\sum_i Z_i,\qquad s=\mathbb E Z,\qquad v=\mathbb E\sum z^2
```

with the unmasked squares in $`v`$. The variance rule of the profile estimates gives

```math
\operatorname{Var} Z\le v+o(1). \tag{1}
```

Indeed the multiplier $`z/w`$ with the interval restriction has uniformly bounded size and variation, since $`B`$ stays bounded below. Also $`\max_i\mathbb E Y_i=o(1)`$ by the group size bound and $`w\gg1`$ at large centers. Applying the mask decreases the second moments on each direction and changes the sum of the squared means by $`o(1)`$ by the group size bound. The directions are independent in pairs.

We claim that

```math
\mathbb E[\mathbf1_{n=0}(1-Z)_+]=o(1). \tag{2}
```

On $`n=0`$ let $`T=\sum t_j`$ and $`a=\max t_j`$ over all heavy centers, with empty maximum zero. By (1) of the profile estimates, $`D=(1-T+Ba(T-a))_+`$ has expectation $`o(1)`$ on this event. For $`T\ge1`$ we have

```math
\sum t_j^2(1-t_j)\le a(T-a)-\tfrac12a^2(T-1). \tag{3}
```

If $`a\le1/2`$, use $`a(1-a)T`$ on the left. If $`a>1/2`$, put $`u=T-a`$. Besides one maximum, bound the sum by $`u^2(1-u)`$ up to $`u=1/2`$ and by $`u/4`$ thereafter. These follow by bounding $`t_j(1-t_j)`$ on the relevant interval. This upper bound, including the maximum, equals $`a u`$ at $`u=1-a`$ and has derivative at most $`1/3\le a-a^2/2`$ thereafter. This proves (3).

Substitute $`T-1\ge Ba(T-a)-D`$ in (3) and multiply by $`1+Ba^2/2`$. This yields $`\sum t_j^2 h_j\le a(T-a)+D`$, so $`Z\ge 1-2D`$. If $`T<1`$, extend to total one by extra entries at most $`a`$ when $`a>0`$. Then $`\sum t_j^2(1-t_j)\le a(1-a)\le a(T-a)+(1-T)`$, also valid at $`a=0`$. Since $`1+Bt_j^2/2\le3/2`$, this gives $`Z\ge1-3D`$ and proves (2).

## 2. Mixed moments with the enlarged hit indicators

We check that (5) and (6) of [Small near groups §2](variance.md#2-mixed-moments) hold with the new $`n`$ and $`Z`$ in place of $`n`$ and $`F`$. In each direction combine the core hits and large-center events at each rational center into a single interval, and let $`C_i`$ count these intervals in the primitive phase. Each radius depends only on the reduced denominator $`k`$ of the center by [the lift §3](lift.md#3-cost-at-a-projected-center).

Write $`v/s_i=a_v/q_v`$ reduced, including the core labels with $`q_v=1`$. A counted interval event at a center is bounded by a constant times the sum of $`1/q_v`$ over the active labels there, since a large-center weight is bounded below. For two labels with fractions $`a/q`$ and $`a'/q'`$, distinct centers contribute $`O(1/N^2)`$ to the integrated product of the two weighted counts on that direction. Indeed nonzero displacements lie on a grid of step $`\gcd(a,a')/(aa')`$ with multiplicity $`\gcd(a,a')`$ per displacement. Allow radius $`q/(Na)+q'/(Na')`$ for the displacement, and multiply the number of pairs by

```math
\frac{2}{qq'}\min\left(\frac q{Na},\frac{q'}{Na'}\right).
```

Thus $`\sum_i\int(C_i)_2=o(1)`$ by the individual group size bound, giving $`\sum_i\int (C_i-Y_i)=o(1)`$ and $`\sum_i\int C_i^2=O(1)`$.

Every radius at denominator $`k`$ is $`O(\tau(s_i)/(Nk))`$. For a core hit it is at most $`1/(Nk)`$. At a large center the contributing labels with the same $`q_v`$ request exactly the same residue. There are at most $`\tau(s_i)`$ choices of $`q_v`$, so some active one satisfies $`q_v=O(\tau(s_i))`$. Its radius is $`q_v/(Na_v)`$ with $`k\mid a_v`$.

Consequently, by the Ramanujan sum bound at nonzero frequencies,

```math
|\widehat C_i(m)|
  \ll \frac{\tau(s_i)}{N}\sum_{k\le N^C}\frac{\gcd(k,m)}k
  \ll_C \frac{\tau(s_i)\tau(|m|)(1+\log N)}{N}
  \le O_C(L_N/N)
```

for $`1\le|m|\le N^{8(C+2)}`$. For the last step we use $`\tau(s_i)\tau(|m|)\le D_N`$. Indeed let $`\ell_j`$ be the $`j`$-th prime. Relabel prime factors $`\ell_j`$ of $`s_i`$ and $`|m|`$ as $`\ell_{2j}`$ and $`\ell_{2j-1}`$ respectively, preserving exponents. The product of the resulting integers is at most $`(s_i|m|)^2\le N^{20(C+2)}`$ since $`s_i\le N^{C+1/20}`$ and $`\ell_{2j}\le \ell_j^2`$.

For completeness, the prime inequality is direct for $`\ell_j<20`$. For $`x=\ell_j\ge20`$ take $`a=\lfloor x^2/2\rfloor`$. Each prime contributes a factor at most $`2a`$ to $`\binom{2a}{a}`$, by the factorial valuation formula. Thus

```math
\pi(x^2)\ge
  \frac{(x^2-1)\log2-\log(x^2+1)}{2\log x}\ge2x.
```

Here use $`\binom{2a}{a}\ge4^a/(2a+1)`$ and, for the last inequality, compare derivatives after multiplying by $`2\log x`$.

Both $`C_i`$ and $`Z_i`$ have supremum $`O(N)`$ and variation $`O(N^{C+2})`$ by the interval endpoints. Also $`\sum_i\int Z_i^2=O(1)`$ by (1) and pairwise independence. The distinct-direction Fourier argument of [Small near groups §2](variance.md#2-mixed-moments) therefore applies unchanged. On terms with repeated indices we still have $`Y_i Z_i=0`$ and $`\max_i\int Y_i=o(1)`$. This proves the mixed moment claims.

## 3. Cost

Put $`K=\max(2/3,10/7-B)`$. We claim the two cost bounds

```math
\begin{aligned}
  -\log(1-w)&>(B-d)/b &&(w\ge4B/5),\\
  -\log(1-w)&\ge B z+B^2 z^2/K &&(0\le w\le4B/5).
\end{aligned} \tag{4}
```

Use $`-\log(1-w)\ge w+w^2/(2-4w/3)`$ as in [the scalar estimate](scalar.md). At $`w=4B/5`$ subtract $`(B-d)/b`$ and multiply by $`b(2-4w/3)`$. The result is $`1616 B^2/1875-38B/75+2/25`$, positive by its discriminant. In particular the first inequality has a uniform positive margin.

For the second inequality set $`q=2-4Bt/3`$ and $`g=t h`$. After substitution it suffices to prove

```math
F=K(h+1/q)-(1-Bg)^2\ge0.
```

This function is concave in $`t`$ on $`[0,4/5]`$. In fact

```math
F''/B\le K(1-3t)+\frac{32 KB}{9q^3}+2(1-Bg)g'',
  \qquad g''=-2+3Bt-6Bt^2.
```

We have $`KB\le2/3`$, $`1-Bg\ge 67/100`$ and $`g''\le-13/8`$. For $`0\le t\le1/3`$ the first two terms sum to at most $`10/7+(64/27)/(14/9)^3<2.06`$. From $`1/3`$ to $`1/2`$ their sum is at most $`(64/27)/(4/3)^3=1`$. Both are smaller than $`2(67/100)(13/8)`$. From $`1/2`$ to $`4/5`$ use $`g''\le-2`$ and bound the first two terms by $`-1/3+(64/27)/(14/15)^3<2.59`$.

At $`t=0`$ we have $`F=3K/2-1\ge0`$. At $`t=4/5`$ it suffices to check $`0\le B\le16/21`$, since above that point $`K=2/3`$ and $`F`$ increases in $`B`$. On this interval the degree-five polynomial $`qF`$ has six nonnegative Bernstein coefficients. The [exact arithmetic check](check_threshold.py) verifies them by evaluating at six equally spaced points. This proves (4).

## 4. The normalized variance bound

Take subsequential limits of $`s,v,\beta,B,c,H`$ and the probability $`p`$ of $`n=0`$, retaining the same notation. Put $`x=2-c`$. Since $`H\ge(\beta-x)_+`$, summing (4) and using the profile cost bound gives

```math
\begin{aligned}
  Bs+B^2 v/K
  &\le B-1+\beta-\frac{B-d}{b}(\beta-x)_+\\
  &\le B-d-\frac{B-d}{b}(b-x)_+.
\end{aligned} \tag{5}
```

The last step holds by monotonicity in $`\beta`$ since $`d\le B\le1`$. The first inequality is strict if $`H>0`$. Thus $`x>0`$, since otherwise $`H\ge\beta\ge9/10`$ and the last expression is nonpositive.

Write $`y=\min(b,x)`$ and $`r=s/y`$. From (5) we have $`s\le y`$ and

```math
v\le \frac yb\frac KB(1-br-d/B). \tag{6}
```

The estimates in [Small near groups §3](variance.md#3-the-scalar-constraints) give

```math
p\ge\frac{x(4-x+x^2)}{12},\qquad
s\ge\frac{x(4-x+x^2)}{4+2x^2},\qquad 2/3\le r\le1.
```

For $`K=10/7-B`$ maximize the quadratic in $`1/B`$ on the right of (6). For $`K=2/3`$ put $`u=1/B\in[1,21/16]`$ and use

```math
u(1-br-du)\le (1-br-2d)u+d,
```

checking both endpoints. We obtain

```math
\begin{aligned}
  v&\le y V(r),\\
  V(r)&=\max\left\{
    \frac{10(1-br-7d/10)^2}{28db},\
    \frac23(1-r),\
    \frac78(1-r)-\frac{5d}{24b}\right\}.
\end{aligned} \tag{7}
```

If $`x\le1/4`$, the lower bound for $`s`$ gives $`r\ge61/66`$, so $`v\le x V(61/66)<x/10`$. But (1) and (2) imply $`v\ge p(1-s)^2\ge (x/4)(3/4)^2`$, a contradiction.

## 5. The remaining scalar inequality

For $`0\le c\le1.3`$ use the first six rows of the table according to $`r`$. For $`1.3\le c\le1.75`$ use the last row. The decimals are exact.

| $`r`$ | $`A`$ | $`B_1`$ | $`C`$ | $`D`$ | $`H_1`$ | $`J`$ |
|---|---|---|---|---|---|---|
| $`[2/3,.8]`$ | $`13.12872`$ | $`-13.12922`$ | $`4.59505`$ | $`-.65644`$ | $`12.49467`$ | $`-3.12367`$ |
| $`[.8,.835]`$ | $`8.87298`$ | $`-8.87764`$ | $`2.99073`$ | $`-.40503`$ | $`9.00199`$ | $`-2.15725`$ |
| $`[.835,.87]`$ | $`7.44593`$ | $`-7.48942`$ | $`2.32591`$ | $`-.27533`$ | $`7.86058`$ | $`-1.73758`$ |
| $`[.87,.915]`$ | $`5.49275`$ | $`-5.64481`$ | $`1.64034`$ | $`-.17364`$ | $`6.27137`$ | $`-1.28214`$ |
| $`[.915,.96]`$ | $`3.32734`$ | $`-3.70342`$ | $`.88657`$ | $`-.06973`$ | $`4.55303`$ | $`-.74210`$ |
| $`[.96,1]`$ | $`1.71490`$ | $`-2.33253`$ | $`.41897`$ | $`-.02237`$ | $`3.28606`$ | $`-.37375`$ |
| $`[2/3,1]`$ | $`15.84364`$ | $`-15.84414`$ | $`5.72139`$ | $`-.88024`$ | $`14.61967`$ | $`-3.73107`$ |

Use the [polynomial argument](scalar.md#3-a-four-row-certificate) with

```math
R(n)=A+B_1n+C(n)_2+D(n)_3,\qquad L(n)=-A+H_1n+J(n)_2.
```

For $`1\le n\le16`$ verify $`4nR(n)+L(n)_+^2\le0`$ directly. Beyond sixteen both polynomials are negative and decreasing by their first and second differences. Thus (1), (2), the mixed moments from §2 and (7) imply

```math
0\ge A+B_1 c+C c^2+D c^3+(-A+H_1c+Jc^2)yr-c\big(y^2r^2+yV(r)\big).
```

The right side is concave in $`r`$ since $`V`$ is convex. At either endpoint for $`r`$ it is cubic in $`c`$ on each side of $`2-b`$, using $`y=\min(b,2-c)`$. The [rational arithmetic check](check_threshold.py) verifies the integer inequalities and the positivity of all 104 Bernstein coefficients of the respective cubics. The smallest coefficient is $`101410143/34179687500`$. This gives the desired contradiction.
