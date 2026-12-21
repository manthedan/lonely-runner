# Simultaneous lifting for weighted triples

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Formal power series at the actual rational slopes let us test compatibility of arbitrarily many algebraic roots using equations on small subsets. This removes one label from each stage of the [four-omission argument](../four-omissions/README.md).

## 1. Weighted triples

Use the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples) on ordered triples of distinct elements of a set of at most $`N`$ polynomially bounded positive integers. In particular $`w`$ is the weight, $`h`$ the primitive relation height and $`D`$ the largest speed divided by the triple gcd.

**Theorem.** For some $`\zeta,\delta>0`$, eventually

```math
\sum_{D>N^{2.7027-\zeta}}w\le N^{2-\delta}.
```

More precisely, on a family of weight at least $`N^{2-o(1)}`$ with uniform limits $`\alpha=\lim\log_N h`$ and $`\mu=\lim\log_N D`$, we have

```math
\mu\ge2.70\quad\Longrightarrow\quad
\mu<2.7027,\qquad 1-\alpha<3.303(b_0-\mu),
```

where $`b_0=2.702762943\ldots`$ is the [previous exponent](../four-omissions/README.md#1-weighted-triples).

See [the proof](lift.md). The uniform power saving follows by the [usual diagonal argument](../dense-endpoint/triples.md#6-a-uniform-strict-improvement), since a failure gives such a family on a subsequence with $`\mu\ge2.7027`$. The [pair and moment consequences](../four-branches/README.md#2-applications) carry over with $`b=2.7027`$, using the strict power saving and $`b>2.70`$. The Lonely Runner problem remains open.

## 2. Checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_lift.py
```

The [exact calculation](check_lift.py) verifies the order bounds, all score inequalities and the choices for extending a preliminary success across the unused positions.
