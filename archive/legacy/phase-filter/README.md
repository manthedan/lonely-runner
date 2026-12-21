# One bounded multiplier group structure in a mixed third moment

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a third moment with two sparse winners and one arbitrary selection on a progression. In the first sparse position we use bounded groups of multipliers. In the second position we need no group structure. The prime condition concerns the coefficients of the observed layer, including its offset. The proof combines a positive change in the distribution of numerator divisors with a Gaussian component in a spectral estimate. This latter argument uses only a compression to functions constant on integral prime coordinates.

## 1. Theorem

Let $`N\to\infty`$. Take two lists $`W,V`$ of at most $`N`$ distinct positive integers each, with additive energy $`o(N^3)`$ for each and polynomial size bounds. They can overlap. Partition $`W`$ into groups $`b_i A_i`$, where $`b_i`$ are positive integers and $`A_i`$ are subsets of a fixed finite set of positive integers. Suppose

```math
\frac1N\sum_{w\in W}\frac1w
\#\{0\le n<w:\exists w'<w\text{ in another group},\ w\mid nw'\}
  \longrightarrow0. \tag{1}
```

These are the [short group hypotheses](../scaled-groups/README.md#1-the-theorem). No analogous assumption is imposed on $`V`$.

Take time $`\theta`$ uniform modulo $`N!`$. In each list elect the least speed at each center $`n/w`$ and count the winners with scaled errors $`N(w\theta-n)`$ in bounded intervals varying arbitrarily by label, including empty tests. Write $`Y`$ for the ordered pairs of hits with distinct centers in the real lift, one from each count. Use $`m_1,m_2`$ for limiting single means. We can also elect on a containing sparse list for $`V`$, keeping the resulting masks unchanged.

Use one fixed layer of [the observed presentation](../marked-profiles/README.md#1-counts-and-profiles) of horizontal dimension at least two, with polynomial bounds on speeds in fixed windows. Write its speed form as $`s_N j+h_N`$ for the original horizontal index $`j`$. Use a raw count $`T`$ on any horizontal selection in a fixed bounded window, any uniformly bounded scaled intervals varying by label, and optionally the condition $`m\mid l`$ for the numerator at any fixed $`m\ge1`$. Pass to profinite limits $`s,h`$ of the coefficients. All assertions are for joint limiting laws.

**Theorem.** Suppose along an unbounded sequence of $`B`$,

```math
\sum_{\substack{p\le B\\(s,h)=0\bmod p}}\frac1p
  =O(\sqrt{\log\log B}). \tag{2}
```

Here $`(s,h)=0\bmod p`$ means that every coefficient of the layer is zero modulo $`p`$. Then

```math
\mathbb E[YT]=m_1m_2\mathbb E T. \tag{3}
```

This includes layers whose coefficients have gcd one. There is no further condition on $`V`$ and no lower bound on reduced heights of pairs.

We first prove (3) with an additional hypothesis on $`V`$. After extraction let $`\mu_p`$ be the limiting mass, with $`1/N`$ per label of $`V`$, of multiples of $`p`$ in that list. The stronger hypotheses along an unbounded sequence are

```math
\sum_{\substack{p\le B\\(s,h)=0\bmod p}}\frac1p
  = O(\sqrt{\log\log B}),\qquad
\sum_{p\le B}\frac{\mu_p}{p}=o(\log\log B). \tag{4}
```

This complements [the exchange of a multiplier and a numerator](../multiplier-exchange/README.md) for long groups. In (3) it is the expectation in the limit that is asserted, without a general finite-size third moment estimate.

## 2. Argument

1. [The representation](representation.md) pairs the two sparse vectors through a bounded operator commuting with rational dilation. The first vector has the [one-frequency law](../scaled-groups/frequencies.md) under this action.
2. [A positive exponential test](tilt.md) acts weakly as the identity in these pairings on the second vector. It uses all products of the prime operators in one direction only.
3. [A Gaussian component](noise.md) comes from the other direction of the prime shift, by compression to a large subspace of functions of valuations. This step uses the second condition in (4).
4. [The spectral comparison](comparison.md) proves (3) under (4). Off the first vector's real frequency, the exponential test has vanishing pairing. Hence the two real frequencies must agree. We can shrink both sparse intervals to obtain (3).
5. [The high-label proposition](high.md) and [its proof by rational transfer](transfer.md) suppress the discrepancy on either sparse list at large primes with a unit coefficient. This result works with two arbitrary sparse lists whenever such primes have divergent reciprocal sum. [The profile reduction](profiles.md) then deduces the theorem under (2).

## 3. Finite checks

Run [the exponential and compression checks](check.py) and [the prime transfer checks](check_transfer.py) on Python 3.10 or later with assertions enabled. The limiting argument is independent of the tests.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
