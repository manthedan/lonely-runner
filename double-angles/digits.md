# Exact values from common residues along paths

[Planar estimate](planes.md#3-finding-the-residues) · [Application](paths.md#4-the-remaining-case)

## 1. Two paths with the same ends

Use the graph of [Planes §3](planes.md#3-finding-the-residues) with $`Z=P L`$. The left degree is $`\lesssim J`$, right degree $`\lesssim Z`$ and right multiplicity at fixed label $`\lesssim L`$. We have $`\gtrsim K'D J`$ incidences as in (25), where $`D`$ grows by a fixed power. We say an edge agrees at $`d`$ if (25) holds.

Take $`k=10`$. For $`\gtrsim D`$ moduli $`d`$ there are $`\gtrsim K' J`$ agreeing edges. By [the pruning in Lift §5](lift.md#5-degrees-of-the-lifted-graph), for each of these moduli we can form

```math
\gtrsim K'(J Z)^k
```

paths with all edges agreeing at that modulus. Use paths from a left vertex to a left vertex with $`2k`$ edges and all rough parts pairwise coprime. The lower bound follows by alternating the two directions and starting at $`\gtrsim K'`$ left vertices.

Without any modulus condition the number of these paths is $`\lesssim K'(J Z)^k`$. Thus $`\gtrsim K'(J Z)^k`$ paths agree at $`\gtrsim D`$ moduli individually, meaning that all edges of each path agree at those moduli. Group these paths by the ordered pair of ends. Discard groups of size less than $`H L^k`$. The cost relative to the count above is

```math
\lesssim K' H/(J P)^k,
```

which saves a power since $`K'\lesssim H^3`$, $`P\gtrsim H^{.9}`$ and $`J\gtrsim P H^{-2t}`$.

For a path with ends $`u,u'`$ write $`A`$ for the product of the labels on odd steps, $`B`$ for the product on even steps. Every modulus of agreement satisfies

```math
B c_{u'}(d)\equiv A c_u(d)+C\bmod d
```

with $`C`$ an integer of polynomial size determined by the path. Indeed for two steps with labels $`p,r`$ and branches $`I,J_r`$ in the original orientation the constant term is $`J_r-I`$, and one can concatenate such relations by multiplication.

Within a group each ratio $`A/B`$ is used by at most $`\lesssim L^k`$ paths. In fact $`(A,B)\lesssim1`$ by the rough coprimality. Factoring the two products leaves subpower choices for all labels. At the starting vertex these labels specify every odd step given its predecessors, and leave at most $`\lesssim L`$ choices for every even step.

If a group has size $`G_*`$, Cauchy–Schwarz over the moduli gives at least $`\gtrsim D G_*^2`$ ordered pairs of paths plus choice of a common modulus of agreement. Pairs with equal ratio contribute at most $`\lesssim D G_* L^k`$, negligible by the cutoff. Thus $`\gtrsim G_*`$ paths in the group each have a partner of **different** ratio with $`\gtrsim D`$ common moduli. Here all subpower losses and cutoffs can be taken uniform in the group, by using the uniform count of moduli per path.

## 2. Assigning values

Eliminate the terminal digit from the two relations for such a pair of paths. This gives

```math
B_* c_u(d)\equiv A_*\bmod d
```

on $`\gtrsim D`$ moduli, for two polynomially bounded integers $`A_*,B_*`$ with $`B_*\ne0`$ by the different ratios. At the first right vertex $`v`$ on the first path we also have

```math
B_* c_v(d)\equiv p A_*-B_* I\bmod d
```

with the first label and branch $`p,I`$.

Make a list at each vertex of all rational values $`a/b_*`$ given by these relations, using $`A_*/B_*`$ at the left and $`p A_*/B_*-I`$ at the right. The fractions need not be reduced. Each listed value has a witnessing pair of polynomially bounded integers with

```math
b_* c(d)\equiv a\bmod d
```

at $`\gtrsim D`$ moduli for that vertex's digit $`c(d)`$. Fix one such representation per distinct value. Two distinct values share subpower many witnessing moduli, since every common modulus divides their nonzero cross determinant. Thus each list has subpower length. Indeed if it has length $`m`$, Cauchy–Schwarz on its modulus memberships gives

```math
(m D)^2\lesssim D(m D+m^2).
```

The $`m^2`$ term on the right can be absorbed since $`D`$ grows by a power.

The first edges of the paths in §1 with the specified partners give $`\gtrsim K' J`$ edges, by the degree upper bounds for the remaining $`2k-1`$ steps. On each of these edges some two list values satisfy $`p u^\circ-v^\circ=I`$ exactly. Choose one value independently and uniformly from each nonempty list. In expectation $`\gtrsim K'J`$ edges retain this equality. This gives [the assignment (21)](paths.md#4-the-remaining-case), completing Lemma 5.
