# Common prime divisors

[Main results and proof index](README.md)

## 1. Allowing more common primes

We prove the [extension](README.md#1-the-conditional-pair-formula). Choose the same increasing cutoffs $`B_j`$ for the whole marked incidence at this layer, with

```math
H^*_j=H^*(B_j)\ge2^j,\qquad
\sum_{p\le B_j,\ p\in D}1/p=o(\sqrt{H^*_j}).
```

By [the incidence calculation](proof.md#1-the-covariance-at-an-incidence) the primes left out of $`P`$ apart from $`D`$ have summable reciprocals almost surely, even after any fixed finite exclusions. In particular with $`H=\sum_{p\le B_j,\ p\in P}1/p`$,

```math
H^*_j=H+o(\sqrt H),\qquad
\log B_j=\exp(H+o(\sqrt H))
```

by Mertens' estimate. We check the uses of the stronger condition.
* Each rational action in [the incidence argument](../marked-fiber/incidence.md#2-the-action) and [the affine version](../marked-fiber/extended.md#1-affine-incidence) requires only the unit conditions at its own primes. Disintegration over the off-prime valuations still gives the product of the unit Haar laws at the remaining primes. This follows first at any finite set of primes by Haar measure and then by increasing finite sets. The pointwise Hecke estimates use only the primes of the rational being tested, coprime to the fixed levels. [Spectral smoothing](smoothing.md) works for the resulting subgroup unchanged.
* For [the marked first moment for the cells](../clock-cells/mark.md#3-the-marked-conditional-mean) take $`L=B_j`$. For fixed modulus $`M'`$ the sum of reciprocals through $`L`$ on the progression $`1\bmod M'`$ is asymptotic to $`H^*_j/\varphi(M')`$ by the prime number theorem in arithmetic progressions. The exclusions for the batch estimates have finite reciprocal sum. The additional restriction to $`P`$ thus retains a fraction tending to one in the harmonic average almost everywhere. This gives the same dominated convergence and batch bound. The unmarked moment argument is unchanged.
* In [the cutoff estimate](cutoff.md#1-an-estimate-on-haar-measure) use just this sequence. The new Haar bound on each unit interval is

```math
\mathbb E\sup_{t\in I}e^{S_B(t)}
  \ll \exp(2H+o(\sqrt H)).
```

  Indeed the derivative estimate costs $`O(\log B)`$ as before. For a compact interval the probability of $`S_B>2H+\epsilon\sqrt H`$ anywhere is thus summable in $`j`$ for each $`\epsilon>0`$. At fixed moment order $`r`$ the new error in the exponent after Jensen is $`r\lambda\,o(\sqrt H)=o(1)`$. In the bound outside the compact interval, for all sufficiently large $`j`$ the error is absorbed by halving $`\lambda^{-1}\log(1+|n|)`$ in the tail exponent. The double sum still converges. The quadratic term and the subsequent norm and strong convergence arguments require no further changes.
* [Positive valuations](positive.md) uses only the strong convergence, the quadratic estimate and $`H/H^*_j\to1`$. The optional [dispersion argument](valuation.md#2-restricting-the-primes) also works, since the new exponent loss $`o(\sqrt H)`$ in its tilted bound is absorbed by every fixed positive multiple of $`H`$. In [the last projection](proof.md#3-the-shift-eliminates-the-remaining-contribution) the primes in $`D`$ make a vanishing contribution by their harmonic fraction and the uniform matrix bound.

The final test against the column variables has no prime exclusion. This proves (1) under (2).

## 2. The common divisor

Work in the [setting of the corollary](README.md#2-an-obstruction-to-almost-coverage) and use the prefix, classes and finite mergers in [the conditional moment obstruction](../fiber-mean/README.md#1-the-setting). Use the common extraction for these countably many stages and take further subsequences so that every merged speed row and constant converges profinitely and every selected layer has a limiting proportion relative to $`N`$. The [merger construction](../line-probabilities/limit.md#1-mergers-and-candidate-lines) supplies the polynomial bounds. In each finite stage the selections on layers of limiting proportion zero can be dropped in the limiting law, since their raw expectation tends to zero. The remaining layers are nonzero in dimension one.

Suppose every remaining layer in every stage satisfies (2) for its own coefficients. At a primitive representative of a possible occupied line, let $`k`$ be its layer. A selected multiple has layer $`l k`$ for some nonzero integer $`l`$. Any prime dividing the entire horizontal speed row and $`h^T k`$ also divides the entire row and $`h^T(l k)`$. Thus (2) holds on every primitive layer needed, including when $`k=0`$. The primitive column may carry as one mark all the horizontal selection bits on this line.

Write $`X`$ for the sparse count at radius one, $`m`$ for its mean, $`\mathcal Z_j`$ for [the enlarged ordinary observations](../line-probabilities/finite.md#1-columns-and-occupied-lines) and $`B_{j,i}`$ for the indicator of occupancy of the $`i`$th line sorted by its conditional probability at stage $`j`$. The bits above and the ordinary observations determine occupancy. By (1) and conditional expectation,

```math
\mathbb E[(X)_2\mid\mathcal Z_j,B_{j,i}]=m^2.
```

This includes padding by zeros. Indeed the sort uses only $`\mathcal Z_j`$, and one can partition according to all choices of the primitive chart column. For the countable enlargements use the increasing finite systems of the cited construction.

Pass to [the limiting sorted law](../line-probabilities/limit.md#2-sorting-the-probabilities) against bounded continuous tests of finitely many probabilities and the bit in slot $`i`$. The sparse count has the same law at all stages with integrable square, so truncation justifies passage. Thus in the notation of [the obstruction theorem](../fiber-mean/README.md#2-result), $`\mathbb E[(X)_2\mid Z,B_i]=m^2`$ for every $`i`$, which is impossible.

Consequently a positive-proportion layer at some fixed finite stage fails (2). Let $`A_N`$ consist of its selected speeds. Failure of (2) gives the stated lower bound with a fixed positive $`c_0`$. For each fixed finite subset of these primes the associated product eventually divides all coefficients of the horizontal row and the constant on this layer, by profinite convergence. It therefore divides all speeds in $`A_N`$, proving the corollary.
