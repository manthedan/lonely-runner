# A line through a residual point has at most one candidate

[Results](README.md) · [Single phase tests](lines.md)

Use $`Y`$ for the recurring points and $`Z`$ for the residual ones. We give the full [line theorem](README.md#1-lines) independently of the phase arguments. The proof uses the uniqueness argument in [Weyl, §3](../prime-weyl/mixed.md#3-uniqueness-of-the-carrier-site).

## 1. Sampling from the conditional intensity

On the full extension with real Kronecker factor $`\mathcal K`$ take the measures on positions

```math
\Theta_Y=\mathbb E[Y\mid\mathcal K],\qquad
\Theta_Z=\mathbb E[Z\mid\mathcal K]=c_Z\,dg,\qquad
\Theta=\Theta_Y+\Theta_Z.
```

By the [conditional intensity identities](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor), $`c_Z`$ is bounded by the original rate $`c`$, and $`\Theta_Y`$ is purely atomic with atoms of mass in $`(0,1]`$. These are the candidate positions and they include all actual recurring positions. All the measures are equivariant under translations and positive rational dilations.

Keep $`Z`$. At each candidate position place a point independently with probability the mass of that atom, conditional on the entire original sample. Denote the resulting new list by $`Y^*`$. This construction on a countable set preserves the symmetries and gives locally finite counts almost surely by the first moment. Residual points are disjoint from the candidates by the diffuse conditional intensity.
Off the diagonal,

```math
\mathbb E[\Theta\otimes\Theta]=c^2\,dg\,dh
```

by [the white covariance formula (6)](../prime-pairwise/recurrent.md#2-the-extended-setting). Also $`\mathbb E[Z\otimes Z]=\mathbb E[\Theta_Z\otimes\Theta_Z]`$ off the diagonal. Indeed conditional on the invariant component rate $`c_Z`$, the factorial measure of $`Z`$ is dominated by the full pair law and has the affine symmetries. Its density is constant by [the invariant function argument](../prime-layers/change.md#1-pair-measure), with value $`c_Z^2`$ by broad real averages. More explicitly one may first restrict by each invariant rate event, obtaining a constant density by domination. The squared counts divided by the squared window length are uniformly integrable along growing windows by domination by the full counts, whose normalized squares converge in mean by product pairs. This identifies the constant by real ergodic averaging.

The mixed terms for $`Y^*,Z`$ are $`\mathbb E[\Theta_Y\otimes\Theta_Z]`$ and its transpose. The factorial measure of $`Y^*`$ is $`\mathbb E[\Theta_Y\otimes\Theta_Y]`$ off the diagonal by independence. Consequently $`Y^*+Z`$ has product factorial pairs at rate $`c`$ and distinct real times almost surely.
## 2. Returning to the whole list

Apply [the line theorem for product pairs](../ratio-root/README.md#1-the-stationary-model) to this new process. Almost surely the pair and triple agreement rules, including the finite or full alternative, hold also on $`Z`$ with **all** candidates included. Indeed every finite choice from the countable list of candidates has positive conditional probability of being simultaneously present in $`Y^*`$. Any violation for a pair or triple would therefore persist with positive probability in the new process. The same applies to distinctness of times. These agreement rules give the line construction by the same equivalence relation, even when the enlarged countable list need not be locally finite. For example a point belongs to the line of a pair exactly when it agrees at all but a vanishing proportion of their agreement primes, with the pair itself included. Thus any finite subset of the line shares this full proportion.

Finally the expected measure of triples consisting of a residual point and two different candidates of mass at least $`\delta>0`$ is bounded by $`c^3\delta^{-2}`$ times product Haar. Indeed the candidate list is $`\mathcal K`$-measurable, its pair measure is bounded using $`\delta^{-2}\mathbb E[\Theta\otimes\Theta]`$ off the diagonal, and the residual conditional intensity is bounded by $`c\,dg`$. Three independent Haar positions in a bounded ordinary window agree modulo $`p`$ with probability $`p^{-2}`$, summable over primes. Hence no such triple shares infinitely many agreement primes. Exhausting thresholds and windows proves Theorem 1.
