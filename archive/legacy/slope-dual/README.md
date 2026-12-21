# A dual sieve for sparse pairs with one structural progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We reduce the remaining range of polynomial exponents for conditional sparse pairs in horizontal dimension two to the single exponent **one**. In particular, a fixed power separation above $`N`$ suffices after the integral normalization. There is no restriction on the shape of the two-dimensional progression. We obtain the same conclusion in higher dimension when the horizontal kernel has no vector of subpower length.

## 1. Conditional moments

Use the [ordinary lattice observations and counts](../slope-standard/README.md#1-statement). In particular the set $`W_N`$ has at most $`N`$ distinct positive integer speeds and additive energy $`o(N^3)`$. At every rational center elect the least speed having that center, possibly in a containing set. Count ordered winning pairs at distinct centers with the two errors $`N(vt-n)`$ in prescribed bounded intervals, which may depend on the speed. Write $`Y_{I,J}`$ for the limiting pair count and $`m_I,m_J`$ for the limiting single means. The observations $`Z`$ allow offsets, fixed principal levels and finite or countable products as in that statement.

Each observed linear lattice has the form

```math
L_N(t)=\{(Bj,N((b j)t-n)):j\in\mathbb Z^d,\ n\in\mathbb Z\},
  \qquad b=a_*B\in\mathbb Z^{1\times d}.
```

Here $`d\ge2`$, $`\det B=1/N`$, $`\|B\|\to0`$, and the hypotheses include

```math
\kappa_N=\min\{\|Bj\|:j\ne0,\ b j=0\}\longrightarrow\infty.
```

**Theorem 1.** Suppose the conditional formula

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails. Take the factor, common divisor $`G`$, comparable scale $`M`$ and sublist $`V`$ from the [integral reduction](../slope-standard/README.md#1-statement), with the [upper bound two](../slope-sieve/README.md#1-statements). Thus

```math
M/G=N^{\mu+o(1)},\qquad 1\le\mu\le2.
```

Then either $`\mu=1`$, or $`d\ge3`$ and $`\kappa_N=N^{o(1)}`$ along the selected sequence.

For example, in horizontal dimension two at all factors, it suffices for (1) that for some fixed $`\epsilon>0`$ at each factor,

```math
\sup_{G\mid\gcd(b)}
\#\{v\in W_N:G\mid v,\ N\le v/G\le N^{1+\epsilon}\}=o(N).
```

In fact the reduction retains a positive fraction of all labels, each with $`v/G>N`$ eventually. The theorem leaves the case $`M/G=N^{1+o(1)}`$ open in general, even for $`d=2`$.

## 2. The small-window estimate

Use just one linear lattice as above. Fix $`1<\mu\le2`$ and take

```math
M=N^{\mu+o(1)},\quad X=M/N,\quad \|a_*\|\le M,\qquad
V\subset [M/C,CM]\cap\mathbb Z,\quad |V|\le N
```

with $`C`$ fixed and $`V`$ of additive energy $`o(N^3)`$. Assume that, outside $`o(N^2)`$ pairs, $`(v,w)\le X^{o(1)}`$ uniformly. Assume also that $`d=2`$ or that $`\kappa_N\ge X^\rho`$ for some $`\rho>0`$. Elect within this list. Write $`A_q`$ for the count of winning hits $`|vt-m|\le1/(qN)`$ and put

```math
\mathcal L(t)=\{(Bj,qN((b j)t-n))\},\qquad
S_q(R)=\{\mathcal L(t)\text{ contains a nonzero point of norm at most }R\}.
```

**Theorem 2.** For fixed $`R,K>0`$ and uniform $`t`$ modulo one,

```math
\lim_{q\to\infty}\limsup_N
q^2\,\mathbb E\!\left[(A_q)_2\,\mathbf1_{\{A_q\le K\}}\,
  \mathbf1_{S_q(R)}\right]=0. \tag{2}
```

Here $`(u)_2=u(u-1)`$, and $`q`$ can be real.

**Deduction of Theorem 1.** If $`\mu>1`$ and the asserted conclusion fails, pass to a subsequence with the kernel bound of Theorem 2 when needed. Divide all speeds and the observed speed row by $`G`$ as in the integral reduction. This keeps the kernel, the energy hypothesis and the failure for the common intervals $`[-1,1]`$, at level one of this linear factor with election within $`V`$. The pair gcd assumption of Theorem 2 follows on the divided list from (3) of the integral reduction, taking the prescribed integer equal to one endpoint and decreasing the exponent sufficiently slowly.

Apply the [prime lift for a single linear factor](../cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) to a compact continuous lattice test minus its Haar mean. At fixed $`R`$ the contribution from the bounded witness is zero in the limiting prime average by (2), since the restrictions of the lift only reduce the count, and the [narrow tail](../cusp-pairs/lift.md#2-a-narrow-count-tail) removes the cap in that average. The complement costs arbitrarily little on exhausting $`R`$ by [the prime mean estimate](../cusp-pairs/lift.md#4-the-prime-means). Consequently the conditional second factorial moment is constant, equal to the square of the mean by the [one-line estimate](../conditional-pairs/moments.md#2-the-one-line-estimate). This contradicts the retained failure.

## 3. Proof of Theorem 2

For two sparse hits write $`v=r a`$, $`w=r c`$ with $`(a,c)=1`$, and $`D=c m_v-a m_w`$ for the displacement. A multiplier description of the $`r`$ common lifts absorbs the prime factors of $`D`$ supported on $`r`$. In these coordinates a structural witness forces many small **dual** vectors. Each such vector has a vertical integer of the form $`E\ell`$, where $`E`$ is the remaining part of $`D`$ and $`\ell`$ is a vertical integer in the original dual lattice. The marginal laws of $`D`$ and $`\ell`$ control prime factors on the two sides of this product. A typical divisor count for a linear form then bounds the supply of dual vectors.

1. [Geometric and arithmetic cuts](geometry.md) gives the many dual vectors, the exact multiplier formula and the exclusion of small relations used throughout.
2. [Integer profiles](profiles.md) obtains the required marginal estimates with a power of $`q`$ to spare. [Divisor concentration](entropy.md) proves arbitrarily small exponential dependence on the profile slack.
3. [Long coordinates](long.md) extracts an extra divisor of $`E`$ before sieving. This ensures that all primes still to be allocated in the main range act on a long coordinate.
4. [The missing prime factors](short.md) controls the factors of $`\ell`$ that could be invisible to the long-coordinate sieve. Two shorter coordinates are allowed. The distinction between one and two active horizontal directions in a lattice count removes a side-length restriction.
5. [The sieve and summation](finish.md) combines these estimates. The reciprocal cost of the extracted divisors cancels with the contribution from primes absent in the remaining sieve.

## 4. Finite checks

Run the arithmetic checks on Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_dual.py
python3 -IB check_entropy.py
python3 -IB check_short.py
```

The [dual map check](check_dual.py) covers 327,294 lifts and 47,851 exact primal and transpose maps. The [entropy and sieve checks](check_entropy.py) cover 442,275 rank profiles, 1,024 harmonic products and 44,981 prime-square lifts. The [short-coordinate checks](check_short.py) cover 5,577,913 determinants, 2,792 extractions and 44,318 modular incidences. These checks illustrate the finite identities. The limit arguments are proved in the text.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
