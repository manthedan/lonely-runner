# Positive entropy of a finite-place action

[Overview](README.md) · [Pair bound](pairs.md) · [Eigenvalues](eigenvalues.md)

## 1. Reduction to concentration on the real quotient

Use $`X_S,\mu_S,A`$ and the real marginal $`\mu_\infty`$ of [the finite-place construction](pairs.md#2-a-finite-set-of-places). We claim that almost every ergodic component of $`\mu_S`$ for $`A`$ has positive entropy for $`b(2)`$. We write right multiplication in this chapter. Inversion of the transformation leaves its entropy unchanged.

First we show that failure would give a real representative $`g_\infty`$ with $`u^{\mathsf T}=e_1^{\mathsf T}g_\infty^{-1}`$ rationally independent in its entries and

```math
\mu_\infty\left(SL_r(\mathbb Z) g_\infty E_j\right)
  \ge \exp(-o(j))\qquad (j\longrightarrow\infty), \tag{7}
```

along **all** sufficiently large integers. Here $`E_j`$ consists of matrices in a fixed small compact neighborhood of the identity in $`SL_r(\mathbb R)`$ with each off-diagonal block between the first axis and the last $`r-1`$ axes bounded entrywise by $`e^{-c j}`$, for a fixed $`c>0`$.

To see this, take the normalized restriction $`\nu`$ to the components of zero $`b(2)`$-entropy if they have positive measure. It has zero entropy by affinity under invariant decomposition, and $`\nu\le C\mu_S`$. We describe a countable partition of finite entropy which records enough of the orbit. Divide $`X_S`$ into levels $`l\ge0`$ by the shortest nonzero ordinary real vector in the sup norm, with level $`l`$ corresponding to $`(2^{-l-1},2^{-l}]`$. These levels exhaust the space by Minkowski, and have probabilities $`O(2^{-l})`$ by [Lemma 1](pairs.md#1-a-probability-bound).

At level $`l`$ choose a representative with all finite matrices integral and real matrix and inverse bounded by $`2^{O_r(l+1)}`$. Indeed the ordinary real lattice has covolume one and by the successive minima bound it has $`r`$ independent vectors of this size. They span a sublattice of index $`d\le2^{O_r(l+1)}`$. In the coordinates given by those vectors the lattice lies between $`\mathbb Z^r`$ and $`d^{-1}\mathbb Z^r`$. Hermite normal form gives a basis with coefficients bounded by $`2^{O_r(l+1)}`$. Adjust the orientation to determinant one, preserving finite integrality, and use cofactors for the inverse. Representatives can be chosen measurably by enumeration.

For any point of the level, relative multipliers on the right with integral finite components and real distance to the identity at most $`2^{-C_r(l+1)}`$ are unique given the two endpoints, with $`C_r`$ sufficiently large. Indeed a coincidence would give a rational matrix integral at all finite places and real distance less than one from the identity after conjugation by this representative. Also the levels of consecutive iterates under $`b(2)`$ differ by at most $`O_r(1)`$, since $`2^{r-1}`$ times the coefficients of every ordinary vector still give an ordinary vector after either one step or its inverse, with real length increased by at most $`2^{2r}`$.

Refine each level into at most $`2^{O_{r,S}(l+1)}`$ cells by real coordinate grids and finite congruences of the representatives. Choose the real mesh so small, still $`2^{-O_r(l+1)}`$, that relative multipliers within a cell remain within the preceding real uniqueness bounds at both adjacent levels after conjugating by $`b(2)^{\pm1}`$. At finite places use a fixed deep congruence so either conjugation preserves integrality of the relative multipliers. The level probabilities and cell counts give finite partition entropy. If two points have identical partition names for iterates from $`-j`$ through $`j`$, their successive relative multipliers satisfy

```math
h_{k+1}=b(2)^{-1}h_k b(2)
```

by uniqueness. Boundedness at both ends forces the real component of $`h_0`$ into $`E_j`$ for any fixed $`0<c<r\log2`$ and large $`j`$. Its finite components are integral, so their ordinary real lattices differ by just this real component.

The two-sided Shannon–McMillan–Breiman theorem at entropy zero gives partition atoms of $`\nu`$-mass $`\ge\exp(-o(j))`$ along all large $`j`$ for $`\nu`$-almost every point. The same lower bound holds for their $`\mu_S`$-mass. Taking the real marginal proves (7), with the required irrationality since $`\nu\ll\mu_S`$.

## 2. Many nearby rational matrices

Suppose (7) holds. Use the full adèlic marginal of [the lattice data](data.md#3-the-action) before the finite-place projection and compact averaging, with the same invariant restrictions as for $`\mu_S`$. It has real marginal $`\mu_\infty`$. Set $`g=(g_\infty,I_f)`$ where $`I_f`$ denotes all the finite identity matrices. The full preimage $`F_j`$ of the event in (7) consists of cosets with representatives $`g h`$, where $`h_\infty\in E_j`$ and $`h_f`$ is integral.

Fix a sufficiently small constant $`\delta>0`$ depending only on $`r,c`$ and let $`Q=e^{\delta j}`$. Take a pool of $`\gg Q/\log Q`$ primes $`t\in[Q,2Q]`$. The translates $`F_j a_r(t)`$ have the same probability as $`F_j`$. Thus there is a point $`y`$ in at least $`\exp(\delta j/2)`$ of them, avoiding the event of (6) at

```math
D_0=C(g_\infty),\qquad X=e^{-c j/(8r)},\qquad m=1,
```

where $`D_0`$ is a sufficiently large constant specified below. Indeed that event has probability exponentially small, so deleting it from every translate is harmless before summing.

Choose one index $`t_0`$ of these translates. Write $`h_t`$ for the corresponding choices of $`h`$. The representatives of $`y`$ give rational matrices $`\gamma_t\in SL_r(\mathbb Q)`$ with

```math
\gamma_t g h_{t_0}a_r(t_0)=g h_t a_r(t).
```

Thus the rational matrices

```math
B_t=(t/t_0)\gamma_t
  =g h_t\operatorname{diag}((t/t_0)^r,1,\ldots,1)
h_{t_0}^{-1}g^{-1} \tag{8}
```

are distinct by their determinants. They and their inverses are bounded at infinity in terms of $`g_\infty`$. At finite places the denominator divides $`t_0^r`$, their inverses are integral away from $`t`$ and for $`t\ne t_0`$ they have rank exactly $`r-1`$ modulo $`t`$. Their entry heights are $`\le T=e^{2r\delta j}`$ for large $`j`$.

Let $`\sigma_t`$ be the upper left entry of $`g_\infty^{-1} B_t g_\infty`$. Both off-diagonal blocks are $`O_r(e^{-c j})`$, hence

```math
u^{\mathsf T} B_t=\sigma_t u^{\mathsf T}+O_g(e^{-c j}),\qquad
B_t g_\infty e_1=\sigma_t g_\infty e_1+O_g(e^{-c j}).
```

Apply [Lemma 3](eigenvalues.md#2-simultaneous-approximation) to the first relation after normalization, with $`\eta=e^{-c j/2}`$, taking $`\delta`$ sufficiently small. Write $`\alpha_t`$ for the resulting exact eigenvalues.

For each fixed value of $`\alpha_t`$ there are at most $`J^r`$ indices, using Lemma 1 at the displayed parameters. Indeed for any row index $`i`$ the vectors

```math
t_0 e_i^{\mathsf T} B_t g h_{t_0} a_r(t_0)
  =t e_i^{\mathsf T} g h_t a_r(t)
```

are ordinary at $`y`$, with real auxiliary coordinates bounded by a constant depending just on $`g_\infty`$ by the right side. Take $`D_0`$ at least twice this bound. At infinity their first coordinate equals

```math
t_0^r\,\alpha_t (h_{t_0,\infty})_{11}
e_i^{\mathsf T}g_\infty e_1
  +O_g(t_0^r e^{-c j/(4r)})
```

by the left side and the second relation. Subtracting any one of these vectors in the fiber gives physical real coordinates bounded by $`X`$. There are fewer than $`J`$ distinct vectors for this row by the choice of $`y`$. This determines the corresponding row of $`B_t`$ among fewer than $`J`$ choices. All rows together prove the bound.

## 3. The algebraic line

If the common left eigenspace has dimension at least two, each $`\alpha_t`$ for $`t\ne t_0`$ is a unit at all primes over $`t`$ in the common field. Indeed the eigenvalue is integral there. If it vanished on reduction, the reduction of $`B_t`$ would have left kernel of dimension at least two, by reducing a saturated lattice in the eigenspace over the local valuation ring. This contradicts the rank in (8). At all other places except those above $`t_0`$ the eigenvalues are also units by integrality of the matrices and inverses, and above $`t_0`$ the inverses are integral. Thus the absolute norm of each eigenvalue to $`\mathbb Q`$ is $`t_0^{-a}`$ for some integer $`a\ge0`$. All complex conjugates have magnitude bounded above and below uniformly in $`j`$ from the real bounds for the matrices and inverses, and the field has bounded degree. Hence $`a=0`$ for large $`j`$. The eigenvalues are algebraic units of bounded height and degree, so take only boundedly many values. This contradicts the fiber bound. The index $`t=t_0`$ has $`B_t=I`$ throughout.

We are left with a line. Fix one chart as in Lemma 3. For every sufficiently large $`j`$ the line of $`u^{\mathsf T}`$ is approximated to within $`e^{-c j/(6r)}`$ by an algebraic line of degree $`O_r(1)`$ and coordinate heights $`e^{O_r(\delta j)}`$. Consecutive approximations must agree by [separation](eigenvalues.md#1-height-and-separation) if $`\delta`$ is sufficiently small. The common line is therefore the line of $`u^{\mathsf T}`$ itself. This argument applies for any choice of the prime pools with the prescribed lower size bound.

In particular $`u^{\mathsf T} B_t=\alpha_t u^{\mathsf T}`$ exactly for all large $`j`$ in each such construction. In the rational basis $`u_i`$ of $`W_u`$ this means $`B_t`$ is the matrix of multiplication by $`\alpha_t\in F_u`$, with the notation of [the rational obstructions](pairs.md#3-rational-obstructions). The case $`F_u=\mathbb Q`$ is impossible because a scalar matrix cannot have rank $`r-1`$ on reduction. Otherwise use as prime pools the primes without any degree-one prime above them in $`F_u`$, as permitted there.

To finish, take any basis of $`W_u`$ over $`F_u`$. The lattice spanned over $`\mathbb Z`$ by the $`u_i`$ is commensurate with the sum of copies of $`\mathcal O_{F_u}`$ on this basis, so their completions at large $`t`$ agree. At $`t\ne t_0`$ multiplication by $`\alpha_t`$ preserves that completed lattice. On reducing modulo $`t`$, the factors of the ring are finite fields of degrees at least two since we can omit all ramified primes. Every nonzero rank drop in multiplication is then at least two. This contradicts (8) and proves the stated positivity of entropy.
