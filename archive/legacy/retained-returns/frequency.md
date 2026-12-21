# Conditional averaging at a bounded set of primes

[Main results and proof index](README.md)

Fix $`G\ge1`$. Use $`x`$ uniform on $`[0,1)`$ and $`j`$ independently uniform modulo $`G`$, with $`t=(x+j)/G`$. For a function $`Z(x,j)`$ let $`\widehat Z_x(k)`$ denote its Fourier coefficient in $`j`$ at $`k\bmod G`$, with probability normalization. The order of this character is $`G/\gcd(k,G)`$.

Write

```math
v/G=a_v/d_v,\qquad (a_v,d_v)=1.
```

We work with positive integer speeds and scale parameters

```math
\log\log N=o(\log J),\quad J=N^{o(1)},\quad
1\ll L\le\log J,\quad L\to\infty,\quad
P=J^3,\quad B_0=J^{\sqrt L}.
```

All lists have at most $`N`$ speeds. Consider the characters whose order is at most $`B_0`$ and is supported on primes at most $`P`$. Let $`\Pi`$ denote the orthogonal projection onto them in the $`j`$ variable, including the constant.

## 1. The event on the small denominators

Let $`U`$ have $`d_v\le J`$ and [retained masks](README.md). Let $`F(x,j)`$ indicate no retained hit from $`U`$ at $`t`$. Let $`F_0`$ be the conditional expectation of $`F`$ given $`x`$ and the prime-power coordinates of $`j`$ at primes at most $`P`$. We claim

```math
\|F_0-\Pi F_0\|_2^2\ll L^{-1/2}. \tag{1}
```

The norm integrates over $`x,j`$.

For $`p^e\Vert G`$ and $`1\le i\le e`$, replace the $`p`$ coordinate by an independent one subject to keeping its first $`i-1`$ digits. Keep all other coordinates. By Parseval, half the expected squared change of $`F`$ equals the integrated Fourier energy at orders divisible by $`p^i`$. Indeed this is the mean conditional variance after fixing the unchanged information, which retains precisely the other frequencies.

Bound a change by summing over affected labels. At $`v`$ let $`b=\nu_p(d_v)`$. For $`i\le b`$, at least one of the two times has an ordinary hit if its retained status changes. This costs at most $`4/N`$. For $`i>b`$ the ordinary hit is unchanged, since the difference of the two choices of $`j`$ is divisible by $`d_v`$. On a hit with numerator $`n`$ the new numerator differs by a multiple of $`p^{i-1-b}`$. All valuations capped at $`\nu_q(v)`$ for primes $`q\ne p`$ are unchanged. Indeed the difference of numerators is $`v`$ times the difference of the choices of $`j`$ divided by $`G`$. Thus a mask change requires one of the two numerators to be divisible by

```math
p^{\max(1,i-1-b)}.
```

This power divides $`v`$ since $`i\le e`$ and $`i>b`$. At uniform time the numerator on an ordinary hit is uniform modulo $`v`$, so the cost is at most $`4p^{-\max(1,i-1-b)}/N`$.

Sum these estimates with weights $`\log p`$ over $`i`$ and $`p\le P`$. Projecting to $`F_0`$ only removes Fourier coefficients, so we obtain

```math
\int_0^1\sum_k \log\big(G/\gcd(k,G)\big)|\widehat{F_0}_x(k)|^2\,dx
  \ll \frac1N\sum_{v\in U}\left(\log d_v+
  \sum_{p\le P}\frac{\log p}{p}\right)
  \ll\log J.
```

Here and below the sum over $`p`$ is over primes and we use the elementary Chebyshev bound. Dividing by $`\log B_0`$ proves (1).

## 2. The count on the large denominators

Let $`E`$ have $`d_v>J^L`$ and speeds at most $`G N^C`$ for fixed $`C`$. Elect the least speed within $`E`$ at each center. Write $`Z(x,j)`$ for the elected count in $`E`$ and $`\mu=\mathbb E Z`$. We prove

```math
\|\Pi(Z-\mu)\|_2=o(1). \tag{2}
```

As in the [random divisor projection](../period-grid/exposure.md#1-a-random-divisor), put $`b=\log(2B_0)`$ and, independently for each $`p\le P`$ dividing $`G`$, choose $`E_p`$ uniform on

```math
0,\ldots,k_p-1,\qquad k_p=\lceil 4b/\log p\rceil.
```

Use

```math
D=\prod_{p\le P,\ p\mid G}p^{\min(E_p,\nu_p(G))},\qquad G'=G/D.
```

Then $`\log D\ll Pb\ll J^4`$. Each character in $`\Pi`$ has probability at least $`3/4`$ of order dividing $`D`$, by the union bound over the primes in its order $`a`$ at cost $`\sum_{p\mid a}\nu_p(a)/k_p\le\log a/(4b)`$. Projection onto orders dividing $`D`$ is averaging $`j`$ over its translates by multiples of $`D`$, precisely averaging $`t`$ on the lifts of $`G't`$. Thus it suffices to show that the expected variance after this latter projection tends to zero.

Split $`d_v`$ into its parts at primes $`\le P`$ and $`>P`$. We can project any subfamily with the same masks. For those with part above $`P`$ at least $`J^{L/2}`$, the new denominator $`d_v'=G'/\gcd(G',v)`$ is at least $`J^{L/2}`$ for every $`D`$. The new height relative to $`G'`$ is at most $`D N^C`$. By the [thin-window estimate](../projection-cuts/window.md), the variance tends to zero uniformly, since

```math
\log\log(e^e D N^C)\ll\log J=o(L\log J).
```

In using that estimate one may bound its parameter $`\sigma`$ by $`O(1/L)+o(1)`$ uniformly in the minimum new denominator, by $`\log\log d=o(\log d)`$ as $`d\to\infty`$. Empty lists have zero contribution.

For the remaining speeds, the part of $`d_v`$ at primes through $`P`$ exceeds $`J^{L/2}`$. On divisors $`d`$ of $`G'`$ use the score

```math
S(d)=\sum_{p\le P,\ p\mid G}
  \left(\nu_p(d)\log p
  +b\,1_{\{E_p=0,\ p\mid d\}}+b\,1_{\{p^2\mid d\}}\right).
```

By [the score estimate (2)](../period-grid/exposure.md#1-a-random-divisor) there is an absolute $`\kappa>0`$ such that

```math
\Pr_D(S(d_v')<\kappa L\log J)
  \ll b/(L\log J)=o(1).
```

Indeed the calculation there is individual in $`v`$, using only the lower bound on the log of its initial denominator and independent cutoffs on the primes being scored. Apply it to the part through $`P`$ with log lower bound $`(L/2)\log J`$. For clarity, each exponent $`e`$ with $`e\log p\ge8b`$ retains at least half its log contribution. If the other exponents carry at least half of the lower bound, each gives a contribution $`\ge b`$ with probability $`\ge e\log p/(36b)`$ by $`E_p=0`$ for $`e=1`$ and $`E_p\le(e-2)/2`$ for $`e\ge2`$. Chebyshev's inequality for the sum of these independent indicators gives the assertion.

For fixed $`D`$, omit the speeds failing this score test. If the omitted fraction relative to $`N`$ is $`\xi`$, their original second moment is at most $`2\xi+4\xi^2`$, by one election per center and the [distinct-center displacement estimate](../short-relations/moments.md#1-two-nearby-times). Its expectation tends to zero, and projection cannot increase it.

For the kept rows, a uniform residue $`h`$ modulo $`G'`$ has

```math
\begin{aligned}
  \Pr_h(\exists v\text{ kept}:d_v'\mid h)
  &\le \frac{\mathbb E_h S(\gcd(h,G'))}{\kappa L\log J}\\
  &\le \frac1{\kappa L\log J}\sum_{p\le P,\ p\mid G}
    \left(\frac{\log p}{p-1}
    +\frac{b1_{\{E_p=0\}}}p+\frac b{p^2}\right).
\end{aligned}
```

The expectation in $`D`$ is $`O((\log P+b)/(L\log J))=o(1)`$ since $`1/k_p\le(\log p)/(4b)`$. This probability bounds the quantity $`\omega`$ in [the height-free projection theorem](../projection-cuts/README.md#1-the-projection-theorem), applied at $`G'`$. That theorem and Jensen's inequality show that the expected variance tends to zero on these rows too. This finishes (2).

## 3. Consequence

Since $`F_0`$ is bounded by one and $`Z`$ has second moment at most six, orthogonality and Cauchy–Schwarz in (1) and (2) give

```math
\mathbb E(F_0 Z)\le \Pr(F=1)\,\frac{2|E|}N+o(1). \tag{3}
```

Here we used $`\mathbb E F_0=\Pr(F=1)`$ and $`\mu\le 2|E|/N`$. In particular the left side may be replaced by the expectation of $`F_0`$ times the ordinary union indicator of hits in $`E`$.
