# Repair of almost covers with divisibility restrictions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give two conditions for turning almost coverage into strict coverage by editing $`o(N)`$ labels. Both allow the high labels to fill entire divisibility classes. The cost used in the hypotheses is the total length of the allowed classes in scaled coordinates.

## 1. A criterion on the lists

Let $`V_N`$ be sets of at most $`N`$ distinct positive integers. Assume

```math
\Pr_t(\|vt\|>1/N\text{ for every }v\in V_N)\longrightarrow0,
  \qquad
  \lim_{C\to\infty}\limsup_N |V_N\setminus[1,CN]|/N=0,
```

where $`t`$ is uniform modulo one and the norm denotes distance to the nearest integer. Put $`S_j=[2^j,2^{j+1})`$.

**Theorem 1.** Suppose every subsequence has a further subsequence with finite sets $`\mathcal D_j`$ of positive integers, $`j\ge j_0`$, satisfying

```math
\sup_j |\mathcal D_j|<\infty,\qquad
  \sup_{j,\ d\in\mathcal D_j}\omega(d)<\infty,\qquad
\sum_{j\ge j_0}\sum_{d\in\mathcal D_j}\frac{2^j}d<\infty.
```

Here $`\omega(d)`$ counts distinct prime factors. Assume on this further subsequence, for every fixed $`j\ge j_0`$,

```math
\#\{v\in V_N:v/N\in S_j,\ d\nmid v\text{ for all }d\in\mathcal D_j\}=o_j(N).
```

Then for every $`T_N\to\infty`$ there are sets $`W_N`$ of positive integers with

```math
V_N\cap[1,NT_N]\subseteq W_N\subseteq[1,NT_N],\qquad
|W_N\mathbin{\triangle} V_N|=o(N),\qquad
\max_t\min_{w\in W_N}\|wt\|<1/N
```

for all sufficiently large $`N`$.

For example the modulus in shell $`j\ge2`$ may be $`2^{j+\lceil(3/2)\log_2 j\rceil}`$. If all allowed multiples occur there, their limiting mass divided by $`N`$ is comparable to $`j^{-3/2}`$. The sum of the square roots of those masses diverges, and the corresponding horizontal tail has no finite positive moment. This example compares tail assumptions alone.

The [proof of Theorem 1](multiples.md) follows integer multiples along a primitive ray of a congruence sublattice. It chooses one precision for the random residue change across all shells. A short vector can determine a single candidate direction simultaneously at many precisions. For the most distant shells, one estimate on large repeated prime powers suffices across the entire tail.

## 2. A criterion on conditional probabilities

Use the [horizontal limiting law](../moment-repair/input.md#2-the-marking-input) along subsequences. Write $`J`$ for the horizontal index in the profinite integers and $`z`$ for the one-variable coefficient data. At position $`x>0`$ set

```math
L(x,J,z)=\inf\{m\ge1:H_{[m]}(x,J,z)=0\},
```

where $`H_{[m]}`$ is the probability given these data that none of the first $`m`$ multiples is selected, and $`\inf\varnothing=\infty`$.

**Theorem 2.** The conclusion of Theorem 1 also holds under the following hypothesis. Every subsequence admits a further subsequence with horizontal limits and sets $`\mathcal D_j`$ as above, retaining the uniform bound on their sizes and the summability condition, but permitting arbitrarily many distinct prime factors of each modulus. Replace the assumption about individual labels by

```math
x\in S_j,\quad L(x,J,z)<\infty
  \quad\Longrightarrow\quad
d\mid J\text{ for some }d\in\mathcal D_j
```

almost everywhere for each $`j\ge j_0`$. Divisibility means membership in $`d\widehat{\mathbb Z}`$.

Here one tests the root index on a line that guarantees some selection among finitely many multiples. A selected multiple can have prime factors missing from the root, so the two criteria concern different indices.

The [proof of Theorem 2](divisor.md) pays for additional prime digits whenever too many congruences share a prime. A local lemma then removes the remaining dangerous cases and bounds the effect of this conditioning on each individual column. The summability condition here uses $`2^j/d`$ in place of $`\sqrt{2^j/d}`$ in the [earlier divisibility exception](../remote-repair/README.md#1-statement), with boundedly many moduli per shell.

Both proofs use the [estimate for hits entering after perturbation](../remote-repair/remote.md#4-a-first-forced-hit-entering-the-strip) and the [compact comparison for the first forced hit](../remote-repair/proof.md). No condition is imposed on selections in the low shells.

## 3. A uniform bound for bounded multiples

The independent [bounded multiples lemma](transversal.md) gives the sharp order of magnitude

```math
1+\frac{N}{\log D}
```

for the minimum number of positive integers needed to contain some multiple $`bq`$, $`1\le b\le D`$, of each $`1\le q\le N`$. The constants are absolute and the estimate holds for all integers $`N\ge1,D\ge2`$. The construction groups the first two prime factors remaining after a fixed initial segment of primes is removed. It gives a quantitative version of [the exclusion of horizontal vectors](../remote-repair/remote.md#1-excluding-exactly-horizontal-vectors).

## 4. Finite checks

Run the [illustrative checks](check_divisor.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_divisor.py
```

The checks cover finite examples. The proofs are written arguments and have no formal verification.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
