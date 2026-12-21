# Products of sparse counts with marked progression observations

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For sparse integer speeds we prove conditional second moment identities allowing structured marks and certain arbitrary selections. There are no growth hypotheses on the speeds or on the observed progressions. We allow two separate elections of the speeds retained at each center. This gives the conditional covariance for counts at different integer dilations even when their common centers are spread across many ratios.

## 1. Statement

Take $`N\to\infty`$, uniform time modulo $`N!`$ and the [presentations of the ordinary theorem](../slope-local/README.md#1-statement). Use finitely or countably many pairwise noncomparable bases, with no relations within a presentation at bounded scaled length. Include the ordinary frame observations with offsets and all fixed principal levels. Include also any countable list of [nilmanifold marks](../nil-marks/prime.md#1-statement) at all rational columns, as well as any corresponding coefficient observations furnished by [the reduction to independent coefficients](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series). Denote this observation in the limit by $`\mathcal Z`$.

Let $`W_1,W_2`$ be two lists, each of at most $`N`$ distinct positive integers. They may overlap or agree. Require additive energy $`o(N^3)`$ for each, equivalently sparsity on all progressions of bounded rank and volume $`O(N)`$, uniformly at each fixed bound. For each list use retention functions

```math
r_{i,v}(n)\in\{0,1\},\qquad
r_{i,v}(n+v)=r_{i,v}(n),\qquad
r_{i,v}(bn)\le r_{i,v}(n)\quad (b\in\mathbb N,\ b>0)
```

retaining at most one speed per center $`n/v`$ in that list. For example use the least speed present at a center, within the list or within any containing list. The two choices of containing lists may be unrelated. Fix $`K>0`$. Use intervals $`I_{i,v}\subseteq[-K,K]`$ varying freely with $`i,v,N`$, including empty intervals. Write

```math
X_i=\sum_{v\in W_i}\sum_{n\in\mathbb Z} r_{i,v}(n)
1_{\{N(vt-n)\in I_{i,v}\}}.
```

Split $`X_1 X_2=Y+L`$ into ordered pairs at different centers and at the same center respectively, comparing centers in the real lift near time $`t`$. Pass to any joint limit, with convergent means $`m_i=\lim\mathbb E X_i`$, $`\ell=\lim\mathbb E L`$.

**Theorem 1.** For the limiting variables,

```math
\mathbb E[X_i\mid\mathcal Z]=m_i,\qquad
\mathbb E[Y\mid\mathcal Z]=m_1m_2,\qquad
\mathbb E[L\mid\mathcal Z]=\ell.
```

In particular the conditional covariance is $`\ell`$. The three kinds of counts are uniformly integrable. With one list and the same retention in both positions, $`L`$ uses the intersection of the two error intervals at each label.

For positive integer dilations $`j,k`$, apply the result to $`jW_1,kW_2`$ using the unchanged retention functions of the original numerators. The hypotheses persist. An [explicit integral for the resulting covariance](centers.md#3-the-radial-form-of-the-covariance) works without partitioning the lists into groups.

**Corollary 2.** One may add arbitrary horizontal colors on the distinguished restrictions in [Conditioning on some of the colors, §1](../relative-colors/README.md#1-ordinary-and-colored-observations). In particular every position qualifies in horizontal dimension one, even with several offsets. In higher dimension this allows the critical length condition with or without the prescribed horizontal relations of [Colored factors](../colored-factors/README.md#1-presentations). Only the individual restrictions used need qualify.

These results remove the height conditions for the second moments with [structured marks](../marked-pairs/README.md#1-the-result) and [arbitrary colors on the stated restrictions](../colored-factors/README.md#3-outside-counts). They concern two moments. They supply neither a general conditional law of the counts nor a proof of exact lonely times.

[Theorem 3](affine.md#1-statement) includes rationally shifted times, moving shifts supported on a fixed finite set of primes, numerator residue conditions and weighted tuples at a shared center. This removes the height hypotheses of [the shifted covariance theorem](../affine-gram/README.md), and includes the arbitrary colors of Corollary 2.

## 2. Proof of Corollary 2

Include the extra structured data of [the conditional independence theorem](../relative-colors/README.md#1-ordinary-and-colored-observations) in $`\mathcal Z`$. Its outside-count condition follows from the energy assumptions, since any fixed rational window is a bounded union of sets with $`O(N)`$ pair sums. By Cauchy–Schwarz any such set containing a positive proportion of one of the lists would give energy $`\gg N^3`$. Therefore the distinguished colors, conditionally on $`\mathcal Z`$, are independent of the joint counts $`X_1,X_2`$ and any countable family of further such counts with different intervals. Theorem 1 extends to the augmented conditioning once we verify that $`L`$ is measurable in these counts in a further joint extraction. This last point matters when the elections are different.

For a hit at $`n/v`$ record the phase

```math
u=\log|N(vt-n)|-\log v\bmod1.
```

Errors zero can be ignored. Split the phase circle into $`H`$ equal half-open arcs. Use counts in each such arc, initially restricting to $`|N(vt-n)|\ge\epsilon`$ with $`\epsilon>0`$. These are finite sums of the allowed counts. Indeed the phase condition on this restricted range cuts each error interval into a bounded number of subintervals, uniformly in $`v,N`$ for fixed $`\epsilon,K`$. Sum, over the arcs, the product of the two counts in that arc.

A pair with the same center has equal phases. Those lost by the error cutoff have total expectation at most $`4\epsilon`$ since either hit has at most one partner at the same center. For distinct centers apply the unconditional part of Theorem 1 to the finitely many subinterval counts. In the limit the expected number contributing is at most $`C_K/H`$. Indeed the phase law of Lebesgue measure on $`[-K,K]`$ has bounded density uniformly in the translation $`-\log v`$, by summing a geometric series of Jacobians on the successive unit intervals of log-error. Thus each marginal mean per arc is at most $`C_K/H`$ and their sums are bounded. Passing through the countably many choices $`H\in\mathbb N,\epsilon=1/H`$, these product sums converge to $`L`$ in limiting $`L^1`$, by uniform integrability. This proves the required measurability. Apply conditional independence, then project back to any requested subsystem.

## 3. Proof and checks

1. [A common center](centers.md) proves the formula for $`L`$ and the first moment. Multiplying time by a prime can change either retained label. We control the loss at the source and count preimages using just one of the two labels. This avoids any assumption on the ratios of speeds sharing centers.
2. [Separate centers](pairs.md) proves the formula for $`Y`$. The [ordinary pair theorem](../slope-local/README.md#1-statement) on one enclosing list controls the prime means needed for two different retention rules. The remaining work concerns prime lifts and centered errors.
3. [Shifted counts](affine.md) uses the same arguments on a common integer scale. To record shared tuples on the dilations, a prime must divide every scaled numerator. A second application of orthogonality bounds the incompatible primes.

For a direct check of the finite identities run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_centers.py
python3 -IB check_tuples.py
```

[The finite checks](check_centers.py) test preimage bounds, survival at a common center, removal of local retention tests and the radial integral. [The tuple checks](check_tuples.py) test the loss bounds, orthogonality and least-prime rule with unequal scaled labels. The proofs of the limiting identities are independent of these computations.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
