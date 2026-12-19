# Arithmetic windows and the binary law

[Overview](README.md) · [Circuit representation](profiles.md) · [Affine rows](latent.md)

## 1. Ordinary records and a choice of prime

Suppose a limiting ordinary hit record has a circuit of size four with positive probability. We use the hypotheses of the main theorem with frequency $`1/2`$. Use the [rank law](../divisibility-panels/rank.md#2-the-rank-and-its-moments) on fixed radii. Here are two useful details.

* These matroids are binary. In fact the signs $`\sigma_x=2\mathbf1_{A_x}-1`$ of the panel events are independent fair signs on independent sets, by inclusion and exclusion. On a circuit of size $`r`$ their product is identically one. Every nonempty proper product has mean zero and the probability of all signs positive is $`2^{-(r-1)}`$, which gives the assertion by expansion. Thus the signs, identified up to null sets and with multiplication as addition, give vectors over $`\mathbb F_2`$. Their dependencies are exactly those of the matroid.
* [Extension (7)](../divisibility-panels/rank.md#2-the-rank-and-its-moments) gives (1) of [Circuit representation](profiles.md#1-hypotheses), also with deterministic sublist tags. The outside sum can be restricted to a sublist in the projection calculation, with the corresponding change of intensity. This works simultaneously for any countable set of tags by limits and then equality of measures. See also the [colored calculation](../divisor-profiles/absence.md#2-testing-the-closure).

Fix a positive rational radius $`R`$ witnessing the four-circuit, enlarging it if needed. On the ordinary record we can require a fixed prime $`b`$ such that every speed is a unit at $`b`$. We justify this reduction.

At each prime $`p`$ partition the nonnegative speed valuation levels into consecutive blocks, with any one level of population greater than $`N/j`$ a singleton and the other blocks of total population at most $`N/j`$. Use at most $`4j+2`$ blocks, for each integer $`j\ge1`$. This is possible by greedily filling the small blocks, since two successive such blocks without a large level between them have combined size greater than $`N/j`$. Include the unused levels and the infinite end in the partition. We call the singleton blocks of population greater than $`N/j`$ large. Use deterministic choices and record these tags, passing to subsequences for each fixed $`p,j`$.

For fixed $`j`$, as $`p\to\infty`$ the limiting expected number of ordinary ordered four-circuits with exactly one point below a block boundary tends to zero, summed over all boundaries. Indeed a threshold cut at a power of a moving prime gives a flat in the limit by [the deterministic cut argument](../panel-four/levels.md#1-ties-and-circuits), which uses only the ordinary rank law and projection here. Thus the probability for any such violation tends to zero, by diagonal choice on the original finite lists. The counts are bounded by the fourth power of the fixed ordinary count, integrable under the limiting law. Its distribution is common across the prime tests by simultaneous extraction.

The expected ordered pair count in common small blocks is $`O_R(1/j)`$ by the pair law or the distinct-center upper bound. Therefore on choosing $`j`$ large and then one prime $`b`$ large, some circuit meets a large singleton block at $`b`$ with positive probability. Apply [the circuit representation](profiles.md#1-hypotheses) to this ordinary record. Hölder for the four factors in (3) shows that the ordered four-circuit count with **all** entries in that singleton block has positive expectation. In particular there is positive probability of such a circuit.

Restrict the finite lists to this block. Original winners there are still elected, and the limiting circuit persists with positive probability by testing its subset probabilities strictly between successive possible powers of $`1/2`$. The single and pair frequency hypotheses pass to sublists with the same $`N`$. Divide out the common power of $`b`$, which preserves all hit laws at uniform time and does not affect the panel probabilities for large $`N`$, since $`b`$ is eventually prime to every sampled divisor. We now work with these lists. This is a reduction under the assumption of a four-circuit, with no covering hypothesis.

## 2. A countable group of windows

Use the partitions of §1 afresh. We may pass to subsequences so the boundaries as tags, the number of blocks and which indices are large stabilize in the sense needed for fixed $`p,j`$. The actual numerical levels can still vary. For each large level $`e=e_N`$ include a symbol $`B=B_{p,j,i}`$ where $`i`$ is the block index, for $`p\ne b`$. Take further level indices when necessary by a fixed convention at finite $`N`$.

We use fixed real representatives of rational offsets, varying with $`N`$. Each $`B`$ has denominator dividing $`p^e`$. We choose them below so that

```math
\sum_{p:\ p^e B_{p,j,i}\ \mathrm{not\ a\ unit\ at}\ p}
  \frac1p <\infty \tag{1}
```

in the stabilized data for each fixed $`j,i`$, counting only the large levels under test.

Let $`u`$ run over rational linear combinations of the symbols and the constant one. For positive rational $`d,S`$ the window $`(u,d,S)`$ uses centers

```math
z=n/(dv)-u,\qquad |Nv(t-z)|\le S.
```

Use $`t`$ uniform on $`[0,N!)`$. Keep the least speed at each such center in each window. Its ordinary election applies to its numerator $`n`$, since a smaller speed giving the same center also passes the real error test. The expected raw count in this window is $`2dS|V|/N`$ for all large $`N`$. Use $`K=(0,1,R)`$ for the ordinary window of interest.

Identify points by equality of their centers across all windows, retaining one mark for a point. This mark lists all its window occurrences. In each window it records absence or the elected entry, including all the deterministic speed tags of §1, the normalized units $`v/p^{\nu_p(v)}\bmod p`$, and the numerator residues modulo every fixed integer. We need only countably many finite-valued coordinates. Retain the subset probabilities on all points using any of their recorded occurrences, as justified below. The union of all windows is countable in the limit and each window has finite intensity. A mark can be encoded by a nonempty row in the countable product of the coordinate spaces. The measure $`\mu`$ always denotes point intensity, so in particular its restriction to one window counts each elected hit there once.

Use the countable group $`\Gamma`$ of affine changes $`z\mapsto qz+c`$, where $`q>0`$ is rational and $`c`$ is any offset of the indicated form. The group uses the formal symbols, regardless of numerical coincidences. It acts on the marks by the window change

```math
(u,d,S)\mapsto(qu-c,d/q,qS), \tag{2}
```

leaving the entry data identical there. Together with $`t\mapsto qt+c`$, this is an exact identity for the numerical tests. The law is unchanged on every fixed finite collection in the limit. Indeed translating time by a sufficiently divisible fixed integer preserves all its hit tests, shifting all centers by that integer and changing numerators by multiples of the desired fixed moduli and their speeds. Both $`N!`$ and $`qN!`$ are multiples of this period for large $`N`$.

This group has the finite sets required in [Affine rows §1](latent.md#1-setting). To see this first use right multiplication by a given finite set. Choose dilation components in a box of prime exponents with boundary loss as small as desired for these multipliers. On this finite box, right multiplication adds one of finitely many translations. Take a box of integer coefficients in finitely many symbols after clearing denominators, with similarly small boundary loss for all these additions. The product of the two boxes suffices. Invert the group elements to use left multiplication and then exhaust the group.

## 3. Choosing offsets and taking limits

Initially choose each symbol independently and uniformly among the fractions of denominator $`p^e`$ modulo one. For every fixed pair of windows the expected number of distinct-center ordered pairs from them failing the pair frequency test by more than a fixed positive tolerance tends to zero. Indeed use the [distinct-center estimate](../panel-four/windows.md#2-distinct-centers-and-repeated-observations) and the pair hypothesis. In applying that estimate one may lift each offset uniformly by integers modulo $`N!`$ before taking rational combinations. We do so in the initial choice, to keep the random part of each fixed combination uniform on its finite subgroup. A deterministic rational constant may translate this distribution to a coset. After the common rescaling used in the distinct-center estimate, the index of the random subgroup in the group generated together with this translation is at most a fixed denominator. Thus we can bound by the uniform finer-grid estimate multiplied by this fixed factor. The denominator condition on each symbol is unchanged. Pairs using the same label also cost $`o(1)`$ by the same estimate. Single-label errors are controlled by the raw first moments. For two windows at a shared center the panel events agree in the limit, by the same [shared-center calculation](../panel-four/windows.md#2-distinct-centers-and-repeated-observations), which uses only the fixed prime support of the offset denominators.

These assertions permit deterministic choices of all offsets. Require the sum in (1) before stabilization, weighted further over $`j,i`$ by $`2^{-j-i}`$ and summed over them, to be bounded by a large constant. Its expectation is bounded by the convergent sum of reciprocal prime squares times a fixed constant. Thus this restriction can keep at least half the probability. Make the finitely many frequency errors for successive finite collections and tolerances tend to zero by diagonal choice, using their expected bounds. Now fix these offsets. Stabilize the unit tests for each index along a subsequence, giving (1) by Fatou.

Pass to limiting records as in [Observation cells](../panel-four/windows.md#1-the-observation-cells), taking a common subsequence also for the ordinary raw single-point label distributions with mass $`1/N`$ per label. Each window has uniformly integrable squared elected counts by the [square theorem](../cluster-pairs/README.md#1-the-theorems), as its time is uniform modulo its period for large $`N`$. Thus expectations of point counts with fixed cylinder marks pass to the limit. The joint records can be taken on finite lists first, including all cross-window identifications, and then on the countable union by consistency. Use an ordering compatible with each finite record for this construction, for instance order the distinct centers within a window by their elected speeds. The panel event probabilities on any finite set are simultaneous intersection probabilities by the closed simplex condition. We have almost surely the probabilities $`1/2`$ on singles and $`1/4`$ on different points. The ordinary window $`K`$ has its original law, so its four-circuit intensity remains positive.

In particular on $`K`$ the intensity of the mark coordinates consisting only of the label tags and numerator residues is bounded by a finite measure

```math
\lambda=2R\,\sigma\otimes da, \tag{3}
```

where $`\sigma`$ is the limiting raw label measure and $`a`$ is a Haar integer in $`\widehat{\mathbb Z}`$. This uses the raw first moment at every fixed collection of tags and residue tests. We allow the notation $`a`$ here only for the numerator, the panel frequency being fixed at $`1/2`$.

## 4. Projection with the whole mark

We verify (1) of [Circuit representation](profiles.md#1-hypotheses) on the full marked point set. Use finitely many windows first. With a fixed number $`s`$ of panel draws let $`G`$ be their lcm. The sampled points are those with all draws dividing the label, with induced matroid and mark records. At the finite stage sample the occurrences separately. Disagreement on a shared center costs $`o(1)`$ by §3, so the sampled mark records in the limit are the full point marks on the sampled points.

For an inside test one may drop all primes of $`G`$ in elected numerator gcds at $`o(1)`$ cost in probability by the raw first moment, as in [the sampling argument](../divisibility-panels/rank.md#1-sampling-divisors). The modified inside record is measurable given $`Gt`$ modulo a sufficiently divisible fixed integer $`M_0`$. Indeed a shift by $`M_0/G`$ adds $`d v M_0/G`$ to each inside numerator, preserving its tested residues, the gcd off $`G`$ and all identifications. The comparison remains valid against an outside count by uniform integrability.

For the outside count we need a test of the **whole** mark at a point, even though its individual entries may use different speeds. Represent that point by an elected entry in the first occupied window in the finite collection. Sum over these possible first windows. For the entry at $`(u,d,S)`$ with label $`v`$ and numerator $`n`$ we need to test the other occurrences at that center. Up to arbitrarily small first-moment error we can compute all these finite tests from

```math
v,\qquad (n,v),\qquad n\bmod M,\qquad Nv(t-z), \tag{4}
```

for a sufficiently divisible fixed $`M`$, using boundedly many intervals in the last variable for each choice of the other data.

Here are details of this assertion. At another window $`(u',d',S')`$, a label $`w`$ supplies the center if

```math
w d'\big(n/(dv)+u'-u\big)
```

is integral and its error passes the window test. Outside the fixed prime set containing all coefficient numerators and denominators, offset denominator primes, primes of $`d,d'`$ and tested residue moduli, the integrality requirement is read from $`v,(n,v)`$ and $`w`$. At each fixed prime $`\ell`$ in that set we have

```math
\nu_\ell\big(n+dv(u'-u)\big)\le J
```

except for a fraction at most $`\ell^{-J}`$ of the raw numerators, uniformly in the offset and the label. Indeed failure requires one residue modulo $`\ell^J`$ or is impossible. With this cutoff the valuation, including any negative value, is read from $`n\bmod \ell^{J+1}`$ and the fixed data. For every eligible $`w`$ the coefficient $`wd'/(dv)`$ has valuation at least $`-J`$ at this prime. So the required fixed residues of the resulting numerator are read using only bounded further precision. These bounds are independent of the size of the label and of the offset denominators.

If any label is eligible for integrality in that window, take the least. It determines whether there is an occurrence at all, since its error magnitude is the smallest. The test only needs one interval using its error, which is $`w/v`$ times the displayed real variable in (4). This proves (4) for every finite cylinder, taking a union over the fixed windows and then sending $`J`$ to infinity. We keep the original election in the first window throughout, so the absolute weight per center there is bounded by one for indicator tests.

Apply the [residue projection estimate](../residue-variance/README.md#1-conditional-first-moments) in the first window at time $`d(t+u)`$, splitting the interval choices as needed. Its allowed data $`(n,v),n/(n,v)\bmod M`$ include (4). The prime support of $`G`$ avoids all fixed primes eventually, and $`G/(G,Mv)`$ for each outside label has a prime of $`G`$. Thus the union probability there is at most the sum of reciprocals of the primes in $`G`$, which tends to zero uniformly for these fixed $`s`$. This gives the desired conditional mean estimate also given $`Gt\bmod M_0`$. Indeed enlarge $`M_0`$ so that $`dM_0`$ is an integer multiple of $`M`$, still prime to $`G`$. Averaging the shifts by $`dM_0/G`$ in the first-window time is the same as averaging the shifts by $`M/G`$. Use this calculation for the finitely many possible first windows.

The weighted outside mean concentrates over the draws just as in the [fixed-period sampling identity](../panel-deletion/periods.md#1-sampling-identity). Each label's first-window mean is $`O(1/N)`$ and the two panel hypotheses bound the covariance sum. The resulting limit mean is $`(1-2^{-s})\mu(h)`$ for the outside test $`h`$. We have therefore proved the sampling identity for bounded cylinder tests of the sampled record against such an outside count. Pass to bounded measurable tests on finite windows by equality of finite measures. For marks referring to more windows use the same proof on the enlarged collection.

The [rank proof](../divisibility-panels/rank.md#2-the-rank-and-its-moments) now applies on any finite union after identifying repeated points. It gives the simple matroid law and the extension rule (1) with the marks, using the just-proved weighted version for the extension count. These statements extend to the countable union by equality of measures and monotone convergence, first on tuples and extension points confined to fixed finite unions. The sign argument of §1 gives a binary matroid. All finite tuple intensities with their matroids are invariant under (2), by invariance of the record law. Thus the hypotheses of [Affine rows](latent.md#1-setting) hold.
