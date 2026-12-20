# Linkage between independent copies

[Results](README.md) · [Probabilities](probabilities.md)

## 1. Conditional zero or one

Take any finite number of copies, independent conditionally on $`\xi`$. Use the ordered cosets and rational spaces of [the statement](README.md#1-which-blocks-are-shared), in measurable bases in the finite components. The same coordinates can be used with additional equivariant markings as in [the component construction](../finite-blocks/components.md#1-rates-and-ordering), since the components project to the original ones. In particular every index has rate $`c_i`$ unchanged by all translations and dilations, so fixed given $`\xi`$.

The space and drift of an occupied index are unchanged by each fixed translation and positive rational dilation in their physical rational identification. Thus the dimension and all within-copy linkage tests are fixed given $`\xi`$. These are measurable tests by enumerating rational matrices, since the required multiplier in (1) is $`b=\lambda_j M u_i`$ with $`\lambda_j`$ physical evaluation on $`U_j\otimes F`$.

A linkage test across two copies is unchanged even under **independent** translations of the two samples. This gives conditional probability zero or one given $`\xi`$. Indeed, almost every conditional law in one variable with the other fixed uses the same ergodic translation component. An invariant test is constant in this variable, then likewise in the other. One can use countably many translations from a dense subgroup and continuity of unitary actions to apply ergodicity on a simultaneous set of full measure. This reasoning uses the indicator of linkage. A countable rational space given as a set need not at this stage have an invariant measurable enumeration.

If two indices in different copies link, compare both to a third independent copy. Transitivity gives linkage between repeats of either index, and the designation as shared applies to its full block. Thus each separate block is unlinked to every block from an independent copy.

For a shared index in two copies the isomorphism in (1) is unique up to a rational scalar by [the local multiplier lemma](../finite-frames/frames.md#1-a-test-at-one-place), applied to one space after composition with the inverse. The idèle is unique given the map. Normalize it by

```math
\prod_p |b_p|_p=1,\qquad b_3\equiv1\pmod3. \tag{6}
```

Indeed the first equality fixes the absolute value of the rational rescaling and makes every local coordinate a unit, by unique factorization. The second fixes the sign. This unique idèle, valued in a standard Borel space, is invariant under independent translations as above and hence fixed given $`\xi`$. For three independent copies write the multipliers as $`b_{12},b_{23},b_{13}`$. They coincide almost surely given $`\xi`$. But (6) is multiplicative, so composition gives $`b_{13}=b_{23} b_{12}`$. All are therefore one. This proves equality of the two physical spaces and their drifts.

To get representatives measurable in $`\xi`$ one can sample the conditional law by a measurable function of $`\xi`$ and a uniform variable. Fix a seed by Fubini for which the result has almost surely the same space and drift as the original on every shared index. Use its measured bases. All assertions apply simultaneously to the countable lists. The conditional type tests are preserved by the action of dilations on $`\xi`$, because two copies over that component are transported to two copies over its image.

## 2. The frame law on several copies

Use one common width $`h`$. On the joint distribution of copies with one $`\xi`$ as above, select a finite list of occupied indices from any of the copies, with fixed dimensions, pairwise unlinked. Allow any bounded nonnegative weight of their finite translation components, the other copies' components and $`h`$, preserved by (3) acting on all copies together. At almost every width at which the weight has positive integral, normalize this weighted law. The normalized real lattices and finite splittings have the product Haar law of [the frame theorem](../finite-frames/README.md#1-a-product-law), with independent real orthogonal frame choices.

We detail why the theorem applies to this joint law. We work with the individual frames across the copies, without merging their point lists.

* Simultaneous dilation takes the conditional product to the conditional product over the image component, by uniqueness of disintegration. Thus with measure $`dh/h`$ the joint law has the frame action of [Frames §2](../finite-frames/frames.md#2-adèlic-matrices). The weight preserves this symmetry. Its total integral over copies is constant for almost every $`h`$ by invariance under the dense log dilations.
* For each factor separately the local independence of the coefficients and the scalar multiplier lemma hold by its marginal. They imply [the finite test for exclusion of a graph](../finite-frames/frames.md#1-a-test-at-one-place) between unlinked factors by identical composition of two maps. Impose the finite list and covolume cuts of that argument on increasing invariant events. On each such event the one-factor intensity estimates remain applicable by bounded marginal domination after normalization.

* Specifically, [positive entropy](../finite-frames/positive.md) uses the bound (8) on a single factor at a time from the one-factor mean count. Its comparison by transferring sets under two nearby ratios takes place in the one-factor law with width, which has the same invariance on the preceding cuts. The [compact orbit argument](../finite-frames/orbits.md) and [second action](../finite-frames/second.md) use the resulting estimates on each factor and the simultaneous split action. The [homogeneous-component proof](../finite-frames/groups.md) needs only that action, those estimates and the finite incompatibility tests. These are unchanged on each projected subtuple. Thus the proof yields the same product law after the cuts and then by exhaustion.

The argument allows the centered window and also $`[0,h)`$. Indeed simultaneous time translation by the prescribed function $`h/2`$ at width $`h`$ preserves the conditional product law and intertwines the scaling actions on components and widths, as in [the change of window](../finite-frames/windows.md#2-simultaneous-short-vectors).
