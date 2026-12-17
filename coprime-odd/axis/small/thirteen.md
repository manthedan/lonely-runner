# A simple factor thirteen

[Main results and proof index](../../README.md)

Take $`p=13`$, $`13\nmid |H|`$ and retain the notation and choice of vertical step in [the geometric estimate](geometry.md). We will show there is a homomorphism $`\phi:G\to\mathbf R/13\mathbf Z`$ with $`\phi(1,0)=1`$, such that for any $`(j,x)\in A`$

```math
\|\phi(j,x)/13\|>
\begin{cases}
  1/4 & j\ne0,\quad\gamma_x\le.208,\\
  1/4 & j=0,\quad\gamma_x\le.09,\\
  2.95/13 & j=0,\quad\gamma_x\le.208.
\end{cases} \tag{1}
```

The numerical arguments use [arithmetic.py](arithmetic.py) and [check13.cpp](check13.cpp) with [check13.dat](check13.dat). Every comparison has fixed slack before any sequential errors. Work on a subsequence where the finitely many densities of interest have limits. In the sequential case all bounds on these densities can be interpreted as bounds on their limits.

## 1. Shapes

Retain the whole row $`B_x`$ over $`\gamma_x<.295`$ and otherwise replace it by the empty set. Write $`U_x`$ for the resulting subset of $`\mathbf F_{13}`$. The mean cost is less than $`13\cdot10^{-6}`$. By the geometric estimate every nonempty $`U_x`$ has a first entry $`j`$ and a last entry $`j+w`$, with $`0\le w\le4`$ and the entire row between them. These data are unique since the span is less than half of thirteen. Use $`j=w=0`$ for the empty row. We call such a subset in its actual position a shape. There are 209.

For a shape $`U`$ use $`r=|U|`$, and write $`Y,C,Z,R,I`$ for the following indicators.

* $`Y`$ means $`r=5`$ and $`C`$ means $`r=5`$, $`j=0`$ or $`9`$.
* $`Z`$ means $`0\in U`$.
* $`R`$ means $`r=3`$, $`w=4`$.
* $`I`$ means $`r\le2`$ or $`R=1`$.

The definition of $`C`$ agrees with that in the geometric estimate on retained rows. Indeed a five-term progression in the common direction has no other progression direction up to sign, by counting pairs with a given nonzero difference. We have

```math
\mathbb E(4-r)\le-.333,\quad
\mathbb E(3Y-C)\le1.154,\quad
\mathbb E Z\le.519. \tag{2}
```

Indeed use (2) of the geometric estimate on the original sets and note that the last two quantities do not increase under the deletion. The upper bound for the density $`Z_0`$ of original rows containing zero is $`((12\cdot15/13)-26/3)/10<.519`$.

Split according to $`Z_0`$ (its limit in a sequence). In the low case $`Z_0<1/4`$ we have

```math
\mathbb E Z\le.25,\qquad
\mathbb E I\le \mathbb E(4-r)_+\le \mathbb E Y-.333
  \le (1.154+.25)/3-.333<.136. \tag{3}
```

In the high case $`Z_0\ge1/4`$ we have for $`i=1,\ldots,6`$

```math
\mathbb E(Z+1_{\{i\in U\}}+1_{\{-i\in U\}})\le1.154. \tag{4}
```

In fact the original columns at $`\pm i`$ have the same density. If it is at least $`1/5`$, apply (1) of the geometric estimate to the column at $`i`$ with the zero column as target. Otherwise use $`.519+2/5`$. We next prove that in this case

```math
\mathbb E I<.125. \tag{5}
```

## 2. The marker test

For a marker $`M\subseteq B_x`$ at a fixed label $`x`$, sample $`y`$ uniformly in $`H`$ and put $`z=-x-y`$. A bad sample has $`\gcd(x,y,|H|)>1`$ and these have probability at most $`\gamma_x`$. In every good sample the endpoint shapes $`U=U_y`$, $`V=U_z`$ cannot give a zero-sum with $`M`$ except the triple $`0,0,0`$. Both endpoint distributions on good samples are the same and are invariant under negation. This is because for each prime dividing both $`x`$ and $`|H|`$ the good condition excludes just the zero residue of $`y`$, equivalently of $`z`$. The same facts apply with a binary flag on the shapes, provided the flag on row labels is even.

For the good samples take a directed graph with flagged shapes as states and with one edge from $`U`$ to $`-V`$ (carrying the respective endpoint flags) for each allowed pair. Thus the probability measure restricted to good samples gives a circulation. The certificates use a real score $`W`$ on each edge, zero on bad samples. They will show

```math
\mathbb E W>0 \tag{6}
```

under upper bounds on feature means. In particular, when $`W=0`$ throughout, a successful test excludes that marker.

Here and below the feature vector $`f`$ of an endpoint has coordinates numbered from zero.

| Coordinate | Feature | Upper bound on mean |
| --- | --- | --- |
| 0 | indicator of bad sample | as specified below |
| 1 | mask indicator on good samples | as specified below |
| 2 | $`4-r`$ | $`-.333`$ |
| 3 | $`Z`$ | $`.25`$ low, $`.519`$ high |
| 4 | $`3Y-C`$ | $`1.154`$ |
| $`4+i`$, $`1\le i\le6`$ | feature in (4) if high, zero if low | $`1.154`$ |
| 11 | $`I`$ or $`-I`$ | as specified below |
| 12 | auxiliary indicator | as specified below |

Call the bounds $`b`$, and average the two endpoint vectors to give $`F`$. For each test the data give thirteen nonnegative integer prices $`\lambda`$. With $`D=10^7`$, the checker proves

```math
D W+\lambda\cdot(F-b)\ \ge\ 1/1000
```

on every bad sample and **in the mean on each directed cycle** of the good graph. This suffices for (6) with room for terms tending to zero. Specifically it multiplies the left side by 1000 to give integer cost $`c`$. On bad samples it checks each endpoint separately, using the full price instead of half. On good edges from $`u`$ to $`v`$, it constructs a potential with $`P(u)\ge P(v)+1-c`$ by starting at zero and raising values in simultaneous rounds. It verifies the inequalities on all edges directly. The calculations fit in signed 64 bits, since each price is bounded by $`10^9`$, each cost has magnitude below $`10^{14}`$, and at most 418 rounds are used.

## 3. Excluding sparse shapes in the high case

Assume that (5) fails. In this section use coordinate 11 equal to $`-I`$ with bound $`-.125`$. Take no flags or masks, bound coordinate 1 by zero, and take $`W=0`$. Use the following four nested families of markers, where $`j`$ denotes the initial entry.

1. $`\mathcal M_1`$ consists of shapes with $`Y=1`$ and $`Z=0`$.
2. $`\mathcal M_2`$ consists of shapes with $`Y+R=1`$ and either $`1\le j\le8`$ or both $`Y=1`$ and $`j\in\{10,12\}`$.
3. $`\mathcal M_3`$ consists of shapes with $`Y+R=1`$ and $`j\notin\{0,9,11\}`$.
4. $`\mathcal M_4`$ consists of shapes with $`Y+R=1`$ and $`j\notin\{0,9\}`$.

Use the test in §2 on all shapes in family $`i`$ up to negation, justified by symmetry of the original set. For the first family use bound $`.160`$ on coordinate 0 and zero throughout on coordinate 12. For the next three families use bound $`.230`$ on coordinate 0 and on coordinate 12 use the indicator of membership in the preceding family, bounded in mean respectively by $`.024,.001,.001`$.

All tests pass. This proves inductively that the respective families cannot occur as $`U_x`$ when $`\gamma_x`$ is at most the corresponding bound on coordinate 0. Indeed (6) contradicts $`W=0`$. The bounds for coordinate 12 and the conclusion $`\Pr(U_x\in\mathcal M_4)<.001`$ follow since the arithmetic checker gives

```math
\Pr(\gamma_x\ge.160)<.024,\qquad \Pr(\gamma_x\ge.230)<.001.
```

Every shape with $`Y+R=1`$ outside the fourth family has $`Z=1`$, so $`\mathbb E(Y+R)\le.520`$. But now

```math
2\mathbb E I\le\mathbb E(4-r)_+ +\mathbb E R
  \le \mathbb E(Y+R)-.333\le.187.
```

This contradiction proves (5).

## 4. Lifting the centers

Let $`\gamma'_x`$ omit seven from $`\gamma_x`$. Use the symmetric set

```math
S=\{x:I(U_x)=0,\ \gamma'_x\le.065\}.
```

The arithmetic check gives $`\Pr(\gamma'_x>.065)<.009`$, so $`\delta=\mu(H\setminus S)<.145`$ by (3) and (5). In particular $`\gamma_x\le.065+1/7<.208`$ on $`S`$.

Apply the [center argument](../center.md). On a regular triangle of increments in $`S`$, with corresponding shapes $`U,V,W`$, twice the principal representative $`D`$ of the sum of the three centered errors is

```math
\big(2(j_U+j_V+j_W)+w_U+w_V+w_W\bmod 26\big)-13,
```

where the residue is taken in $`[0,25]`$. The checker enumerates all ordered triples of the 104 shapes with $`I=0`$ avoiding nonexceptional zero-sums and verifies $`|D|\le3.5`$. The four consistently oriented face errors of a regular tetrahedron sum to a multiple of thirteen since opposite occurrences of each edge cancel modulo thirteen. If the sum were nonzero then, after negation, the sum would be thirteen and each term would be at least $`2.5`$. There are 933 ordered permissible triples with $`D\ge2.5`$. The checker pairs all such triples of the form

```math
(U,V,W),\quad (-U,X,Y)
```

and tests all remaining shapes $`Z'`$ with $`I=0`$ for the other two faces

```math
(-V,-X,Z'),\quad (-W,-Y,-Z').
```

It verifies that no such sum of thirteen occurs. These four triples describe the four oriented faces up to permuting entries within each face. Thus the coboundary identity (2) of the center argument holds.

The sum of $`\gamma`$ on a regular triangle of increments in $`S`$ is at most $`3\cdot.065+1/7<.338`$. Hence harmonic minimization works as $`18\delta+4\cdot.338<4`$. For connectivity of the decompositions of a given label use the [graph at nineteen](nineteen.md#1-the-character). Its vertex density is above $`.71`$, and every vertex has neighbors of density above

```math
1-3\delta-1/7-2\cdot.065>.292.
```

In the disconnected case the pairs across a component of density at most half the vertex density and its complement, with difference in $`S`$, would have density above $`.292(.355-.145)>.061`$. They must fail at least one of the two partner tests, whose combined failure probability is at most

```math
2\sum_{q\mid |H|}q^{-2}<.055
```

over primes, by the arithmetic check. This proves connectivity. The other conditions $`2\delta+.208<1`$ and $`3\delta<1`$ hold. We obtain $`\phi`$ as in the claim and, on the rows over $`S`$, real lifts

```math
L_x+u\qquad (u\in[0,w_x],\quad j_x+u\in U_x),
  \qquad L_x+L_{-x}=13-w_x,
```

with the triangle formula (5) of the center argument.

## 5. Angles

For a shape $`U`$ put

```math
T_U=3.25-.30\cdot1_{\{j_U=0\}}.
```

Fix a nonempty marker $`M\subseteq B_x`$ with $`\gamma_x\le.208`$ and let $`s`$ be a real lift of $`\phi(j_M,x)`$. In the marker test of §2 flag an endpoint as active if its label belongs to $`S`$. On the good graph allow the active flag only if $`I=0`$, and allow the inactive flag for all shapes. Count a mask when a good endpoint is inactive but $`I=0`$. Thus coordinate 1 has mean below $`.009`$. Use $`I`$ for coordinate 11, with bound $`.136`$ low and $`.125`$ high. Take coordinate 12 and its bound equal to zero.

Let $`P,Q`$ denote the probabilities of good samples with respectively two and one active endpoints. Then $`P-Q\ge1-.208-4\delta>0`$. On the two-active samples, the quantity

```math
d=13-s-L_y-L_z
```

is an integer congruent to $`-j_M-j_U-j_V`$ modulo thirteen. This follows from $`x+y+z=0`$ and $`\phi(1,0)=1`$. Let $`t`$ be a threshold. Use the scores

```math
W=\begin{cases}
  (w_U+w_V)/2-d-t &\text{both active},\\
  (w_U-13)/2+T_U &\text{only the endpoint of shape }U\text{ active},\\
  0 &\text{otherwise, including bad samples},
\end{cases} \tag{7}
```

where in the second line we relabel the pair if necessary. On the first line one may use any upper bound for $`d`$. With

```math
E=\min_{u\in S}(L_u-T_{U_u}),
```

we have

```math
P(s-t)-QE\ge\mathbb E W. \tag{8}
```

Indeed in the sum over both active endpoints of all good samples, the total contribution of $`L_u-(13-w_u)/2`$ vanishes by negation. For two active endpoints the first line of (7) is at most $`s-t`$ plus the sum of those contributions. For one active endpoint the second line is at most that contribution minus $`E`$.

**Mode 5.** Choose $`x\in S`$ attaining $`E`$, take $`M=U_x`$, $`s=L_x`$, $`t=T_M`$. On each two-active sample, writing $`w=w_M+w_U+w_V`$ and $`J=j_M+j_U+j_V`$, we have

```math
-2d=((2J+w)\bmod26)-w
```

by the triangle formula. For every possible $`M`$ with $`I=0`$ the test in §2 with bound $`.208`$ on coordinate 0 gives (6) for (7), in each of the low and high cases. Thus $`(P-Q)E>0`$, proving

```math
T_{U_u}<L_u<13-w_u-T_{-U_u}\qquad (u\in S).
```

**Modes 6 and 7.** Now take $`M=\{j\}`$, for a point $`(j,x)\in A`$, and by negation take $`s\in[0,13/2]`$. In mode 6 assume $`\gamma_x\le.208`$ and consider the interval $`[0,T_M]`$. In mode 7 take $`j=0`$ with $`\gamma_x\le.09`$ and consider the interval $`[2.95,3.25]`$. The bounds on coordinate 0 are the respective thresholds on $`\gamma_x`$.

Each interval is covered by closed subintervals $`[l/20,r/20]`$. Suppose that $`s`$ is in such a subinterval and set $`t=r/20`$. On a two-active sample it is necessary that

```math
w_U+w_V-13+T_{-U}+T_{-V}-r/20\le d
  \le 13-l/20-T_U-T_V.
```

Omit the edge if this contains no integer congruent to $`-J`$ modulo thirteen. Otherwise use the largest such integer as the upper bound in (7). All tests give (6), for both the low and high cases. By (8) and $`E>0`$ they give $`P(s-t)>0`$, contradicting $`s\le t`$. This proves (1).

In [the certificate data](check13.dat) each line begins with the mode (using the family number for §3), the high case indicator, the marker encoded as a bit mask, then $`l,r`$ (unused through mode 5). The thirteen prices follow. The checker verifies the prices and their coverage in all seven modes.

## 6. The exceptional mass

Use the notation $`m,\psi`$ of [the vacancy argument](../../all-primes/vacancy.md), so $`13\mid m`$ exactly once. We select only points above $`\gamma_x\le.208`$ and, when $`j=0`$ and $`7\nmid x`$, require $`\gamma_x\le.09`$ too. Finally, for $`j=0`$ and $`7\mid x`$ require $`\|\phi(j,x)/13\|\ge1/4`$. All selected points satisfy the angular condition. The [common vacancy argument](../../all-primes/vacancy.md) bounds the unselected mass and completes the proof.
