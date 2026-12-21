# Relative gcds of three returns at unrestricted height

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

There is no size bound here on an individual label or on any common divisor of a whole list. We prove that a large common divisor of the three normalized displacements forces each pair gcd to be close on the exponent scale to the triple gcd. The price is an exceptional set of times of measure tending to zero. This gives an application to hits with short primitive normals.

## 1. Relative gcds

Take a set $`V`$ of at most $`C N`$ positive integers, fixed $`C,T>0`$, and uniform time $`t\bmod 1`$. At a common real lift of time, use hits $`(v,n)`$ with

```math
v\in V,\qquad n\in\mathbb Z,\qquad |v t-n|\le T/N.
```

For an ordered triple with three distinct centers $`n_i/v_i`$ write

```math
\begin{aligned}
  G&=(v_1,v_2,v_3),& D_0&=\max_i v_i/G,&
  u_i&=(v_j,v_k)/G\qquad (\{i,j,k\}=\{1,2,3\}),\\
  D_{ij}&=(v_i n_j-v_j n_i)/(v_i,v_j),&
  d&=\gcd_{i<j}|D_{ij}|.
\end{aligned} \tag{1}
```

Parentheses around integers denote a gcd.

**Theorem 1.** Fix $`A,\epsilon>0`$ and any $`J=J(N)\to\infty`$. The probability of existence of a triple as in (1) with

```math
D_0\le N^A,\qquad d\ge J,\qquad
\max_i u_i\ge N^\epsilon \tag{2}
```

is $`o(1)`$.

In particular a single event of probability $`1-o(1)`$ suffices to have $`u_i\le N^{o(1)}`$ simultaneously for all these triples with the first two conditions. Take $`\epsilon`$ to zero slowly. Both the exponent and the exceptional probability can be chosen uniformly in the original list by the subsequence criterion.

## 2. Transfer to short normals

Let $`\mathcal R`$ be the union of the four exponent ranges in [Short primitive relations, Theorem 1](../primitive-harmonics/README.md#1-the-result), always with $`0<\alpha<\beta`$. In particular $`\alpha<1`$ and $`\beta<1`$. Use a **fixed compact subset** $`\mathcal K\subset\mathcal R`$.

**Theorem 2.** With probability $`1-o(1)`$ there are no triples of hits having at least two different centers and a primitive integral vector $`m`$ with all entries nonzero satisfying

```math
\sum_i m_i v_i=0,\qquad
  \left(\log_N\max_i|m_i|,\ \log_N D_0-1\right)\in\mathcal K. \tag{3}
```

No conditions on the smaller components of $`m`$ are imposed. One can also allow distances $`o(1)`$ from $`\mathcal K`$ in (3).

All conclusions hold for three separate lists by taking their union. Theorem 2 also gives expected total score $`o(1)`$ for any nonnegative scores supported on the indicated triples whose totals are uniformly integrable. This follows by truncation at a large constant. For instance it suffices to have a fixed cap on the sum at each ordered pair of distinct centers, by the [moment bound for distinct centers](../distinct-tails/README.md). A cap at an ordered pair of labels alone is a different assumption.

## 3. Proof guide

* [Windows](windows.md) passes to a list of polynomially bounded ratios relative to a reference label, then to a narrow window using common prime factors.
* [Levels](levels.md) estimates the total logarithmic contribution of primes at which many labels differ from the reference.
* [The remaining primes](rare.md) are controlled using a single projected center and the variance bound for reduced fractions. This proves Theorem 1.
* [Clearing denominators](transfer.md) reduces the remaining triples to polynomially bounded lists and proves Theorem 2.
* [A family of examples](example.md) shows why a power saving can fail at arbitrary height, even for a cap at each ordered pair of distinct centers.

These results leave the single-grid question and the Lonely Runner conjecture open.

## 4. Checks

With Python 3.10 or later and assertions enabled run

```sh
python3 -IB check.py
```

The [script](check.py) checks (13) on 109,620 ordered triples with reference labels, tests 110,360 projected congruences and compares the conditional and unconditional probabilities over 49,652 residue classes. It verifies the prime example on 7,344 successful branches. The replay gives the counts. The asymptotic estimates use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
