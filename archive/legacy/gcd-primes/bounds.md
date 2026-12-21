# Consequences of narrowing and projection

[Main results and proof index](README.md)

Take $`0<\epsilon<1/10`$ without loss, and $`\eta=\epsilon/100`$ in [the level estimate (6)](levels.md). All implications below are in probability as in [Theorem 1](README.md#1-the-bounds).

## 1. The largest prime power

Take

```math
U=L^{3+\epsilon},\qquad Q=L^{1+\epsilon/4}.
```

The first term on the right of (6) is $`L^{-\epsilon/4}`$. Apart from $`\ell^{60}`$ the second term is at most a power of $`L`$ of exponent

```math
(1+\epsilon/4)/2+1-(3+\epsilon)(1/2-\eta)
  =-3\epsilon/8+(3+\epsilon)\eta<0.
```

Apply [the transfer (4)](narrow.md#2-a-transfer-for-label-conditions) to the label condition $`h_U(u)\ge1`$. If original witnesses with $`d\ge L^{f_N}`$ had probability bounded below on a subsequence, the left side of (6) on that subsequence would be $`\gg \ell^{-27}`$. This contradicts the two strict savings. In particular one prime power this large suffices, irrespective of how many other primes or powers divide $`u`$.

## 2. The number of primes and the full gcd

For $`U=1`$ and $`Q=L^{1/3}`$, (6) is $`O(\ell^{60}L^{2/3+\eta})`$. If the label condition $`\omega(u)\ge L^{2/3+\epsilon/2}`$ were witnessed with probability bounded below as above, (4) would give a lower bound

```math
\gg \ell^{-27} L^{2/3+\epsilon/2},
```

a contradiction. Outside the two exceptional events we have

```math
\log u\le(3+\epsilon)\ell L^{2/3+\epsilon/2}
  \le L^{2/3+\epsilon}
```

for large $`N`$. This proves (1). For any scores as in Theorem 1, their expected total on the exceptional events tends to zero by uniform integrability.

## 3. A bound over intermediate scales

The same calculation gives, simultaneously for $`0\le\theta\le3`$,

```math
h_{L^\theta}(u)\le
  L^{1-\max(1,\theta)/3+\epsilon}.
```

Indeed at fixed $`\theta`$ use $`Q=L^{\max(1,\theta)/3}`$ in (6). The right side is $`O(\ell^{60} L^{1-\max(1,\theta)/3+3\eta})`$. Use (4) as before with exponent slack $`\epsilon/2`$, then round $`\theta`$ down to a finite mesh of spacing at most $`\epsilon`$ using monotonicity. Combining this and §1 with $`\epsilon/4`$ in place of $`\epsilon`$, one also gets

```math
\sum_{p\mid u}p^{\nu_p(u)/3}
  \le L^{1+\epsilon}.
```

For this last bound group the prime powers by the exponent of $`L`$ in intervals of length at most $`\epsilon/4`$, ending at $`3`$ and $`3+\epsilon/4`$. Each group contributes at most $`L^{1+\epsilon/4+\epsilon/12}`$ and there are boundedly many groups.
