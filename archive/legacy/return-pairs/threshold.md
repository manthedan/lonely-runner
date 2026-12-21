# The pair exponent in the moment estimates

[Main results and proof index](README.md)

One may take exactly $`\mu=2.702`$ in the pair condition

```math
\#\{(v,w)\in U^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2),\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},\qquad \eta_N\to0.
```

Keep the original list $`U`$ and all other hypotheses of each result. In particular this uses the full list in [the line law](../line-probabilities/README.md#1-setting) and [the coupled mass bound](../coupled-mass/README.md#2-the-mass-bound), and the sparse list alone in [the dilation bound](../dilation-mean/README.md#1-the-theorem).

Indeed let $`\zeta>0`$ be the margin in [the weighted estimate](../ordered-slots/README.md#1-weighted-triples) for coefficient exponents at least $`1/2`$, decreasing it if necessary so that

```math
2.70<b'=2.702-\zeta/2<\mu.
```

One choice of $`b'`$ works for all fixed lower coefficient exponents $`\lambda>0`$. Indeed, for $`0<\lambda<1/2`$ the part $`N^\lambda\le h<N^{1/2}`$ cannot have weight $`N^{2-o(1)}`$ at $`D\ge N^{b'-o(1)}`$. Otherwise dyadic restrictions and a subsequence would give limiting exponents $`\alpha\le1/2`$ and $`\mu'\ge b'`$ for $`h`$ and $`D`$. The second assertion of the weighted estimate gives $`5\mu'+1.510477(1-\alpha)\le13.510477`$, which is impossible.

At $`D\ge N^{b'-o(1)}`$ the estimate removes the central weight for $`h\ge N^\lambda`$ for each fixed $`\lambda>0`$, after the same displacement cuts as in [the moment applications](../four-branches/README.md#2-applications). The strict saving applies because eventually $`D>N^{2.702-\zeta}`$. Thus the [conditional and marked second moments](../fourth-stage/applications.md#2-conditional-moments) apply with $`b'`$ and hence under the displayed pair condition. The [plane observation](../pair-sparse/README.md#1-statement) uses the same moments including [fixed numerator restrictions](../pair-sparse/residues.md). Fixed dilations and finite unions of fixed dilates change the pair threshold by at most a fixed factor, absorbed by a vanishing change of exponent.

For [both mixed moment identities and their growing unions](../level-pairs/README.md#1-statements) the pair exponent has a strict margin over $`b'`$. In [the common box step](../level-pairs/collapse.md#2-two-lists-in-a-common-modular-box), writing $`\sigma=1-\theta`$, both support exponents are at least $`\sigma`$ by the multiplicity bounds. Thus $`r=\sigma`$ in [the balanced lift](../dense-shift/README.md#2-rational-lifts), and

```math
[M]\ge\mu-\theta>2.70(1-\theta)
```

also at $`\sigma=0`$. The affine and compact cutoff tests at $`2.70`$ have a strict margin as well.

These are the height inputs in [the finite line calculation](../line-probabilities/finite.md), [the six-count comparison](../coupled-mass/shift.md#3-the-six-counts) and [the strictness argument](../dilation-mean/strict.md). The pair condition also excludes a positive proportion on any grid of length $`O(N)`$ on its tested list. Hence those proofs and their limiting arguments apply, including the [arbitrary-height reduction](../structured-mass/README.md#3-arbitrary-heights-and-arbitrary-deletions) for coupled mass with this $`\mu`$ throughout.
