# Translated progressions and the spread of the rows

[Main results and proof index](README.md)

## 1. Translated progressions

Fix $`\epsilon>0`$. There exist $`c>0`$ and $`N_0`$ depending only on $`\epsilon`$ with the following property. Suppose $`N\ge N_0`$ and a set $`V`$ of at most $`N`$ distinct positive integers is contained in

```math
A+B\{-J,\ldots,J\},\qquad
\gcd(A,B)=1,\qquad 1\le J\le N^{1+c}.
```

If $`\max(|A|,|B|J)\ge N^{1+\epsilon}`$ then

```math
p_N(V)\ge c. \tag{1}
```

In particular **every almost cover inside a single translated progression of length $`N^{1+o(1)}`$ lies on a grid of length $`N^{1+o(1)}`$**. Indeed choose the middle term as the offset, first dividing out the gcd of the offset and step, which preserves uncovered probability. Apply (1) with every fixed $`\epsilon>0`$. All the reduced labels then lie in $`[1,N^{1+o(1)}]`$. Restore the common factor. No assumption on additive energy or the selection of indices is made.

We prove a more general statement using [central layers](../central-layers/README.md#2-the-structural-assertion).

## 2. Nonconcentration in the plane

Use the notation of [the deletion theorem](README.md#1-a-deletion-theorem). Fix $`\epsilon>0`$, an integer $`r\ge1`$ and $`0<\theta<1`$. There are $`c>0`$ and $`N_0`$ depending only on these parameters such that for

```math
N\ge N_0,\qquad H\ge N^\epsilon,\qquad
IJ\le N^{1+c},\qquad p_N(V)<c
```

at least one of the following holds.

1. At least $`cN`$ labels lie in $`|B|\{1,\ldots,J\}`$.
2. There exist $`U\subseteq V`$, $`|U|\ge cN`$, and an invertible real linear map $`T`$ in the plane with $`Tb_v\in[-1,1]^2`$ for $`v\in U`$. For every nonzero real polynomial $`P`$ of total degree at most $`r`$,

```math
\#\{v\in U: |P(Tb_v)|\le c\|P\|_\infty\}\le\theta |U|, \tag{2}
```

where the norm is on $`[-1,1]^2`$.

In particular no algebraic curve of degree at most $`r`$ contains all the rows in the second case, since a polynomial vanishing on the original rows can be composed with $`T^{-1}`$. The same argument works for a union of at most $`r`$ lines. A relative neighborhood $`|L(b_v)-a|\le c|a|`$ of any one line with $`L`$ linear and $`a\ne0`$ also contains at most $`\theta |U|`$ of these labels. Indeed the transformed polynomial has value $`-a`$ at zero.

This implies (1) on taking $`I=1`$, $`r=1`$, $`\theta=1/2`$ and $`c<\epsilon`$. Every label uses a row of first coordinate one. Hence the second alternative is impossible. If $`|B|\ge2`$ the first is impossible by coprimality. If $`|B|=1`$, then $`|A|\ge N^{1+\epsilon}>2J`$ eventually, also excluding that alternative. The case $`B=0`$ fails the height hypothesis by primitivity.

More generally for each fixed upper bound on $`I`$, only the first alternative in §2 is possible at suitable constants, by taking $`r=2I+1`$ or the corresponding upper bound. This covers arbitrary selections on boundedly many parallel lines in the box.

## 3. The centered progression

Suppose the assertion of §2 fails. Take counterexamples with $`c\downarrow0`$ and $`N\to\infty`$. Then $`|V|\ge(1-o(1))N/2`$ by the union bound. Counting all the rows now gives $`IJ=N^{1+o(1)}`$. Only $`o(N)`$ labels can have first coordinate zero by failure of the first alternative. Discard them at cost $`o(1)`$ in uncovered probability. By [the large height exclusion](consequences.md#1-the-limits-of-the-two-winning-masses) we can assume $`H\le N^{10}`$.

We claim that the [structural assertion for central layers](../central-layers/README.md#2-the-structural-assertion) holds for these lists. We give the substitutions because the pair threshold from planar geometry can be much smaller than the exponent there.

* The [pair cuts](mixed.md#3-unmarked-conditional-second-moments) give $`o(N^2)`$ pairs below height $`N^{1+\epsilon/2}`$. In particular there is no fixed $`C`$ and positive proportion of labels on a grid $`g[1,CN]`$. These are the only pair consequences used in [the speed-scale and offset arguments](../central-layers/offsets.md#1-choosing-the-speed-scale) before the moment estimates. A common speed prefix retains these bounds and the original box.
* On the minimal prefix split into $`W,S`$ by the progression decomposition there. Use [the planar mass bounds](consequences.md#4-the-structural-lower-bound) to obtain $`\liminf |S|/N>5/18`$. This gives $`m<13/9`$ in the notation there. The scale carrying $`53N/100`$ labels gives the same bound $`\nu(\{0\})\le47/50`$.
* Every finite family of unmarked lattice observations used in those arguments has the [required lift](embedding.md#3-merging-and-transformations). It suffices to use positive-density pieces, dropping null layers in each fixed part. Thus [the planar conditional second moment](mixed.md#1-hypotheses) gives both weighted moment limits in [the bounded velocity calculation](../central-layers/offsets.md#4-the-consequence-on-bounded-velocities), in particular for sublists with elections kept in $`W`$. The short-vector test for the pieces with nonzero offset and the tail bound use only ordinary progression facts. The [line covering argument](../central-layers/line.md) requires just these moment limits and the small uncovered probability after testing. It gives the same contradiction if no centered box exists.

It follows after extraction that a set $`U\subseteq V`$ with $`|U|\gg N`$ lies in a centered progression

```math
\Phi(j)=\sum_{i=1}^d P_i j_i,\qquad
j\in\mathbb Z^d,\quad |j_i|\le L_i,
```

with $`d\ge2`$ fixed, $`L_i\to\infty`$, $`\prod_i L_i\asymp N`$, integral steps, and injectivity on every fixed enlargement eventually. Use a presentation with no offsets and horizontal coordinates $`j_i/L_i`$, rescaled by the common factor $`(\prod_i L_i/N)^{1/d}`$ for covolume $`1/N`$. By [lifting the progression](embedding.md#1-statement) we get a fixed positive integer $`m_0`$ and a two-row integral matrix $`C`$ with

```math
m_0 b_v=Cj\qquad(v=\Phi(j)\in U).
```

Indeed both sides give the same value under $`(A,B)`$ and stay in a fixed multiple of the planar box, so uniqueness applies. The matrix has rank two. Otherwise the $`b_v`$ would all lie on a line through zero and their nonzero first coordinates would allow at most $`2I=o(N)`$ of them.

## 4. Normalization and the limit

Write $`C_i`$ for the columns of $`C`$. Take two columns of the matrix with columns $`L_i C_i`$ maximizing the magnitude of the determinant, say the first two. Put $`D=[L_1 C_1\ L_2 C_2]`$, $`T=(m_0/d)D^{-1}`$ and

```math
z_i=D^{-1}L_i C_i.
```

Then $`z_1,z_2`$ are the unit coordinate vectors and all $`z_i`$ have both coordinates bounded by one by Cramer's rule. Thus

```math
T b_v=\frac1d\sum_i z_i \frac{j_i}{L_i}\in[-1,1]^2.
```

Pass to limits of the $`z_i`$ and of the empirical probability on $`(j_i/L_i)_i`$ over the chosen indices. The latter limit has bounded density on $`[-1,1]^d`$ since $`|U|\gg\prod_i L_i`$ and the full box Riemann sums converge. Thus the limiting probability of the transformed rows has bounded density on $`[-1,1]^2`$, by integrating first in the two free coordinates.

Failure of (2) now gives polynomials of norm one taking absolute value at most $`c`$ on more than a fraction $`\theta`$ of these transformed rows. Pass to a uniform limit $`P`$ by compactness in fixed degree. For each fixed $`t>0`$ the closed set $`|P|\le t`$ has limiting measure at least $`\theta`$. On sending $`t`$ to zero this is impossible. The norm of $`P`$ is one and any nonzero polynomial has a null zero set, by the one-dimensional root bound and Fubini. This proves (2).
