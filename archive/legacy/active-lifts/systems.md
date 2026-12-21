# A common lift at two primes

[Normalization](normalize.md) · [Path counts](candidates.md)

## 1. The vertices

Use either (5) for the [high-degree case](dense.md) or (6) for the [limiting case](mixed.md). Thus

```math
X=P^{k+2-\beta+o(1)},\qquad
T=PX=P^{k+3-\beta+o(1)}.
```

The exponents here and below are limiting exponents to base $`P`$. The parameter $`T`$ now denotes the resolution of the finer rows.

Call an ordered pair of distinct primes $`r_1,r_2\asymp_*P`$ a system, and put $`\Sigma=r_1r_2`$. Take two original rows $`x_1,x_2`$ with $`r_i x_i\bmod1`$ in a common bin $`y`$ at width $`\asymp_*1/Y`$, and a prime $`q\asymp_*P`$ different from $`r_1,r_2`$ with $`q x_i\bmod1`$ in original bins $`b_i`$. For selected edges, these are pairs of $`\Omega`$ with the ordering specified in [Normalization §4](normalize.md#4-order-of-limits). For unrestricted edges, $`q`$ is still a label at both rows and each $`b_i`$ still an original bin, but $`r_i`$ need not have been selected at its row and $`y`$ need not be an original target bin. We always take $`y`$ from the same partition. Write

```math
r_i x_i-y=K_i+O(P^{o(1)}/Y),\qquad
q x_i-b_i=I_i+O(P^{o(1)}/Y)
```

for integers $`K_i,I_i`$.

Take $`M\in[0,\Sigma)`$ integral with $`M\equiv K_i\bmod r_i`$ by the Chinese remainder theorem. The left vertex $`u=(y+M)/\Sigma`$ represents this pair of rows. In particular,

```math
r_{3-i}u-x_i=L_i+O(P^{o(1)}/X),
  \qquad L_i=(M-K_i)/r_i.
```

Any fixed subpower multiple of an interval of width $`1/T`$ has only subpower many such left vertices in one system, even indexed by the pair of rows. Indeed it fixes $`x_i`$ within $`\lesssim1/X`$ up to subpower choices on the circle. We use this local count whenever applying spacing. We could also split such vertices into subpower many separated sets.

A right vertex is an ordered pair $`(b_1,b_2)`$ of original bins, optionally indexed also by a coarse bin $`z`$ of width comparable to $`P/Y`$ with $`\|r_i b_i-z\|\lesssim P/Y`$. There are subpower choices of this index given the original bins. Each edge that we use between these vertices has label $`q`$ as above. In particular each right vertex used has a representative $`v\in[0,1)`$ with

```math
r_{3-i}v-b_i=L_i'+O(P^{o(1)}/Y).
```

Indeed take $`v=q u\bmod1`$ from any one incident edge. Keep this same $`v`$ for all edges, selected or unrestricted, with $`L_i'`$ the nearest integers. Any interval of width $`\lesssim1/X`$ contains only subpower many right vertices per system since it determines the original bins up to subpowers.

At every edge we have an integer $`I`$ with

```math
q u-v=I+O(P^{o(1)}/X),\qquad
r_{3-i}I=I_i+q L_i-L_i'. \tag{7}
```

In fact the right sides of the two integer identities approximate $`r_{3-i}(q u-v)`$ within $`\lesssim1/Y`$. Cross multiplication shows exact proportionality since $`P/Y`$ saves a power. The two multipliers are coprime, giving the common integer $`I`$ and the error bound.

Edges are used with subpower multiplicity at fixed rows, system and label. At fixed left vertex and label there are subpower choices of edge. At fixed right vertex and label there are $`\lesssim\lambda`$ choices, since $`x_1`$ has at most this many choices at $`b_1,q`$, then $`y`$ is fixed, and $`x_2`$ is specified up to subpowers by two coprime multipliers $`r_2,q`$ at $`y,b_2`$ as in [Prime Paths Bins §1](../prime-paths/bins.md#1-a-centered-projection-estimate). At given right vertex, label and branch $`I`$ there are only subpower choices by (7) and the local count at resolution $`T`$.

## 2. Returning assignments to the rows

Suppose a right vertex is assigned a rational $`v^\circ`$ and that

```math
v^\circ\equiv-I\bmod q \tag{8}
```

at some incident edges. Then the original edges at $`q`$ in position $`i`$ share the class (2) at $`b_i`$ of value $`r_{3-i}v^\circ-L_i'`$ by (7). This uses the same original bin and value for all those edges.

In particular at the limiting degree (6), no right vertex can satisfy (8) for $`\gtrsim P`$ different selected labels with the same $`v^\circ`$ of height at most $`P^{900}`$. These give original pairs with first bin $`b_1`$, second label $`r_1`$ and the above common value of height below $`P^{1000}`$. This contradicts (3).

Suppose also the left vertices are assigned rational values $`u^\circ`$ with

```math
q u^\circ-v^\circ=I \tag{9}
```

along some edges. At such an edge put

```math
x_i^\circ=r_{3-i}u^\circ-L_i,\qquad
b_i^\circ=r_{3-i}v^\circ-L_i'.
```

Then we have

```math
q x_i^\circ-b_i^\circ=I_i,\qquad
r_i x_i^\circ-K_i=\Sigma u^\circ-M. \tag{10}
```

In particular the left values give a simultaneous assignment to the two original rows at the common bin $`y`$. At high degree we will use both equalities to compare assignments coming from different systems.

Next we [obtain assignments by four steps](candidates.md).
