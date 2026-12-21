# Displacements and mixed count inequalities

[Main results and proof index](README.md)

## 1. Three estimates on the total count

Use $`Z=X+T`$ with $`\mathbb E Z=M`$ as in [the mass bound](README.md#2-the-mass-bound). Define

```math
\begin{aligned}
  L(n)&=(n)_2\min((n-2)_+,8),\\
  B(n)&=3\,1_{n=2}+1_{n=3},\\
  C(n)&=1_{n\in\{2,3,5,6\}}+\tfrac12\,1_{n\ge7}.
\end{aligned}
```

We use

```math
\begin{aligned}
  \mathbb E L(Z)&\ge D(M):=6M^2-18M+20+\tfrac43(M-\tfrac{67}{40})^2+\tfrac1{80},\\
  \mathbb E B(Z)&\ge \tfrac{29}{50}-M/5,\qquad
    \mathbb E C(Z)\ge 1/6.
\end{aligned} \tag{1}
```

The first bound is [the two-displacement inequality (4)](../short-relations/moments.md#4-two-displacements) for the full list. The uniform integrability of the squares in [the mass argument](README.md#2-the-mass-bound) permits passage to the limit.

For the other bounds use the [displacement pair calculation](../short-relations/moments.md#1-two-nearby-times). At turnover $`s`$ it gives counts $`a,b,c`$ of common, departing and arriving winning intervals. The two totals $`a+b,a+c`$ have the same limiting law $`Z`$. The means are $`M-s,s,s`$ and second falling factorial and mixed moments are the products of these means. As there, first use a small relative interval of shifts and then send its relative length to zero. The pair condition of that proof holds by (1) of the main text. Both totals are positive except with vanishing probability by almost coverage.

Take $`s=1/5`$. Inequality (6) of [the two-displacement proof](../short-relations/moments.md#the-integer-inequalities) gives

```math
-4M+\tfrac52 M^2+\mathbb E B(Z)
  \ge -4(M-s)+\tfrac52(M-s)^2+4s(M-s)-4s^2.
```

This is the claimed bound on $`\mathbb E B(Z)`$.

Next use $`s=1/3`$ and

```math
\tfrac12(C(a+b)+C(a+c))
\ \ge\ \tfrac12(b+c)-\tfrac14((b)_2+(c)_2)-bc.
```

Indeed the right side can be positive only when one of $`b,c`$ is zero and the other is $`j=1`$ or $`2`$, when it is $`1/2`$. If both totals are positive we then have $`a\ge1`$ and $`C(a)+C(a+j)\ge1`$. When a total is zero the possible deficit is bounded by $`1/2`$. The limiting lower bound is $`s-3s^2/2=1/6`$, as required.

## 2. Separating the two counts

For integers $`x,y\ge0`$ with $`z=x+y>0`$,

```math
L(z)\le(x)_3+3(x)_2y+(8+2x)(y)_2. \tag{2}
```

The difference of the right and left sides is $`(10-z)(y)_2+(z-10)_+(z)_2\ge0`$.

Here are four more pointwise inequalities. In each row use

```math
\begin{aligned}
  (x)_3\ \ge\ &\alpha(1-z)+\beta(x)_2+\gamma xy+\theta(x)_2y\\
  &+\phi x(y)_2 + R B(z)+J C(z).
\end{aligned} \tag{3}
```

| Row | $`\alpha`$ | $`\beta`$ | $`\gamma`$ | $`\theta`$ | $`\phi`$ | $`R`$ | $`J`$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | $`20`$ | $`7`$ | $`14`$ | $`-3`$ | $`-2/3`$ | $`2`$ | $`0`$ |
| 2 | $`332/17`$ | $`117/17`$ | $`273/17`$ | $`-141/34`$ | $`-12/17`$ | $`1`$ | $`8/17`$ |
| 3 | $`16`$ | $`6`$ | $`51/4`$ | $`-27/8`$ | $`-3/8`$ | $`1`$ | $`1/4`$ |
| 4 | $`1245/41`$ | $`741/82`$ | $`1092/41`$ | $`-253/41`$ | $`-181/82`$ | $`1`$ | $`30/41`$ |

For a finite verification, test the $`63`$ points $`0\le x,y<8`$ other than the origin. When $`x\ge8`$ the slack is a polynomial of separate degrees at most $`3,2`$. Its mixed forward differences of orders $`0\le i\le3`$, $`0\le j\le2`$ at $`(8,0)`$ are all nonnegative. For $`0\le x<8`$, $`y\ge8`$, the differences in $`y`$ of orders $`0,1,2`$ at $`(x,8)`$ are all nonnegative. These sign tests suffice by expansion in binomial coefficients. The [check](check_mass.py) includes all evaluations.

## 3. The parameter rectangles

Put $`m=M-t`$ and $`U=(2-t)^3-6(m-1)(2-M)`$ as in the main text. Taking expectations in (2) and (3) and using (1) and the mixed moments gives $`r_i\le0`$ for all five quantities

```math
\begin{aligned}
  r_0&=D(M)-U-3m^2t-(8+2m)t^2,\\
  r_i&=\alpha(1-M)+\beta m^2+\gamma mt+\theta m^2t+\phi mt^2\\
  &\qquad+ R(29/50-M/5)+J/6-U \qquad (1\le i\le4).
\end{aligned}
```

Here $`R,J\ge0`$ and both signed cubic terms in the second line use equalities.

The following rectangles cover $`3/2\le M\le2`$, $`0\le t\le19/40`$. On each, the indicated $`r_i`$ exceeds $`1/250`$. The last two columns give the minima with respect to $`M`$ at the two endpoints in $`t`$.

| $`i`$ | $`t`$ range | $`M`$ range | left minimum | right minimum |
|---:|:---|:---|---:|---:|
| 0 | $`[0,.14]`$ | $`[1.5,2]`$ | $`1/80`$ | $`140047/4281250`$ |
| 1 | $`[.14,.20]`$ | $`[1.5,2]`$ | $`8753/375000`$ | $`37/750`$ |
| 2 | $`[.20,.44]`$ | $`[1.5,2]`$ | $`1519/51000`$ | $`1897/375000`$ |
| 4 | $`[.44,.475]`$ | $`[1.5,1.68]`$ | $`26427/256250`$ | $`9723471/131200000`$ |
| 2 | $`[.44,.475]`$ | $`[1.68,1.98]`$ | $`367913/6375000`$ | $`803453/163200000`$ |
| 3 | $`[.44,.475]`$ | $`[1.98,2]`$ | $`74131/1500000`$ | $`57979/9600000`$ |

In fact $`\partial_t^2 r_i`$ is affine and nonpositive at all four corners of the corresponding rectangle. Thus we can minimize first at the endpoints in $`t`$, and then minimize the remaining quadratic in $`M`$ by checking its endpoints and any interior vertex. This yields the table by rational arithmetic and proves the contradiction.
