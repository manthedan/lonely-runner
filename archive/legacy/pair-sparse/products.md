# Two arbitrary structural selections

[Main results and proof index](README.md)

## 1. A conditional mixed third moment

Use [the sparse hypotheses and observations](README.md#1-statement). In finitely many fixed layers of the observed presentations take an arbitrary selection $`S`$ of positive speeds in bounded horizontal windows with integral indices. Use each label at most once, assigning one representation in advance in case of coincidences. When the horizontal dimension is one, omit the zero layer in that factor. No pair-height condition is imposed on $`S`$ or between $`S`$ and $`W`$.

Let $`C,D`$ count structural returns on two arbitrary sublists of $`S`$ with individual intervals in a fixed bounded window of scaled errors. They may count all hits or use the least-speed winner election within $`S`$ before restriction to the sublists. The choice between raw and elected counts can be made separately in the two positions. The sublists need not be disjoint.

**Corollary.** In every joint weak limit with $`\mu_X\to m`$,

```math
\mathbb E[X C D\mid Z]
  =m\,\mathbb E[C D\mid Z]. \tag{9}
```

One can replace either count by one. In particular the unconditional identity of [Mixed third moments, Theorem 2](../level-pairs/README.md#1-statements) holds in this setting with the height test on $`W`$ alone and at the [five-prime endpoint](../three-omissions/applications.md#1-at-the-endpoint).

A fixed common denominator in the presentation indices is also allowed. Multiply all speeds, including election lists, by that denominator, using the corresponding multiplied indices in the same structural presentations. Apply the corollary with these integral indices. The return and election laws are unchanged by the time covering, and the height and energy assumptions persist.

For the conditioning, if $`q`$ is the common multiplier the counts after multiplication are the original counts at $`qt`$, while the integral-index statement conditions on $`Z(t)`$. At every fixed level $`h`$, $`Z(qt)`$ is read from the full lifted data at $`t`$. Indeed its columns come from source coordinates $`(j,n/q,k)`$ by scaling the vertical coordinate by $`q`$. The original residues of $`q`$ times those source coordinates modulo $`qh`$ recover the horizontal and layer coordinates after division by $`q`$ and the vertical integer $`n`$ modulo $`h`$. Polynomial periods descend from level $`hq^a`$ for a bound $`a\ge1`$ on all degrees, by the monomial substitution of [the lifted operation](../nil-marks/prime.md#2-changing-time-by-a-prime). This deterministic substitution works also for primes dividing $`h`$. Thus conditioning again on $`Z(qt)`$ gives the asserted identity with the original observations.

## 2. Reading products on columns

Use a joint extraction including the selected bits, interval endpoints and all congruence data on compact frame charts. At a single point an endpoint comparison passes to the limit because the vertical error in the empirical law has a Lebesgue factor independent of the horizontal marks, by [pair incidence](../pair-incidence/README.md#3-an-arbitrary-joint-weight) or [its single-point consequence](../pair-incidence/polarization.md#3-conditional-independence-and-one-column-laws). In particular a prescribed endpoint may depend arbitrarily on the horizontal index. We can choose horizontal bounding boxes with null boundaries and make all actual membership decisions with bits.

At a structural election, a slower competitor at the same center must appear in the full centered bounding window. Common centers at independent extended columns or between different factors disappear on compact charts by [the position calculation](../pair-incidence/positions.md#1-uniform-integrability). Within one factor, positive proportional columns of positive speed have the same center. Thus it suffices to read the smaller positive rational multiples on the same line, as in [the election argument](../level-pairs/two.md#7-structural-elections). This uses finitely many columns on any fixed compact chart, since all windows and layers are bounded. Exhaustion gives the whole limiting law.

Each summand of $`CD`$ in these charts therefore uses only $`Z`$ and horizontal marks on at most two lines. In one factor use [the plane consequence](README.md#1-statement), or between two factors use the separate-line case. For a single line in one factor we can complete its column to an admissible independent pair there. Indeed for a nonzero layer take a nonzero linear column as second column. On the zero layer we have $`d\ge2`$ by hypothesis. Hence every summand satisfies (9) by conditional expectation in the main theorem. This does not require one common enlarged conditioning containing the marks in all the summands.

## 3. Integrability

The full unmarked counts have finite second moments in the limiting law. For the independent part this follows from [the product position intensity](../level-pairs/two.md#3-independent-structural-pairs). On a fixed nonzero layer only identical columns are proportional. On the zero layer in dimension $`d\ge2`$, sum over positive integer multiples $`a,b`$ of a primitive vector, bounding the result by a constant times

```math
\sum_{a,b\ge1}\max(a,b)^{-(d+1)}<\infty
```

by the primitive intensity and the window scaled by the larger multiplier. Use both signs if necessary. Finitely many layers and factors are then covered by Cauchy–Schwarz. Since $`X`$ has conditional mean $`m`$ given $`Z`$, the unmarked product remains integrable after multiplication by $`X`$. Summation and exhaustion prove (9) as an equality of integrable conditional moments. This argument concerns the limiting law and needs no convergence of the uncapped finite third moments.
