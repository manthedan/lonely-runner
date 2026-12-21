# Swapping one prime coordinate of a pair of returns

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Three simultaneous returns at distinct centers have a common displacement $`d`$. If $`d`$ has a large prime factor, then at every smaller prime scale we bound the number of primes at which one speed has strictly lower valuation than both others. For polynomial speeds the result improves the [pair gcd bound](../gcd-primes/README.md) and removes the dyadic restriction in [the shorter prediction result](../fractional-switch/README.md#2-prediction-in-the-shorter-range).

## 1. A count at any height

Use at most $`CN`$ distinct positive integer speeds, with $`C`$ fixed, $`N\to\infty`$. At uniform time $`t`$ modulo one a hit at $`x`$ is an integer $`n_x`$ with $`|xt-n_x|\le T/N`$, for fixed $`T>0`$. Its center is $`n_x/x`$. Use one common real lift of time. For three hits with distinct centers put

```math
\begin{aligned}
  D_{xy}&=(x n_y-y n_x)/(x,y),\\
  d&=(|D_{xy}|,|D_{xz}|,|D_{yz}|),\\
  u&=(x,y)/(x,y,z).
\end{aligned}
```

Parentheses on integers denote greatest common divisors.

**Theorem 1.** Let $`P\to\infty`$ be arbitrary and fix $`\epsilon>0`$. With probability tending to one every such triple for which $`d`$ has a prime factor at least $`P`$ has

```math
\#\{p\le P:p\text{ prime},\ p\mid u\}
  < P^\epsilon \tag{1}
```

at all three pairs. There is no upper bound on the sizes of the labels.

## 2. A consequence at polynomial height

**Corollary 2.** Suppose the speeds are at most $`N^C`$. Write $`L=\log N`$. With probability tending to one, for every such triple with $`d\ge L^{f_N}`$, where $`f_N\to\infty`$ is arbitrary, one has simultaneously

```math
\log u\le L^\epsilon
```

at all three pairs for any fixed $`\epsilon>0`$. The same holds with $`\max(x,y)/(N(x,y)c_*)\ge L^{f_N}`$ at any one pair in place of the condition on $`d`$, where $`c_*=|D_{xy}|/d`$.

Indeed, by [the prime-power bound](../gcd-primes/README.md#1-the-bounds), all prime powers dividing $`u`$ are below $`P=L^4`$ except with probability tending to zero. Also $`d`$ has a prime factor above $`P`$ by [the small-prime deletion](../gcd-primes/narrow.md#2-a-transfer-for-label-conditions). Apply Theorem 1 with exponent $`\epsilon/8`$ to obtain $`\log u\le 4L^{\epsilon/2}\log L`$. For the variant on a single pair, use the [small-displacement deletion](../gcd-primes/narrow.md#1-probabilities-at-one-pair).

**Corollary 3.** In [Fractional switch, Corollary 2](../fractional-switch/README.md#2-prediction-in-the-shorter-range), when $`D=1`$, lists of up to $`L^{1+10^{-5}}`$ predictions of $`|b|`$ at $`x,y`$ capture a triple with probability tending to zero. No restriction on the dyadic ranges of the pair gcd ratios is required.

In fact the hypotheses (3) there give $`W/c_*\ge N^\sigma`$. Apply Corollary 2 to both $`u_b,u_c`$, taking a diagonal sequence of exponents decreasing to zero. Then $`\log u_b,\log u_c\le L^{o(1)}`$ uniformly outside negligible probability, which gives the required list of dyadic intervals for the ratio. This application leaves the other shorter-triple cases and the unrestricted single-grid question open.

## 3. Guide

* [Narrow windows](narrow.md) uses two blocks of earlier primes. It keeps a positive mass of witnesses on the pair scale and bounds the probability of irregular level patterns.
* [Prime coordinates](coordinates.md) describes each extension using coordinates in a product of finite groups. It estimates the number of primes at which a single coordinate can carry substantial conditional mass.
* [The coupling](coupling.md) samples two extensions. It changes a single coordinate to make both hits simultaneous, with a uniform square-integrable density. Nested random subsets handle all possible numbers of prime factors without a loss for the number of scales.
* [The contradiction](coincidences.md) first rules out too many high levels. It then forces additional agreements at earlier primes beyond the ones both extensions inherit.
* [Checks](checks.md) gives finite tests.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
