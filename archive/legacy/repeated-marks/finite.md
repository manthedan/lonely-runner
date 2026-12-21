# Finite laws for matches

[Statements](README.md) · [Matches](matches.md) · [Origins](origins.md)

## 1. A rate on a sigma-finite space

Write $`N_B=\#(W\cap B)`$ for a bounded measurable box $`B\subset G`$. The first moment under $`Q`$ is $`|B|`$ by (6). Also the expected ordered factorial pair measure on $`W`$ is at most $`c`$ times product Haar. Indeed after (6) the count of partners of a first point, here meaning other members of $`W`$, is bounded by the count of **all** non-origin points of the first rooted configuration under $`\pi`$. Its mean is $`c`$ times Haar by (3) and the original pair law. Thus

```math
\int N_B^2\,dQ\le |B|+c |B|^2. \tag{7}
```

Let $`P_0`$ be orthogonal projection in $`L^2(Q)`$ onto the translation-invariant functions. There is a nonnegative $`\Theta\in L^2(Q)`$ such that $`P_0 N_B=|B|\Theta`$ for each box. Indeed for any translation-invariant $`g\in L^2(Q)`$, weighting the mean count by $`g`$ gives a translation-invariant measure finite on compact sets by (7), treating its positive and negative parts separately for real $`g`$. This proves the assertion by testing against all such $`g`$. Nonnegativity follows by testing against the negative part of $`\Theta`$. Rational dilations preserve volume and the invariant subspace, so also preserve $`\Theta`$.

We show that $`W`$ is a singleton almost everywhere on $`Z=\{\Theta=0\}`$. Indeed the ordered factorial pair measure there has bounded density by the preceding bound. Translation invariance reduces that density to a function of the displacement. By [one-variable dilation ergodicity](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) and symmetry under swapping, the function is constant, say $`b`$. Take $`B`$ of volume one. Then for every $`g\in G`$,

```math
\int 1_Z N_B\,(N_B\circ T_g)\,dQ\ge b.
```

Average over an increasing Følner sequence such as $`[-n,n]\times(n!)^{-1}K`$. These averages of $`N_B\circ T_g`$ converge in $`L^2(Q)`$ to $`\Theta`$. This is the Hilbert space mean ergodic theorem, also seen by testing the averaging operators on invariant vectors and differences of translates whose linear span together is dense. Hence $`b=0`$. Exhausting the space by boxes proves the claim.

## 2. Using the two ratios

Restrict $`Q`$ to each $`\{\Theta>1/n\}`$ of positive measure and normalize to a probability. These sets are invariant modulo null sets and of finite measure by square integrability. The projected probability on the first configuration has a density relative to $`P`$ by [Matches §3](matches.md#3-inverting-the-rooted-law). This density is affine invariant. Thus the original marked first and product pair intensities still hold there, by [Pair Criteria §1](../pair-criteria/observations.md#1-mark-rates-and-invariant-data), or by truncating the density and applying that result.

Give each point of the first configuration an extra mark indicating membership of $`W`$ and for a member also its partner's mark. Condition on the affine-invariant field of the joint law. By the same conditional intensity calculation, the resulting process on $`W`$ has marked first and product pair intensities with its own rate. It is locally finite as a subset of the first process. Its rate is positive almost surely, since rate zero would imply no points by exhaustion.

On this process compare the identity coordinates with the partner differences $`C_{xy}`$. The differences on the complete graph on $`W`$ are additive, unchanged by translations and multiplied by $`q`$ under dilation by $`q`$. They give forward maps for the real and finite places by [Point Charts, Theorem 1](../point-charts/README.md#1-differences-on-points), keeping only the places in $`S`$ for the comparison. Equivalently apply the assignment version of [Chart Rigidity, Theorem 1](../chart-rigidity/README.md#1-comparing-two-systems) directly. Use $`a`$ on the first pair of marks for the first ratio, and the same $`a`$ on the partners' marks for the second ratio. Exclude predictions with a coordinate zero or one, since distinct points have distinct local positions in both configurations by their pair laws and (3). One can replace such predictions arbitrarily by admissible ones for applying the theorem.

Thus almost surely, if **one** ordered triple of matches satisfies (2) on both sides, then for every $`v\in S`$ there is a scalar $`\lambda_v\ne0`$ such that

```math
C_{xy,v}=\lambda_v(y_v-x_v)\qquad(x,y\in W). \tag{8}
```

This assertion holds under $`Q`$ by the countable restrictions and §1. It is unaffected by translation, so holds also under $`\pi`$ by (6), testing first points in a unit box.
