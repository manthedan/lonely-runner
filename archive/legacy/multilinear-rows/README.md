# Lattice incidences in fixed dimension with bounded pair intersections

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A family of lattices meets a common set of integer points. An elementary second moment bounds the total number of incidences in terms of how many points two members can share. For sublattices of prime index we prove a power saving over this bound in every fixed dimension when the enclosing box has fewer lattice points than the square of the index by a fixed power.

## 1. Result

Use $`P\to\infty`$ and allow uniform factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Fix an integer $`d\ge1`$ and real numbers

```math
J>\tau>0,\qquad \kappa\ge0,\qquad 0<\epsilon<2.
```

Let $`\Lambda`$ be a rank-$`d`$ lattice in $`\mathbb R^d`$, $`K`$ a parallelepiped centered at zero, and $`Y\subseteq(\Lambda\cap K)\setminus\{0\}`$. Take a family $`\mathcal L`$ of distinct sublattices of prime indices $`p_L\asymp_*P`$. The same prime may occur many times. Suppose

```math
\begin{gathered}
|\Lambda\cap K|\lesssim P^{2-\epsilon},\qquad
|Y|\lesssim P^{2\tau+\kappa},\qquad |\mathcal L|\lesssim P^J,\\
|Y\cap L\cap T|\lesssim P^\kappa\qquad(L,T\in\mathcal L,\ L\ne T).
\end{gathered} \tag{1}
```

**Theorem 1.** For some $`\eta>0`$ depending only on the fixed parameters,

```math
\sum_{L\in\mathcal L}|Y\cap L|
  \ll P^{J+\tau+\kappa-\eta}. \tag{2}
```

No primitivity or distinctness of the directions in $`Y`$ is required. The ambient count in (1) controls thin boxes as well. It is enough to assume the volume bound $`\operatorname{vol}(K)/\det\Lambda\lesssim P^{2-\epsilon}`$ if the lattice points in the box span $`\mathbb R^d`$, by triangulating their convex hull using all of them as vertices.

This extends the prime case of [Polynomial constraints on shared lattice directions](../clique-rows/README.md#1-incidences). To see the planar specialization take primitive points, no two proportional, in a box of volume at most $`P^{2-\epsilon}\det\Lambda`$. The intersection of distinct members has index the product of their indices, even for two distinct members of the same prime index. Thus no two independent vectors in the box can belong to both. Take $`\kappa=0`$ if the box points span. If they do not, there is at most one of the prescribed points and (2) follows directly.

In higher dimensions the last bound of (1) is a separate hypothesis. Two prime-index lattices can share many independent vectors in a proper subspace. For instance, in rank three (2) with $`\tau=2/3`$ and $`\kappa=g-2/3`$ excludes $`P^{J-o(1)}`$ members each containing $`P^{g-o(1)}`$ points of a common list of size $`\lesssim P^{g+2/3}`$ if $`2/3\le g<1`$, $`J>2/3`$, the pair bound holds and the ambient count is $`\lesssim P^{1+g}`$. This is conditional on that pair bound in the setting of [Repetitions of lifted paths](../path-repetitions/README.md#1-a-lattice-consequence).

## 2. Argument

We suppose there are $`\gtrsim P^{J+\tau+\kappa}`$ incidences on a sequence. Excluding this suffices by a diagonal choice. If no exponent worked, we could select larger and larger examples with all allowed subpower losses at most $`P^{1/n}`$ and incidence loss at most $`P^{1/n}`$, with $`n\to\infty`$.

* [The incidence graph](graph.md) selects a dimension and subspaces for the rows. It reduces the problem to many rows with one common span.
* [Free coordinates](projection.md) gives a polynomial partition for a list that may lie on a variety of unknown dimension.
* [Choosing rows](rows.md) finds tuples of shared points that avoid any one nonzero multilinear equation in their row spaces.
* [A common hyperplane](forms.md) forces a contrary equation by divisibility. This uses balanced monomials in all dimensions, including when a row and column have the same prime.
* [Finite checks](checks.md) test the constructions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
