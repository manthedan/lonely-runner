# Almost covers from divisibility counts on one grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give a finite Lonely Runner test and a stability criterion for almost covers on a tight grid. The extra hypotheses concern only the frequency of divisibility of individual labels in each scaled interval. The selection may depend on residues within a fixed greatest-common-divisor class. We make no assumptions on the joint selection of multiples.

## 1. Setting and profiles

Let $`A_N`$ be a set of at most $`N`$ distinct positive integers. Assume

```math
\lim_{C\to\infty}\limsup_{N\to\infty}\frac{|A_N\setminus[1,CN]|}{N}=0,
  \qquad
\Pr_\theta\big(\exists j\in A_N:\|j\theta\|\le1/N\big)\to1,
```

where $`\theta`$ is uniform modulo one. These are tightness and almost coverage. The hypotheses and conclusions can be used on a list of labels obtained by discarding $`o(N)`$ speeds and dividing the others by a common positive integer. Indeed the discarded speeds cost $`o(1)`$ in hit probability and the division preserves that probability.

For fixed $`0<a<b<\infty`$ and positive integers $`r`$ let

```math
L_N(r)=\#\{j\in A_N:a<j/N<b,\ r\mid j\}.
```

Our simplest divisibility condition is

```math
L_N(r)=L_N(1)/r+o(N) \tag{1}
```

for every such interval and every fixed $`r`$. This follows for instance from [equidistribution in individual residue classes](../one-point-grid/README.md).

We also allow a fixed set $`\mathcal P`$ of primes with

```math
\mathfrak c=\prod_{p\in\mathcal P}(1-1/p)>0.
```

Equivalently $`\sum_{p\in\mathcal P}1/p<\infty`$. Write $`d(m)`$ for the part of $`m`$ supported on $`\mathcal P`$. The general condition is

```math
L_N(r)=\frac{d(r)}r L_N(d(r))+o(N). \tag{2}
```

The empty set gives (1).

Pass on any subsequence to a further subsequence with [horizontal profile](../grid-lines/pairs.md#1-horizontal-profiles)

```math
\frac1N\sum_{j\in A_N}\delta_{(j/N,j)}
\ \longrightarrow\ f(x,J)\,dx\,dJ
```

on compact sets in $`\mathbb R_{>0}\times\widehat{\mathbb Z}`$. Here $`dJ`$ is additive Haar probability. Comparison with full Riemann sums gives $`0\le f\le1`$. Put $`F(x)=\int f(x,J)\,dJ`$. By tightness and the trivial estimate near zero,

```math
\int_0^\infty F(x)\,dx=\lim_N |A_N|/N.
```

For almost every $`J`$, all the valuations $`v_p(J)`$ are finite and only finitely many at primes of $`\mathcal P`$ are positive. Set $`d(J)=\prod_{p\in\mathcal P}p^{v_p(J)}`$. Each possible value $`d`$ has probability $`\mathfrak c/d`$. Let $`F_d(x)`$ be the average of $`f(x,J)`$ given $`d(J)=d`$. Under (2), with normalized Haar probability on the group of units $`\Omega=\prod_p\mathbb Z_p^\times`$, we have

```math
\int_\Omega f(x,\omega J)\,d\omega
  =F_{d(J)}(x)\quad\text{for a.e. }(x,J). \tag{3}
```

Indeed unit averaging is conditional expectation given all valuations, first on each finite residue quotient and then by approximation. The integral of $`f`$ on the event $`r\mid J`$ equals that of $`F_{d(J)}`$ for almost every $`x`$, by (2) and independence of the primes outside $`\mathcal P`$ from those inside. These events generate the valuation data and are closed under finite intersections. This proves (3). Consequently the means of $`f`$ and $`F_{d(J)}`$ agree under any absolutely continuous law of $`J`$ invariant under multiplication by all units, for almost every $`x`$. In (1) this common mean is $`F(x)`$.

## 2. Results

**Theorem 1.** Under (2), for almost every $`0<s<1`$ there is a random finite subset $`A`$ of the positive integers with

```math
\Pr(m\in A)=F_{d(m)}(ms),\qquad
\Pr\big(\forall t\in\mathbb R/\mathbb Z\quad
\exists m\in A:\|mt\|\le s\big)=1.
```

Under (1) the marginal is simply $`F(ms)`$. The law of $`A`$ is constructed in [Successive prime cutoffs](staircase.md). The proof conditions on structured observations separately on each line. It then makes different lines use successively longer prefixes of common unit residues, while preserving the required marginal laws. This avoids prescribing how the patterns of multiples depend on congruences.

**Theorem 2.** Under (1), if

```math
\limsup_N |A_N\setminus[1,N]|/N\le1/4
```

then $`|A_N\triangle\{1,\ldots,N-1\}|=o(N)`$. In particular [sharp template stability](../template-stability/README.md) applies. This theorem uses [a separate proof by transverse lines](three-lines.md). It needs only the joint law on two lines and an elementary calculation of interval lengths.

## 3. Numerical consequences of Theorem 1

Using the finite small cases from [the diagonal argument](../diagonal-frames/README.md#2-proof-guide), the following are strict lower bounds on $`\liminf |A_N|/N`$.

| Hypothesis on individual divisibilities | Lower bound |
|---|---:|
| (1) | $`.912`$ |
| (2) for one prime | $`.801`$ |
| (2) for any nonempty $`\mathcal P`$ and any $`p\in\mathcal P`$ | $`.801\,\mathfrak c/(1-1/p)`$ |
| $`L_N(r)=\gcd(r,Q)L_N(\gcd(r,Q))/r+o(N)`$ for a fixed product $`Q`$ of two distinct primes | $`.774`$ |

Indeed for almost every $`s`$ the list in Theorem 1 has at least $`\min(13,\lfloor1/s\rfloor)`$ members by the Lonely Runner theorem through twelve nonzero speeds, used with $`s`$ away from reciprocal integers. We use the same external computer-assisted result as [Diagonal frames](../diagonal-frames/README.md#2-proof-guide). Hence

```math
\sum_{m\ge1}F_{d(m)}(ms)\ge\min(13,\lfloor1/s\rfloor).
```

This is exactly the input for the [rational weights](../diagonal-frames/weights.md) and [prime-dependent weights](../diagonal-frames/sparse.md). Use the profile $`F_{d(J)}(x)`$ there. Its integral equals $`\int F`$ and on a uniform unit times $`m`$ its value is $`F_{d(m)}`$. In the last row of the table the hypothesis implies (2) with the two primes of $`Q`$. The argument for (3) also shows that $`F_{d(J)}`$ depends only on $`\gcd(J,Q)`$ at each position up to null sets, as needed for the squarefree calculation. Take a subsequence realizing the lower limit to obtain the claimed bounds.

## 4. Checks

Run the two scripts with Python 3.10 or later.

```sh
python3 -IB check_staircase.py
python3 -IB check_three_lines.py
```

[The finite probability checks](check_staircase.py) test 394 row laws at the prime selection step, 3,620 density bounds for the tail, and 22,806 conditional laws for the transverse argument. These illustrate the general calculations in the proofs. [The interval checker](check_three_lines.py) verifies the maxima on 600 cells and three tail bounds used in Theorem 2. The numerical corollaries use the separate [diagonal weight checker](../diagonal-frames/check_profiles.py).
