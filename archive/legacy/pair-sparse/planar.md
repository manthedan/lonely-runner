# Planar lists with unrestricted generators

[Main results and proof index](README.md)

## 1. Statement

In [the main theorem](README.md#1-statement) replace the assumptions on speed size and pair heights by [the planar hypotheses](../planar-moments/mixed.md#1-hypotheses). For clarity, take a primitive integral form $`n=(A,B)`$, a centered box of half-lengths $`1\le I\le J`$ and

```math
IJ=NL,\qquad L=N^{o(1)},\qquad
H=\max(|A|I,|B|J)/N\ge N^\epsilon
```

for a fixed $`\epsilon>0`$. Both $`L`$ and its reciprocal are subpower. A bounded row is an integral row in a fixed multiple of this box. Use bounded rows for $`W`$ and its containing election $`C_0`$, requiring nonzero first coordinate for the rows of $`W`$ and $`E_+(W)=o(N^3)`$.

Require that the presentations lift to this box. On each fixed finite system, after multiplication by a common fixed positive integer, their values are given by $`n`$ on integral rows linear in the indices, bounded in each fixed bounded window. See [window lifting](../planar-moments/embedding.md). Keep the same presentation hypotheses on noncomparability, shrinking bases and absence of bounded relations, and the same scalar independence for the polynomial observations.

**Planar theorem.** The conditional identity (1) holds under these hypotheses, including arbitrary joint horizontal marks at the stated column pairs. The [mixed third moment](products.md#1-a-conditional-mixed-third-moment) holds as well. Neither structural selection needs a nonzero first coordinate.

## 2. Conditional moments before imposing the joint mark

We may use integral rows throughout after fixed simultaneous scaling of the speeds and observations. On the time covering the original laws are unchanged, as in [the planar formulation](../planar-moments/mixed.md#1-hypotheses). For each fixed enlargement there is a unique row per label for large $`N`$, since the minimum scaled kernel length is $`H/L`$.

The [planar conditional argument](../planar-moments/mixed.md#3-unmarked-conditional-second-moments) gives the ordinary conditional identities. Its inputs include the cubic tail estimate, the additional-window estimate and

```math
\#\{(v,w)\in W^2:H(v,w)<N^{1+\epsilon/2}\}=o(N^2).
```

These suffice also in [the coefficient argument](../marked-pairs/pairs.md). Its unmarked base case is the ordinary identity just cited. The offset basis changes and the projected systems still give bounded rows on fixed windows. The centered block estimate uses the same tail and ordinary pair estimates. For nonzero coefficient frequencies the extra contribution requires the same additional-window bound, which uses two shifted sparse labels and one arbitrary lattice label. The shifts and coefficient calculations impose no upper speed bound.

It remains to justify [the prescribed numerator residues](residues.md) in this setting. Only the divisor expansion for the unweighted pair means in its §1 needs a change. When $`H\le N^{10}`$ the polynomial bound holds, and the threshold $`N^{1+\epsilon/2}`$ absorbs the subpower divisor losses.

## 3. Very large generators

Suppose $`H>N^{10}`$. For independent bounded rows $`b,c`$ representing labels $`v,w`$ the nonzero row

```math
(w b-v c)/\gcd(v,w)
```

belongs to the kernel and has scaled size $`O(H(v,w))`$. Thus $`H(v,w)\gg H/L`$. The probability of a shared center with both labels active in a fixed centered bounding window is $`O(1/(NH(v,w)))`$. Summing over all independent pairs in the containing election costs

```math
O(N L/H)=O(N^{-9+o(1)}).
```

A slower competitor at the center of a tested hit also lies in the bounding window. Thus, for the pair means alone, one may ignore all competitors off the ray, even using the crude $`O(N^2)`$ bound for the raw count of pairs.

Write $`b=t_b b_0`$ with $`t_b`$ the positive content of $`b`$. All positive labels on this line come from positive multiples of $`b_0`$. The resulting winner mask depends only on the gcd of the numerator with $`t_b`$, and $`t_b\mid v`$. Since $`t_b\ll J\le N^{1+o(1)}`$, the divisor expansion with the residue restriction costs at most $`a\tau(t_b)^2=N^{o(1)}`$ for fixed modulus $`a`$. This proves the requisite pair means at every fixed scaling, also on the sublists of the projection argument. The original elections can be kept throughout the remaining prime steps.

Finally, each fixed finite batch of dilates still has bounded rows, with nonzero first coordinate in the sparse list, and still has additive energy $`o(N^3)`$. All the conditional inputs above therefore hold in each batch. The [shifts](shifts.md), [dilate estimates](dilations.md) and [comparison](comparison.md) now apply unchanged. This proves the planar theorem.
