# Commuting affine permutations and mixing on three grids

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We extend [three-grid mixing at the square-root threshold](../grid-lifts/README.md) through the exponent $`2/3`$. The key estimate bounds a signed Fourier sum simultaneously on the lifts of one circle coordinate. The proof completes a smooth sum in a multiplier variable. Its operators form a commuting family of affine permutations. The restriction to a subgroup can be computed in the same basis for every multiplier difference. This permits an average of the prime-power discriminant loss over a planar lattice.

## 1. Product upper bound

Use the marked hits, scores and disjoint products of [Grid fibers §1](../grid-fibers/README.md#1-marked-hits). In particular the score is bounded by the product of decreasing marks, requires three distinct centers and has a fixed cap at every pair of positions. Require uniform integrability of the total score when using unrestricted common factors. For each of $`N^{o(1)}`$ disjoint products $`U_1\times U_2\times U_3`$ suppose

```math
\begin{gathered}
U_i\subseteq G a_i[1,N^{1+o(1)}],\qquad N^\delta\le H\le N^{2/3+o(1)},\\
a_i\le H N^{o(1)},\qquad
(a_i,a_j)=N^{o(1)}\quad(i\ne j),\qquad
\text{at least two }a_i\ge H N^{-o(1)}.
\end{gathered}
```

Here $`\delta>0`$ is fixed, $`G,a_i`$ are positive integers and all subpower bounds are uniform. The data including $`H`$ can vary across products. There is no upper bound on $`G`$.

**Theorem.** With $`\mu`$ denoting the single means in the cited result, the expected total score on these products is

```math
\le\sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

If all $`G=1`$ throughout then no uniform integrability hypothesis is needed.

Use [Grid lifts, Hits](../grid-lifts/hits.md) with our [tensor formula](tensor.md#1-formula), shrinking $`\delta`$ so $`0<\delta<.1`$ and taking the same window of primes $`N^\gamma\le\pi\le N^{\gamma'}`$ for all products, with $`0<\gamma<\gamma'<\delta/10^7`$. In §2 there the normalized pair height $`R`$ is now $`\gtrsim N^\delta`$ since one of the two steps is large. This suffices for the deficit bound as $`N^{2\gamma'}/R=o(1)`$. The changes to steps in the common-factor preparation and the mask expansion cost only subpowers, so we may apply the formula with $`\delta/2`$. All other parts of that proof, including projection with the prime weight, are unchanged. This gives the stated bound by taking $`\gamma`$ to zero after the upper limit in $`N`$.

## 2. Proof guide

1. [Characters](characters.md) bounds the complete sums and proves the simultaneous estimate. The prime-field input is the Weil bound. For higher prime powers we give the stationary phase argument including the losses from repeated roots.
2. [Short](short.md) applies the estimate at $`d=H N^{o(1)}`$ and multiplier length $`M=H N^{-p+o(1)}`$ for small fixed $`p>0`$. A large mean across $`d`$ lifts of $`x`$ forces $`x`$ close to a fraction $`c/q`$ with $`q\lesssim M/\sqrt d`$. The integrated rational estimates rule out these concentrations. Together with [Grid lifts, Transfer](../grid-lifts/transfer.md) this yields the signed prime estimate.
3. [Tensor](tensor.md) uses that estimate for three residuals. For two distinct central preimages, a count of distinct projected fractions gives the required saving, including when the small step is bounded. Three central terms are controlled by choosing which of two unequal pairs to count.

## 3. Finite checks

Run `python3 -IB check.py` here. The exact checks cover the group action and stationary phase identities, the simultaneous subgroup parameters, polynomial congruences and the overlap count. They supplement the proof.
