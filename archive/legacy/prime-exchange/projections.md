# Averaging a miss over prime power shifts

[Main results and proof index](README.md)

## 1. A single prime

Use [the slow list](README.md#1-two-lists). For a positive integer $`M`$ write

```math
P_M f(t)=\frac1M\sum_{j\bmod M} f(t+j/M).
```

These projections multiply by taking lcm. In this chapter all primes and $`k`$ are fixed before sending $`N`$ to infinity. Exponents of prime powers may vary arbitrarily with $`N`$.

For any sublist $`T\subseteq H`$, prime $`p`$ and integer $`a\ge1`$ with $`\nu_p(h)<a`$ on $`T`$, we have for $`0<\delta<1`$

```math
\limsup_N\Pr\left\{\sup_{b\ge a}
(P_{p^b}F_T-e^{-m(T)})>\delta\right\}
  \le \exp(-2p\delta^2). \tag{1}
```

This uniform upper limit allows sequences of sublists and exponents.

For the proof choose independently $`p`$ random shifts, one uniformly in each residue class modulo $`p`$ among the translations $`j/p^a`$. The $`p`$ miss indicators are asymptotically independent, with marginal mean $`e^{-m(T)}+o(1)`$. Here is the verification using [the shifted Poisson law](../poisson-rows/shifts.md#1-a-shifted-law) with the internal election on $`T`$. For any two distinct classes the difference of the shifts has numerator nonzero modulo $`p`$. Average the product in each prime group of the shifted law, first replacing the difference distribution by the uniform one modulo $`p^a`$ with a loss of a factor $`p`$ on the allowed differences. Only distinct projected centers on the real line need be included. In fact if two centers have the same projection modulo one after multiplication by $`p^a`$, their difference has denominator dividing $`p^{a-1}`$ since both labels have valuation below $`a`$. An allowed shift difference cannot put them at the same lifted center.

The [distinct projected center bound](../poisson-rows/README.md#3-projection-estimates) therefore bounds the sum of the group products by $`O(p\sum_i b_i^2)=o(1)`$, where $`b_i`$ is the group size divided by $`N`$. This gives the required disjointness in expectation.

Conditional on $`t`$ the sample average has mean $`P_{p^a}F_T(t)`$. Thus for fixed $`z>0`$, by Jensen and the moment generating function of the independent limits,

```math
\limsup_N\mathbb E\exp\{z(P_{p^a}F_T-e^{-m(T)})\}
  \le \exp(z^2/(8p)).
```

For a Bernoulli variable the second derivative of the log moment generating function is at most $`1/4`$, proving the bound by integration. For $`b\ge a`$, conditional Jensen bounds the exponential at $`b`$ by projecting the exponential at $`a`$. The maximal inequality for these nested conditional expectations gives (1) with $`z=4p\delta`$. Explicitly for a finite range use the disjoint events where $`b`$ is the largest index exceeding the threshold, each measurable in $`p^b t`$ modulo one, and integrate the projected exponential on each event. Then exhaust the range.

## 2. Many cuts

In the [bands](influence.md#2-choices-from-separated-bands) choose at most one prime per band. In increasing order write them as $`q_1,\ldots,q_s`$, and set $`M_i=q_i^{a_i}`$ with arbitrary integers $`a_i\ge0`$. Start with $`H_0=H`$, and write

```math
H_i=H_{i-1}\cap M_i\mathbb Z,\qquad
L_i=H_{i-1}\setminus H_i.
```

There is an event $`E=E_{k,N}`$ independent of the choices, with
$`\limsup_N\Pr(E)=o(k^{-3})`$, such that simultaneously

```math
P_{M_i} F_{L_i}\le e^{-m(L_i)}+O_C(k^{-2})+1_E.
\tag{2}
```

Indeed, at each prime approximate the conditions $`\nu_p(h)\ge a`$ and $`\nu_p(h)<a`$ from inside, using $`O_C(k^4)`$ choices of subsets and with loss at most $`N/k^4`$ per condition. For either nested family group the possible cardinalities in bins of width $`N/k^4`$ and take the smallest member in each nonempty bin. This gives a sublist $`T\subseteq L_i`$ losing at most $`N/k^3`$ labels. The resulting miss indicator only increases, and $`m(T)\ge m(L_i)-2/k^3`$. For nonempty $`T`$ apply (1) starting at $`1+\max_{h\in T}\nu_{q_i}(h)`$, with $`\delta=k^{-2}`$. This suffices for all exponents giving that sublist. There are at most

```math
\exp(O_C(e^{12k}+k\log k))
```

choices, since the log of the product of the possible upper bounds for the primes is $`O(e^{12k})`$. All the primes exceed $`\exp(\exp(6k))`$. Thus we may in fact take

```math
\limsup_N\Pr(E)\le
  \exp\big(-\exp(\tfrac12 e^{6k})\big)
```

for large $`k`$.

Iterate (2), using $`P_{M_i}F_{H_{i-1}}=F_{H_i}P_{M_i}F_{L_i}`$ and $`m(L_i)\ge m(H_{i-1})-m(H_i)`$. For $`M=\prod_i M_i`$ this gives

```math
P_M F_H(t)\le e^{m(H_s)-m(H)} F_{H_s}(t)+O_C(k^{-1})
  +\sum_{i=1}^s P_{M_{i+1}\cdots M_s}1_E(t).
```

For completeness, the operator $`\sup_{a\ge0}P_{p^a}|f|`$ has $`L^2`$ norm at most $`2\|f\|_2`$. For finite maxima $`M_f`$ the disjoint-event argument for (1) gives $`\lambda\Pr(M_f>\lambda)\le\int_{M_f>\lambda}|f|`$. Integrate over $`\lambda`$ and apply Cauchy–Schwarz, then let the range increase. For any fixed sequence of primes, the supremum over all exponents of the projected indicator is dominated by iteration of these maximal operators, by positivity. Its squared $`L^2`$ norm is at most $`4^k\Pr(E)`$. A union bound over the prime choices shows that outside a single event of vanishing probability in the order $`N\to\infty`$ then $`k\to\infty`$, all the projected indicators in the last display are at most $`1/k^2`$. We have proved uniformly there

```math
P_M F_H(t)\le
  e^{m(H_s)-m(H)} F_{H_s}(t)+O_C(k^{-1}). \tag{3}
```

This bound, including its error term, is unchanged if $`t`$ is shifted by a multiple of $`1/M`$, since both sides are so invariant.
