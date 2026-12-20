# Following residues along paths

[Equality in the four-step count](counts.md#3-equality-and-residue-transport) · [Main results](README.md)

## 1. The graph of matches

Use the selected graph $`A`$ at (21). We have at most $`\lesssim P^3`$ left vertices and $`\lesssim P^{2.5}`$ right vertices, of degrees bounded by $`\lesssim P^{.5}`$ on the left and $`\lesssim P`$ on the right. In either direction a specified label allows only subpower many incident edges.

Make a second graph by attaching to a vertex a prime $`h`$ and one residue at it from [Counts §3](counts.md#3-equality-and-residue-transport). Use (22) for its edges. Each vertex of $`A`$ gives $`\lesssim P^{.5}`$ vertices in this graph, with $`\lesssim P^{.25}`$ over any one prime. We have $`\gtrsim P^4`$ edges, matching the bound from either side by injectivity on each ordinary edge.

By dyadic selection keep $`\gtrsim P^4`$ matches for which the sizes of the two residue lists at the prime have fixed exponents. These exponents are equal. Indeed if one list is shorter by a power, each incident edge of $`A`$ matches at most the shorter length from the longer list. Summing over edges, vertices and primes on the side of longer lists gives a power saving. Write the common size as $`\asymp_*D_0`$ with

```math
D_0=P^\Delta,\qquad 0\le\Delta\le.25,
  \qquad M_0=P^{.5-\Delta}.
```

Each vertex now uses at most $`\lesssim M_0`$ primes.

Prune the graph of matches to retain $`\gtrsim P^4`$ edges with all positive degrees $`\asymp_*P^{.5}`$ on the left and $`\asymp_*P`$ on the right. This follows from the degree and vertex bounds by iterative pruning. Keep the original lists of the chosen sizes for use as upper bounds. A path in the graph of matches determines an ordinary path in $`A`$, and conversely the ordinary path and one initial prime and residue allow at most one such path of matches. We use all ordinary paths with distinct primes as edge labels. This requirement costs negligibly on paths of matches of any fixed length by the one-label degree bounds.

## 2. Starting at a light label

From right vertices take paths of 20 steps in the graph of matches, with pairwise distinct labels. Here and below this counts walks, so vertices may repeat. The number of paths is $`\asymp_*P^{3+15}`$. At a current right vertex $`v`$ and fixed final right vertex $`w`$, call a departure label heavy for a given remaining even length if it starts more than a $`P^{-1/4}`$ fraction of all ordinary paths from $`v`$ to $`w`$ of that length with distinct labels. Otherwise call it light. For this test ignore the prefix already traversed.

There are at most $`P^{1/4}`$ heavy labels for each such choice. Ordinary paths of length 20 having all of their first six right departures heavy number at most

```math
\lesssim P^{2.5+2.5+15-6(3/4)}.
```

Indeed fix both ends, then use the label bound at those departures and the ordinary degree bounds elsewhere. Even after including $`\lesssim P^{.5}`$ choices of initial prime and residue this saves a power.

Use one of these six departure positions with $`\gtrsim P^{3+15}`$ paths of matches light there, and start afresh at that position. For remaining length $`2l`$, $`5\le l\le10`$, the removed prefix has $`\lesssim P^{1.5(10-l)}`$ choices given the new starting vertex of the match graph, by reverse degrees. Thus for

```math
L_0=P^{1.5l}
```

there are $`\gtrsim P^3 L_0`$ paths of matches of length $`2l`$ with a light first label. Fix an ordinary right vertex $`v`$ supporting $`\gtrsim P^{.5} L_0`$ of them.

## 3. Pairing by the last residue

Let $`n_w`$ be the number of ordinary paths of length $`2l`$ with distinct labels from $`v`$ to the right vertex $`w`$. Consider ordered pairs of such paths at the same $`w`$, with weight $`1/n_w`$ for each pair. Their total weight is $`\sum_w n_w\lesssim L_0`$. For a prime $`h`$ and terminal residue at $`w`$, count paths of matches from the preceding selection over $`v`$ ending there. If $`m`$ is this count, the sum of $`m^2/n_w`$ is at least

```math
\gtrsim\frac{(P^{.5}L_0)^2}{P^{.5}\sum_w n_w}
\gtrsim P^{.5}L_0
```

by Cauchy–Schwarz. Thus we count common terminal residues of the two paths at a common prime, allowing different starting residues.

Require the first path to have a light first label, and discard pairs where this label occurs anywhere on the second path. The discarded ordinary weight is at most $`2lP^{-1/4}\sum_w n_w`$ by fixing the second path and using lightness. Each ordinary pair accounts for $`\lesssim P^{.5}`$ coincidences by injectivity on the second path. Thus the lower bound survives.

Compose the affine expressions on these ordinary paths, first along the first path and then back along the second. Use $`x\mapsto qx-I`$ going from left to right, and its inverse going from right to left, for label $`q`$ and branch $`I`$. This gives a rational affine map $`g`$ for each ordinary pair, called a loop here. The coefficients have polynomial height. At a coincidence all denominators along the loop are units modulo $`h`$ by the definition of a match. The map $`g`$ takes the starting residue of the first path to that of the second, modulo $`h`$. Denote the original residue list at $`v,h`$ by $`Y_h`$.

We conclude that for $`\gtrsim M_0`$ primes $`h`$, loops of total weight $`\gtrsim L_0`$ at that prime have

```math
|Y_h\cap gY_h|\gtrsim D_0.
```

Indeed there are at most $`\lesssim M_0`$ primes and $`\lesssim D_0`$ coincidences per loop at each. Hence the preceding lower bound $`\gtrsim P^{.5}L_0`$ permits both requirements, using common thresholds small enough up to subpowers. Use only loops whose actual labels avoid $`h`$.

## 4. A common rational point

For each of these primes we may keep loops of total weight $`\gtrsim L_0`$ with their graphs modulo $`h`$ all parallel or all through one point. For $`\Delta=0`$ choose a most frequent pair of starting and ending residues. Otherwise apply [Murphy, Upper and lower bounds for rich lines in grids, Theorem 4](https://arxiv.org/pdf/1709.10438#page=3). To check the weights, combine loops giving identical residue maps and select a dyadic band of their combined weights, losing subpowers since all nonzero weights are between fixed powers. This leaves a set of distinct lines each meeting $`Y_h\times Y_h`$ in at least $`\gamma |Y_h|`$ points, for some $`\gamma=P^{-o(1)}`$ common to the primes. For any fixed large integer $`J`$, eventually

```math
(\gamma/2)^{2^J}\ge 1/|Y_h|,\qquad
|Y_h|\le(\gamma/2)^{2^J} h
```

since $`0<\Delta\le .25`$. The theorem gives such a family of parallel or concurrent lines with relative size at least a constant times
$`(\gamma/2)^{C 2^J}|Y_h|^{-C/J}`$ for an absolute $`C`$. Taking $`J`$ arbitrarily large gives only subpower loss, uniformly. The weights on the chosen band differ by at most a factor two, proving the assertion.

Each fixed rational slope of a loop accounts for total weight $`\lesssim P^{2.5}`$. Indeed fix $`w`$ and the second path. Then the first path's slope is prescribed. Its numerator and denominator are products of distinct primes in alternating positions with no cancellation, so the labels are determined up to boundedly many orders. Given the labels, the start $`v`$ leaves subpower choices of path. Sum over the second paths with weight $`1/n_w`$, then over $`w`$.

For each prime count pairs of retained loops with product weights, summing over the primes. The total is $`\gtrsim M_0 L_0^2`$. Pairs with equal rational slopes are negligible by the preceding bound and $`L_0\ge P^{7.5}`$. Any two distinct rational slopes can agree modulo only subpower many primes, so the contribution of parallel families or equal residue slopes is negligible too, since $`M_0\ge P^{.25}`$.

Consequently loop pairs of total product weight $`\gtrsim L_0^2`$ each have $`\gtrsim M_0`$ primes in common where their graphs meet at the point chosen at that prime and their slopes differ there. Their rational intersection $`(s_0,t_0)`$ reduces to this point at all those primes. These points have height at most $`P^{500}`$. Indeed a loop uses at most 40 affine maps with integer data of size $`\lesssim P`$. The product of their two by two homogeneous matrices has entries $`\lesssim P^{40}`$. Clearing denominators and intersecting two distinct graphs gives the stated bound with room to spare.

Only subpower many rational points of this height can agree with the chosen points at $`\gtrsim M_0`$ primes. Two distinct possibilities share only subpower many such primes by a nonzero cross determinant. Cauchy–Schwarz over the $`\lesssim M_0`$ primes gives the list bound, as in [Candidates §4](candidates.md#4-corresponding-right-values). Hence for some fixed rational point $`(s_0,t_0)`$ we have

```math
g(s_0)=t_0
```

for loops of total weight $`\gtrsim L_0`$, by retaining the first member of each pair giving that point.

## 5. The first edge

A fixed first label costs at most $`\lesssim L_0/P`$ in loop weight. In fact for each first path, summing over second paths at its endpoint with weight $`1/n_w`$ costs at most one. The fixed label saves a factor $`P`$ in the degree count from $`v`$. Delete the subpower many first labels dividing either denominator of $`s_0,t_0`$.

For a remaining first label $`q`$ and its branch $`I`$, the first step sends $`s_0`$ to $`(s_0+I)/q`$. The label occurs nowhere else on the loop by the distinct-label restriction and the deletion in §3. All subsequent maps are therefore invertible over the rationals with unit denominator at $`q`$. Running backwards from $`t_0`$ shows that $`(s_0+I)/q`$ has denominator prime to $`q`$. Thus

```math
s_0\equiv-I\bmod q.
```

We have $`\gtrsim P`$ different first labels, at one right vertex of the selected graph with this same value. This contradicts [Systems §2](systems.md#2-returning-assignments-to-the-rows). It excludes (6), completing Theorem 1 and its corollaries.
