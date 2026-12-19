# Grids with short index sets

[Main results and proof index](README.md)

Use the $`\xi>0`$ in the [large-step application](../high-steps/covering.md), with its fixed polynomial normalization. We prove Theorem 2.

## 1. Unweighted conclusion

We first show that on every subsequence there is a further subsequence with some $`g[N^{2+o(1)}]`$ containing $`\gg N`$ labels. Suppose otherwise on a sequence. Omit the $`o(N)`$ unassigned labels at a cost $`o(1)`$ in miss probability and apply the [polynomial-height extraction](../fixed-height/README.md). Divide by the common divisor $`G`$ of the extracted list. Each assigned label $`a j`$ becomes

```math
\frac{a}{\gcd(a,G)}
\cdot\frac{j}{G/\gcd(a,G)}.
```

The new index is integral and no larger than the old one. Combine equal steps. Thus (2) persists, with polynomially bounded labels, and any grid obtained here scales back to the original list.

No grid of length $`O(N)`$ carries a positive proportion, by the assumption on the sequence. Use [pair pruning](../scale-mass/README.md) as in [the large-step proof](../high-steps/covering.md#1-sublists-and-pair-pruning) to keep an almost cover satisfying (7), the weak pair bound in [Arbitrary heights](arbitrary.md#2-sparse-and-structural-lists). This last list is the one used for the next election. There is no claim that its winning means agree with those of a larger list.

At radius $`1/N`$ write $`X_v`$ for the winning indicator in this list, $`X=\sum X_v`$, $`m_v=\mathbb E X_v`$, $`m=\sum m_v`$. For $`X\ge3`$ give every ordered triple of distinct winners the score $`\min(1,(13/2)/(X-2))`$. Use zero otherwise. Let $`\mu`$ be the expected score and $`\pi`$ the product of the single means $`m_v`$.

The [capped lower bound](../high-steps/covering.md#1-sublists-and-pair-pruning) gives total mass at least $`m^3+8/17-o(1)`$ for $`\mu`$, whereas $`\pi`$ has total mass $`m^3`$. The completion cap $`13/2`$ gives the pair and uniform integrability requirements of [the transfer proposition](transfer.md).

For each fixed $`0<\delta<1/100`$ the [large triple estimate](../high-steps/covering.md#2-large-triples-on-arbitrary-rectangles) gives

```math
\mu(A\cap\{D>N^{2+2\delta}\})\le\pi(A)+o_\delta(1)
```

uniformly on rectangles $`A`$. The proof there needs the largest assigned group to have $`o(N)`$ labels. For $`\rho>0`$ this follows from (2), and at $`\rho=0`$ any positive proportion in one group already contradicts our assumption on the sequence. The proof uses $`\delta`$ fixed and small. Its further comparison with the target exponent in that article takes place only after this estimate. We may take $`\delta`$ to zero sufficiently slowly to obtain the second line of (4) for one $`L_N=N^{2+o(1)}`$.

For the first line use [the private estimate for winner means](../high-steps/covering.md#3-rectangles-defined-by-divisibility). This time the reference means are elected, so inside a rectangle the same election is retained. With $`D_N`$ as in [the simultaneous projection](../projected-hits/cuts.md) take $`M_N=D_N^2`$, $`G_0=G'/\gcd(G',D_N)`$ for a tested divisor $`G'`$. For inside labels divisible by $`G'`$ the masks use $`\gcd(n,v/G_0)`$ in place of $`\gcd(n,v)`$ at vanishing total cost in probability, by the cited estimate.

The outside labels fail divisibility by $`G_0/\gcd(G_0,D_N)=G'/\gcd(G',M_N)`$. Hence the clipped inside pair count using the modified masks can be tested against the outside count. Restoring the original masks on this bounded test uses the small probability of changes, and the original expected distinct-label pair count is bounded by the product of original means plus $`o(1)`$ by (7) and the marked pair estimate. This gives the required private comparison, without changing the single means.

All hypotheses of the transfer proposition now hold at $`b=2`$. Its conclusion contradicts the chosen sequence. This proves the unweighted assertion on a further subsequence.

## 2. Original winners

Start again on any subsequence and take a weak limit $`\nu`$ on $`[0,1]`$ of

```math
\frac1N\sum_{v\in V}\delta_{\omega_v}
```

with the original elections. Choose $`\tau_N\downarrow0`$ sufficiently slowly that the normalized number of labels with $`\omega_v<\tau_N`$ tends to $`\nu(\{0\})`$. Indeed use successively smaller positive continuity points. Remove these labels at a cost at most $`2\tau_N`$ in miss probability. The remaining list is an almost cover with the same assignment bounds. Moreover

```math
\lim_{r\downarrow0}\limsup_N
  \frac1N\#\{v:\tau_N\le\omega_v\le r\}=0
```

by the upper bound on closed sets under weak convergence.

Apply §1 to this remaining list. On a further subsequence the resulting grid contains at least $`c_1 N`$ surviving labels for a fixed $`c_1>0`$. Taking $`r`$ small enough above leaves at least $`c_1N/2`$ labels there with $`\omega_v>r`$. This gives (3) on that subsequence, with the original elections.

## 3. Fixed margins

For a fixed $`\epsilon>0`$, if the final uniform assertion of Theorem 2 fails, take $`c=1/j`$ for successive large integers $`j`$ and counterexamples at increasing $`N`$. They give an almost cover satisfying the limiting assignment hypotheses. On the subsequence given by §2 the resulting grids are eventually of length at most $`N^{2+\epsilon}`$ and the fixed lower bounds there exceed $`1/j`$, a contradiction. This argument uses the fixed $`\epsilon`$. The exponent $`2+o(1)`$ in (3) is asserted on a further subsequence.
