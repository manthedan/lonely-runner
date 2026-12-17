# Arbitrary index colors and the mean number of sparse hits in Lonely Runner

**AI-assisted research preprint for independent review, 17 December 2026.** At a random time, record how close each speed in an arithmetic progression comes to an integer. Give every progression index a color, for example a bit recording whether that speed was selected. Does seeing all the colored points change the expected number of hits from a separate sparse list?

We prove that the limiting mean stays the same for a progression of multiples of one step. For several progressions with offsets we prove this under explicit conditions on integer relations among the steps and offsets. Colors can vary arbitrarily with the list size. No upper bound on speed is required.

## The count

Take $`N\to\infty`$ and $`W=W_N\subseteq V=V_N`$ finite sets of positive integers with $`|W|\le N`$. Call $`W`$ **progression-sparse** if it meets each generalized arithmetic progression of fixed rank and volume at most $`CN`$ in $`o(N)`$ speeds, uniformly for fixed rank and $`C`$. Such a progression consists of the values

```math
h+\sum_{i=1}^r b_i j_i,\qquad 0\le j_i<H_i,\qquad
\text{volume}=\prod_i H_i,
```

with integral data. Equivalently the additive energy of $`W`$ is $`o(N^3)`$ by [Progressions §1](../progressions/README.md#1-separating-the-speeds).

The least speed in $`V`$ having center $`n/v\bmod 1`$ wins it. Make this assignment **before** applying any error windows and keep it when passing to a sublist. We may take $`V=W`$. For fixed $`K\ge1`$ choose any interval $`I_v\subseteq[-K,K]`$ for each $`v\in W`$. With uniform time, write

```math
\begin{aligned}
  r_v(n)&=\mathbf1_{\{v\ \text{wins } n/v\}},\\
  A_N(t)&=\sum_{v\in W}\sum_{n\in\mathbb Z}
    r_v(n)\mathbf1_{\{N(vt-n)\in I_v\}},\\
  M_N&=\mathbb E A_N=\frac1N\sum_{v\in W}|I_v|\,
    \mathbb E_{n\bmod v}r_v(n).
\end{aligned}
```

For $`I_v=[-1,1]`$ each winning interval contains all the other intervals at its center. For unequal or asymmetric windows the assignment still uses the least speed.

## Observations and results

For example a step $`g`$ and an offset $`h`$ give the points

```math
(j/N,\ N((gj+hk)t+n),\ k),\qquad j,n,k\in\mathbb Z.
```

A color is an arbitrary deterministic function of $`(j,k)`$, independent of the vertical index $`n`$. We can observe rational columns, all their multiples and all congruence levels. With several factors, each array is indexed by its **own** factor's horizontal and layer indices. Joint tests may use all arrays at once. This does not allow a further arbitrary table indexed by tuples from different factors.

Write $`Z`$ for the uncolored lattice observations with levels, and $`\mathcal C`$ for the arrays in a joint weak limit. [Observations](observations.md) gives the precise model, time convention and reduction to continuous tests. The alphabet can be any fixed compact metrizable space. For each factor $`i`$ the integer coefficients $`c_{ij}`$ are its horizontal steps followed by its offsets. The scales $`L_{ij}`$ are reciprocal horizontal basis lengths and $`1`$ for offsets, with $`\prod_j L_{ij}\asymp N`$. Write $`s`$ for the number of factors and $`J`$ for the total number of coefficients.

**Theorem.** Let $`W`$ be progression-sparse. In every joint subsequential limit with $`M_N\to M`$ we have

```math
\boxed{\mathbb E[A\mid Z,\mathcal C]=M}
```

under any of the following hypotheses. In cases 2–4, excluding relations at exponent $`e`$ means that for every fixed $`C>0`$, eventually

```math
\sum_{ij}c_{ij}z_{ij}=0,\qquad z_{ij}\in\mathbb Z,\qquad
|z_{ij}|\le CN^e L_{ij}\quad\Longrightarrow\quad z=0.
```

1. [One step](period.md). The observation is linear of horizontal dimension one, without offsets. Several such steps are allowed if their pairwise ratios have bounded numerators and denominators in lowest terms.
2. [Several factors and offsets](quadratic.md). Exclude relations at $`e=2+\delta`$ for some fixed $`\delta>0`$. If $`s>1`$ assume $`|V|=O(N)`$.
3. [Unrestricted containing lists](lines.md). Exclude relations at $`e=J+s+3`$.
4. [A smaller relation box](wide.md). Exclude relations at $`e=1`$ and assume the common-center condition (C) in that chapter.

Only case 2 with several factors imposes a size bound on $`V`$. Countably many observations follow when the hypotheses hold for every finite collection. Case 1 also gives a stronger projection estimate. Take $`g`$ to be the absolute step or the gcd of a finite family of steps. For fixed $`C>0`$ and positive integer $`m`$, if all $`v\le CNg`$, the conditional mean given the whole phase $`gt\bmod m`$ differs from $`M_N`$ by $`o(1)`$ in $`L^1`$.

## Proof guide and scope

In case 1 we average over all times with the same phase. Two projected intervals can wrap around the circle more than once. We count overlaps on the real line, and handle exact coincidences by a bound for divisors in short logarithmic windows.

In case 2 we average over small changes of the observed phases. The estimate for [displaced pairs](shifts.md) controls the variance from speeds with large reduced ratios. For the remaining pairs, many common frequencies force two centers to agree after a rational translation. The [divisor estimate](divisors.md) makes such partners rare even with only partial information about the translation modulo integers. The analysis of [slower speeds](blockers.md) treats the exceptional directions involving several factors. Cases 3 and 4 have separate Fourier proofs.

The [phase-test example](obstruction.md) explains why continuity under small phase changes alone cannot prove the assertion under the weaker hypotheses of [Progressions](../progressions/README.md). It leaves the question for actual index colors open there. See [Polynomial tests](../polynomial-marks/README.md) for polynomial phases under weaker relation assumptions and [Sparse pairs](../sparse-pairs/README.md) for estimates involving two hits. The result here concerns only the conditional first moment. It gives neither full independence nor a solution of the Lonely Runner Conjecture.

## Finite checks

Run `python3 -IB check.py` from this directory using Python 3.10 or later. The [standard-library checker](check.py) tests finite identities only. It cannot verify the limiting arguments. With assertions enabled the expected output is

```text
projections 5582
projected_overlaps (1000, 780, 768)
local_covariance 1926
translated_cells 49
alignment 92742
blocker_influence 2104
poisson_support 3293
divisor_conditioning (280, 14)
```

The first two groups test inverse branches and projected overlaps. Of 1,000 exact comparisons of an interval sweep with the full determinant sum, 780 have a projected width exceeding one turn and 768 have a positive contribution at an absolute center gap of at least one turn. The next two groups test the common-prime covariance bound locally and after summing over translated determinant intervals with fixed small-prime valuations.

Three more groups check exact translation of centers, prime-power charges for slower speeds by conditional variance and Ramanujan sums, and the frequency restriction in the Poisson formula. The final test uses a law uniform at the required moduli but nonuniform at their lcm. All 280 conditional Bonferroni checks pass, including 14 probabilities that differ from the fully independent model.
