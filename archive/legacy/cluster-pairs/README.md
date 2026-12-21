# Uniform integrability of the number of distinct returns

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a list of integer speeds we count nearby rational centers, counting a center shared by several speeds only once. We prove that the contribution of very large counts to the **second moment** tends to zero uniformly in the list. The argument also identifies the intensity of pairs of clusters in the limiting process of [returns with finite histories](../return-history/README.md).

## 1. The theorems

Let $`V`$ be any set of at most $`N`$ positive integers, with no upper bound on their sizes. Fix $`K>0`$. For uniform $`t`$ modulo one and $`N>2K`$ let

```math
X(t)=\#\{z\in\mathbb Q/\mathbb Z:\
vz\in\mathbb Z,\quad \|t-z\|\le K/(Nv)
\text{ for some } v\in V\}.
```

Equivalently, elect the least speed at each center and count the intervals of the elected speeds.

**Theorem 1.** We have

```math
\lim_{A\to\infty}\limsup_{N\to\infty}
  \sup_{|V|\le N}\int_{X>A}X^2=0. \tag{1}
```

In particular the same bound holds after arbitrary deletions of centers and arbitrary reductions of their intervals. One may count only selected speeds at a center or give nonnegative weights summing to at most one there, provided a counted speed satisfies the displayed tests. The assertion also holds for sums of a bounded number of these counts at different fixed or varying translates. The second moments themselves are uniformly bounded by [the weighted variance estimate](../fixed-height/scales.md).

One cannot count all the speeds at a common center. For example every speed in $`[1,N]`$ hits on $`\|t\|\le1/N^2`$ at $`K=1`$, already contributing two to the raw second moment there.

For the second result assume the reduced pair heights satisfy

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2)\qquad(J>0\text{ fixed}). \tag{2}
```

Consider the [limiting process of returns](../return-history/README.md#3-a-limit-with-all-the-simultaneous-returns) at any speed scale $`B\ge1`$. Each time carries one cluster of roots, each root recording a speed divided by $`B`$ and a finite adelic coordinate encoding all residues. Write $`\eta,\mu`$ for the actual intensities of clusters and roots, respectively.

**Theorem 2.** The intensity measures of ordered pairs at different times are exactly $`\eta^{\otimes2}`$ for clusters and $`\mu^{\otimes2}`$ for roots. This holds with arbitrary additional compact metric labels on the speeds retained throughout the limiting process. There is no bound here on the number of roots in one cluster.

## 2. Proof guide

1. [The process](process.md) recalls the construction and the known upper bounds for both pair intensities. It enriches the labels by the unit parts and valuation ranks at each prime.
2. [Translations](translation.md) shows that the possible deficit in the intensity of root pairs is invariant under a line of translations in the two finite coordinates at each prime. At separated valuations one may need to act differently on each root. A bound on multiplicities at a single time permits passage to the limit.
3. [Dilation](dilation.md) uses rational ratios of primes. On the remaining finite coordinate a denominator prime costs only one factor of its reciprocal. A positive deficit at short distances would therefore force a positive average deficit at arbitrarily long distances, contradicting nonnegative variance. This proves Theorem 2.
4. [Speed scales](scales.md) proves Theorem 1. On one speed scale we use Theorem 2. For products between separated scales an averaging argument suffices. The proof then removes (2).

Neither theorem assumes almost coverage of the time circle.

## 3. Finite checks

Run the [exact finite tests](check_cluster.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_cluster.py
```

They check 14,138 eligible single-prime translations including 70 boundary equalities, 80,064 translations of primitive lines, 44,100 stopping residues with 35,784 lifted images and 22,248 endpoints of grid intervals. The arguments passing to the limits are separate.
