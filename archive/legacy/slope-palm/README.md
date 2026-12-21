# Conditioning on a hit at a sparse speed

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a sparse set of speeds we prove a conditional second-moment formula in a range where the speeds are only slightly larger than the number of labels. The hypotheses bound the shape of the observed progressions and the tails of two gcd distributions. A prime list has both gcd properties automatically. No coprimality between the list and the observed progression is needed.

## 1. Statement

Use the hypotheses of [the sparse tail criterion](../cusp-pairs/README.md#1-statement) without condition (T). Thus $`W_N`$ consists of at most $`N`$ distinct positive integer speeds. It meets every generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ members uniformly for fixed bounds. At a rational center $`m/v`$ elect the least speed with that center. The election may also be made in a given containing list.

Use uniform time $`t`$ modulo $`N!`$. For interval families $`I_v,J_v\subset[-K,K]`$ varying with $`v,N`$, let $`Y_{I,J}`$ count ordered pairs at distinct centers of winning hits from $`W_N`$, with $`N(vt-m)`$ in the corresponding interval for each label. Take a joint limit with limiting means $`m_I,m_J`$ of the individual counts.

Observe the ordinary lattices, offsets and fixed principal levels of a finite or countable family of pairwise noncomparable presentations as in the cited criterion. At a given factor the underlying linear lattice is

```math
L(t)=\{(B j,N((aB j)t+n)):
j\in\mathbb Z^d,\ n\in\mathbb Z\}.
```

The horizontal dimensions are bounded and $`d\ge2`$. Here $`B`$ shrinks with determinant $`1/N`$, $`aB`$ is integral, and the presentations satisfy the no-bounded-relation hypothesis including offsets. Denote the limiting observation by $`Z`$. The means and pair expectations pass to joint limits by [uniform integrability](../cluster-pairs/README.md#1-the-theorems).

**Theorem 1.** Suppose $`W_N\subset[M/C,CM]`$ with fixed $`C`$ and $`R=M/N\to\infty`$. For each factor assume

```math
\|a\|\ll M,\qquad R^{4+\epsilon}\|B\|\ll1 \tag{1}
```

for some fixed $`\epsilon>0`$, possibly depending on the factor. Assume that the following two quantities tend to zero in upper limit as $`T\to\infty`$,

```math
\frac1N\sum_{v\in W_N}\frac{\#\{0\le m<v:(m,v)>T\}}{v},\qquad
  \frac1{N^2}\#\{v,w\in W_N:(v,w)>T\}. \tag{2}
```

Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{3}
```

In particular the conditional variance at a common radius equals the ordinary mean. The result includes distinct primes, since they are coprime in different positions and the only exceptional numerator at each prime is zero modulo that prime.

**Theorem 2.** For arbitrary sparse lists the same conclusion holds if, at each factor separately, the following requirement holds on every subsequence. Whenever $`M\ge\|a\|`$ and $`C`$ is a fixed constant with

```math
|W_N\cap[M/C,CM]|\gg N,
```

require (1) for this factor and (2) for the sublist in this range. The implied constants and $`\epsilon`$ may depend on the sequence and range. There are no requirements on other factors at this scale.

For example, if $`\|B\|\ll N^{-\lambda}`$ at a factor for some $`\lambda>0`$, its shape condition holds throughout ranges $`M\ll N^{1+\tau}`$ with $`0<\tau<\lambda/4`$. Neither theorem asserts (3) for general sparse lists and observations.

## 2. Proof of the theorems

We use [the structural witness construction](../cusp-pairs/witness.md). A witness is a primitive column in a bounded region after multiplying the last real coordinate of the lattice by a large prime $`q`$. The question is whether pairs of sparse hits at radius $`1/(qN)`$ can carry positive mass on such an event, after multiplying by $`q^2`$ and averaging over the prescribed blocks of primes. The first limit is always $`N\to\infty`$ at fixed blocks.

* [A fourth moment](fourth.md) counts additive relations in rational dilates of an integer box after omitting one axis.
* [Signed modular counts](ratio.md) applies that estimate to a lattice sum translated perpendicular to a shortest dual vector. The shape condition in (1) turns a modular fourth-moment relation into exact equality of vectors.
* [A prime anchor](anchor.md) centers the lattice at the first rational hit and expresses the signed count through the ratios. Poisson summation bounds the possible negative contribution even in lattices with many short vectors.
* [Unequal lengths](unequal.md) strengthens the fourth moment when the numerator range is shorter than the denominator range.
* [Composite anchors](composite.md) uses that gain to handle arbitrary content in the integral row. It excludes every bounded linear witness at both errors in $`[-1,1]`$ in the weighted average above, under (2).

Thus for each linear factor the witness measure in [the conditional pair law](../cusp-pairs/finish.md#1-conditional-laws-of-the-pairs) vanishes in the unit error window. Its homogeneity extends this to all bounded errors. The argument works for any admissible block choices and pair restrictions there, since the upper bound used raw pairs. For a single offset the linear part of the conditional law is now constant. The [affine argument](../cusp-pairs/finish.md#3-homogeneity-eliminates-all-masses) therefore gives vanishing at each positive layer. It requires no tail hypothesis once the linear part is constant. The [passage to products, levels and varying intervals](../cusp-pairs/finish.md#4-products-levels-and-arbitrary-intervals) proves (3), including under a containing election.

If Theorem 2 failed, [the comparable-speed reduction](../cusp-extra/README.md#1-statement) would give one factor and one such range on a subsequence, with positive limiting winning mean and a nonconstant conditional factorial second moment given just its linear lattice. The range then contains $`\gg N`$ speeds. Since $`W_N`$ is sparse, $`M/N\to\infty`$ there, by testing the progression of consecutive integers. Theorem 1 applied to that sublist, keeping its original election and observing just this lattice, gives a contradiction.

## 3. Checks

Run [the finite checks](check_anchor.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_anchor.py
```

They check the reduced sums and representation counts for 442,940 pairs of ratios, the character projections on 144,600 congruence lifts and the displacement identities at 350,074 pairs of distinct centers. The asymptotic estimates require the written proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
