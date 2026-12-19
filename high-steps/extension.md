# A larger range for the single-grid theorem

[Main results](README.md) · [Fourier estimate](planes.md)

## 1. Statement

All conclusions of [the separated-step theorem](../step-separation/README.md#1-the-result) hold with the following replacement of its condition (2). For every three different assigned steps write $`x\ge y\ge z`$ for the steps after division by their common gcd and sorting. Require **at least one** of

```math
\begin{aligned}
  x&\ge N^\delta y,\\
  \max\{\gcd(x,y),\gcd(y,z),\gcd(x,z)\}&\ge N^\delta,\\
  x&\le N^{2/3+\xi},\\
  x&\ge N^{1+\delta}.
\end{aligned}
\tag{1}
```

Specifically, for fixed $`\delta>0`$ there is $`\xi>0`$ such that for an almost cover carried up to $`\xi N`$ exceptions by at most $`N^\xi`$ assigned grids of length at most $`N^{1+\xi}`$, with every pair of steps of reduced height at least $`N^\delta`$ and subject to (1), one has

```math
\min_{g\ge1} p_N(V\cap g[N H_N])\longrightarrow0
  \qquad(H_N\to\infty).
\tag{2}
```

One such grid works simultaneously for all almost-covering sublists. When only $`o(N)`$ labels are exceptions, one can further restrict the intersection in (2) to one assigned group, possibly varying with $`N`$. With the number of grids at most a fixed $`K`$, one can drop the pair separation assumption for (2) and the simultaneous assertion, taking $`\xi`$ dependent on $`K,\delta`$.

## 2. The remaining products

Use [the reduction and normalization](../step-separation/README.md#2-reduction-and-conclusion) there. Work first with $`\xi`$ replaced by a positive sequence tending to zero, and pair separation imposed. The normalized lists have fixed polynomial height. Each factor in (1) changes by at most a subpower, so we can decrease $`\delta`$ by a fixed factor. Use the [same decomposition](../step-separation/groups.md) and [cross-group estimate](../step-separation/products.md) up to the start of its Section 4.

The remaining products have three different indices, since neither test of its Section 2 applies. In particular $`x/y=N^{o(1)}`$ and each of the three pair gcds after normalization is at most $`N^{o(1)}`$, uniformly. Also $`x\ge N^\delta`$ by pair separation, using the decreased $`\delta`$. Split the remaining products into two families according to the last two alternatives of (1).

* For $`x\le N^{2/3+o(1)}`$ apply the [product estimate from commuting affine permutations](../commuting-lifts/README.md#1-product-upper-bound) with $`H=x`$ and the original common factor of the three steps in this normalization. Both large steps are $`H N^{o(1)}`$. The sparse winner masks within a group are nonincreasing in divisibility, also after the fixed dilation of the speeds in a sparse role with the numerator mask unchanged. Indeed for a speed $`v`$ the unchanged test uses $`\gcd(n,v)`$, determined from $`\gcd(n,bv)`$ for the fixed positive integer dilation $`b`$. The raw role has unit marks. As in the cross-group estimate, split a raw box with more than $`N`$ positive labels into boundedly many lists of size at most $`N`$, keeping all cutoffs and then adding the bounds. The distinct-center and pair-cap requirements are exactly the ones imposed in the cross-group estimate. The products are disjoint, their number is subpower and the retained total score is bounded on the fixed cutoff.
* For $`x\ge N^{1+\delta}`$ use [the product criterion](planes.md#1-product-criterion) with $`\rho=0`$. Absorb any fixed dilation into the inner indices, keeping the same steps. The height of this step triple is $`x`$ and pair separation gives the remaining height bounds. The number of products is subpower, so the sum condition on reciprocal relation lengths holds immediately with a decreased $`\delta`$. The marks just described are gcd-dependent, and the cutoff again ensures uniform integrability.

Each bound has its own products of single means on the right. Adding them completes (7) of the cross-group estimate. The [cubic estimates](../step-separation/moments.md) and [covering argument](../step-separation/conclusion.md) now apply without any further use of (1).

For the bounded-count version merge the classes of subpower mutual ratio height on a subsequence as in the cited normalization. Each merged step is within a subpower factor of any of its representatives by divisibility, so (1) persists at a possibly smaller fixed $`\delta`$. Finally use [the positive-exponent argument and canonical choice](../step-separation/README.md#3-positive-exponents-and-canonical-grids). Indeed the new condition passes to sublists, and counterexamples with $`\xi\to0`$ have exactly the two ranges of $`x`$ just treated whenever the first two alternatives are unavailable.
