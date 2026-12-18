# The interval and the generators

[Main results and proof index](README.md)

We prove [Theorem 1 and its corollary](README.md#1-results). First divide all speeds by $`g_*`$. This preserves the maximum clearance and the relation lattice, and the original representations follow by multiplying back by $`g_*`$. We now have $`\gcd V=1`$ and $`\max V=P`$.

## 1. Starting sample

Fix $`K=10^6`$. There is a $`T_0\subseteq V`$ with $`|T_0|>.51N`$ and an $`S_0\subseteq T_0`$ with

```math
B_0=\max T_0\in S_0,\qquad g_0=\gcd T_0=\gcd S_0,\qquad
B_0/g_0\le N^{O(1)},\qquad |S_0|\ll(\log\log N)^2.
```

There are fixed positive integral bounds for the coefficients on $`S_0`$ of sum $`O(N)`$ and product of widths $`N^{O(1)}`$ representing every multiple of $`g_0`$ in

```math
[-KN B_0,KN B_0].
```

Indeed the set of times giving strict success at radius $`1/N`$ has measure zero. Use [the common grid proof](../rigidity/interval.md#2-the-common-grid) for its first sample, with no preliminary deletions. Its $`T`$ is our $`T_0`$ and its sample contains $`B_0`$. The relations on $`T_0`$ of length at most $`K_0N`$ span the real kernel for a fixed absolute $`K_0`$. Use [the interval lemma](../rigidity/interval.md#1-passing-a-spanning-hypothesis-to-a-sample) with $`L=\max(K_0,K)N`$, which gives the whole interval required here and the linear bound on the sum of the caps. These conclusions are uniform for all sufficiently large $`N`$. A failure along arbitrarily large $`N`$ would give a sequence of almost covers to which the same fixed constants apply.

To include the product bound use [the efficient box theorem](../efficient-samples/README.md#1-an-efficient-box) on $`S_0`$. Every required target has a representation by $`O(N)`$ signed terms there. The number of distinct sums of at most $`N`$ signed terms is at most $`2NB_0/g_0+1`$. Since $`|S_0|\ll(\log\log N)^2`$, the efficient box theorem gives new caps with the required product of widths, still of sum $`O(N)`$. A cap $`H`$ has width $`2H+1`$.

## 2. Blocking the additions

Use [the ordering proposition](order.md) starting at $`T_0`$. Write $`B_i,g_i`$ for the maximum and gcd just after adding the $`i`$th speed. Its multiplier satisfies

```math
q_i=\frac{g_{i-1}}{g_i}\frac{B_i}{B_{i-1}},\qquad
\prod_i q_i=P/(B_0/g_0)\le P.
```

Take consecutive blocks of product at most $`N^{1/4}`$, going as far as possible at each stage. If the first remaining term exceeds that cutoff, use a singleton. Every two consecutive blocks have combined product greater than $`N^{1/4}`$, so there are $`O(Z)`$ blocks.

Write $`B,g`$ and $`B',g'`$ for the initial and final data of a block. Put $`D'=g/g'`$ and let $`Q=D'B'/B`$ be the product over the block. Then

```math
Q\le2\cdot10^4 N,\qquad
\sum_{\mathrm{blocks}}Q\ll N\min(Z,\log N). \tag{1}
```

The individual bound and the number of blocks give $`O(NZ)`$ for the sum. The singleton blocks above the product cutoff cost $`O(N\log N)`$ by the ordering proposition. All remaining blocks cost in total $`O(ZN^{1/4})=o(N)`$ because [the speed cutoff](../speed-cutoff/README.md#1-the-results) gives $`Z=O(N^{2/3}(\log N)^{-1/3})`$.

For each prime $`p\mid D'`$ choose a speed in the block with $`p`$-adic valuation $`\nu_p(g')`$. Such a speed exists since the valuation has decreased. Include $`B'`$ if $`B'>B`$. The gcd of $`g`$ and these chosen labels is $`g'`$. There are at most $`1+\omega(D')`$ chosen speeds, counting a speed only once, where $`\omega`$ denotes the number of distinct prime factors.

## 3. The residue correction

In $`\mathbb Z/g\mathbb Z`$ the chosen labels generate exactly the multiples of $`g'`$, a subgroup of order $`D'`$. Order the chosen labels arbitrarily. Write $`h_i`$ for the ratio of the subgroup sizes after and before adjoining the $`i`$th chosen label. Any residue in this subgroup can be represented on these labels by coefficients in $`[0,h_i-1]`$. Starting at the last one, subtract a suitable multiple to move into the preceding subgroup. Its image in the quotient generates a cyclic group of order $`h_i`$. The same argument works with all the labels negated. These common caps have

```math
\sum_i(h_i-1)\le D'-1,\qquad
\prod_i(2h_i-1)\le (D')^2
```

because $`\prod_i h_i=D'`$ and $`2h_i-1\le h_i^2`$. If there are no chosen labels the subgroup is trivial.

Process the blocks backwards. At a block the target is divisible by $`g'`$ and has absolute value at most $`A'B'`$, initially $`A'=N`$. If $`B'>B`$, first subtract a nearest integer multiple of $`B'`$ with cap $`\lceil A'\rceil`$. This leaves a remainder of absolute value at most $`B'/2`$. Otherwise keep the whole target as the remainder. Subtract a residue correction as above with all signs agreeing with the remainder, using zero if the remainder vanishes. This costs at most $`(D'-1)B'`$ in absolute value. Since the remainder and correction have the same sign, the new target has absolute value at most the larger of their bounds. It is divisible by $`g`$, and its absolute value is at most $`AB`$ where

```math
A=\begin{cases}
  Q,&B'>B,\\
  \max(A',Q),&B'=B.
\end{cases}
```

Indeed $`\max(B'/2,(D'-1)B')\le D'B'`$ in the first case. Every $`A`$ is at most $`2\cdot10^4N`$, so the starting sample covers the final target.

The caps depend only on the blocks and the chosen labels. The residue corrections cost at most $`\sum Q`$ in total caps. The sum of the nearest-multiple caps is at most $`N+\sum Q`$ plus the number of blocks. Each block using such a cap resets the running maximum to $`Q`$, so each $`Q`$ can contribute to at most one of these maxima. This proves the total bound by (1). A label belongs to just one block or the starting sample and its combined cap is $`O(N)`$. The product of the $`D'`$ over all blocks is $`g_0\le P`$. Each nearest-multiple cap costs a factor $`O(N)`$ in the product of widths, using $`2(a+b)+1\le(2a+1)(2b+1)`$ for combined caps. Thus the whole product is at most

```math
N^{O(1)}g_0^2 N^{O(Z)}=(NP)^{O(1)}.
```

Drop any label of zero cap. The final maximum is present since it was either in $`S_0`$ or used with a nearest-multiple cap.

## 4. Number of labels

Every $`D'`$ is at most $`2\cdot10^4N`$ and $`\omega(D')!\le D'`$. Together with $`|S_0|\ll(\log\log N)^2`$ this gives $`|S|\ll Z\log N/\log\log N`$. For the other bound use

```math
|S|\le |S_0|+O(Z)+\sum_p\nu_p(g_0).
```

Indeed each prime used in choosing the labels of a block consumes at least one unit of the corresponding valuation.

The [descent lemma](../speed-cutoff/README.md#2-a-descent-with-a-specified-majority) applies to $`T_0`$ in the normalized list, with $`X=N`$ and $`\gamma=.01`$. Its reduction alternative is impossible. The full list has no strict success. The specified radius for the shorter list is less than $`1/(N-1)`$, so the smaller-size hypothesis and continuity give it a positive measure of strict success. Thus [the small-prime argument](../speed-cutoff/README.md#4-the-small-primes) gives

```math
\nu_p(g_0)\ll\sqrt N\,(\log N)^2
  \qquad\big(p\le(N\log N)^{1/6}\big).
```

Take $`\eta=\min(\delta/2,1/7)`$. The sum of these valuations over $`p\le N^\eta`$ is $`O_\delta(N^{1/2+\delta})`$. At larger primes the sum is at most $`\log(g_0)/(\eta\log N)\ll_\delta Z`$. This proves the second support estimate and completes Theorem 1.

## 5. Generating the relation lattice

For any relation on $`V`$, order its signed terms greedily to keep every partial speed sum of magnitude at most $`\max V`$. If the partial sum is positive choose a negative term, and conversely. At zero either sign is allowed. Such a term always exists when terms remain by the zero total. Represent each partial sum using Theorem 1, with coefficient vector zero at both ends. If these vectors are $`z_i`$ and the $`i`$th term is $`\pm v`$, each

```math
\pm e_v+z_{i-1}-z_i
```

is an integer relation of length at most $`1+2\sum_{s\in S}H_s`$, supported on $`S\cup\{v\}`$. Each coefficient has magnitude at most $`1+2\max_{s\in S}H_s`$. The relations sum to the original relation, proving the corollary.
