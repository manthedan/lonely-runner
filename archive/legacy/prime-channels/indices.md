# Exact additivity at all hidden primes

[Overview](README.md)

Use the [notation and hypotheses](posteriors.md#4-estimates-simultaneous-over-independent-labels) of the posterior lemmas. The list of pairwise coprime moduli may have any finite length, growing without restriction. Let $`C_S`$ be the approximating coset from [the compactness lemma](compact.md#1-the-hidden-coordinate-setting) for the product modulus $`m_S`$ and the actual labels, with exponent vector $`e(S)`$. Take an arbitrary default on failure. At total variation accuracy below $`1/4`$ the coset is unique, since distinct cosets have uniform probabilities at distance at least $`1/2`$. Take $`C_\varnothing`$ to be the full integral tail.

The vectors $`e_i(Y_{m_i})`$ of [the one-label lemma](posteriors.md#5-the-one-label-indices) will be abbreviated to $`v_i`$. They have intrinsic definitions even at individual label values of small probability. We prove

```math
e(I)=\sum_{i\in I} v_i \tag{7}
```

with probability tending to one. In particular

```math
\prod_{i\in I}\frac{\prod_\ell\ell^{(v_i)_\ell}}{m_i}
\ \longrightarrow\ 1 \tag{8}
```

in probability. The same conclusions hold for each prescribed or independently randomized sublist with the same choices of cutoff and accuracy, by uniformity in the deterministic sublist. Our proof uses coincidences of cosets only when both charts have small total variation error.

## 1. A uniformly sampled edge

Choose $`S`$ by independent fair coins, independently of all other data. Let $`i`$ be any index selected before the coins are tossed, possibly using $`X`$, any of its observations or additional randomness independent of those coins. Then

```math
e(S\cup\{i\})-e(S\setminus\{i\})=v_i \tag{9}
```

with probability tending to one, uniformly in that selection.

To prove this, put $`S_0=S\setminus\{i\}`$ and $`S_1=S\cup\{i\}`$. The sampled environments at these endpoints are both tight in $`L^1`$, since either subset law is dominated by twice the uniform law even given the full data. As in [the proof of the one-label lemma](posteriors.md#5-the-one-label-indices), the two estimates for all remaining realized labels hold at the first endpoint. At a uniform subset they hold by stationarity and independence of unused labels, and domination transfers them to $`S_0`$. Thus on these endpoints the relative affine map produces an integral tail image whose index vector satisfies (6) for the label of $`i`$. By uniqueness and invariance this is $`v_i`$.

For precision, the comparisons can use the very affine maps identifying each selected representative with the original conditional environment. For a uniform subset, the weak convergence test needed for this comparison holds in probability by [§2 of compactness](compact.md#2-weak-convergence-of-conditional-samples), also allowing the empty set. It transfers to each endpoint by domination. Therefore outside a set of vanishing probability the affine maps from these endpoints to the original coordinates carry the integral tails onto $`C_{S_0},C_{S_1}`$ respectively. This follows from the deterministic argument in that lemma and uniqueness at small error. Composing the first map with the relative map gives the second, so ordinary multiplicativity of local determinants gives (9). All compactness uses can be made jointly, first fixing compact families and cutoffs exactly as in the one-label lemma.

## 2. Simultaneous posterior comparisons

For an independent random half of the hidden primes $`A`$ above $`M`$, the comparisons of [§3 of the posterior lemmas](posteriors.md#3-reading-a-subgroup-index-from-the-posterior) give

```math
W_{S,A}=L_A(e(S))+o_{\Pr}(1) \tag{10}
```

for any independently chosen subset $`S`$, including the full list. The density comparison for the source is now at an unconditional sample, so it costs just one total variation error. The same estimate holds on both endpoint subsets in §1 by domination, even if $`i`$ depends on $`A`$. Take $`i`$ maximizing $`|W_{m_i,A}-L_A(v_i)|`$ and use (3), (9), (10). We obtain

```math
\max_{i\in I}|W_{m_i,A}-L_A(v_i)|=o_{\Pr}(1). \tag{11}
```

This treats arbitrary many indices with no sum of individual error bounds.


## 3. A rounding observation

Suppose $`x_i`$ are finite arrays of real numbers with $`\max_i |x_i|\to0`$. Choose $`\theta`$ uniformly from $`[1/4,3/4]`$ and take independent Bernoulli choices $`i\in S`$ of parameter $`\theta`$ conditionally on $`\theta`$. Suppose

```math
\operatorname{dist}\left(\sum_{i\in S}x_i,
  \mathbb Z\right)\to0
```

in probability. Then $`\sum_i x_i\to0`$.

Indeed, the conditional characteristic function

```math
\prod_i(1-\theta+\theta e^{2\pi i x_i})
```

has average tending to one. Its squared magnitude is bounded by $`\exp(-c\sum_i x_i^2)`$ for an absolute $`c>0`$, by the individual squared magnitudes $`1-4\theta(1-\theta)\sin^2(\pi x_i)`$. Thus $`\sum_i x_i^2\to0`$. The thinned sum now differs from $`\theta\sum_i x_i`$ by a term tending to zero in mean square. The average of $`e^{2\pi i\theta t}`$ on this interval tends to zero at infinity and has real part strictly below one for every nonzero $`t`$. Hence $`\sum_i x_i\to0`$. The conclusion extends to random arrays, with convergence in probability and the thinning independent of the arrays. For example apply the deterministic argument along further subsequences where the maximum and the conditional expected distance to the nearest integer tend almost surely to zero.

## 4. Proof of (7)

Choose the first prime $`\ell`$ witnessing a difference in (7), using any fixed prime above $`M`$ as a default if none exists. This only uses the environment and labels. Draw the random hidden set $`A`$ and form $`A^+=A\cup\{\ell\}`$, $`A^-=A\setminus\{\ell\}`$. Both laws are dominated by twice the original one conditionally on the environment and sample. Thus (10), (11) apply at both choices.

Put

```math
x_i=\frac{W_{m_i,A^+}-W_{m_i,A^-}}{\log\ell}
  -(v_i)_\ell.
```

By (11) the maximum absolute value tends in probability to zero. For the thinning $`S`$ of §3, independent of all these choices, (3) and (10) give

```math
\sum_{i\in S}x_i=e(S)_\ell-
  \sum_{i\in S}(v_i)_\ell+o_{\Pr}(1).
```

The same holds with $`I`$ in place of $`S`$. Since the displayed difference is integral, §3 forces $`\sum_{i\in I}x_i\to0`$ in probability. The full-list integer difference must therefore vanish with high probability. This proves (7) by the choice of $`\ell`$ and proves (8) by (2).
