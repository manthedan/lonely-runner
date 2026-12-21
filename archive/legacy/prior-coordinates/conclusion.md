# From a vanishing covariance to a list for the whole tuple

[Statement and proof index](README.md)

## 1. The first coordinate

Use the countable [partition of the labels](blocks.md#5-partition-of-the-labels), including the complement as one part. On the projection to each part, the positive contraction $`K`$ of [the covariance construction](covariance.md) vanishes. On the complement this is [the support lemma](shells.md#2-two-uses). On each controlled set use [the comparison proposition](comparison.md) with the short-time limit from [the covariance bound](covariance.md#3-a-contraction-vanishing-on-small-time-scales).

For one such projection let $`Y`$ comprise the actual points missing from the earlier list, using the original color. Its conditional mean on the open future given $`\mathcal F_0`$ equals $`\nu=\mathbb E[Y\mid\mathcal I]`$ there, where $`\mathcal I`$ is the real-shift invariant sigma field. Indeed the difference against each test in a countable determining family has zero second moment by $`K=0`$. The same statement holds at any deterministic cutoff by stationarity.

Thus $`\nu`$ compensates $`Y`$ in the full filtration. It is measurable at every cutoff and has diffuse time marginal on every finite-intensity mark window since $`\nu\le\eta`$. For any elementary predictable test $`Z\mathbf1_{(u,v]}(s)\mathbf1_W(C)`$, with $`Z`$ bounded and $`\mathcal F_u`$-measurable and $`W`$ of finite mark intensity, the expected integrals against $`Y`$ and $`\nu`$ agree by conditioning at $`u`$. The identity extends to nonnegative predictable tests by a monotone class argument and exhaustion.

In particular test on the predictable set of time atoms of the **original** compensator $`A`$. It is countable in each realization since $`A`$ is finite on the members of a countable exhaustion. The integral against $`\nu`$ is zero, so almost surely no point of $`Y`$ occurs on this set. Take the countable union over the parts. Every original point has some root in at least one part. By [the list construction](lists.md#3-detection-at-all-fixed-leads-or-at-none), every claimed point after zero therefore has its coordinate $`\lambda_2`$ on $`D_0`$.

## 2. All coordinates on the same fiber

Return to the original process and its conditional future mean $`Q=Q_0`$. Distinct times of the actual process have distinct $`\lambda_2`$ values almost surely, by the factorial pair law and the raw bound, which makes the coordinate diffuse on every finite window. The property holds simultaneously over all times, by a countable exhaustion. It therefore holds under almost every conditional law given the past. In particular $`Q`$ gives mass at most one to each $`\lambda_2`$ fiber, simultaneously for all values and across the whole open future.

Form the measure

```math
M=\mathbf1_{\{\lambda_2=\lambda_2'\}}
\mathbb E[Q\otimes Q].
```

Its first marginal is bounded by $`\eta`$ by the fiber mass bound, and likewise its second. It is invariant under every shear and rational dilation, since both factors transform jointly and the equality relation is preserved. For every $`p\ne2`$ apply [the support lemma](shells.md#1-the-support-lemma) to $`M`$ with $`r=2`$. It is concentrated on equality of $`\lambda_p`$ as well. As the primes are countable, almost surely $`Q\otimes Q`$ gives zero mass to pairs having equal first coordinate and unequal tuples.

At any positive atom of the projection of $`Q`$ to $`\lambda_2`$, normalize the restriction to that fiber to a probability. Two independent samples from this probability have identical tuples almost surely. Hence the projected probability on the tuple space is a point mass, for instance by a countable separating family. This holds simultaneously on the whole list. Conditional on the past, almost surely every actual point using a listed coordinate has the corresponding tuple, since the excluded submeasure of $`Q`$ is zero.

Together with §1 this proves [Theorem 1](README.md#2-main-result) at cutoff zero. Stationarity and a countable intersection give the assertion at all the required cutoffs. A positive tuple atom projects to a positive atom in every coordinate. Repeating §2 with any fixed prime as first coordinate proves uniqueness of the tuple over that coordinate as well.
