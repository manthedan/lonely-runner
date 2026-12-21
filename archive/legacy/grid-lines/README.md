# Separated grids in the Lonely Runner problem

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A union of grids can have arbitrarily different step sizes. Within each grid we allow an arbitrary subset of the available speeds. We show that if such a union leaves vanishing space for the stationary runner, then one grid already does so, provided the grids are separated, their lengths are at most $`17N/6`$ and their populations have a tight tail. For lengths through $`2.001N`$ this implies ordinary Lonely Runner clearance.

## 1. Statement

Let $`N`$ count the runners including the stationary observer. For a set $`V`$ of at most $`N`$ distinct positive integer speeds, write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\ \text{for every }v\in V\big),
  \qquad P_h(N)=h\{1,\ldots,N-1\}.
```

Time is uniform and $`\|\cdot\|`$ denotes distance to the nearest integer. A sequence with $`p_N(V_N)\to0`$ is called an almost cover.

Suppose that apart from $`o(N)`$ arbitrary speeds, $`V_N`$ is partitioned into a finite or countable family

```math
W_{i,N}=g_{i,N} S_{i,N},\qquad
g_{i,N}\in\mathbb N,\qquad S_{i,N}\subseteq[1,CN]\cap\mathbb N.
```

Here $`\mathbb N`$ starts at one. All parameters except $`C`$ and the index set may vary with $`N`$. We require separation for each fixed pair and tightness of the populations,

```math
\frac{\max(g_{i,N},g_{j,N})}{\gcd(g_{i,N},g_{j,N})}\longrightarrow\infty
  \quad (i\ne j),\qquad
  \lim_{K\to\infty}\limsup_{N\to\infty}
  \frac1N\sum_{i>K}|S_{i,N}|=0. \tag{1}
```

An assignment to one group suffices when several grids contain a speed. For a fixed finite family the tail condition is automatic.

**Theorem.** Suppose $`C\le17/6`$ and $`V_N`$ almost covers. Choose a largest group with index $`i_N`$. Then

```math
\liminf_N |S_{i_N,N}|/N>1/2,\qquad
p_N(W_{i_N,N})\longrightarrow0. \tag{2}
```

In particular the largest group is eventually unique.

* If $`C\le7/3`$, then $`\liminf_N |S_{i_N,N}|/N>14/15`$.
* If $`C\le2.001`$, then for $`g=g_{i_N,N}`$,

```math
\min_{h\in\{g,2g\}} |V_N\triangle P_h(N)|=o(N). \tag{3}
```

**Ordinary clearance.** With $`C\le2.001`$ and $`|V_N|=N-1`$, for all sufficiently large $`N`$ one has

```math
\max_t\min_{v\in V_N}\|vt\|\ge1/N. \tag{4}
```

This conclusion does not require the almost-cover assumption. For a fixed number $`k`$ of grids there exist $`\epsilon>0`$, $`H`$ and $`N_0`$ depending only on $`k`$ such that (4) holds for $`N\ge N_0`$ with at most $`\epsilon N`$ outliers and every reduced step ratio of height at least $`H`$. The height is the quotient on the left of (1).

## 2. Proof and guide to the arguments

Pass to a subsequence with $`|S_{i,N}|/N\to\rho_i`$ simultaneously at every fixed index. Then $`\sum_i\rho_i\le1`$, and tightness also gives convergence of all tail masses. Discarding the outliers costs $`o(1)`$ in uncovered measure by the union bound.

At phase $`g_i t`$ a hit in the full grid is a lattice column

```math
(j/N,N(g_i jt+n))\in (0,C]\times[-1,1],
  \qquad j,n\in\mathbb Z.
```

The selection of $`j`$ is a mark. Ordinary observations record the lattices and the original coordinate residues at all fixed moduli. To obtain all vertical residues we can take $`t`$ uniform modulo $`N!`$ without changing the probabilities of the hit events.

1. [Small perturbations of rational shifts](jitter.md) allow the test in one grid to carry arbitrary horizontal marks while observing the other ordinary grids. The argument uses [joint convergence of the ordinary observations](../progressions/bases.md#2-joint-haar-law).
2. [One or two lines](pairs.md) gives conditional means and pairwise independence for marks on distinct lines, including two in one lattice. Multiples on a single line may be fully correlated.
3. [Three lines](independence.md) proves conditional mutual independence for any three distinct lines occupying at least two grids. A prime comparison keeps one congruence on the two anchor positions and another on the third line. This extends the [three-mark argument](../three-marks/README.md) to these grids.
4. [A single line per grid](packing.md) proves the reduction through $`16/7`$. On a suitable positive-measure patch, a grid's conditional hit probability costs at most $`3\rho_i/2`$ up to arbitrary error. The proof uses disjoint images under multiplication in the real and congruence coordinates together. [A second line](extended.md) extends this to $`8/3`$ with a probability argument that uses three-line independence only for three different grids.
5. [Three possible lines](wider.md) proves that some $`\rho_i>1/2`$ through $`17/6`$. It bounds the sum of the individual line probabilities by $`20\rho_i/13`$ up to arbitrary error on suitable patches. Third-order inclusion-exclusion then leaves a strictly positive margin if every $`\rho_i\le1/2`$, even after allowing arbitrary dependence of a triple in a single grid.

For the resulting index $`i`$, [isolation of a majority grid](packing.md#3-isolating-a-majority-grid) proves $`p_N(W_{i,N})\to0`$ on this subsequence. The population bound identifies $`i=i_N`$ eventually. These arguments apply on a further subsequence of any given subsequence. In particular taking a subsequence approaching the lower limit of the largest population fraction proves the strict bound in (2).

Division by $`g_{i_N,N}`$ preserves the uncovered measure by uniformity of time. Apply [the count below twice the runner count](../bounded-height/below-two/README.md#1-result-for-lonely-runner) to $`S_{i_N,N}`$ for the assertion at $`7/3`$. For $`C\le2.001`$ apply [stability at height $`2.001N`$](../bounded-height/height-mill/README.md#1-statement). Then $`S_{i_N,N}`$ differs from $`P_1(N)`$ or $`P_2(N)`$ by $`o(N)`$ elements. Consequently at most $`o(N)`$ elements of $`V_N`$ lie outside this group, proving (3).

On any subsequence of cases with maximum clearance at most $`1/N`$, one has $`p_N(V_N)=0`$. By (3) we may use [the replacement theorem](../bounded-height/replacement.md#statement) for the corresponding $`h`$. This proves (4) and gives the following description in cases of equality. Every missing $`hq`$ in $`P_h(N)`$ can be matched to a distinct insertion

```math
h k_q q,\qquad k_q\ge2,\qquad 2k_q(N-q)<N.
```

All insertions are accounted for, and $`1/(hN)`$ is a lonely time. An exact additional criterion for equality in terms of the missing indices is given in the same reference. Finally, failure of the uniform finite-family assertion would produce a sequence of counterexamples with $`N,H\to\infty`$ and outlier fraction tending to zero, contradicting (4).

## 3. Why the tail condition matters

For an example take the almost cover $`P_1(N)`$, which has no time of strict clearance by the pigeonhole principle applied to $`0,t,\ldots,(N-1)t`$. Given an integer $`K`$, choose finitely many primes larger than $`K`$ with product of $`(1-1/p)`$ less than $`1/K`$. Assign each speed to the first of these primes dividing it, using that prime as the grid step. Use step one for the remaining speeds. Each prime group has size at most $`N/K`$. The last group has size at most $`N/K+o_K(N)`$ by counting residue classes modulo the product of the primes, with $`K`$ held fixed as $`N`$ grows. All step ratios have height greater than $`K`$.

Taking $`K\to\infty`$ sufficiently slowly gives separated groups of maximum size $`o(N)`$ even with $`C=1`$. One can append empty groups with new prime steps if needed. No one group almost covers, by the union bound. Thus small groups whose total mass escapes every fixed prefix cannot be ignored in (2).

## 4. Exact checks

The proof is written mathematics. The finite checks test the [prime calculation](check_independence.py), [one-line geometry](check_packing.py), [two-line construction](check_extended.py) and [three-line construction](check_wider.py), including the numerical probability inequalities. Run from this directory with Python 3.

```sh
for file in check*.py; do python3 -IB "$file" || exit 1; done
```
