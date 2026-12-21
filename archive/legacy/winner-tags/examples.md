# Two examples

[Theorem 1](README.md#1-result)

## 1. A restriction on systems of grids

In [Shared Grids, Example 2](../shared-grids/examples.md#2-a-law-with-compact-tests-requiring-separate-grids) the labels in each role specify line indices in $`\mathbb Z/q_j\mathbb Z`$ at levels $`1\le j\le J_N`$, where $`J_N\to\infty`$ and $`q_j=j+1`$. They are products of primes distinguishing the lines, together with one additional prime. The three roles satisfy, at every level, the concurrency condition

```math
a_j+b_j=c_j\bmod q_j.
```

Each index tuple has the same number of labels in a given role. At the levels with even $`q_j`$ use the parity of the index as one coordinate of a binary tag. Each tag occurs at most $`N/2^{\lceil J_N/2\rceil}=o(N)`$ times per role. Concurrency requires (2).

Thus the probability that **any** triple of actual hits from those lists at three distinct centers satisfies all of the concurrency conditions tends to zero. In particular the law in that example cannot satisfy the winner domination of [Shared Grids (3)](../shared-grids/README.md#1-the-hypotheses). Concentration on separate grids under different constructions remains possible in principle.

## 2. Groups of growing exponent

For every sequence of finite abelian groups of exponent tending to infinity and every fixed $`R>0`$ we give tags satisfying (1) for which an elected triangle has probability bounded below. Use an element $`g_N`$ of order $`m_N\to\infty`$. Such elements exist since commuting elements of relatively prime orders have product order equal to the product, and each maximal prime power in the exponent is realized by some element after taking a multiple. Set

```math
B=N^4,\qquad L=\lfloor N/4\rfloor,\qquad
V_N=(B+[1,L])\cup(2B+[1,2L]),\qquad a(v)=v g_N
```

for integer $`N`$ and integral intervals. Any tag occurs at most $`2+3L/m_N`$ times.

All distinct pairs have gcd $`O(N)`$ except for the $`O(N)`$ pairs $`v,2v`$. Thus the list satisfies the large-pair condition of [Scale Mass](../scale-mass/README.md). At a label in the first block the proportion of losing numerators is $`O(N^2/B)`$, since for each smaller speed $`w`$ the fraction of numerators giving a common center is $`(v,w)/v`$. The same bound holds for labels $`2B+k`$ with odd $`k`$.

In the first block take winners at radius $`R/(2N)`$, in the original election. Write $`X_1,X_2`$ for the counts on odd and even indices there. By [the distinct-center pair law](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) with winner masks we have

```math
\mathbb E X_1 X_2\to(R/8)^2.
```

Indeed the two sublists each have $`(1/8+o(1))N`$ labels. Squares of the total winner count are uniformly integrable by [the distinct-center estimate](../ratio-root/unequal.md#1-statement). Hence both parities occur together with probability bounded below.

Take such hits $`(x,n_x),(y,n_y)`$. The speed $`x+y`$ belongs to the second block at an odd index and hits with numerator $`n_x+n_y`$ at radius $`R/N`$. Its center lies strictly between the two distinct centers. The probability of any losing hit on those odd indices is $`O_R(N^2/B)`$ by the numerator bound. Thus a positive probability remains of three winners satisfying (2).

This works in particular for cyclic groups of order $`2^{j_N}`$ with $`j_N\to\infty`$. Bounded prime divisors of the exponent alone would therefore be insufficient.
