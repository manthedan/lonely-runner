# Copies of a finite pattern with the scale chosen from the speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V`$ be an almost cover by at most $`N`$ positive integer speeds, at radius $`1/N`$. Suppose that almost all speed pairs have large reduced height. The [common difference theorem](../schur/README.md) finds a large subset $`A`$ in which arbitrary dense subsets have many pairs with a common difference in $`A`$. Here we obtain **copies of any fixed rational pattern in any fixed dimension**. One can prescribe a dense subset of $`A^d`$ for the copies. For a pattern spanning the ambient space, the criterion for many copies in an arbitrary set of at most $`N^d`$ points is large additive energy with $`A^d`$.

For example take $`d=2`$ and a set containing a positive proportion of $`A^2`$. Then there are $`\gg N^3`$ corners

```math
(u,v),\qquad (u+y,v),\qquad (u,v+y)
```

in that set with $`y\in A`$. One may ask for several patterns in different sets with the same scale $`y`$.

## 1. The alternative

Write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for all }v\in V),\qquad
H(v,w)=\max(v,w)/\gcd(v,w)
```

using time $`\theta`$ uniform modulo one and distance to the nearest integer. Fix $`\mu>b_*`$ for the [five-prime threshold](../three-omissions/README.md#1-weighted-triples) $`b_*=2.704189443\ldots`$. For instance take $`\mu=2.7042`$.

For finite sets $`E,F\subset\mathbb Q^d`$ let

```math
\mathcal E(E,F)=\#\{(u,v,a,b)\in E^2\times F^2:u-v=a-b\}.
```

For a finite nonempty pattern $`P\subset\mathbb Q^d`$ write

```math
C_P(E,A)=\#\{(x,y)\in\mathbb Q^d\times A:x+yP\subset E\}.
```

We may translate $`P`$ to have $`0\in P`$, changing only the parametrization of the copies.

**Theorem.** Fix $`d\ge1`$, $`P`$ as above and $`0<\epsilon\le1`$. There are constants $`C<\infty`$, $`\delta>0`$ and $`N_0`$ such that for all $`N\ge N_0`$, all $`V\subset\mathbb Z_{>0}`$ with $`|V|\le N`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. At least $`\delta N^2`$ ordered speed pairs have height at most $`N^{\mu-\delta}`$, and there exists a positive integer $`g`$ with

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N).
```

2. There is $`A\subseteq V`$ with $`|A|\ge\delta N`$ and $`|A+A|\le C|A|`$ satisfying the following for **every** $`E\subset\mathbb Q^d`$ of size at most $`N^d`$.
   * If $`|E\cap A^d|\ge\epsilon|A|^d`$ or $`\mathcal E(E,A^d)\ge\epsilon N^{3d}`$, then $`C_P(E,A)\ge\delta N^{d+1}`$.
   * If $`P`$ affinely spans $`\mathbb Q^d`$ and $`C_P(E,A)\ge\epsilon N^{d+1}`$, then $`\mathcal E(E,A^d)\ge\delta N^{3d}`$.

When $`E\subseteq V^d`$, the lower bound on copies can additionally require all the distinct coordinate forms of $`x+yP`$ and the scale $`y`$ to have distinct values and pair heights greater than $`N^{\mu-\delta}`$. A coordinate repeated throughout part of a pattern is counted just once. There are at most $`N^{d+1}`$ copies since $`y`$ and one point of the copy determine it.

For several patterns $`P_i\subset\mathbb Q^{d_i}`$ take $`P=\prod_i P_i`$ and $`E=\prod_i E_i`$. Copies in this product are precisely the simultaneous copies with a common scale. Positive proportions inside each $`A^{d_i}`$ give a positive proportion in the product. The energies with these powers also multiply.

## 2. Several scales satisfying a linear system

The same result holds with a whole vector of scales required to satisfy a [partition-regular system](../rado-speeds/README.md#1-the-alternative). Its entries can be required to have a common color in any prescribed finite coloring of $`V`$. We give the precise statement.

Let $`L`$ be a fixed integer matrix with $`s\ge1`$ columns satisfying the columns condition. This means its columns have an ordered partition into nonempty blocks, each summing to a vector in the rational span of the earlier blocks, the first block summing to zero. Write

```math
U=\ker_{\mathbb Q}L,\qquad r=\dim U.
```

Use a fixed finite set $`P\subset\mathbb Q^{d\times s}`$ containing the zero matrix, and replace the count by

```math
C_{P,L}(E,A)=
  \#\{(x,y)\in E\times(A^s\cap U):x+My\in E
\text{ for every } M\in P\}.
```

For arbitrary nonempty $`P`$ first subtract any one matrix from all the others, changing the anchor $`x`$ accordingly and retaining that zero matrix in the pattern. At most $`N^{d+r}`$ choices are possible, since $`r`$ coordinates determine $`y`$.

**Theorem with several scales.** In §1 replace $`C_P`$ by $`C_{P,L}`$, $`N^{d+1}`$ by $`N^{d+r}`$, and the affine spanning hypothesis for the converse by

```math
\sum_{M\in P} M U=\mathbb Q^d. \tag{2}
```

The alternative holds with these changes. In the lower bound on copies one may impose all the additional requirements below for fixed integers $`q,h,K\ge1`$ and fixed $`\eta>0`$. The constants can depend on all fixed parameters.

* For every $`q`$-coloring of $`V`$ the counted scale vectors $`y`$ have all coordinates divisible by $`h`$. There is one integer $`1\le e\le C`$ and one color such that in all these copies

```math
b^e y_i\in A\qquad(1\le i\le s,\ 1\le b\le K)
```

all have that color. The integer and color may depend on the coloring and can be chosen **before** $`E`$, simultaneously for every allowed $`E`$. Each of the displayed powered scales wins at most an $`\eta`$ fraction of its rational centers among the speeds of that color in $`V`$. At a center $`n/v`$ modulo one, a speed $`v`$ wins when no smaller speed in the same color has the same center.
* If $`E\subseteq V^d`$, take all coordinate forms of the points $`x+My`$ together with all the forms $`b^e y_i`$. Regard them as linear forms on $`\mathbb Q^d\times U`$. Distinct forms have distinct values and nonproportional forms have pair heights greater than $`N^{\mu-\delta}`$. No coloring restriction on the points of $`E`$ is made.

The converse uses the unrestricted count. Taking one free variable $`y`$ and no equations gives §1. For another example, with $`d=1`$ one may require $`y_1+y_2=y_3`$ and all four of

```math
x,\quad x+y_1,\quad x+y_2,\quad x+y_3
```

in a prescribed dense subset of $`A`$. This gives $`\gg N^3`$ copies.

## 3. Patterns inside a smaller affine space

Even without (2), one obtains a necessary and sufficient energy test. Define

```math
W=\sum_{M\in P}MU,\qquad m=\dim W.
```

Choose any fixed rational linear isomorphism $`T:\mathbb Q^m\to W`$, and write $`D=T(A^m)`$, taking $`D=\{0\}`$ if $`m=0`$. The two implications

```math
\begin{aligned}
  \mathcal E(E,D)\ge\epsilon N^{d+2m}
  &\quad\Longrightarrow\quad C_{P,L}(E,A)\ge\delta N^{d+r},\\
  C_{P,L}(E,A)\ge\epsilon N^{d+r}
  &\quad\Longrightarrow\quad \mathcal E(E,D)\ge\delta N^{d+2m}
\end{aligned}
```

hold in the second alternative for the same choice of $`A`$. Constants can also depend on $`T`$. Thus for a two-point pattern with horizontal displacement in the plane it is enough to test differences against $`(A-A)\times\{0\}`$, counting representations.

The same exponent and color work here and in §2 for all eligible sets. The forward implication retains the scale requirements and the distinct-value requirement in §2. When $`E\subseteq V^d`$ we can require high pair heights for nonproportional forms provided at least one is a powered scale or an entry in a coordinate where $`W`$ has nonzero projection. The separate sufficient criteria from §1, with the full pair-height conclusion, remain available.

## 4. Proof and scope

* [Choosing the scales](scales.md) proves the lower bound on copies in any set of positive density inside a translate of a box carrying $`A`$. The inputs are the [density bound on a ray](../schur/profile.md#1-profile-theorem) and its use in [partition-regular systems](../rado-speeds/README.md). We treat the indicator of $`E`$ as one function of several variables. Its coordinates may have arbitrary dependencies.
* [The energy criterion](energy.md) gives a translate of this kind when the energy is large. In the converse direction, (2) forces many anchors to have small sumset with $`A^d`$. The same chapter handles arbitrary heights and the quantifiers.
* [Energy in the directions of the pattern](affine.md) proves §3. The argument uses the same growth bound on successive disjoint subsets of anchors and counts the copies in translates of $`W`$.

The size of $`E`$ alone cannot replace the energy hypothesis in a proof under the underlying high-pair assumptions. Indeed in the polynomial-height setting of [the profile theorem](../schur/profile.md#1-profile-theorem), the sparse part $`W`$ has $`|W|>N/2`$ for large $`N`$ and $`\mathcal E(W,W)=o(N^3)`$ by [the sparse mass theorem](../dilation-mean/README.md#1-the-theorem) and [the decomposition](../central-layers/offsets.md#2-the-two-lists), with [the updated threshold](../three-omissions/applications.md#1-at-the-endpoint). Even allowing differences from the entire list,

```math
\#\{(u,v)\in W^2:u-v\in V\}
  \le\sqrt{|V|\mathcal E(W,W)}=o(N^2).
```

This is a conditional obstruction. Existence of an almost cover with the stipulated scarcity of low-height pairs remains open.

## 5. Finite checks

Run [the exact checks](check_copies.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_copies.py
```

These test the minimal growth inequality in $`\mathbb Z/6\mathbb Z`$ on 309056 translated sets, including repeated selection of minimizing subsets. They verify 9740 invariant directions for a Schur system, compare 405 pairs of successive grid intersections with simultaneous shifts and check horizontal energy and copies on all 512 subsets of a three-by-three grid. They also verify the rational normalization of 12150 anchors and the restored gcd identity on 72900 pairs. These finite tests supplement the asymptotic proof.
