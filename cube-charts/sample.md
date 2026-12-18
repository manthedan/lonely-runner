# A modular sample of full algebraic rank with small cube ratios

[Main results and proof index](README.md)

Use the dense setting of [the rational chart theorem](chart.md) with primitive coefficient triples and [the pair factor construction](pair.md). We use the smooth projective models $`X,Y,Z`$ and write $`x,y,z`$ also for the corresponding rational speed functions. Include the speeds among the original row variables before taking the minimal closures. Work over the polynomial-height field $`E`$ of the pair factor argument.

There are rational functions $`G_1,G_2,G_3`$ on $`X\times Y\times Z`$ representing the projective chart and obeying

```math
xG_1+yG_2+zG_3=0.
```

Indeed this identity holds on a full-exponent family and thus holds identically by [nonconcentration](pair.md#1-choosing-the-geometric-setting). We choose the functions precisely in Section 1. Put

```math
F((X_*,a),(Y_*,b),(Z_*,c))
  = a G_1(X_*,Y_*,Z_*)+b G_2(X_*,Y_*,Z_*)+c G_3(X_*,Y_*,Z_*).
```

**Conclusion.** In each augmented mode, for instance $`X\times\mathbb A^1`$, there is an infinite sequence of $`E`$-points with positive integral last coordinate of subpower height. Each sequence remains Zariski dense after removing any finite number of terms. The speed labels are drawn from the original lists and may be required distinct within each sequence. On the entire product the pair gcds of speeds across modes are $`N^{o(1)}`$, so the triple gcd is subpower too. On the entire product of the sequences $`F`$ is defined and nonzero. Every alternating $`2\times2\times2`$ cube ratio of these values has subpower rational height. One may require any prescribed countable list of additional nonvanishing conditions on finite tuples given by nonzero rational functions on the appropriate products, using distinct indices for independent variables in a mode.

The argument does not require the original edge set to meet a simultaneous residue sample. Instead it extends a larger integral tensor, retaining the contribution of each of the three pair heights.

## 1. Extending the integral tensor

Use the polynomial array $`W`$ from [pair §2](pair.md#2-removing-divisorial-content), of the form

```math
W_{i,\alpha,\beta,\gamma}=s_i T_{XY,\alpha} T_{YZ,\beta} T_{ZX,\gamma}
```

in its bundle notation. Take one fixed choice of the three generator indices giving a nonzero product and use the corresponding three polynomials for $`G_i`$ in the fixed affine charts. This gives rational functions over $`E`$ and a representative of the indicated kind. Passing between affine and integral homogeneous evaluations contributes only single-mode factors.

Use the projection and factorization of [pair §§3–4](pair.md#3-a-projection-of-the-common-zero-locus) on the entire array, first projecting $`X`$, then $`Y`$ on the retained edges. For the same positive content $`g`$ of $`W`$ we have, on a family of $`N^{3-o(1)}`$ edges,

```math
g(x,y,z)= f_x h_{yz}=\tilde f_y\tilde h_{xz}.
```

This gives a three-vertex factorization $`g(x,y,z)= f_x\tilde f_y k_z`$ on a further such family. Indeed, for a fixed $`z`$ with $`N^{2-o(1)}`$ pairs, equality of $`h_{yz}/\tilde f_y`$ and $`\tilde h_{xz}/f_x`$ holds on all these pairs. One value retains the pair exponent. To see this, the pairs in blocks each contributing at most $`D`$ edges have total count at most $`N\sqrt{D}`$ by Cauchy applied to the square roots of their sizes, bounded by square roots of the products of the two endpoint counts. Use this on a full-exponent family of such $`z`$, with a uniform pair exponent loss tending to zero.

Apply [uniform pair heights](metric.md) on these lists preserving the full edge exponent. Write $`\eta=\eta_{XY}+\eta_{YZ}+\eta_{ZX}`$. By deleting negligible edges we may impose the limiting pair heights with vanishing errors on the remaining edges. By (2) in the pair factor argument

```math
W/(f_x\tilde f_y k_z)=\pm (A,B,C)\otimes p_{xy}\otimes p_{yz}\otimes p_{zx}
```

there, with primitive integral representatives in each pair. Thus this bounded-rank rational tensor has integral entries at most $`N^{1+\eta+o(1)}`$ on the edges. By [the full tensor extension](extension.md#1-making-the-full-tensors-integral), restricting once more to lists retaining a full exponent of edges, there is a positive integer $`d=N^{o(1)}`$ such that

```math
W'=\frac{d W}{f_x\tilde f_y k_z}
```

is integral and bounded by $`N^{1+\eta+o(1)}`$ throughout the product. That proof works unchanged for a fixed finite number of tensors and a fixed polynomial size bound on the edges, using all slices when choosing common neighbors. Pair height uniformity survives all these restrictions.

Outside fixed proper closed exceptional loci including possible poles, on the whole product we therefore have

```math
W' = (A',B',C')\otimes p_{xy}\otimes p_{yz}\otimes p_{zx},
  \qquad x A'+y B'+z C'=0, \tag{1}
```

where $`A',B',C'`$ are integers. Indeed the factorization into projective pair directions follows at once from the polynomial sections, and any rational multiplier of the product of primitive integral vectors is integral if the resulting vector is integral. On all triples where the three pair heights are within $`\tau`$ of the limiting values this gives

```math
|A'|,|B'|,|C'|\le N^{1+3\tau+o(1)}. \tag{2}
```

The exceptional loci here are fixed over $`E`$, and we may require nonvanishing of polynomial witnesses for the chosen open loci. No edge restriction is needed for (1) or (2).

## 2. The sample size and its exceptional pairs

Also impose the lattice-index regularity of [metric §1](metric.md#1-regularizing-polynomial-evaluations) on the single integer feature given by the speed in each mode. Thus the gcd of any $`N^{1-o(1)}`$ speeds on one list differs from the gcd of that full list by at most a subpower factor. These further selections preserve all earlier regularity and the full edge exponent.

For each fixed $`\tau>0`$, the pairs with $`\gcd(x,y)>N^\tau`$ now have a power-saving count. Indeed otherwise there are $`N^{1-o(1)}`$ values of $`x`$ each having $`N^{1-o(1)}`$ such partners. By the divisor bound each such $`x`$ has one divisor $`d_x>N^\tau`$ dividing $`N^{1-o(1)}`$ of these $`y`$. By the gcd regularity in $`Y`$ we get

```math
\gcd(d_x,\gcd Y_0)\ge N^{\tau-o(1)}
```

on the current lists. Fix this divisor of $`\gcd Y_0`$ for $`N^{1-o(1)}`$ labels $`x`$ by pigeonholing. The regularity in $`X`$ implies that the gcds of the two full lists share a divisor of size $`N^{\tau-o(1)}`$, contrary to the edge hypothesis. Apply this also to the other two pairs.

Fix $`0<\epsilon<1/4`$ and $`\tau>0`$, and take $`R=\lfloor N^\epsilon\rfloor`$ and $`Q=N^{1-\epsilon}`$. Choose a uniform prime $`q\in[Q,2Q]`$ and a uniform $`t\in\mathbb F_q^\times`$. Sample in each mode the labels and integers $`1\le a\le R`$ satisfying $`x\equiv at\bmod q`$, and similarly $`y\equiv bt`$, $`z\equiv ct`$.

For each fixed degree, with probability tending to one these samples have sizes asymptotic to their respective $`|X_0| R/(q-1)`$ on the current lists, and support a full-rank moment matrix with least eigenvalue $`N^{-o(1)}`$ in the following coordinates. Use the homogeneous monomials of the given degree in the integral model representatives in a maximal determinant basis, tensored with $`1,a/R,\ldots,(a/R)^D`$ for a prescribed degree $`D`$ on the last coordinate. This follows from [the character estimate and moment proof](extension.md#2-a-common-residue-sample), using moments through $`2D`$ and the regularity of [metric §1](metric.md#1-regularizing-polynomial-evaluations). The coordinate entries are bounded by one. In particular the sample sizes are $`N^{2\epsilon+o(1)}`$.

For a fixed pair $`x,y`$ and given $`a,b`$ with $`b x-a y\ne0`$, the two congruences hold simultaneously with probability at most $`Q^{-2}N^{o(1)}`$. Indeed $`q`$ must divide that nonzero polynomially bounded integer and then $`t`$ is determined. For $`b x=a y`$ there are at most $`N R^2`$ possible quadruples $`(x,y,a,b)`$ in total, since $`x,a,b`$ determine $`y`$. Each has probability $`O(1/Q)`$. The expected number of bad pairs for either the height tolerance $`\tau`$ or the gcd threshold $`N^\tau`$ is therefore at most

```math
N^{2-\delta+o(1)}R^2/Q^2 + O(N R^2/Q).
```

This has a power saving relative to $`N^{4\epsilon}`$. The other pairs satisfy the same bounds. Consequently the three sample moment conclusions can be imposed simultaneously with a power-saving fraction of bad pairs, by Markov's inequality. This argument uses distinctness of speeds inside each mode.

## 3. Rectangles and cancellation

Use any fixed finite number of slots from each sample, drawn independently with replacement. We can impose finitely many prescribed nonvanishing conditions given by nonzero rational functions over $`E`$ in independent slots, while avoiding all bad pairs. Indeed after clearing denominators and including open-set witnesses, one nonzero multihomogeneous polynomial in the model representatives, polynomial in the last coordinates, suffices by geometric integrality. Take the moment bounds of Section 2 at the necessary degrees. In tensor products of the indicated coordinate systems this polynomial has a nonzero coefficient tensor, since on the full product of the lists the evaluation rows span the dual coordinate spaces of forms on the models in these degrees. The latter property follows from nonconcentration, using linear algebra on a fixed basis of forms over $`E`$. The rescaling of the last variables by $`R`$ is invertible.

Normalize the coefficient tensor to Euclidean norm one. Its second moment on the independent sampled slots is at least $`N^{-o(1)}`$ by the minimum eigenvalue bound in each slot, while its value is bounded by a fixed constant by the coordinate bounds. Thus the nonvanishing event has probability at least $`N^{-o(1)}`$. Avoiding all bad pairs and repeated choices loses only a power-saving probability. In particular we can require all slots to lie in the needed affine opens and every triple of them to satisfy (1), (2) with $`F\ne0`$. The equality (1) holds on the designated open set by its construction.

On such a rectangle the number

```math
r(x,y,z)=\frac{a A'+b B'+c C'}q
```

is a nonzero integer by (1) and the congruences with $`t\ne0`$. By (2),

```math
|r(x,y,z)|\le N^{2\epsilon+3\tau+o(1)}.
```

The chosen three polynomial representatives $`G_i`$ differ from $`(A',B',C')`$ by the same product of pair and single-mode scalars, since they are the indicated slice of $`W`$. These factors and $`q`$ cancel from the alternating cube ratio of $`F`$. Thus every such ratio equals the corresponding ratio of the integers $`r`$ and has rational height at most $`N^{8\epsilon+12\tau+o(1)}`$.

Take a slow diagonal choice with $`\epsilon,\tau`$ decreasing to zero, the numbers of slots increasing and each prescribed finite list of nonvanishing conditions eventually included. To ensure the density assertion, for each degree use a basis of the polynomial coordinate functions on the augmented mode through that degree, and require a nonzero evaluation determinant on a corresponding block of independent slots. This is possible since evaluation on the full variety spans the dual by definition. Use infinitely many disjoint blocks for each fixed degree. The resulting sequences over $`E`$ satisfy the conclusion, including density after any finite deletions.
