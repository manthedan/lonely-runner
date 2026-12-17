# Pair counts and weights from the stronger score

[Main results and proof index](README.md)

Assume $`p_N(V)\to0`$ and $`E(V)\le N^{3-\kappa}`$ for a fixed $`0<\kappa<1`$, as in [the triple-height theorem](../triple-heights/README.md#1-results). Put

```math
\beta=\frac{78718438967}{28679389425},\qquad
\sigma=\frac{13}{124}.
```

For $`0<\epsilon\le2^{-13}`$ let $`T'(\epsilon)`$ be the upper bound from [the nine-row displacement count](../nine-rows/endpoint.md#2-counting-integers-with-1), namely the infimum of its right side in (2) over positive integers $`K`$. Write

```math
\Lambda(\epsilon)=\sigma-\frac{32}{2^{20}}-32T'(\epsilon).
```

**Proposition.** If $`\Lambda(\epsilon)>0`$, one may take any positive constants

```math
\delta_{\mathrm{pair}}<\frac{\Lambda(\epsilon)}{32},\qquad
\delta_{\mathrm{weight}}<\frac{\Lambda(\epsilon)}{96\cdot27\cdot2}
```

in the two conclusions of [the main statement](README.md#2-pairs-and-weighted-triples).

## 1. Preserving the surplus

Apply [the polynomial reduction](../fixed-height/README.md) and divide the resulting almost covering sublist by its gcd. Write $`W`$ for twice the size of this list divided by $`N`$. By [the low-height pair deletion](../triple-heights/central.md#2-the-capped-mixed-term), for every fixed $`L`$ the number of pairs of reduced height at most $`LN`$ is $`o_L(N^2)`$. Thus the [three-time proposition](three-times.md) applies and the original expected score is at least

```math
W^3+\sigma-o(1).
```

Apply [the absolute normalization](../height-frontier/endpoint.md#3-keeping-track-of-the-absolute-score) beginning with its residual on nonzero levels. Only the starting surplus changes. The mixed truncation and exceptional pair deletions have cost $`o(1)`$. The total independent baseline is at most $`W^3`$. Discarding triples with shortest relation height $`h>2^{20}N`$ costs at most $`32/2^{20}`$, and the further nonzero-level removal at triple height $`D>N^2\log N`$ costs $`o(1)`$. Move the discarded label first on each mixed score as there.

The normalization $`N^2/96`$ now gives weights at most $`1/h`$ satisfying all the hypotheses of [the nine-row endpoint calculation](../nine-rows/endpoint.md#3-converting-the-count-to-weight-and-score). Its individual hit deletions still cost $`o(1)`$ in expected score, and the upper tail $`D>N^{\beta-\epsilon}`$ costs at most $`32T'(\epsilon)+o(1)`$. This leaves expected score at least $`\Lambda(\epsilon)-o(1)`$ before coloring.

## 2. The two projections

At fixed first and second labels, the pointwise score over completions is at most eight. If the first hit is retained, only all-retained triples can score and the cap is eight. If discarded, the three original placements contribute at most two each. A positive score requires distinct centers at the pair, an event of probability at most $`4/N^2`$ by [the displacement calculation](../short-relations/moments.md#1-two-nearby-times). Therefore the number of first pairs supporting the remaining score is at least

```math
\left(\frac{\Lambda(\epsilon)}{32}-o(1)\right)N^2.
```

Every such pair already has $`N^{1+\kappa-o(1)}\le H\le D\le H N^{o(1)}`$ and $`N^{1+10^{-6}}<D\le N^{\beta-\epsilon}`$ by the preceding deletions. This gives the claimed pair range.

For the weighted triples apply [the coloring and simultaneous restrictions](../height-frontier/endpoint.md#4-simultaneous-conclusions) to the same family. These retain at least a factor $`1/27`$ and then $`1/2`$ of the guaranteed weight, giving the stated $`\delta_{\mathrm{weight}}`$. In both projections the heights and the integer relations are preserved on returning to the original speeds.

## 3. Numerical choices

The [finite recurrences](../height-frontier/divisors.md#3-a-walk-estimate-and-finite-formulas) with $`E_K`$ bounded above by $`U_K`$ give the following bounds by [rational calculation](check_score.py), rounding upward at each recurrence.

| $`\epsilon`$ | $`K`$ | Upper bound on $`32T'(\epsilon)`$ | $`\delta_{\mathrm{pair}}`$ | $`\delta_{\mathrm{weight}}`$ |
|---:|---:|---:|---:|---:|
| $`2^{-52}`$ | 48 | $`.09701`$ | $`.00024`$ | $`.000001`$ |
| $`2^{-60}`$ | 56 | $`.05155`$ | $`.00165`$ | $`.000010`$ |
| $`2^{-77}`$ | 73 | $`.01412`$ | $`.00283`$ | $`.000017`$ |
