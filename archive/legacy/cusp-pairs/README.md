# A tail criterion for conditional sparse pair counts

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose we condition on the return lattices of several arithmetic progressions. The number of returns from a sparse list has its usual conditional mean. We give a criterion for the same conclusion about its second factorial moment. A failure requires heavy tails for the number of sparse winners even in its limiting distribution. We do not impose a height bound on the speeds or a power lower bound on reduced pair heights.

## 1. Statement

Take at most $`N`$ distinct positive integer speeds $`W_N`$ meeting every generalized arithmetic progression of fixed rank and volume at most $`CN`$ in $`o(N)`$ members, uniformly for fixed rank and $`C`$. Elect winners as in [Sparse pairs](../sparse-pairs/README.md), either in $`W_N`$ itself or in a given containing list. At the rational center $`n/v`$ the least eligible speed wins. Work at uniform time modulo $`N!`$ for the readings at all fixed congruence levels.

For bounded intervals $`I_v\subset[-K,K]`$ varying with $`N`$ and with the speeds, possibly empty, write $`X_I`$ for the number of winning hits with $`v\in W_N`$ and $`N(vt-n)\in I_v`$. Write $`Y_{I,J}`$ for the number of ordered pairs of such hits at different centers for the two interval families. Use $`A_N`$ for the count with $`I_v=[-1,1]`$ at all speeds in $`W_N`$.

Use any [ordinary observations](../sparse-pairs/mixed.md#the-mixed-identity) $`Z_N`$ on a finite or countable family of pairwise noncomparable lattice presentations of horizontal dimensions $`2\le d_i\le d_*`$, with fixed finite offset columns allowed in each. Thus the horizontal basis matrices $`B_i`$ shrink with determinant $`1/N`$, and the extended points are

```math
(B_i j,N((a_i B_i j+h_i^Tk)t+n),k)
```

with integer indices $`j,n,k`$, integral speed row $`(a_iB_i,h_i^T)`$ and no nonzero exact relation for bounded $`(B_i j,k)`$ eventually on every fixed bounded window. The presentations are noncomparable in the sense of [Bases (1)](../progressions/bases.md#1-presentations) on every further subsequence. The observation retains the ordinary lattices with offsets and any fixed principal levels.

Take a joint limit with $`A_N\Rightarrow A`$, limiting observation $`Z`$ and limiting means $`m_I,m_J`$. Use the same letters for the limiting counts, taking subsequences as needed. These limits have the stated means by [uniform integrability](../cluster-pairs/README.md). Assume

```math
\liminf_{T\to\infty}T^{d_*}
\mathbb E[A^2 1_{\{A>T\}}]=0. \tag{T}
```

**Theorem.** In this limit,

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J.
```

In particular $`\operatorname{Var}(A\mid Z)=\mathbb E A`$. This applies whenever $`\mathbb E A^{d_*+2}<\infty`$. The moment condition concerns the limiting law at just the original radius. No convergence of such high moments of the original lists is required.

In the other direction, a failure implies

```math
\mathbb E[A^2 1_{\{A>T\}}]\gg T^{-d_*}
  \qquad\text{for every sufficiently large }T.
```

For example, for horizontal planes the threshold in (T) is the second-moment tail multiplied by $`T^2`$. The theorem does not show (T) for all sparse lists. The [pair theorem under a height hypothesis](../joint-moments/README.md) has no such tail assumption.

## 2. Argument

* [Prime averages](lift.md) lifts pairs into narrower windows. Uniform integrability at a fixed radius gives a tail estimate averaged over the narrowing primes.
* [A structural witness](witness.md) records a primitive column accompanying the pair at the narrow scale. Homogeneity and real time translations imply cancellation after averaging both errors with the same even test of integral zero.
* [Positivity near short lattice vectors](cusp.md) gives a test for a signed sum over primitive points. By using one short lattice direction it detects line integrals in all directions.
* [Eliminating the witness](finish.md) applies this positivity to the conditional second moment of the signed count. The tail hypothesis controls the single primitive direction along the short vector. The remaining integrals force a finite measure invariant under a vertical contraction, hence zero by absolute continuity. Single-factor tests suffice to exclude all the possible bounded witnesses in the product argument.

## 3. A local variant and finite checks

The proof needs the tail hypothesis only in [the bound near the linear origin](finish.md#2-the-linear-case). Consequently the theorem also holds if for each observed linear lattice $`L_i`$ separately,

```math
\liminf_{T\to\infty} T^{d_i}\,
\mathbb E\left[A^2 1_{\{\lambda_1(L_i)\le1/T\}}\right]=0,
```

where $`\lambda_1`$ is shortest nonzero length. The subsequences in this condition may depend on $`i`$. It gives the required origin bound directly, since $`\Pr(\lambda_1(L_i)\le1/T)=O(T^{-d_i-1})`$. In particular, if the conditional second moment given each individual linear lattice at level one is essentially bounded, the conclusion extends to all the levels and offsets in the statement and to arbitrary bounded error windows.

Run the [finite checks](check_cusp.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_cusp.py
```

They cover 36,540 inverse lifts including 1,332 with a common prime, 54 line integrations, 97,552 extended residue vectors and 765 signed cancellation examples. The limiting estimates are proved separately.
