# Selecting the multipliers

[Main theorem](README.md) · [Preliminaries](preliminaries.md) · [Transport](transport.md)

## 1. Blocks and election stability

Let $`h`$ tend to infinity through the positive integers. Take the finite pool $`\mathcal P`$ of primes satisfying

```math
\lfloor\sqrt h\rfloor\le\log\log p<h,\qquad
H=\sum_{p\in\mathcal P}\frac1p=h+o(h).
```

Use natural logarithms here. The harmonic estimate and a constant upper bound on the reciprocal sum in each unit block of $`\log\log p`$ follow from the prime number theorem, or Mertens' estimate. Each $`h`$ is fixed while taking the list limit. In particular the least pool prime $`P_0`$ eventually exceeds $`\exp(C H)`$ for every fixed $`C`$ as $`h`$ grows.

Write $`r_v(n)`$ for the original election mask. The test is periodic modulo $`v`$ and nonincreasing under divisibility of the gcd. Define

```math
\delta_{p,N}=\frac1N\sum_v\mathbb E_n\big[r_v(n)-r_v(p n)\big],
```

with $`n`$ a uniform profinite integer. Take limits $`\delta_p`$ at each prime after extraction. Then

```math
\sum_p\delta_p^2/(p-1)\le1. \tag{3}
```

Indeed use the orthogonal mean-zero functions $`1-p1_{\{p\mid n\}}`$ against $`N^{-1}\sum_v r_v(n)`$ in Bessel's inequality. These functions have squared norms $`p-1`$.

On each fixed band of $`J`$ consecutive unit blocks in the pool, select primes independently with probabilities $`3/(p+3)`$. Let $`b`$ be their product. We claim

```math
\frac1N\sum_v\mathbb E_{n,b}[r_v(n)-r_v(b n)]=o(1) \tag{4}
```

in successive upper limit, uniformly over the bands for fixed $`J`$. The density relative to Haar after any initial segment of this multiplication has squared norm at most

```math
\prod_{p\text{ in band}}\left(1+(p-1)(3/(p+3))^2\right)=O_J(1).
```

This follows by independence, since forcing multiplication by $`p`$ gives density $`p1_{\{p\mid n\}}`$ at $`p`$. Telescope (4) one prime at a time and apply Cauchy–Schwarz to each step. The upper limit at fixed pool is bounded by a constant depending on $`J`$ times $`\sum_{p\text{ in band}}\sqrt{\delta_p}/p`$. This tends to zero by (3), Hölder and the bounded reciprocal sum.

## 2. Product weights at a source circuit

Take radius $`s`$ as in [the preliminaries](preliminaries.md). Use ordered elected quadruples forming a circuit there, retaining only configurations on which the elected count is bounded by a fixed constant $`L`$ chosen so these quadruples have positive expected count in the limit. Write $`\int_s`$ for integration over time with summation over these ordered quadruples at this cutoff. Write $`A`$ for the first two hits and $`B`$ for the last two, with pair displacements $`D_A,D_B`$. The finite circuit test is the threshold from the preliminaries.

At each prime record the first $`\lceil p\rceil`$ most populated valuation levels of speeds, breaking ties by increasing level. A prime in the pool is allowed at this quadruple when the minimum valuation among its four speeds is on this list, is attained in each pair, and no numerator whose speed is divisible by the prime is itself divisible by it. Write $`\mathcal G`$ for the allowed primes.

Except on $`\int_s`$-mass $`o(1)`$ each unordered circuit has, among its orderings, one with

```math
\sum_{p\in\mathcal G}1/p\ge(2/3-\eta)H,
  \qquad \eta=1/1000. \tag{5}
```

Indeed the probability of a unique minimum on a circuit tends to zero with $`p`$ in the successive limits, by [the deterministic cut argument](../panel-four/levels.md#1-ties-and-circuits). A tie outside the designated levels costs $`O_s(1/p)`$ by the pair bound, and the excluded numerators cost $`O_s(1/p)`$ by raw counting. The cutoff allows these estimates in the circuit sum. By averaging and Markov, the total weight of bad primes is $`o(H)`$ in probability there. When the minimum is tied, at least two of the three pairings separate two minima. This proves (5).

For a nonzero integer $`d`$ write $`\Omega(d)=\sum_{p\in\mathcal P}\nu_p(d)`$, counting multiplicities, and let $`\tau_{\le u}(d)`$ denote the number of its positive divisors at most $`u`$. We impose the following additional source tests.

1. $`\Omega(D_A)\ge (1-\eta)H`$.
2. For every $`u\ge1`$ we have $`\tau_{\le u}(D_B)\le e^{\eta H}u^{\epsilon}`$.
3. No three of the four occurrences have all three pair displacements divisible by a pool prime $`p`$ with the minimum of the **three** valuations on the designated list at $`p`$.

Each costs $`o(1)`$ in the successive upper limit. For the first test use the second pair estimate in [§3 of the preliminaries](preliminaries.md#3-pair-and-triple-displacements) on the number of distinct pool prime divisors, of Haar mean $`H`$ and variance at most $`H`$. For the second, the first pair estimate there bounds the expected sum of $`\tau_{\le u}`$ by $`O_s(1+\log u)`$. Use dyadic $`u`$ and Markov, absorbing a fixed factor when rounding. The third test follows by summing the triple estimate there. In all three tests the cutoff $`L`$ gives bounded completion costs.

## 3. Reconstructing labels after a short part of a multiplication

Let $`z=\sqrt3`$. At each source quadruple choose a squarefree $`k`$ from subsets of $`\mathcal G`$ with weights

```math
\frac{z^{2\omega(k)}}{k},\qquad
\omega(k)=\#\{p:p\mid k\}.
```

The normalizing sum is $`\prod_{p\in\mathcal G}(1+3/p)`$. Under these probabilities the primes are independent with the same probabilities as in §1 on $`\mathcal G`$ and zero elsewhere.

Choose a sufficiently large constant $`M`$ and then a sufficiently large constant $`J`$, both fixed. Require the following conditions on $`k`$.

* At most $`M`$ of its prime factors belong to each unit block.
* In every band of $`J`$ successive blocks, with $`b`$ the part of $`k`$ in that band, all four source labels satisfy $`r_v(b n)=1`$.

We include bands meeting the ends of the pool, intersecting with the pool. Except on $`\int_s`$-mass $`o(1)`$, the normalized probability of passing both conditions is at least $`e^{-\eta H}`$. To see this, the probability of failing the first condition on one block is uniformly small for $`M`$ large by the bounded mean. Fix $`M`$ so the product of the corresponding success probabilities is at least $`e^{-\eta H/2}`$.

For the second condition, restricting the available primes can only help by monotonicity. By (4) and raw counting, at each band the integral of its failure probability is $`o(1)`$ uniformly, since each source occurrence counted has its original winning mask one, the error interval is bounded and the other three slots have bounded multiplicity at cutoff $`L`$. The sum over all bands is thus $`o(H)`$ in probability at the source. Every single band has success probability bounded below by a positive constant depending only on $`J`$, using the event of choosing no primes there. Thus the product of these probabilities is at least $`e^{-\eta H/2}`$ except on negligible mass. All success events are decreasing in the independently selected prime bits, so the joint probability is at least the product. This last positive correlation follows by conditioning on one bit at a time and using the nonnegative covariance of two monotone functions of one bit.

Recall $`\epsilon=\delta/20`$ from the preliminaries. Choose $`J`$ so that any divisor $`r`$ of an admissible $`k`$, when $`t\le r<2t`$, has a splitting

```math
r=r_- r_+,\qquad r_-\le (2t)^{\epsilon},
  \qquad r_v(r_+ n)=1 \tag{6}
```

for all four source hits. Indeed use the band of $`J`$ consecutive blocks ending with the block of $`\log\log(2t)`$ for $`r_+`$. By the bound of $`M`$ primes per block, summing a geometric series gives $`\log r_-\le C M e^{-J}\log(2t)`$. Use the second condition and monotonicity for the masks. Take both factors one when $`r=1`$.

## 4. Total mass

Call a source and multiplier admissible if they meet (5), all three additional source tests, and both conditions in §3. Write

```math
E_h=\int_s\sum_{k\ {\mathrm{admissible}}}
z^{2\omega(k)}/k.
```

We use the notation at finite size, taking a further limit for each fixed pool if needed. By (5), §§2–3 and $`\sum_{p\ge P_0}p^{-2}=o(1)`$,

```math
\liminf_N E_h\gg \exp((2-4\eta)H). \tag{7}
```

The implicit constant is independent of $`h`$. Admissible $`k`$ have $`\omega(k)\le Mh`$ and $`\log k\ll_M e^h`$ by the block bound. Thus they belong to at most $`\exp(H+o(H))`$ dyadic ranges $`K\le k<2K`$ with $`K`$ a power of two.
