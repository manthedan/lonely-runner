# Conditional sparse pairs at exponent two for general speeds

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We remove both gcd assumptions in [the cubic estimate](../slope-cubic/README.md). This improves the exponent $`5/2`$ in [the previous general result](../slope-simultaneous/README.md) to $`2`$ with an arbitrarily small positive allowance. The argument uses a single prime power chosen from the common divisor of two reduced speeds. Averaging the times along its shifts forces part of this prime power into the observed horizontal index. The resulting sublattice has just the extra index needed for a summable estimate over common divisors.

## 1. Statement

Use the hypotheses of [the sparse pair criterion](../cusp-pairs/README.md#1-statement) without condition (T). In particular $`W_N`$ consists of at most $`N`$ distinct positive integer speeds and meets every generalized arithmetic progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ speeds, uniformly for fixed bounds. At each center $`m/v`$ elect the smallest speed with this center. The election may be made in a given containing list.

Use uniform time $`t`$ modulo $`N!`$. For interval families $`I_v,J_v`$ in a fixed bounded range, count ordered pairs at distinct centers of winning hits from $`W_N`$, with the two errors $`N(vt-m)`$ in their respective intervals. Denote this count by $`Y_{I,J}`$. Take a joint limit with limiting first means $`m_I,m_J`$. These means and the pair expectations pass to limits by [uniform integrability](../cluster-pairs/README.md#1-the-theorems).

Observe the ordinary lattices, offsets and fixed principal levels of finitely or countably many pairwise noncomparable presentations, with bounded horizontal dimensions $`d\ge2`$ and the no-bounded-relation hypothesis including offsets of the cited criterion. Write $`Z`$ for their joint limiting observation. At any one factor the underlying linear lattice is

```math
\{(Bj,N((aB j)t+n)):
j\in\mathbb Z^d,\ n\in\mathbb Z\}.
```

Here $`B`$ shrinks with determinant $`1/N`$ and $`aB`$ is integral.

**Theorem 1.** Suppose $`W_N\subset[M/C,CM]`$ for fixed $`C`$, with $`X=M/N\to\infty`$. At each factor require

```math
\|a\|\ll M,\qquad X^{2+\epsilon}\|B\|\ll 1 \tag{1}
```

for some fixed $`\epsilon>0`$, possibly depending on the factor. Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{2}
```

In particular the conditional variance of the winning count at a common interval is its ordinary mean.

**Theorem 2.** For general sparse lists the same assertion holds under the following local hypothesis. At each factor separately and on every subsequence, whenever $`M\ge\|a\|`$ and $`|W_N\cap[M/C,CM]|\gg N`$ for fixed $`C`$, require (1) for this factor. The constants and exponent may depend on the subsequence and range.

For one balanced factor with $`\|B\|\ll N^{-1/d}`$ the local condition holds when

```math
\max W_N\ll N^{1+\theta},\qquad \theta<1/(2d).
```

Indeed any range in that condition has $`M\ll N^{1+\theta}`$. This gives every $`\theta<1/4`$ at $`d=2`$ and every $`\theta<1/6`$ at $`d=3`$. The assertion for arbitrary growth relative to the observation remains open.

## 2. Proof and dependence of the estimates

Use the [linear witness reduction](../slope-palm/README.md#2-proof-of-the-theorems) at one factor. At each narrowing prime $`q`$ use ordered winning pairs at distinct centers with both scaled errors $`qN(vt-m)`$ bounded by one. Give these pairs weight $`q^2`$. We must exclude any nonzero point of the linear lattice in a fixed compact box after multiplying its last coordinate by $`q`$. This is an upper bound on the occurrence event, so it suffices for every subsequent restriction of the pairs in the [witness construction](../cusp-pairs/witness.md). In the prime averages take $`N`$ to infinity first at each fixed block. Make [the sparse deletion](../cusp-pairs/lift.md#1-setting) with original masks. Decrease $`\epsilon`$ to be below $`1/10`$.

The [setup](setup.md) gives the precise choices of anchor, horizontal lattice, normalization and signed test. There are three preliminary estimates.

* [Two separated divisor classes](orbits.md) allows the omission of large ratios between the common parts of each speed with the row gcd. It uses projected count variance at the first label and a finite Fourier bound at the second.
* [Divisibility of a structural witness](cofactors.md) first localizes the remaining common part $`\beta`$ at both labels. Above a fixed cutoff it also gives a restriction to one horizontal sublattice of index $`J_0`$ per pair. These costs concern pairs on the witness event. The sum of $`\tau(\beta)^A/(\beta J_0)`$ is finite for every fixed $`A`$.
* [The lift average](layers.md) controls the character coefficients on the common prime powers in the two masks. [Truncation](beta-mask.md) gives a short divisor expansion at the second label with an upper comparison valid for the full signed test.

At the first center $`m/v`$ use the enlarged displacement region and the signed test of [the setup §2](setup.md#2-one-sublattice-and-a-signed-test), with the two opposite translates at distance $`T`$. The total weight of pairs under consideration is bounded. We prove an arbitrarily small upper bound for the limiting weighted signed sum. The split is by the dyadic height $`H`$ of [the ratio in §3](setup.md#3-numerator-and-ratio-parameters), using the first label's active length $`L`$ and a fixed small exponent $`\sigma`$.

* [Small heights](low.md), $`H<L^\sigma`$. The earlier positive estimates cover most of this range. In the transverse sum the extra horizontal condition is independent of the summation variable. Bounded heights and residual denominators use the original winning masks by the total excess estimate.
* [Middle heights](middle.md), $`L^\sigma\le H<X^{1/10}`$. The contribution vanishes as $`N\to\infty`$ at each fixed $`q,T`$. To allow the ordering of labels needed at high ratios, insert high powers of the second label's divisor count into an affine fourth moment. The possible shifts of a cleared equation have bounded denominators in terms of the original four fractions and the first label.
* [High ratios](beta-high.md), $`H\ge X^{1/10}`$. This case can occur only in the second orientation of the setup. It gives $`O(q^{-1/3})+o_q(1)`$ where $`o_q(1)`$ vanishes at each fixed $`q`$. It uses [the two-frequency calculation](beta-one.md) and [the weighted least-common-multiple estimate](gamma-lcm.md). The third moment has two signed factors, whose transforms vanish on an axis, and one unsigned factor. The zero frequency in that factor supplies the gain $`1/J_0`$. The other frequencies allow a power saving via [the three-ratio calculation](../slope-cubic/aliases.md).

More explicitly, choose the exponents in the last range sufficiently small in terms of the shape margin and dimension. Then take $`\mu,\sigma`$ as in [the setup §4](setup.md#4-masks). For a desired error take the cofactor cutoff large for the original window, before translating. Choose the finite ranges for the small heights and residual denominators from their positive bounds, then the prime cutoff $`P`$ and valuation cutoff $`J`$ sufficiently large. All these choices work independently of $`T`$. The signed comparison, including the excess bounds, is made at fixed $`T`$. With this choice the three estimates apply in the indicated order of limits and give the required small upper bound.

Outside the occurrence of a negative translate the signed test is nonnegative and dominates the restricted witness indicator. Everywhere it has a constant lower bound independent of $`T`$. The total weighted mass where a negative translate can occur tends to zero on sending $`T`$ to infinity after the bracket limits, by [the translation bound](../slope-palm/anchor.md#3-concentration-on-a-single-line). The varying sublattice causes no multiplicity loss since at each pair it is a single restriction of the original lattice, and the annulus used for this bound allows all directions. Thus the original linear witness mass vanishes as the desired error tends to zero.

[The deduction from vanishing witnesses](../slope-palm/README.md#2-proof-of-the-theorems) gives the full observation result (2), including the offset and level assertions. This proves Theorem 1. If Theorem 2 failed, [the reduction to a comparable range](../cusp-extra/README.md#1-statement) would yield one such range and one factor with nonconstant conditional factorial second moment for its linear lattice. Progression sparsity forces $`M/N\to\infty`$. Theorem 1 applies with the original election on that range and gives a contradiction.

## 3. Exact checks

Run [the prime-power checks](check_orbit.py) and [the cubic checks](check_high.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_orbit.py
python3 -IB check_high.py
```

The first script checks 11,308 pairs of shift masks, including 32 attaining the quarter bound. It computes 296,216 character sums in 39,270 lift systems by reduction modulo prime-power cyclotomic polynomials and checks the full-depth case separately.

The second checks 400 totient products, 3,125 edge formulas, 2,095 oriented weights, 48,708 restricted cofactors and 49,746 second-moment normalizations. It also verifies 3,880 shifts each in two and three frequencies and 10,648 private congruences. These illustrate the exact arithmetic. The uniform asymptotic bounds use the proofs above.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
