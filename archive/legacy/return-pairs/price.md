# A finite pricing scheme for the mixed decomposition

[Main results and proof index](README.md)

We derive a sufficient system of inequalities for excluding almost coverage. The [certificate](certificate.txt) supplies the coefficients. The argument only requires one conditional distribution at the original time, together with the two-time moment identities and the bounds from intermediate displacements.

## 1. Moments

Use [the two-time setting](barrier.md#1-variables) with [the displacement rule](global.md#1-choosing-one-displacement), so $`0<s=b+u\le1/5`$. Use the [line probability theorem](../line-probabilities/README.md#2-the-law) and the [pair threshold](threshold.md) throughout. In the notation of those results, $`X`$ counts sparse winners, $`T`$ counts structural winners elected separately in the classes, and $`m,t`$ are the respective means. We have

```math
1\le m,\qquad 5/9\le t,\qquad M=m+t\le2,\qquad
\mathbb E (X)_3\le W_3=(2-t)^3-6(m-1)(2-M).
```

The first two inequalities follow from [sparse strictness](../dilation-mean/README.md#1-the-theorem) and [coupled mass](../coupled-mass/README.md#2-the-mass-bound) since winners elected in the full structural union win in their classes. Write $`w_0=\lim 2|W|/N`$ after extraction. Then $`m\le w_0\le2-t`$ and [the sparse cubic estimate](../rank-cutoff/counts.md#3-a-capped-cubic) gives

```math
\mathbb E(X)_3\le w_0^3-6(m-1)(w_0-m)\le W_3.
```

The function on the right of the first inequality is increasing in $`w_0\ge m`$, since $`3m^2-6(m-1)>0`$.

Here $`(x)_j=x(x-1)\cdots(x-j+1)`$ and $`(x)_0=1`$. Write

```math
\lambda=\sum_i p_i,\quad g=\sum_i p_i^2,\quad
e=\sum_i p_i^3,\quad f=\sum_i p_i^4,\quad d=\mathbb E g.
```

The first-moment and weighted product laws give

```math
\mathbb E(1,\lambda,\lambda^2-g,g,\lambda g-e,g^2-f,(X)_2T)
  =(1,t,t^2,d,td,d^2,m^2t). \tag{10}
```

In particular each term is integrable and $`0\le d\le t`$. Only the unconditional mixed cubic in (10) is used.

Condition on $`Z=(p_i)_i`$ and distinguish the first indicator $`i=I_1`$ from the rest $`j=T-i`$. Put $`p=p_1`$, $`r=\lambda-p`$ and $`x=X`$. The conditional moments used are

```math
\begin{aligned}
  L(x,i,j)&=(1,x,(x)_2,j,(j)_2,(j)_3,xj,x(j)_2,
    i,ij,i(j)_2,xi,xij),\\
  A&=(1,m,m^2,r,\tau,\sigma,mr,m\tau,p,pr,p\tau,mp,mpr),\\
  \tau&=r^2-(g-p^2),\qquad \sigma=r^3-3r(g-p^2)+2(e-p^3),\\
  \mathbb E[L\mid Z]&=A.
\end{aligned} \tag{11}
```

These follow from independence on any three different lines given $`Z`$, the first sparse moment after observing any two lines, and $`\mathbb E[(X)_2\mid Z]=m^2`$. Only conditional finiteness of the third factorial moment of $`j`$ is needed. No integration of $`\sigma`$ over $`Z`$ will be used.

Use the improved $`c_k=1/2+1/(4k-2)`$ from [the last sparse departure](last.md), with $`c_\infty=1/2`$. For any constants $`h\ge1`$ and positive integers $`k`$ or $`k=\infty`$, write

```math
L_{hk}(x,y)=h\,\min\{k,(x-1)_+\}1_{\{y=0\}},\qquad
A_{hk}=\min\left\{h,\frac{2-p}{2-2p}\right\}
[b(1-p)(1-r)-c_k b^2]_+,\qquad y=i+j.
```

At $`p=1`$ the clipped factor is $`h`$. For $`h=7/5,11/5`$ respectively set $`\xi_h=1/2,17/25`$. By [the second endpoint estimate](end.md#4-exhaustion-and-constants) there are nonnegative $`Z`$-measurable variables $`W_h`$ satisfying

```math
W_h+\mathbb E[L_{hk}(x,T)\mid Z]\ge A_{hk},
  \qquad \mathbb E W_h\le \xi_h b u. \tag{12}
```

One may take the maximum of the positive deficits. We use $`h=7/5,11/5`$ and $`k=1,2,\infty`$.

## 2. Integral prices at two endpoints

Write $`R=(H,B,C,D,E,F)`$ and $`\mu=(m-b,b,b,t-u,u,u)`$. Let $`\alpha`$ range over the nonnegative multi-indices on these six coordinates of total degree at most two or total degree three with both triples of coordinates represented. Use

```math
(R)_\alpha=\prod_{\ell=1}^6(R_\ell)_{\alpha_\ell}.
```

We have $`\mathbb E (R)_\alpha=\mu^\alpha`$. Average each such polynomial with its image under the simultaneous swap $`B\leftrightarrow C`$, $`E\leftrightarrow F`$. The expectation remains the same. Use one representative from each orbit and write this vector of polynomials as $`P(R)`$.

Use a score $`S(x,y)`$ on the two endpoint counts. Give the event that no interval is common to the two times a coefficient $`-w_*`$ with $`w_*\ge0`$. For a real vector $`w`$ require

```math
w\cdot P(R)-w_*1_{\{H+D=0\}}\le \tfrac12[S(H+B,D+E)+S(H+C,D+F)] \tag{13}
```

for all six nonnegative integer counts with both endpoint totals at least one. Using [the bound on the common interval event](mesh.md) and stationarity, we get

```math
\mathbb E S(X,T)\ge w\cdot P_0-\tfrac12w_*s^2,
```

where $`P_0`$ lists the products of means for the 38 orbits. The basis functions for the score are

```math
\begin{gathered}
\big(1_{\{x\ne 1,2\}}\big)|y-1|+\tfrac12 x(x-3)_+y,\\
1_{\{x=i,y=j\}}\quad(0\le i,j\le2,\ i+j>0),\\
y\,1_{\{x=i\}},\quad (y)_2\,1_{\{x=i\}},\qquad
x\,1_{\{y=i\}},\quad (x)_2\,1_{\{y=i\}}\quad(0\le i\le2).
\end{gathered}
```

All are integrable by (10) and the moment laws. The score can use real coefficients of either sign.

For an exact sufficient test take $`R_\ell\in\{0,1,2,3\}`$ with both totals positive. At each such vector check that the right side of (13) minus the left has nonnegative forward differences of every total order from zero through three in the coordinates at three. These checks suffice because on increasing those coordinates the difference is a polynomial of total degree at most three. Expand exactly in products of binomial polynomials by repeated finite differences. Every unbounded vector is reached from its coordinatewise truncation at three, which still has both totals positive.

## 3. Limiting angular and independent costs

Use finitely many $`0<\gamma\le1/2`$. Write

```math
B_\gamma(a)=\sum_{k\ge1}(\gamma a-k)_+,\qquad
I_n(s)=(n-1)(n-s)_+\max\{n,3(s-1)\}.
```

Here $`s`$ is a plane occupancy, unrelated to the displacement parameter. For any nonnegative $`c,\beta_\gamma`$ put

```math
J(n)=\min_{2\le s\le\max(n,2),\ s\text{ integral}}
  \left(c I_n(s)+\sum_\gamma\beta_\gamma B_\gamma(s)\right).
```

Then

```math
\mathbb E J(T)\le c(2-m)^3+
  \frac{\pi^2}{12}\sum_\gamma\beta_\gamma\gamma^3 t^2.
\tag{14}
```

Indeed take the largest occupancy of a plane in a fixed finite merger, assigning size two if there is no pair in a common factor. In that case the angular price is zero because $`2\gamma\le1`$. If $`T\le2`$, both prices vanish for this choice. The independent triple lower bound (7) of [the projective theorem](../projective-tail/README.md#4-independent-triples) and its raw cubic upper bound supply the first cost since the structural raw mean is at most $`2-m`$. For the second use the [occupied-line estimate](../projective-tail/lines.md), bounding the sum of squares by the square of the total winning mean. The estimate applies to the separate fresh election used here. In the countable case take Fatou along the almost surely increasing endpoint counts. This proves (14) without any need for compatible geometric observations at successive stages.

A polynomial lower bound for large counts is

```math
J(n)\ge \frac12\sum_\gamma\beta_\gamma(\gamma^2 n^2-\gamma n)
  \quad(n\ge Y)
  \quad\text{if}\quad
c(Y-1)\ge\left(\frac23+\frac1{2Y}\right)\sum_\gamma\beta_\gamma\gamma^2.
\tag{15}
```

Indeed, $`B_\gamma(s)\ge(\gamma^2s^2-\gamma s)/2`$ by summing the first $`\lfloor\gamma s\rfloor`$ terms. The difference is $`\{\gamma s\}(1-\{\gamma s\})/2`$ with braces denoting fractional part. It is enough to absorb the possible loss $`\frac12(n-s)(n+s)\sum_\gamma\beta_\gamma\gamma^2`$ by $`c I_n(s)`$. The ratio $`(n+s)/(2\max(n,3(s-1)))`$ is at most $`2/3+1/(2n)`$ by splitting at $`s=1+n/3`$.

## 4. A sufficient collection of inequalities

Let $`z=(z_0,\ldots,z_5)`$ and use a reference $`t_0`$ to write

```math
U(Z)=(1,\lambda,\lambda^2-g,g,(\lambda-t_0)g-e,g^2-f),
  \qquad U_0=(1,t,t^2,d,(t-t_0)d,d^2).
```

Let $`a`$ be a real number and $`w_h`$ nonnegative. Define the one-time cost

```math
\Phi(x,y)=(x)_3-a(x)_2y+J(y)-S(x,y).
```

Suppose for every profile we can choose a vector $`v`$ and numbers $`v_{hk}`$ satisfying

```math
\begin{aligned}
  v\cdot L(x,i,j)+\sum_{h,k}v_{hk}L_{hk}(x,i+j)&\le\Phi(x,i+j),\\
  v_{hk}\ge0,\qquad\sum_k v_{hk}&\le w_h.
\end{aligned} \tag{16}
```

Use all $`i\in\{0,1\}`$ and nonnegative integers $`x,j`$ with $`x+i+j\ge1`$. For a chosen integer $`X_*\ge3`$ it suffices to check $`x\le X_*`$, $`y=i+j\le Y`$, using (15) instead of $`J(y)`$ at and above $`Y`$, and to check nonnegative differences up to order three in any coordinate at its cap exactly as in §2. At fixed $`i`$ the unbounded coordinates here are $`x,y`$. For the $`y`$ cap take $`Y\ge4`$.

Choose a real $`\delta`$ and suppose also that

```math
v\cdot A+\sum_{h,k} v_{hk}A_{hk}
  \ge z\cdot U-\delta(1/2+\lambda^2). \tag{17}
```

By (11), (12), (16) and the integrability of the original quantities this gives

```math
\mathbb E[\Phi(X,T)\mid Z]+\sum_h w_h W_h
  \ge z\cdot U-\delta(1/2+\lambda^2).
```

The displayed bound no longer contains the local multipliers. It is valid pointwise in the conditional law, with no integrability requirement on the weighted conditional cubic. We have $`J(T)=O(1+T^2)`$ from choosing $`s=T`$ at $`T\ge2`$. Taking expectations now contradicts the sparse cubic upper bound if

```math
\begin{aligned}
  &z\cdot U_0+a m^2 t+w\cdot P_0-c(2-m)^3
    -\frac{\pi^2}{12}\sum_\gamma\beta_\gamma\gamma^3 t^2\\
  &\qquad-\sum_h w_h \xi_h b u-\tfrac12 w_*s^2
    -\delta(1/2+t^2+d)>W_3.
\end{aligned} \tag{18}
```

The [integer checks](integer.md) verify (13), (15) and (16). The [profile checks](profiles.md) verify (17) for a common choice of the prices within each parameter box, using $`\delta=0`$. Finally the [global checks](global.md) verify (18) and coverage of the parameter domain. Each admissible set of parameters therefore leads to a contradiction.

## 5. The residual probabilities

Set $`q=\min(p,r)`$. For $`r>0`$ use the probability measure with mass $`p_i/r`$ at each $`p_i`$ for $`i>1`$. Write its integration by brackets, so

```math
g=p^2+r\langle x\rangle,\qquad
e=p^3+r\langle x^2\rangle,\qquad
f=p^4+r\langle x^3\rangle.
```

Its support is in $`[0,q]`$. At $`r=0`$ all the terms multiplied by $`r`$ are zero. After moving the right side of (17) to the left, the result has the form

```math
C_0 + C_1\langle x\rangle + C_2\langle x^2\rangle
  + C_3\langle x^3\rangle + H\langle x\rangle^2. \tag{19}
```

In particular $`C_3=r z_5`$ and $`H=-r^2 z_5`$. We can enlarge the allowed measures to every probability measure on this interval. To minimize, hold the first moment fixed and take the lower convex envelope of $`C_2 x^2+C_3 x^3`$. For $`C_3<0`$ this follows the cubic up to the point

```math
h=\min\{q,\max(0,(-C_2/C_3-q)/2)\}
```

and then uses the chord from there to $`q`$. For an interior join, subtraction of that line from the cubic gives $`(-C_3)(q-x)(x-h)^2`$. At $`h=q`$ the cubic is convex on the interval. At $`h=0`$ subtraction of the chord gives $`x(x-q)(C_2+C_3(x+q))\ge0`$. If $`C_3=0`$, take the quadratic itself when $`C_2\ge0`$ and the endpoint chord otherwise. For $`C_3>0`$ one can reflect $`x\mapsto q-x`$ before this calculation. The profile checker uses this calculation only to choose candidate witnesses and tangents. Its acceptance test is a separate polynomial lower bound with directed rounding.

For finite ranges in $`p,r`$ one can first choose $`q=p`$ or $`q=r`$, either being a valid enlargement, and scale the residual measure to $`[0,1]`$. The resulting coefficients are polynomial apart from the impulse terms. Split $`p`$ at the clipping points for each $`h`$. For each $`A_{hk}`$ one may use the lower bound zero or drop the positive part. In the latter bound the unsaturated expression is

```math
b(1-p/2)(1-r)-c_k b^2\left(\frac12+\frac1{2(1-p)}\right)
```

and the saturated expression is $`h[b(1-p)(1-r)-c_k b^2]`$. Each is separately concave in $`p,b`$ and affine in $`r`$, so its rectangular multilinear interpolation from corner values is a lower bound. The remaining terms are polynomial. Nonnegative Bernstein controls, checked as in (19) at every control, prove (17) throughout a rectangle. For $`r`$ unbounded use $`q=p`$ and $`v`$ with zero coefficient on $`(j)_3`$, discard the impulse terms, multiply by $`1/r^2`$ and work in $`1/r`$. This again gives polynomial coefficients.
