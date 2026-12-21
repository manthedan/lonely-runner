# Denominator estimates at a varying scale

[Main results and proof index](README.md)

This chapter records the modifications of [the conditional Poisson law](../poisson-rows/README.md), [the mixed bound](../poisson-rows/mixed.md) and [Close](../poisson-rows/close.md) needed here.

## 1. Scales and linear pairs

Let $`N\to\infty`$ and set

```math
R=N^\theta,\qquad (\log\log N)^{-1/2}\le\theta\le1,\qquad
T=\log N,\qquad a=1/\sqrt{\log T},\qquad z=T^{1-a}.
```

All lists have $`O(N)`$ distinct positive integer labels with a fixed size constant. For $`G\le N^C`$ a positive integer call a list diffuse at G if, with $`d_v=G/(G,v)`$,

```math
\max_v d_v\le R^{o(1)},\qquad
\#\{v:d_v\mid L\}=o(N)\quad\text{for every }L=R^{o(1)}. \tag{1}
```

Empty lists are allowed. A list is near G if

```math
d_v\le R^{o(1)},\qquad v/G\le N R^{o(1)} \tag{2}
```

uniformly, with no requirement on common denominators. If a list is near G and meets every grid of length NR in $`o(N)`$ labels, it is diffuse at G. Indeed labels with $`d_v\mid L`$ lie on the grid of step $`G/(G,L)`$ with indices $`\le N R^{o(1)}`$.

The linear-scale pair assertion of [Close §1](../poisson-rows/close.md#1-a-linear-scale-observation) holds for either of the following lists, against any other list.

* A polynomial-height list meeting each grid of length NR in $`o(N)`$ labels uniformly over the step.
* A list satisfying (1), without any height restriction.

In other words, for every fixed $`C_0`$ there are $`o(N^2)`$ pairs of reduced height $`\le C_0 N`$. The proof in Close applies because

```math
M_0=\prod_{p\le z}p^{\lceil2\log T/\log p\rceil}
  \quad\text{has}\quad
\log M_0=O(z\log T)=o(\log R).
```

For polynomial P the exceptional fraction in Close (2) is still at most a constant times $`z/T^2+\sum_{p\mid P,\ p>z}1/p=o(1)`$. Thus in the first alternative the grid produced there has length $`O(NM_0)\le NR`$. In the second its auxiliary numerator is $`O((\max d_v)^2)=R^{o(1)}`$, giving a common multiple of the form forbidden in (1). The [fixed-residue marked pair formula](../poisson-rows/close.md#2-a-pair-estimate-with-fixed-residues) follows without change.

## 2. The conditional law

Under (1) the [conditional Poisson theorem](../poisson-rows/README.md#1-the-law) holds for all its stated masks, intervals and sublists, with $`G/H\le R^{o(1)}`$. Here H is the divisor on which one conditions. The second moment formula and uniform integrability of the square continue to hold.

To check the [choice of divisor](../poisson-rows/README.md#2-choosing-the-divisor), take $`\gamma\downarrow0`$ sufficiently slowly that $`\log D/\gamma=o(\log R)`$ with $`D=\max(1,\max d_v)`$. Use $`\gamma`$ in place of the proportion threshold of that proof. The logarithmic losses for repeated denominators and very small primes are $`O((\gamma^{-1}+\gamma^{-1/2})\log D)`$. The further losses from small exponents and random trimming are

```math
O(z T^{a/2}\log T+T^{-a/4}\log G)
  =o(\log R)
```

by the lower bound on $`\theta`$. Thus all three bounds (3) there hold with the required loss. The multiples of H number $`o(N)`$ by (1). The linear-scale pair assertion of §1 supplies the marked pair input directly. The remaining projection, martingale and conditional generating function calculations use just these ingredients. This includes [the colored version](../poisson-rows/shifts.md#1-a-shifted-law) and [coloring a common center](../poisson-rows/mixed.md#2-colors-at-a-common-center). Fixed size factors in list bounds change only fixed constants in the calculations.

## 3. Sampling and the third role

The [sampling lemma](../poisson-rows/shifts.md#3-a-sampling-lemma) holds with $`d_v\le R^{o(1)}`$ in the first list A and $`d_w\ge R^\eta`$ in the target list B for fixed $`\eta>0`$. We retain its conclusion (6) as well. When B is nonempty put $`D=\max(1,\max_{v\in A}d_v)`$ and sample

```math
k=\left\lceil u\frac{\log G}{\log R}\right\rceil
```

prime powers as there. Take $`u\to\infty`$ sufficiently slowly that $`u\log D=o(\log R)`$ and $`k\le\log\log N`$. This is possible by $`\eta\le\log G/\log R\le C/\theta`$.

A given v fails a divisibility test in the sample with probability at most $`k\log D/\log G=o(1)`$. The probability that any of the k draws is in one of the short exponent ranges of that argument is $`O(k^3\log(2k)/\log G)=o(1)`$ for each fixed label. For a given w the chance of no sampled failure is at most

```math
(1-\eta\log R/\log G)^k\le \exp(-\eta u).
```

Thus we can make $`o(N)`$ deletions as in that proof, securing a sampled quotient at least $`k^2`$ on the remaining w. The resulting bound on the projection parameter is $`1/k`$ as required.

Consequently [the product upper bound with an arbitrary third list](../poisson-rows/mixed.md#1-a-product-estimate) holds with (1) on the first two lists at the same G, with the original unit caps at their centers. The third list may even have raw hits and unbounded heights. Indeed for the third list with a unit cap use the large-denominator argument at $`d_w\ge R^\eta`$ by the preceding sampling proof. In the common-divisor argument at $`d_w\mid L=R^{o(1)}`$ the decrease of $`G'=G/(G,L)`$ at small primes is at most $`M_0=R^{o(1)}`$. The resulting modulus J satisfies $`G/J=R^{o(1)}`$, so the other two lists are diffuse at J by (1), allowing the conditional colored law. In [the final partition](../poisson-rows/mixed.md#4-completing-the-reduction) use thresholds $`R^{1/j}`$ and maximize over $`L=R^{o(1)}`$. The same subsequence and lcm arguments apply, and the truncation to the first ranks at common centers uses only the uniform integrability of the squares from §2.

## 4. A near raw role

Use the score, mask and interval hypotheses of [Close §4](../poisson-rows/close.md#4-removing-triples-with-two-roles-in-a-common-part). Assume the first and second lists have unit caps at centers and meet every grid of length NR in $`o(N)`$ labels. Suppose the first and the third lists are both near the same G. Then the expected score is at most the product of the three means plus $`o(1)`$, allowing raw hits in the third list.

Indeed use that proof directly on the three lists. Its common-part hypothesis was used to give (2) for the first and third. Split off a common divisor in the third list and use the same conditional argument, with §3 above. In the second list, every part near G is diffuse by §1. It suffices as there to handle the remaining alternatives

```math
d_w\ge R^\eta\quad\text{or}\quad w/G\ge N R^\eta
```

for any fixed $`\eta>0`$. The [outside first moment](../poisson-rows/close.md#5-an-outside-first-moment) follows in the first case from §3. In the second case the bounded test has $`O(GN^2R^{o(1)})`$ boundary points. Use smoothing radius $`1/(GN^2 R^{\eta/2})`$, so the changed set has measure $`O(R^{-\eta/2+o(1)})`$ and the averaging weights are $`O(R^{-\eta/2})`$ per center. The variance bound and the argument with upper and lower radii give the same conclusion. This proves the assertion.
