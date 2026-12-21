# Pair gcds at a large common displacement

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At three simultaneous hits, suppose the integral displacements have a common factor larger than every fixed power of the logarithm. After removing the gcd of the three speeds, the pair gcds have no prime power as large as $`(\log N)^{3+\epsilon}`$. We also bound each full pair gcd by $`\exp((\log N)^{2/3+\epsilon})`$. These conclusions require no previous restriction on the gcds and hold simultaneously over all triples.

## 1. The bounds

Let $`N\to\infty`$. Use at most $`C N`$ distinct positive integer speeds of size at most $`N^C`$, with $`C`$ fixed. At uniform time $`t`$ modulo one a hit at $`x`$ is an integer $`n_x`$ with $`|x t-n_x|\le T/N`$ for fixed $`T>0`$. Its center is $`n_x/x`$. Use a common real lift of time. For any triple of hits with three distinct centers, put

```math
\begin{aligned}
  D_{xy}&=(x n_y-y n_x)/(x,y),\\
  d&=(|D_{xy}|,|D_{xz}|,|D_{yz}|),\\
  u&=(x,y)/(x,y,z),\qquad L=\log N.
\end{aligned}
```

Parentheses on integers denote greatest common divisors. Write $`\omega(u)`$ for the number of distinct prime factors of $`u`$.

**Theorem 1.** For any $`f_N\to\infty`$ and fixed $`\epsilon>0`$, with probability tending to one, every such triple with $`d\ge L^{f_N}`$ satisfies, at each ordered choice of pair,

```math
\begin{gathered}
p^j\mid u\quad(p\ {\mathrm{prime}},\ j\ge1)
  \quad\Longrightarrow\quad p^j<L^{3+\epsilon},\\
\omega(u)\le L^{2/3+\epsilon},\qquad
\log u\le L^{2/3+\epsilon}.
\end{gathered} \tag{1}
```

In particular these conclusions hold outside negligible expected total score for nonnegative scores of uniformly integrable total supported on those hits.

For application to [shorter relations](../critical-triples/README.md#1-statement), take the primitive normal $`a x+b y+c z=a n_x+b n_y+c n_z=0`$ with $`c>0`$. Put $`c_*=c/u`$ and $`W=\max(x,y)/(N(x,y))`$. Then $`c_*`$ is an integer and $`|D_{xy}|=c_* d`$ by [Prime gap (1)](../prime-gap/README.md#1-statement).

**Corollary 2.** The hypothesis $`d\ge L^{f_N}`$ in Theorem 1 can be replaced by $`W/c_*\ge L^{f_N}`$ at **one** pair, with (1) still holding at all three pairs. This includes a fixed power gap between $`W`$ and $`c_*`$.

Indeed the probability of any pair with $`0<|D_{xy}|<W/L`$ is $`O(1/L)`$ by [the pair count](narrow.md#1-probabilities-at-one-pair). Apply Theorem 1 with $`f_N-1`$ to the other occurrences.

The earlier [gcd comparison](../critical-triples/cuts.md#1-the-comparison) charges triples with a pair gcd ratio of positive exponent against an independent baseline. Here the large common displacement gives an exclusion in probability. The result does not cover all triples in that comparison or settle the single-grid question.

## 2. Guide

* [Narrowing the window](narrow.md) sends a triple with the stated common factor to a triple at radius $`T/(QN)`$, for any $`1\le Q\le L^2`$. Replacing a prime in the common factor pays for the two powers of $`Q`$ in the natural pair normalization.
* [One prime at a time](levels.md) uses projection at the exact common level of the pair. Summing over the levels before summing over primes keeps the bound uniform in the number of prime powers.
* [Consequences](bounds.md) chooses different $`Q`$ for the single-prime-power and total bounds. Both arguments start from the same unrestricted estimate.
* [Checks](checks.md) verifies the lift, the orders and the summations in finite examples.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
