# Weighted windows for even inputs

[Main results and proof index](README.md)

We complete [the parity argument](parity.md) for $`1/4<C\le1/2`$, using its notation. All tests below are instances of (7) there.

## 1. Weighted inequalities

For $`1/4\le C_-\le C\le C_+\le1/2`$ take a finite collection of tests. Each test chooses $`k\in\{1,2\}`$, an interval $`S<s<T`$ with $`0<S<T`$ and $`kT\le C_+`$, an angle $`a(s)=A-2s`$, a pair $`0\le b<c\le1`$ and a positive weight $`p`$. Require throughout this interval

```math
1/(k+1)\le a(s)\le1/k,\qquad
a(s)(1-s+cs)\le 1-s. \tag{1}
```

The endpoint checks suffice because the second left side is convex.

Let $`U_k(s)`$ be the sum of weights on intervals containing $`s`$ at that $`k`$, and suppose

```math
U_1(s)+U_2(s)+U_2(s/2)/2\le1 \tag{2}
```

almost everywhere. For each parity $`i`$ write $`K_i(x)`$ for the sum over tests of

```math
p\sum_{\substack{1\le q<x\\q\equiv i\bmod2}}
\int_S^T 1_{\{|(A-2s)x-q|\le s\}}
  \frac{N_q(s,x)}{q(c-b)}\,\frac{ds}{s}. \tag{3}
```

The integer count $`N_q`$ is defined in [the even-input argument](parity.md#4-even-inputs). Put $`P_0=\sum p(T-S)`$.

Integrate (7) of the parity argument on each test interval and sum with the weights. The left side becomes

```math
\int_0^{C_+} (U_1(s)+U_2(s)+U_2(s/2)/2)\,h(s)\,ds
  -\int_0^{C_+} U_2(s)\,ds.
```

Since $`0\le h\le1`$ and $`h=0`$ almost everywhere above $`C`$, this is at least $`\int_0^{1/2}h-C_++P_0`$, by (2). Therefore

```math
\int_0^{1/2}h
  \le C_+-P_0+\sum_i\int_{X_i} K_i F_i.
```

For $`\lambda>0`$, define

```math
E=\sum_i\int_{X_i}(K_i+\lambda-w_i)_+.
```

Since $`0\le F_i\le1`$ and $`\sum_i\int_{X_i}F_i=C`$, the desired strict inequality follows from

```math
C_+-P_0+E<\lambda C_-. \tag{4}
```

## 2. Data and tail estimate

The [integer data](angles.txt) have three blocks. The header of each is

```math
n/2,\quad n C_+,\quad 1000\lambda,\quad96C_-,
  \quad\text{number of tests}.
```

Each test is one row

```math
k,\quad j,\quad n A,\quad3b,\quad3c,\quad10^7 p,
  \qquad S=j/n,\quad T=(j+1)/n.
```

The [checker](check_angles.cpp) verifies (1), (2) and that the three ranges cover $`[1/4,1/2]`$.

For $`x\ge240`$ any contributing $`q`$ satisfies $`q\ge x/3-1\ge79`$. Thus

```math
\frac{N_q}{q(c-b)}\le1+\frac3{79}.
```

After applying this bound, substitute $`t=(Ax-q)/s-2x`$ on each angular interval. The measure $`ds/s`$ becomes $`|dt|/(2x+t)`$ on a subinterval of $`[-1,1]`$. At fixed $`t`$ there are at most

```math
1+(2x+t)(T-S)/2
```

integers of the required parity given $`S<(Ax-q)/(2x+t)<T`$. Hence

```math
K_i(x)\le P_0(1+3/79)(1+2n/479)\le1-2/240-\lambda
  \le w_i(x)-\lambda,
```

where the middle comparison is checked on the data. This leaves $`x<240`$.

## 3. Enclosing a whole cell

Work on $`x`$ in an open interval $`(L,R)`$ inside $`(m-1,m)`$ with $`2\le m\le240`$, keeping only $`i=1`$ when $`m=2`$. Endpoints have measure zero. For a lower bound on $`w_i`$ allow the discount in [the matching argument](parity.md#2-matching-the-upper-half) if $`R>b_m`$. In (3) consider only

```math
(A-2T)L-T\le q\le(A-2S)R+T,\qquad 1\le q\le m-1.
```

Whenever the angular test holds the allowable $`s`$ lie in

```math
u=\max\left(S,\frac{AL-q}{2L+1}\right)
\ \le s\le\
\min\left(T,\frac{AR-q}{2R-1}\right)=v. \tag{5}
```

Indeed both rational functions of $`x`$ are increasing in the weak sense since $`A\le2`$.

Write $`q(c-b)=d+r/3`$ with $`d`$ integral and $`0\le r\le2`$ integral. For $`q>12`$ use $`N_q\le\lceil q(c-b)\rceil`$. Otherwise use

```math
N_q(s,x)\le d+\sum_{l\ge0}
1_{\{M<(3x-3q)/s<M+r\}},\qquad M=3l+3qb.
```

To see this split the counting interval for $`(x-q)/s-l`$ into its initial part $`(qb,qb+r/3)`$ and its remaining part of length $`d`$, including the split point in the latter. The latter contains at most $`d`$ terms. For $`r>0`$ each extra indicator restricts (5) further to

```math
\frac{3(L-q)}{M+r}\le s
  \le\frac{3(R-q)}{M}, \tag{6}
```

omitting the upper bound if $`M=0`$. Thus it suffices to enumerate $`M=3qb,3qb+3,\ldots`$ satisfying $`M u<3(R-q)`$ and $`(M+r)v>3(L-q)`$. The checker may begin slightly earlier by using the floor of $`3(L-q)/v-r`$, increasing the starting value to satisfy the progression.

For any resulting interval with endpoints $`0<U<V`$, we use convexity to bound

```math
\int_U^V\frac{ds}{s}
  \le\frac{(V-U)(V+U)}{2UV}. \tag{7}
```

Empty intervals contribute zero.

## 4. Exact arithmetic and output

The checker rounds the $`s`$ endpoints of (5) and (6) outwards to multiples of $`10^{-8}`$, using zero as a floor on angular numerators. It rounds each weighted contribution from (7) up to a multiple of $`1/P`$ with $`P=10^{10}`$, and rounds the lower bound on $`w_i`$ down on this grid. It starts on each $`(m-1,m)`$, bisecting unless the resulting upper bound for $`K_i+\lambda-w_i`$ is nonpositive. At width $`1/X`$, $`X=16384`$, any positive upper bound times this width is included in the bound for $`E`$.

Here are size bounds for the signed integer operations on the data. The scaled horizontal endpoints are at most $`240X`$, $`n\le96`$, $`nA\le192`$ and $`q\le240`$. In (5) the rounded numerator products are below $`10^{17}`$. In (6) only $`q\le12`$ occurs and the lower bound on $`q`$ gives $`L\le3(q+1/2)`$, so $`R<39`$. Since $`u`$ after rounding down exceeds $`.0104`$, there are at most $`4000`$ progression terms, with $`M<12000`$. The products in these endpoint tests are below $`10^{17}`$. The weighted fraction in (7) uses signed 128-bit integers. Its numerator is at most

```math
3\cdot240\cdot10^7\cdot P\cdot 2(10^8)^2<2\cdot10^{36}
```

and the denominator is at most $`2\cdot10^7\cdot240\cdot3(10^8)^2`$. The checker bounds each rounded result by $`10P`$. Thus a cell's scaled sum is bounded by $`10P\cdot240(240+12\cdot4000)<2\cdot10^{18}`$, fitting signed 64-bit integers. Smaller counts and sums in each cell also fit.
The positive-leaf sum in units of $`1/(PX)`$ uses signed 128-bit integers and is below $`480X\cdot 2\cdot10^{18}`$. The checker verifies $`E\le1`$ with this sum before clearing (4) by $`96000PXn\cdot10^7`$. Thus the final products including the output precision are below $`10^{35}`$.

The resulting checks give the following bounds, where the margin is the right side of (4) less its left side.

| $`C_-`$ | $`C_+`$ | $`\lambda`$ | Tests | Upper bound on $`10^{10}E`$ | Lower bound on $`10^6`$ times margin |
|---:|---:|---:|---:|---:|---:|
| $`44/96`$ | $`48/96`$ | $`.250`$ | 203 | 4,399,905 | 1,806 |
| $`37/96`$ | $`44/96`$ | $`.278`$ | 191 | 1,142,539 | 6,188 |
| $`24/96`$ | $`28/72`$ | $`.287`$ | 131 | 911,099 | 1,699 |

This proves (4) in every case.
