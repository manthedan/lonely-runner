# A single line per grid

[Main results and proof index](README.md)

## 1. A test on an arbitrary mask

We first give a short proof of the grid reduction through $`C=16/7`$. The argument includes $`C=2`$ and needs no assumptions on the local densities of the masks or the relative sizes of the steps. [A second line](extended.md) permits larger windows.

Suppose $`S_N\subseteq[1,CN]\cap\mathbb N`$, with limiting mass $`|S_N|/N\to\rho`$. We work with the grid lattice, scaled so that the hit window is

```math
(0,C]\times[-1,1].
```

The selected positions must have original horizontal index in $`S_N`$. Pass to limits of its mark law as in [the pair calculation](pairs.md). Write $`f`$ for the horizontal profile of the selection bit on $`\mathbb R\times\widehat{\mathbb Z}`$. Its reference measure is Lebesgue measure times Haar probability. Then $`0\le f\le1`$, $`\int f=\rho`$, and $`f=0`$ almost everywhere outside the horizontal window. We may use $`C=16/7`$ by enlarging the window.

**Test.** For every $`\eta>0`$ there is a set of ordinary observations of positive probability on which only one line can contribute, and the conditional probability of a selected hit is at most $`3\rho/2+\eta`$. This bound depends on the ordinary observations of this grid alone, even when conditioning on all the ordinary grids.

To prove this, let $`p=(x,z)`$ with $`0<x<1`$ and $`0<z<1`$, and take a second basis vector $`q=(y,(zy-1)/x)`$, giving determinant $`-1`$. Signs or exchanges put such a frame in the oriented convention. If

```math
z<\frac{1-x}{C-x}, \tag{1}
```

then $`x+Cz<1+xz<2`$. A lattice point $`(u,w)`$ in the window therefore has

```math
-2<xw-zu<1.
```

Besides positive multiples of $`p`$, only $`q+np`$, $`n\in\mathbb Z`$, could hit. These require $`u\in[(1-x)/z,C]`$. This interval is empty or has length less than $`x`$ by (1). An open set of choices for $`y`$ excludes every such hit.

For $`0<x<1/3`$ take $`z>1/3`$ satisfying (1), possible since $`1/3<(3-C)/2`$. Only $`p,2p`$ can hit. For $`1/3<x<4/7`$ use $`z>1/4`$ satisfying (1), possible since $`(4-C)/3=4/7`$. For $`4/7<x<1`$ take $`z`$ positive and sufficiently small, using $`4x>C`$. Thus for almost every $`x`$ only $`p,2p`$ and possibly $`3p`$ need to be tested, with $`3p`$ used only for $`x>1/3`$. For every such $`x`$ the choices of $`(z,y)`$ have nonempty interior.

Let $`\xi`$ denote the original horizontal residue of $`p`$ in $`\widehat{\mathbb Z}`$. Use only $`\xi`$ whose $`2`$-adic valuation is even. This is a set of Haar measure

```math
\sum_{h\ge0}2^{-2h-1}=2/3.
```

Its use is legitimate with Lebesgue times Haar measure. In a frame chart the limiting pair of horizontal residues has the law of two Haar coordinates conditioned to be primitive together. Hence the marginal of $`\xi`$ is equivalent to Haar measure, with density

```math
\zeta(2)\prod_{p'\mid\xi}(1-1/p').
```

It is positive almost everywhere since the expected sum of $`1/p'`$ over the indicated primes is $`\sum_{p'}1/(p')^2<\infty`$. The real frame has smooth positive density in the three displayed coordinates locally. Thus any set of $`(x,\xi)`$ of positive reference measure within our chosen range yields a positive-probability event of charts satisfying the tests. We may select one such chart from a countable cover. Boundaries of the window have zero mass for nonzero columns.

Write $`m=(x,\xi)`$. By [the one-column law](pairs.md#1-horizontal-profiles), the conditional probability of a selected hit in these charts is at most

```math
f(m)+f(2m)+1_{\{x>1/3\}}f(3m). \tag{2}
```

The three images in this sum are disjoint up to null sets. Only $`2m`$ has odd $`2`$-adic valuation, and the other two images have real coordinate respectively below and above one. Multiplication by $`k`$ on the real and finite coordinates together sends the reference measure to its restriction to the image. Indeed the real density is divided by $`k`$, and the compact image has index $`k`$. Integrating (2) on our set of mass $`2/3`$ thus costs at most $`\rho`$. This proves the test.

## 2. Three terms of inclusion-exclusion

For a finite list of indicators with probabilities $`b_1,\ldots,b_k`$, suppose that any two or three distinct indicators are mutually independent. Write $`e_j`$ for elementary symmetric functions. If $`s=\sum_i b_i\le3/2`$ and each $`b_i\le3/4`$, the probability that all vanish is at least

```math
1-s+e_2(b)-e_3(b)\ \ge\ 1/16. \tag{3}
```

The first bound uses the third Bonferroni inequality. For the second, append entries in $`[0,3/4]`$ until $`s=3/2`$. Each decreases or preserves the expression because $`1-e_1+e_2`$ on the old entries is nonnegative by the second Bonferroni inequality applied to independent indicators. On the enlarged list the expression equals

```math
1-s+s^2/2-s^3/6+\sum_i b_i^2\big((s-1)/2-b_i/3\big).
```

The first four terms give $`1/16`$ and every summand is nonnegative. The margin is useful because no independence of four indicators is required.

Now let the grids be pairwise separated as in [the observation setup](jitter.md#1-grid-observations), with populations $`\rho_i=\lim|S_i|/N`$, $`\sum_i\rho_i\le1`$ and tight tail as in [the main theorem](README.md#1-statement). Suppose every $`\rho_i\le1/2`$. Fix $`K`$ so $`2\sum_{i>K}\rho_i<1/64`$, using the whole family if finite. Take the positive-probability patches in Section 1 on each of the first $`K`$ grids. Their intersection has positive probability because the ordinary observations are independent. By [three-line independence](independence.md), conditional on the ordinary observations the chosen line events in these grids satisfy the independence assumptions of (3). Their probabilities are bounded by $`3\rho_i/2+\eta`$ apiece. By continuity of the polynomial in (3) on this fixed finite cube, for sufficiently small $`\eta>0`$ the conditional probability of no selected hit is at least $`1/32`$.

For each fixed later grid the probability of a selected hit on this event is at most $`2\rho_i`$ times the event probability in the limiting law. Indeed the raw mean is $`2\rho_i`$ and the event depends on the first $`K`$ ordinary observations only. One may apply [the shift estimate](jitter.md#1-grid-observations) to its hit indicator, using approximation by bounded continuous tests of the other observations in the limiting law. More precisely, in the limit the measure on the first $`K`$ observations weighted by that indicator equals the Haar measure times the limiting hit probability, since these measures agree on continuous tests. This deals also with measurable patches chosen by (2).

For clarity one can take a diagonal joint limit of all fixed finite systems. Include all bits in countably many local frame charts and each grid hit indicator. The latter agrees with the hit rule from the limiting bits almost surely. On compact frame ranges there are boundedly many candidates and the window boundary is null. Exhaust the charts and compact ranges. The preceding bounds then show a strictly positive probability of missing all grids. This contradicts almost coverage, since the probability of missing each finite prefix in the limiting law is bounded by the upper limit of twice the omitted population divided by $`N`$, tending to zero by tightness. Additional $`o(N)`$ speeds have vanishing cost throughout.

We have proved for $`C\le16/7`$ that some $`\rho_i>1/2`$.

## 3. Isolating a majority grid

This last step works for any fixed $`C`$. Suppose $`\rho_i\ge1/2`$ and the entire list $`V`$ of size at most $`N`$ almost covers. Use [simultaneous restrictions, Theorem A](../uniform-turnover/README.md#1-simultaneous-restrictions) with $`Q=g_i`$ and $`B=CN g_i`$. Both restrictions hold for all speeds of this grid, so at most $`(1/2+o(1))N`$ speeds violate either one. We obtain an almost cover on the speeds with

```math
v\le R_N CN g_i,\qquad \frac{g_i}{\gcd(g_i,L_N)}\mid v
```

for any $`R_N\to\infty`$ and any $`L_N`$ eventually divisible by every fixed integer.

Take both to grow sufficiently slowly that

```math
R_N L_N=o\big(\max(g_i,g_j)/\gcd(g_i,g_j)\big)
```

for each fixed $`j\ne i`$. This is possible by a diagonal choice, using factorials for $`L_N`$. Put $`r=g_i/\gcd(g_i,g_j)`$ and $`s=g_j/\gcd(g_i,g_j)`$. Any surviving speed $`g_j m`$ has $`r\mid L_N m`$ and $`m\le CN\min(1,R_N r/s)`$. Thus this grid contributes at most

```math
\frac{CN R_N L_N}{\max(r,s)}=o(N)
```

survivors. Sum over a fixed prefix, then use tightness for the rest. Removing all surviving outliers from the restricted list costs $`o(1)`$ in uncovered measure. Consequently the selected majority grid alone almost covers.
