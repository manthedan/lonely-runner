# Compatible choices over free slope coordinates

[Main results and proof index](README.md)

Use [the preliminary determinant](prior.md). Keep its lists on every $`k`$-subset, in particular the irreducible active equations on every $`k-1`$ slots in the absence of success on $`k`$ slots. This chapter treats a block in which all $`k`$-subsets use the **good** case of [the normal-space argument](normals.md#2-good-columns-and-short-vectors). Recall $`d=k-2`$.

## 1. Threshold

Use width $`D=160`$ for the good columns. For the central monomial set $`\mathcal E`$ and $`s\in\{0,1\}^{k-1}`$ put

```math
c_s(e)=\min_{1\le i<j\le k}\big(|e_i-Ds_i|+|e_j-Ds_{j-1}|\big),\qquad
M=\max_s\sum_{e\in\mathcal E} c_s(e).
```

The [integer recurrence](#5-the-finite-count) gives the following exact values.

| $`k`$ | $`n`$ | $`w`$ | $`M`$ | A maximizing word |
|---|---|---|---|---|
| 7 | $`8900296670665`$ | $`3586606202358372`$ | $`576095161483666`$ | $`000111`$ |
| 8 | $`1344173387700257`$ | $`635219431692567568`$ | $`76470199109661295`$ | $`0000111`$ |

Thus $`w>M`$ and the constants in [the preliminary determinant](prior.md) are

```math
c_k=\frac{kDn-(5/2)M}{w-M}.
```

If $`x_*>c_k\alpha`$, choose $`0<\delta<\alpha/2`$ sufficiently close to $`\alpha/2`$ that

```math
x_*w>kDn\alpha+(x_*-2\alpha-\delta)M.
```

Since $`x_*-2\alpha-\delta>0`$, [the good-column inequality](normals.md#2-good-columns-and-short-vectors) implies

```math
J=\sum_{j=1}^m \dim V_j>M.\tag{1}
```

## 2. A finite family of algebraic branches

First fix just $`k`$ positions, specifying $`d`$ of them as free and writing $`Y=(Y_1,\ldots,Y_d)`$ for their slopes. Denote the other two slopes by $`u,v`$. Suppose that each $`k-1`$ projection has an active irreducible equation as above. In particular there are two equations

```math
F(Y,u)=0,\qquad G(Y,v)=0
```

of positive degree in the last argument, irreducible over $`\mathbb Q`$. Over the rational function field $`\mathbb Q(Y)`$ they remain irreducible by primitivity and are separable. Choose a bounded positive integer $`c`$ so that the sums $`u+cv`$ separate **all** the pairs of roots in an algebraic closure of this field. At most one integer is forbidden per pair of different pairs, so the needed bound depends only on degrees.

The resultant in $`u`$ of $`F(Y,u)`$ and $`c^{\deg_v G}G(Y,(Z-u)/c)`$ is a nonzero homogeneous polynomial $`H(Y,Z)`$ of bounded degree and polynomial height. At a generic $`Y`$ its roots in $`Z`$ are exactly the separating sums. Take primitive integral irreducible factors of $`H`$ over $`\mathbb Q`$ as in [the derivative argument](../jet-height/second.md#5-passing-to-the-cover). For the actual slopes one factor $`H_0(Y,u+cv)`$ vanishes, by the common root. A vanishing factor in $`Y`$ alone gives success on the free positions after active reduction. Otherwise assign any vanishing factor of positive $`Z`$-degree. Call the conditions

```math
F(Y,u)=G(Y,v)=H_0(Y,u+cv)=0
```

a branch. The list of branches for these positions is bounded and determined by the local data, including the projective class on these positions.

At **any complex values of $`Y`$ algebraically independent over $`\mathbb Q`$**, the pairs in a branch form one orbit under conjugacy over $`\mathbb Q(Y)`$. Indeed evaluation on such a tuple identifies its field with the rational function field. Irreducibility of $`H_0`$ in $`Z`$ then gives conjugacy of all its roots, and each root specifies a unique pair by separation. Conjugacy can also be used while adjoining other algebraic coordinates. The field isomorphism between two roots of the same irreducible polynomial extends to each further algebraic element by selecting a complex root of the transported minimal polynomial.

## 3. Constraints on triples and signs

Take $`d`$ free positions and any three more, using $`k+1`$ labels altogether. Choose a branch as above for each pair of the three, always with these same free coordinates. Impose their conditions together with all the good-column derivative equations on the three $`k`$-subsets formed by adjoining these pairs. These equations are homogeneous. By [elementary specialization](../tangent-rank/local.md#3-a-specialization-fact), either a nonzero homogeneous equation on the $`d`$ free positions holds on all their solutions, or **every** algebraically independent complex tuple on the free positions lifts to a simultaneous solution. In the first case add the resulting active reductions to the local list of successes on $`k+1`$ rows. Include all bounded choices of free positions and branches. The conditions need no other positions of the larger block.

Now suppose there is no success on $`k`$ or $`k+1`$ positions throughout a sufficiently large good block. Fix free positions and call all others extra positions. For each pair of extra positions assign one branch satisfied at the actual column using Section 2. For any fixed algebraically independent complex values of $`Y`$, every triple of extras has a simultaneous solution with these assigned pair branches. In fact **every pair of values in the prescribed branch extends to each chosen third position**, satisfying all three good-column systems. Start with one solution and use conjugacy in Section 2 to move that pair to the desired pair. The remaining value is algebraic over $`\mathbb Q(Y)`$ by its own branch condition and can be transported as well. This argument does not assume that different pairs used the same polynomial for a shared position.

Give each possible value at an extra position one of two signs by any fixed rule for that position. For each pair allow the sign pairs realized in its prescribed branch. The preceding extension property implies that every allowed sign pair extends to allowed signs on any given third position. Thus one can choose signs simultaneously for **all** extra positions, so every pair of chosen signs is allowed. Start with any allowed pair and proceed inductively. For a new position the earlier choices each specify a subset of the two signs compatible with that choice. These subsets intersect pairwise by extension on triples, so their total intersection is nonempty. No common numerical values across all pairs are asserted or needed.

## 4. The bound on orders

Color each $`k`$-subset of the good block by the leading exponent sets $`E_j`$ of the chosen bases of $`V_j`$, using the order specified in [the determinant construction](normals.md#2-good-columns-and-short-vectors). Thin by finite Ramsey to make all these colors equal on a subblock of $`d+3(d+1)`$ positions. Take $`d`$ free positions with three extras in each gap, including the two outer gaps. Let $`a_p=B_0^p`$ at the ordered positions of this subblock, where $`B_0>D`$ is a fixed integer. At each real $`\epsilon>0`$ tending to zero choose algebraically independent complex values for the free positions with

```math
Y_p=\epsilon^{a_p}(1+o(1)).
```

This can be done in arbitrarily small neighborhoods by avoiding countably many values at each successive coordinate. At an extra position $`p`$ give a value $`U`$ sign zero for $`|U|\le\epsilon^{a_p}`$ and one otherwise. Use the simultaneous sign choices above. For every pair of extras take a realizing pair of values. It satisfies the good-column derivative equations on that $`k`$-subset by the extension property. Pass to a subsequence with all chosen signs constant. In each gap at least two positions have a common sign, giving the word $`s`$ of gap signs.

For any $`1\le i<j\le k`$ insert extras of the chosen signs into the free positions in slots $`i,j`$. They come from gaps $`i,j-1`$, respectively. If these are the same gap, take two positions of that sign. For each $`e\in E_q`$ take a basis polynomial of $`V_q`$ with leading exponent $`e`$ on these $`k`$ positions. Use the associated pair of realizing values. This polynomial vanishes to order at least $`q`$ on the resulting tuple.

Divide each coordinate by $`\epsilon^{a_p}`$ and factor out the leading power of $`\epsilon`$ from the transformed polynomial. The resulting polynomials converge coefficientwise to a nonzero multiple of the leading monomial by the base-$`B_0`$ ordering. In each extra slot with sign one invert the normalized variable and clear denominators by its new variable to power $`D`$. This preserves order at the current points and leaves all values bounded. Taking a convergent subsequence, the limiting monomial vanishes to order at least $`q`$ at the limiting point. All normalized free values tend to one. Thus

```math
q\le |e_i-Ds_i|+|e_j-Ds_{j-1}|.
```

The common leading sets and the freedom in $`i,j`$ give $`q\le c_s(e)`$ for all $`e\in E_q`$. Therefore

```math
J=\sum_{q=1}^m |E_q|\le\sum_{e\in\mathcal E}c_s(e)\le M,
```

contradicting (1).

Together with [the removed-column argument](prior.md#2-an-incidence-with-removed-columns-throughout), this proves the following local conclusion. Apart from the initial exceptional tuples excluded there, in every sufficiently long incidence there is a success on some $`k`$ or $`k+1`$ positions with support at most $`k-2`$. Indeed otherwise color $`k`$-subsets by good or removed and take a sufficiently long monochromatic block. All exceptions involve only the product labels at one column and can be excluded before any auxiliary prime choices. One can retain homogeneous support patterns on fixed smaller blocks as in [the sliding construction](../tangent-rank/sliding.md#3-preparing-the-incidences-and-local-lists).

## 5. The finite count

Write $`d_i(b)=|e_i-Db|`$ for $`b\in\{0,1\}`$. To compute $`\sum_e c_s(e)`$, sum over $`t=1,\ldots,2D`$ the number of central exponent vectors with

```math
d_i(s_i)+d_j(s_{j-1})\ge t\qquad (i<j).
```

The state after processing positions through $`i<k`$ records $`\min_{h\le i} d_h(s_h)`$ and a polynomial counting by the sum of processed exponents. To append $`e_{i+1}`$, require $`d_{i+1}(s_i)`$ plus the old minimum to be at least $`t`$, then update the minimum using $`d_{i+1}(s_{i+1})`$. At the last coordinate any dummy value of $`s_k`$ works since the minimum is then discarded. Reversal and bit complementation of $`s`$ preserve the total, by reversing and complementing $`e`$ respectively.

The [integer implementation](check_clipping.py) reproduces the values in Section 1. Its polynomials are stored as integers in a power-of-two base exceeding the number of possible exponent vectors, so the coefficient counts add without carries. Exponents above the target $`kD/2`$ can be dropped at every stage.
