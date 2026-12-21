# Simultaneous lifts preserving the original intervals

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A simultaneous divisor cut can discard chosen intervals at centers shared by the two sides. Even when each prime condition fails on few labels, this loss can be substantial. We give a finite upper bound for the resulting missed measure in terms of the overlap at shared centers, and use it to restrict rational denominators in an almost cover.

Take $`N\ge6`$ and a set $`V`$ of at most $`N`$ distinct positive integers. For $`v\in V`$ use intervals of radius $`1/(Nv)`$ at $`n/v`$ modulo one. Retain at most one interval at each center, with retention at $`v`$ a function of $`\gcd(n,v)`$ nonincreasing under divisibility. This includes electing the smallest speed at each center. Write $`\alpha_v`$ for the fraction retained at $`v`$ and, on $`W\subseteq V`$,

```math
M(W)=\frac2N\sum_{v\in W}\alpha_v,\qquad
d(W)=\Pr(\text{no retained interval on }W\text{ covers a uniform time}).
```

Keep the original masks and $`N`$ on every sublist.

## 1. A finite comparison

Take any positive integer $`Q`$, let $`S=\{v\in V:Q\mid v\}`$, $`R=V\setminus S`$, and put

```math
\begin{aligned}
  s&=d(S),\qquad b=|R|/N,\qquad q_w=Q/\gcd(Q,w),\\
  \delta&=\max_{p\mid Q}\#\{w\in R:p\mid q_w\}/N,\qquad
    \tau_1=\frac1N\sum_{w\in R}1/p(w).
\end{aligned}
```

The letter $`p`$ ranges over primes. Choose any ordering of the primes of $`Q`$, and let $`p(w)`$ be the first prime in this order dividing $`q_w`$. The decreasing order minimizes $`\tau_1`$. On any $`A\subseteq V`$ let $`\ell_z(A)`$ be the largest length $`2/(Nv)`$ at $`z`$ with $`v\in A`$, $`vz\in\mathbb Z`$, irrespective of the mask. Use zero for empty maxima. Sum over distinct rational centers modulo one and put

```math
C(S,R)=\sum_z\min(\ell_z(S),\ell_z(R)).
```

**Theorem 1.** With the first term interpreted as zero at $`s=0`$,

```math
d(V)\ge s\,2^{-4b/s}-8(\log 2)b\delta-4\tau_1-C(S,R). \tag{1}
```

In particular if $`d(V),\delta,C(S,R)\to0`$ then $`d(S)\to0`$, since $`\tau_1\ll\delta\log\log(e^e/\delta)`$ for positive $`\delta`$. In (1) one need impose no condition on the masks in $`R`$ or on the number of retained intervals per center. Even for arbitrary functions of the gcd on $`S`$, (1) holds with an additional subtraction of $`2\sqrt{\tau_1}`$, giving the same implication.

The [proof with a moving test](perspective.md) extends the [finite digit estimate](../digit-avoidance/README.md) by using a convex function of both the conditional test probability and the expected number of hits. An [elementary comparison](comparison.md) by positive association first gives (1) with $`\tau_1`$ replaced by

```math
\tau=\frac1N\sum_{w\in R}\min\left(1,\sum_{p\mid q_w}1/p\right).
```

The moving test charges just one prime per nonmultiple and allows [smaller individual errors](perspective.md#4-averaging-the-individual-exception-counts).

## 2. A denominator bound depending on height

Suppose $`N\to\infty`$ and $`d(V)\to0`$. Take $`B>0`$ and a positive integer $`G`$ such that

```math
M\{v:v>B\}\le1+o(1),\qquad
  \sup_p M\{v:p^{\nu_p(G)}\nmid v\}\le1+o(1).
```

For instance take a weighted median speed $`B`$ and use weighted median valuations as the exponents of $`G`$, weighting by $`\alpha_v`$. Write

```math
b_v=\frac{G}{\gcd(G,v)},\qquad
H=\max\left(1,\frac{B}{NG}\right),\qquad
\mathcal L=\log\log(e^e H).
```

**Theorem 2.** For every $`R_N\to\infty`$,

```math
d\{v\in V:v\le R_N B,\quad \log b_v\le R_N\mathcal L\}
  \longrightarrow0. \tag{2}
```

In fact on every sublist $`U\subseteq V`$ minimal for retained almost coverage,

```math
\lim_{K\to\infty}\limsup_N
  \frac1N\#\{v\in U:\max(v/B,(\log b_v)/\mathcal L)>K\}=0. \tag{3}
```

At bounded $`H`$ the denominators in (3) are tight. If $`H\le(\log N)^A`$ for fixed $`A`$ they are at most a fixed power of $`\log\log N`$ after omitting any prescribed positive fraction. At polynomial $`H`$ the analogous bound is a power of $`\log N`$. The last scale for the standard rank thresholds already follows from [the retained return argument](../retained-returns/remainder.md#1-two-gaps) with a slowly growing choice of its parameter. Formula (2) varies with $`H`$ and permits arbitrary thresholds as above.

We prove (3) by combining (1) with [numerator estimates](overlap.md) and [a cut using the largest deficient prime power](cut.md).

Two versions are useful. Under the original mask assumptions, [the shared-center version](heights.md#2-shared-center-charges) permits the earlier shared-center charge test with a positive absolute margin above one, for the actual retained conclusion (2). Under the stronger assumption of at most $`(1/2-\xi)N`$ exceptional labels per condition for fixed $`\xi>0`$, the [count version](ranks.md) applies to arbitrary functions of the gcd and allows several labels at a center. This includes the [standard ranks](heights.md#1-weighted-medians-and-the-standard-ranks) at $`\lfloor .51N\rfloor+1`$ labels.

## 3. Polynomial images and the obstruction at shared centers

For every fixed $`k,d,A`$, if $`S`$ lies in an integer polynomial image of a $`k`$-dimensional integer box of volume at most $`AN`$, with total degree at most $`d`$, then

```math
C(S,R)=o(1)\quad\text{whenever }\delta=o(1).
```

There is no height bound on the coefficients, the translation, or the nonmultiples. The [proof](polynomial.md) gives a power of the inverse logarithm of the least defect $`q_w`$ and allows arbitrary relative sizes of the sides. Consequently if $`d(V),\delta\to0`$ then $`d(S)\to0`$ whenever $`S`$ admits approximation to every fixed tolerance by bounded unions of such images. For the usual smallest-speed election, the same overlap estimate bounds the length newly gained by the surviving speeds on repeating the election, even without the almost-cover assumption. Compare [the sharper rate on grids](../grid-election/README.md) and [the general examples with positive loss](../election-loss/README.md).

There is a necessary condition for the denominators $`b_v`$ in Theorem 2 to fail tightness on a minimal retained sublist $`U`$. On a further subsequence there would have to be disjoint parts $`S_0,R_0\subset U`$, each of size at least a fixed positive fraction of $`N`$, with the following properties.

* The $`b_v`$ are bounded on $`S_0`$ and tend uniformly to infinity on $`R_0`$.
* The sum of the shorter ordinary interval lengths at their shared centers is bounded below by a positive constant.
* Both parts have $`o(N)`$ intersection uniformly with every polynomial image as above, for each fixed $`k,d,A`$.

See [the extraction](obstruction.md) for details. This leaves open whether bounded denominators suffice in general while preserving the original retained intervals.

See the [finite checks](checks.md) for exact examples of the comparison, lift and polynomial arguments.
