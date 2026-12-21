# Conditional sparse pair counts with unrestricted common divisors

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We remove the hypothesis on pairwise gcds from [the sparse anchor theorem](../slope-palm/README.md). This permits a growing common divisor of every pair, as well as lists where the common large primes vary with both labels.

## 1. The result

Take at most $`N`$ distinct positive integers $`W_N`$ meeting every generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ members uniformly for fixed bounds. At each rational center $`m/v`$ elect the smallest speed at that center, using either $`W_N`$ or a given containing list. Take uniform $`t`$ modulo $`N!`$. For families of intervals $`I_v,J_v`$ in a fixed bounded range, let $`Y_{I,J}`$ count ordered pairs of winning hits in $`W_N`$ at distinct centers, with $`N(vt-m)`$ in the corresponding interval for each hit.

Use the [ordinary observations](../cusp-pairs/README.md#1-statement) without the tail condition there. They come from finitely or countably many pairwise noncomparable presentations of bounded horizontal dimensions $`d\ge2`$, with fixed levels and finitely many offsets per factor. At a linear factor the lattice is

```math
\{(B j,N((aB j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\},
```

where $`\det B=1/N`$, $`B`$ shrinks and $`aB`$ is integral. The no-bounded-relation hypothesis includes the offsets. Take any joint limit, writing $`Z`$ for the limiting observations and $`m_I,m_J`$ for the limiting means of the individual counts.

**Theorem.** Suppose $`W_N\subset[M/C,CM]`$ with fixed $`C`$ and $`R_0=M/N\to\infty`$. For each factor suppose

```math
\|a\|\ll M,\qquad R_0^{4+\epsilon}\|B\|\ll1 \tag{1}
```

for some fixed $`\epsilon>0`$, possibly depending on the factor.
For $`m_v`$ uniform modulo $`v`$ assume

```math
\lim_{T\to\infty}\limsup_N
  \frac1N\sum_{v\in W_N}\Pr((m_v,v)>T)=0. \tag{2}
```

Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{3}
```

This includes intervals varying with the speed and the list. In particular the conditional variance for a common interval equals the limiting mean.

The conclusion extends to lists of arbitrary speeds if (1) and (2) hold locally in the following sense. For each factor separately and along every subsequence, whenever $`M\ge\|a\|`$ and $`|W_N\cap[M/C,CM]|\gg N`$ with fixed $`C`$, require (1) for this factor and (2) for the sublist in this interval. Sparsity forces $`R_0\to\infty`$ on such a range. The extension follows directly from [the reduction to a comparable range](../cusp-extra/README.md#1-statement) by retaining the original election.

## 2. Proof guide

It suffices by [the conditional pair argument](../slope-palm/README.md#2-proof-of-the-theorems) to exclude any bounded linear witness at both scaled errors in the unit interval, in the weighted prime averages described there. The passage from this exclusion to (3) uses neither gcd assumption. Center at the first hit $`(v,m)`$ and keep $`J=(v,m)`$ bounded using (2). Write $`V=v/J`$, $`\gamma=\gcd(V,aB)`$ and $`g=(w,V)`$ for a second label $`w`$. The ratio $`g/(g,\gamma)`$ separates two cases.

* [Averaging lifts](lifts.md) handles divisibility of this ratio by a large prime or a large power of a small prime. Two signed translates remove one hyperplane apiece in two different dual lattices. Counting collisions along primitive rays then gives a squared bound with no logarithmic cost.
* [A fourth moment](fourth.md) counts additive coincidences of integer vectors scaled by rational numbers, uniformly in the relative lengths of the numerator and denominator ranges.
* [The residual estimate](residual.md) applies that fourth moment when the ratio stays bounded. The resulting cost is summable using precisely the reciprocal divisor sum.
* [Exhaustion of the common divisors](anchors.md) combines the estimates and removes the translates in the order of limits of the witness argument. This proves the required exclusion.

## 3. Varying large common divisors

We give an example showing why the two gcd hypotheses of the earlier result are different. Let $`s\to\infty`$. For each $`s`$ choose $`s^2`$ distinct primes above $`s^4`$. Choose a sequence of $`N`$ increasing so fast that their product and $`\binom{s^2}{s}`$ are both $`N^{o(1)}`$. Take $`M=N^{1+\theta}`$ with any fixed $`\theta>0`$.

Make $`N`$ independent draws. Choose $`s`$ of the primes uniformly without repetition, write $`D`$ for their product, take an integer $`u`$ uniformly from $`[M/D,2M/D]`$ and form $`v=Du`$. Each value of $`v`$ has probability at most $`N^{-1-\theta+o(1)}`$ even conditional on the prime subset. Thus the expected number of equal pairs is $`o(N)`$.

With probability tending to one the list has the required sparsity, in the sense that any fixed rank, volume constant and positive proportion are admissible eventually along a diagonal choice of realizations. Indeed reduce all progressions modulo $`\lceil3M\rceil`$. There are polynomially many resulting sets for fixed bounds, by listing the starting residues, steps and side lengths. Reduction is injective on the sampled range. Each such set has probability at most $`N^{-\theta+o(1)}`$ per draw, and the probability that a positive proportion of all draws lands there is exponentially small by a union bound over subsets of draws.

Condition (2) holds for a suitable choice of realizations. For fixed $`D,u`$ we have

```math
\Pr((m_v,v)>T)\le s^{-3}+
  \sum_{\substack{d\mid u\\d>T}}1/d.
```

Averaging over $`u`$ bounds the sum by $`O(\sum_{d>T}d^{-2})`$, since the proportion divisible by $`d`$ is $`O(1/d)`$ on this interval. The empirical mean of the probability on the left concentrates about its expectation by independence and boundedness. On the other hand the probability of two prime subsets intersecting is at least

```math
1-(1-1/s)^s\ge1-e^{-1}.
```

The empirical proportion of such ordered pairs also concentrates since disjoint pairs of draws are independent, giving variance $`O(1/N)`$. Take a diagonal choice for all fixed bounds and integer $`T`$, with $`o(N)`$ equal pairs, and delete repeated copies. This produces a sparse list satisfying (2) for which a positive proportion of all pairs have gcd above $`s^4`$.

## 4. Checks

Run [the finite checks](check_large.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_large.py
```

The script checks 7,837 prime-power lift sums and 26,284 residual character sums using roots of unity in prime fields. It also checks 667,279 collisions along primitive rays and 22,160 four-fraction identities including 10,064 nondegenerate cases. The asymptotic estimates depend on the proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
