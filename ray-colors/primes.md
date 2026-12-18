# A moment bound for transformed colors

[Main results and proof index](README.md)

We prove the two [conditional formulas](README.md#2-theorems). Use products of bounded column colors with a compactly supported ordinary chart weight. Their finite sums are dense in continuous tests on compacta of the observation space by the [chart description](../index-colors/observations.md). Because the single counts have bounded second moments and the pair counts under the stronger hypotheses are uniformly integrable, such tests suffice.

Apply the [color decomposition](colors.md#2-approximation-on-the-box) on a subsequence to each column term, already combining all proportional columns within a factor. Products with no residual are covered by the nilmanifold moment theorems, using the $`L^2`$ approximation and truncating the multiplier as in [the shift argument](shifts.md#3-the-surviving-columns). Fix a term $`b_N(t)`$ with at least one residual, and fix one such distinguished column. The number of columns and the chart support are fixed. We have

```math
\mathbb E b_N=o(1) \tag{1}
```

by the cancellation on an isolated rational line. We must prove the same with the indicated count as multiplier.

## 1. New columns at a prime

For level $`m`$ use primes $`p\equiv1\bmod m`$. At the chosen factor write $`\mathcal L`$ for the source extended lattice and $`J_p`$ for the diagonal matrix multiplying the vertical coordinate by $`p`$, keeping horizontal coordinates and layers unchanged. Here $`J_p`$ denotes a matrix, independently of the pair restriction notation in the shift argument. The target lattice at $`pt`$, pulled back by $`J_p^{-1}`$, is obtained by adjoining a line divided by $`p`$ in the **linear** lattice modulo $`p`$. It contains $`\mathcal L`$, has index $`p`$ over it and is contained in $`p^{-1}\mathcal L`$. See [the prime operation](../nil-marks/prime.md#2-changing-time-by-a-prime). The lines, conditionally on the ordinary old observation **at level $`m`$ only**, are uniform and independent at distinct primes in the limiting Haar law. This follows by the Chinese remainder theorem on the finer principal levels. We make no independence assumption on the colors.

Choose $`R\ge1`$ bounding the norms of all marked primitive columns in the target chart support in this factor. Omit a term at prime $`p`$ when

```math
\exists v\in\mathcal L\setminus\{0\},
  \qquad |J_p v|\le R. \tag{2}
```

Write $`b_{p,N}`$ for $`b_N(pt)`$ after this omission. For fixed $`p`$ the boundary event is Haar null, using $`D\ge2`$ and the continuous distributions of the linear lattice and offsets. Thus the ordinary frame tests with this cutoff are covered by [Frames §4](frames.md#4-forms-on-the-index-matrices).

Every marked column of the chosen factor still present pulls back to $`v/p`$ with $`v`$ a primitive column of $`\mathcal L`$. Indeed $`v`$ is nonzero modulo $`p`$ by (2). If a different prime divided it then dividing by that prime would preserve the line condition modulo $`p`$, contradicting primitivity in the target. Thus the rational line of the pullback determines $`v`$ up to sign. If a given old rational line occurs at a new prime, the random line modulo $`p`$ has to be the reduction of its primitive representative. This is impossible if the layer does not reduce to zero. Otherwise the probability is at most

```math
\frac{p-1}{p^D-1}\le 1/p. \tag{3}
```

This bound is conditional on the ordinary old observation at level $`m`$ and any specified other prime data in the limiting Haar law.

In dropping (2) the cost, in upper absolute limit as $`N\to\infty`$ for fixed large $`p`$, is $`O_{R,K}(p^{-2})`$ against a winning single count at radius $`K/(pN)`$, by [the small-window estimate](../polynomial-marks/polynomial.md#4-the-conditional-prime-average). Against the ordered winning pair count at that radius the cost is $`O_{R,K}(p^{-3})`$, by the [additional window bound](../joint-moments/triples.md#3-an-additional-lattice-window). Here and below fixed test bounds are implicit.

## 2. Controlling the sixth moment

Take any subset $`\mathcal P`$ of the primes in a dyadic range $`[Q,2Q)`$ with $`n`$ elements. We claim

```math
\limsup_N \mathbb E\left|\sum_{p\in\mathcal P} b_{p,N}\right|^6
  \ll n^3. \tag{4}
```

Expand the sixth moment. For a tuple of six primes, including repetitions, use one vertex for each of the $`l`$ distinct primes in it. Join different vertices when some two of their marked columns in the chosen factor pull back to the same rational line. This graph only concerns frame data. If a term is zero by an ordinary cutoff, ignore it. All graph conditions are locally constant on ordinary refined charts for this fixed tuple. Indeed the pulled-back vectors are given by fixed rational columns in a common source frame there, and the **same columns** give the arguments in the horizontal index formulas. The pullbacks have left scaling only in the vertical coordinate.

If a prime occurs just once and is an isolated vertex, the integral for this graph tends to zero. Its distinguished residual is the only term with that rational line, including among the columns at its own prime. Thus [Colors §3](colors.md#3-cancellation-on-a-line) applies. This uses the actual joint unweighted observations and can involve arbitrary colors at the other primes.

In all remaining graphs each connected component accounts for at least two of the six slots, so the number $`c`$ of components is at most three. For fixed distinct primes each graph has limiting probability at most

```math
O(Q^{-(l-c)}).
```

Indeed expose a spanning forest from its roots outward in the limiting law, conditioning first on the old observation. To connect a newly exposed vertex to its parent it must sample one of the boundedly many lines already specified by that parent. Use (3) and conditional independence of the prime operations. The same upper bound follows by a union bound over the finitely many forests. The tests are bounded. For each pattern there are at most $`n^l`$ choices of the primes and $`n^l Q^{-(l-c)}\le n^c`$ since $`n\le Q`$. This proves (4).

It follows that the maximum $`M_Q`$ of absolute initial partial sums in this block satisfies

```math
\limsup_N\|M_Q\|_6\ll\sqrt Q. \tag{5}
```

Use dyadic intervals of integers in the block. At scale $`2^j`$ the sixth moment of the largest interval sum in absolute value is at most $`O((Q/2^j)2^{3j})`$ in upper limit by (4). Each initial segment uses at most one interval per scale. Sum the sixth roots over the scales by the triangle inequality to obtain (5). The proof also gives the $`2a`$-th moment versions of (4) and (5), with $`n^a`$ in (4), for every fixed integer $`a\ge2`$.

## 3. Applying the bound at one hit

For the first moment let $`A^{I}_p`$ count winners at the intervals $`I_v/p`$ and write $`H_P=\sum_{p\le P}1/p`$ over the chosen primes. The [single-hit prime identity](../progressions/external.md#1-reducing-to-a-conditional-prime-step) gives

```math
\mathbb E[A b_N]=\frac1{H_P}
\sum_{p\le P}\mathbb E[A^{I}_p b_N(pt)]
  +O_K(H_P^{-1/2})
```

up to the fixed test bound. Its proof applies verbatim with the indexed intervals since the scaled errors multiply by $`p`$ and each target interval has length at most $`2K/(Nv)`$. Replacing $`b_N(pt)`$ with $`b_{p,N}`$ has summable cost in the numerator by §1.

For each speed, membership at a prime in $`[Q,2Q)`$ requires a hit with scaled error of absolute value at most $`K/Q`$. Its numerator is then fixed, and the primes satisfying the interval restriction are cut out by an interval. Thus the absolute block sum before expectation is at most $`2A_{Q/K}M_Q`$ with $`A_{Q/K}`$ the centered winner count at this larger radius.
By the elementary distinct-center bound the second moment of the centered count is $`O_K(1/Q)`$, so by integrality its $`6/5`$ norm is $`O_K(Q^{-5/6})`$. This gives an upper absolute limit $`O_K(Q^{-1/3})`$ for the block expectation by (5), also for any partial block. Sum over the blocks, first passing to the upper limit for fixed $`P`$, then sending $`P`$ to infinity since $`H_P`$ diverges. This proves the required cancellation at one hit.

## 4. Applying the bound at a pair

Use [the shift reduction](shifts.md#1-reduction-by-shifts) and (1). On the resulting subsequence we have, for every fixed $`D_0`$,

```math
\lim_{p\to\infty}\limsup_N
  \sup_{\mathcal R}|\mathbb E[Y_* b_N]|=0
```

in the notation there. Use exactly the [finite deletion argument](../marked-pairs/pairs.md#1-common-prime-divisors) at a fixed tolerance $`\delta>0`$, with $`D_0=\lceil1/\delta\rceil+1`$. After further extraction and deleting at most $`1/\delta`$ rectangles meeting the large-common-divisor condition, at an aggregate cost at most $`\delta`$ in upper limit, let $`D_p`$ count the remaining pairs with intervals divided by $`p`$. Then [simultaneous lifting](../marked-pairs/pairs.md#2-the-lift-and-the-centered-terms) gives

```math
\limsup_{P\to\infty}\limsup_N
  \left|\mathbb E[Y b_N]-\frac1{H_P}\sum_{p\le P}
p\,\mathbb E[D_p b_N(pt)]\right|\ll_K\delta,
```

using only the tail of primes prescribed there. The identity applies because arbitrary horizontal colors are preserved under the integral vertical shears at level $`m`$ used in the lifting. Again §1 permits $`b_{p,N}`$ in place of $`b_N(pt)`$, since $`p\cdot p^{-3}`$ is summable.

As in [the ordinary dyadic estimate](../joint-moments/prime.md#4-the-centered-prime-terms), sum by parts on the interval of primes for each pair in the block. The absolute bound before expectation is

```math
6Q (A_{Q/K})_2 M_Q.
```

The factorial pair count truncated to $`A_{Q/K}\le B`$ has $`6/5`$ norm $`O_K(Q^{-5/3})`$ in upper limit, uniformly in fixed $`B`$, by the cited calculation from the [sparse triple bound](../joint-moments/triples.md#2-uniform-integrability). At each fixed block the rest can be discarded as $`B\to\infty`$ by uniform integrability and the trivial bound on $`M_Q`$. Thus (5) gives an upper absolute limit $`O_K(Q^{-1/6})`$ for each block expectation, summable over dyadic $`Q`$. This proves that the original expectation has absolute upper limit $`O_K(\delta)`$. Sending $`\delta`$ to zero completes the induction.

Finally, one may start with any subsequence where an asserted estimate fails and make all extractions on it. The estimates then give a contradiction. The uniform integrability statements used throughout give the identities in joint weak limits, first on finite compact chart tests, and hence by approximation on the sigma algebra generated by all the observations. Increasing finite systems gives the countable claims.
