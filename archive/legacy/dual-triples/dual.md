# Short frequencies for three lattices

[Main results and proof index](README.md)

We give an upper bound on the [records with three different primes](adjacent.md#3-a-third-point). Write $`d=\det\Lambda`$, taking the determinant positive. For $`J\ge1`$ and

```math
J/2\le\tau\le\omega<2/3,\qquad
B\asymp_*P^{\zeta},\qquad \zeta=\omega-\tau,
```

we will prove

```math
\#\{\text{records}\}
  \lesssim P^{3J+2\omega-1+\zeta}+P^{2J+2\omega+\zeta}. \tag{D1}
```

This contradicts the lower bound $`P^{4J-\omega}`$ up to subpowers whenever $`\omega<5/8`$. Indeed $`3\omega+\zeta=4\omega-\tau<2\le1+J\le2J`$.

## 1. A lattice in dimension four

Fix $`t_1=0`$, $`B\le t_2\le2B`$ and $`|t_3|\le2B`$, all integral and distinct. Use three lattices $`L_i`$ from the earlier family, with different prime indices $`p_i\asymp_*P`$, such that $`L_1,L_2`$ share a point of $`Y`$. The records for this choice lie in

```math
\mathcal D=\{(x,h)\in\Lambda^2:x+t_i h\in L_i\ (1\le i\le3)\}.
```

The index in $`\Lambda^2`$ is $`p_1p_2p_3`$ by taking $`h=0`$ and using the Chinese remainder theorem on $`x`$. We count all its points with $`\|x\|_\infty\le1`$, $`\|h\|_\infty\le 2/B`$, thereby dropping several restrictions.

For a lattice $`L`$ write $`L^*`$ for its dual for the dot product. Fix $`\delta=1/1000`$. The point count is at most a constant times

```math
\frac{1}{d^2 P^3 B^2}\,
\#\{(u,v)\in\mathcal D^*:\|u\|_\infty\le\delta,\
\|v\|_\infty\le\delta B\} \tag{D2}
```

up to subpower losses. To see this, take a nonnegative Schwartz function on the line, bounded below by one on $`[-2,2]`$, with Fourier transform supported in $`[-\delta,\delta]`$. One can square the absolute value of the inverse transform of a smooth nonnegative bump at the origin, then normalize. Use its product in the four coordinates of $`(x,Bh)`$. Poisson summation gives (D2) by the determinant of $`\mathcal D`$ and the Fourier support. Equivalently, the periodized test on the lattice quotient has Fourier coefficients given by its transform at the dual lattice divided by the covolume, with only finitely many nonzero coefficients.

Each dual point is represented uniquely modulo $`(\Lambda^*)^2`$ as

```math
u\equiv\sum_i z_i,\qquad v\equiv\sum_i t_i z_i,\qquad
z_i\in L_i^*/\Lambda^*. \tag{D3}
```

Indeed each such choice gives a character trivial on $`\mathcal D`$, and the first sum determines all three terms by their relatively prime orders. The number of choices is the index just computed.

## 2. Missing frequencies

For every $`L_i`$ the set $`Y\cap L_i`$ contains two independent vectors in $`[-1,1]^2`$, by the lower count and nonproportionality. Thus every nonzero vector of $`L_i^*`$ has maximum norm at least $`1/2`$, since its evaluations are integral. Also $`p_i d\lesssim P^{-\tau}`$ by triangulating the lattice points in the square including the origin. In particular

```math
P^{-1-\omega}\lesssim d\lesssim P^{-1-\tau}.
```

Suppose $`z_k=0`$. At the other indices $`i,j`$ we have

```math
v-t_j u\equiv (t_i-t_j)z_i \pmod{\Lambda^*},\qquad
v-t_j u\in L_i^*,\qquad \|v-t_j u\|_\infty\le 3\delta B.
```

There are $`\lesssim B`$ possibilities for $`v-t_j u`$. In dimension one this uses the spacing just proved. If the vectors span the plane, triangulation gives the bound $`O(B^2 p_i d)`$, which suffices since $`\zeta\le\tau`$. Once this vector is known, it specifies $`z_i`$ since $`t_i-t_j`$ is a unit modulo $`p_i`$. The vector $`u`$ is now in a fixed coset of $`L_j^*`$, hence unique by spacing. This determines $`v`$ too.

Summing (D2) over $`\lesssim P^{3J}`$ lattice triples and $`O(B^2)`$ choices of indices $`t_2,t_3`$, the contribution with a missing frequency is at most

```math
\lesssim \frac{P^{3J}B}{d^2 P^3}
  \lesssim P^{3J+2\omega-1+\zeta}.
```

## 3. The first two frequencies

Assume now that all three $`z_i`$ are nonzero. Fix $`L_1,L_2`$ and $`t_2,t_3`$. Let $`Q`$ be rotation by $`90`$ degrees, so for any planar lattice $`L`$ the image of $`L^*`$ under $`(\det L)Q`$ is $`L`$. Since

```math
v-t_3u\equiv (t_1-t_3)z_1+(t_2-t_3)z_2 \pmod{\Lambda^*},
```

the vector

```math
m=p_1p_2 d\, Q(v-t_3u)
```

belongs to $`L_1\cap L_2`$. Indeed $`v-t_3u`$ belongs to $`(L_1\cap L_2)^*`$ and the intersection has determinant $`p_1p_2 d`$ by the distinct primes. The vector $`m`$ determines both $`z_1,z_2`$ by their orders and the invertible coefficients. Its norm is $`\lesssim P^2 d B`$.

There are at most $`\lesssim P^2 d B^2`$ possibilities for $`m`$. When they span the plane this follows by triangulating the points in the lattice box of this radius, including the origin. In the other case use the common point $`y\in Y\cap L_1\cap L_2`$. Any vector of the intersection not proportional to $`y`$ has norm at least $`p_1p_2 d/2`$ by taking a determinant against $`y`$. Any nonzero proportional vector has norm at least $`1/2`$ by primitivity and the shell restriction. Thus the minimum spacing is at least a constant for large $`P`$, since $`p_1p_2 d`$ grows by a power. This gives the claimed count also on a line.

## 4. Incidences for the third frequency

Fix one $`m`$ and representatives for $`z_1,z_2`$. For each choice of $`L_3,u,v`$ form the point

```math
w=u-z_1-z_2\in L_3^*.
```

Since it represents $`z_3\ne0`$, it determines $`L_3`$ as the kernel in $`\Lambda`$ of its dot product modulo one. Then $`w`$ determines $`u`$ and hence $`v`$ by $`m`$. All the points lie in one square of side $`2\delta`$.

For each $`y\in Y`$, the lines $`w\cdot y=n`$, $`n\in\mathbb Z`$, can meet the square for at most one $`n`$. Indeed the variation of this dot product on the square is at most $`4\delta<1`$. We thus have at most $`|Y|\lesssim P^{2\tau}`$ distinct real lines. Each point lies on $`\gtrsim P^\tau`$ of them, since every $`y\in Y\cap L_3`$ gives such an incidence and the directions are distinct.

It follows that there are $`\lesssim P^\tau`$ points. For completeness, with $`M`$ points and $`L`$ lines one has the Szemerédi–Trotter bound $`O((ML)^{2/3}+M+L)`$ for the number of incidences. Join consecutive points along each line, obtaining a simple graph with at least the incidence count minus $`L`$ edges. At most $`L^2`$ unordered pairs of edges cross at interior points and these use four distinct endpoints. Keep every vertex independently with probability $`r`$ and form the induced graph. Removing at most one edge per remaining crossing pair gives a planar graph. Thus for the original edge number $`E`$ we have $`r^2 E\le3rM+r^4 L^2`$ in expectation. If $`E>6M`$, take $`r=6M/E`$ to get $`E^3\le72 M^2 L^2`$, as claimed. Applying the bound to the lower incidence count $`M P^{\tau-o(1)}`$ gives the asserted estimate.

Finally the contribution with all three frequencies present is at most

```math
\lesssim \frac{B^2 P^{2J}\cdot P^2 d B^2 \cdot P^\tau}{d^2 P^3 B^2}
  \lesssim P^{2J+2\zeta+\tau+\omega}
  = P^{2J+2\omega+\zeta}.
```

This proves (D1).
