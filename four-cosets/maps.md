# Random changes of coordinates

[Statement](README.md) · [The model](model.md)

## 1. On the line

We construct a random map $`J:\mathbb R\to\mathbb R`$ fixing zero and preserving Lebesgue measure. We use bijectivity modulo null sets. The maps and their inverses can be evaluated almost surely at each fixed input. The following identities are in law, jointly on any fixed countable collection of inputs. For fixed $`s`$ and $`q>0`$ we need

```math
t\longmapsto J(t+J^{-1}(s))-s\ \sim J,\qquad
t\longmapsto qJ(t/q)\ \sim J. \tag{2}
```

Almost surely $`J`$ is continuous at every point outside a countable set, and at any finite tuple of distinct fixed nonzero inputs the values have a joint density.

Choose $`L\in[1,2)`$ with $`\log_2 L`$ uniform. At each integer level $`j`$ partition the line into half-open intervals of length $`L2^j`$ using a uniform offset modulo that length, compatible under reduction to every finer level. This law exists by consistency of the uniform measures. Almost surely zero is never a boundary, and any compact set eventually lies in the same interval as zero, by the bound on meeting a coarse boundary. Attach independent uniform permutations of the two children to all parent intervals. Let $`e_j(t)`$ denote the permuted bit of the child of the level $`j`$ interval followed by $`t`$. Put

```math
J(t)=L\sum_{j\in\mathbb Z}
2^{j-1}(e_j(t)-e_j(0)).
```

The large-index differences eventually vanish and the fine tail converges absolutely. The formula is measurable, with a uniform bound on bounded sets for each such hierarchy.

For clarity, the output hierarchy is determined by the permuted bits along the path of zero. The level $`j`$ interval containing zero has left endpoint

```math
-L\sum_{i\le j}2^{i-1}e_i(0).
```

These offsets have the same joint law as the original ones, independently of the input grid given $`L`$, since all those bits are independently fair. Match the two paths of zero, sending each other child along those paths to the other child on the output side. Away from those paths the child bijections are independently fair. The displayed formula implements this correspondence by the successive child choices.

Up to the countable exceptions of endpoint expansions, each input cell maps onto its assigned output cell and preserves length measure, by the same statement of lengths on every refinement. This also proves continuity at inputs outside grid boundaries, since a fine cell goes into a closed interval of the same length. The correspondence has the same law in reverse. Indeed the grids are conditionally independent and identically distributed. Off the matched paths each finite depth of the inverse tree again has independent fair child permutations, as one sees by revealing the top permutations first and then inverting the independent subtrees. In particular, a fixed nonzero input, once in a cell away from zero, has a uniform output in the corresponding cell conditional on the grids and the coarser permutations. This holds independently in disjoint such cells. It proves the density assertion, and the same holds in reverse. The paths of any fixed input and of a fixed inverse input thus avoid the null endpoint exceptions almost surely, with the matched origin covered directly. The inverse can be defined by the same measurable series on the reverse hierarchy.

Input recentering $`J(t+b)-J(b)`$ at fixed $`b`$ preserves the law by stationarity of the input grid and its independent permutations. Apply this also to the inverse, then invert, to obtain the first law in (2). Scaling by $`q`$ multiplies the grid scale by $`q`$. Reindexing levels brings it back into $`[1,2)`$ with the original logarithmic law, proving the second identity. The first transformation can also be used on a random list independent of the maps after recentering. This follows by conditioning on the list.

## 2. On the finite adèles

Independently choose a Haar random isometry of $`\mathbb Q_2`$ fixing zero, and use the identity at all other places. Write $`J_f:F\to F`$ for the product map. The stabilizer of zero is compact by its compatible actions on finite partitions of the balls centered at zero. One description uses permutations of the two child balls. Match the nested balls of zero to themselves. Away from their path use independent fair permutations. This gives uniform maps on all finite truncations by recursion and hence Haar measure on the compact group. The map is a continuous bijection preserving volume and it preserves $`K`$. At distinct nonzero inputs to the $`2`$-adic map, the outputs have joint density. After separation into balls away from zero the remaining child permutations give independent uniform points.

Both identities in (2) hold for $`J_f`$ with $`s\in F`$ and $`q`$ a positive rational. Conjugating by scalar multiplication preserves the stabilizer and hence Haar law. To check recentering it suffices to work in $`\mathbb Q_2`$. For $`s\ne0`$ write $`b=J_f^{-1}(s)`$ in that coordinate. It is uniform on the sphere through $`s`$. Conditional on $`b`$ the map is uniform subject to fixing zero and sending $`b`$ to $`s`$. The translated map is then uniform subject to fixing zero and sending $`-b`$ to $`-s`$. These assertions follow by counting on finite ball partitions, since translation gives a bijection of the constrained sets, then by passage to the limit. Mixing in $`b`$ gives the original law, by the same uniform preimage rule for $`-s`$. At zero the assertion is immediate.
