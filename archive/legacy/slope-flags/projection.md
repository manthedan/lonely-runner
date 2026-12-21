# A subspace of short structural points

[Main results and proof index](README.md)

Continue with the [common-factor cuts](cofactors.md) and the basis after [extraction in the dual sieve](../slope-dual/long.md#3-keeping-the-long-axes). Here the number $`k`$ of short axes may be any integer up to $`s-1`$. See [the parameter changes](finish.md#1-the-long-and-short-axes) for the validity of the extraction. We write $`g_0=(r,b_*)`$ for the divisor called $`G_*`$ in the common-factor cuts.

## 1. The prime to be excluded

Let $`f'_j`$ denote the basis of $`\Gamma_e^*`$ and $`g'_j`$ the basis dual to it in $`\Gamma_e`$, with

```math
\|f'_j\|=1/T'_j,\qquad \|g'_j\|\ll T'_j,\qquad
g'_j=(B J_j,(U/e)((bJ_j)e\theta-N_j)).
```

Here $`J_j`$ and $`N_j`$ are integral. The vertical vector $`(0,U/e)`$ in this basis has coordinates $`c'_j`$. The isomorphism $`D_t`$ from [the multiplier calculation](../slope-dual/geometry.md#4-a-lattice-for-all-the-multipliers) sends $`g'_j`$ to the actual point with horizontal index $`J_j`$ and numerator $`(E/e)N_j`$, using a lift of $`t`$ near $`E\theta`$.

Consider a small actual dual vector in $`h^\perp`$, with vertical integer $`\ell`$. Write $`n=(n_j)`$ for the coordinates of its pullback in the $`f'_j`$ basis. In particular $`|n_j|\ll \delta T'_j`$. Suppose a prime $`p`$ in the first $`m_0`$ bins is unavailable, meaning $`p\mid C_*r`$, and divides $`\ell`$. Then $`p\nmid E/e`$ by the extraction and the prime power cut. Let $`i`$ be the first index with $`p\nmid c'_i`$. Suppose $`i`$ is on a short axis. The problem here is to exclude

```math
p>\max(T^B,(\log X)^B),\qquad T=T'_i, \tag{1}
```

for a large fixed exponent $`B`$. In (1) and in power bounds on $`T`$ and $`\log X`$, the letter $`B`$ in an exponent denotes this constant, distinct from the horizontal matrix.

Put $`W_1=T\log X`$. We use bounds $`O(W_1^C)`$ where the exponent $`C`$ may change and depends only on the dimension and the fixed exponent $`A`$ in the common-factor cuts. Constants in front of such powers can depend on the other fixed geometric parameters. All bounds of this kind below use finitely many fixed-dimensional operations. Take the exponent in (1) large enough that $`p`$ exceeds every indicated power by any fixed factor where needed, and the short-axis exponent $`\alpha`$ sufficiently small that $`W_1^C=o(N)`$ where used. The order of choices is detailed in [the final step](finish.md).

## 2. A fixed subspace for each tail

Consider the real coefficient space on the tail $`j\ge i`$, meaning combinations of the $`g'_j`$ with earlier coefficients zero. The map

```math
x\longmapsto H(x)=\sum_{j\ge i}x_j B J_j
```

is injective there. Indeed a dependence would put a nonzero vertical vector in this span. Some earlier $`c'_j`$ is nonzero over the reals, since the preceding long axes all have nonzero vertical integers.

Let $`U_i`$ be the subspace cut out by setting to zero all **tiny horizontal coordinates** of $`\sum x_j J_j`$, in the sense of [Common factors](cofactors.md). The equations have coefficients $`O(T(\log X)^4)`$ since $`T'_j\le T`$ on the tail. The subspace is fixed before choosing $`n`$. When it is nonzero, put $`m=\dim U_i`$ and let $`u`$ be any shortest nonzero vector in

```math
B\mathbb Z^d\cap H(U_i).
```

This is a full lattice in that space by rationality of the horizontal indices. Write $`u=H(x_u)`$ and exclude $`n`$ with $`n\cdot x_u=0`$, padding by zeros in the omitted coordinates. We make this exclusion for every possible tail at once.

These exclusions cost only a fixed factor in the count of [small actual dual vectors](../slope-dual/geometry.md#2-many-small-dual-points). Indeed the [full-rank conclusion after extraction](../slope-dual/long.md#3-keeping-the-long-axes) says the image by $`D_t`$ of the short primal span does not contain $`h`$. Thus each excluded equation cuts out a proper subspace of $`h^\perp`$ on the actual dual side. For at most $`s`$ equations use a box with each side having at least $`4s`$ entries in the basis argument proving that count. This is allowed by the same successive-minimum cut.

For any remaining $`n`$ define

```math
V_i=U_i\cap\{x:n\cdot x=0\}.
```

When $`U_i\ne0`$ this has dimension $`m-1`$, and $`u\notin H(V_i)`$.

## 3. A simultaneous congruence and a short outside vector

Under (1) the residue

```math
\lambda=(c'_j\bmod p)_{j\ge i}
```

is nonzero and satisfies

```math
\sum_{j\ge i}\lambda_j J_j=0,\qquad
\sum_{j\ge i}\lambda_j N_j=-1,\qquad
n\cdot\lambda=0\qquad\bmod p. \tag{2}
```

The first two identities express the vertical vector $`(0,U/e)`$ with the sign convention of §1, and the last follows from $`\sum c'_j n_j=(E/e)\ell`$. In particular this residue solves the equations of $`V_i`$.

We record the use of minors over the integers and modulo $`p`$. Both $`U_i`$ and $`V_i`$ are defined by fixed-size integer matrices with entries $`O(W_1^C)`$. For either system a nonzero maximal minor stays nonzero modulo $`p`$. Solving on that minor, multiplying the solutions by its determinant and taking the free variables in the coordinate directions gives integral vectors of size $`O(W_1^C)`$ forming a real basis and a basis of solutions over the residue field after reduction. This includes an empty system by using the ordinary coordinate basis. Thus (2) forces $`m\ge2`$.

Take such a basis of $`U_i`$. Its horizontal indices are independent over the reals. Modulo $`p`$ they are dependent by (2) and the residue-field basis property. The sublattice generated by their physical projections therefore has index divisible by $`p`$ in the lattice on $`H(U_i)`$ used in §2. To see this, an integer combination with coefficients not all divisible by $`p`$ has index vector divisible by $`p`$ coordinatewise. Its quotient by $`p`$ belongs to the latter lattice and is nonzero modulo the generated sublattice by independence. This gives an element of order $`p`$ in the finite quotient.

The generating vectors have norm $`O(W_1^C)`$ as each $`g'_j`$ on the tail has norm $`O(T)`$. The covolume on $`H(U_i)`$ is consequently at most $`O(W_1^C/p)`$. Minkowski's bound and the dual choice in §2 give

```math
0<\|u\|\ll W_1^C p^{-1/m},\qquad u\notin H(V_i).
\tag{3}
```

The short direction here is obtained **outside** the subspace on which the next rank loss will be counted. This is needed even if the original horizontal lattice has only one long arithmetic progression.
