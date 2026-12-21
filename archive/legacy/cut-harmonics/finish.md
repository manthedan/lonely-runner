# Partitioning for an unrestricted third list

[Main theorem](README.md#1-the-result) · [A single residue in each of two lists](branches.md)

We assemble the estimates at the level of (2), which is additive over disjoint partitions of each list. This permits different partitions to use different intermediate thresholds in the proof. All weight conditions and geometric exclusions persist on sublists.

First suppose $`V_3\subset g\mathbb Z`$ with $`g\asymp_*H`$. Choose $`\zeta>0`$ sufficiently small, as specified below. In each of the first two roles separate the residue classes modulo $`g`$ containing more than $`N H^{-\zeta}`$ labels, and retain all other classes together.

* The product of the first remainder with the whole second role, and the product of the union of separated first classes with the second remainder, give at most two applications of [Projection](projection.md). It supplies (11), hence (2), for this fixed $`\zeta`$.
* On the remaining product use [the branch argument](branches.md) separately for each pair of individual classes. It gives (2) with a fixed power saving independently of $`\zeta`$, since its proof applies to arbitrary sublists in a single residue class. Choose $`\zeta`$ smaller than one quarter of this saving exponent and less than one. The sum over at most $`H^{2\zeta}`$ such products still saves a fixed power.

This proves (2) whenever the third list is divisible by one such $`g`$.

There are fixed $`\lambda_0,\delta_0>0`$ such that (2) holds with saving exponent $`\delta_0`$ whenever $`V_3\subset g\mathbb Z`$ with $`H^{1-\lambda_0}\le g\le H^{1+\lambda_0}`$. Otherwise take both exponents decreasing to zero on a sequence of counterexamples, with the subpower data retaining their bounds. The resulting sequence has $`g\asymp_*H`$ and no power saving in (2), contrary to what we just proved.

Choose $`0<\lambda<\min(\lambda_0/3,\delta_0/3)`$. Remove from $`V_3`$ successive sublists of at least $`N H^{-\lambda}`$ labels on grids of length at most $`N H^\lambda`$. The step $`g`$ of every such grid satisfies

```math
h_3/(2H^\lambda)\le g\le h_3 H^\lambda
```

by the lower bound on each label and the number of labels in the grid. Thus the preceding bound applies, and summing over at most $`H^\lambda`$ such products preserves a power saving.

Any remaining third list has the grid exclusion at exponent $`\lambda`$. Apply [recombination](recombine.md) with this list, decreasing the common grid exponent if necessary. This final use of (2) is only once, irrespective of the saving exponent. Adding the main terms proves Theorem 1.
