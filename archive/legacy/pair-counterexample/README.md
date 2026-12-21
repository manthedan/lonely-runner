# Opposite pair correlations at the same summable energy

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We construct two strictly increasing sequences of positive integers whose additive energies have the same asymptotic equivalent. The normalized energy series converges for both. One sequence has Poissonian pair correlation for almost every dilation. For the other, the pair counts are unbounded for almost every dilation, at every positive scale.

## 1. Results

Write $`W_N=\{a_1,\ldots,a_N\}`$ for a sequence's first $`N`$ terms. Put

```math
\begin{aligned}
  E(W_N)&=|\{(x,y,z,w)\in W_N^4:x-y=z-w\}|,\\
  F_{W_N}(t,s)&=\frac1N\sum_{\substack{x,y\in W_N\\ x\ne y}}
    \mathbf1_{\|t(x-y)\|\le s/N},
\end{aligned}
```

where $`\|\cdot\|`$ means distance to the nearest integer. Let

```math
L(N)=\sqrt{\frac{\log\log N}{\log\log\log N}}
```

for all large $`N`$. Take either one of the functions

```math
\psi(N)=\frac{2e^{-0.001 L(N)}}{3\log N},
  \qquad \psi(N)=\frac2{3\log N\,(\log\log N)^b},\quad b>1.
```

Extend over finitely many initial integers so that $`\psi`$ is weakly decreasing and takes values in $`[0,1]`$. In both cases $`\sum_N\psi(N)/N`$ converges by the integral test.

**Theorem.** For each choice of $`\psi`$ there are two sequences with

```math
E(W_N)\sim N^3\psi(N),\qquad
a_N\le N\exp(O(\log\log N\log\log\log N)).
```

For the first, almost every $`t`$ satisfies $`F_{W_N}(t,s)\to2s`$ for all $`s>0`$.
For the second, almost every $`t`$ has infinitely many $`N`$ with

```math
F_{W_N}(t,e^{-0.002 L(N)})\ge e^{0.002 L(N)}.
```

The latter property in particular gives infinite upper limit at each fixed $`s>0`$.

This treats the convergence direction of [Bloom, Chow, Gafni and Walker, Fundamental Question 1.7](https://arxiv.org/pdf/1709.02634#page=4). Their proposed implication from convergence fails even with a specified asymptotic equivalent for the energy. [Aistleitner, Lachmann and Technau, Theorem 1](https://arxiv.org/pdf/1802.02659#page=3) give a metric Poissonian sequence with large energy illustrating failure of a criterion in the other direction.

The result is consistent with [pair concentration](../pair-concentration/README.md). In each case the normalized energies tend to zero, so the statistic at a fixed radius converges in probability. The second sequence has large deviations recurring almost everywhere. Its energy lies above every eventual bound $`N^3/(\log N)^{1+\varepsilon}`$ for fixed $`\varepsilon>0`$.

## 2. Proof map

* [Blocks of progressions](blocks.md) choose many comparable steps $`s_i`$ as divisors of a common squarefree integer. The energy depends on $`\sum_{i,j}\gcd(s_i,s_j)`$. Near rational centers with denominator $`q`$, the pair count depends on $`\sum_i\gcd(s_i,q)`$. Averaging the square of the latter over $`q`$ creates a gain from primes dividing exactly one of $`s_i,s_j`$.
* [The sequence with large deviations](sequence.md) places the blocks and proves recurrence by counting distinct and repeated centers separately. A thin collection of extra progressions sets the energy equivalent at every prefix.
* [The random sequence](random.md) gives the positive example. It uses uniform difference counts and an elementary approximation by a rational grid. For the second function this argument gives the random model of [Bloom, Chow, Gafni and Walker, Theorems 1.5 and 1.6](https://arxiv.org/pdf/1709.02634#page=4) throughout the convergence range $`b>1`$.

## 3. Finite checks

The [block script](check_blocks.py) compares all 400 step pairs on 30,030 residues with the prime-factor formula. It also checks exact progression energies at 23 lengths and the count of distinct primitive centers. The [count script](check_counts.py) tests 25 recurrence grids and 390,240 rotation prefixes. These examples check identities used in the proof. The asymptotic claims are independent of the finite checks.

```sh
python3 -IB check_blocks.py
# Gram tests 400 step pairs over 30030 residues
# energies 23 lengths
# arc family 55 denominators 2838 distinct of 5928 marks
python3 -IB check_counts.py
# recurrence grids 25
# rotation tests 130272 complete blocks 390240 prefixes
```
