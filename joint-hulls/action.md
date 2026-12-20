# The joint action on the frames

[Results](README.md) · [Costs](cost.md)

## 1. Two families in the same space

Work first before any additional invariant restriction in Theorem 3, apart from the selections in each family separately. Impose the real selections and a fixed $`J_\infty`$, writing $`P`$ as in [Flows](flows.md). Use the full ordered extension. The real marginal estimates may always be used before imposing finite selections, and the finite marginal estimates before imposing real selections, then passed by domination.

In each rank $`r`$ of either family use the quotient

```math
GL_r^+(\mathbb Q)\backslash
(SL_r(\mathbb R)\times GL_r(\mathbb A_f)),
```

as in [Real Hulls, Modules §3](../real-hulls/modules.md#3-the-lattice-quotient). Thus the left action at infinity uses $`C^\circ=(\det C)^{-1/r}C`$. Work in integral representatives when reading the ordinary real lattice, with all finite parts integral invertible.

For an index of the real family take the data $`(\theta,[g])`$ of Flows, with the same common base $`\theta`$ for all indices. Modify the representative by multiplying its real part on the right by

```math
\operatorname{diag}(h^{-1},1,\ldots,1)^\circ.
```

Under (2) for $`d\in P`$ the new real representatives have identity right action, since previously the right action was $`\operatorname{diag}(d,1,\ldots,1)^\circ`$. At a finite prime $`\ell`$ the right action is still by the matrix

```math
A_{\ell,1/d}=F_{\ell,1}F_{\ell,1/d}^{-1}, \tag{4}
```

where $`F_{\ell,t}`$ has the basis rows for $`tK_\ell(D_{1/t}\omega)`$ as in [the local choices](../real-hulls/modules.md#2-local-frames). These matrices are in $`\theta`$. All coordinates in $`\theta`$ have their entire histories under $`P`$ and each history is unchanged by primes outside its finite invariant list.

For the other family use [Finite Frames §2](../finite-frames/frames.md#2-adèlic-matrices) in this general linear quotient. In a positive basis of the lattice there take the real representative reading its normalized vectors. At each finite $`\ell`$ take the first column of the matrix to be its physical form $`\lambda_\ell`$ times an independent uniform unit in $`\mathbb Z_\ell^\times`$. The other columns read the hidden projection in an independent uniform basis of the hidden module. These choices are integral invertible by [the local splitting (2)](../finite-frames/README.md#1-a-product-law). All frame choices can be made independently given the sample and width.

Under (2), write $`C`$ for the rational matrix giving a basis of the old lattice with the physical condition $`K`$ changed to $`d^{-1}K`$, of determinant $`1/d`$. Then $`dC`$ gives a basis of the new lattice in the old rational coordinates, since hidden modules scale by $`d`$. Use the real isometry transported by this scaling and the old hidden bases times $`d`$. The new representatives are

```math
C^\circ g_\infty,\qquad
Cg_\ell\operatorname{diag}(d_\ell,1,\ldots,1),\qquad
d_\ell=\ell^{\nu_\ell(d)}. \tag{5}
```

Indeed the real norm at $`dv`$ is the old one at $`v`$, and the covolume divides by $`d`$. At the finite place the physical unit is multiplied by $`d_\ell/d`$, preserving its law. This argument permits every positive rational $`d`$. Removing the common rational left matrix leaves identity at infinity and the displayed diagonal right matrices at the finite places.

Write $`g`$ for the tuple of representatives with these conventions. Our probability law times $`dh/h`$ projects to the variables

```math
(h,\theta,[g]).
```

It is invariant under (2) with the right actions (4) and (5), including the indicated change of $`\theta`$.

## 2. The induction assertion

On any subtuple retain the whole base $`h,\theta`$. Allow any nonzero measure invariant under (2) for $`d\in P`$ and dominated by a constant times the corresponding projection. In particular when testing exceptional events in the original sample we can lift such a measure by weighting by its density on the projection. This lift is invariant. Its marginal in $`h`$ is a constant times $`dh/h`$ since the log translations are dense. Scale to have this marginal exactly.

We will prove that all the corresponding ordinary lattices of $`[g]`$ can simultaneously have a nonzero vector of length less than any given $`\epsilon>0`$ with positive conditional probability given $`h,\theta`$, almost surely in that base. In a tuple with no finite-family factor this follows from [Flows §2](flows.md#2-invariant-observations-depending-on-the-width). Indeed the width modification on the real side preserves Haar for fixed $`h`$. The conditional assertion implies Theorem 3 by undoing this modification at the observed $`h`$, using countably many thresholds, and retaining just the stated observations.

## 3. Keeping the width bounded

For the steps with a finite-family factor choose distinct fixed primes $`p>q`$ generating elements of $`P`$. Keep the law on $`1\le h<q`$ with normalized log measure. Define $`T`$ by the branch of (2) with

```math
d=q^k/p,\qquad 1\le d h<q.
```

This is an invertible measure-preserving transformation. Indeed on log width it is rotation by $`-\log p`$ modulo $`\log q`$ with positive bounded integer corrections $`k`$. Apply preservation on the finitely many branches. From any time $`j`$ to a later time $`j+l`$, the multiplier is

```math
d=q^m/p^l,\qquad m=l\,\log p/\log q+O(1). \tag{6}
```

The first $`n`$ branch choices have $`O(n+1)`$ joint possibilities, using the endpoints of rotated subintervals.
