# Poisson limits from divisibility frequencies

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study simultaneous returns of integer speeds with a common limiting frequency of divisibility by a sampled integer. There is no bound on the speeds and no hypothesis of almost coverage. Outside reciprocals of prime powers, the elected hit counts are asymptotically Poisson, including joint laws for disjoint colors. For varied frequencies we also prove a conditional first-moment formula given the **entire** record of positive frequencies.

## 1. Statement

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. Take for each $`N`$ a probability law on finitely many positive integers $`D`$, and put

```math
d(S)=\Pr(D\mid v\text{ for all }v\in S).
```

For a fixed $`a\in(0,1)`$ assume the [divisibility frequency conditions](../divisibility-panels/README.md#1-the-theorem)

```math
\sup_{D\text{ in the support}}\ \sum_{p\mid D,\ p\text{ prime}}\frac1p=o(1),
  \qquad
\sum_{v\in V}|d(\{v\})-a|=o(N),
  \qquad
\sum_{v,w\in V}|d(\{v,w\})-a^2|=o(N^2).
```

At a rational center $`n/v`$ elect the least speed giving that center. Use uniform time $`t`$ modulo one. Count the elected hits $`|N(vt-n)|\le R`$ for fixed $`R>0`$. Let $`X_{N,R}`$ be this count and $`\alpha_v`$ the fraction of numerators modulo $`v`$ at which $`v`$ is elected.

**Theorem.** Suppose $`1/a`$ is not a prime power. For each fixed $`k\ge2`$, with probability tending to one no $`k`$ distinct elected hits satisfy

```math
d(\{v_1,\ldots,v_k\})>
  (a^{k-1}+a^k)/2. \tag{1}
```

The total variation distance of the law of $`X_{N,R}`$ from a Poisson law of mean

```math
\frac{2R}{N}\sum_{v\in V}\alpha_v
```

tends to zero. More generally fix finitely many colors and, for each $`v,\gcd(n,v)`$, assign a disjoint collection of intervals within $`[-R,R]`$, one possibly empty interval per color. Count a hit in a color if $`N(vt-n)`$ belongs to its interval. The joint count law has total variation distance tending to zero from the product of Poisson laws with the respective actual means.

The theorem does not assert convergence of the higher moments of the finite counts. The [triangle theorem](../panel-completion/README.md#1-the-theorem) gives (1) through $`k=3`$ also for reciprocal prime powers. The [fourth moment argument](../panel-four/README.md) gives it through $`k=4`$ away from these parameters. We leave the Poisson assertion at reciprocal prime powers open.

## 2. Excluding circuits

To prove (1), [delete labels of negligible winning mass](../divisibility-panels/README.md#3-deducing-the-theorem) as in the [triangle theorem](../panel-completion/README.md#1-the-theorem). This arranges

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}).
```

The frequency hypotheses persist with $`N`$ unchanged. At any fixed radius the probability of losing an original winner is negligible. Every surviving original winner remains elected, so it suffices to prove (1) on the pruned lists.

Suppose (1) occurs with probability bounded below by a positive constant along a subsequence. Use [the countable family of cells](../panel-four/windows.md) including the original window. Each cell observes returns at a translated and rationally rescaled time. Add the extra offsets of [Marked finite lists](orders.md) and take a joint subsequential limit. Equal centers with translations accounted for are identified. The resulting countable simple matroid $`W`$ satisfies

```math
d(S)=a^{r(S)}
```

for every finite set $`S`$ of points, with these values realized as intersection probabilities of a family of events. The threshold in (1) is strictly between successive rank values, so the original window has a dependent set with positive limiting probability. Almost surely every three distinct points of that window are independent by the triangle theorem. Thus $`W`$ has a circuit of size at least four with positive probability.

* [Marked finite lists](orders.md) equips $`W`$ with an order of prime valuation levels. In each circuit the minimum is tied and tied levels are designated frequent. No isomorphism-invariant finite list of independent third points at a pair can contain a point below both. When the smaller level in the pair is frequent the whole list must be empty.
* [Extracting families](petals.md) uses disjoint sets whose ranks drop on adjoining a finite set. From such sets we extract a family for which any two members form a circuit. Averaging intersection indicators adjoins a point in all their closures, preserving the event law.
* [Rich lines](links.md) applies these tools starting from any circuit of size at least four. A finite obstruction to finding disjoint completions would give a forbidden list. Two rounds of adjoining points give lines with interior points. After taking minors we get arbitrarily many triangles independent of one another, with every pair from different triangles joined by a line with an interior point.
* [Growth by contractions](growth.md) uses fresh triangles to obtain at least $`2^n-1`$ different points at rank $`n`$ in finite minors. This contradicts the [quadratic bound](../divisibility-panels/growth.md#1-a-minor-closed-class) when $`1/a`$ is not a prime power.

This contradiction proves (1).

## 3. Counts and colors

Return to the original lists without any deletion. Retain the colors in a limiting law of the [rank construction](../divisibility-panels/rank.md), with the means of all color counts converging to $`m_i`$. Include an uncolored category as a mark when needed. Almost surely every subset of the hits is independent by (1), applied at every fixed size. The means of the limiting counts are the $`m_i`$ by uniform integrability.

The [projection identity (5)](../divisibility-panels/rank.md#1-sampling-divisors) there holds with any single color as the outside count and mean, allowing all colors in the test of the inside record. Indeed the [projection estimate](../projection-cuts/README.md#1-the-projection-theorem) applies directly to the color intervals with election weights. Dropping factors of the sampled divisors from the gcd for the inside test can only change the color or election if the numerator is divisible by a sampled prime, at the same negligible raw cost as there. Under shifts by $`j/G`$ at inside labels, the change in the numerator leaves the real error $`N(vt-n)`$ unchanged. The means over sampled divisors still concentrate by the same single and pair hypotheses, since each label contributes at most $`2R/N`$.

Consequently the expected number of ordered tuples of different hits with any prescribed sequence of colors is the product of their limiting means. Indeed apply [identity (7)](../divisibility-panels/rank.md#2-the-rank-and-its-moments) with the preceding color requirements as tuple test and the last color as outside count. Every extension by a different point is independent. This proves the assertion by induction. Only moments of the limiting record are used.

Write $`X_i`$ for the limiting color counts. Disjointness gives the mixed falling factorial moments from the tuple formula. Expanding at $`s_i\ge0`$ by monotone convergence gives

```math
\mathbb E\prod_i(1+s_i)^{X_i}
  =\exp\Big(\sum_i m_i s_i\Big).
```

This determines the product Poisson law. The full-window statement follows with one color. On the discrete count space convergence in law to this product implies convergence in total variation, by restricting to a finite set of arbitrarily large limiting probability. The product Poisson laws with the original means also converge to it. The means are bounded, so the subsequence argument proves the total variation assertions without any assumption that the means converge.

## 4. Further conditioning and checks

[Conditioning on the full record](profiles.md) treats the setting of [Divisor profiles](../divisor-profiles/README.md#2-the-profile-theorem). In particular, even with reciprocal prime powers present, frequency-zero counts have their original means conditional on the entire record of all positive frequencies. At one time the interior frequencies treated by our theorem give a Poisson process of frequencies independent of the remaining positive-frequency record.

Run the [finite checks](check.py) with standard Python, with assertions enabled.

~~~sh
python3 -IB check.py
~~~

These checks illustrate the finite identities and constructions. The limiting arguments and the growth bound enter separately.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
