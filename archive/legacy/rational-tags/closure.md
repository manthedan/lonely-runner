# Choosing pairs again

[Main results and proof index](README.md)

Take the original edges from [the denominator bound](budget.md#3-one-value-at-a-row) and trim rows with too few edges, keeping $`\asymp_*K`$ rows with $`\asymp_*\ell`$ edges each. Every retained edge has

```math
f=p f_x-I,\qquad p\nmid\operatorname{den}(f_x)
```

by (11). In particular its value $`f`$ is still among the values at $`b`$ counted by (7).

## 1. A new family

Use [Active Lifts, Normalization §2](../active-lifts/normalize.md#2-pairs-and-classes) on these edges. The row and bin degree bounds and the spacing still hold. Each class of edges satisfying $`f\equiv-I\bmod p`$ at a fixed bin has subpower size at a given label and two different classes at that bin meet on subpower many edges, as in (7), also for all rational values of height at most $`P^{1000}`$. The cited pair selection with $`100`$ independent labels works since $`2\xi<1-t`$ and $`k+100^2\xi<100t`$ with $`\xi=10^{-5}`$.

Thus there are $`\gtrsim K\ell^2=R P^2`$ ordered pairs of distinct labels $`p,q`$ at rows such that for each fixed $`b,q`$ and rational $`f`$ of height at most $`P^{1000}`$,

```math
\#\{\text{chosen pairs with first bin }b,\text{ second label }q,
\ f\equiv-I\bmod p\}<P^{1-\xi}. \tag{12}
```

Here $`I`$ is the first branch. In particular the family is chosen **after** recovering the common value at a row.

Use a fresh equal partition into $`\lceil Q\rceil`$ product bins $`z`$. Put the chosen pair at the bin of $`pq x`$. With original bins $`b,b'`$ for the two edges, form

```math
a=(q,b),\qquad a'=(p,b').
```

At fixed $`z`$ take $`A_z`$ to count all possibilities for $`a=(r,b)`$ with $`\|r b-z\|\lesssim1/Q`$, using enough uniform slack for either position of a pair.

By [the coarse-bin estimate](../four-elevenths/bad.md#3-coarse-bins), since $`R P/Y\asymp_*P^{1/3-2t}`$ saves a power, we have

```math
\sum_z A_z\lesssim RP,\qquad
\sum_z A_z^2\lesssim RP^2. \tag{13}
```

The first bound just counts all bin and label choices. For fixed $`a,a'`$ the pair has subpower multiplicity. Indeed the difference of any two possible rows is sent by both $`p`$ and $`q`$ within $`\lesssim1/Y`$ of integers. These are exactly proportional since $`P/Y`$ saves a power. Coprimality and the row spacing give the bound.

## 2. Counting classes of product bins

Use $`L_a`$ again for the nearest integer to $`q b-z`$, now with the new product bins. With primes, bins, branches and values as above, every chosen pair satisfies

```math
q f-L_a=p f'-L_{a'}=g,\qquad
g\equiv-L_a\bmod q,\qquad g\equiv-L_{a'}\bmod p. \tag{14}
```

Indeed $`qI+L_a=pI'+L_{a'}`$ since both approximate $`pq x-z`$ within $`\lesssim1/Q`$. Use the same $`f_x`$ at both original edges for the equality in (14), and its denominator being a unit at both labels for the congruences.

At each $`z`$ group vertices $`a`$ by rational values $`g`$ witnessed in (14), using both positions. Each vertex is in $`\lesssim P^{1+t-\rho}`$ classes, since $`a`$ specifies $`b`$ and each $`f`$ at $`b`$ gives just one possible $`g`$, by (7). Two different classes have subpower intersection. Indeed each common prime $`r`$ divides a nonzero cross determinant of polynomial size. At a fixed such prime, $`g`$ specifies $`L_a\bmod r`$ by (14), so only subpower many bins $`b`$ are possible by $`\|r b-z\|\lesssim1/Q`$ with that branch residue and the original bin spacing.

Fix $`0<\delta<\rho-t-1/2`$. At $`z`$ call a class small if it has at most $`P^\delta\sqrt{A_z}`$ vertices. By pair multiplicity and (13), the total number of pairs in small classes is

```math
\lesssim P^{1+t-\rho+\delta}\sum_z A_z^{3/2}
  \lesssim R P^{5/2+t-\rho+\delta},
```

a power saving against $`RP^2`$. All larger classes at $`z`$ have together $`\lesssim A_z`$ memberships. Indeed if their number is $`m`$ and their membership sum is $`S`$, Cauchy–Schwarz gives $`S^2\lesssim A_z(S+m^2)`$ by the intersection bound, and $`S\ge m P^\delta\sqrt{A_z}`$ allows absorption.

For each first membership $`(z,g,a)`$ the value $`f=(g+L_a)/q`$ of height at most $`P^{20}`$ and the parameters $`b,q`$ are fixed. Thus (12) permits at most $`P^{1-\xi}`$ pairs there. Summing over the larger classes gives $`\lesssim P^{1-\xi}\sum_z A_z\lesssim RP^{2-\xi}`$ pairs, another power saving. This contradicts the size of the chosen family and proves Theorem 1.
