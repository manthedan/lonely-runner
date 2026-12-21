# From almost covers to finite fields

[Statements and proof index](README.md)

We prove [Theorem 3](README.md#2-almost-covers). Put $`P=N^2`$ and take primes $`p\in[P/5,P/4]`$ uniformly. The prime number theorem gives $`\asymp P/\log P`$ choices. For large $`N`$ each nonzero integer of magnitude at most $`N^6`$ has only a bounded number of prime divisors in this range. All estimates in this chapter use $`\epsilon`$ fixed. We can decrease it to ensure $`0<\epsilon<1`$.

## 1. Energies

The expected number of labels divisible by $`p`$ is $`O(N\log P/P)=o(1)`$. The expected number of distinct pairs identified modulo $`p`$ is $`O(N^2\log P/P)=o(N)`$. This gives the size and nonvanishing claims outside a negligible fraction, using Markov with a slowly growing factor.

The expected number of additional additive relations, counted on ordered quadruples from $`V`$, is $`O(N^4\log P/P)=o(N^3)`$ by considering the prime divisors of each nonzero difference of pair sums. Therefore the additive energy after reduction remains $`o(N^3)`$ for all but a vanishing fraction of primes. For products the same error is $`N^{2+o(1)}`$. The integer multiplicative energy is also $`N^{2+o(1)}`$ or smaller, by fixing the first product and using the divisor bound for integers of polynomial size. This proves the two energy requirements simultaneously for all but a vanishing fraction, again by Markov. Identifications can only decrease the counts when passing from the list of images to the image set.

## 2. Time sampling

Set $`M=N^{3-\epsilon}`$, $`\zeta=N^{-\epsilon/2}`$ and $`L=MN/\zeta=N^{4-\epsilon/2}`$. Let $`f`$ be the indicator on the time circle of

```math
\|v t\|>(1-\zeta)/N\qquad\text{for all }v\in V.
```

Convolve with the probability density of the sum of two independent uniform real variables on $`[-1/(2L),1/(2L)]`$, reduced modulo one. The resulting function $`F`$ majorizes the miss indicator at radius $`1/N`$, since shifting a time by at most $`1/L`$ changes any tested phase by at most $`\zeta/N`$. Also

```math
\int F=\int f\le p_N(V)+2\zeta=o(1).
```

Use the Fourier coefficients $`\widehat f(n)=\int f(t)e^{-2\pi i n t}\,dt`$. We have

```math
|\widehat F(n)|\ll
\min(1,L^2/n^2)|\widehat f(n)|\qquad(n\ne0).
```

In particular the Fourier series converges absolutely. Sampling on the grid of denominator $`p`$ gives

```math
\left|\frac1p\sum_{a=0}^{p-1} F(a/p)-\int F\right|
  \le \sum_{n\ne0,\, p\mid n}|\widehat F(n)|.
```

The probability that $`p`$ divides $`n\ne0`$ is $`O(\log(2|n|)/P)`$ by multiplying the possible prime divisors, with no size restriction on $`n`$. Thus the expected right hand side is

```math
\ll \frac1P
  \left(\sum_n|\widehat f(n)|^2\right)^{1/2}
  \left(\sum_{n\ne0}
  \min(1,L^4/n^4)\log^2(2|n|)\right)^{1/2}
  \ll \frac{\sqrt L\log(2L)}P=o(1)
```

by Parseval and a dyadic sum. The miss proportion on the nonzero grid therefore tends to zero for all but a vanishing fraction of primes. Restricting to primes with no zero image, the complementary proportion is exactly $`|\pm[K]/A|/(p-1)`$. Multiplying a uniform nonzero residue by $`1/e`$ leaves its law unchanged for any fixed $`e\in[T]`$, which proves all assertions of Theorem 3.
