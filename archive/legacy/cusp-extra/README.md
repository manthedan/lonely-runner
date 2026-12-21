# A dual lattice criterion for sparse pairs

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A sparse list of speeds has a constant conditional first moment given ordinary lattice observations. We characterize failures of the corresponding pair formula by the variance on a shrinking event in a **single dual lattice**. In any failure the event has probability of order $`1/T`$ and carries a fixed fraction of the variance of the sparse count at radius $`T/N`$. The same phenomenon must occur for a sublist on one speed range.

## 1. Statement

Use [the hypotheses of the sparse tail criterion](../cusp-pairs/README.md#1-statement) without its tail assumption (T). In particular, $`W_N`$ has at most $`N`$ distinct positive speeds and meets every generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ members, uniformly at fixed bounds. Elect the least speed at each rational center, allowing the election to be made in a containing list. With uniform time $`t`$ modulo $`N!`$, count each winning numerator $`n`$ at speed $`v\in W_N`$ when $`N(vt-n)`$ belongs to its prescribed interval.

The ordinary observation $`Z_N`$ may include a finite or countable family of pairwise noncomparable presentations with offsets and principal levels as in that criterion. At one factor the underlying linear lattice is

```math
L_N(t)=\{(B j,N((aB j)t+n)): j\in\mathbb Z^d,\ n\in\mathbb Z\},
  \qquad d\ge2,\quad\det B=1/N.
```

Here $`aB`$ is integral. Use the no-bounded-relation and shrinking-basis hypotheses of that criterion. Write $`Z,L`$ for the limiting observations and this linear lattice respectively.

For interval lists $`I,J`$ contained in a fixed bounded real interval, possibly varying with $`v`$ and $`N`$, let $`Y_{I,J}`$ count ordered winning pairs with different centers, in a joint limit with $`Z_N`$. Let $`m_I,m_J`$ be the limiting means of the individual counts. The desired pair formula is

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{1}
```

Take joint limits along subsequences as necessary, always taking $`N\to\infty`$ first. The means and pair expectations pass to these limits by [uniform integrability](../cluster-pairs/README.md#1-the-theorems).

Write $`A^{(T)}`$ for the limiting winning count with all intervals $`[-T,T]`$, $`T=1,2,\ldots`$, and $`m=\mathbb E A^{(1)}`$, so $`\mathbb E A^{(T)}=\operatorname{Var}(A^{(T)})=mT`$. For a bounded box $`U`$ in $`\mathbb R^d\times(0,\infty)`$ write $`\mathcal B_T(U)`$ for the event that $`(\xi,T\tau)\in U`$ for some primitive $`(\xi,\tau)\in L^*`$. The finite dual lattice uses

```math
(\xi,\tau)=(B^{-\top}j-kt a^\top,k/N),
  \qquad (j,k)\in\mathbb Z^d\times\mathbb Z.
```

**Theorem 1.** Formula (1) holds for every interval choice in every joint limit if and only if for every underlying linear lattice, every joint limit with the broadened counts and every such box,

```math
\lim_{T\to\infty}\frac1T
\mathbb E\big[(A^{(T)}-mT)^2 1_{\mathcal B_T(U)}\big]=0. \tag{2}
```

All these limits exist. In fact with $`c=1/\zeta(d+1)`$, for a single even integrable $`g_L\ge0`$ depending on the joint limit and the chosen factor,

```math
\frac1T\operatorname{Var}(A^{(T)}\mid L)
  =m-\frac c2\int g_L+\frac T2
\sum_{(\xi,\tau)\in L^*_{\mathrm{prim}}} g_L(\xi,T\tau),
  \qquad \frac c2\int g_L\le m.
```

The left side of (2) equals $`c\int_U g_L`$, while $`\Pr(\mathcal B_T(U))=c|U|/T+O_U(T^{-2})`$.

**Theorem 2.** If (1) fails, on a subsequence there is one factor and one speed range

```math
M_N/C\le v\le C M_N,\qquad M_N\ge\|a\|
```

with fixed $`C`$, on which the sublist of $`W_N`$ has positive limiting winning mean. With the original election and the counts restricted to this sublist, (2) fails for this factor in a fixed box. Even the conditional factorial second moment of the restricted count at $`T=1`$, given this single linear lattice at level one, differs from the square of its mean.

Consequently (1) holds whenever every such fixed-ratio range with $`M_N\ge\|a\|`$ carries $`o(1)`$ winning mean for each factor. Another sufficient condition is uniform integrability of $`(A^{(T)}-mT)^2/T`$ as $`T\to\infty`$. We do not establish that condition for all sparse lists.

## 2. Proofs and checks

* [Primitive sums](dual.md) proves a general duality lemma from a lower bound for the discrepancy of primitive sums at large scales. It includes a formula detecting the dual density through events with a small dual vector.
* [Conditional variance](application.md) proves Theorem 1 and an unconditional upper estimate near the origin of the primal lattice.
* [Comparable speeds](scales.md) proves Theorem 2 by matrix positivity and translation of the two errors.
* [Thin boxes](slabs.md) gives further necessary bounds in the primal lattice. A failure requires one factor where

```math
\mathbb E[(A^{(1)})^2 1_{\{\exists\,0\ne(x,z)\in L:\ |x|\le r,\ |z|\le R\}}]
  \gg r^d(1+\log(R/r))
```

for all sufficiently small $`r`$ and $`r\le R\le1`$. For $`R=r`$ the order $`r^d`$ agrees with the unconditional upper estimate.

Run the [finite checks](check_dual.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_dual.py
```

They illustrate the transverse densities, Möbius inversion, dual coordinate formula and speed selection with 463,695 residues, 1,652 finite sieves, 98,000 lattice pairings and 24,570 selections. The limiting results are proved separately.
