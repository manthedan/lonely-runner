# Comparing the step and denominator sums

[Main results and proof index](README.md)

Use the notation of [the theorem](README.md#1-results). Fix a small $`0<\eta<1/100`$ and a large stage index $`m`$. Let

```math
K=\log m,\qquad J=\lfloor\log K\rfloor,\qquad
G_m=G(2^m),\qquad j_0=\lceil J e^{-G_m}\rceil.
```

The ranges below use $`j_0\le j\le J`$ and

```math
S=\sum_{j=j_0}^J\frac1j\sim G_m.
```

Indeed $`G_m\le\log J+o(1)`$ for all large $`m`$. When $`j_0`$ diverges the integral comparison gives $`S=G_m+O(1/j_0)`$, and for bounded $`j_0`$ both sides are $`\log J+O(1)`$.

## 1. A family of divisors

Let $`k`$ be any integer in $`[K/(4\nu),K/\nu]`$. All asymptotic estimates below are uniform in this interval. Write

```math
\begin{aligned}
  p_j&=e^{\eta j} k\log k,\\
  n_j&=\lfloor(1-2\eta)\eta e^{\eta j} k\rfloor,\qquad
    l_j=\left\lfloor\frac{k}{\eta S j^2}\right\rfloor.
\end{aligned}
```

Choose $`n_j`$ distinct primes in the interval $`[p_j,e^\eta p_j)`$ for each $`j`$.
There are enough primes by the prime number theorem since $`\log p_j\le(1+\eta+o(1))\log k`$ and

```math
\frac{e^\eta-1}{1+\eta}>(1-2\eta)\eta.
```

Write $`P_0`$ for the product of all the chosen primes and $`P=P_0^\nu`$. Then

```math
\log P\ll k^{1+\eta}\log k,\qquad
\sum_{u\mid P,\ u\ \mathrm{prime}}\frac1u\le
  \sum_j\frac{n_j}{p_j}\le 2\eta. \tag{1}
```

Here $`e^{\eta J}\ll k^\eta`$. We also have $`l_j\to\infty`$ and $`l_j/n_j=o(1)`$ uniformly. For the latter use $`l_j/n_j\ll_\eta 1/(S j^2 e^{\eta j})`$ and the fact that either $`S`$ or $`j_0`$ tends to infinity.

In each range take a set of $`l_j`$ primes, called the positive set. If $`\nu=2`$ also take a disjoint set of the same size, called the negative set. Let $`R_+`$ and $`R_-`$ be the products over all ranges of the selected positive and negative primes respectively, with $`R_-=1`$ for $`\nu=1`$. The steps in the family $`\mathcal S`$ are

```math
s=P_0^{\nu-1} R_+/R_-.
```

These are distinct integers dividing $`P`$. Their number $`M`$ and our scale $`h`$ satisfy

```math
\begin{aligned}
  M&=\prod_j\prod_{a=0}^{\nu-1}\binom{n_j-a l_j}{l_j},
  &\log M&\sim \nu k,\\
  h&=\sum_j \sqrt{\frac{l_j n_j}{p_j}},
  &h&\sim\sqrt{\frac{(1-2\eta)k S}{\log k}}.
\end{aligned} \tag{2}
```

For $`\log M`$, each term in a range is $`l_j(\eta j+O_\eta(1+\log j+\log(1+S)))`$, by the elementary binomial bounds. The main terms for a single set sum to $`k+O_\eta(J^2)`$ and the errors sum to $`o(k)`$. To see the latter, divide by $`k`$ and use

```math
\frac1S\sum_{j\ge j_0}
  \frac{1+\log j+\log(1+S)}{j^2}=o(1)
```

in both cases for $`G`$. The formula for $`h`$ follows by substitution. In particular $`J\log k=o(h)`$.

When $`\nu=1`$, the logarithm of any step is at most

```math
\sum_j l_j(\log p_j+\eta)
  \ll_\eta \frac{k\log k}{S j_0}
  \ll_\eta \frac{K e^{G_m}}{G_m}. \tag{3}
```

In the case $`\nu=2`$ we will instead use (1).

## 2. Two sums on the same family

Take $`Q`$ uniform modulo $`P`$ and write $`b_s(Q)=\gcd(s,Q)/\sqrt s`$. For each $`s\in\mathcal S`$ we claim

```math
\begin{aligned}
  \sum_{t\in\mathcal S}\frac{\gcd(s,t)}{\sqrt{st}}
  &\le e^{2\nu h},\\
  e^{(4-2\eta)\nu h}
  &\le\sum_{t\in\mathcal S}\mathbb E b_s(Q)b_t(Q)
    \le 2 e^{4\nu h}
\end{aligned} \tag{4}
```

for all sufficiently large $`m`$.

For a prime $`u\mid P`$ let $`a\le a+d`$ be the exponents of this prime in the two steps, in either order. The two kernels have local factors

```math
u^{-d/2},\qquad
u^{-d/2}\left(1+d(1-1/u)
  +(1-1/u)\sum_{i=0}^{a-1} u^{i-a}\right).
```

This follows for the second kernel by conditioning on the valuation of $`Q`$ through $`a+d`$, with independence across primes by the Chinese remainder theorem. The parenthesis is at most $`(1+1/u)2^d`$, is at least one for $`d=0`$, and is at least $`2-1/u`$ for $`d=1`$.

In each range, regard the $`\nu`$ sets of the first step as fixed. Write $`b`$ for the number of exchanges in one of these sets to produce the corresponding set of the second step. The total of $`d`$ over primes in the range is twice the sum of the exchange counts over the $`\nu`$ sets. A change of sign counts twice. For upper bounds drop the disjointness constraint on the resulting sets. For any $`z\ge0`$,

```math
\sum_b \binom{l_j}{b}\binom{n_j-l_j}{b} z^{2b}
  \le \sum_{b\ge0}\frac{(z\sqrt{l_j n_j})^{2b}}{(b!)^2}
  \le e^{2z\sqrt{l_j n_j}}.
```

Taking $`z=1/\sqrt{p_j}`$ for the first kernel and $`z=2/\sqrt{p_j}`$ for the second, with $`\prod_u(1+1/u)<2`$ by (1), proves the upper bounds.

For the lower bound in the second kernel set

```math
z_j=\frac{2-1/p_j}{\sqrt{e^\eta p_j}},\qquad
b_j=\lfloor z_j\sqrt{l_j n_j}\rfloor.
```

In each of the $`\nu`$ sets exchange exactly $`b_j`$ primes for new ones, choosing the new primes in the initially unused set and all distinct. Then only $`d=0,1`$ occur. We have $`b_j\to\infty`$ uniformly by (2) and the formula for the summands, and $`b_j/l_j=o(1)`$ since $`b_j^2/l_j\ll n_j/p_j\ll 1/\log k`$.
Range $`j`$ contributes at least

```math
\left(\binom{l_j}{b_j}
  \binom{n_j-\nu l_j-\nu b_j}{b_j}
z_j^{2b_j}\right)^\nu.
```

The logarithm of the parenthesis is $`(2+o(1))b_j`$ uniformly, by
$`\log\binom nb=b\log(n/b)+b+O(b^2/n+\log(b+1))`$ for $`b=o(n)`$. Summing gives the lower exponent $`(4e^{-\eta/2}+o(1))\nu h`$. This exceeds $`(4-2\eta)\nu h`$ since $`\eta>0`$ is fixed. This proves (4).

## 3. Comparable steps

Partition $`\mathcal S`$ into dyadic intervals. The number of intervals is $`O(\log P)`$ and its logarithm is $`o(h)`$. By the triangle inequality in $`L^2`$ and positivity in (4), there is one interval $`[D,2D)`$ containing steps $`s_1,\ldots,s_r`$ with

```math
\left\|\sum_{i=1}^r b_{s_i}\right\|_2^2
  \ge M e^{(4-3\eta)\nu h}.
```

The upper bound in (4) gives $`r\ge M e^{-4\eta\nu h}`$ for large $`m`$. We conclude

```math
\begin{aligned}
  M e^{-4\eta\nu h}&\le r\le M,\\
  D^{-1}\sum_{i,j=1}^r\gcd(s_i,s_j)&\le 2r e^{2\nu h},\\
  D^{-1}\mathbb E\left(\sum_{i=1}^r\gcd(s_i,Q)\right)^2
  &\ge r e^{(4-3\eta)\nu h}.
\end{aligned} \tag{5}
```

The last two inequalities use $`1\le\sqrt{s_i s_j}/D<2`$. These replace the two estimates for a single prime range in [the block argument](../pair-counterexample/blocks.md#1-the-choice-of-steps).
