# Dividing out combinations of zero speed

[Main results and proof index](README.md)

Use the [tail subspaces and congruence](projection.md) for a large missing prime. This step gives at most two positions to count, independently of the dimension of the tail.

## 1. Two integer coefficients

Take the small integral basis of $`V_i`$ from the minors construction. For one such vector of coefficients write $`J`$ for the resulting horizontal index, $`z=bJ`$ for its speed and $`N_0`$ for its vertical numerator in $`\Gamma_e`$. The corresponding actual point has numerator $`m_z=(E/e)N_0`$ and satisfies

```math
\|BJ\|+|qN(zt-m_z)|\ll W_1^C. \tag{1}
```

Use the common lift with $`m_v=E s_0,\ m_w=E t_0,\ c s_0=P+a t_0`$ as in [the setup](README.md#2-how-to-handle-more-short-coordinates). There are exact identities

```math
\begin{aligned}
  A_1&=r c N_0-e t_0 z,\qquad A_2=e s_0 z-r a N_0,\\
  rPe\,z&=A_1 v+A_2 w,\qquad
    rPe\,m_z=A_1 m_v+A_2 m_w.
\end{aligned} \tag{2}
```

These follow by substitution. As the point in $`\Gamma_e`$ has norm $`O(W_1^C)`$, [the coefficient bound](../slope-dual/geometry.md#4-a-lattice-for-all-the-multipliers) gives $`|A_1|+|A_2|\ll rPe W_1^C`$.

All tiny horizontal coordinates vanish, so $`g_0=(r,b_*)`$ divides $`z`$. It also divides $`r`$, hence both $`A_1,A_2`$. The two integer coefficients

```math
(A_1/g_0,A_2/g_0)
```

therefore have magnitude $`O(W_1^C)`$ using [the common-factor bounds](cofactors.md). This is why it suffices to remove the tiny coordinates in the tail. Even though $`r`$ can be large, the powers of $`W_1`$ in this estimate are fixed.

## 2. Keeping one or two positions

The rank of these pairs of coefficients equals the rank of the corresponding $`(z,m_z)`$ over $`\mathbb Q`$, since the sparse centers are distinct and (2) holds on one common lift. Call the rank $`h_0`$. It is positive, since the congruence [Projection (2)](projection.md#3-a-simultaneous-congruence-and-a-short-outside-vector) and $`p\nmid E/e`$ give a combination of the basis modulo $`p`$ with actual numerator nonzero modulo $`p`$.

Choose $`h_0\in\{1,2\}`$ of the integral basis vectors giving independent pairs. Using a nonzero $`h_0`$-row minor of the two coefficient columns, replace each remaining basis vector by an integral combination of itself and the chosen ones that kills both coefficients. Explicitly express its coefficient pair in the selected basis by Cramer's rule and clear the common determinant. These combinations cost factors $`O(W_1^C)`$ and the transformation stays invertible modulo $`p`$ because the determinant used is nonzero of size $`O(W_1^C)`$. The resulting family still spans $`V_i`$ over the reals and the solutions of its equations modulo $`p`$ over the residue field.

Let $`K_0`$ be the real span of the physical horizontal projections of the replaced vectors, taking the zero subspace if none. Their speeds and actual numerators are zero by (2). In particular $`K_0`$ lies in the horizontal kernel. These projections are independent by injectivity in the tail, and are lattice vectors of norm $`O(W_1^C)`$. The selected $`h_0`$ horizontal vectors are independent modulo $`K_0`$ over the reals. They each have nonzero speed. Indeed a zero speed in (1) forces zero numerator since $`W_1^C=o(N)`$, contradicting the nonzero pair. In the case $`h_0=2`$ their rational centers on the common real lift are distinct since their $`(z,m_z)`$ pairs are independent. The centers are also distinct modulo one since both are within $`o(1)`$ of the same time. Taking absolute speeds and changing signs of numerators if necessary does not alter these facts.

## 3. The horizontal quotient

For each dyadic range of $`T`$ there are at most $`O(W_1^C)`$ possible subspaces $`K_0`$. Indeed the horizontal kernel lattice has shortest length at least one for large $`N`$. A ball of radius $`O(W_1^C)`$ contains at most $`O(W_1^C)`$ such lattice points by packing, increasing $`C`$ as usual. Only a bounded number of these vectors are needed. We can enumerate the subspaces without reference to the sparse pair, the multiplier, the basis, or the actual dual vector.

Fix one $`K_0`$, and let $`\pi`$ denote orthogonal projection in the horizontal space to $`K_0^\perp`$. Then

```math
\Lambda=\pi B\mathbb Z^d,\qquad
\det\Lambda=\frac{1/N}{\det(K_0\cap B\mathbb Z^d)}
  \gg (NW_1^C)^{-1}. \tag{3}
```

The projection is a lattice since $`K_0`$ is spanned by lattice vectors. The equality follows by extending a basis of the primitive kernel of the projection, and the inequality from the short independent generators of $`K_0`$. The zero space has determinant one. Every projected point has at most $`O(W_1^C)`$ lifts to $`B\mathbb Z^d`$ in the size range of (1), by the same packing in the kernel.

The $`h_0`$ selected projections in $`\Lambda`$ are dependent modulo $`p\Lambda`$. In fact expand the residue $`\lambda`$ of [Projection (2)](projection.md#3-a-simultaneous-congruence-and-a-short-outside-vector) in the transformed basis of solutions. It gives a combination of horizontal indices divisible by $`p`$ coordinatewise. At least one coefficient of the selected positions is nonzero modulo $`p`$, since the other positions have actual numerator zero but the combination has actual numerator $`-E/e`$ modulo $`p`$. Projecting annihilates the other positions.

Thus in $`\Lambda`$ we need $`h_0`$ independent vectors over the reals, of length $`O(W_1^C)`$, with rank drop modulo $`p`$. Their span omits $`\pi u`$, a vector of $`\Lambda`$ of length

```math
\ll W_1^C p^{-1/m}
```

by [Projection (3)](projection.md#3-a-simultaneous-congruence-and-a-short-outside-vector). Indeed if $`\pi u`$ belonged to their span, $`u`$ would belong to $`H(V_i)`$ since $`K_0\subset H(V_i)`$. This contradiction also ensures $`\pi u\ne0`$. The rank drop is now an ordinary integer box condition, and the outside vector supplies an extra long coordinate for the count.
