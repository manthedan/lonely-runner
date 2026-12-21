# Reordering the slopes in a weighted determinant

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The order of the row labels can be changed in the [simultaneous lifting argument](../simultaneous-roots/README.md). The key point is that vanishing to a given order on the lifted functions is detectable by polynomial tests of bounded rank. After passing to a homogeneous block, these tests cannot distinguish the two orders on a long interval. This gives one monotone sequence of signs for all placements and allows us to vary the widths of the determinant.

## 1. Weighted triples

Use the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples) on ordered triples of distinct labels from a set of at most $`N`$ polynomially bounded positive integers. Write $`w`$ for the weight, $`h`$ for the primitive relation height and $`D`$ for the largest speed divided by the triple gcd.

**Theorem.** For $`b=2.702`$ there are $`\zeta,\delta>0`$ such that eventually

```math
\sum_{D>N^{b-\zeta}} w\le N^{2-\delta}.
```

More precisely, on a family of weight at least $`N^{2-o(1)}`$ with uniform limits $`\alpha=\lim\log_N h`$ and $`\mu=\lim\log_N D`$,

```math
\mu\ge2.70\quad\Longrightarrow\quad
\mu<2.702,\qquad 5\mu+1.510477(1-\alpha)\le13.510477.
```

The [consequences for pairs and moments](../four-branches/README.md#2-applications) hold with this $`b`$, using the strict power saving and $`b>2.70`$. The Lonely Runner problem remains open.

## 2. Proof

1. [Reordering a lifted system](order.md) gives the common monotone word using formal changes of variables and the ranks of matrices of polynomial evaluations.
2. [Unequal widths](widths.md) uses the word to prove three local determinant bounds. [Exact sections](volume.md) evaluates their clipping costs by rational polytope volumes.
3. [Prime powers on a sparse graph](tails.md) sharpens the common-divisor lemma for two dot products by selecting a rectangle of hits separately at each power.
4. [The sparse comparison](sparse.md) gives the displayed inequality on the exponents. It then forces a rational matrix representation ruled out by the common-divisor lemma and the two-matrix determinant.

The uniform assertion follows by the [normalization and diagonal argument](../dense-endpoint/triples.md#6-a-uniform-strict-improvement). Failure of the power saving for every margin would produce such a family with $`\mu\ge2.702`$.

## 3. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_bounds.py
python3 -IB check_volume.py
```

The [bounds check](check_bounds.py) verifies the margins for the schedules and the sparse argument. The [volume check](check_volume.py) computes eleven rational section integrals with exact arithmetic.
