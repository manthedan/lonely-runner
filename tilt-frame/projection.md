# Pairs of labels divisible by the same prime

[Main results and proof index](README.md)

Assume as in the [theorem](README.md#1-the-conditional-pair-formula) that $`d\ge 2`$ or $`k\ne 0`$ on this layer. We prove one more estimate for the covariance. Here the clock is one, the intervals are $`I,J`$, and at both positions require $`p\mid v`$ for a prime $`p`$, keeping the old winners. Call the resulting count of pairs at distinct centers $`Y^{(p)}`$. Use the primitive incidence and the notation $`r,\gamma_\omega`$ of [the assembly](proof.md#1-the-covariance-at-an-incidence), with original incidence measure $`\mu`$.

**Claim.** For every bounded ordinary incidence test $`F`$ on a bounded position window bounded away from $`z=0`$,

```math
\int F(\omega)(r-\gamma_\omega)Y^{(p)}\,d\mu\longrightarrow0 \tag{1}
```

as $`p\to\infty`$ through primes not dividing both the primary speed row and the layer constant. Those simultaneous divisions are interpreted on the limiting coefficients. This claim needs no summability of the excluded primes.

## 1. Reductions and shifts

Take the window in one sign with $`\delta<|z|<2\delta`$ by a finite partition. We may work on a subset where the number of candidates in this window is at most a fixed $`L`$. Indeed their mean is finite by primitive intensity. The cost of deleting the remainder is uniformly small as $`L\to\infty`$ since the original unweighted pair count has constant conditional expectation given the ordinary data. Further require $`p\nmid v_*`$ at the marker, at cost $`O(1/p)`$ for the same reason and because the tested affine form is nonzero over $`\mathbb F_p`$.

Let

```math
\theta_h=\theta+h/p,\qquad 0\le h<p.
```

Take joint limits for all these shifts, the clock counts, the ordinary observations and all the required marks. The ordinary observations at the shifted times are mutually readable. Indeed for any factor the shear adds $`h/p`$ times its speed to the original numerator, without changing the real position or the horizontal indices. The target module lies between $`p`$ times the original module and its dilation by $`1/p`$. At each fixed level this requires only fixed finer levels. This is [the transvection argument](../joint-moments/prime.md), with polynomial observations transported by rational substitution on the original column coordinates as in [the affine extension](../marked-fiber/extended.md#1-affine-incidence). In particular it suffices to keep all principal levels. The changes and their inverses can first be read on compact frame charts and then on exhausting those charts.

Write $`G_h`$ for the sum over the eligible primitive columns at $`\theta_h`$ of $`F(\omega)(r-\gamma_\omega)`$, including the two restrictions just imposed. It is bounded by $`L\|F\|_\infty`$. All the shifted laws at a single time agree by uniformity. This includes the conditional means, since the common ordinary information can be read from each time separately.

On the sparse labels used in $`Y^{(p)}`$ the change adds $`hv/p`$ to the numerator. It preserves the error and all prime parts of the gcd with $`v`$ away from $`p`$. Thus a change of a tested hit can occur only if the old or new numerator is divisible by $`p`$. The probability of any change is $`O_K(1/p)`$ by the ordinary raw single means with one numerator residue, summed over at most $`N`$ labels. This holds uniformly in $`h`$ since at each time the numerator is sampled on whole periods with all fixed levels. The property of having distinct centers is preserved by translation. These statements pass to the count laws. All the counts at single times are dominated in law by the same integrable full pair count, by [the unmarked pair formula](../marked-pairs/README.md#1-the-result). Thus for fixed $`L`$ the expression in (1) with the two restrictions equals

```math
\mathbb E\!\left[Y^{(p)}(\theta)
  \,\frac1p\sum_{h=0}^{p-1}G_h\right]+o(1).
```

## 2. Distinct lines

For $`h\ne h'`$ the two sums involve disjoint rational lines when their columns are read in the common source frame. Indeed at every prime other than $`p`$ the shear is integral unimodular. Primitivity there shows that a proportionality ratio must be a signed power of $`p`$. The restrictions on $`z`$ force ratio one. The horizontal index and layer would then be the same and the two integral numerators would differ by $`(h-h')v_*/p`$ in the finite coordinates at $`p`$, impossible since $`v_*`$ is a unit.

Each centered pair of marks on these distinct lines has product expectation zero given the common ordinary data, by [the two-line theorem](../pair-incidence/README.md#2-conditional-independence). For clarity, one can multiply the source columns by $`p`$ to obtain integral columns in one source chart. A mark at a shifted column is an arbitrary horizontal test at this integral multiple, by dividing its horizontal indices by $`p`$ on their integrality locus. Integrality of the shifted numerator is determined by ordinary data. The two integral columns are independent and the selection of their chart indices, the restrictions on the number of candidates and $`F`$ are all ordinary tests. Hence the two-line formula applies term by term. The single conditional means used for centering are the same by the invertibility in §1.

It follows that

```math
\mathbb E\left|\frac1p\sum_h G_h\right|^2
  \le L^2\|F\|_\infty^2/p.
```

Truncate the full pair count at a fixed height, use this bound, then remove the truncation by integrability. Finally let $`L\to\infty`$. This proves (1), also with the invariant incidence measure on the indicated windows by including the factor $`1/|z|`$ in $`F`$.
