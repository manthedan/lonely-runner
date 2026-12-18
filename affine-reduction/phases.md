# Replacing a presentation by independent phases

[Main results and proof index](README.md)

## 1. A fixed window

Use finitely many [presentations satisfying the colored hypotheses](../colored-factors/README.md#1-presentations). Write a row in one of these factors as $`(aB,h^T)`$, with horizontal dimension $`d`$ and $`r`$ offsets. Keep an arbitrary selection of positive integer speeds

```math
v=\frac{aBj+h^T k}{M},\qquad |Bj|+|k|\le C, \tag{1}
```

with $`j\in\mathbb Z^d,\ k\in\mathbb Z^r`$. The bounds $`C`$ and positive integer $`M`$ are fixed. One may clear finitely many denominators at the cost of enlarging $`C`$. At uniform time $`t`$ declare a hit when $`\|vt\|\le\lambda/N`$, where $`\lambda>0`$ is fixed.

**Comparison.** Use independent uniform phases $`(\theta,\psi)\in\mathbb T^d\times\mathbb T^r`$ in each factor, also independent across factors. Change the test at (1) to

```math
\|j\cdot\theta+k\cdot\psi\|\le\lambda/N. \tag{2}
```

For every fixed finite number of sublists, the joint probabilities of hits and misses by these sublists change by $`o(1)`$. The sublists may depend on $`N`$. One may also use different fixed radii $`\lambda`$ in the different sublist tests.

**Proof.** We can use $`t`$ uniform modulo $`N!`$ since the original speeds are integral. At (1) the observation is whether some column with the selected index $`(j,k)`$ has vertical coordinate

```math
|N((aBj+h^Tk)t+n)|\le M\lambda,
  \qquad n\equiv0\pmod M.
```

Read the selections by bits at the original indices and the divisibility by a fixed principal level. On compact ordinary charts only finitely many columns can occur in these bounded windows, and the origin is excluded. The vertical endpoints are null in the ordinary Haar law. Horizontal choices require no regularity since we read the bits. By [colored independence](../colored-factors/README.md#2-joint-observations) it suffices to prove the comparison in one factor.

First replace $`(aB,h^T)`$ by any other integral row satisfying the same single-factor hypotheses, leaving the basis and all index bits unchanged. We claim that the bounded-window probabilities change by $`o(1)`$. Here a replacement row is used only in the column observation, so its entries on the selected indices need not give positive integers after division by $`M`$.

To see this, on any subsequence take compact ordinary charts and the same finite list of column positions for both rows. On each rational line group the bits into a pattern at a primitive representative, using the fixed levels to read original congruences. For each pattern its horizontal test is the same bounded function of the original index for both rows. Apply the same [horizontal decomposition](../colored-factors/one.md#1-splitting-a-horizontal-test). In any product of these patterns with ordinary chart weights all terms containing a residual vanish by [joint cancellation](../colored-factors/merge.md#5-conclusion). The remaining structured functions are approximable by the same finite lists of fixed-complexity polynomial nilmanifold tests, at arbitrary accuracy for both rows by the chart estimate of the decomposition.

The [reduction of those tests](../nil-marks/reduction.md) depends on the horizontal mesh and functions, which have stayed fixed. Choose all reduced data and levels identically after further extraction. Their [coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure), including the ordinary frames, gives identical limiting distributions. This proves the claim by approximation at ordinary boundaries, compact exhaustion and passage from subsequences.

Finally use the replacement row

```math
(1,T,\ldots,T^{d+r-1})
```

for sufficiently large integers $`T=T_N>N^3`$. The critical length condition holds with no prescribed relations for the base and for each fixed single offset restriction. Indeed $`L_i=O(N)`$ for the horizontal lengths in the hypotheses, and base-$`T`$ uniqueness excludes all relations with coefficients $`O(N^2)`$, including the fixed multiples at an offset restriction.

At each fixed $`N\ge M`$, the vector $`(1,T,\ldots,T^{d+r-1})t/M`$ modulo one converges to independent uniform phases as $`T\to\infty`$. Every nonconstant character has nonzero polynomial frequency eventually, and $`t/M`$ is uniform modulo one. All finitely many tests have null boundaries under the limiting law, because the index forms are nonzero. Choose $`T_N`$ giving an error below $`1/N`$. This proves the comparison.

## 2. How many rows can point in one direction?

For each finite system as in §1 we regard (2) as integral forms on the product torus. A row is **linear** if $`d=1`$ and $`k=0`$ in its factor. All other rows are called transverse here. Every direction of transverse rows has $`o(N)`$ labels, uniformly for the fixed system. We use distinct positive speeds, assigning just one representation to each.

Indeed a primitive integral vector in that direction has a nonzero offset component or at least one nonzero horizontal component in dimension $`d\ge2`$. In the first case every multiplier of the primitive vector is $`O_C(1)`$. In the second case, with no offset component, every multiplier is $`O_C(\max_i L_i)`$ by the bounded inverse of the unit column matrix of $`B`$. The product of the $`L_i`$ is comparable to $`N`$ and each tends to infinity, so this is $`o(N)`$. In either case orient the primitive vector so that its original speed is positive, giving distinct positive integer multipliers. Different factors occupy disjoint coordinate blocks.

All linear rows of one factor point in one direction. Use the horizontal phases of all $`d=1`$ factors as the first set of variables in [the torus inequality](torus.md). Every transverse row then has a nonzero component in the second set of variables, including all rows of factors with $`d\ge2`$. In particular any one transverse form is uniform given all the linear phases.
