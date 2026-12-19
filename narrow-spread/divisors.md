# The common divisor of a typical pair

[Theorems](README.md) · [Projection](projection.md) · [Final comparison](comparison.md)

## 1. Prime powers shared by many labels

Let $`D\to\infty`$, $`D\le N^A`$, and take an arbitrary set $`U`$ of at least $`\beta N`$ distinct positive integers at most $`N^{A+2}`$ in an interval of length $`CND`$, with $`A,\beta,C>0`$ fixed. For a uniform label $`u\in U`$ put $`\alpha(q)=\Pr(q\mid u)`$. All sums over $`q=p^e`$ here are over prime powers with $`e\ge1`$. We claim

```math
\begin{aligned}
  \sum_q \alpha(q)^2\log p &\ll_{A,C}\log D+o_{\beta,A,C}(\log D),\\
  \sum_{q:\alpha(q)\le t} \alpha(q)^2\log p
  &\ll_{A,C} t\log D+o_{\beta,A,C,t}(\log D)
    \qquad (0<t<1).
\end{aligned} \tag{10}
```

In particular the leading constants are independent of how small the density $`\beta`$ may be.

The identity $`\sum_q\alpha(q)\log p=\mathbb E\log u`$ gives both assertions when $`D\ge N^{1/8}`$. Otherwise we may discard $`q>D^3`$. Through $`ND`$ use $`\alpha(q)\ll_{\beta,C} D/q`$ by counting multiples. Summing the squared bound times $`\log q`$ over all integers $`q>D^3`$ gives $`O_{\beta,C}((\log D)/D)`$. Above $`ND`$ use $`\alpha(q)\ll_{\beta,C}1/N`$ and the identity.

For $`0<s<1`$ form $`Q`$ as the least common multiple of $`q\le D^3`$ with $`\alpha(q)\ge s`$. Put

```math
T=\log\gcd(Q,u),\qquad
H=\mathbb E T=\sum_{q\mid Q}\alpha(q)\log p\ge s\log Q.
```

For $`0\le w\le\frac12\log N`$, the event $`T>w`$ requires a divisor $`r\mid Q`$ of $`u`$ with $`e^w<r\le D^3 e^w\le N`$. Indeed one can accumulate prime factors one at a time. Thus

```math
\Pr(T>w)\ll_{\beta,C}D\sum_{r\mid Q,\,r>e^w}\frac1r
  \le D\, O_{\beta,C}(1)e^{-w/4}
\prod_{p\mid Q}(1-p^{-3/4})^{-1}.
```

Here and below $`r`$ denotes an ordinary integer divisor. The logarithm of the product is

```math
O\left(\sum_{p\le s^{-2}}p^{-3/4}+s^{3/2}\log Q\right)
  =O(s^{-1/2}+s^{1/2}H).
```

Integrate the tail bound capped at one through $`\frac12\log N`$. Since $`T\le(A+2)\log N`$, the resulting truncated expectation is at least $`H/(2(A+2))`$. We obtain

```math
H\ll_A \log D+O_{\beta,C}(1)+s^{-1/2}+s^{1/2}H.
```

Absorb the last term for all $`s\le s_0(A)`$ with $`s_0`$ a sufficiently small fixed number.

For $`\alpha\ge s_0`$ the bound for $`H`$ at $`s_0`$ suffices. For $`\alpha\le t\le s_0`$ use $`t2^{-j-1}<\alpha\le t2^{-j}`$ for $`j\ge0`$. On each range its contribution to the second sum of (10) is at most $`t2^{-j}H`$ with $`s=t2^{-j-1}`$. Summing gives

```math
O_A(t\log D)+O_{A,\beta,C}(t+\sqrt t).
```

This proves both assertions, enlarging the constant for $`t>s_0`$.

## 2. Two independently sampled labels

Take two such sets $`Y,Z`$ possibly with different lower density bounds. Suppose for a fixed small $`\eta>0`$ there is a fixed $`Q_0`$ such that

```math
\min(\alpha_Y(q),\alpha_Z(q))<2\eta
  \qquad(q>Q_0). \tag{11}
```

Then for independent uniform labels $`y,z`$,

```math
\Pr\big(\gcd(y,z)> D^{\eta^{1/4}}\big)
  \ll_{A,C}\eta^{1/4}+o(1). \tag{12}
```

In fact $`\mathbb E\log\gcd(y,z)=\sum_q\alpha_Y(q)\alpha_Z(q)\log p`$. The part through $`Q_0`$ is bounded. Split the remainder according to which factor is below $`2\eta`$ and apply Cauchy–Schwarz and (10). This gives $`O_{A,C}(\sqrt{\eta}\log D)+o(\log D)`$, proving (12) by Markov's inequality. The errors may depend on the fixed densities, $`Q_0`$ and $`\eta`$.

## 3. Divisors of the displacement

For every fixed $`\kappa>0`$,

```math
\lim_{\delta\downarrow0}\limsup_{D\to\infty}
  \sup_{R\in\mathbb N,\,R\ge D^{1+\kappa}}
  \frac1R\#\{1\le r\le R:\exists l\mid r,\
D^{1-\delta}\le l\le D^{1+\delta}\}=0. \tag{13}
```

The range $`R`$ is finite and may change with $`D`$. We include a proof adapting [the divisor window argument](../projection-cuts/window.md#1-probability-of-a-divisor-in-a-thin-window). We use the elementary estimates $`\sum_{p\le x}(\log p)/p\ll\log x`$ and $`\sum_{p\le x}1/p=\log\log x+O(1)`$ for $`x\ge2`$. The first follows from $`\sum_{p\le x}\log p\ll x`$ by partial summation, with the latter bound obtained by summing the prime divisibility estimate for $`\binom{2n}n`$ on dyadic intervals. For the second, the Euler product through $`x`$ dominates the harmonic sum through $`x`$. Its log differs by $`O(1)`$ from that at exponent $`1+1/\log x`$ by the first estimate, and at this exponent the product is at most $`1+\log x`$ by the integral test. Taking logarithms gives the assertion.

Fix $`\lambda=1/20`$, $`Y_0=D^\delta`$, $`Z_0=D^{\delta^\lambda}`$. Let $`r`$ be uniform on $`[1,R]`$ in the integers. The expected log of its part supported on primes through $`U`$ is at most $`\sum_{p\le U}\log p/(p-1)=O(\log U)`$ by counting multiples. Except at cost $`O(\delta^\lambda)`$ the parts supported through $`Y_0,Z_0`$ are at most $`D^{\delta^{1-\lambda}},D^{1/2}`$ respectively.

Let $`m`$ count prime factors of $`r`$ in $`(Y_0,D^2]`$ with multiplicity, put $`a=11/10`$ and $`m_0=a\log(1/\delta)`$. Expanding $`a^m`$ in divisibility indicators has nonnegative coefficients, using $`a^j-a^{j-1}`$ at each prime power of exponent $`j\ge1`$. Hence

```math
\mathbb E a^m\le \prod_{Y_0<p\le D^2}\frac{1-1/p}{1-a/p}
  \ll\delta^{1-a}.
```

Consequently $`\Pr(m>m_0)\ll\delta^{1-a+a\log a}=o_{\delta\downarrow0}(1)`$.

For later use, if $`U\ge D^{\kappa/2}`$ and $`\omega_*(s)`$ counts prime factors in $`(Y_0,Z_0]`$ with multiplicity, then

```math
\frac1U\sum_{1\le s\le U}2^{-\omega_*(s)}
  \ll\delta^{(1-\lambda)/2}+o_{D\to\infty}(1) \tag{14}
```

uniformly for sufficiently small fixed $`\delta`$ depending on $`\kappa`$. To prove this, majorize the summand by $`\prod_{Y_0<p\le Z_0}(1-\tfrac12 1_{\{p\mid s\}})`$. Expand through an even order $`J`$ nearest above $`20\log(1/\delta)`$, an upper bound by the Bonferroni inequalities applied with independent half-probability selections. Replacing multiples counts by their lengths divided by the corresponding squarefree product costs at most $`Z_0^J/U=o(1)`$ since $`\delta^\lambda J\le\kappa/4`$ for small $`\delta`$. The resulting truncated expansion differs from $`\prod_{Y_0<p\le Z_0}(1-1/(2p))`$ by at most

```math
\frac{(\tfrac12\log(1/\delta)+O(1))^{J+1}}{(J+1)!}
  \ll\delta^2
```

by one further Bonferroni step. The product is $`O(\delta^{(1-\lambda)/2})`$ by the prime reciprocal estimate. This proves (14).

In the retained event any divisor $`l`$ in (13) has the form $`l=pbc`$ with $`p>Z_0`$ prime, $`c\le D^{\delta^{1-\lambda}}`$ the part through $`Y_0`$, and $`b`$ supported on primes in $`(Y_0,D^2]`$. Thus

```math
D^{1-\delta-\delta^{1-\lambda}}\le pb\le D^{1+\delta}.
```

For fixed $`b`$, the sum of $`1/p`$ over candidate primes is $`O(\delta^{1-2\lambda})`$ for all large $`D`$ at fixed $`\delta`$. The interval in $`\log p`$ has length $`O(\delta^{1-\lambda}\log D)`$ and lower endpoint after intersection at least $`\delta^\lambda\log D`$. Split into intervals of unit log length and use $`\#\{p\le x\}\ll x/\log x`$ from the same elementary prime bound.

For each possible $`b,p`$ with $`pb\mid r`$, write $`s=r/(pb)`$ and let $`\Omega(b)`$ count all prime factors of $`b`$ with multiplicity. Use

```math
1_{\{m\le m_0\}}\le 2^{m_0-m}
  \le 2^{m_0}2^{-\Omega(b)}2^{-\omega_*(s)}.
```

Apply (14) at $`U=R/(pb)\ge D^{\kappa/2}`$ for $`\delta<\kappa/2`$. Sum the bound over $`p,b`$ with the factor $`1/(pb)`$ from the length ratio. The $`b`$ sum of $`2^{-\Omega(b)}/b`$ is at most

```math
\prod_{Y_0<p\le D^2}(1-1/(2p))^{-1}\ll\delta^{-1/2}.
```

Thus the remaining event has probability

```math
O\left(\delta^{\,1-2\lambda+(1-\lambda)/2-1/2-a\log2}\right)+o_{D\to\infty}(1).
```

The exponent is positive. Together with the discarded probabilities this proves (13).
