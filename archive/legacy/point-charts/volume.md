# Recovering volume and the inverse

[Statements](README.md) · [Reconstruction](reconstruction.md) · [Components](components.md)

## 1. Local finiteness

Write $`\nu=J_*du`$. We can test its local finiteness on a countable base of bounded open sets. The masses, possibly infinite, are measurable by exhaustion. The same proof works with a second map on the complementary coordinate, using the identity if only one coordinate changes.

Given the maps, a finite-volume preimage of a fixed box has point count with mean and variance both equal to $`\lambda`$ times the volume, by [Reconstruction §3](reconstruction.md#3-the-conditional-intensities). An infinite-volume preimage thus has infinite count almost surely by exhaustion and Chebyshev. This argument counts each point even when images coincide. In view of (2), local finiteness of the changed points implies that every box of a fixed countable compact exhaustion has finite preimage volume, almost surely. The preimage volumes multiply over the two coordinates and each factor is eventually positive. Thus both pushforwards are locally finite.

There is a dichotomy without a finiteness assumption. Use $`B=[-1,1]`$ or $`K`$. At a Haar typical input $`u`$, the probability that $`\nu(J(u)+rB)`$ is finite is independent of $`u`$ and of the positive rational $`r`$, by reanchoring and dilation. Indeed reanchoring at $`a`$ replaces this expression by the one at $`u+a`$ for almost every $`(u,a)`$. Dilation by $`q`$ replaces the ratio to the volume of $`rB`$ by the corresponding ratio at $`u/q`$ for $`(r/q)B`$. These assertions hold even for infinite mass.

Use the increasing chain from the shrinking factorial neighborhoods through $`B`$ to the expanding ones. The indicators of finiteness along this chain agree almost surely for Haar almost every input by monotonicity. On any sample outside a null set where the pushforward fails to be locally finite, almost every input therefore maps to a center whose every neighborhood has infinite mass. Every open set of positive mass then has infinite mass.

## 2. Comparing all scales

Work on the invariant event of local finiteness, if it has positive probability. At a typical input $`u`$ consider the random variables

```math
\frac{\nu(J(u)+rB)}{|rB|},
  \qquad r\in\mathbb Q_{>0}. \tag{8}
```

Their joint law is invariant under multiplying all the indices by the same positive rational by §1.

For fixed $`r`$, replace $`rB`$ by $`(r/n!)B`$ on the line or $`r n! B`$ at the finite places. At $`\nu`$-almost every center the ratios have a limit in $`(0,\infty]`$, the same for all these countably many choices of $`r`$. Indeed differentiate $`du`$ and $`\nu`$ relative to $`du+\nu`$ and take the ratio. The numerator derivative for $`\nu`$ is positive at $`\nu`$-almost every center. At finite places use martingale convergence on compact open cosets, since the subgroups in each decreasing chain are a neighborhood base. On the line use the differentiation theorem for locally finite Borel measures on intervals.

The common limit is finite almost surely by invariance of the finite marginal distributions. Thus $`\nu`$ has no singular part. Joint scale invariance and convergence of every two ratios to the same limit now give equality of the two original ratios almost surely. Consequently, for almost every sample, all the ball ratios agree at each center in a set of full $`\nu`$ measure. The value is also common to those centers. At finite places two sufficiently large balls of equal scale agree, and on the line one can enclose either interval in the other by increasing the radius by a fixed integer and let the radii tend to infinity.

Write $`C`$ for this common value. By differentiation $`\nu=C1_A\,du`$ on its set $`A`$ of positive density, with zero measure off this set. Take just one good center and exhaust by increasing balls in (8). Each must have full Haar measure in $`A`$, proving (3). The volume multiplier is measurable and unchanged by reanchoring and rational dilation.

## 3. The inverse

Disintegrate input Haar measure on the fibers of $`J`$ using its locally finite pushforward. Use a measurable family of probability kernels, for instance by disintegration on sample and output jointly, restricting first to bounded boxes and bounded $`C`$. At a Haar typical input $`a`$ draw a second input $`b`$ from the kernel at $`J(a)`$. The law of $`b-a`$ averaged over the samples is independent of $`a`$ up to null sets. Indeed the fiber kernels are translated by reanchoring, by uniqueness of disintegration. Likewise dilation by a positive rational scales both inputs, so this probability law is invariant under every such dilation.

The only possibility is a point mass at zero. Use contractions on the real line, or powers of a single prime to contract its coordinate and repeat for every prime. Given the output the two inputs are conditionally independent with the same kernel. Agreement thus proves that the kernels are point masses almost everywhere. They specify a measurable inverse modulo null sets. This proves Theorem 1, with the inverse symmetries detailed in [Removal §1](removal.md#1-a-constant-volume-factor).

## 4. A criterion using one pair

Write $`\Delta(z)`$ for the volume multiplier of multiplication by $`z`$ on $`U`$, taking it to be zero for a noninvertible multiplier. Thus $`\Delta(z)=|z|`$ on the line, or the product of the local absolute values for an idèle in $`F`$. A sufficient condition for the conclusions of §2 and §3 is

```math
\int \Delta(z)^{-1}\,d\kappa(z)<\infty. \tag{9}
```

Indeed for Haar almost every pair of inputs $`a,b`$ the law of $`(J(b)-J(a))/(b-a)`$ is exactly $`\kappa`$. This follows from (2) by conditioning the expected pair sum on $`J`$ and using the original pair intensity. By Tonelli the expectation of $`\nu(J(a)+B)`$ at a typical input equals

```math
\int\int_U 1_B(zu)\,du\,d\kappa(z)
  = |B|\int\Delta(z)^{-1}\,d\kappa(z).
```

A noninvertible $`z`$ gives an infinite inner volume. At finite places one coordinate may be zero or infinitely many may have positive valuation. In either case one can take arbitrarily large preimages by expanding finitely many local balls, paying only for a fixed finite number of negative valuations. The dichotomy in §1 gives the assertion. On the locally finite branch, with the law restricted to that branch throughout, the integral in (9) is exactly $`\mathbb E C`$, possibly infinite.
