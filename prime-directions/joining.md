# Simultaneous short vectors and coverage

[Overview](README.md) · [Marginal rigidity](algebra.md)

## 1. A contraction in every factor

Consider the finite tuple in [the construction at a common set of places](pairs.md#2-a-finite-set-of-places). We claim that with positive probability every color has a nonzero ordinary vector whose real sup norm is less than a prescribed $`\epsilon_0>0`$. This event is open on the finite product of arithmetic quotients since we only need a union over rational vectors, real open conditions and integrality at finitely many places. It is unaffected by compact unit averaging.

By [the marginal argument](algebra.md#3-generating-the-special-linear-group) the averaged law has Haar marginals. In one factor Haar measure is ergodic for the simultaneous action on that factor. Indeed any invariant $`L^2`$ function is invariant under the two off-diagonal shear groups at each place, by conjugating each to the identity using suitable powers and using continuity of translations in $`L^2`$. These groups generate each local special linear group by elementary matrices and their commutators. Thus the function is constant by transitivity. Almost every ergodic component of the joint law still has Haar marginals.

For a single factor the claim follows directly. With several factors apply [Einsiedler–Lindenstrauss, Joinings of higher rank torus actions on homogeneous spaces, Theorem 1.4](https://arxiv.org/pdf/1502.05133#page=3) as in [the planar case](../prime-lattices/joining.md#2-a-joining-theorem). Each group $`SL_{r_i}`$ is almost simple over $`\mathbb Q`$. The quotients are saturated by unipotents by the same generation property. The homomorphisms on $`\mathbb Z^{S_f}`$ given by $`b_i(t^{R/r_i})`$ are proper by their finite components. The simultaneous homomorphism is of class $`\mathcal A'`$ since its real entries are positive on the diagonal and at each finite place $`p`$ all diagonal entries are powers of $`p`$. The rank is at least two.

Hence the component measure is normalized Haar on an orbit $`\Delta H' g`$, where $`\Delta`$ is the product arithmetic lattice and $`H'`$ is a finite index subgroup of the $`S`$-points of a rational algebraic subgroup $`H\subseteq\prod_i SL_{r_i}`$ projecting onto each factor. The rational Lie algebra is a sum of diagonal simple blocks, with the factors in each block identified by rational Lie algebra isomorphisms. Indeed on projecting off the last factor the kernel in that factor is an ideal. Either it is the whole factor or the Lie algebra is a graph over the preceding ones, where just one simple block can have nonzero image since the images are commuting ideals. Induct on the number of factors.

In each block take a nonzero diagonal trace-zero matrix with rational entries in one of the factors. All its images $`Z_i`$ in the block have rational eigenvalues. Indeed their adjoint spectra give all the nonzero differences of eigenvalues, hence all differences are rational, and the trace is zero. Some differences are nonzero. Thus each $`Z_i`$ has a negative rational eigenvalue and a corresponding nonzero rational row eigenvector. Use the simultaneous real one-parameter group with entries $`\exp(t Z_i)`$ and identity at the finite places. This belongs to $`H'`$ by exponentiation and divisibility of $`\mathbb R`$. Take nonzero integer multiples of the row eigenvectors to ensure integrality of the rows and of their products with the finite components of $`g`$. Along this group as $`t\to\infty`$ these ordinary vectors tend to zero in every real component. The open event therefore meets the orbit and has positive probability. This proves the claim.

## 2. Applying coverage

If [inequality (1)](README.md#1-result) fails with positive probability, there is a fixed finite number of colors above a common positive threshold with combined weight greater than $`m-1+\epsilon`$ on an event of positive marked probability for some $`\epsilon>0`$. Condition on the speed measures as in [the component data](data.md#1-component-data), choosing an instance with this strict excess. Write $`w_i,c_i`$ for the weights and rates and choose $`R_0\ge1`$ bounding the interval radii. Take $`0<\zeta<1/4`$ so small that $`4R_0\zeta\sum_i c_i<\epsilon/4`$. Use the positive-probability restrictions there and in [the choice of places](pairs.md#3-rational-obstructions). In particular there are fixed upper bounds on the ranks $`n_i`$ and volume ratios $`M_i`$, and a fixed positive lower bound on the inradii of $`\rho_{\infty,i} B_{U_i}`$.

Choose an integer $`J`$ so large that

```math
\sum_i \frac{2(R_0+1)(n_i+2)^{n_i-1} M_i}{J}
  <\epsilon/4
```

uniformly under these restrictions. Apply §1 with $`\epsilon_0`$ sufficiently small in terms of $`J`$, the ranks and the inradii. With positive probability in every selected color there is a nonzero $`h\in D_U`$ with

```math
|L(h)|<1/J,\qquad P(h)\in B/J.
```

Indeed ordinary vectors come from $`D_U`$ by (4) and $`\rho_\infty h=\rho_\infty P(h)`$, so the small auxiliary coordinates give the second condition.

Apply [the single-component estimate](../prime-lattices/coverage.md#1-a-single-marked-component), which uses just these two conditions and the body and frequency data. Its proof counts the translates by $`h,2h,\ldots,Jh`$ of points separated by at least one in real time and applies the fundamental-cell bound in dimension $`n_i`$. Thus it works in every direction dimension. The selected colors together cover zero with probability at most

```math
\sum_i\left(
  \frac{2(R_0+1)(n_i+2)^{n_i-1} M_i}{J}+4R_0c_i\zeta
\right)<\epsilon/2
```

in any such component. In that same component the other colors and unselected points have expected total number of intervals over zero equal to $`m-\sum_i w_i<1-\epsilon`$ by their first intensities. This contradicts almost sure coverage and proves (1).
