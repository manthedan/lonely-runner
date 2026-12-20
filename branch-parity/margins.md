# Degree and incidence margins

[Paths](paths.md) · [Assignments](assign.md)

## 1. Inequalities at the two ends

With the [parameters of Paths](paths.md#3-number-of-residue-lines) we have

```math
2u>g,\qquad m>2(g-u). \tag{9}
```

Indeed (8) gives

```math
2u-g\ge 1-n(T+\rho)-2w
  +2(k-1)\theta+2(k+1-b)\delta.
```

If $`\delta=\theta=\rho`$, use $`2(k-1)+2(k+1-b)=2n`$ and $`2w\le n\rho`$. If $`\delta=0,\rho=(\beta-2T)_+`$, use $`n(T+\rho)+2w\le n\beta`$, since either $`\rho=0`$ or $`T+\rho=\beta-T`$ and $`w\le T`$. This proves the first inequality.

Again by (8),

```math
\begin{aligned}
  m-2(g-u)\ge{}& n-2-a-(2k-2)T-(k+1-b)\rho-2w\\
  &\quad +2(k-1)\theta+(k+3-2b)\delta \\
  \ge{}& n-2-a-L\beta.
\end{aligned}
```

For the last inequality when $`\delta=\theta=\rho`$, use $`w\le\rho`$. In the other case with $`\rho>0`$ the loss is at most

```math
2kT+(k+1-b)(\beta-2T)\le (k+1-b)\beta
```

by $`w\le T`$ and $`b\le1`$. When $`\rho=0`$ the comparison follows from $`L\ge2k-2`$. Now $`a\le(3-\beta)h_n`$, and

```math
n-2-(3-\beta)h_n-L\beta>0
```

since $`L>h_n`$ and equality holds at $`\beta=1/n`$. This proves (9).

## 2. Degree two in the point bound

At a fixed endpoint pair choose one incidence per occurring prime at each point, retaining $`\gtrsim P^u`$ primes per point. As in [Prime Paths Lines §1](../prime-paths/lines.md#1-one-incidence-per-prime) fix small $`\epsilon>0`$ and put

```math
d=g-u+\epsilon,\qquad b_0=m-d-\epsilon.
```

Here $`u\le1`$ by the prime count. By (9) take $`\epsilon`$ small enough that

```math
2d+\epsilon<m,\quad
b_0>g-u,\quad 2b_0>m.
```

Except for a fixed power saving in the number of points, each point belongs to an ordinary rational line containing at least $`P^{b_0}`$ points. Indeed otherwise take $`\asymp_*P^m`$ exceptional points on a subsequence at one endpoint pair. Apply the [line criterion of Line Sieve](../line-sieve/valuation.md#2-a-dimension-criterion) to these points. At each prime the groups of rows of the determinant using each prescribed line are disjoint. Their total number is $`\lesssim P^g`$. Each row belongs to $`\gtrsim P^u`$ groups, with $`2u>g`$ and $`d>g-u`$, so the points lie on a nonzero homogeneous polynomial of degree $`\asymp_*P^d`$.

Factor over the reals. The points are in the affine chart $`A\ne0`$ with coordinate heights at most $`P^{k+2}`$. On an irreducible component of degree $`D`$ meeting the chart, [Binyamini, Cluckers and Novikov, Theorem 1](https://arxiv.org/pdf/2302.04209#page=2) bounds the number of such points by

```math
\ll D^2 P^{2(k+2)/D}(\log P)^{O(1)}.
```

Indeed dehomogenizing at $`A`$ preserves degree and irreducibility for a homogeneous irreducible factor other than $`A`$. Thus the components of degrees at least $`2(k+2)/\epsilon`$ together contain $`\lesssim P^{2d+\epsilon}`$ points.

On each remaining nonlinear component the point bound is $`\lesssim P^{g-u}`$. For completeness, an irreducible real factor splitting over $`\mathbb C`$ has its real zeros on the intersection of distinct conjugate factors, so gives only a bounded number of points by Bézout. For a component irreducible over $`\mathbb C`$ use [the bounded-degree reduction in Line Sieve](../line-sieve/curves.md#3-bounded-component-degree). If the component has more than a fixed number of points, outside a subpower number of primes every prescribed line meets its reduction in boundedly many directions. Split the chosen incidences at these good primes by prime, line and direction. The number of classes is $`\lesssim P^g`$, and two points share only subpower many classes by a nonzero minor and the single chosen incidence per prime. Thus for $`J`$ points the number $`U`$ of good incidences satisfies

```math
U^2\lesssim P^g(U+J^2),\qquad U\gtrsim J P^u,
```

giving the bound by (9).

Together the nonlinear components and lines with fewer than $`P^{b_0}`$ exceptional points account for at most

```math
\lesssim P^{2d+\epsilon}+P^{d+g-u}+P^{d+b_0}
```

points. This saves a power against $`P^m`$, and a line containing $`P^{b_0}`$ exceptional points would be rational, which is impossible.

## 3. Restoring all lifts

Now apply [Prime Paths Lines §2](../prime-paths/lines.md#2-restoring-all-incidences) with $`w`$ in place of its lift exponent $`\rho`$. Explicitly, after removing the exceptional points assign each remaining point to an ordinary rational line containing at least $`P^{b_0}`$ points. Their sizes sum to $`\lesssim P^m`$ by pairwise intersection and $`2b_0>m`$. Among all incidences at a line with $`J`$ points, those whose prescribed line fails to coincide with its reduction number at most

```math
\lesssim P^g+J P^{(g+w)/2}.
```

Indeed such an incidence forces a unique residue direction by intersecting the two lines. At a given point, prime and pair of endpoint digits there are subpower many lifts by (6). Two points share such classes for only subpower many primes and at most $`\lesssim P^w`$ classes per such prime by the full multiplicity bound. This gives the estimate by Cauchy–Schwarz. It saves a power against $`J P^\eta`$ by $`b_0>g-u`$ and $`2\eta=2u+2w>g+w`$.

After pruning paths with few remaining incidences, we therefore have $`\gtrsim E`$ incidences, with $`\gtrsim P^\eta`$ per projected path. At all of them the ordinary line reduces to the prescribed one. We [turn this into assignments](assign.md).
