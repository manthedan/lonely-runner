# Positive approximation of an election by short divisor sums

[Results](README.md) · [Fourier estimate](planes.md) · [Application](covering.md)

The two-nonzero-frequency terms of [the Fourier argument](planes.md#3-nonconstant-frequencies) can be controlled by the pair law itself. We will need a positive approximation with small **second** moment of the error, summed before squaring. This chapter supplies it using [the Ramanujan large sieve](../ramanujan-shells/README.md).

## 1. Original and approximating counts

Take at most $`N`$ distinct positive integers $`v\le N^C`$, with $`C`$ fixed. As in the [short Möbius expansion](../ramanujan-shells/truncation.md#3-polynomial-speeds), assign at most one owner $`v`$ to each reduced denominator $`q\mid v`$. For each $`v`$, count hits $`|vt-n|\le1/N`$ only at its assigned centers. Call the resulting contribution $`X_v`$.

Take $`\epsilon>0`$ fixed and small, and any fixed $`0<\lambda<1/4`$. With $`L=\log N`$ put

```math
\chi(x)=
\begin{cases}
  e\exp(-(1-x/\lambda)^{-5}) & 0\le x<\lambda,\\
  0 & x\ge\lambda,
\end{cases}\qquad
g(m)=\sum_{d\mid m}\mu(d)\chi(\log d/L).
```

Here $`\mu`$ is the Möbius function. Let $`\psi`$ be a smooth majorant of $`\mathbf1_{[-1,1]}`$ as in [the approximation step](planes.md#2-positive-mask-approximation), widening by $`N^{-\epsilon/2}`$. Use

```math
Y_v(t)=\sum_{\substack{q\text{ owned by }v\\v/q\le N^\lambda}}
\ \sum_{n\in\mathbb Z}
g(\gcd(n,q))^2\,\psi(Nv(t-n/q)).
\tag{1}
```

These counts are nonnegative. They dominate the original contributions except on the dropped denominators, since $`g(1)=1`$. We claim

```math
\left\|\sum_v |Y_v-X_v|\right\|_2=o(1).
\tag{2}
```

In particular the dropped centers affect a set of times of probability $`o(1)`$. In (1) expand the square into products at $`d,e\le N^\lambda`$. Their indicator restricts $`n`$ to multiples of $`\operatorname{lcm}(d,e)`$, so the full grid of centers then has denominator $`v/l`$, with

```math
l=(v/q)\operatorname{lcm}(d,e)\le N^{3\lambda}.
\tag{3}
```

## 2. Error off the primitive fractions

We give the modifications of [the short expansion proof](../ramanujan-shells/truncation.md). The derivative estimate there now has exponent $`6/5`$ in place of $`4/3`$. Indeed the powers $`-k-3j`$ in the derivative expansion become $`-k-5j`$, the recurrence coefficients become $`-(k+5j),5`$, and the maximized power of $`x=1/y^5`$ is $`k/5+j`$. As there, the coefficient bound $`\binom kj(6k)^{k-j}5^j`$ gives $`A_\lambda^k(k!)^{6/5}`$ after taking the supremum, including the rescaling by $`\lambda`$. Thus for $`m\le N^C`$ with $`k`$ distinct prime divisors, $`x_p=\log p/L`$,

```math
|g(m)|^2
  \le A^{k}(k!)^{12/5}\prod_{p\mid m}x_p^2
  \le (A')^k(k!)^{7/5}\prod_{p\mid m}x_p.
\tag{4}
```

For the last step use $`\prod x_p\le C^k/k!`$. Consequently the dyadic inequality (1) of that proof holds with $`|g|`$ there replaced by $`g^2`$ here. Indeed in its (6) the factorial factor is now $`(k!)^{2(7/5)-3}=(k!)^{-1/5}`$, still summable with any fixed exponential and linear factor. The same weighted Cauchy inequality applies.

In (1) here the extra contributions from nonprimitive $`n/q`$ are nonnegative. At the reduced denominator $`r=q/m`$ for $`m>1`$ the weight is $`g(m)^2`$. Apply the dyadic inequality just obtained to the summation with weights $`W_{j,R}`$ in [the proof of (7)](../ramanujan-shells/truncation.md#3-polynomial-speeds). This gives variance $`O_{C,\lambda}(\log(2+L)/L)`$ for the total extra contribution. Indeed the same real profiles occur at all reduced numerators for a given $`q,m`$, the variation is bounded absolutely and the support radius is at most $`2/(Nv)`$. Thus one may use $`j=\lfloor\log_2(Nv/2)\rfloor`$ for the [interval variance theorem](../ramanujan-shells/intervals.md), changing $`W_{j,R}`$ by at most a constant factor. The totient estimate (9) of the short expansion proof on all $`q\mid v`$ still bounds the sum on the retained denominators.

The extra mean is at most a constant times

```math
\sum_v\frac1{Nv}\sum_{q\mid v}
\sum_{\substack{m\mid q\\m>1}}\varphi(q/m)|g(m)|^2
  =\frac1N\sum_v\sum_{\substack{m\mid v\\m>1}}\frac{|g(m)|^2}{m}.
```

By (4) the inner sum on the right is bounded by

```math
\sum_{1\le k\le C L/\log 2}(A')^k(k!)^{2/5}
  \left(\sum_{p\mid v}\frac{x_p}{p-1}\right)^k=o(1).
```

Indeed the prime sum is $`O_C(\log(2+L)/L)`$ by the Chebyshev bound up to $`L`$ and $`\sum_{p\mid v}\log p\le C L`$ above it, and $`(k!)^{2/5}\le (C L/\log 2)^{2k/5}`$. This handles the nonprimitive terms in (2).

## 3. Primitive terms

For the omitted denominators $`v/q>N^\lambda`$, their total mean is at most $`2\max_v\tau(v)N^{-\lambda}`$. Their variance is also negligible by the [interval variance bound](../ramanujan-shells/intervals.md) with support radius $`1/(Nv)`$. For the retained primitive centers the effect of widening has mean $`O(N^{-\epsilon/2})`$. It tends to zero in $`L^2`$ by the [distinct-center moment bound](../distinct-tails/README.md), since the change is nonnegative and dominated by the count of distinct centers at radius $`2/N`$. The triangle inequality proves (2).
