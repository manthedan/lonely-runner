# A determinant with repeated lines at an auxiliary prime

[Incidence exponents](paths.md#3-exponents-for-the-incidences) · [Assignments](assign.md)

## 1. One incidence per prime

Fix an endpoint pair retained in [Paths §3](paths.md#3-exponents-for-the-incidences). There are $`\asymp_*P^m`$ projective points $`L`$, each with $`\asymp_*P^\eta`$ incidences. At each point choose just one incidence per auxiliary prime $`p^\sharp`$ occurring there. This leaves $`\gtrsim P^u`$ primes per point. An incidence uses the residue line with normal

```math
(c_{p,0},c_{p,k},1)
```

modulo $`p^\sharp`$ by (16). There are $`\lesssim P^g`$ possibilities for a prime with its line, since $`p`$ is fixed at each $`p^\sharp`$ and there are at most $`\lesssim P^\rho`$ possible digits at either endpoint.

Choose $`\epsilon>0`$ sufficiently small that with $`d=g-u+\epsilon`$ and $`b_0=m-d-\epsilon`$ we have

```math
m>3d+\epsilon,\qquad
b_0>g-u,\qquad 2 b_0>m.
```

This is possible by (18) and $`g\ge u`$.

Except for a fixed power saving in the number of points, each point lies on an ordinary rational line containing at least $`P^{b_0}`$ of the points. Indeed, otherwise select on a subsequence $`\asymp_*P^m`$ exceptional points at one endpoint pair per instance. Use [the line criterion (1) of Line Sieve](../line-sieve/valuation.md#2-a-dimension-criterion) at degree exponent $`d`$. For each prime, group rows of the determinant by their prescribed line at that prime, using the single chosen incidence per point at that prime. Thus the groups at the prime are disjoint.

The criterion applies since there are at most $`\lesssim P^g`$ groups in total, each row participates in $`\gtrsim P^u`$ groups, $`2u>g`$ and $`d>g-u`$. The row heights are at most $`P^{k+2}`$. Thus all the exceptional points lie on one nonzero homogeneous polynomial of degree $`\asymp_*P^d`$.

On its nonlinear irreducible components the total point count is

```math
\lesssim P^{3d+\epsilon}+P^{d+g-u}.
```

For the first term use [the real estimate for large component degrees](../line-sieve/curves.md#2-large-component-degree), which uses only the height bound. For bounded component degree use [the proof there for bounded degrees](../line-sieve/curves.md#3-bounded-component-degree). If a component contains more than the bounded number of points required there, every prescribed line outside a subpower number of primes meets its reduction in a bounded number of residue points. For the $`n`$ points on this component, consider the chosen incidences outside these primes. Split them into classes by prime, prescribed line and residue point. These classes number at most $`\lesssim P^g`$ and two distinct points belong to $`\lesssim1`$ common classes by a nonzero minor and the choice of just one incidence per prime. Hence the total $`U`$ of these incidences satisfies

```math
U^2\lesssim P^g(U+n^2),\qquad
U\gtrsim nP^u.
```

Since $`2u>g`$ we have $`n\lesssim P^{g-u}`$, giving the second term after summing over components. Thus one linear component contains $`\gtrsim P^{m-d}`$ exceptional points, a contradiction since such a line is defined over the rationals.

## 2. Restoring all incidences

Return to all the incidences counted in (11) after the common selections in Paths §§2–3. Discard exceptional points. This costs a vanishing fraction of incidences since the point bound was uniform and every retained point had $`\asymp_*P^\eta`$ incidences.

Assign each remaining point to one rational line of size at least $`P^{b_0}`$. The sum of the sizes of these lines at the endpoint pair is $`\lesssim P^m`$. Indeed, if there are $`J`$ lines with total size $`S`$, two distinct lines have at most one common point, so $`S^2\lesssim P^m(S+J^2)`$ by Cauchy–Schwarz. Use $`S\ge J P^{b_0}`$ and $`2 b_0>m`$ to absorb the second term.

On a line of size $`n\ge P^{b_0}`$ discard incidences for which the prescribed line differs from the reduction of this ordinary line. Such an incidence forces a specified residue point at its prime, by intersection of two distinct lines. Split by the prime with the two endpoint digits modulo it. There are at most $`\lesssim P^g`$ such classes. A single point contributes at most $`\lesssim1`$ incidences to a class by the lift multiplicity at a specified digit in [Paths §1](paths.md#1-paths-and-branches). Two distinct points can share classes at only subpower many primes by a nonzero minor. At each such prime a point may contribute to $`\lesssim P^\rho`$ classes by the **total** lift multiplicity in Paths §1. For the total $`W`$ discarded on this line we obtain by Cauchy–Schwarz

```math
W^2\lesssim P^g(W+n^2 P^\rho),\qquad
W\lesssim P^g+nP^{(g+\rho)/2}.
```

This saves a power against $`n P^\eta`$, since $`b_0>g-u\ge g-\eta`$ and $`\eta=u+\rho>(g+\rho)/2`$. Summing over all lines proves that the discard is negligible.

After removing projected paths left with too few incidences, we have $`\gtrsim E`$ incidences with $`\gtrsim P^\eta`$ incidences per retained projected path. At every incidence the assigned rational line reduces to the prescribed residue line. We will use [the resulting rational values at every right vertex](assign.md).
