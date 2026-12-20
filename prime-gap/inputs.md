# Preparing the earlier prime factors and the two scales

[Main results and proof index](README.md)

Use the [statement and notation](README.md#1-statement). Assume, passing to a subsequence, that (2) has probability bounded below by a fixed positive constant. Order $`x,y`$ so that $`x\ge y`$.

## 1. Projection to a pair

Take $`X=x/\gamma,\ Y_0=y/\gamma`$ and integers $`P_0,Q_0`$ with $`XQ_0-Y_0P_0=1`$. Write

```math
J=D_{xy},\qquad n_x=P_0 J+X l,\qquad n_y=Q_0 J+Y_0 l.
```

These are all solutions, where $`l`$ modulo $`\gamma`$ corresponds to a choice up to common lifts. We have $`0<|J|\le 2TW`$. For each $`J,l`$ the time interval has length at most $`2T/(N^2\gamma W)`$ by the hit at $`x`$. Thus a given pair has a nonzero displacement divisible by a positive integer $`r`$ on measure $`O(1/(N^2 r))`$ by counting multiples in the range. The cost of $`0<|J|<\lambda W`$ at this pair is $`O(\lambda/N^2)`$.

Discard small displacements as in the statement, with a small fixed $`\lambda>0`$. Also discard times with more than $`K`$ individual hits, for sufficiently large fixed $`K`$, at cost $`O(1/K)`$ by the first moment. We can leave positive probability bounded away from zero. Each input label used below has rank at most $`K`$ in the increasing order of list multiples of the reduced denominator of its center. In fact every smaller such label also hits at that center.

Use the coordinate from [Pairing](../pairing/state.md#1-an-integer-displacement-and-a-real-parameter)

```math
v=N(x t-n_x)W/J.
```

Here $`|v|\le T/\lambda`$, and for an extension $`z`$ with an integral third numerator $`n_z=-(a n_x+b n_y)/c`$ the errors $`e_i=N(i t-n_i)`$ satisfy

```math
\begin{aligned}
  e_x&=(J/W)v,\qquad e_y=(J/W)(Y_0 v/X-1),\\
  e_z&=-(a e_x+b e_y)/c,\qquad
    N^2\,dt=\frac{|J|}{W}\frac{dv}{\gamma W}.
\end{aligned} \tag{4}
```

The measure uses the absolute Jacobian. At fixed $`v`$ a smaller nonzero $`|J|`$ preserves all these hit tests whenever the numerators are integral.

## 2. The earlier primes

Use

```math
L=10^5\log H,\qquad
\mathcal Q=\{q\text{ prime}: L\le\log\log q<2L\},\qquad
h=\sum_{q\in\mathcal Q}\frac1q=L+o(1).
```

Write $`\omega(n)`$ for the number of distinct prime divisors in $`\mathcal Q`$ of a nonzero integer. For large $`N`$, every $`q`$ here exceeds any fixed power of $`\log N`$, and $`\max\mathcal Q\le\exp(H^{200000})`$.

At negligible cost discard times at which for some pair with distinct centers a prime $`q\in\mathcal Q`$ divides its displacement and also divides one of its labels or divides the displacement twice. This follows by the pair bound, since any given pair has $`O(\log N)`$ candidate primes dividing its labels and $`\sum_{q\in\mathcal Q}q^{-2}=o(1)`$. Consequently every prime of $`\mathcal Q`$ dividing $`d`$ is coprime to all three labels and to $`c`$. For the coefficient, use (1) and $`u\mid x`$.

By [Common prime factors, Theorem 1](../common-factors/README.md#1-the-estimates), outside an additional event of probability $`o(1)`$ we have

```math
\omega(d)\ge h-L^{9/10},\qquad
\omega(J)\le h+L^{9/10} \tag{5}
```

for all triples for which $`d`$ has a prime factor $`r`$ with $`\log\log r\ge16L`$.

## 3. Two scales

Use scales $`Y=\exp(2^j\log A)`$, $`j\ge0`$, and similarly $`P`$, in the polynomial range of the inputs. There are $`O(H)`$ choices for each. Use $`Y\le d<Y^2`$ and $`P\le p<P^2`$. For a given $`Y`$ let $`B=Y^{1/H^3}`$, and write $`[n]_B`$ for the part of $`|n|`$ supported on primes at most $`B`$, with all multiplicities.

We may discard the following events for every $`Y`$ simultaneously.
* At some pair with nonzero displacement, $`[J]_B>Y^{\delta/4}`$. The expected sum of $`\log[J]_B`$ over the pairs is $`O(\log B)`$, as in the corollary. This costs $`O_\delta(H^{-3})`$ per scale.
* At some such pair, a prime above $`B`$ divides the displacement and either label, or divides the displacement twice. Use the argument of §2 with $`B\ge\exp(H^{10^7-3})`$.

The discarded probability tends to zero. At each remaining time witnessing (2) choose one witness, including the prime, measurably in a fixed order. For its scales write

```math
R=d/[d]_B,\qquad
S=|J|/(p R),\qquad U=J/S=\pm p R.
```

By (1) these are integers. We have

```math
R/p\ge Y^{3\delta/4},\qquad P<Y^2. \tag{6}
```

Indeed $`d/p\ge d^\delta`$ and $`[d]_B\le[J]_B`$. Thus $`d`$ has a prime factor above $`B`$ and (5) holds. All primes of $`\mathcal Q`$ lie below $`B`$ and below $`p`$.

One choice of $`Y,P`$ retains probability $`\gg H^{-2}`$. In what follows fix only these two scales and use $`B`$ at that $`Y`$. The selected prime $`p`$ need not exceed $`B`$. It is always at least $`A`$, and the same square and label exclusions as above hold for primes at least $`A`$ by the case $`Y=A`$ of the second deletion. In particular $`p\nmid d`$, $`(U,xy)=1`$, and

```math
(U,c/p)=1. \tag{7}
```

For the last claim every prime of $`U`$ is coprime to $`u\mid x`$ and occurs only once in $`J`$.
