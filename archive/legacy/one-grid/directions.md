# A circle with many rich directions

## 1. Lemma

Use $`\lesssim`$ for factors $`H^{o(1)}`$. Take $`N,L`$ bounded by fixed powers of $`H`$, with $`L`$ growing at least as a fixed positive power of $`H`$ and $`N/L^2`$ also growing at least as a fixed positive power. Take a set $`E`$ of indices of bins of length $`1/N`$ in the circle, viewed as integers in $`[0,N)`$, with

```math
|E|\asymp_* L^2,\qquad |E+E|\lesssim L^2.
```

Suppose a finite set of directions $`s`$ on the circle meets at least $`\gtrsim L^2`$ different bins of length comparable to $`1/(NL)`$. For each direction suppose that at least $`\gtrsim L`$ distinct integers $`m`$ with $`1\le m\lesssim L`$ have $`m s`$ in bins indexed by $`E`$.

**Lemma.** There exists a positive integer $`q_*\lesssim L^2`$ such that for every one of these directions there exists a positive integer $`k\lesssim1`$ satisfying

```math
\|k q_* s\|\lesssim L/N. \tag{1}
```

The proof adapts [the many rich steps argument for integers](../high-steps/dilates.md#1-many-rich-steps). A subgroup in the cyclic discretization now contributes to the common denominator.

## 2. Maximal progressions

Take $`M=N\lceil L\rceil`$ and $`j=j_s`$ the nearest integer to $`Ms`$ modulo $`M`$. There are $`\gtrsim L^2`$ distinct $`j`$. Put

```math
B=\{\lceil L\rceil a:a\in E\}+[-Z,Z]\pmod M
```

with integer indices and $`Z\asymp_* L`$ large enough for $`m j\in B`$ for all the indicated $`m`$ at every direction. Indeed the rounding error before taking a multiple is at most $`1/2`$. Enlarge $`Z`$ to at least $`L`$.

For any fixed $`d`$ and any $`d`$ directions the set

```math
P=[-L,L]+j_1[-L,L]+\cdots+j_d[-L,L]\pmod M
```

has cardinality $`\lesssim L^3`$. For a direction with multiplier set $`D`$ take a maximal disjoint family of translates of $`D`$ by integers from $`[-L,L]`$. Their number is subpower by the sizes of $`D`$ and the enclosing interval. Thus $`[-L,L]`$ is covered by subpower many translates of $`D-D`$. This covers $`P`$ by subpower many translates of $`(d+1)B-(d+1)B`$, which has size $`\lesssim L^3`$ by the [small sumset inequality](../common-residues/tools.md#2-small-sumsets) on $`E`$.

Pass to limits of the base $`H`$ logarithms of the maximum cardinalities for each $`d`$, on a further subsequence. Fix $`\gamma>0`$ smaller than $`1/100`$ of the two positive exponent gaps in §1. For some fixed $`d\ge1`$ the increase in limiting exponent at $`d+1`$ is less than $`\gamma/d`$, by boundedness and divergence of the harmonic series. Thus, with

```math
D_*= \lceil H^{2\gamma/d}\rceil,
```

a maximizing $`P`$ at $`d`$ satisfies

```math
|P+j[-L,L]|\le D_* |P| \tag{2}
```

for every direction $`j`$ on this sequence.

## 3. The short relations

Let $`D=d+1`$, $`\Phi:\mathbb Z^D\to\mathbb Z/M`$ be the map with entries $`(1,j_1,\ldots,j_d)`$, and $`V`$ the real span of all vectors of its kernel of supremum norm at most $`1000D_*L`$.

Write $`l=\dim V`$, $`r=D-l`$, $`\pi`$ for orthogonal projection to $`V^\perp`$, and let

```math
\Lambda=V\cap\mathbb Z^D,\qquad
\lambda=\operatorname{covol}(\Lambda),\qquad
B_0=|\Phi(\Lambda)|.
```

In dimension zero take covolume one. We have

```math
\begin{aligned}
  B_0\lambda L^r &\ll_D D_*^l |P|,\\
  \#\{z\in\pi\mathbb Z^D: |z|\le C_D D_*\}
  &\ll_D \lambda D_*^r.
\end{aligned} \tag{3}
```

Here $`C_D`$ may be any constant depending just on the dimension.

For the first inequality each fiber in the box defining $`P`$ has differences in $`\ker\Phi\cap V`$, of covolume $`B_0\lambda`$. This lattice contains $`l`$ independent vectors of length $`O_D(D_* L)`$. The number of differences from a fixed member of a fiber is $`O_D((D_* L)^l/(B_0\lambda))`$ by counting translates of the parallelepiped of these vectors within each coset of their generated lattice and summing over cosets. This proves the first bound by counting the domain. For the second, $`\pi\mathbb Z^D`$ has covolume $`1/\lambda`$, as one sees by extending a basis of the saturated lattice $`\Lambda`$ to an integral basis and projecting the added vectors. Such extension follows from integer row reduction. Its covering radius is at most $`\sqrt D`$ by rounding before projecting. Use its nearest-point cells to count in a ball.

The first coordinate unit vector does not belong to $`V`$. Otherwise $`B_0=M`$ and (3) gives $`N L\le M\lesssim D_*^D L^3`$, impossible by the choice of $`\gamma`$ since $`\lambda\ge1`$. In particular $`r\ge1`$.

## 4. Counting all the directions

Fix $`j`$. By (2) some element has at least $`L/D_*`$ representations as $`p+u j`$ with $`p\in P`$ and integer $`0\le u\le L`$. Subtract one representation from the rest and itself. Use corresponding domain vectors for the $`p`$'s. We obtain a set $`F`$ of at least $`L/D_*`$ points of the form

```math
(n,\pi z),\qquad |n|\le L,\quad |z|_\infty\le 2L,
  \qquad n j=\Phi(z), \tag{4}
```

including zero and with distinct first coordinates.

These points are collinear. Indeed let $`m=100D_*`$. The first coordinate is injective on the $`m`$-fold sumset $`mF`$ because equal first coordinates give a kernel vector of norm at most $`4m L`$ in the supremum norm, hence equal projections. Therefore $`|mF|\le2m L+1`$. If the points are noncollinear, choose a linear map to a plane preserving distinctness and at least one noncollinear triple. Triangulate their image using all points, giving at least $`|F|-2`$ triangles. In each $`m`$-fold dilated interior are $`\binom{m-1}{2}`$ distinct points of the image of $`mF`$ by positive integer barycentric weights summing to $`m`$. These interiors are disjoint, contradicting the upper bound.

Use now the lattice in $`\mathbb Z\times\pi\mathbb Z^D`$ given by the congruence

```math
n j\equiv\Phi(z)\pmod{\Phi(\Lambda)}.
```

The right side is well-defined from $`\pi z`$ modulo this subgroup. On the line of (4) use a generator $`(k,z_*)`$ of the solutions in this lattice with $`k>0`$.

One point in (4) is a multiple of absolute value at least $`L/(4D_*)`$ of this generator. Consequently

```math
k\le4D_*,\qquad |z_*|\ll_D D_*. \tag{5}
```

Each such generator permits at most $`k B_0`$ distinct $`j`$ in the group. By (3) the number of distinct directions after rounding is therefore at most

```math
O_D(B_0\lambda D_*^{r+2})\lesssim D_*^{D+2} L^{3-r}.
```

There are $`\gtrsim L^2`$ of them, so $`r=1`$.

## 5. A common denominator

Write $`v`$ for a primitive integral normal to $`V`$. Then $`|v|=\lambda`$, by the covolume of the projected lattice, and $`v_0\ne0`$ for its first coordinate. Modulo $`M/B_0`$, $`\Phi`$ is a homomorphism on the integer coordinate $`v\cdot z`$. Since $`\Phi`$ of the first unit vector is one, for every integer $`z`$ we have

```math
v_0\Phi(z)\equiv v\cdot z\pmod{M/B_0}.
```

Use any $`z`$ with $`\pi z=z_*`$ in (5). It gives $`v_0 k j\equiv v\cdot z\bmod M/B_0`$ and $`|v\cdot z|\ll_D \lambda D_*`$. Thus with $`q_*=B_0|v_0|`$ we have, including rounding back to the original direction,

```math
q_*\lesssim D_*^l L^2,\qquad
\|k q_* s\|\ll_D B_0\lambda D_*/M
  \lesssim D_*^{l+1} L/N.
```

These estimates hold along a further subsequence of every subsequence with any sufficiently small fixed $`\gamma`$. As $`D_*^{l+1}\lesssim H^{4\gamma}`$, this proves (1) by diagonal choice.
