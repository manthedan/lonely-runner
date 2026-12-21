# The finite mark is determined by the hidden coordinate

[Statement and proof index](README.md)

Use [the hidden coordinate law](coordinates.md#3-a-bounded-density) in an ergodic extension. Fix the rate $`c>0`$ and the dimension, both preserved by projections. The hidden space $`H`$ uses the rational span of the selected coset, independent of projection under its physical identification. Write $`f_j`$ for the subdensity at a typical selected point of the event $`\lambda\equiv j\bmod d`$ for a fixed $`d\ge1`$. We have $`\sum_{j=0}^{d-1} f_j=f`$ and $`\int f_j=1/d`$. The latter follows from preservation of the selected rate in every residue.

## 1. A partition by residues

Project the process to this residue and send each retained hidden coordinate $`y`$ to $`y/d`$. This is an ergodic extension over the new component since its law intertwines the flows and satisfies [the difference equation (6)](coordinates.md#2-stationary-coordinates). Its typical selected point has density $`f^{(j)}`$ with

```math
f^{(j)}(y/d)=f_j(y). \tag{8}
```

Indeed the conditioning at a root gives a factor of $`d`$ and [the volume change (5)](coordinates.md#1-the-space-and-its-volume) cancels this. All expressions are in common rational coordinates, and the new finite mark is $`(\lambda-j)/d`$. Changing to any canonical target coordinates requires only a common translation and the isomorphism induced by a rational change of basis. In particular the distribution of every measurable intrinsic statistic of the target, unchanged by these choices, is the original one. This follows from the component projection law and [uniqueness of the extension](coordinates.md#2-stationary-coordinates).

Consequently

```math
\frac1d\sum_{j=0}^{d-1}\|f^{(j)}\|_2^2
  =\sum_{j=0}^{d-1}\|f_j\|_2^2\le\|f\|_2^2.
```

By (7) these intrinsic squared norms are at most $`1/c`$, and the two ends have equal expectation. Equality forces pairwise disjoint support up to null sets for the subdensities. Taking all moduli simultaneously, there is a measurable function

```math
F:\{f>0\}\longrightarrow K
```

with $`\lambda_i=F(y_i)`$ for every selected point almost surely, by intensity and countable exhaustion. The residue partitions agree on divisors since they come from the actual point law. We have proved (8) with

```math
f_j=f\,1_{\{F\equiv j\bmod d\}}. \tag{9}
```

## 2. Equidistribution on all height sets

Let $`J`$ be a Borel set in $`(0,1/c]`$ and put

```math
M=\int f(y)\,1_{\{f(y)\in J\}}\,dy.
```

This intrinsic statistic lies in $`[0,1]`$. By (8) and (9) it is exactly the mean over residues of the corresponding $`M^{(j)}`$. All $`M^{(j)}`$ have its distribution, so applying Jensen to squares gives $`M^{(j)}=M`$ for every residue almost surely. By a countable generating family this holds simultaneously as an identity of measures. In particular $`F(y)`$ is Haar independent of $`f(y)`$ under the probability $`f(y)\,dy`$ in the component. Reweighting by $`1/f(y)`$ shows that

```math
|\{y:f(y)\in J,\ F(y)\equiv j\bmod d\}|=
  \frac1d|\{y:f(y)\in J\}|. \tag{10}
```

The bars denote Haar volume, allowed to be infinite. Any finite-volume level set $`\{f>\delta\}`$ therefore also has stationary shape upon cutting to a single residue and dilating by $`1/d`$, with its volume unchanged.

One can include the conditional distribution of the speed given the hidden coordinate as another entry in the test defining $`M`$. In fact (9) shows that on each residue the conditional speed distribution is unchanged by (8). Use a countable generating family on the space of probability measures on the compact speed set. Thus the same conclusions hold for the joint value of the density and the conditional speed law.

## 3. Convergence for large primes

For each fixed component and any bounded measurable $`g`$ on $`H`$,

```math
\sum_p\frac1p\sum_{j\bmod p}
  \left|p\int_{\{F\equiv j\bmod p\}}gf\,dy-\int gf\,dy\right|^2
  \le\int |g|^2f\,dy. \tag{11}
```

This is Bessel's inequality for the centered functions of individual prime residues. In particular, for a uniformly chosen residue at a large prime, the conditional hidden-coordinate distribution tends weakly in probability to the full distribution. Use a countable convergence-determining family of bounded continuous tests. The same argument applies under the uniform distribution on any fixed positive finite volume set from (10).
