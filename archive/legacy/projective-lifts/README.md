# Prime lifts of three Fourier sums

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A moment estimate for homogeneous tests modulo primes gives an upper bound on the measure where three Fourier sums are simultaneously large. The sums have one multiplier divisible by a chosen prime and two prime to it. The two unmarked positions have a gcd bound across the two sets of speeds. No additive energy assumption is needed.

## 1. Results

[Theorem 1](moments.md#1-estimate) concerns the normalized sum $`F=P^{-1}\sum_{p\in[P,2P]}f_p`$, where each $`f_p`$ is a bounded mean-zero function on $`\mathbb F_p^2`$ constant on each direction off zero and vanishing at zero. For any invertible real matrix $`T`$ of size two and $`W=|\det T|^{-1}`$,

```math
\sum_{x\in\mathbb Z^2\setminus\ell} e^{-\pi\|T x\|_2^2}|F(x)|^{2k}
  \ll_k W/P^k+P\sqrt W
```

for every fixed positive integer $`k`$. Here $`\ell`$ is a line through a shortest nonzero vector in the norm $`\|T x\|_2`$.

For the application take the scales of [Theorem 2](lifts.md#1-setup). In particular $`Y=Nh`$, $`X=YM`$ and $`H^{4\tau} h M\le N`$ for fixed $`0<\tau<1/10`$. Use sets $`V_i`$ of at most $`N`$ distinct positive integers at most $`Y`$, with bounded coefficients, and smooth functions of fixed compact support. For primes $`P\le p\le2P`$ consider

```math
\frac1N\sum_{v\in V_i,\ p\nmid v} c_{i,v}
\sum_{m}\psi_i(m/M)e^{2\pi i m v t},
```

using $`p\mid m`$ in the first position and $`p\nmid m`$ in the other two, with $`\psi_1`$ supported away from zero.

At fixed $`s`$, [Theorem 2](lifts.md#1-setup) controls an unmarked sum on average over the lifts $`t=(s+j)/p`$. After Poisson summation, the part outside a single line has a power saving, up to an exceptional set of $`s`$ of measure $`O(H^{-c} M/(N P))`$ for explicit $`c>0`$. When $`V_i`$ is in the upper half of its range a large capped average forces [a rational approximation with many labels divisible by its denominator](lifts.md#4-a-rational-alternative-for-the-original-sums).

[Theorem 3](simultaneous.md#1-statement) assumes in addition

```math
h P^2\le H^{-2\tau} M^2,\qquad
V_2,V_3\subset[Y/2,Y],\qquad
(v,w)\le h\quad (v\in V_2,\ w\in V_3).
```

Then

```math
\sum_p\left|\{t\in\mathbb R/\mathbb Z:
\text{all three sums have magnitude at least } H^{-c/20}\}\right|
  \ll H^{-c/4} M/N.
```

The bound persists with separate shifts of $`O(1/X)`$ in each sum.

For example take $`h=M=H`$, $`N=H^{\nu+o(1)}`$ with $`\nu>2`$ and $`P=H^\tau`$ for sufficiently small fixed $`\tau>0`$. This controls simultaneous large values for individual primes. Contributions from many primes with small individual values, and estimates on products at very large levels, need further arguments. We do not conclude an almost-cover obstruction from this theorem alone.

## 2. Checks

Run Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The exact checks cover 1,910 finite Fourier frequencies, 25,234 line weights, 40,176 dual norm identities, 5,222 signed cycle terms in the distinct-prime expansion, 10,234 lift transforms, 1,110 exceptional residue sets and 12,585 common-divisor cases. The script does not check the analytic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
