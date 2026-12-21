# Reducing to countably many valuation classes

[Statement and proof index](README.md)

## 1. Removing a dispersed part

Use the lists, hypotheses and notation of [Theorem 1](README.md#1-finite-theorem). Write $`P_N(S)`$ for the miss probability on a list $`S`$ at phase radius $`1/N`$. Fix a prime $`p`$. Suppose $`D_N\subseteq V_N`$ satisfies

```math
\frac1N\max_j\#\{v\in D_N:\nu_p(v)=j\}\to0. \tag{1}
```

Then $`P_N(V_N\setminus D_N)\to0`$. The same applies to any almost-covering sublists of $`V_N`$, using the same $`N`$.

Here are details of the deduction from [dispersed valuations](../poisson-deletion/dispersed.md) and [combining the bands](../poisson-deletion/bands.md). The denominator condition in the main theorem there is used for Poisson labels **inside** an occupied band. In this application (1) allows us to remove every $`D_N`$ label in the finitely many selected levels at a cost $`o(1)`$ in hit probability.

Fix $`\epsilon>0`$ and work along a further subsequence of any subsequence. By speed tightness discard at most $`\epsilon N`$ labels to restrict to a compact speed range. Use [the finite decomposition](../poisson-deletion/bands.md#1-reductions-and-decomposition), losing at most another $`2\epsilon N+o(N)`$ labels. For clarity it keeps a fixed finite set of the most populated levels, with a total limiting population of remaining positive-mass levels less than $`\epsilon`$ in units of $`N`$. By a slow diagonal cutoff in the population ranking, one may discard the intervening ranks at this asserted cost, so the remaining ranks each have $`o(N)`$ speeds uniformly. One can also discard a slowly growing number of levels of the remaining ranks on either side of each fixed selected level at cost $`o(N)`$.

Group selected levels at bounded mutual differences after further extraction. By (1) discard all $`D_N`$ labels there. The resulting finite ordered partition consists of bands of bounded valuation width and dispersed parts occupying the gaps, with successive parts separated by differences of valuation tending to infinity. In every band all surviving labels are outside $`D_N`$.

Take joint root process limits for these parts, preserving the $`D_N`$ indicator and the band tags as in [the downward induction](../poisson-deletion/bands.md#2-a-downward-induction). Different parts have no common times, by the divisibility bound there. Divide the time points into $`Z`$, carrying some $`D_N`$ color, and $`Y`$, carrying none, keeping the full cluster at each such time. In the resulting process $`Z`$ is Poisson and independent of $`Y`$. Indeed induct downwards from the highest part.

* Each dispersed part gives a Poisson process on time and cluster marks independent of all the higher processes by [the marked dispersed limit](../poisson-deletion/dispersed.md#4-marked-processes). Its split by mark is into independent Poisson processes.
* A band adds only to $`Y`$. The Poisson process accumulated in $`Z`$ above is already independent of the higher $`Y`$. It remains independent jointly with the added band by [Theorem 3 on ordered ranges](../poisson-separation/layers.md#1-the-process-statement). Use one lower process equal to the full band and take $`F`$ there to be the higher $`Y`$. The band has a nonzero integral speed tag at $`p`$ on normalizing by the lowest valuation in the band, and its shear acts trivially on higher parts by their growing valuation gaps. The shifts, dilations and raw bounds are those of the cited downward induction.

The ordinary hit test passes on the compact speed range, with expected number of hits from $`Z`$ at most two by the first moment bound. Hence if $`b`$ is the probability that $`Y`$ misses, the limiting probability of a miss on all surviving labels is at least $`b e^{-2}`$. The probability of a miss after also removing $`D_N`$ has upper limit at most $`b`$, since all hits from $`Y`$ use labels outside $`D_N`$. To justify this last inequality without testing absence of a color over an unbounded mark set, the ordinary hit test on the labels outside $`D_N`$ converges directly. Its limiting hit event contains that of $`Y`$.

The earlier discarded labels cost at most $`6\epsilon+o(1)`$ in the first miss probability and can only decrease the second one when restored outside $`D_N`$. Thus every subsequence has a further subsequence with upper limit at most $`6e^2\epsilon`$ for the desired miss. Letting $`\epsilon`$ tend to zero proves removal.

## 2. Simultaneous selection

At each fixed prime $`p`$ rank the occupied valuation levels of $`V_N`$ by decreasing population, resolving ties deterministically. Pass to a common subsequence with limits $`\alpha_{p,i}`$ of the population divided by $`N`$ at each rank $`i`$, using zero if absent. At every prime there is a positive limit. Otherwise the entire list could be removed by §1. Also $`\sum_i\alpha_{p,i}\le1`$.

For each positive-limit rank let $`a_{p,i,N}`$ be its integer valuation, assigning zero at any earlier indices where it is absent. Pass to limits of all differences of two such levels at the same prime in $`\mathbb Z\cup\{-\infty,+\infty\}`$. Group the ranks at bounded differences into classes. Take $`J_p`$ to be the set of first ranks of these classes, and put $`m_{p,j,N}=a_{p,j,N}`$. The classes inherit a total order of eventual valuation size. We use this order when referring to higher and lower classes, independent of the index order.

For each $`p`$ choose $`R_{p,N}`$ increasing sufficiently slowly to the number of positive-limit ranks, possibly infinite, such that

```math
\sum_{i\le R_{p,N}}\left|\frac{\#\{\text{labels at rank }i\}}{N}
  -\alpha_{p,i}\right|\to0.
```

Take $`D_{p,N}`$ to consist of ranks beyond this cutoff. The maximum level count of $`D_{p,N}`$ is $`o(N)`$, since it is the population at the next rank, which has zero limit if the cutoff stays bounded, and is at most $`N/(R_{p,N}+1)`$ otherwise. Outside $`D_{p,N}`$ assign each speed its class index. The resulting pairs of index and offset are tight at $`p`$. Indeed the limiting tail of the rank masses can be made arbitrarily small, and the first finitely many positive-limit ranks have eventually fixed offsets from their centers.

Enumerate the primes. Removing the union of the first $`k`$ sets $`D_{p,N}`$ for any fixed $`k`$ preserves almost coverage, by §1 successively. Choose $`k_N\to\infty`$ sufficiently slowly that this is still true for the remaining list $`W_N`$ after the first $`k_N`$ removals. For any unprocessed prime give all speeds an arbitrary fixed index there. This affects only finitely many terms of the sequence at each fixed prime, so the asserted tightness holds. Reduced pair sparsity and real speed tightness hold by taking sublists. This proves all the selection assertions of [Theorem 1](README.md#1-finite-theorem).
