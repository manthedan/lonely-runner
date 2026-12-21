# The Ramanujan large sieve across a power gap

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

[Moving coefficients](variation.md) · [Interval profiles](intervals.md) · [Limitations](limits.md) · [Short Möbius expansions](truncation.md) · [Prime windows](primes.md) · [Exact checks](check.py)

Write $`c_q(n)=\sum_{a\bmod q,(a,q)=1}e^{2\pi i a n/q}`$ and $`\varphi`$ for Euler's totient function. For $`0<\delta<1`$, $`H\ge2`$ and $`1\le Q\le H^{1-\delta}`$,

```math
\sum_{1\le n\le H}\left|\sum_{q\le Q} z_q c_q(n)\right|^2
  \ll_\delta H\sum_{q\le Q}\varphi(q)|z_q|^2. \tag{1}
```

The coefficients $`z_q`$ can be arbitrary complex numbers. The bound is for an interval of **positive** integers starting at one. Including the origin, or freely translating the interval, can break the bound. The proof is self-contained.

The [extension to moving coefficients](variation.md) allows a modulation $`e^{2\pi i\lambda_q n/H}`$ at a cost $`O_{\delta,\eta}((1+\max|\lambda_q|)^\eta)`$ for every $`\eta>0`$. This gives a [variance bound](intervals.md) for intervals of varying widths centered at reduced fractions. The [example](limits.md) shows that (1) can fail with a gap $`H/Q`$ larger than any prescribed fixed power of $`\log H`$.

Two applications concern interval counts at the reduced centers of polynomially bounded speeds $`v\le N^C`$. Give each reduced denominator to at most one of its available speeds, and place an interval of half-width $`1/(Nv)`$ there. The [short Möbius expansion](truncation.md) captures the centered count in $`L^2`$ using only full grids of denominators $`v/d`$ with $`d<N^\epsilon`$, for arbitrarily small fixed $`\epsilon>0`$. The [prime-window estimate](primes.md) allows demanding many prime factors of the Fourier frequency beyond those dividing the speed. Neither requires an assumption on typical pairs of speeds.

## 1. Smooth integers and their transform

Fix $`Y=H^\epsilon`$, with $`\epsilon=\epsilon(\delta)>0`$ sufficiently small. It suffices to consider $`H`$ large in terms of $`\delta`$. Smooth means all prime factors $`\le Y`$, and rough means all prime factors $`>Y`$. The number one has both properties. Put

```math
\psi=\prod_{p\le Y}(1-1/p).
```

We will use the estimates

```math
\sum_{p^k\le x}\log p\ll x,\qquad
\sum_{p\le Y}\frac{\log p}{p-1}\ll\log Y,\qquad
1/\psi\ll\log Y. \tag{2}
```

Here and below a prime power has $`k\ge1`$. For the first estimate, every prime power in $`(m,2m]`$ contributes its $`\log p`$ in the factorial formula for $`\log\binom{2m}m`$, whose other prime power terms are nonnegative. Use dyadic $`m`$ and $`\binom{2m}m\le4^m`$. Summing dyadic intervals proves the second. For the last estimate, the weights $`\psi/n`$ on smooth $`n`$ sum to one, and the mean of $`\log n`$ is the second sum by independent geometric valuations. At least half the weight lies on $`n\le Y^{C}`$ for an absolute $`C`$. Now sum $`1/n`$ up to $`Y^C`$.

On $`\ell^2`$ indexed by smooth positive integers consider the matrix

```math
U(n,q)=\sqrt{\frac{\psi}{n}}\,\frac{c_q(n)}{\sqrt{\varphi(q)}}.
```

This matrix is an isometry. Indeed by the Chinese remainder theorem the entries are products over primes, and for each prime $`p\le Y`$ the local column indexed by $`e=\nu_p(q)>0`$ is supported on $`j=\nu_p(n)\ge e-1`$. Its value is $`-r`$ at $`j=e-1`$ and $`(1-r^2)r^{j-e}`$ at $`j\ge e`$, with $`r=p^{-1/2}`$. The column at $`e=0`$ has entries $`\sqrt{1-r^2}\,r^j`$. These formulas follow by subtracting the geometric sums over all residues and over residues divisible by $`p`$. Direct summation gives orthonormal columns. Equivalently, with $`S_p`$ the forward shift on the valuation at $`p`$, each local factor is

```math
U_p=(I-r S_p)^{-1}(I-r S_p^*)D_p,\qquad
D_p(j,j)=\begin{cases}\sqrt{1-r^2}& j=0,\\1& j>0.\end{cases}
```

## 2. A commutator on a shell

For $`L=\operatorname{diag}(\log n)`$ we have

```math
[L,U]=A U+U B,\qquad A=\sum_{p\le Y} A_p,\qquad
A_p=\sum_{k\ge1}\frac{\log p}{p^{k/2}}S_p^k,\qquad
B=\sum_{p\le Y} D_p^{-1} A_p^* D_p. \tag{3}
```

Indeed $`[L,S_p]=(\log p) S_p`$ and $`[L,S_p^*]=-(\log p) S_p^*`$. Commuting $`L`$ past the first factor of $`U_p`$ contributes $`A_p`$ on its left. Commuting it past the second contributes $`D_p^{-1}A_p^*D_p`$ on the right of $`U_p`$. Factors at other primes commute with these operators. The identity holds entrywise, with finite sums for fixed row and column.

For a direct check, after removing the row and column normalizations, the identity at each prime reads

```math
(\nu_p(n)-\nu_p(q)) c_q(n)
  = \sum_{1\le k\le\nu_p(n)} c_q(n/p^k)
  + \sum_{1\le k\le\nu_p(q)} c_{q/p^k}(n).
```

In the second sum, the ratio of the two $`D_p`$ entries cancels the extra totient factor when the last copy of $`p`$ is removed. The displayed identity also follows from the local column formula in §1, using $`\sum_{\ell=0}^{e-1} c_{p^\ell}(n)=p^{e-1}1_{p^{e-1}\mid n}`$ for $`e\ge1`$.

Let $`P`$ project to a shell $`(M/2,M]`$ with $`2\le M\le H`$ and let $`R`$ project to $`q\le T`$, $`1\le T\le H`$. By Cauchy–Schwarz with $`\sum_{p^k\mid n}\log p=\log n`$,

```math
\|P A f\|_2^2
  \le (\log H) \sum_m |f(m)|^2
\sum_{\substack{p\le Y, k\ge1\\M/(2m)<p^k\le M/m}}\frac{\log p}{p^k}
  \ll (\log H)\|f\|_2^2. \tag{4}
```

The last inner sum is bounded by (2). Similarly,

```math
\|B R\|^2=\|R B^*\|^2 \le 2(\log H)\sum_{p\le Y}\frac{\log p}{p-1}
  \ll(\log H)\log Y. \tag{5}
```

Here each entry of $`B^*`$ is bounded in modulus by $`\sqrt2`$ times the corresponding entry of $`A`$. All implied constants in (2), (4), (5) are absolute.

Suppose $`M/2\ge T H^{\delta/2}`$. Set $`K=P U R`$. The operator $`B`$ lowers indices, so (3) gives

```math
L K-K L=P A U R+K B R.
```

Since $`\|L K\|\ge\log(M/2)\|K\|`$ and $`\|K L\|\le (\log T)\|K\|`$,

```math
(\delta/2)(\log H)\|K\|
  \le \|P A\|+\|K\|\|B R\|.
```

Choose $`\epsilon`$ sufficiently small that (5) gives $`\|B R\|\le(\delta/4)\log H`$. Then

```math
\|P U R\|\ll_\delta (\log H)^{-1/2}. \tag{6}
```

By (2) this is precisely enough to pass from the weight $`\psi/n`$ to ordinary counting on each such shell.

## 3. Smooth coefficients

For $`1\le T\le W H^{-\delta}`$, $`W\le H`$, write

```math
F(n)=\sum_{q\le T,\ q\ \mathrm{smooth}} z_q c_q(n),\qquad
E=\sum_{q\le T,\ q\ \mathrm{smooth}} \varphi(q)|z_q|^2.
```

The isometry in §1 gives $`\psi\sum_{n\ \mathrm{smooth}} |F(n)|^2/n=E`$. For smooth $`n\le W`$, split into shells $`M=W,W/2,\ldots`$ as long as $`M/2\ge T H^{\delta/2}`$. By (6),

```math
\sum_{M/2<n\le M,\ n\ \mathrm{smooth}}|F(n)|^2
  \ll_\delta \frac{M}{\psi\log H}E\ll_\delta M E.
```

The remaining smooth $`n`$ are at most $`2 W H^{-\delta/2}`$ and contribute at most $`2 W H^{-\delta/2} E/\psi\ll_\delta W E`$ by the isometry. Summing the shells costs $`O_\delta(W E)`$ in all.

A rough integer $`a\le H`$ has at most $`1/\epsilon`$ prime factors counted with multiplicity. Moreover

```math
\sum_{a\le H,\ a\ \mathrm{rough}}\frac1a\ll_\delta 1, \tag{7}
```

because $`\sum_{Y<p\le H}1/p\le(\log Y)^{-1}\sum_{p\le H}\log p/p\ll 1/\epsilon`$ by (2), and we may sum over ordered prime tuples. For $`1\le Z\le H`$, the number of rough $`a\in(1,Z]`$ is $`O_\delta(Z/\log Y)`$. To see this, write $`a=b p`$ with $`b`$ rough and $`p>Y`$. For each $`b`$ the number of choices is $`O(Z/(b\log Y))`$ by (2), and use (7).

Every nonsmooth $`n`$ has the form $`m a`$ with $`m`$ smooth and $`a>1`$ rough. Then $`F(n)=F(m)`$, so the nonsmooth integers up to $`W`$ contribute

```math
\ll_\delta \frac{W}{\log Y}\sum_{m\ \mathrm{smooth}}\frac{|F(m)|^2}{m}
  \ll_\delta W E.
```

This proves $`\sum_{1\le n\le W}|F(n)|^2\ll_\delta W E`$.

## 4. Arbitrary coefficients

Factor $`q=t d`$ into its rough and smooth parts. By Möbius inversion, $`c_t(n)=\sum_{a\mid(t,n)}a\mu(t/a)`$. Hence

```math
\sum_{q\le Q} z_q c_q(n)
  =\sum_{\substack{a\mid n,\ a\le Q\\a\ \mathrm{rough}}}a
\sum_{\substack{d\le Q/a\\d\ \mathrm{smooth}}} b_{a,d} c_d(n),\qquad
b_{a,d}=\sum_{\substack{a\mid t,\ t d\le Q\\t\ \mathrm{rough}}}\mu(t/a)z_{td}.
```

Cauchy–Schwarz over $`a`$ costs $`O_\delta(1)`$, since the rough part of $`n\le H`$ has at most $`2^{1/\epsilon}`$ divisors. For a given $`a`$ write $`n=a m`$, so $`c_d(n)=c_d(m)`$, and apply §3 at $`W=H/a`$, $`T=Q/a`$. The left side of (1) is at most a constant depending only on $`\delta`$ times

```math
H\sum_{a,d} a\varphi(d)|b_{a,d}|^2.
```

By Cauchy–Schwarz with reciprocal weights and (7),

```math
a|b_{a,d}|^2\ll_\delta
\sum_{\substack{a\mid t,\ t d\le Q\\t\ \mathrm{rough}}} t |z_{td}|^2.
```

Here $`t\ll_\delta\varphi(t)`$ and each rough $`t`$ enters for $`O_\delta(1)`$ divisors $`a`$. Since $`\varphi(td)=\varphi(t)\varphi(d)`$, this proves (1).

## 5. Exact checks

Run `python3 -IB check.py` with Python 3.9 or later. The standard-library script verifies finite instances of the character formula, the geometric inner products including the infinite geometric tail, the commutator at each prime, rough-part expansion with varying coefficients, the elementary upper-bound sieve, the example in [Limitations](limits.md), and the Fourier identity for intervals on a rational mesh. Roots of unity in the character and interval checks are handled by integer polynomial remainder modulo the relevant cyclotomic polynomial. These checks target the arithmetic identities. The asymptotic estimates follow from the proofs.

In the same directory run `python3 -IB check_profiles.py`. The [second checker](check_profiles.py) verifies finite differences, divisor weights, the exact short expansion, primitive shift bijections, collision constraints and the factorial moment identity used for the prime windows.
