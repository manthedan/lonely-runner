# Prime gaps force many different scales of divisors

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At three visits to a small interval, suppose a growing prime divides the displacement of the first two speeds but is lost from the common displacement. For the range of heights below, this forces a rich set of divisor scales in the gcd of the first two speeds relative to the third. One may first discard any prescribed primes of small total reciprocal weight. There is no bound on how many factors are discarded this way.

## 1. The test

Take at most $`CN`$ distinct positive integer labels, a uniform time $`t`$ modulo one and hits $`|xt-n_x|\le T/N`$ with integral numerators on a single lift. On any triple $`x,y,z`$ at three different centers $`n_v/v`$, let $`(a,b,c)`$ be the primitive integral normal to the labels and numerators with $`c>0`$. Use

```math
\begin{aligned}
  G&=(x,y,z),&u&=(x,y)/G,&D_0&=\max(x,y,z)/G,\\
  D_{xy}&=(x n_y-y n_x)/(x,y),&
  d&=\gcd(D_{xy},D_{yz},D_{zx}),& f&=|D_{xy}|/d.
\end{aligned}
```

Parentheses on integers here denote gcd.

Fix $`C,T,A,\kappa>0`$, $`0<\delta,\epsilon<1`$ and $`1/2<\rho<1`$. Let $`p`$ be the largest prime dividing $`f`$ with $`p\le d^{1-\delta}`$, using one if none exists. Take $`P_N\to\infty`$. For every ordered pair $`x,y`$ and rational direction $`[a:b]`$ one may prescribe a set $`\mathcal T`$ of primes with

```math
\sum_{r\in\mathcal T}1/r=o(1) \tag{1}
```

uniformly in the prescriptions, which may depend on $`N`$.

At each integer $`h\ge1`$ let

```math
\begin{aligned}
  \mathcal D_h(u,\mathcal T)=\{\lfloor\log m\rfloor:\quad&
    m\mid u,\quad \Omega(m)\le \lceil(2h)^\rho\rceil,\\
  &r\mid m\ \Longrightarrow\ r\notin\mathcal T,\ \log\log r\le h
    \text{ for every prime }r\}.
\end{aligned}
```

Use positive divisors and count prime factors with multiplicity in $`\Omega`$. The trivial interval count is $`\exp(h+o(h))`$.

**Theorem 1.** The probability of any triple with

```math
\begin{aligned}
  D_0\le N^A,\qquad d\ge N^\kappa,\qquad p\ge P_N,\\
  |\mathcal D_h(u,\mathcal T)|\le\exp((1-\epsilon)h)
    \quad\text{for every integer }h\ge\log\log p
\end{aligned} \tag{2}
```

tends to zero.

In particular a prescribed pool can contain arbitrarily many prime factors of $`u`$, even with varying omissions. For instance if the entire list consists of multiples of $`g`$ except for a third group obtained by deleting arbitrary prime factors of $`g`$, use all its factors of size at least $`U_N`$ if they have total reciprocal weight tending to zero there. The smaller ones cost little if $`\log\log U_N=o(\log\log P_N)`$. The test concerns $`u`$ itself, so in this example any further factors from the labels must be taken into account.

## 2. Relative restrictions

If only $`\exp(h^\beta)`$ distinct primes of $`u`$ outside $`\mathcal T`$ occur through $`\exp(\exp h)`$, with $`\beta<1-\rho`$, the interval bound in (2) holds for large $`h`$. Indeed even the number of products is at most $`(1+\exp(h^\beta))^{\lceil(2h)^\rho\rceil}=\exp(o(h))`$. This includes [Pivot Count, Theorem 2](../pivot-count/README.md#2-lost-primes) by taking $`\rho`$ sufficiently close to $`1/2`$. The same argument works if their logarithms occupy $`\exp(h^\beta)`$ unit intervals, since for a fixed sequence of intervals the product logarithms span length at most $`\lceil(2h)^\rho\rceil`$.

We can dispense with prescribing a pool in the following situation. At each ordered pair and direction prescribe any set of admissible values of $`u`$. Suppose for any two values $`u,v`$ in this set and all integers $`h\ge\log\log P_N`$, the prime factors of $`u/(u,v)`$ of log-log at most $`h`$ have logarithms in at most $`\exp(h^\beta)`$ unit intervals, for fixed $`0<\beta<1/2`$.

**Corollary 2.** The first line of (2) with $`u`$ admissible has probability $`o(1)`$. In particular one may allow arbitrary common parts and a bounded number of prime substitutions, without controlling the total number of prime factors of the common parts.

Here and in Theorem 1 all six permutations may be tested at once. The conclusions apply also to expectations of scores on these triples when the total nonnegative score is uniformly integrable, by truncation. They do not exclude a general triple or prove the single-grid statement.

## 3. Proof guide

* [Inputs](inputs.md) makes the two reductions to a common test and explains how the marked orbits are used.
* [Counting](count.md) uses the same scale for the chosen primes and the largest prime at which the two relative gcds differ. The last reciprocal estimate pays for one of these primes after fixing all other factors.

## 4. Finite checks

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) verifies 22,798 factor drops at common centers, including 8,851 square exceptions. It runs 34,862 unit tests, 11,924 with a strictly higher anchor. Using logarithms to base two for exact arithmetic, 2,560 lists use 4,576 residual intervals and test 80,457 shifts. Finally the script compares the full activation law and the reciprocal sum on 98 cells, with 1,176 products and 36,736 occurrences after activation. The distinguished prime is largest on 392 products and a prime of the other factor is largest on 784. These tests do not verify the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
