# Simultaneous pair and triple correlations

[Main results](README.md) · [Definitions for all orders](finite.md) · [Exact checks](triple.py)

**Theorem.** For increasing sequences of mean gap one with both Poisson pair and Poisson triple correlations,

```math
\frac{50}{23}<G_3<\frac{14}{5}.
```

Here $`G_3`$ denotes the infimum of limsup gaps. The lower bound uses two overlapping intervals. The upper bound uses independent blocks on a grid, with cell moments that cancel on taking translates. Compare the [two-cell construction with limsup three](https://itsdavis.com/solved-conjectures/results/poisson-correlations-bounded-gaps/proof/) and the [single-interval lower bound](https://itsdavis.com/solved-conjectures/results/poisson-correlations-bounded-gaps/finite-order/).

## 1. A cubic obstruction

Consider three consecutive half-open intervals of lengths $`d,b,d`$. Write $`x,y,z`$ for their counts and $`t=x+y+z`$. If $`x+y\ge1`$ and $`y+z\ge1`$ then

```math
F=(y-1)(t-4)(t-5)+(6-2y)xz+\frac{(x)_3+(z)_3}{40}\ge0, \tag{1}
```

using falling factorials. Indeed for $`1\le y\le3`$ use $`(t-4)(t-5)\ge0`$ on the integers. For $`y\ge4`$ the first two terms together are

```math
(y-1)\big((y-4)(y-5)+2(y-4)(x+z)+(x)_2+(z)_2\big)+4xz\ge0.
```

For $`y=0`$ one has $`x,z\ge1`$ and

```math
40F=A(x)+A(z)+160(x-1)(z-1),\qquad
A(u)=(u-1)\big((u-21)^2+39\big).
```

If the limsup gap is strictly below $`d+b`$, the two count conditions hold for all sufficiently late origins. Slide the intervals uniformly over a long prefix. The joint moments through order three converge to those of independent Poisson variables with means $`d,b,d`$, by the [translated-bin calculation](finite.md#3-from-a-sequence-to-the-test), which allows arbitrary fixed bin widths. The limiting expectation of (1) must therefore be nonnegative. It is

```math
b^3-7b^2+20b-20+4d(b-2)^2+2(b+1)d^2+d^3/20.
```

At $`d=8/23`$, $`b=42/23`$ this equals $`-192/60835`$. It stays negative if $`b`$ is increased slightly, giving the strict lower bound.

## 2. The block test

Use $`B=18`$ sites per block and site width $`h=7/30`$. Take independent copies of a law on words $`w=(w_0,\ldots,w_{B-1})`$ of site counts from zero through four. Insert $`w_i`$ independent uniform points at each site, independently across sites. Require at least one point in the first six and one in the last six sites of every word, and at most eleven steps between successive occupied sites within a word. Two consecutive occupied sites across a boundary are then at most eleven steps apart as well. Thus all point gaps are strictly below $`12h=14/5`$.

For $`0\le j\le3`$ write

```math
C_j(n)=\sum_{u=0}^j\binom ju(n)_u(-h)^{j-u}.
```

These are the coefficients of $`v^j/j!`$ in $`e^{-hv}(1+v)^n`$. Require

```math
\mathbb E C_1(w_i)=0 \quad (0\le i<B). \tag{2}
```

For each sorted pattern of offsets $`0=o_1\le\cdots\le o_d<B`$ of size $`d=2`$ or $`3`$, let $`m_\ell`$ be the multiplicity of $`\ell`$ in the pattern. Require

```math
\sum_{s=0}^{B-1-o_d}\mathbb E
\prod_{\ell=0}^{o_d} C_{m_\ell}(w_{s+\ell})=0. \tag{3}
```

**Why these tests suffice.** Write $`W_i`$ for site counts in the infinite concatenation. For any pattern of size two or three with arbitrary span, average the expected product of $`C_{m_\ell}(W_{s+\ell})`$ over one full period of starting sites $`s`$. Every pattern that meets two or more blocks has a block containing just one occurrence. That factor has mean zero by (2), independently of the others. For patterns inside a single block, the sum vanishes by (3). Size-one patterns vanish by (2). These statements also hold after translating any pattern before averaging.

By the inverse expansion

```math
(n)_j=\sum_{u=0}^j\binom ju h^{j-u}C_u(n),
```

the average expected product of the falling factorials is exactly $`h^d`$. In fact every nonconstant term represents a nonempty subpattern, with its leftmost occupied site possibly shifted. This gives the required cancellation for repeated sites as well as distinct ones.

For each $`1\le d\le3`$ consider ordered tuples of distinct points with the first point in one block. Average its site over the block. For any fixed signed site offsets of the remaining points the sum of expected counts over anchor sites is $`Bh^d`$ by the preceding calculation, away from the left boundary. The independent uniform jitters have the same law at each anchor site. Hence after summing over the offsets the expected count for difference intervals $`I_2,\ldots,I_d`$ is $`Bh\prod_{j=2}^d|I_j|`$. Indeed for each fixed anchor jitter the translated sites partition the line, giving $`|I_j|/h`$ after summing the conditional probability over that offset. Only boundedly many offsets enter.

For all rational-endpoint tests the strong law on sufficiently spaced residue classes of blocks gives these limits per block almost surely. Each count is bounded and uses only a bounded neighborhood, with identical laws away from the initial boundary. Boundary losses in arbitrary prefixes are bounded for each test. This proves density one and the desired correlations, after dividing by block length, ordering the points and squeezing all intervals between rational tests.

## 3. Certificate

Take the 118 strings in [triple.py](triple.py), with one site count per digit. Choose one string according to an unknown probability vector, then use it as written or reversed with an independent fair bit. Impose normalization, (2) on the first nine sites and (3) on all pair patterns and on triple patterns $`(0,u,v)`$ with $`2u\le v`$. Reversal gives the omitted equations. There are 118 independent linear equations, with a strictly positive solution.

To check this finite claim the script multiplies each $`C_j`$ by $`30^j`$, sums the two orientations, and solves the integer system by fraction-free elimination. It verifies the solution by direct substitution into the original rows. It also checks the geometric conditions on each word. As a separate check it computes the averaged factorial moments directly for all sorted patterns through span 36. No solver is required to replay these steps.

At least one positive-probability word contains two successive occupied sites eleven steps apart. With positive probability all points in the first lie arbitrarily near its left edge and all in the second near its right edge. Independent repetitions give limsup exactly $`14/5`$.

Finally the matrix of normalization and (2)–(3) before clearing denominators has entries polynomial in $`h`$. Its determinant is nonzero and its solution has all entries positive at $`h=7/30`$. Both properties persist on an open interval around that value. Taking $`h`$ slightly smaller gives the claimed strict upper bound by the same construction.
