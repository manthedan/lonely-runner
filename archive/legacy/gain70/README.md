# An asymptotic gain of 7 percent in the Lonely Runner problem

**AI-assisted computational preprint for independent review, 18 December 2026.** This is a supplement to the [5.5 percent proof](../../../gain55-preprint/gain55.md). It uses exact finite calculations. The new bound has not been formally verified. [Repository index](../../../README.md)

Write $`\|x\|`$ for distance to the nearest integer and give $`\mathbb R/\mathbb Z`$ normalized length.

**Proposed theorem.** There are $`n_0`$ and $`\delta_0>0`$ such that for all $`n\ge n_0`$ and every set $`V`$ of $`n`$ distinct positive integers,

```math
\boxed{\displaystyle
  \left|\left\{t\in\mathbb R/\mathbb Z:
  \|vt\|>\frac{1.07}{2n}\ \text{for every }v\in V\right\}\right|
  \ge\delta_0.}
```

This radius equals $`107/(200n)`$, giving a gain of $`7`$ percent relative to $`1/(2n)`$. Neither $`n_0`$ nor $`\delta_0`$ is evaluated here.

We track the interval length lost when two runners pass the observer near the same time. The new step is to give different weights to shifts of time and to count overlaps at distinct rational centers. This tightens the bounds on how many speeds can share a prime factor. For smaller speeds we group rational centers by their reduced denominators. For larger speeds we quantify how much common divisibility would be needed to leave almost no time uncovered. The two requirements turn out to be incompatible. The argument concerns the common start and leaves the conjectured $`1/(n+1)`$ bound open.

## 1. Reduction

A failure gives a sequence with $`n\to\infty`$ and uncovered measure tending to zero. Put $`N=n/1.07`$, so the tested radius is $`1/(2N)`$. We may assume all speeds are bounded by $`N W_N`$ with $`W_N=\sqrt{\log N}`$.

Indeed let $`M=\lfloor2N\rfloor`$. We have $`n\le0.5759M`$ eventually and almost coverage at the larger radius $`1/M`$. Apply [Theorem 1 of the height reduction](../light-grid/README.md) with divergent factor $`\sqrt{\log M}/4`$. Divide the retained speeds by their gcd, preserving uncovered measure. They are eventually bounded by $`N W_N`$. Returning to radius $`1/(2N)`$ increases uncovered measure by at most $`2n(1/M-1/(2N))=o(1)`$. Restore the size to $`n`$ by adding arbitrary distinct positive integers within the height bound. This can only improve coverage.

Alternatively, [a logarithmic moment argument](moment.md) obtains the height cutoff directly on the selected high integers. This second route uses the proof here and gain55.md alone.

## 2. Proof map

All terminating decimals are exact. We use gain55.md for the definitions and earlier inequalities as follows.

1. Sections 2–5 of gain55.md give the overlap charges, profile tests (3)–(7), translation estimates (8)–(14) and prime constraints (15)–(19). [Prime caps](caps.md) specifies the changes in constants, partially weighted counts and stronger constraints, including [weighted shifts and a count of overlaps at distinct centers](shifts/README.md). Section 9 of gain55.md gives the method for verifying the profile bounds.
2. [Low speeds](low.md) groups speeds by the exponents of $`2,3,5`$ modulo $`4,2,2`$ and counts overlaps at reduced centers. It uses the continuous mixed-pair calculation in Section 10 of gain55.md with an asymptotic coprimality count. Two profile tests force the low mass below $`0.49`$ via [a bound for each low partner](force.md) and [a refinement for even pairs](even.md).
3. [High speeds](high.md) uses (23) of gain55.md. A new bound for the coprime pairs permits lowering the baseline for high pairs to $`0.57`$ with [a further discount](ratios.md) when their ratio is small. Costs assigned to the shared prime powers control the other pairs and the possible losses on mixed pairs. One correction removes charges when a prime is too large for both endpoints. A [weighted median estimate](median.md) gives a second correction when the prime-power costs at the two endpoints differ. The divisibility of the low speeds gives [a third correction](high.md#6-low-partners-already-divisible-by-small-primes).
4. [The Euler product](entropy.md) uses the height cutoff to average the resulting cost over exact valuation classes. A [periodic bound](spectrum.md) on the positive part of a logarithm exploits the distribution of these classes through 128 Fourier frequencies. A [positive vector estimate](ratios.md#3-upper-bounds-by-positive-vectors) averages the ratio discount over all high speeds, including those outside the selected subset. After [bounding the prime tail](tail.md), the calculation gives the contradiction via a finite partition in the low mass and the excess multiplicity parameter.

## 3. Reproduction

From this directory run

```sh
./verify.sh >fresh.out
cmp replay.out fresh.out
```

Use Python 3.10 or later with assertions enabled and GNU C++17 with 128-bit integers. The [launcher](verify.sh) defaults to two workers. Set *OMP_NUM_THREADS* to change that count, or *OPENMP=0* to disable OpenMP in C++. It builds in a temporary directory. No external Python packages are used.

The [expected output](replay.out) covers 25 profile tests with 34,463,220 recorded points and 15,893,757 rising edges, five earlier mixed integrals, two further low-partner calculations and an even-pair estimate over 7,776 classes, 352 bins for the high row bound, 65,536 divisor patterns, and 586 parameter rectangles. The geometry tests exclude 42 rectangles. Each of the remaining 544 gives a strictly positive certified margin, at least $`0.001568`$ after division by $`T`$.
