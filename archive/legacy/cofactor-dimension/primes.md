# Prime factors of a displacement after removing the common divisor

[Main results and proof index](README.md)

We use the [notation and hypotheses](README.md#1-a-finite-bound) of Theorem 1. The aim here is to prove

```math
\Pr\{\text{some triple in (1) has }
\#\{q\text{ prime}:q\mid c,\ R^{e^{-h}}<q\le R^C\}
  > 5h^{3/4}\}\ll h^{-1/8}. \tag{1}
```

The same estimate holds even if the lower bound on $`c`$ is omitted.

## 1. The two prime ranges

Set $`b_0=\exp(h^{1/16})`$, $`b=5b_0`$ and

```math
\begin{aligned}
  A_h&=\{q\text{ prime}:e^{-h}<\log_R q\le h^{-8}\},\\
  B_h&=\{p\text{ prime}:h^{-4}<\log_R p\le b\}.
\end{aligned}
```

Write $`a=\sum_{A_h}1/q=h+O(\log h)`$ and $`b_*=\sum_{B_h}1/p=O(h^{1/16})`$ by Mertens' estimate. Each $`q`$ in the first set exceeds $`\exp(U^3)`$ and $`\log q\le h^{-4}\log p`$ throughout the two sets.

The displacement bound for an individual pair with $`H=H(v,w)`$ is $`1\le |D|\le W=2sH/N`$ in a window of radius $`s/N`$ at distinct centers. The probability for each particular displacement at this pair is $`O(s^2/(N^2 W))`$, as in [the prime comparison](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair). In particular at radius $`T/N`$ the probability of some such pair with $`m\mid D`$ is $`O(1/m)`$ for each $`m\ge1`$, by counting multiples of $`m`$ and summing over speeds. Uniformly for $`0<z\le b`$ this gives

```math
\mathbb E\sum_{\text{pairs}}
\sum_{p\le R^z}\nu_p(|D|)\log_R p\ll z. \tag{2}
```

Indeed the same multiplicity bound holds for the expected number of ordered individual pairs with $`m\mid D`$, and $`\sum_{p\le x}\log p/(p-1)\ll\log x`$ for $`x\ge2`$ by the elementary prime bound.

Except with probability $`O(h^{-1/8})`$ every $`d`$ of interest has a prime factor in $`B_h`$. Indeed for $`d\le R^b`$ this follows from (2), with cost $`O(h^{-4}/\delta)`$. Otherwise $`c\le R^C`$ and $`W>R^{5b_0}`$ at $`s=T`$. Every prime in $`(R^C,R^{b_0}]`$ dividing the displacement must divide $`d`$. Their reciprocal sum $`m`$ is $`\asymp h^{1/16}`$ for large $`h`$. The number of such primes dividing a uniform integer up to $`W`$ has fourth centered moment about $`m`$ of order $`O(m^2)`$. To see this, compare with independent indicators of probabilities $`1/p`$. In that model the expansion of the fourth centered moment has only terms using a single prime or two different primes twice, giving $`O(m+m^2)`$. For the integers, each intersection of up to four of the divisibility events differs by $`O(1/W)`$ from its independent probability by counting multiples, even with repeated indices. Thus the additional error is $`O(R^{4b_0}/W)`$. The individual displacement estimate and summation over pairs now give probability $`O(m^{-2})`$ for the exception, as asserted.

Also, at all pairs the number of prime factors of $`|D|`$ in $`R^{h^{-8}}<p\le R^C`$ is at most $`h^{3/4}`$ apart from probability $`O(h^{-3/4}\log h)`$ by the same multiple count and Mertens' estimate. We must control what happens in $`A_h`$ when just **one** prime in $`B_h`$ divides $`d`$.

## 2. Two selections

Use [the pair integral and selection](../common-factors/projection.md), writing $`\mathcal E_s`$ for $`s^{-2}`$ times the expected sum over ordered pairs of distinct centers in the window $`s/N`$, and $`Y^{[p]}`$ for the selected returns in a configuration $`Y`$ with a distinguished pair. Write $`I_q`$ for successful selection, equivalently agreement of at least one choice of representatives at that pair. For $`X`$ the number of centers in $`Y`$, use

```math
\begin{aligned}
  m^+ &= \sum_{q\in A_h} I_q,\qquad
    m^- = \min_{v,w}\omega_{A_h}(D_{vw}),\qquad
    G_A = |m^+-a|+m^+-m^-,\\
  M &= \min(K,(X-2)_+),\qquad
    U_A=\sum_{q\in A_h}\big(I_q M-M(Y^{[q]})\big).
\end{aligned}
```

The minimum is over representatives at the two centers and $`\omega_{A_h}`$ counts prime divisors in $`A_h`$. Use zero contribution from an empty selection. For $`K\ge1`$ we claim

```math
\mathcal E_T\sum_{p\in B_h}(U_A+G_A)(Y^{[p]})
  \ll K\sqrt h\, h^{1/16}. \tag{3}
```

Here are the changes to [the two-selection bound](../common-factors/full.md#1-the-loss-in-a-second-selection), with the estimates given explicitly because the ratio of the two reciprocal sums now diverges.

**Prime counts.** For any representatives at $`s=T/p`$, $`p\in B_h`$, the same proof as [the comparison (3)](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair) gives

```math
\sum_{p\in B_h}\frac1p\,\mathcal E_{T/p}
|\omega_{A_h}(D)-a|
  \ll b_*\sqrt h+h^{-3}. \tag{4}
```

At $`W\ge(\max A_h)^4`$ the first absolute moment on $`1\le |D|\le W`$, normalized by $`W`$, is $`O(\sqrt h)`$ by expansion of the variance. For $`1\le W<(\max A_h)^4`$ the bound $`O(h)`$ suffices. For each fixed speed pair, the latter range has $`\log p`$-length at most $`4h^{-8}\log R`$ inside $`\log p\ge h^{-4}\log R`$, with reciprocal sum $`O(h^{-4})`$ by the prime upper bound on dyadic intervals. Smaller $`W`$ gives no pairs. These estimates count even all individual pairs, so they apply in particular to the minimum $`m^-`$.

**Changing a window.** For $`F(s)`$ nonnegative, bounded by $`B`$, with $`s^2 F(s)`$ nondecreasing, we have uniformly for $`q\in A_h`$

```math
\left|\sum_{p\in B_h}\frac{F(T/p)-F(T/(pq))}p\right|
  \ll B h^{-4}. \tag{5}
```

Indeed [the prime shift calculation](../common-factors/comparison.md#2-shifting-the-average-over-later-primes) with $`u=\log p`$ now starts at $`u_0=h^{-4}\log R`$. The variation of $`F(Te^{-u})`$ and its translate on each unit interval is $`O(B)`$. Replacing the reciprocal-prime measure by $`du/u`$ costs $`O(B/u_0)`$ in total, using the same prime number theorem remainder. Translating the integral costs $`O(B\log q/u_0)`$. Both bounds suffice.

**Sum over the later primes.** Write $`\mathcal L f=\sum_{p\in B_h}p^{-1}\mathcal E_{T/p} f`$. By [projection (6)](../common-factors/projection.md#3-exact-change-of-variables) and (5) with $`F(s)=\mathcal E_s1`$ we have

```math
|\mathcal L(m^+-a)|\ll a h^{-4}.
```

Using (4) for $`m^-`$ and $`m^+\ge m^-`$ gives

```math
\mathcal L G_A\ll\sqrt h\, h^{1/16}. \tag{6}
```

The possible change on cutting levels at $`q`$ in the $`T/(pq)`$ window costs at most $`O(Kq^{-1/100})`$ in that pair integral by [the irregularity estimate](../common-factors/windows.md#1-rare-level-patterns). Its hypothesis $`1+\log^+(p/T)\le q^{1/1000}`$ holds since $`p\le R^b`$ and $`q>\exp(U^3)`$. Outside irregularity all centers survive the cut at the lesser of the two maximal levels. When there are at least three centers at most one is higher than the common minimum. When there are just two the count $`M`$ vanishes.

Thus [projection (5)](../common-factors/projection.md#3-exact-change-of-variables) followed by (5) here with $`F(s)=\mathcal E_s M`$ gives

```math
\left|\mathcal L\sum_{q\in A_h}M(Y^{[q]})-a\mathcal L M\right|
  \ll K\left(a h^{-4}+b_*\sum_{q\in A_h}q^{-1-1/100}\right).
```

Both uses of (5) satisfy the required monotonicity by inclusion of returns. Since $`0\le M\le K`$, (6) now yields

```math
\mathcal L U_A\ll K\sqrt h\, h^{1/16}.
```

Finally project at $`p`$ from the original width $`T`$. Agreement tests and level cuts at $`q\ne p`$ on the selection are preserved at the new coordinates. In fact to test any eligible return one can compare it with a distinguished return at the $`q`$ cut. The resulting comparison uses just divisibility of its displacement by $`q`$. Thus the left side of (3) is the corresponding sum of narrower pair integrals on the cut configurations at $`T/p`$. Outside irregularity at $`p`$ nothing is lost. At irregularity, $`G_A`$ cannot increase on restriction preserving the pair, since $`|u-a|+u`$ is nondecreasing and $`m^-`$ cannot decrease. Also $`U_A`$ on the restriction is at most $`K m^+`$ on the full configuration, bounded by $`K(a+G_A)`$. The extra cost is therefore bounded by

```math
O\left(K\mathcal L G_A+
  K a\sum_{p\in B_h}p^{-1-1/100}\right),
```

again using the irregularity estimate. This proves (3).

## 3. Reconstructing the factors

Take $`K=\lceil h^{1/16}\rceil`$. The probability $`X_T>K`$ is $`O(K^{-2})`$ by the [pair bound](../common-factors/projection.md#1-windows-and-pair-integrals). The probability of divisible returns at two distinct centers at any prime of $`B_h`$ is $`O(\sum_{p\in B_h}p^{-2})`$. Outside those exceptions, if $`p\in B_h`$ divides $`d`$, all three centers and their designated returns survive the same selection at $`p`$ for any of the three choices of distinguished pair.

Let $`Z`$ denote the nonnegative integrand summed over pairs and primes in (3), before multiplying by $`T^{-2}`$. In the common selection the [reconstruction inequality (4)](../common-factors/full.md#2-reconstructing-a-triple) gives

```math
a-\omega_{A_h}(d)\le 2Z.
```

Indeed the number of successful tests at our distinguished pair is at least $`a-G_A`$. The loss of the third center costs one in $`U_A`$ at every such test, since the cap is inactive. On the successes keeping that center, failure of any of the three designated pairs to agree costs one in $`m^+-m^-`$ for that pair. Thus only the three terms for the common selection are needed. By Markov and (3) this loss exceeds $`h^{3/4}`$ with probability

```math
O(K h^{-1/4}h^{1/16})=O(h^{-1/8}).
```

For each individual pair $`\omega_{A_h}(|D|)\le a+h^{3/4}`$ outside another exceptional event of probability $`O(\exp(-c_0\sqrt h))`$ over **all** pairs, for a constant $`c_0>0`$. This is [the exponential estimate (1)](../common-factors/comparison.md#1-counting-prime-factors-on-one-pair) with argument a small constant times $`h^{-1/4}`$. Also, no prime exceeding $`R^{e^{-h}}`$ divides any such displacement twice except with probability $`O(\sum_{q>R^{e^{-h}}}q^{-2})`$. Consequently $`\omega_{A_h}(c)\le 2h^{3/4}`$ outside the combined exceptions. The bound above $`A_h`$ in §1 proves (1).
