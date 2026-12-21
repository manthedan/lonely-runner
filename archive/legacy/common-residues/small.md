# Compression for shorter intervals of multipliers

[Main results and proof index](README.md)

We prove the same conclusion as [compression](compress.md) under its other hypotheses, now for $`0<\alpha<1/2`$. This overlaps the first proof and completes the multiplier range. We continue to use $`H=N^\alpha`$, $`T=N/H`$, $`Q=qr\asymp_* H^2`$. Put

```math
R=N/H^2=T/H.
```

This parameter grows by a fixed power.

## 1. One class of labels

Choose $`\asymp_* N`$ labels $`n`$ with $`\asymp_* H`$ incidences at each. Some class of such labels modulo $`Q`$ contains at least $`R N^{-o(1)}`$ labels. Keep a subset of size $`\asymp_* R`$. By Cauchy on the possible $`h`$ there are $`\asymp_* R^2`$ pairs of distinct labels here with $`\asymp_* H`$ common multipliers. Fix $`n_0`$ with $`\asymp_* R`$ such partners and write

```math
d=(n-n_0)/Q\ne0.
```

Use $`\mathcal A`$ for the resulting $`\asymp_* R`$ distinct signed integers $`d`$. For each $`d\in\mathcal A`$ we have a set $`B_d`$ of $`\asymp_* H`$ multipliers of magnitude at most $`H N^{o(1)}`$ with

```math
M d B_d\subseteq U-U \tag{1}
```

by subtracting the equations at these two labels.

As in [compression §3](compress.md#3-recovering-one-divisor), the lower bound $`|U|\ge T N^{-o(1)}`$ follows by counting products in residue classes. By [Plünnecke's inequality](tools.md#2-small-sumsets) $`|k(U-U)|\le T N^{o(1)}`$ for every fixed positive integer $`k`$.

## 2. Counting possible spans

We show that for a positive integer $`L`$ a subset of size $`\asymp_* R`$ of $`\mathcal A`$ consists of multiples of $`L`$ of absolute value at most $`L R N^{o(1)}`$. Choose a sufficiently large fixed integer $`k`$ depending only on $`\alpha`$ and the polynomial bound for the labels. For every ordered $`k`$-tuple $`d_1,\ldots,d_k`$ in $`\mathcal A`$, the map

```math
(h_1,\ldots,h_k)\longmapsto \sum_i d_i h_i
  \quad\text{on }\prod_i B_{d_i}
```

has image of size at most $`T N^{o(1)}`$ by (1) and $`M\ne0`$. Subtract a fixed point in a largest fiber. This gives at least $`H^k/(T N^{o(1)})`$ distinct integer vectors orthogonal to $`(d_i)`$ in a box of side $`H N^{o(1)}`$.

Take their real span $`V`$, of dimension $`s=k-j`$, where $`j\ge1`$. The lattice $`V\cap\mathbb Z^k`$ has determinant at most

```math
D_j=T H^{-j} N^{o(1)}. \tag{2}
```

Indeed choose $`s`$ independent vectors from the box and count by cosets of their lattice, using disjoint translates of a fundamental parallelepiped in each coset. The number of vectors in range is at most $`H^s N^{o(1)}`$ divided by the determinant. This gives (2). Since the determinant is at least one by the integral minors, $`j\le (1-\alpha)/\alpha+o(1)`$, bounded independently of $`k`$.

For fixed $`j`$ with $`D_j\ge1`$, the number of possible $`V`$ is at most

```math
D_j^{\,k} N^{o(1)}. \tag{3}
```

To verify this, choose independent vectors of the lattice with product of Euclidean lengths bounded by a dimensional constant times the determinant. This standard bound also follows by induction on dimension. A shortest nonzero vector $`v`$ is primitive. Orthogonal projection off its span gives a lattice of determinant divided by $`|v|`$. Every nonzero projected vector has length at least $`\sqrt3\,|v|/2`$, by choosing a lift with component along $`v`$ of length at most $`|v|/2`$ and using minimality. Thus the independent vectors supplied by induction in the projection lift with lengths changing by at most a fixed factor. Adjoin $`v`$ to prove the bound. For (3), enumerate dyadic length ranges for the independent vectors. A vector with length at most $`Z`$ has $`O_k(Z^k)`$ integral choices for $`Z\ge1`$, proving (3) on multiplication and summation over the ranges.

For each possible $`V`$, a tuple $`(d_i)\in V^\perp`$ is fixed by $`j`$ entries, each of size at most $`N^{\beta+o(1)}`$. Thus for $`j\ge2`$ the tuple count is bounded by

```math
(T H^{-j})^k N^{\beta j+o(1)}.
```

This is negligible compared with $`|\mathcal A|^k\asymp_* (T/H)^k`$ for sufficiently large fixed $`k`$. The choice can be simultaneous over the bounded range of $`j`$.

## 3. A common divisor

The remaining tuples have $`j=1`$. The primitive vector normal to $`V`$ has Euclidean length equal to the lattice determinant, hence at most $`R N^{o(1)}`$. To recall the equality, choose any integral vector whose dot product with the primitive normal is one. This vector together with a basis of the kernel lattice is a basis of $`\mathbb Z^k`$. The vector's perpendicular distance to $`V`$ is the reciprocal length of the normal. Consequently

```math
\max_i |d_i|\le \gcd(d_1,\ldots,d_k)\,R N^{o(1)}.
```

Fix $`d_1`$, retaining $`\asymp_* R^{k-1}`$ tuples, and then their common gcd $`L`$ by the divisor bound for $`d_1`$. There are $`\asymp_* R`$ distinct values of $`d_2`$ in these tuples, proving the assertion of §2.

Use these $`d_2`$ in (1). The union of the resulting sets of products has $`\asymp_* T`$ elements, since any fixed product has at most subpower many factorizations after dividing by the constant $`M`$. Each is in $`M L`$ times an interval of integers of length at most $`T N^{o(1)}`$. The [same covering argument](compress.md#3-recovering-one-divisor) applied to this subset of $`U-U`$ gives the conclusion. The [subsequent path proof](wide.md) uses only the conclusion of compression, the other hypotheses and $`0<\alpha<1`$, so it gives a grid also in this range.
