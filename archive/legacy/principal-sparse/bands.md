# Selecting the band and the parts

[Main results and proof index](README.md)

We use the [notation and hypotheses of Theorems A and B](README.md). All subsequences and finite systems can be refined further while preserving limits already taken.

## 1. The scale in Theorem A

The selection follows the [speed-scale argument](../scale-mass/README.md#6-one-scale-must-carry-a-majority). By [its reduction to large reduced ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), there is $`U\subseteq V`$ satisfying (4) in place of $`H`$, with $`M_V(V\setminus U)=o(1)`$. Thus the selected hits in $`U`$ alone leave measure $`o(1)`$ uncovered. Also $`M_V(U)\ge3/2-o(1)`$ by the speed-scale theorem. Let $`B`$ be a weighted median of $`U`$ with weights $`2\omega_v/N`$. Each strict side of the median has mass at most one. Because $`U\cap[CN]`$ has size $`o_C(N)`$ for every fixed $`C`$, we have $`B/N\to\infty`$.

Starting on any subsequence, take further limits $`a_i`$ of the counts divided by $`N`$ in $`U\cap[B/i,iB]`$ for all fixed integers $`i\ge2`$. Write $`a=\lim_{i\to\infty}a_i`$. Choose $`R=R_N\to\infty`$ through integers sufficiently slowly that the normalized counts in $`[B/R,BR]`$ and in $`[B/R^2,BR^2]`$ both tend to $`a`$. Take

```math
L=U\cap(0,B/R^2),\qquad H=U\cap[B/R,BR],\qquad
J=U\cap(BR^2,\infty).
```

The omitted $`o(N)`$ labels have selected mass $`o(1)`$, and (2) holds. Pass to further limits of the masses and the missed measures after each part.

The selected slow hits miss a set of limiting measure at least $`G(1)=1/2-\log(3/2)>0`$, by [Speed scale (11)](../scale-mass/README.md#6-one-scale-must-carry-a-majority) and $`M_V(L)\le1`$. At either next step, if the preceding parts miss a set of limiting measure $`p>0`$ and the next part leaves only $`o(1)`$ of it uncovered, the next mass in the limit is at least $`1+p/2`$ by [Speed scale, Theorem 3](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion). The boundary hypothesis there holds because the previous hits at speeds at most $`w`$ have at most $`2Nw`$ boundary points, and the next speeds are at least $`Rw`$. Since $`M_V(J)\le1`$, the missed measure after $`L,H`$ must already tend to zero. Consequently the limiting mass of $`H`$ is at least $`1+G(1)/2`$.

Apply Theorem B to these lists after taking limits of their sizes divided by $`N`$. The limiting label fraction $`h`$ of $`H`$ is greater than $`1/2`$. By (6) its sparse remainder has limiting winning mass $`m_H>0`$. Choose a fixed $`C`$ so large that outside $`[B/C,CB]`$ the upper limiting winning mass in $`H`$ is smaller than both $`m_H/4`$ and $`G(1)/4`$, using (2). Inside that band discard from $`R_H`$ the labels with $`\omega_v<m_H/8`$. Their mass is at most $`m_H/4`$. For large $`N`$ there remain at least $`m_H N/8`$ labels. They satisfy (3) by monotonicity of additive energy. This gives Theorem A.

## 2. Partition for Theorem B

A partition into a tight part and a sparse part is available by [the progression extraction](../progressions/README.md#1-separating-the-speeds). For each integer $`j`$ maximize the number of captured labels over unions of at most $`j`$ progressions of rank at most $`j`$ and volume at most $`jN`$ each. Take limits of the normalized maxima at every fixed $`j`$, and let $`\sigma`$ be their increasing limit. Use all the maximizing unions in order, assigning labels to the first progression containing them. Every fixed prefix has fixed complexity and the prefixes include the maximizers. Removing prefixes tending to infinity sufficiently slowly therefore removes density $`\sigma`$ in a tight family. The remainder is sparse. Otherwise an additional fixed-complexity progression could be adjoined to a sufficiently large fixed prefix and exceed $`\sigma`$ in limiting density on a subsequence.

Apply the extraction to $`L`$ and $`H`$ separately, or take any of the partitions in the statement. For each tight part choose approximations in progressions with tolerances tending to zero, assigning each label to its first progression. For $`H`$ additionally split the selected parts by

```math
2^i\le v/B<2^{i+1}\qquad (i\in\mathbb Z).
```

By (2) only finitely many of these slices are needed at each tolerance. Take subsequences with all fixed part densities convergent. All but an arbitrarily small label fraction of the tight parts is then accounted for by finitely many fixed parts of positive limiting density. Zero-density parts have no effect on this conclusion.

## 3. Lattice presentations and sizes of coefficients

For each positive-density part use [the presentations of Bases §1](../progressions/bases.md#1-presentations). We write $`A`$ instead of $`B`$ for the horizontal basis matrix to distinguish it from the speed scale. A part has a fixed dimension $`d\ge1`$, a horizontal lattice $`A\mathbb Z^d`$ of covolume $`1/N`$ with a basis tending to zero, a row $`a`$ and an offset column $`b\in\mathbb Z^r`$. The row $`a A`$ is integral and labels have the form

```math
v=a A j+b^T k,\qquad j\in\mathbb Z^d,\quad k\in\mathbb Z^r,\quad
|A j|+|k|=O(1).
```

There is no nonzero bounded relation, meaning that the minimum of $`|A j|+|k|`$ over nonzero integer solutions of $`a A j+b^T k=0`$ tends to infinity. One can also use a fixed bounded denominator on both $`j,k`$ after clearing denominators. We use the dimension $`D=d+1`$ for the lattice including the final, vertical integer.

We may require

```math
|a|+|b|=O(B). \tag{7}
```

To see this first split off sides of fixed length and treat each fixed choice as a separate part. The remaining side lengths tend to infinity after extraction. In an original progression let $`a_i`$ be a step and $`L_i`$ such a length. Holding the other coordinates fixed, the number of choices giving speeds of size $`O(B)`$ is $`O(1+B/|a_i|)`$ when $`a_i\ne0`$. The volume is $`O(N)`$ and the part has positive density, so $`|a_i|L_i=O(B)`$. The translate is then $`O(B)`$ by using any one of the selected labels. The same argument gives $`o(B)`$ for the parts of $`L`$. The scaling in the cited presentation uses bounded rescalings of reciprocal side lengths. Its reductions of bounded relations use orthogonal projection, bounded changes of lattice index, fixed integral changes of offset basis and rescalings bounded above and below. These preserve (7).

Group the parts into comparability classes and use common presentations as in [Bases §1](../progressions/bases.md#1-presentations) and [Horizontal §1](../progressions/horizontal.md#1-classes-and-rational-layers). Thus the bases of distinct classes are noncomparable on every further subsequence. Every class may begin with any fixed finite prefix in integral coordinates. All other parts use the same horizontal system and additional offsets as needed, in coordinates with bounds and denominators fixed separately for each part. In a fixed prefix, the transports on horizontal spaces are bounded with bounded inverses. Later offsets added to the same presentation are chosen from the individual systems whenever they are not already in the rational span with bounded data. Thus (7) holds for every fixed finite system. In dimension one, zero-layer labels can be dropped at zero limiting density by (1), as noted in Bases §1.

We use the following public results with these presentations.

* [Bases §2](../progressions/bases.md#2-joint-haar-law) gives independent Haar lattice observations, with offsets and all fixed levels, across the different classes.
* [Incidence §1](../progressions/incidence.md#1-conditional-counts) gives uniform integrability of the raw counts of each fixed part. It identifies the expected count given the observations by its position and congruence densities in the horizontal indices. The conclusion remains true with additional observations by [Incidence §6](../progressions/incidence.md#6-other-independent-observation-factors).
* [External](../progressions/external.md) gives the conditional first moment of each sparse remainder, with the original winning masks. For this assertion condition only on linear data in dimension one, retaining all lattice data in higher dimensions.
* The [horizontal test](../progressions/horizontal.md) gives small conditional costs for the structured labels. We specify its use in [the final argument](pressure.md).

The additional conditional statement proved next is needed for the structured part of $`H`$.
