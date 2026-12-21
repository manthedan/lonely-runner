# Retained mass and three nearby times for Lonely Runner almost covers

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers, with $`N\to\infty`$. Suppose that $`V`$ almost covers at radius $`1/N`$, meaning that for uniform time $`t`$ on the unit circle,

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V)\to0.
```

No bound on the sizes of the speeds is assumed. We give two independent improvements using the [marked pair estimates](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers).

## 1. A strict retained mass bound

At each rational center $`n/v`$ keep only the interval of the least speed occurring there, of length $`2/(Nv)`$ if that speed is $`v`$. Let $`M_V`$ be the sum of these retained lengths, counting overlaps between different centers with multiplicity. Write $`g[AN]=\{gj:1\le j\le AN,\ j\in\mathbb N\}`$.

**Theorem 1.** If for every fixed $`A`$ one has $`\sup_{g\ge1}|V\cap g[AN]|=o_A(N)`$, then

```math
\boxed{\displaystyle\liminf_{N\to\infty}M_V\ge\frac32+2^{-280}.}
```

In particular $`\liminf |V|/N\ge3/4+2^{-281}`$. The theorem applies when the additive energy $`E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}`$ is $`o(N^3)`$, since a subset of $`g[AN]`$ of size $`cN`$ contributes at least $`(cN)^4/(2AN)`$ to $`E(V)`$ by Cauchy–Schwarz.

[The proof by clipping and dilation](clipping.md) starts from the earlier lower bound $`3/2`$. A pair of very close centers must leave some of the available length unused. Dilation by a prime moves the pair into a region where the clipping estimate would need nearly every pair to be consecutive. We count how much mass this allows at intermediate interval lengths, then control the two extreme ranges by quantitative smoothing.

## 2. Pairs and weighted triples

Suppose $`E(V)\le N^{3-\kappa}`$ for some fixed $`0<\kappa<1`$. Define

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\quad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)},\quad
\beta=\frac{78718438967}{28679389425}.
```

**Theorem 2.** For each row of the table and all sufficiently large $`N`$, at least $`\delta_{\mathrm{pair}} N^2`$ ordered pairs satisfy

```math
\boxed{\displaystyle N^{1+5\cdot10^{-7}}<H(x,y)\le N^{\beta-\epsilon},
  \qquad H(x,y)\ge N^{1+\kappa-o(1)}.}
```

Also all the conclusions of [the weighted triple theorem](../triple-heights/README.md#1-results) hold with weight at least $`\delta_{\mathrm{weight}} N^2`$ and upper cutoff $`D\le N^{\beta-\epsilon}`$. In particular the triples use three disjoint subsets of speeds. Their weights are at most the reciprocal of the shortest relation height, and their loads at either pair including the first position are at most one.

| Exponent saving $`\epsilon`$ | $`\delta_{\mathrm{pair}}`$ | $`\delta_{\mathrm{weight}}`$ |
|---:|---:|---:|
| $`2^{-52}`$ | $`.00024`$ | $`.000001`$ |
| $`2^{-60}`$ | $`.00165`$ | $`.000010`$ |
| $`2^{-77}`$ | $`.00283`$ | $`.000017`$ |

[The three-time calculation](three-times.md) increases the capped surplus from $`9461/640000`$ to $`13/124`$. It counts interval hits at three equally spaced times. A quadratic inequality uses stationarity of the three totals, and only first and second moments of six counts are needed. [The endpoint argument](endpoint.md) uses [the nine-row height bound](../nine-rows/README.md) and projects to ordered pairs before the coloring step. This proof is independent of Theorem 1.

The limiting thresholds in $`N`$ are ineffective. These necessary conditions on almost covers leave the Lonely Runner conjecture open.

## 3. Finite calculations

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_clipping.py
python3 -IB check_turnover.py
python3 -IB check_score.py
```

* [Clipping checks](check_clipping.py) test 7,280 label masks, 174,090 surviving center images, 600 displacement comparisons and the numerical bounds in the separated scale argument.
* [The integer calculation](check_turnover.py) checks 7,560 states after the reduction of large counts. **This finite inequality is part of the proof.** It also checks the rational endpoint identities.
* [The score calculation](check_score.py) checks the three rows of the table by rational arithmetic with outward rounding.

The finite tests do not verify the limiting arguments or their mathematical inputs.
