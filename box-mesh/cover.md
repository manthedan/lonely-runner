# Excluding almost coverage

[Theorems](README.md) · [General criterion](../raw-common/README.md#1-criterion)

Suppose instead that the miss probability tends to zero on a subsequence. We may remove the $`o(N)`$ exceptions by the union bound and divide out a common factor by invariance of uniform time. Write the list as a disjoint union $`W\sqcup P`$ of a sparse list and a selection in the bounded integral box. Sublists inherit the coordinate and sparsity conditions.

## 1. The list reduction

We use the [criterion with a raw sparse mean](../raw-common/README.md#1-criterion). We verify the presentation hypotheses in [the polynomial reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). Pass to a minimal almost-covering prefix in order of increasing speed, keeping the parameter $`N`$ unchanged. We use $`W,P`$ also for the resulting parts, with converging size ratios after passage to subsequences.

If $`P`$ has zero limiting size ratio, omit it at cost $`o(1)`$. Otherwise retain its one two-dimensional presentation, with horizontal lattice of sides $`1/L_i`$, speed functional $`(s_i L_i)_i`$ and no offsets, as in [the presentation construction](../progressions/bases.md#1-presentations). The sides tend to zero, the covolume is $`1/N`$ and no fixed enlargement has a nonzero horizontal relation since the primitive kernel vector has scaled length $`\asymp H`$. Fixed enlargements have polynomial speed bounds. This gives the required decomposition directly. No one-dimensional class is used. The structural laws allow arbitrary selections of labels.

All but $`o(N^2)`$ pairs have reduced height greater than $`J N`$, for any fixed $`J`$. Indeed, after restricting to $`c NH\le v\le C NH`$ with fixed $`0<c<C`$, this follows from the pair gcd count in [the preliminary restrictions](transfer.md#1-preliminary-restrictions). Let the omitted mass decrease to zero by tightness. Thus no further pruning is necessary. In particular there are $`o(N)`$ labels on every grid of length $`J N`$, uniformly in the step. Otherwise all pairs in the intersection would have reduced height at most $`J N`$.

In applying the score bounds the same type of restriction to comparable speeds is available for any fixed full enlargement of the integral box, keeping its positive labels. Its speeds are $`O(NH)`$, and the labels below $`c NH`$ cost $`O(c)N+o(N)`$ by the area of a strip in the scaled box and the shrinking mesh. This remains true in fixed integral dilations of the sparse list by tightness. Omissions of $`\eta N`$ labels in a score with fixed cap cost $`O(\eta)`$, since any two labels have probability $`O(1/N^2)`$ of hits at distinct centers in fixed bounded error intervals. For arbitrary label sizes this last bound follows as in [the same pair count](transfer.md#1-preliminary-restrictions) using the larger of the two speeds in place of $`NH`$ for both the displacement range and the interval length.

## 2. The two inputs

For the sparse input of the criterion take any centered intervals of radii $`a_v\in[0,1]`$ in the scaled error coordinates. Count hits $`x`$ on the least-speed winners of $`W`$. At $`x\ge3`$ assign score $`\min(1,k/(x-2))`$ to each ordered triple of distinct winners, for any fixed integer $`k\ge1`$. This has cap $`k`$. Theorem 1 on three copies of $`W`$ gives

```math
\mathbb E\big[(x)_2\min(k,(x-2)_+)\big]
  \le \left(\frac2N\sum_{v\in W}a_v\right)^3+o(1).
```

The comparison is with the raw mean including centers lost in the election. Section 1 justifies using the theorem first on fixed speed ranges with the original winner masks. This gives [the second input](../raw-common/README.md#1-criterion), including all required shortenings.

For the mixed input use the [passage from scores to structural selections](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection) with the substitutions for polynomial height in [the reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). We spell out the comparison supplied here. Take two sparse roles with the original election and a selected raw structural count $`C_U`$ in any fixed enlarged box, using arbitrary bounded error intervals. In a limiting law let $`Y`$ count the ordered sparse pairs at distinct centers, with $`m_1,m_2`$ the two limiting sparse single means. Then

```math
\mathbb E[Y C_U]\le m_1m_2\,\mathbb E C_U.
```

Indeed impose fixed cutoffs on the enclosing sparse winner count and full raw box count, then omit coincidences between sparse and structural centers by [the coincidence estimate](../progressions/coincidence.md). The remaining unit scores meet the pair cap. Use Theorem 2 with the winning masks on the first two roles, taking comparable speed ranges as in §1. At each fixed cutoff the count products are bounded, so pass to the joint limit and then remove the cutoffs by monotone convergence. The single means have the stated limits by the sparse second moment bound and the full lattice window intensity, as in the cited argument.

Use both a selection and its complement in a full window with common interval. Their sum has equality since the full window is measurable in the ordinary observation and the conditional sparse pair mean is $`m_1m_2`$ by [the substitution lemma](../free-colors/README.md#1-substitution-lemma). Hence each selection has equality. The cited passage uses interval rounding on sublists and also the test $`b\mid n`$ for the structural numerator with $`b`$ fixed. For that test divide time by $`b`$, dividing the structural error interval by $`b`$ and multiplying the entire sparse list by $`b`$. This preserves the sparse masks, energy bound and rational coordinate conditions. Time modulo $`N!`$ gives uniform time modulo one after this change. Thus [the structural winner argument](../step-separation/moments.md#3-structural-winners) gives exactly [the first input](../raw-common/README.md#1-criterion).

## 3. Conclusion

By the criterion there is an almost-covering sublist on one grid of length $`N H_N`$ for every prescribed $`H_N\to\infty`$. But the uniform $`o(N)`$ assertion of §1 holds also for some sufficiently slowly growing $`H_N`$, by diagonal choice. A sublist of that size has hit probability $`o(1)`$ by the union bound. This contradiction proves the corollary.
