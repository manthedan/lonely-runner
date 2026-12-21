# A division and the next prime digit

[Main results and proof index](README.md)

Use the hypotheses of [tilt-frame](../tilt-frame/proof.md) on the sparse list, a marked primitive column of one presentation, and a finite ordinary system, with **no** summability condition on primes. Assume $`d\ge2`$ if the primary layer is zero. At that layer let $`a=a_{p,N}`$ be the minimum $`p`$-valuation of the primary horizontal speed row and its constant at this layer. Let $`e=e_{p,N}`$ be the minimum $`p`$-valuation of all speed rows and all offsets in the observed system. These may depend arbitrarily on $`N`$ and satisfy $`e\le a`$. We extract along countably many tests, so for each fixed $`p`$ either $`e=a`$ or $`e<a`$ eventually. Use primes away from the finite levels and any fixed layer contents.

## 1. Weighted test

Let $`G_N`$ be a bounded test summed over the primary columns in a fixed bounded position window, including a bounded weight of each original horizontal index, and an ordinary test on the chosen column and all presentations. Use fixed levels including coefficient tests. Primitivity need only be tested at fixed levels for now. Truncate by requiring at most a fixed number of primary candidates at this layer in the window, so the entire sum is bounded. Count all raw candidates in this truncation, before testing the extra observations. Work with continuity sets and bounded local chart tests, so the unmarked tests in the sum, at the same or finitely shifted times, are read in the ordinary limit. One may take products of tests on the preserved marked layer and tests of the whole ordinary system.

Use two interval families and bounded label weights $`f,g`$ with centered sparse counts $`B_f,B_g`$ as in [the shift estimate](shifts.md). The estimate

```math
|\mathbb E[G_N B_f\overline{B_g}]|
  \ll p^{-1/2}\|f\|_N\|g\|_N+o(1) \tag{1}
```

holds whenever $`\nu_p(v)<k`$ on the first support and $`\nu_p(w)\ge k`$ on the second for $`1\le k\le e`$ by that estimate. The implied constant may depend on the radius and supremum and candidate bounds for $`G_N`$, uniformly in $`p,k`$ in upper limit as $`N\to\infty`$ at fixed $`p`$.

**Claim.** Estimate (1) holds also at $`k=e+1`$ when $`e<a`$.

Take a fixed common level $`M`$ of the tests. Divide $`f`$ between the labels with valuation less than $`e`$ and those with valuation exactly $`e`$. On the former apply (1) with $`k=e`$. On the latter insert the shifts

```math
t\mapsto t+Mh/p^{e+1},\qquad 0\le h<p.
```

By (2) in [shifts](shifts.md) we can replace the translated $`B_g`$ by $`B_g`$ at the stated cost. Each primary candidate survives with identical horizontal indices, positions and level-$`M`$ residues since $`a\ge e+1`$. In particular its horizontal weight survives at every shift.

Work at time $`t'=p^e t`$ with all observed speed rows and offsets divided by $`p^e`$. Keep coefficients of the polynomial observations unchanged. This preserves all ordinary data at time $`t`$ exactly. The hypotheses persist since horizontal bases, relations in bounded windows and polynomial marks are unchanged. All ordinary observations at shifted times are readable from this system by the finite rational transvections of [the shift lemma](../marked-pairs/shifts.md). Only fixed additional levels are needed since in divided coordinates the shifts are $`Mh/p`$. The divided rows at these levels can be fixed by further extraction.

Use the internally elected list $`W'=\{v/p^e:v\in W,\ p^e\mid v\}`$. Height ratios on this sublist are unchanged and its additive energy is bounded by that of $`W`$. The new election for labels of valuation $`e`$ can differ only if a competitor below valuation $`e`$ had the same center, which forces $`p\mid n_v`$. When $`e=0`$ there is no change. Otherwise the upper estimate of [shifts §3](shifts.md#3-the-higher-part) applies to these gains, which are a subset of the new winners, at each shifted time. Indeed they are distinct centers also before rescaling $`t'`$ and their original labels are divisible by $`p`$. Thus the change including the centering has norm $`O_K(p^{-1/2}\|f\|_N)+o(1)`$. We may make this replacement before averaging over $`h`$ by Cauchy–Schwarz.

For $`w=v/p^e`$ on the first support we have $`p\nmid w`$. Its tested hit at $`t'+Mh/p`$ and numerator $`n`$ is equivalently a hit at clock $`p`$ and numerator $`\ell=pn-Mhw`$ with

```math
\ell\equiv-Mhw\bmod p,\qquad
N(pwt'-\ell)\in p I_v.
```

The gcd with $`w`$ is unchanged. The $`p`$ possible shifts therefore have disjoint pulled cells at clock $`p`$, since there is a unique winner at that clock and $`p\nmid Mw`$. By [the conditional unmarked clock formula](../clock-cells/README.md), in the limit given the ordinary observations the $`p`$ centered counts have zero means, pairwise zero covariance and individual variances at most $`2K\lim\|f\|_N^2`$. Use simple weights first and bounded approximation, or approximate the weights by a fixed mesh and apply (3) of [shifts](shifts.md) to the error. All these identities are for a fixed $`p`$ after taking $`N\to\infty`$.

For each surviving candidate take the weighted average of these centered counts using as coefficients its shifted ordinary tests. Its limiting norm is $`O(p^{-1/2}\lim\|f\|_N)`$ by the conditional covariance calculation. Multiply by the common bounded horizontal mark and sum over the bounded number of candidates. The same norm bound holds, with the allowed constants. This passage is justified by uniform integrability of the sparse squares at fixed $`p`$ and ordinary chart approximation. Apply Cauchy–Schwarz to the remaining $`B_g`$, using [shifts (3)](shifts.md). This proves (1) at $`k=e+1`$.
