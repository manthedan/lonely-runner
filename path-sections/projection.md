# Projecting from a point

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-a-counting-theorem). Put $`M=P^m`$ and $`S=P^s`$. Make a linear change of variables so that the body is $`[-1,1]^3`$.

## 1. Pairs on real lines

View the nonproportional vectors of $`Y`$ as distinct points in a real projective plane. Work in an affine chart containing these points. A line in that chart represents a linear plane in the three-dimensional vector space.

Ignore pairs on lines containing more than $`\sqrt M`$ points of $`Y`$. There are $`\lesssim\sqrt M`$ such lines by the [Szemerédi–Trotter theorem](../common-residues/tools.md). On the remaining lines $`\ell`$ determined by point pairs we have

```math
\sum_{\ell}|Y\cap\ell|^3\lesssim M^2. \tag{3}
```

Indeed a block of sizes $`[b,2b)`$, $`b\ge2`$, has $`\lesssim M^2/b^3+M/b`$ lines.

For each $`L`$, at least $`99`$ percent of its ordered pairs of distinct distinguished points remain for all large $`P`$, even after we also require independence of the pair modulo $`p_L`$. Here are details.

* Ignored lines carrying at most $`S^{1/8}`$ points of $`Y_L`$ take at most $`\lesssim\sqrt M S^{1/4}`$ pairs. This saves a power against $`S^2`$ since $`m<7s/2`$.
* Lines carrying between $`S^{1/8}`$ and $`S^{9/10}`$ points take $`\lesssim S^{2-1/8}+S^{1+9/10}`$ pairs by the same dyadic argument applied to $`Y_L`$.
* There are $`\lesssim S^{1/10}`$ lines carrying more. The sum of their incidences with $`Y_L`$ is at most $`|Y_L|+O(P^{o(1)}S^{1/5})`$ by pairwise intersections. Hence their cost in pairs is at most $`(.001+o(1))|Y_L|^2`$ by the hypothesis on planes.
* All reductions are nonzero by primitivity. The points reducing into a given line through zero modulo $`p_L`$ lie in a sublattice of index $`p_L^2`$. If these points span three real dimensions, triangulation bounds their number by $`\lesssim P^{u-1}`$, which saves a power against $`S`$. Indeed each lattice tetrahedron has volume at least $`p_L^2\det\Lambda/6`$. Otherwise use the hypothesis on planes. Thus dependent pairs modulo $`p_L`$ cost at most $`.001|Y_L|^2`$ for large $`P`$.

## 2. A planar sieve

Fix $`y\in Y`$. Orthogonal projection along $`y`$ identifies $`\Lambda/\mathbb Z y`$ with a planar lattice of determinant $`\det\Lambda/|y|`$, by completing the primitive vector $`y`$ to a basis. The projected points of $`Y`$ lie in a disk of radius $`\sqrt3`$, whose area divided by this determinant is $`\lesssim P^{1+u}`$.

For each line retained in (3) through $`y`$, take a primitive quotient vector $`w`$ giving its direction, fixing either sign once. The vector is in the same disk since it comes from a nonzero projected vector by removing content. Give it weight $`n_{y,w}`$ equal to the number of other points of $`Y`$ on the line. Thus by (3)

```math
\sum_{y,w}n_{y,w}^2\lesssim M^2. \tag{4}
```

For each prime $`p`$ in use consider all $`L`$ of index $`p`$ with $`y\in Y_L`$. Their images in the quotient determine distinct projective directions modulo $`p`$. Indeed the plane corresponding to $`L`$ is the full preimage of that direction. Write $`D_{y,p}`$ for their number, and let $`f_{y,p}`$ be the indicator of these directions minus $`D_{y,p}/(p+1)`$. Thus

```math
\sum_{y,p}\|f_{y,p}\|_2^2\le\sum_{y,p}D_{y,p}\lesssim DS \tag{5}
```

in counting measure.

Each pair retained in §1 contributes at its first point $`y`$ to the indicator in this definition. Removing content preserves the direction because the pair is independent modulo $`p`$. For a fixed prime and pair there is at most one such $`L`$. Hence

```math
DS^2\lesssim
\sum_{y,w}n_{y,w}\left|\sum_p f_{y,p}(w)\right|
  + M DS/P.
```

The last term saves a power since $`m-s<1`$.

Apply [Rough Planes, Theorem 2](../rough-planes/README.md#1-results) in each quotient, writing the disk in lattice coordinates. Our functions are primitive in the sense of that theorem by their zero mean. Use dyadic prime blocks and Cauchy over blocks. The primes are eventually in the required ranges for every fixed exponent loss, which we can then take arbitrarily small. We obtain

```math
\sum_{y,w}\left|\sum_p f_{y,p}(w)\right|^2
  \lesssim (P+P^u) DS
```

by (5). Cauchy and (4) give $`DS^2\lesssim M((P+P^u)DS)^{1/2}`$, proving (1).
