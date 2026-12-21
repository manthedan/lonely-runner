# A symmetric three-point measure with no finite-pole slopes

[Statement and proof index](README.md)

This is a warning about moment comparisons. The construction gives a measure on triples satisfying several natural invariances and local pair bounds. It is not asserted to come from a point process. It does not give a speed list or a counterexample to a covering theorem.

Use $`G`$ as in [the normalization argument](palm.md). Write the three points in the form $`x,x+d,x+e`$. We construct a nonzero locally finite measure

```math
dx\,m_\infty(dd_\infty,de_\infty)\prod_p m_p(dd_p,de_p)
```

with the following properties.

* It is invariant under all simultaneous translations, positive rational dilations and permutations.
* In a compact window the projection onto any pair is absolutely continuous with square-integrable density relative to product Haar measure.
* Almost every triple has $`e/d`$ outside the adèles, and likewise for every permutation. Yet the failures of agreement at primes at which one pair coincides have density zero in the harmonic prime count.

## 1. The factors

At infinity use the sum over the six permutations of the image of Lebesgue measure on a variable $`t`$ by $`(d_\infty,e_\infty)=(t,2t)`$, including the corresponding change of anchor. This is homogeneous of degree one. Locally all three pair projections in the real coordinate have bounded densities.

Choose numbers $`0<\alpha_p\le1`$ with

```math
\sum_p\alpha_p/p=\infty,\qquad
\sum_p\alpha_p^2/p<\infty,\qquad \alpha_p\to0.
```

For instance partition the primes after 2 into successive finite blocks with reciprocal sums between one and two, and use $`\alpha_p=1/j`$ on block $`j`$. Put $`\alpha_2=2/3`$.

On $`(D,E)\in\mathbb Z_p^2`$ with at least one unit, give probability $`\alpha_p/p`$ to each of the three cases where exactly one of $`D,E,D-E`$ vanishes modulo $`p`$. Give the remaining probability to all three being units. It is zero at 2 as needed. Within each case of positive probability use normalized Haar restriction. Denote this permutation-invariant probability by $`P_p`$. The changes of anchor are integral invertible linear maps on the differences. Form

```math
m_p=(1-1/p)\sum_{k\in\mathbb Z}p^{-k}
(p^k\cdot)_*P_p.
```

It has mass one on $`\mathbb Z_p^2`$, is invariant under simultaneous multiplication by local units and satisfies $`m_p(pA)=p^{-1}m_p(A)`$. The restricted product thus exists by the compact denominator exhaustions. The factor at infinity and the product formula give the dilation invariance, and the symmetry of the difference measures gives permutation invariance after translating the anchor. Local finiteness follows from the same compact exhaustions.

## 2. Pair projections

On $`\mathbb Z_p^2`$ the variable $`k`$ is geometric with probabilities $`(1-1/p)p^{-k}`$, $`k\ge0`$. The valuation of $`D`$ is zero except in the first exceptional case of probability $`\alpha_p/p`$, where it is one plus an independent geometric variable of the same law. Multiplication by units preserves every case. Consequently the density of $`d_p=p^kD`$ relative to Haar probability on $`\mathbb Z_p`$ is

```math
g_p(j)=1+\frac{\alpha_p}p\big((p-1)j-1\big),
  \qquad j=\nu_p(d_p).
```

Its mean is one and its variance is $`\alpha_p^2/p`$, since a geometric valuation has variance $`p/(p-1)^2`$. Products of these densities over finite sets of primes are bounded in $`L^2`$ and converge there by the independent-coordinate martingale argument. This gives absolute continuity with an $`L^2`$ density on the full integer window. General compact windows follow by dilation and restriction. The assertion for each pair follows by symmetry.

## 3. Infinitely many poles

On the integer window the cases at different primes are independent. The case $`D`$ divisible by $`p`$ and $`E`$ a unit has probability $`\alpha_p/p`$ and makes $`e_p/d_p`$ nonintegral. It occurs infinitely often almost surely. The same statement holds after any permutation. On the other hand up to primes $`P`$ the expected number of such exceptions is $`o(\sum_{p\le P}1/p)`$, by $`\alpha_p\to0`$, and their variance is no larger than their mean. The common-divisibility case $`k\ge1`$ has probability exactly $`1/p`$. Both assertions give the corresponding density statement in probability. They also hold almost surely by taking cutoffs of reciprocal sum $`j^2+o(1)`$ and squeezing by monotonicity. These properties extend by compact exhaustion.

On the three-point unit window one can even retain a positive finite mass with pair projections bounded by fixed multiples of product Haar. Restrict to the subset on which all three pair densities there are below a large fixed threshold. The lost mass tends to zero by absolute continuity. Such a truncation only models a local pair cap. It need not be dilation invariant.

This example has a discrete set of real shapes. By §4 of the normalization argument no stationary process with the exact pair law can realize these shapes with nonadelic ratios. The example therefore separates a limit on three-point measures from an actual process. One may also average the construction over real ratios in a fixed smooth compact interval away from zero and one.
