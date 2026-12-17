# A kernel for large gaps

[Main results](README.md)

Take any finite strictly increasing list $`x_1,\ldots,x_n`$. Put $`g_i=x_{i+1}-x_i`$ for $`i<n`$. We prove an inequality using all the differences up to $`G=151/100`$, with

```math
b=1/2,\qquad r=7/24,\qquad D=24\cdot174.
```

The kernel is the autocorrelation of a step function. Use this list of 36 consecutive heights, extended by zero.

```math
\begin{array}{rrrrrrrrrrrr}
  3&4&4&3&1&0&-1&-3&-5&-6&-6&-6\\
  -4&0&3&5&6&5&6&6&5&1&-2&-4\\
  -6&-6&-5&-3&-2&-1&0&2&3&4&3&1
\end{array}
```

Write $`f(u)=a_i`$ on $`[i,i+1)`$, with indices starting at zero. Put

```math
K(t)=\int_{\mathbb R} f(u) f(u+24t)\,du.
```

It is even, supported on $`[-3/2,3/2]`$ and linear between consecutive knots $`j/24`$. Its nonnegative-side values $`k_j=\sum_i a_i a_{i+j}`$, starting at $`j=0`$, are

```math
\begin{array}{rrrrrrrrr}
  573&515&375&190&-6&-189&-340&-440&-474\\
  -433&-325&-171&0&151&249&293&293&261\\
  200&111&13&-74&-130&-151&-142&-112&-74\\
  -37&-7&17&35&44&40&28&13&3.
\end{array}
```

Thus $`K(b)=0`$ and $`\int_0^b K=-2023/48`$. In particular the profile is negative on average before $`b`$. For any subset $`S`$ of the points,

```math
0\le \tfrac12 K(0)|S|+\sum_{i<j,\ i,j\in S}K(x_j-x_i) \tag{1}
```

by integrating the square of a sum of translates.

For $`0\le g\le r`$ put $`U(g)=\max(\{0\}\cup\{-K(t):r+g\le t\le b\})`$. We need just the following comparisons.

```math
\begin{aligned}
  K(0)+293+2U(g)&\le D(b-g) &&(0\le g\le r),\\
  -K(t)&\le D(b-t) &&(r\le t\le b),\\
  K(t)&\le\min(293,D(t-b)) &&(t\ge b).
\end{aligned} \tag{2}
```

For the first, at $`g=j/24`$ for $`0\le j\le7`$ the left sides are

```math
1814,\quad1814,\quad1732,\quad1516,\quad1208,\quad866,\quad866,\quad866,
```

all at most $`174(12-j)`$. Between knots $`U`$ is convex on each segment, as the maximum of a constant and an affine function, or zero. For the rest compare the printed values and interpolate. An [integer check](lower.py) is included.

## Marking the endpoints

Mark the two endpoints of each gap at most $`r`$, and apply (1) to the marked set $`S`$. Define the compactly supported test for $`t>0`$ by

```math
P(t)=
\begin{cases}
  K(t)&t\le b,\\
  D(t-b)&b<t\le G,\\
  0&t>G.
\end{cases}
```

We claim that

```math
\sum_{i<j}P(x_j-x_i)
\ \ge\ D\sum_{i:g_i\le G}(g_i-b). \tag{3}
```

We prove this by bounding the right side of (1) from above. For distances at most $`b`$, begin with the full sum of $`K`$ on all pairs. To pass to marked pairs, we need pay only for missing negative terms. Each missing pair has distance greater than $`r`$.

* For a missing adjacent pair at distance $`g\in(r,b]`$, pay $`D(b-g)`$ by (2).
* For a missing nonadjacent pair at distance at most $`b`$ with left endpoint unmarked, its first gap exceeds $`r`$. Its last gap $`g`$ therefore satisfies $`g<b-r<r`$. Charge $`U(g)`$ to this last gap since the pair distance exceeds $`r+g`$. A given last gap receives at most one charge in this orientation. Two possible first gaps would be disjoint apart from endpoints and both have length greater than $`r`$, exceeding the available $`b`$ together. Reflect the argument for a missing right endpoint.

For distances above $`b`$, each nonadjacent marked pair costs at most $`P(t)`$, which is nonnegative there. Each adjacent marked pair above $`b`$ costs at most 293. Its left endpoint must have been marked from the preceding gap, so this costs at most 293 per gap of size at most $`r`$. The diagonal term in (1) costs at most $`K(0)`$ per such gap. Including the missing nonadjacent charges from both orientations, the total charged to each short gap $`g`$ is at most $`D(b-g)`$ by (2).

Altogether the upper bound consists of $`P`$ on every pair through distance $`b`$, $`P`$ on the nonadjacent pairs above $`b`$, and $`D(b-g)`$ on the gaps through $`b`$. This equals the left side of (3) minus the right side, as required. The estimate makes no assumption about the maximum local number of points.

## Passing to a sequence

For the first $`n`$ points of a sequence of mean gap one with Poisson pair correlations, the left side of (3) divided by $`n`$ tends to $`\int_0^G P(t)\,dt`$, by step approximation. The mean of all $`g_i-b`$ tends to $`1-b`$. Therefore

```math
\begin{aligned}
  \liminf_{n\to\infty}\frac1n\sum_{i<n:\ g_i>G}(g_i-b)
  &\ge 1-b-\frac{(G-b)^2}{2}+\frac{2023}{48D}\\
  &=\frac{2023}{48D}-\frac{201}{20000}
    >\frac1{25000}.
\end{aligned}\tag{4}
```

The same argument works for any $`G\ge3/2`$ since $`K`$ vanishes beyond $`3/2`$. The first line of (4) is strictly positive all the way up to, but excluding,

```math
\tfrac12+\sqrt{1+2023/100224}.
```

This proves the claimed limsup lower bound. A frequency estimate follows too. For $`T>0`$ put $`H=\sum_{i\le n}\mathbf1_{[x_i,x_i+T]}`$. Then $`\int H=nT`$ and

```math
\frac1n\int H^2=T+\frac2n\sum_{i<j}(T-x_j+x_i)_+
  \longrightarrow T+T^2.
```

Its support has length $`T+x_n-x_1-\sum_{i<n}(g_i-T)_+`$. Cauchy–Schwarz gives

```math
\limsup_{n\to\infty}\frac1n\sum_{i<n}(g_i-T)_+\le\frac1{1+T}.
```

At $`G=1.51`$ take $`T=50000`$ and use $`(g-b)\mathbf1_{g>G}\le(T-b)\mathbf1_{g>G}+(g-T)_+`$ in (4). This yields

```math
\liminf_{n\to\infty}\frac1n\#\{i<n:g_i>1.51\}
  >\frac{1/25000-1/50001}{50000-1/2}>4\cdot10^{-10}.
```
