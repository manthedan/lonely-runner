# Projecting winning intervals without a height bound

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We prove a quantitative form of [concentration over a common divisor](../projected-hits/README.md). It applies to arbitrary positive integer speeds and arbitrary projection moduli. The hypothesis can be tested separately on each factor-of-two range of speeds, with overlaps of divisibility events counted only once.

In an almost cover, we can now test many divisibility conditions and a speed cutoff by charging only the intervals won in the original list. The proof never needs to recompute the weights after passing to sublists.

## 1. The projection theorem

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds. Let $`G`$ be any positive integer. For each speed $`v`$, write

```math
v/G=a_v/d_v\quad\text{in lowest terms}.
```

For integers $`n`$, use weights $`c_v(n)\in[0,1]`$ and intervals $`I_{v,n}\subset[-R,R]`$, where $`R`$ is fixed. Both may depend on $`v`$ and $`\gcd(n,v)`$. Require total weight at most one at each center, meaning

```math
\sum_{v\in V:\,vt\in\mathbb Z} c_v(vt)\le 1
  \qquad(t\in\mathbb R).
```

For instance elect the smallest speed at each center, including competitors outside $`V`$ if desired. A speed gives a center precisely when it is a multiple of its reduced denominator.

Define

```math
\begin{aligned}
  X(t)&=\sum_{v\in V}\sum_{n\in\mathbb Z} c_v(n)
    1_{\{N(vt-n)\in I_{v,n}\}},\\
  \overline X(x)&=\frac1G\sum_{j=0}^{G-1}X((x+j)/G).
\end{aligned}
```

Use uniform measure on the circle for $`t`$ and $`x`$. Thus $`\overline X(Gt)`$ is the conditional expectation given $`Gt`$ modulo one.

For $`z`$ on the circle and $`A>0`$ write

```math
\begin{aligned}
  w_{z,A}
  &=\frac1G\sum_{j=0}^{G-1}
    \sum_{\substack{v\in V,\ A<v\le2A\\v(z+j)/G\in\mathbb Z}}
    c_v(v(z+j)/G),\\
  w&=\sup_{z,A} w_{z,A},\qquad
    \omega=\sup_{A>0}\Pr_{j\bmod G}
    \big(\exists v\in V\cap(A,2A]:d_v\mid j\big).
\end{aligned}
```

The weights $`w_{z,A}`$ use a real representative for $`z`$ and do not depend on its choice.

**Theorem 1.** We have $`w\le\omega\le1`$, and for $`0<\epsilon<1/2`$,

```math
\|\overline X-\mathbb EX\|_2
  \ll_{R,\epsilon} w^{1/2-\epsilon}. \tag{1}
```

All constants are independent of the heights, the numbers of divisors and the number of scales.

In particular $`\sum_{d\in\{d_v:v\in V\}}1/d=o(1)`$ suffices for concentration, by the union bound over distinct denominators. This last condition can be substantially stronger than needed. Take $`P=\lceil\log N\rceil`$, let $`G`$ be the lcm of $`P,2P,\ldots,NP`$, and take $`v_i=G/(Pi)`$ for $`1\le i\le N`$. The reciprocal sum tends to one, but $`\omega\le1/P`$. All the [bounded pairing and product consequences](../projected-hits/README.md#2-consequences-for-products) apply whenever $`w=o(1)`$.

## 2. Simultaneous restrictions by winning mass

Write $`p_N(U)`$ for the probability that $`\|vt\|>1/N`$ for every $`v\in U`$, with time uniform and distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. At each rational center elect the smallest speed in $`V`$ giving that center. Its interval contains all the other intervals there. Let $`\alpha_v`$ be the fraction of centers $`n/v`$ won by $`v`$ among $`0\le n<v`$, and write

```math
M(W)=\frac2N\sum_{v\in W}\alpha_v.
```

**Theorem 2.** There is an absolute $`\delta>0`$ with the following property. In an almost cover choose a speed cutoff $`B>0`$ and any finite family of positive integers $`q`$ such that

```math
M(\{v:v>B\})\le 1+\delta,\qquad
M(\{v:q\nmid v\})\le 1+\delta\quad\text{for each }q.
```

All sets here are taken in $`V`$. Put $`Q`$ equal to the lcm of the family, using $`1`$ for the empty family. For every $`R_N\to\infty`$ and every sequence $`L_N`$ of positive integers eventually divisible by every fixed positive integer,

```math
p_N\big(\{v\in V:v\le R_N B,\ (Q/\gcd(Q,L_N))\mid v\}\big)
  \longrightarrow0. \tag{2}
```

All fractions $`\alpha_v`$ are computed in the original list. The same assertion holds if we start with any system of [retained centers](../uniform-turnover/weighted.md) whose intervals almost cover. Then $`\alpha_v`$ is the retained fraction. The conclusion concerns the ordinary avoidance probability on the indicated sublist.

This gives a weighted form of [simultaneous restrictions by raw counts](../uniform-turnover/README.md#1-simultaneous-restrictions), with a possibly different constant. As there, the allowed exceptions may differ at every condition.

## 3. Height thresholds and proofs

For the projection theorem let $`T`$ bound the speeds and write $`d_*=\min_v d_v`$. Here are two consequences that do not require computing the weights.

* If $`G\to\infty`$ and $`T\le NG^{1-c}`$ for fixed $`c>0`$, the centered norm tends to zero.
* If $`d_*\to\infty`$, the same holds for $`T\le NG\exp(d_*^{o(1)})`$. For each fixed $`\eta>0`$ there are examples with prime denominators and $`T\le NG\exp(d_*^\eta)`$ for which the variance stays bounded below. They can have $`T\le NG^{1+o(1)}`$ and even $`T\le Nf(N)`$ for a prescribed arbitrarily slowly growing $`f(N)\to\infty`$.

These examples use ordinary winning intervals. They concern projection, without an almost-cover hypothesis.

**Proofs and applications**

* [Reduced fractions at many scales](scales.md) proves the short-interval part of a variance theorem for weighted, displaced intervals. Telescoping at the endpoints gives the square-root exponent. [Long intervals](long.md) finishes the estimate by counting pairs of reduced numerators and closed walks of ratios.
* [The projected rows](projection.md) proves Theorem 1 and shows that the half power cannot be increased. [Cyclic averages](cyclic.md) gives a second proof of the single-speed estimate.
* [The height threshold](heights.md) gives the first height bound and the construction with an extra prime. [Thin divisor windows](window.md) gives the second bound by localizing the denominators at one speed scale.
* [Retained intervals at two times](turnover.md) uses Theorem 1, the bound for changes of retained intervals and the raw count theorem to prove Theorem 2.
* [Prime groups](groups.md) treats conditioning on common divisors, connectivity and separators. [Projective incidences](incidence.md) shows how strong prime connectivity and uniformly small reduced pair heights can coexist with Poisson counts and no positive fraction on a grid of the pair-height exponent.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_projection_sharp.py
python3 -IB check_window.py
python3 -IB check_cuts.py
```

The [variance check](check_projection_sharp.py) tests the smoothing identity, displacement counts and periodized joint moments with rational interval endpoints. The [window check](check_window.py) tests deletion of a prime factor, gcd moments and localization at 946,104 projected centers. The [cut and example check](check_cuts.py) tests 11,372 projected weights by speed range, 10,557 conditional products, divisor exposure, the prime construction by direct enumeration of lifts and 1,323 pairs of hyperplanes. These are finite examples of steps in the arguments.
