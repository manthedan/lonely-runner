# A gap in prime factors below the common displacement

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Three simultaneous hits with distinct centers determine an integer normal. The [divisor gap](../pairing/README.md#1-the-divisor-gap) rules out certain divisors of its coefficients that exceed a fixed power of $`N`$. Here we work also when the prime factor and the common displacement are both smaller than every fixed power. The result applies to all triples simultaneously.

## 1. Statement

Use a list of at most $`C N`$ distinct positive integer labels of size at most $`N^C`$, with $`C`$ fixed and $`N\to\infty`$. At uniform time $`t`$ modulo one, a hit at label $`x`$ has an integer $`n_x`$ with $`|x t-n_x|\le T/N`$, for fixed $`T>0`$. Its center is $`n_x/x`$. Use the same real lift of $`t`$ for all hits.

For any three hits at three distinct centers use the unique primitive integer normal $`(a,b,c)`$ satisfying

```math
a x+b y+c z=a n_x+b n_y+c n_z=0,\qquad c>0.
```

All entries are nonzero. For an ordered choice of two labels of the triple put

```math
\begin{aligned}
  \gamma&=(x,y),\qquad u=\gamma/(x,y,z),\qquad c_*=c/u,\\
  W&=\max(x,y)/(N\gamma),\qquad
    D_{xy}=(x n_y-y n_x)/\gamma,\\
  d&=(|D_{xy}|,|D_{xz}|,|D_{yz}|).
\end{aligned}
```

Parentheses on integers denote gcds. We have $`u\mid c`$ by the label relation and

```math
|D_{xy}|=c_* d. \tag{1}
```

Indeed the cross product of the labels and numerators is an integer multiple of the primitive normal. Its coordinate gcd is $`d(x,y,z)`$ by [Common prime factors (1)](../common-factors/README.md#1-the-estimates).

All logarithms are natural. Put

```math
H=\log\log N,\qquad A=\exp(H^{10^7}).
```

The large absolute exponent is only for convenience. In particular $`A`$ is eventually smaller than $`\exp((\log N)^\eta)`$ for every fixed $`\eta>0`$.

**Theorem 1.** For fixed $`0<\delta<1`$, the probability that there exists such a triple, ordering and prime $`p`$ with

```math
p\mid c_*,\qquad A\le p\le d^{1-\delta} \tag{2}
```

tends to zero. The same conclusion holds with $`W/c_*`$ in place of $`d`$.

For the second formulation, for any fixed $`\lambda>0`$ we can discard at cost $`O(\lambda)`$ all pairs with $`0<|D_{xy}|<\lambda W`$, by the [pair count](inputs.md#1-projection-to-a-pair). Then (2) with $`W/c_*`$ implies (2) with $`d`$ and $`\delta/2`$ for sufficiently large $`N`$, by (1). Let $`\lambda`$ tend to zero after taking the limit.

**Corollary 2.** Fix $`\sigma>0`$. Except on an event of probability tending to zero, at every pair of such a triple with $`W/c_*\ge N^\sigma`$ one has

```math
c_*=c_0 M,\qquad c_0\le\exp(H^{10^7+1}),
  \qquad p\mid M\ \Longrightarrow\ p>N^{\sigma/2}
  \quad(p\ {\mathrm{prime}}). \tag{3}
```

Indeed Theorem 1 with $`\delta=1/2`$ leaves only primes below $`A`$ in the indicated small part. For each pair the event that a given integer $`r`$ divides a nonzero displacement has probability $`O(1/(N^2 r))`$. Summing over all pairs and all powers of primes below $`A`$, with the weight $`\log p`$ on each $`p`$-power, bounds the expected sum of the logarithms of the small parts of the displacements by $`O(\log A)`$, by Mertens' estimate. Use Markov and (1).

Any of these conclusions can be imposed at negligible expected cost on scores with uniformly integrable total. In (3) the small part now ranges over just $`(\log N)^{o(1)}`$ **dyadic sizes**. The omitted factor $`u`$ of the original coefficient can depend on the triple. This result alone does not control $`u`$, exclude the shorter triples or settle the single-grid question.

## 2. Guide

* [Preparing the inputs](inputs.md) preserves a large set of earlier common primes. We select two scales and condition on the displacement left after removing the selected prime and a large part of the common displacement.
* [Transferring two extensions](transfer.md) combines their selected primes with one new common prime. There is no fixed power lower bound on that new prime.
* [An excess of prime factors](surplus.md) uses the earlier common primes together with new coincidences. The resulting displacement has too many prime factors for the one-pair estimate. The exponential bound absorbs losses from both scales and the number of possible decompositions of the output.

## 3. Checks

* [Finite checks](checks.md) test the integer identities, projections and estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
