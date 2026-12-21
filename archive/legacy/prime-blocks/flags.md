# Linked classes and independent lattices

[Overview](README.md)

Use the tuple of colors, invariant restrictions and flags of [integer projections with lattice data](../prime-contact/lattice.md). We will select one lattice in each of several groups of colors. Short vectors for the selected lattices will imply simultaneous short vectors for the whole tuple.

## 1. A relation preserved by the whole action

Recall the notation of [the transformation law](../prime-contact/lattice.md#1-the-data-in-a-real-component). In particular $`D(t)=\operatorname{diag}(t,1,\ldots,1)`$ and the ordinary real lattices after a simultaneous rational change of scale by $`t>0`$ are $`\Gamma_i(t)D(t)`$. Each $`\Gamma_i(t)`$ is commensurable with $`\Gamma_i=\Gamma_i(1)`$. In this chapter lattices are row lattices.

Say two colors are linked if their direction dimensions coincide, say $`r`$, and there is an invertible real matrix $`B`$, block diagonal for $`1+(r-1)`$, such that $`\Gamma_i B`$ and $`\Gamma_j`$ are commensurable. This is measurable, since in bases of the two lattices it tests countably many rational matrices. It is an equivalence relation. Commensurability and commutation with $`D(t)`$ show that the available matrices are the same after every change of scale.

In a basis of $`\Gamma_i`$, a rational matrix preserving the physical axis must almost surely be scalar. Indeed for each nonscalar rational matrix the vector spanning that axis must be an eigenvector, an event of probability zero under [the real Haar marginal](../prime-contact/lattice.md#4-the-random-lines). Use a countable union. Consequently all the available $`B`$ for a linked pair are proportional by nonzero rational scalars, by taking their quotients. Fix the representative up to sign by requiring $`\Gamma_i B\subseteq\Gamma_j`$ with relatively prime matrix entries in lattice bases. We next show that this **primitive** representative remains unchanged up to sign under all rational scalings.

Fix a prime $`p`$. Work over $`\mathbb Q_p`$ in bases of the original two lattices adapted to the [local description of the flags](../prime-directions/data.md#2-real-and-finite-coordinates). Thus $`\Gamma_i(p^k)`$ has local basis obtained by multiplying the first row of this basis by $`p^{-k}`$, and likewise for $`j`$. Let $`M_p`$ be the matrix of the original primitive map in these bases. In the changed lattices at index $`p^k`$ the matrix of the same $`B`$ is

```math
\operatorname{diag}(p^{-k},1,\ldots,1)\,
M_p\,\operatorname{diag}(p^k,1,\ldots,1).
```

Indeed the extra real coordinate change commutes with $`B`$, so only the changes of the local modules matter. At all other primes the modules are unchanged.

If the first row of $`M_p`$ has a nonzero entry beyond the first column, the minimum entry valuation of the displayed matrix tends to $`-\infty`$ as $`k\to+\infty`$. The new primitive map is a rational multiple of this same map, so the valuation at $`p`$ of its determinant would tend to $`+\infty`$. This is impossible almost surely by recurrence for the probability-preserving scaling by $`p`$, applied to the sets where that integer-valued determinant valuation is fixed. In the same way use $`k\to-\infty`$ to exclude any nonzero entry below the first in the first column.

Hence the displayed conjugation preserves $`M_p`$. In particular it preserves integrality and primitivity. Apply this at all primes and all pairs. It follows that the primitive $`B`$ and its norm are preserved as claimed. We may fix the link partition and an upper bound for the Euclidean operator norms on a further invariant restriction of positive probability. These tests are unaffected by real auxiliary rotations, orientations or common translations of the finite marks. They are read in the ordinary data. Indeed the primitive map only uses the two ordinary lattices with their coordinates.

Consequently, on this restriction a sufficiently short ordinary vector in a chosen representative of each block supplies short vectors for all members of that block, by multiplying by the primitive maps. The lattice directions need not have comparable dimensions across blocks.

## 2. Comparing factors of a joining

We include the Lie algebra detail needed here. Every rational Lie algebra automorphism of $`\mathfrak{sl}_r`$ is a rational conjugation or a composition of such a conjugation with $`X\mapsto-X^{\mathsf T}`$. For a proof take a trace-zero diagonal matrix with distinct rational entries. Its image has diagonalizable adjoint with rational eigenvalues, so is semisimple with rational eigenvalues. Indeed the nilpotent part must have zero adjoint by the commuting Jordan decomposition, hence vanish. Differences of the eigenvalues are rational, and the trace is zero. The centralizer dimension gives distinctness. By rational conjugation on the output, we may therefore assume that the map preserves the diagonal subalgebra, the centralizer.

The roots $`e_i-e_j`$ are then permuted, preserving negatives and the property that two distinct roots have difference a root. For $`r\ge3`$ two such roots have this property exactly when their first indices coincide or their second indices coincide. Thus maximal families with all such differences roots are the sets with fixed first index or fixed second index. A partition of the roots into $`r`$ of these families uses only one kind, since a family of each kind can be disjoint only if the two fixed indices coincide and then no third family is disjoint from both. Negatives pair the two kinds with the same fixed index. It follows that up to a permutation and possibly negative transpose the roots are fixed. This also holds directly for $`r=2`$, where negative transpose itself is inner by the standard alternating matrix. The diagonal subalgebra is now fixed pointwise. Each matrix unit $`E_{ij}`$, $`i\ne j`$, is multiplied by a rational constant $`c_{ij}`$. Brackets give $`c_{ij}c_{ji}=1`$ and $`c_{ij}c_{jk}=c_{ik}`$ for distinct indices. These constants give a rational diagonal conjugation, as asserted.

## 3. Independence between the representatives

**Lemma.** On the invariant restrictions above, select one representative from each block. Their ordinary real lattices and systems of modules $`(\Gamma_i(t))_{t\in\mathbb Q_{>0}}`$ have the product Haar law. In detail, with respect to the ordinary real lattice bases, take independent Haar determinant-one matrices at all finite places and use the modules of [the local formula](../prime-directions/data.md#2-real-and-finite-coordinates), independently for each representative and independently of their Haar real lattices.

Fix any sufficiently large finite set of places $`S`$ as in [the simultaneous lattice argument](../prime-directions/joining.md#1-a-contraction-in-every-factor), including the real place. Apply that argument to the representatives on the chosen invariant restriction. The laws of the compact-unit averages still have Haar marginals, since all the conditions needed for the marginal rigidity are unchanged on this restriction, including the pair probability bounds by domination. Alternatively for the marginal conclusions, after restriction the averaged laws are dominated by a fixed multiple of Haar and invariant for the same action, for which Haar is ergodic.

By the cited joining theorem and argument, almost every ergodic component of this averaged law is Haar on $`\Delta H' g`$ in the notation there. The rational Lie algebra of $`H`$ splits into diagonal simple blocks. We claim there can be no block with two factors.

Indeed, for any element $`b`$ of the simultaneous action, $`g b g^{-1}`$ normalizes the real Lie algebra of the orbit group. To check this write $`a=g b g^{-1}`$. For Haar-almost every $`h\in H'`$ one has $`h a\in\Delta H'`$ by invariance of the component measure. Since $`\Delta`$ is countable, a positive-measure set has $`h a`$ in a single left coset of $`H'`$, forcing $`H'\cap a H'a^{-1}`$ to have positive Haar measure in $`H'`$. This is an open subgroup there. Thus the real Lie algebras of $`H'`$ and $`aH'a^{-1}`$ agree by inclusion and equal dimension.

Take two factors in a diagonal simple block. Their dimensions $`r_i=r_j=r`$ agree by the Lie algebra dimensions. Use $`b`$ with real coordinates in both of them given by the same matrix $`B_0=\operatorname{diag}(s^{r-1},s^{-1},\ldots,s^{-1})`$ with $`s>1`$. The Lie algebra graph between these two factors is given by a rational isomorphism from §2. Conjugating on the right to the point $`g`$ gives the graph of the corresponding real isomorphism, now commuting with conjugation by $`B_0`$. We may use almost any point of the orbit for $`g`$, since replacement by $`h g`$ preserves the rational Lie algebra before conjugation.

For $`r>2`$ an isomorphism involving negative transpose would imply that $`B_0`$ and $`B_0^{-1}`$ are similar up to scalar. This is impossible by the two eigenvalues with distinct multiplicities and unequal ratio to its reciprocal. Thus for all $`r\ge2`$ write the original graph isomorphism as $`X\mapsto M^{-1}XM`$ with $`M`$ rational invertible. The conjugated graph is given by the matrix

```math
B=g_{i,\infty}^{-1} M g_{j,\infty}.
```

Commutation of the conjugations says $`B_0`$ and $`B^{-1}B_0B`$ are proportional since the centralizer of the trace-zero matrices is scalar. Their spectra force equality. Thus $`B`$ is block diagonal. The ordinary real lattices at the two coordinates are commensurable with $`\mathbb Z^r g_{i,\infty}`$ and $`\mathbb Z^r g_{j,\infty}`$ respectively, by clearing finitely many finite denominators. It follows that the two colors are linked. As this property is read on the real lattices and compact-unit averaging leaves those unchanged, this is a contradiction.

Consequently the Lie algebra is the whole product. The orbit carries product Haar since each local special linear group is generated by elementary unipotent subgroups, which have no proper finite-index subgroups, and the algebraic group of full Lie algebra is the full connected product. This proves the product assertion after unit averaging at $`S`$. The lattice systems read using these places are unchanged by that averaging, by the [local description](../prime-contact/lattice.md#4-the-random-lines). Exhaust finite sets $`S`$ to conclude.
