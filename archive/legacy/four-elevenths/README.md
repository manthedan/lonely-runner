# Lines from common multipliers and a third moment below four elevenths

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Result

**Theorem 1.** Fix $`0<s<1/4`$. Both results of [Double Angles](../double-angles/README.md#1-results) hold in the range

```math
H^{3-s}\le N\le H^C
```

with fixed $`C>3`$.

In particular take any $`0<\alpha<4/11`$ and fix $`\kappa>0`$. For a set $`V\subseteq[1,N^{1+\alpha}]`$ of at most $`N`$ distinct positive integers with

```math
\#\{(u,v,w,z)\in V^4:u+v=w+z\}\le N^{3-\kappa},
```

take a uniform real $`t`$ in $`[0,1]`$ and count hits $`(v,n)\in V\times\mathbb Z`$ with $`|v t-n|\le1/N`$. The expected number of ordered triples of hits with three distinct values of $`n/v`$ equals

```math
(2|V|/N)^3+o(1).
```

The probability of no hits is bounded below by a positive constant for large $`N`$. This is a partial result under a power saving in additive energy. The general almost-covering and exact Lonely Runner problems remain open.

We prove the stronger statement that [Double Angles Lemma 3](../double-angles/README.md#2-a-graph-lemma) holds in the same enlarged range. Its [transfer to hits](../double-angles/transfer.md) then applies as written. Indeed the lower height comparisons there only need $`N\ge H^{5/2+.1}`$ and a fixed power saving in $`H^5/N^2`$, and the present range supplies both. For the example take $`H=N^\alpha`$, choosing $`s<1/4`$ with $`3-s\le1/\alpha`$, enlarging $`C`$ and decreasing the energy saving exponent if necessary.

## 2. Notation and proof guide

Use $`\lesssim`$ for an upper bound up to $`H^{o(1)}`$ and $`\asymp_*`$ for both directions. Recall the graph problem. Write

```math
1\le h,P\le H,\qquad Y=N h,\quad X=Y P,\quad K=h P^2.
```

Take $`\asymp_*K`$ points $`x`$ on the circle, the rows, with spacing $`\gtrsim1/X`$. Write $`n_e(U)`$ for the count within $`U/X`$ of a reduced fraction of denominator $`e`$. For a fixed $`c>0`$ assume

```math
\sum_{Q\le e<2Q}n_e(U)^2\ll K Q U H^{-c}
  \qquad (Q,U\ge1,\ Q U\le K H^c).
```

Consider $`\lesssim K\ell^2/P^2`$ bins of a partition into equal intervals of width comparable to $`1/Y`$, with $`1\le\ell\lesssim P`$. At each row $`x`$ there are $`\gtrsim\ell`$ distinct positive integer labels $`p\asymp_* P`$ for which $`p x`$ modulo one is in a chosen bin.

**Lemma 2.** For $`0<s<1/4`$ and $`H^{3-s}\le N\le H^C`$, these hypotheses imply $`\ell\lesssim1`$.

The proof uses three reductions.

1. [The scales](scales.md) and [a family of bad pairs](bad.md) use the scale minimization and the preimage argument of Double Angles. A factor argument and the cubic-scale completion theorem reduce the labels to prime multiples with subpower cofactors. We isolate a family of pairs poorly predicted by classes at the bins.
2. [The projected paths](records.md) use the other label as an auxiliary parameter. The projected path between two coarser bins supplies an integer triple, up to bounded-height normalization. Compatibility with many auxiliary labels allows [a prime version](lines.md) of [Line Sieve](../line-sieve/README.md#1-the-result). This places most of these triples on ordinary lines with rational coefficients.

3. [Counting assignments](values.md) gives short lists of possible rational values at coarser bins. We use the assigned line to propagate values, charging missing congruences to prime divisors of denominators. The [return to the original bins](return.md) contradicts the choice of the bad pairs.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

[The checks](check.py) exercise the intermediate counts on 336 cell families with 60,146 factor paths, and the projected identities on 1,440 paths with 7,200 rational assignments. They also test 67,769 pairs of rounded products, 182,032 outcomes of 962 independent selections and 1,272 exponent substitutions. The proofs above give the general arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
