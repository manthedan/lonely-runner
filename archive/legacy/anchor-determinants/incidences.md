# Projecting a neighborhood by one determinant

[Main results and proof index](README.md)

Use $`\lesssim,\gtrsim,\asymp_*`$ for inequalities or equality up to uniform factors $`P^{o(1)}`$ as $`P\to\infty`$. The following strengthens [the endpoint estimate for prime-index lattices](../paired-lattices/lattices.md). Its arithmetic input is [Raw Normals, Theorem 1](../raw-normals/README.md#1-a-raw-count).

**Lemma.** Let $`\Lambda`$ be a planar lattice and $`B`$ a centered parallelogram. Take a set $`\mathcal L`$ of different index-$`p`$ sublattices of $`\Lambda`$ for primes $`p\asymp_*P`$, allowing repeated primes, and a set $`Y\subset B`$ of primitive vectors of $`\Lambda`$ with no two proportional. Suppose

```math
|B|/\det\Lambda\lesssim P^{1+\omega},\qquad
|\mathcal L|\lesssim P^J,\qquad |Y|\lesssim P^{2\tau}.
```

For fixed exponents

```math
0<\tau\le\omega<1,\qquad 3J>5\omega+(2\omega-1)_+,
\tag{1}
```

one cannot have

```math
\sum_{L\in\mathcal L}|Y\cap L|\gtrsim P^{J+\tau}.
\tag{2}
```

In particular the conclusion holds at $`J=2\omega`$ for every $`0<\omega<1`$, and for $`J\ge1`$ and $`\omega<4/7`$.

## 1. A neighborhood with one prime per lattice

Suppose (2) holds. Transform $`B`$ linearly to $`[-1,1]^2`$. By [the intersection bound](../paired-lattices/lattices.md#1-choosing-the-two-basis-directions), two distinct lattices of $`\mathcal L`$ have intersection of determinant $`\gtrsim P^{1-\omega}`$. Thus they share at most one element of $`Y`$.

Put $`\lambda=J-\tau`$, which is greater than $`\omega/2`$ by (1). Discard lattices with fewer than two points. All remaining incidences are at points of norm $`\gtrsim P^{-\omega}`$ since they have a nonproportional partner of bounded norm in a lattice of determinant $`\gtrsim P^{-\omega}`$. Retain one dyadic norm band attaining (2), taking the points there as our new $`Y`$. If $`d_x`$ is the number of retained lattices through $`x`$, then

```math
\sum_x d_x(d_x-1)\lesssim P^{2J}.
```

We may discard points not having $`d_x\asymp_*P^\lambda`$. Indeed a cutoff above $`A P^\lambda`$ loses at most $`P^{J+\tau+o(1)}/A`$ incidences and one below $`P^\lambda/A`$ has the same estimate by $`|Y|`$. Take $`A`$ a sufficiently large subpower. Discard lattices now supporting fewer than a sufficiently small subpower fraction of $`P^\tau`$ points. Retain the earlier degrees of points for counting, so those counts may use lattices dropped in this last step.

Choose $`y\in Y`$ on $`\asymp_*P^\lambda`$ surviving lattices, possible by (2). The indices of these lattices are distinct, because $`y`$ is nonzero modulo every prime and specifies its line. Put

```math
S=\bigcup_{L\ni y} (Y\cap L)\setminus\{y\}
```

using only these surviving lattices. Then $`|S|\gtrsim P^J`$ since the sets are disjoint after removing $`y`$. At each $`x\in S`$ denote its corresponding prime by $`p_x`$. We have

```math
d(x)=\frac{\det(y,x)}{\det\Lambda}=p_x m_x,\qquad
0<|m_x|\lesssim P^\omega.
\tag{3}
```

Each value $`d(x)`$ allows $`O(1)`$ points in the shell. Indeed they differ by integer multiples of the primitive vector $`y`$.

Take the earlier lattices **not** through $`y`$. Each point of $`S`$ still has $`\asymp_*P^\lambda`$ incidences there. Thus for these lattices with $`A_L=S\cap L`$ we have

```math
\sum_L |A_L|\gtrsim P^{J+\lambda}.
```

Only keep $`L`$ with $`|A_L|\gtrsim P^\lambda`$, preserving the estimate. In each $`A_L`$ the primes $`p_x`$ are all distinct, again by the intersection bound.

## 2. The number of short relations

Use the reduced basis of [Paired Lattices](../paired-lattices/lattices.md#1-choosing-the-two-basis-directions) for each $`L`$. It identifies $`A_L`$ with a subset $`A`$ of the integer box $`[-I,I]\times[-J_0,J_0]`$ with $`I\ge J_0\ge1`$ and $`V=I J_0\lesssim P^\omega`$. In particular $`\lambda\le\omega`$. Let

```math
Z=\left\lceil 1000\,V/|A|\right\rceil\lesssim P^{\omega-\lambda}.
```

Here $`I/Z`$ grows by a power since $`I\ge\sqrt V`$ and $`\lambda>\omega/2`$. There are $`\gg V/Z^2`$ nonzero integer steps $`h`$ with coordinates bounded in absolute value by $`I/Z,J_0/Z`$ respectively, including when only one coordinate can vary.

For each step the number of pairs of a start $`u`$ in the box with doubled sides and an index $`1\le i\le Z`$ such that $`u+i h\in A`$ equals $`Z|A|`$. The starts with fewer than three such indices contribute at most $`50V`$. By the cubic mean bound over $`O(V)`$ starts, the number of choices of a start with three indices $`i<j<k`$ is therefore $`\gg Z^3 |A|^3/V^2`$. For those indices write $`x_1,x_2,x_3`$ for the corresponding points of $`A_L`$, and $`a=j-i`$, $`b=k-j`$. We get

```math
b x_1+a x_3=(a+b)x_2.
```

Given these points and $`a,b`$, the step is determined and only $`O(Z)`$ starts are possible. Thus the number of records $`(x_1,x_2,x_3,a,b)`$ is $`\gg |A|^3/V`$. Distinct lattices give disjoint records, so the total is

```math
\gtrsim P^{J+3\lambda-\omega},
\tag{4}
```

by the cubic mean bound once more.

Apply (3) to each relation. We obtain

```math
(b m_{x_1})p_{x_1} - ((a+b)m_{x_2})p_{x_2}
  + (a m_{x_3})p_{x_3}=0.
```

Every coefficient is nonzero of absolute value $`\lesssim P^{2\omega-\lambda}`$. The three distinct primes belong to one list of size $`\lesssim P^\lambda`$. The coefficients and primes give only subpower many records by the divisor bound applied to the coefficients, followed by the shell multiplicity bound for (3). By [Raw Normals (2)](../raw-normals/README.md#1-a-raw-count), with reduced triple height $`\asymp_*P`$, the count is at most

```math
\lesssim P^{\lambda+2\omega+(2\omega-1)_+}.
```

Comparison with (4) gives $`J+2\lambda\le3\omega+(2\omega-1)_+`$. But $`J+2\lambda=3J-2\tau\ge3J-2\omega`$, contradicting (1).
