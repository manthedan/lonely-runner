# Two empirical fractions

[Results](README.md) · [Primitive vectors](primitive.md)

Use the setting of [Theorem 2](README.md#2-two-tests). We first show why no product of fixed losses over the ranks is necessary.

## 1. The possible exception

Almost surely, along primes tending to infinity we have the following two properties.

1. In each lattice $`L_{i,p}`$ the second successive minimum tends to infinity.
2. For every fixed bound, eventually at most one index in $`J`$ has first minimum of $`L_{i,p}`$ below that bound.

Indeed work conditionally on the ordinary lattices. Two independent vectors in one factor have independent reductions for large enough primes, in the sense of linear independence. A uniform hyperplane contains both with probability $`O(p^{-2})`$ by counting linear forms annihilating their span. In two different factors the probability of containment of two given nonzero vectors is also $`O(p^{-2})`$ by independence. Sum over primes and apply the resulting assertion to the countable set of vector pairs, using finiteness in each bounded ball.

In particular from any sequence of primes one can extract a subsequence on which the first minima tend to infinity at all indices except possibly one. At the possible remaining index of rank $`r\ge3`$ the last minimum satisfies $`l_r=o(p)`$. Indeed the first minimum is bounded below by the shortest length in the fixed ordinary lattice and the second tends to infinity. Use Minkowski's second theorem.

When $`r=2`$, $`1\le t\le2`$ and this index is not old, the [upper estimate (5)](../finite-neighbors/lines.md#1-two-estimates-for-one-factor) gives probability at most $`C(\delta^2+1/p)`$ in (1) with an absolute constant. This gives at most a fixed absolute loss compared with $`b_2(\delta)`$ for all sufficiently small fixed thresholds and large enough $`p`$, by [the Haar estimate (5)](primitive.md#1-the-haar-normalization).

## 2. Expected and actual fractions

For any one $`p`$ condition on the ordinary lattices and the pairs of subspaces at $`p`$ only. At each $`q`$ the conditional success probability is the product of the probabilities in (1) for the indicated tests. Consider these products as functions of the ordinary lattices and hyperplanes at $`p`$ on samples satisfying §1.

In the first range of (3), if no index in $`I`$ is old, all the upper bounds of Theorem 1 apply except for the possible single rank-two loss in §1. In particular the target radius in the unnormalized coordinates does not exceed $`\delta`$. For the other factors the ratios to $`b_i`$ have upper bounds $`1+O_{r_i}(\delta^{r_i})+o_p(1)`$ with $`o_p(1)`$ tending to zero as $`p\to\infty`$ for fixed $`\delta`$. This is uniform in the corresponding $`q`$ by applying the subsequence argument of §1 to any putative sequence of failures. Take $`\delta`$ small enough for the fixed finite tuple that these bounds have product below $`3/2`$ for large $`p`$. This proves the first upper bound on conditional expectations with room to increase the absolute constant $`C_*`$.

If $`i\in I`$ is old, it persists in the second test since $`t<1`$ there. All other first minima tend to infinity along these primes. Thus both the upper bound in the first range, ignoring index $`i`$, and the lower bound in the second range, using its persistence, follow by (2). Again the product ratios for all the other tested indices are between $`2/3`$ and $`3/2`$ in the respective directions when $`\delta`$ is small enough and $`p`$ sufficiently large. These comparisons include empty products.

For each fixed $`p`$ under the stated conditioning the trials at different $`q`$ are independent, even though the conditional probabilities can differ. As in [the empirical estimates in Finite Neighbors](../finite-neighbors/lines.md#2-estimates-on-the-actual-frame-sample), Hoeffding's inequality and the prime number theorem on the fixed relative intervals bound the probability of absolute deviation exceeding $`p^{-1/8}`$ by a summable sequence in $`p`$. Thus the bounds hold almost surely for the empirical fractions with the constants in Theorem 2. The starting primes may depend on the thresholds. We conditioned only for the computation at a fixed $`p`$, without imposing the eventual properties of §1 in the conditional laws.

## 3. The reverse test

Fix $`i`$ and write $`r=r_i`$. Take all the hyperplanes defined, since we need an upper bound. For each primitive vector $`v`$ up to sign in $`\Lambda_i`$ of length below $`\delta`$, put

```math
H_v(q)=1_{\{v\in L_{i,q}\}}.
```

If a short nonzero vector in $`L_{i,q}`$ is a multiple of a primitive vector, either that primitive vector lies in $`L_{i,q}`$ or the multiplier is divisible by $`q`$. Consequently

```math
A_i(q)\le \sum_v H_v(q)
  +1_{\{\lambda_1(\Lambda_i)<\delta/q\}}. \tag{8}
```

For the second term the weighted sum has expectation

```math
O_r\left(\delta^r\sum_q\beta_q/q^r\right)=o_T(1)
```

by (5).

For fixed primitive $`v`$ the indicators are independent over $`q`$ conditionally on the ordinary lattices, each with mean

```math
\frac{q^{r-1}-1}{q^r-1}
  =1/q+O_r(q^{-r}).
```

The sum with weights $`\beta_q`$ therefore has mean $`m_T+o_T(1)`$ and variance $`O(m_T\max_q\beta_q)`$, uniformly in $`v`$. Sum the resulting first absolute moment bounds over vectors, using (5). Hence at fixed $`\delta`$ the right side of (8) after weighting and summation equals $`m_T N_r(\delta)+o_T(1)`$ in $`L^1`$.

After multiplication by $`1_{B_J}`$ and division by $`b_J`$ the contribution of $`m_T(N_r(\delta)-1_{B_i})`$ is $`O_r((\sup_T m_T)\delta^r)`$ in expectation by independence of the lattices and (5). This proves (4). All these estimates apply under the allowed conditioning with the same bounds, proving also the integrated form.
