# The interval obstruction

[Main results and proof index](README.md)

Take $`V`$ any translate of $`\{1,\ldots,N\}`$ allowed by the height cutoff in [the sampling theorem](README.md), with every selecting weight equal to one. Let $`P`$ be an integer in the theorem's range. Use all reduced fractions $`a/p`$ with $`1\le a\le p\le P`$ and $`p\ge P/32`$. There are $`\gg P^2`$ such fractions. Indeed the number of noncoprime pairs in $`[1,P]^2`$ is at most

```math
P^2\sum_{k\ge2} k^{-2}\le 3P^2/4
```

by separating the first term and integrating. Take the half with $`a\le p`$ and discard small denominators.

Use the arcs $`|t-a/p|\le 1/(20NP)`$, which are disjoint by rational spacing. They have total length $`\gg P/N`$ and satisfy $`|F_p(pt)|>1/2`$, by removing the translation phase. For each such $`t`$ and all $`m\le P`$, the sample $`mt`$ is within $`1/(20N)`$ of a rational of denominator at most $`P`$. Take $`f`$ to be the indicator of the union of these latter arcs, so that $`\|f\|_2^2\ll P^2/N`$.

On the row $`p,t`$ the denominator restriction in (2) removes at most

```math
\sum_{\substack{d\mid p\\d<N^\eta}}\frac{P d}p
  \le N^{\eta+o(1)}
```

terms. Choose $`P`$ at the upper end of the allowed range so that this is $`o(P)`$. The left side in (1), with all admissible entries used, stays $`\gg P^2/N`$ after deletion of any set of measure $`o(P/N)`$. This rules out a saving factor tending to zero without a restriction on the selecting set.
