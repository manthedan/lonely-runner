# Keeping the grid tests at several times

[Main results and proof index](README.md)

Use the [external first moment](moment.md#1-setup), including condition (1) there. We permit a fixed number of shifted copies of each observed grid. The shifts are arbitrary real numbers and may vary with $`N`$.

**Proposition.** Let $`B_N(t)`$ be any Boolean combination of a fixed number of hit events

```math
\{\exists j\in S:\ \|j(g_i t+\phi_N)\|\le1/N\},
  \qquad S\subseteq[1,CN]\cap\mathbb N \tag{1}
```

with fixed $`C`$. The sets and phases may be different at each test. For the retained count $`X`$ on $`W`$ with the same general intervals as before,

```math
\mathbb E (X-\mu) B_N=o(1). \tag{2}
```

In particular this holds uniformly for the intersection of an unshifted grid avoidance event with its translate by an arbitrary time displacement. There is no independence requirement between the different phases of one grid.

## 1. Phase classes

It suffices to take products of individual indicators. Include phase zero at each step. Pass to a subsequence on which, for every fixed rational linear combination $`\psi`$ of the finitely many phases (using real representatives in $`[0,1)`$), either

```math
N^2\|l\psi\|\longrightarrow\infty
  \quad\text{for every fixed integer }l\ge1,
```

or $`\psi`$ differs from a fixed rational by $`O(N^{-2})`$ with convergent scaled difference. This follows by a countable diagonal extraction. Call the second type negligible. These combinations form a rational subspace, so phases at each step split into equivalence classes modulo that subspace.

Merge all tests within a class to tests at its representative. Indeed if the difference from the representative is $`a/b+\epsilon_N/N^2`$, the new columns are read in the representative's frame as

```math
(j,n+aj/b),\qquad (x,z)\mapsto(x,z+\epsilon_N x)
```

in original and physical coordinates respectively. The rational column and its integrality tests are part of the ordinary levels. The index marks are still arbitrary marks on the horizontal indices. On compact chart ranges finitely many rational columns suffice and the sheared window boundaries are null in the limit. The replacement of $`\epsilon_N`$ by its limit thus has vanishing cost in mean square. Equivalently one can keep the varying shears, using the fixed limiting tests for convergence. For the class containing zero always use zero as representative.

Write the product exactly as $`D_N(t)H_N(t)`$, using the zero classes in $`D_N`$ and all other classes in $`H_N`$. Use value one for an empty product. By the [separation theorem](../grid-independence/README.md), $`D_N,H_N`$ are asymptotically independent. Moreover $`\mathbb E (X-\mu)D_N=o(1)`$ by [the unshifted result](moment.md). It remains to show

```math
\mathbb E X D_N(t)(H_N(t)-\mathbb E H_N)=o(1). \tag{3}
```

## 2. Prime dilations of the nonzero classes

Omit finitely many primes. For any fixed finite set of the remaining primes the variables

```math
H_N(pt)\qquad (p\text{ in the set})
```

are asymptotically independent and are jointly asymptotically independent of the vector of all $`D_N(pt)`$ in that set. To see this, realize each class with representative $`\phi`$ at $`pt`$ as a test on the grid at $`g_i t+\phi/p`$, using the indices $`pj`$ instead of $`j`$ and the corresponding rational shifts and shears. The horizontal size bounds may depend on the fixed primes. The zero classes at all primes are read on the original grids. A nonzero class remains separated from zero after division by any fixed prime. For two nonzero representatives $`\phi,\psi`$ of one step, $`\phi/p-\psi/q`$ can be negligible for different primes only if their nonzero classes are in a fixed rational ratio. For each pair of representatives there is at most one such ratio $`p/q`$, hence at most one ordered pair of distinct primes. This explains the finite omission. At the same prime distinct classes remain distinct. The asserted independence follows from separation, including the case of repeated steps with different phases. Each $`H_N(pt)`$ has the same mean as $`H_N(t)`$.

Use the [prime identity](../progressions/external.md#1-reducing-to-a-conditional-prime-step) with the test in (3). Deleting finitely many primes leaves a divergent reciprocal sum and the same proof of the identity. On each fixed dyadic block $`[Q,2Q)`$ form the partial sums of

```math
D_N(pt)(H_N(pt)-\mathbb E H_N).
```

In any joint limiting law these are sums of conditionally independent, mean-zero variables bounded by one, given the vector of the $`D`$ terms. Thus the maximum absolute partial sum has fourth norm $`O(\sqrt Q)`$ in upper limit by the fourth moment expansion and the martingale maximal inequality. In the prime identity the hit count at prime $`p`$ uses $`I_v/p`$. Each retained hit in the enclosing centered count $`A_{Q/K}`$ contributes on an interval of primes. As in [the block estimate](moment.md#4-arbitrary-marks), the upper limit of the absolute block contribution before division by the reciprocal sum is

```math
O_K(Q^{-3/4}\sqrt Q)=O_K(Q^{-1/4})
```

by the $`L^{4/3}`$ bound for that count. This is summable over dyadic $`Q`$, proving (3). Since every starting sequence admits the required extraction, this proves (2), including uniformity by the sequence criterion.
