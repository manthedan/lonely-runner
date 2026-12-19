# Two sampling laws for products

[Statements and proof index](README.md)

We use a property of a random product $`e r`$. The first factor ranges over a dyadic interval. It is possible to test whether a set takes negligible mass by replacing the first factor with a logarithmically distributed **smaller** one, enlarging the second range to keep the same overall size.

Take $`0<\sigma<1`$ fixed, $`T=\lfloor N^\sigma\rfloor`$ and $`K\asymp N`$. Let $`e,r`$ be independent uniform integers on $`(T/2,T]`$ and $`[1,K]`$ respectively. For $`0<\alpha<\beta<\sigma`$ let $`d`$ have probabilities proportional to $`1/d`$ on the integers in $`[N^\alpha,N^\beta]`$. Given $`d`$ let $`r'`$ be uniform on the integers in $`[1,TK/d]`$.

**Theorem.** For every fixed $`\beta`$ as above and $`\epsilon>0`$ there are fixed $`\alpha\in(0,\beta)`$ and $`C<\infty`$ such that for all sufficiently large $`N`$ and all $`0\le f\le1`$ on the positive integers,

```math
\mathbb E f(e r)\le\epsilon + C\,\mathbb E f(d r'). \tag{1}
```

Use $`\tau(n)`$ for the divisor function, $`\tau_T(n)`$ for the number of divisors in $`(T/2,T]`$, and $`\tau_{\alpha,\beta}(n)`$ for the number in $`[N^\alpha,N^\beta]`$. It suffices to show that for a suitable $`\alpha`$, outside an event of probability at most $`\epsilon`$,

```math
\tau_T(e r)\ll\frac{\tau(e r)}{\log N},\qquad
\tau(e r)\ll\tau_{\alpha,\beta}(e r). \tag{2}
```

Indeed the first law has mass $`O(\tau_T(n)/(TK))`$ at any $`n`$. The second gives every $`n\le TK`$ mass at least a constant times $`\tau_{\alpha,\beta}(n)/(TK\log N)`$ by conditioning on the first factor. All constants may depend on $`\sigma,\beta,\epsilon`$ and the comparison constants for $`K`$.

## 1. Divisors in the shorter range

Fix a small $`\eta>0`$. Use primes $`p_0`$ at most $`N^\eta`$. The expected log of the part of $`e r`$ supported on them is

```math
\ll \sum_{p_0\le N^\eta}\frac{\log p_0}{p_0-1}
  \ll 1+\eta\log N.
```

Use the divisibility bound $`O(1/j)`$ in either integer variable and Chebyshev's prime estimate. Thus for $`\eta`$ sufficiently small we may assume the entire part is at most $`N^\beta`$, losing probability at most $`\epsilon/8`$.

For $`0<\alpha<\eta`$ the number of distinct primes of $`[N^\alpha,N^\eta]`$ dividing $`e`$ has mean $`\log(\eta/\alpha)+O(1)`$ and variance at most $`\log(\eta/\alpha)+O(1)`$. Take $`\eta<\sigma/4`$ and count single and double divisibilities, each with probability error $`O(1/T)`$. We also use the elementary prime reciprocal estimate $`\sum_{q\le x,\ q\ {\mathrm{prime}}}1/q=\log\log x+O(1)`$. Choose $`\alpha`$ small enough that the chance of no such prime is at most $`\epsilon/8`$.

At least half the divisors of the part under consideration contain a prescribed such prime. There are at most $`O_\eta(1)`$ prime factors above $`N^\eta`$, counted with multiplicity. Hence the second bound of (2) follows.

## 2. Typical prime counts

Let $`\omega_Y(n)`$ be the number of distinct prime factors of $`n`$ exceeding $`Y`$. We may impose on **both** variables the condition

```math
\mathcal G(n):\quad \omega_Y(n)\ge
  \tfrac34\log\frac{\log N}{\log(2Y)}-C_0
  \quad(1\le Y\le 4T) \tag{3}
```

with loss at most $`\epsilon/4`$ by taking $`C_0`$ sufficiently large.

Indeed write $`t=\log(\log N/\log(2Y))`$. For $`t`$ larger than a constant depending on $`\sigma`$ count just primes $`Y<q\le N^{\sigma/4}`$. The mean is $`t+O_\sigma(1)`$ and variance $`\le t+O_\sigma(1)`$ by the same direct count as in §1. At every $`t_j=C_0(11/10)^j`$ up to the maximum of $`t`$, with $`j\ge0`$, the probability this count falls below $`(9/10)t_j`$ is $`O(1/t_j)`$ by Chebyshev. Summing these bounds costs $`O(1/C_0)`$. Between consecutive test values use monotonicity from the smaller value. This proves (3).

## 3. A mean value bound

Use $`z=6/5`$, also allowing $`z=1`$, and put $`g_Y(n)=z^{\omega_Y(n)}/\tau(n)`$. Uniformly for $`X,Y\ge1`$,

```math
\sum_{n\le X} g_Y(n)\ll
  \frac{X}{\sqrt{\log(2X)}}\left(
  1+\frac{\log(2X)}{\log(2Y)}\right)^{(z-1)/2}.
\tag{4}
```

For proof, $`0<g_Y\le1`$, and

```math
\sum_{n\le X} g_Y(n)/n\ll
\sqrt{\log(2X)}
  \left(1+\frac{\log(2X)}{\log(2Y)}\right)^{(z-1)/2}
```

by the Euler product and the prime reciprocal estimate, since the prime values are $`1/2`$ or $`z/2`$. By using $`\log n=\sum_{q^j\Vert n}j\log q`$ with $`q`$ prime, and multiplicativity,

```math
\sum_{n\le X} g_Y(n)\log n
  \le\sum_{m\le X}g_Y(m)\sum_{q^j\le X/m}j\log q
  \ll X\sum_{m\le X}g_Y(m)/m
```

by Chebyshev's prime estimate. Bounding $`n\le\sqrt X`$ directly proves (4).

For $`1\le a\le Y`$ and $`a\le X\ll N`$, put

```math
V_{X,Y}(a)=\frac1X
\sum_{\substack{n\le X,\ a\mid n\\ \mathcal G(n)}}\frac1{\tau(n)}.
```

For $`Y\le4T`$, $`z=6/5`$ and $`\theta=\tfrac34\log z-(z-1)/2>0`$ we claim

```math
V_{X,Y}(a)
  \ll\left(\frac{\log(2Y)}{\log N}\right)^\theta
  \frac{\sum_{d\mid a}\sqrt{\log(2d)}/d}
{a\tau(a)\sqrt{\log(2X/a)}}. \tag{5}
```

Write $`n=ac`$ and use

```math
\frac1{\tau(ac)}
  \le \frac{\tau(\gcd(a,c))}{\tau(a)\tau(c)}.
```

This follows on each prime power by comparison of the larger exponent to the sum of the exponents. Also $`\omega_Y(n)=\omega_Y(c)`$. With (3) the resulting bound for $`V_{X,Y}(a)`$ is

```math
\ll \frac{(\log(2Y)/\log N)^{(3/4)\log z}}{X\tau(a)}
\sum_{d\mid a}\sum_{dc'\le X/a} g_Y(dc').
```

Since $`d\mid a`$ gives $`g_Y(dc')\le g_Y(c')`$, apply (4) and

```math
\log(2X/a)\ll\log(2X/(ad))\log(2d)
  \qquad(d\le X/a)
```

to get (5).

For the dyadic sum of the numerator in (5) we will use

```math
\sum_{a\le Y}\frac{1}{\tau(a)}
\sum_{d\mid a}\frac{\sqrt{\log(2d)}}d
  \ll Y/\sqrt{\log(2Y)}.
```

Indeed interchange the sums and bound $`1/\tau(da')\le1/\tau(a')`$. Apply (4) at $`z=1`$ and use $`\sum_{d\ge1}\log(2d)/d^2<\infty`$.

## 4. Divisors in the long range

If $`l\mid er`$ lies in $`(T/2,T]`$ then $`l=(e/a)b`$ for some $`a\mid e,b\mid r`$ with $`1/2<b/a<2`$. For example take $`a=e/\gcd(e,l)`$ and $`b=l/\gcd(e,l)`$. Thus

```math
\mathbb E\frac{1_{\mathcal G(e)}1_{\mathcal G(r)}\tau_T(er)}
{\tau(e)\tau(r)}
  \ll\sum_{Y}\sum_{Y/4<a,b\le Y}
V_{T,Y}(a)V_{K,Y}(b),
```

where $`Y`$ ranges over powers of two up to $`4T`$ by grouping the larger divisor, and $`V_{X,Y}(a)=0`$ if $`a>X`$. Use (5) and its dyadic sum. The result is at most a constant times

```math
\sum_Y
  \frac{(\log(2Y)/\log N)^{2\theta}}
{\log(2Y)\sqrt{\log(8T/Y)\log N}}
  \ll 1/\log N. \tag{6}
```

Here $`\log(K/Y)\gg_\sigma\log N`$ uniformly. The last bound follows by splitting at $`Y=\sqrt T`$ and summing powers of the dyadic index or of its distance from the last one. The exponent $`2\theta-1`$ at the lower end is strictly above $`-1`$.

Finally $`\Pr(\gcd(e,r)>L)\ll\sum_{j>L}j^{-2}`$. Thus we may require a bounded gcd and hence $`\tau(er)\gg\tau(e)\tau(r)`$ at a probability cost below $`\epsilon/4`$. By Markov's inequality applied in (6) we get the first bound of (2) with remaining loss below $`\epsilon/4`$. This completes the proof.
