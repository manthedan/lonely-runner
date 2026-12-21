# A sparse common-divisor estimate and weighted triples

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We extend the [rank obstruction for dense graphs](../dense-endpoint/README.md) to graphs whose density may decay like a small fixed power. An auxiliary polynomial controls shared divisors coming from two linear forms. At each prime power the two divisibilities define a union of rectangles up to a small error. We use that description to pass from independent labels to the distribution on edges.

## 1. Weighted triples

Use the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples) for triples of distinct labels from at most $`N`$ polynomially bounded positive integers. Write $`w`$ for the weight, $`h`$ for the primitive coefficient height and $`D`$ for the largest speed divided by the triple gcd.

**Theorem.** Put $`b=2.70274`$. For some $`\zeta,\delta>0`$, eventually

```math
\sum_{D>N^{b-\zeta}}w\le N^{2-\delta}.
```

There is also a restriction on the coefficient height. Suppose a family with weight at least $`N^{2-o(1)}`$ has uniform limiting exponents $`\alpha=[h]`$, $`\mu=[D]`$, writing brackets for logarithms to base $`N`$ in the limit. Put $`t=1-\alpha`$. For $`0\le t\le0.000225`$,

```math
\mu\le\max\left\{\frac{5+f_6+f_7+69t}{4},
  \frac{5+2.708+f_6+f_7+41t}{5}\right\},\qquad
f_6=\frac{1843278661}{619634649},\quad
f_7=\frac{2481544970831731}{879752233213599}.
```

At $`t=0`$ the [dense bound](../conditional-lifts/applications.md#1-dense-weighted-triples) is stronger. The [applications to pairs and moments](../four-branches/README.md#2-applications) carry over with the present $`b`$, using the strict power saving and $`b>2.70`$. The Lonely Runner problem remains open.

## 2. Proof

First prove the additional coefficient bound by contradiction. Suppose $`0\le t\le0.000225`$ and the displayed upper bound on $`\mu`$ fails. Then $`2.7007<\mu<2.702763`$, using [four omissions](../four-omissions/README.md) for the upper inequality. We can take $`T`$ slightly above $`t`$ so that (1) of [the comparison](comparison.md) holds. Indeed for $`F=f_6+f_7`$,

```math
82.66-(F+8.26)<69,\qquad
54.52-(F+8.26)<41.
```

We proceed as follows.

1. [Restricted graphs](comparison.md) records the cost of using a smaller selection of rows and columns and a growing list of possible residues.
2. [Equations on six labels](spread.md) uses this comparison to exclude a large-degree polynomial condition on all six-tuples of a sufficiently large graph, in either orientation.
3. [The common-divisor estimate](orthogonal.md) is independent of the speed hypotheses. It uses a polynomial on the coefficient vectors of one side of a rational matrix, with prescribed congruences at many prime powers.
4. [Sparse rational families](rank.md) applies the estimate in both orientations and rules out two compatible rational functions on eight labels at too many incidences.
5. [The bounded nonlinear calculation](nonlinear.md) and [the four-prime recovery](forcing.md) force those same systems, giving a contradiction.

To obtain the uniform bound, let $`b_0=2.702762943\ldots`$ be the previous exponent from four omissions. If $`\mu\ge b`$, that theorem gives

```math
t\le 9.732(b_0-b)<0.000225.
```

But at $`t=9.732(b_0-b)`$ both expressions in the additional coefficient bound are strictly below $`b`$, by [the rational calculation](check_bounds.py). This is impossible since both expressions increase with $`t`$. The strict power saving now follows by the [normalization and diagonal argument](../dense-endpoint/triples.md#6-a-uniform-strict-improvement). Indeed failure would give a sequence with limiting exponents on a family of weight at least $`N^{2-o(1)}`$ and $`\mu\ge b`$.

## 3. Arithmetic checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_bounds.py
python3 -IB check_modules.py
```

The [threshold check](check_bounds.py) verifies the determinant inequalities and both scores using rational arithmetic. The [module tests](check_modules.py) verify small examples of nested orthogonality covers, the span estimate for an independent test draw, and the simultaneous congruence conditions.
