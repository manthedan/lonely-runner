# An upper exponent for the surviving numerators

[Main results and proof index](README.md)

Use [the witness window and notation](common.md), including $`C_v\le N^D`$ and $`b'=b/\gamma`$. Now suppose $`E(V)=o(N^3)`$. Fix a constant $`2.70<\lambda<2.702`$ admitted in [the three-hit estimate at arbitrary heights](../central-unbounded/README.md#1-the-interval-estimate), which exists by [the strict threshold](../return-pairs/threshold.md).

For any sublist $`U\subset V`$ on which $`C_v\ge N^{\lambda-o(1)}`$ uniformly and any fixed $`q,R\ge1`$,

```math
\limsup_{N\to\infty}\mathbb E\!\left[J
  \sum_{v\in U,\ w\in V,\ v\ne w} I_v I_w\right]
  \ll_{R,d} q^{-3}. \tag{1}
```

The original labels may be arbitrarily large. In particular the numerator bound here refers to $`v/\gamma`$.

## 1. Pair heights with a structural row

By [the prime-power count (2)](common.md#1-projecting-the-witness), uniformly over $`v\in V`$,

```math
\frac1N\sum_{j\in\mathcal J} \log\gcd(C_v,b'j)
  \ll_{R,d}\sum_{p^k\mid C_v,\ k\ge1}
(\log p)(p^{-k}+\|B\|)=o(\log N).
```

Indeed powers through any fixed $`T`$ cost $`O_T(1)`$ and the rest cost at most $`(1/T+\|B\|)D\log N`$. Consequently outside $`o(N^2)`$ pairs $`(v,j)\in U\times\mathcal J`$ one has $`\gcd(C_v,b'j)\le N^{o(1)}`$, using a threshold tending to zero sufficiently slowly in the exponent. The reduced height of the two positive speeds $`v,|bj|`$ is at least

```math
\frac{v}{\gcd(v,bj)}
  =\frac{C_v}{\gcd(C_v,b'j)}\ge N^{\lambda-o(1)}.
```

The equality uses $`\gcd(C_v,\gamma/\gcd(v,\gamma))=1`$.

## 2. One witnessing row for every pair

Use the structural list of distinct $`|bj|`$ as in [the projection proof](common.md). At every time with $`J=1`$ choose one witnessing label from this list by a fixed order. Use this same choice in every triple. First impose $`\sum_{v\in V}I_v\le K`$ for a fixed positive integer $`K`$.

Triples where the witnessing center equals the center of either sparse hit cost $`o(1)`$ in total at fixed $`K,q,R`$. Indeed the structural list lies in a bounded union of progressions of total volume $`O_{R,d}(N)`$ by [the scaled lattice window bound](../progressions/coincidence.md#4-the-two-possibilities-on-later-ranges). The [coincidence lemma](../progressions/coincidence.md) bounds the expected number of sparse winners with such a coincidence by $`o(1)`$, and the other sparse label has at most $`K`$ choices. Among triples with distinct centers, the exceptional pairs from §1 have total cost $`o(1)`$ by the distinct-center bound $`4R/(qN)^2`$ per structural and sparse pair and the same cutoff $`K`$.

Now give each surviving triple its indicator score on the three lists $`U,V,\{|bj|:j\in\mathcal J\}`$. All three roles obey the election requirement. Indeed the two sparse roles retain their original winners, and only one structural label participates at each time. The completion cap is at most $`K`$ for every fixed pair. The triple reduced height dominates the two-label height in §1. Thus [the three-hit estimate](../central-unbounded/README.md#1-the-interval-estimate) bounds the sum by

```math
\frac{2|U|}{qN}\frac{2|V|}{qN}
  \frac{2R|\mathcal J|}{qN}+o(1).
```

The upper limit of this bound is independent of $`K`$. Remove the cutoff by [uniform integrability](../cluster-pairs/README.md#1-the-theorems) at fixed $`q`$ to prove (1).
