# A product formula for hidden observations

[Results](README.md) · [Compact sets](windows.md)

## 1. Selecting cosets

Use the [class marking construction](../prime-hidden/profiles.md#2-real-classes-and-marking), without assuming coverage. Select a tight real class of rate above a fixed positive threshold and fix its speed intensity. It splits into positive-rate cosets of its direction space $`U\subset\mathbb R`$ of dimension $`r\ge1`$ over $`\mathbb Q`$. Select an ordered tuple of $`k\ge1`$ such cosets, each above a second positive rate threshold. These markings use summation over the eligible choices followed by normalization, working only with a positive total. Fix the tuple's speed intensities and $`r`$.

We use [the results on the direction space and marking](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). These selections preserve the projection laws. The selected intensities, of rates $`c_j>0`$ for $`1\le j\le k`$, are the same in almost every ergodic component of the marked real flow. We have the factorial product law on the first coset, with Haar finite marks, in this mixture. Throughout, we work at almost every choice of the fixed parameters where the selections apply.

Use in each marked component $`\omega`$ the hidden space of [the coordinate construction](../prime-hidden/coordinates.md#1-the-space-and-its-volume),

```math
H=(U_{\mathbb R}/\mathbb R u)
\times (U\otimes\mathbb A_f),
  \qquad \iota(v)=(v+\mathbb R u,v_f).
```

Here $`u`$ is the common drift and $`v_f`$ denotes the diagonal finite coordinates. The time coordinate of $`v\in U`$ is its original value in $`\mathbb R`$. The normalization of Haar measure on $`H`$ is such that

```math
\mathcal D=\{(v,\iota(v)):v\in U\}
\subset\mathbb R\times H
```

has covolume one. Use the same rational basis for every coset and Lebesgue coordinates on the real quotient, so the full measure is ordinary Lebesgue measure times the finite Haar measures of integral volume one.

In an ergodic extension the points of each coset carry hidden locations $`y_i`$ satisfying $`y_b-y_a=\iota(s_b-s_a)`$ within the coset. At a typical point of coset $`j`$ the location has law $`\mu_j=f_j\,dy`$ with $`0\le f_j\le1/c_j`$. The distribution of the locations together with the other data in this component is unique up to a separate translation for each coset. Indeed take the simultaneous version of [the extension argument](../prime-hidden/coordinates.md#2-stationary-coordinates), using the finite tuple of reference points and the product of the hidden spaces. Tightness holds jointly by the union bound, and differences of the two lifts in an ergodic joining are constant in every coordinate.

These assertions apply over the marked process itself. Its projection to one color is ergodic in the corresponding factor of an ergodic component, and an ergodic extension projects to an ergodic extension there. On returning to the marked law uniqueness follows from the same joining over that law. Under restriction to a residue mod $`d`$ and rescaling, the hidden coordinate is sent to $`y_i/d`$ up to these translations and coordinate choices. In particular the numbers

```math
I_j=\int_H f_j^2\,dy \tag{2}
```

are unchanged by every projection by [the density identity](../prime-hidden/partitions.md#2-equidistribution-on-all-height-sets). Each lies in $`(0,1/c_j]`$.

## 2. Finite sets of places

Let $`A`$ be any fixed finite set of places, possibly including infinity. Write $`\mu_{j,A}`$ for the marginal on those coordinates and $`y_A`$ for the corresponding location. Consider a bounded measurable test

```math
w=w\big((I_j,\mu_{j,A})_{1\le j\le k},\, y_A,y'_A\big).
```

The two locations are from the first coset. Require invariance under a common invertible linear change at each place, with separate translations of the different cosets. Assume for now continuity in the last two arguments outside a set of $`\mu_{1,A}^{\otimes2}`$-measure zero in almost every component. In the pair measure use the abbreviation $`w(a,b)`$ for evaluation on the actual locations at a pair of points.

**Lemma 3.** For every bounded compactly supported test $`g`$ on real gaps,

```math
\mathbb E\!\sum_{\substack{a,b\ \mathrm{in\ first\ coset}\\
a\ne b,\ 0\le s_a<1}}
g(s_b-s_a) w(a,b)
  =c_1^2\int_{\mathbb R}g(s)\,ds\,
\mathbb E\!\iint w\,d\mu_{1,A}\,d\mu_{1,A}. \tag{3}
```

The right side uses two independent locations at the given component.

Indeed the left side has a density $`F(s)`$ in the gap, bounded by $`c_1^2\|w\|_\infty`$ by the factorial product law. Apply [Theorem 1 on visibility](../prime-rank/README.md#1-the-theorem) to the observation at $`A`$ and the finite mark of a typical point in each of the chosen cosets. The required affine comparison and location density were recorded in §1, and the finite mark is Haar in the component by [the residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues). At most $`k r |A|`$ primes can detect these observations in a component, counting a prime if it is visible at any of the cosets. At all other primes $`p`$, the marginal $`\mu_{j,A}`$ for every coset is exactly unchanged upon conditioning the typical point on **any** specified residue modulo $`p`$. Thus at each retained pair, $`w`$ is preserved when evaluating the same rule in the projected component. Indeed after conditioning we change all coordinates by the same linear maps, up to the separate allowed translations.

For positive gaps insert the weight

```math
\frac{\sum_{p\le P}1_{\lambda_b\equiv\lambda_a\bmod p}}
{H_P},\qquad H_P=\sum_{p\le P}1/p.
```

It tends to one in mean square in the pair measure on bounded gap windows by the product law and CRT. Replace $`w`$ in each summand by the rule applied after projection to the common residue. Even though the exceptional primes depend on the component, the absolute change in the weight with $`w`$ is at most $`2\|w\|_\infty kr|A|/H_P`$. Summing over root residues gives

```math
\int g(s)F(s)\,ds
  =\lim_{P\to\infty}\frac1{H_P}\sum_{p\le P}\frac1p
\int g(s)F(s/p)\,ds.
```

Here the projected real component is the direct image and is ergodic. The transported extension is again an ergodic lift, so uniqueness up to the translations suffices for its evaluation. Each projected root window has length $`1/p`$, with the gap divided by $`p`$ as in [the real rescaling argument](../prime-atoms/frequencies.md#3-real-rescaling). By that argument, applying the prime number theorem on fixed-length logarithmic blocks, $`F`$ is constant almost everywhere on the positive half-line. Reversing the points gives the analogous assertion on the negative half-line.

## 3. Determining the constants

Take the weighted count on ordered pairs in $`[0,T]`$ with the second point later than the first, divided by $`T^2`$. Its expectation is half the positive-gap constant by stationarity. In almost every ergodic component the empirical location measure per unit time there converges weakly almost surely to $`c_1\mu_{1,A}`$ by the ergodic theorem. The same holds on each successive subinterval in a partition into any fixed number $`n`$ of equal subintervals. Thus the contribution from two prescribed different subintervals in the required time order tends to $`(c_1/n)^2\iint w\,d\mu_{1,A}\,d\mu_{1,A}`$ by the continuity assumption. Contributions within subintervals have absolute upper limit at most $`c_1^2\|w\|_\infty/n`$ in total. Let $`n`$ tend to infinity.

These limits hold in mean as well. Indeed for the full first-coset count $`N_T`$ the product law gives $`\mathbb E(N_T/T)^2=c_1^2+c_1/T`$ and the almost sure limit is $`c_1^2`$ for the squares. Thus the squares are uniformly integrable along any sequence tending to infinity. This identifies the positive-gap constant in (3). The negative-gap constant is the same by symmetry of the two independent draws.

We may take bounded pointwise limits of tests in (3) whenever convergence holds on both sides, by dominated convergence. We can also insert any bounded measurable function of a countable list of intrinsic statistics of the marginals on finite sets and (2). Indeed bounded cylinder functions of the statistics are allowed in §2, and one then uses the monotone class theorem. In particular the statistics may be taken jointly at increasing sets of places.
