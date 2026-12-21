# Conditional pair moments without a bound on shared centers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At a return of a progression, observe an arbitrary color of its horizontal index. We prove that a sparse pair count still has its usual conditional mean, under a condition on the prime divisors of the progression coefficients. This removes the restrictions on how sparse speeds can share rational centers in [the marked fiber theorem](../marked-fiber/README.md). For almost covers, it forces a positive proportion of the speeds to have a common divisor with many small prime factors whenever almost all pairs have large reduced height.

## 1. The conditional pair formula

Take $`W\subset[1,N^C]`$ with at most $`N`$ positive integers, $`C`$ fixed, with additive energy $`E_+(W)=o(N^3)`$. Suppose that for a fixed $`\mu>b=2.702762943\ldots`$ and some $`\eta_N\to0`$, all but $`o(N^2)`$ ordered pairs in $`W`$ satisfy

```math
\max(v,w)/\gcd(v,w)\ge N^{\mu-\eta_N}.
```

Use [the four-omission threshold](../four-omissions/README.md#1-weighted-triples) and [its moment applications](../four-branches/README.md#2-applications) throughout.

Take time $`t`$ uniform modulo $`N!`$. Elect the least speed of $`W`$ at each rational center $`n/v`$. Write $`R_v(n)`$ for the indicator that $`v`$ wins there and $`\omega_v`$ for its average over $`n\bmod v`$. For intervals $`I_v,J_v\subset[-K,K]`$, possibly empty and varying with $`N,v`$, with $`K`$ fixed, put

```math
\begin{aligned}
  X_I(t)&=\sum_{v\in W}\sum_{n\in\mathbb Z}
    R_v(n)1_{\{N(vt-n)\in I_v\}},\\
  Y_{I,J}&= X_I X_J-X_{I\cap J},&
  m_I&=\lim_N N^{-1}\sum_{v\in W}\omega_v |I_v|.
\end{aligned}
```

The intersection is label by label. Thus $`Y_{I,J}`$ counts ordered pairs of distinct winning hits. Use joint subsequences with convergent means.

Let $`Z`$ denote the ordinary observations of [the plane observation theorem](../pair-sparse/README.md#1-statement) at all principal levels, including the polynomial observations, with polynomial bounds on all fixed windows. Use one primary presentation as in [the affine incidence](../marked-fiber/extended.md#1-affine-incidence). In its integral frame choose a primitive extended column $`c`$ measurably from $`Z`$, at a fixed layer $`k`$, on the event where the choice is made. With horizontal dimension $`d`$, require $`d\ge2`$ or $`k\ne0`$. The original coordinates $`(j,n,k)`$ have gcd one. Write the speed as $`s_N j+h_N^T k`$ with integral coefficients converging profinitely to $`s,h`$. Reveal a mark $`r_N(j)`$ in a fixed compact metrizable space depending arbitrarily on the original horizontal index.

**Theorem.** Suppose the set of primes

```math
D=\{p:\ s=0\bmod p,\ h^T k=0\bmod p\}
```

satisfies $`\sum_{p\in D}1/p<\infty`$. Then in every such joint limit,

```math
\mathbb E[Y_{I,J}\mid Z,c,r]=m_I m_J. \tag{1}
```

There is no condition on the ratios between labels meeting at the same center.

A countable family of horizontal tests on rational multiples of the column is one such mark. Integrality tests are already in $`Z`$. We can partition by the column and layer, and use countably many observations given by increasing systems to which the finite result applies. The [corresponding first moment](../pair-sparse/README.md#1-statement) is $`m_I`$, so (1) gives conditional variance $`m_I`$ for $`X_I`$.

**Extension.** With $`H^*(B)=\sum_{p\le B}1/p`$ it suffices that

```math
\liminf_{B\to\infty}
  \frac{\sum_{p\in D,\ p\le B}1/p}{\sqrt{H^*(B)}}=0. \tag{2}
```

The main proof uses summability. [The cutoff adjustment](exceptional.md#1-allowing-more-common-primes) proves the extension.

## 2. An obstruction to almost coverage

Use the setting of [the conditional moment obstruction](../fiber-mean/README.md#1-the-setting). Thus $`V`$ consists of at most $`N`$ distinct positive integers in $`[1,N^C]`$, almost all pairs meet the above height hypothesis and

```math
\Pr_t(\|vt\|>1/N\text{ for every }v\in V)\to0.
```

**Corollary.** Along a subsequence there are sets $`A_N\subset V`$ with $`|A_N|\ge\delta N`$ for some fixed $`\delta>0`$, and a fixed set of primes $`D`$ with

```math
\sum_{p\in D,\ p\le B}\frac1p
\ \ge\ c_0\sqrt{H^*(B)}
  \qquad(B\ge B_0)
```

for some $`c_0>0`$, such that every fixed finite product of distinct primes in $`D`$ eventually divides every speed in $`A_N`$. One may take $`A_N`$ from a single layer in a fixed finite merger of the structural classes.

The proof is [by the finite line laws](exceptional.md#2-the-common-divisor). The order of limits matters. There is no asserted growth rate for the number of these primes usable at size $`N`$. This gives a necessary condition on a hypothetical almost cover.

## 3. Proof map

The [assembly](proof.md) proves (1). It uses the following ingredients.

* [Clock cells](../clock-cells/README.md) give a bounded covariance kernel for a single mark. [Spectral smoothing](smoothing.md) shows that the part tested against a centered function of the remaining lattice coordinates has spectral density in $`L^{4/3}`$ after averaging the base coordinates.
* [A prime product](cutoff.md) bounds a rational dilation average from above on these vectors. [The action on sparse centers](centers.md) gives convergence to the identity in the opposite direction by coupling the old and new winners. These two facts give strong convergence.
* [A bounded commutator](positive.md) then forces the winning label to be divisible by nearly all the primes in the harmonic average, on the part of the kernel under consideration. [A shift by fractions with prime denominator](projection.md) eliminates this part. [Dispersion of valuations](valuation.md) gives an independent consequence of the strong convergence.
* [The single-selection formula with a numerator residue](residues.md) tests the remaining dependence on the column itself.

## 4. Exact checks

Run [the arithmetic checks](check_centers.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_centers.py
```

They verify 10,359 numerator densities for the prime product, 556,248 clock comparisons on subsets of the first eight positive integers, and 1,530 valuation increments including the centering and variance computations. These finite checks illustrate the identities used in the proof. The limiting assertions are analytic.
