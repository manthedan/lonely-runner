# Adding missing intersections by event averages

[Main theorem](README.md) · [Generic finite projective spaces](geometry.md)

Fix a real number $`q\ge2`$ and set $`a=1/q`$. We work with sequences indexed by a parameter $`n\to\infty`$. At a given stage there are $`O(n)`$ points and one event $`A_x`$ for each point, on a common probability space. The required law is that, uniformly on tuples $`S`$ of any fixed bounded size,

```math
\Pr(E_S)=q^{-r(S)}+o(1),\qquad
E_S=\bigcap_{x\in S}A_x, \tag{1}
```

where the exponents give simple matroid ranks. In particular the old law can be exact. We need simplicity and the rank axioms only up to each fixed tuple size, for all large enough $`n`$ depending on that size.

Here and below, obtaining probabilities within $`o(1)`$ of the possible values in (1) suffices to recover the ranks, except for checking simplicity. Indeed take $`r(S)`$ to be the unique exponent between zero and $`|S|`$ with this approximation. When adjoining a point, suppose the increments have been shown to be zero or one. An increment zero at $`S`$ means that $`E_S`$ is contained in the new event up to probability $`o(1)`$, so the increment stays zero over any superset of bounded size. These are the rank axioms in diminishing-increments form. Points with pair rank one have events equal up to $`o(1)`$, and conversely. Identify them, retaining any one representative. This is an equivalence relation by the rank axioms and does not affect the ranks.

Write $`\mathrm{cl}(S)`$ for the points whose adjunction does not raise rank. For rank $`j`$ fixed we have

```math
|\mathrm{cl}(S)|\le [j]_q=(q^j-1)/(q-1) \tag{2}
```

for all sufficiently large $`n`$. Otherwise take a bounded number strictly exceeding the right side and pass to a limit in the laws of just these events and $`E_S`$. The centered point indicators are orthogonal of squared norm $`\sigma^2=a(1-a)`$ and have inner product $`q^{-j}(1-a)`$ with the centered indicator of $`E_S`$. Bessel gives (2). Thus all arguments in bounded rank use only bounded tuple sizes. We can speak of lines, planes and their intersections as usual. A line is the closure of a pair and a plane the closure of a rank-three triple. Two lines meeting in a point span rank at most three.

**Extension lemma.** Given any fixed $`\delta>0`$, we may add $`O_{q,\delta}(n)`$ points, where the implicit bound also depends on the initial size constant. The enlarged family satisfies (1) and retains all old points and their ranks. For each old line $`L`$, among old lines $`M`$ coplanar with $`L`$, at most

```math
C_q(1+\delta n) \tag{3}
```

have no intersection with $`L`$ in the enlarged family. The constant in (3) is independent of the size constant.

## 1. Residuals on the lines

Define

```math
k_L=q+1-|L|,\qquad
R_L=1-\sum_{i\in L}\mathbf1_{A_i}+q\mathbf1_{E_L}-k_L/q.
```

For any fixed bounded tuple $`F`$ put $`c=|L\cap\mathrm{cl}(F)|`$, $`d=r(F\cup L)-r(F)`$. Formula (1) gives

```math
\mathbb E(R_L\mid E_F)=q^{1-d}-q^{-1}-(1-a)c+o(1). \tag{4}
```

Indeed the expected number of selected points of $`L`$ given $`E_F`$ is $`c+(|L|-c)a+o(1)`$, while $`\Pr(E_L\mid E_F)=q^{-d}+o(1)`$. Thus each $`R_L`$ is centered and orthogonal to every point indicator up to $`o(1)`$. Using (4) with a second line gives

```math
\sigma^{-2}\mathbb E R_L R_M=
\begin{cases}
  k_L & L=M,\\
  1 & L,M\text{ disjoint and coplanar},\\
  0 & \text{otherwise}
\end{cases} +o(1). \tag{5}
```

All estimates here are uniform.

Join two lines by an edge when disjoint and coplanar. In the neighborhood of each line an independent set has size bounded by a constant depending just on $`q`$. Indeed otherwise take a fixed number larger than $`(q-1)^2`$ of such neighbors and use (5) in the limit. Their vectors divided by $`\sigma`$ are orthogonal with squared norms at most $`q-1`$. Each has inner product one with the central vector of squared norm at most $`q-1`$, contradicting Bessel. In particular, among the neighbors of $`L`$ there are only $`O_q(1+\delta n)`$ lines $`M`$ with fewer than $`\delta n`$ common neighbors with $`L`$. The induced graph on those lines has maximum degree below $`\delta n`$ and hence an independent set of at least its size divided by $`1+\delta n`$.

## 2. A large family through the same missing intersection

Fix an edge $`L,M`$ with at least $`\delta n`$ common neighbors. Let $`\Pi`$ be the plane they span. Ignore common neighbors contained in $`\Pi`$, of which there are $`O_q(1)`$ by (2). For any other common neighbor $`B`$, the span of $`\Pi`$ and $`B`$ has rank four, since both $`L,B`$ and $`M,B`$ span rank three. Also $`B`$ misses every point of $`\Pi`$. If it met $`\Pi`$ in a point $`z`$, that point would be off $`L`$ and the plane through $`L,z`$ would contain $`B`$.

Group the remaining common neighbors by the rank-four flat they span with $`\Pi`$. Each group has size $`O_q(1)`$ by (2). Choose one from each group. Two choices $`B,C`$ from different groups are disjoint and coplanar. Their union with $`\Pi`$ has rank five, which rules out an intersection since any common point would be outside $`\Pi`$ and span the same rank-four flat with it. For coplanarity use

```math
r(B\cup C)
  \le r(L\cup B\cup C)+r(M\cup B\cup C)-r(\Pi\cup B\cup C)
  \le 4+4-5=3.
```

Adjoin $`L,M`$ to the choices. This gives a family $`\mathcal H`$ of size $`m\gg_q\delta n`$ of pairwise disjoint, pairwise coplanar lines.

Put $`Y=m^{-1}\sum_{B\in\mathcal H}R_B`$. By (5),

```math
\mathbb E Y=o(1),\qquad \mathbb E Y^2=\sigma^2+o(1).
```

Set $`T=m^{-1}\sum_{B\in\mathcal H}\mathbf1_{E_B}`$. Then

```math
\mathbb E T=a^2+o(1),\quad
\mathbb E T^2=a^3+o(1),\quad
\mathbb E YT=a^2(1-a)+o(1).
```

Consequently $`T=a(Y+a)+o(1)`$ in $`L^2`$ by expanding the square.

For each $`B\in\mathcal H`$, conditional on $`E_B`$, the mean of $`T`$ is $`a+o(1)`$ and the second moment is $`a^2+o(1)`$. Indeed two further distinct members $`C,D`$ give rank four together with $`B`$ unless $`D`$ lies in the plane spanned by $`B,C`$, leaving only $`O_q(1)`$ choices per $`C`$. Thus

```math
\mathbb E[T(T-a)^2]=o(1).
```

Since $`0\le T\le1`$, it follows that $`T/a`$ is within $`o(1)`$ in $`L^2`$ of the indicator of the event $`A_{\mathcal H}=\{T>a/2\}`$. We have proved

```math
\mathbf1_{A_{\mathcal H}}=a+Y+o(1)\quad\text{in }L^2. \tag{6}
```

Moreover $`\Pr(A_{\mathcal H}\mid E_B)=1+o(1)`$ for every $`B\in\mathcal H`$. In particular the new point will be on $`L`$ and on $`M`$.

## 3. Simultaneous extension

Adjoin one such event for each qualifying edge. To verify the joint probabilities it suffices to take any bounded number of the new events, one at a time, with errors uniform in those choices. Suppose (1) holds for the old points and the new ones considered so far. We can identify duplicates as necessary. For the next event use its family $`\mathcal H`$ of **original** disjoint sets of points, of rank two each. Their enlarged closures are allowed to meet.

Take any bounded tuple $`F`$ of the points already considered. Formula (4) still holds for the original sets $`B\in\mathcal H`$, with $`c`$ counting just the original points in $`B\cap\mathrm{cl}(F)`$. By (2) only $`O_{q,|F|}(1)`$ members meet $`\mathrm{cl}(F)`$ in this sense, so we can ignore them in the average. Of the rest, each has

```math
r(F\cup B)-r(F)=1\quad\text{or}\quad 2.
```

All but $`O_{q,|F|}(1)`$ give the same value. To see this, write $`j=r(F)`$. If there are more than a sufficiently large bounded number giving one, take two of them $`B,C`$ with $`r(F\cup B\cup C)=j+2`$, possible by (2). Each $`D\in\mathcal H`$ outside $`\mathrm{cl}(F\cup B\cup C)`$ gives

```math
\begin{aligned}
  r(F\cup D)&\le
    r(F\cup B\cup D)+r(F\cup C\cup D)-r(F\cup B\cup C\cup D)\\
  &\le(j+2)+(j+2)-(j+3)=j+1
\end{aligned}
```

by pairwise coplanarity. Again only boundedly many are contained in the indicated flat.

Averaging (4) and applying (6) now gives $`\Pr(A_{\mathcal H}\mid E_F)`$ within $`o(1)`$ of either $`1`$ or $`a`$, giving an increment $`d(F)`$ of zero or one for the new point. This checks the old increments as well. When adding an old point $`u`$ after the new one, an old increment zero stays zero by event containment. Otherwise the increment is $`1+d(F\cup\{u\})-d(F)`$, which is zero or one since $`d`$ is nonincreasing by the same containment. Thus the induction gives the rank axioms in any order. In particular this argument verifies the joint rank law for the entire extension up to every fixed tuple size, as it tests every such tuple. There is no identification with an old point by the orthogonality in §1 and (6). After identifying equivalent new points, each old line supports at most $`q+1`$ new points and each new point occurs on $`\gg_q\delta n`$ old lines. There were $`O(n^2)`$ old lines, so the number of new points is $`O(n)`$ with the allowed dependence of the constant. This proves the extension lemma.
