# A uniform bound for a departure and an arrival

[Main results and proof index](README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integers, with no upper bound on their sizes. At every real center $`j/v`$ take the interval of length $`\ell_v=2/(Nv)`$ centered there. Take $`t`$ uniform modulo one and $`u`$ independently uniform on $`[h,2h]`$, for $`h>0`$. Count all intervals which contain $`t`$ but do not contain $`t+u`$ by $`D`$ and those containing $`t+u`$ but not $`t`$ by $`A`$. Use real lifts and count all the intervals, without any merging.

**Theorem.** Put

```math
S(h)=\sum_{v\in V}\min(vh,2/N),\qquad \epsilon=S(h).
```

For $`0<\epsilon\le1`$ we have the absolute estimate

```math
\mathbb E_{t,u} D A
  \ll \epsilon\,\big(\epsilon^{1/1000}+N^{-1/1000}\big). \tag{1}
```

The bound also applies to counts in which some of the intervals are omitted. In particular, averaged over the indicated separations, the cost of requiring both a departure and an arrival is $`o(\epsilon)`$ whenever $`N\to\infty`$ and $`\epsilon\to0`$. The estimate includes lists with any number of speeds in short arithmetic grids.

## 1. Pairs of intervals

Define

```math
\xi_v=h/\ell_v,\qquad x_v=\min(1,\xi_v),\qquad
\sum_v x_v=N\epsilon/2.
```

Consider speeds $`v\le w`$ with $`v=g a,w=g b`$ and $`g=\gcd(v,w)`$. Thus $`a,b`$ are coprime and $`a\le b`$. Write $`L=\ell_v`$, $`l=\ell_w`$ and $`\Delta=1/(g ab)`$. For the pair allow either order of departure and arrival. The difference between the two centers belongs to $`\Delta\mathbb Z`$ with multiplicity $`g`$ modulo simultaneous integer translation. A zero difference cannot contribute since intervals with the same center are nested.

For either order the expected contribution to $`D A`$ is always $`O(N^{-2})`$. Indeed if $`h\le L`$, the possible differences have absolute value at most $`3L`$. At most $`6L/\Delta`$ nonzero differences occur and each has overlap at most $`l`$. Use $`gLl/\Delta=4/N^2`$. If $`h>L`$, there are at most $`6h/\Delta`$ possible nonzero differences, and the overlap averaged in $`u`$ is at most $`Ll/h`$ by integrating the ordinary overlap of the two translated intervals.

Suppose now that $`\xi_v<1/16`$. For a departure on an interval of length $`d`$ with center $`z`$, we have $`d/2-u\le t-z\le d/2`$. For an arrival the corresponding bounds are $`-d/2-u\le t-z\le-d/2`$. The difference of arrival and departure centers therefore lies within $`2h`$ of $`(L+l)/2`$. It is positive. Thus a contributing pair must satisfy

```math
|nN-(a+b)|\le4\xi_v b,\qquad n\ge1\text{ integral},
  \qquad b\ge N/3. \tag{2}
```

There are at most $`1+4h/\Delta`$ possible differences and the overlap for each is at most $`\min(2h,l)`$. Multiplying by $`g`$, the contribution in either order is

```math
O\!\left(\frac{x_v x_w}{N^2}+\frac{x_w}{Nb}\right). \tag{3}
```

In particular it is $`O(x_w/N^2)`$ on (2). These calculations also give the crude total bound $`O(\epsilon)`$ by summing (3) and using the general pair bound for $`\xi_v\ge1/16`$.

## 2. A graph estimate

We recall the following consequence of the [maximizing graph calculation](../period-grid/power.md#1-reduced-prime-factors), in its unweighted form. Take any two speed intervals of ratio two containing $`m_1,m_2`$ speeds. On a bipartite graph of density $`\sigma>0`$ between them suppose $`ab\le B_0`$ on every edge, now using $`a,b`$ in the original side order. Then

```math
Z_0=\sigma^{5/2}m_1m_2\ll B_0. \tag{4}
```

There are positive integers $`z_1,z_2`$ and $`F_1,F_2`$ with $`F=F_1 F_2`$ such that

```math
F^{1/10}\ll B_0/Z_0,
```

and at least $`\gg Z_0 F^{-9/10}`$ edges have

```math
v=z_1 r/s,\quad w=z_2 j/k,\qquad
a=F_1 r k,\quad b=F_2 j s, \tag{5}
```

with positive integral variables and both endpoint fractions in lowest terms.

Indeed use the [graph extraction](../common-periods/gcd.md#2-extracting-a-rectangle-of-reduced-fractions) with exponents $`5/2,9/10`$ as in the maximizing graph calculation, omitting all weights on primes. There is no height restriction in that calculation. The graph maximizes a quantity within an absolute factor of

```math
(\sigma')^{5/2} m'_1m'_2 F^{9/10}
```

using the final density and sizes, with the additional factors on the bounded set of small primes. Its value is $`\gg Z_0`$. On at least half the edges the two endpoint representations have $`\operatorname{lcm}(v,w)=Z rj`$ for $`Z=\operatorname{lcm}(z_1,z_2)`$. Dividing by each endpoint gives (5) with $`F_1=Z/z_2,F_2=Z/z_1`$. On any speed interval of ratio two the number of endpoints with $`rs\le M`$ is $`O(M)`$, since $`r/s`$ is restricted to an interval $`[d,2d]`$ and hence $`r\le\sqrt{2dM}`$ and $`s\le\sqrt{M/d}`$. Likewise for $`jk`$. Thus one of these edges satisfies $`rs\gg\sigma' m'_1`$ and $`jk\gg \sigma' m'_2`$. Comparing $`B_0\gg F(\sigma')^2m'_1m'_2`$ with the objective gives both stated bounds and (4).

## 3. Reducing to a pair of scales

Set $`T=\min(N,1/\epsilon)^{1/1000}`$. We may assume $`T`$ is sufficiently large, by the crude bound of §1. In particular $`N\ge T^{1000}`$ and $`\epsilon\le T^{-1000}`$.

The pairs with $`\xi_v\ge1/16`$ cost $`O(\epsilon^2)`$ by the general pair bound in §1. For the others the product term of (3) costs $`O(\epsilon^2)`$. The second term for $`b>TN`$ costs $`O(\epsilon/T)`$. It remains to estimate

```math
\frac1{N^2}\sum x_w \tag{6}
```

over the edges $`v\le w`$, $`\xi_v<1/16`$, $`b\le TN`$ satisfying (2).

Take dyadic intervals $`X\le\xi_v<2X`$, $`Y\le\xi_w<2Y`$, so $`X\le Y`$. These are speed intervals of ratio two. Write $`m_X,m_Y`$ for their counts, $`a_X=m_X/N`$, $`y=\min(1,Y)`$ and $`b_Y=y m_Y/N`$. Both $`\sum_X\min(1,X)a_X`$ and $`\sum_Y b_Y`$ are at most $`\epsilon/2`$. On the graph in this block

```math
ab=(v/w)b^2\le B_0=2T^2 N^2 X/Y.
```

By (4) the number of edges is $`O(B_0^{2/5}(m_Xm_Y)^{3/5})`$. Thus the block contributes to (6) at most

```math
O\!\left(T^{4/5}X^{2/5}a_X^{3/5}
  b_Y^{3/5}\max(1,Y)^{-2/5}\right). \tag{7}
```

The sums satisfy

```math
\begin{aligned}
  \sum_{X<1} X^{2/5}a_X^{3/5}&\ll\epsilon^{2/5},\\
  \sum_Y b_Y^{3/5}\max(1,Y)^{-2/5}
  &\ll \epsilon^{3/5}(1+\log T)^{2/5}.
\end{aligned} \tag{8}
```

For the first estimate use $`a_X\le\min(1,\epsilon/X)`$ and sum two geometric series. For the second use $`b_Y\le Y`$ below $`\epsilon`$ and $`b_Y\le\epsilon`$ above one. On the intervening dyadic intervals use Hölder and $`\sum_Y b_Y\le\epsilon/2`$. There are $`O(1+\log T)`$ nonempty such intervals since any $`Y\le1`$ there satisfies $`Y\le N\epsilon`$.

In the first sum restricting to $`X<\epsilon T^{-10}`$ gains $`T^{-4}`$ relative to $`\epsilon^{2/5}`$. In the second sum restricting to $`Y>T^{10}`$ gains $`T^{-4}`$ relative to $`\epsilon^{3/5}`$. Thus these blocks together cost $`O(\epsilon/T^2)`$ by (7). The blocks $`X>\epsilon T^2`$ also cost $`O(\epsilon/T^2)`$ in (6) since the number of eligible $`v`$ is at most $`N/T^2`$. We have reduced to

```math
\epsilon T^{-10}\le X\le\epsilon T^2,\qquad
X\le Y\le T^{10}.
```

There are $`O((1+\log T)^2)`$ nonempty blocks. For $`Y\le1`$ again use $`Y\le N\epsilon`$ as well.

## 4. The boundary condition inside a rectangle

Suppose one remaining block has

```math
\sigma m_X m_Y\ge \epsilon N^2/(yT^3). \tag{9}
```

Since $`m_X\le N`$ and $`ym_Y\le N\epsilon`$, this gives $`\sigma\ge T^{-3}`$. Also $`m_X m_Y\ge N^2 X/(YT^5)`$, so

```math
Z_0=\sigma^{3/2}(\sigma m_Xm_Y)\ge N^2 X/(YT^{19/2})\ge N^2 X/(YT^{10}).
```

By §2, $`F\le T^{121}`$ for sufficiently large $`T`$. At least $`T^{-120}m_X m_Y`$ edges have (5), using $`Z_0\ge T^{-15/2}m_Xm_Y`$.

Discard from these edges those with $`rs<T^{-125}m_X`$ or $`jk<T^{-125}m_Y`$. By the box argument in §2, this costs $`O(T^{-125}m_Xm_Y)`$ edges. The remaining edges have

```math
rs\le B_0 T^{125}/m_Y\le T^{133}m_X,\qquad
jk\le T^{133}m_Y,
```

since $`B_0\le2T^7m_Xm_Y`$. The same box argument encloses all remaining quadruples in a single box with upper endpoints $`R,S,J,K`$ and

```math
R S\le T^{135}m_X,\qquad J K\le T^{135}m_Y.
```

Now (2) requires

```math
|nN-F_1rk-F_2js|\le8\epsilon T^3 N,\qquad 1\le n\le3T.
```

Moreover $`F_2 j s=b\ge N/3`$, so the larger of $`j,s`$ is at least $`\sqrt N/T^{62}`$. Suppose first $`j\ge s`$. At fixed $`n,r,s,k`$ the permitted interval for $`j`$ has length at most $`16\epsilon T^3 N/(F_2 s)`$. If it gives any edge, $`N/(F_2s)\le3J`$ and $`J\ge\sqrt N/T^{62}`$. Hence there are at most

```math
(48\epsilon T^3+T^{62}/\sqrt N)J
```

choices. When $`s>j`$ the same estimate with $`S`$ holds on fixing $`n,r,j,k`$. The remaining edges therefore number at most

```math
6T(48\epsilon T^3+T^{62}/\sqrt N)\,T^{270}m_Xm_Y
  =o(T^{-120}m_Xm_Y).
```

This contradicts (9).

Since $`x_w\le 2y`$, each remaining block now costs $`O(\epsilon/T^3)`$ in (6). Summing the blocks proves (1).
