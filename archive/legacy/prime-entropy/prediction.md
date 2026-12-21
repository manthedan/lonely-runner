# What an atom predicted from other residues costs

[Results and proof index](README.md) · [Finite entropy selections](selections.md)

Fix any modulus $`n`$ supported on $`T`$, and write $`X_j`$ for the restriction of $`X`$ to the residue $`j\bmod n`$. Consider the factor

```math
\mathcal B_j=\mathcal P\vee\sigma(X_i:i\ne j).
```

It is invariant under translations of $`G`$ since they commute with $`L`$. This factor is also preserved by every positive rational multiplier supported on $`S`$ that is one modulo $`n`$. Such a multiplier acts invertibly on the original law, conjugates the lattice to itself and preserves the residues.

Let $`A_j`$ be the conditional intensity on $`G`$ of $`X_j`$ given $`\mathcal B_j`$, ignoring all marks. We claim that

```math
\text{every point of } X_j \text{ at a }G\text{ atom of } A_j
\text{ belongs to } C \text{ almost surely}. \tag{8}
```

This statement also applies with $`n=1`$ and just $`\mathcal P`$. A conditional intensity means the mean measure under a regular conditional law. The processes considered are standard Borel, and the completed fields can be generated modulo null sets by countably many events. The joint law of the process and these random measures is equivariant by uniqueness of conditional expectation for each fixed symmetry. Its atom sets are measurable, for example by enumerating the atoms above each positive threshold in each bounded window.

For a fixed $`\epsilon>0`$ retain the points of $`X_j`$ at locations with $`A_j`$ mass at least $`\epsilon`$. This gives a stationary selection $`Z`$. For any finite cell division of $`D`$ let $`P,Q`$ respectively record the positions of $`X_j,Z`$ by cell counts. The following bounds are independent of the division.

* Given $`\mathcal B_j`$ the candidate list in $`D`$ has expected size at most $`c/(n\epsilon)`$ after averaging the conditioning, by first intensity. At most one bit is needed at each candidate. Thus

```math
h(Q\mid\mathcal B_j)\le H(Q\mid\mathcal B_j)
  \le c(\log 2)/(n\epsilon).
```

* Given $`P`$, one bit per point also suffices for $`Q`$, by specifying a subset of the count in each cell. By [the lane calculation (7)](selections.md#3-information-between-lanes) and [information identity (3)](entropy.md#2-information-and-replicas),

```math
I(Q;\mathcal B_j)\le I(P;\mathcal B_j)+H(Q\mid P)
  \le c\log n+(c/n)\log 2.
```

Indeed the first bound follows by adding $`P`$ on every word. In the second, adjoining $`\mathcal P`$ to the other lanes is free.

Adding the two estimates bounds $`h(Q)`$ uniformly. The refining position partitions with lattice translates generate $`Z`$, so this selection has finite entropy and is included in $`C`$. Let $`\epsilon`$ decrease to zero to prove (8).
