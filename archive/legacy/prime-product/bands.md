# Sums of one smooth band

[Main results and proof index](README.md)

[Prime Factors](../prime-multipliers/README.md#2-absolute-harmonic-tests) estimates a sum of absolute Fourier values over a restricted set of multipliers. We replace each value in the sum by a smooth band at another scale.

## 1. The scales

Take the assumptions on $`V_i,Y_i,\alpha,\mu`$ from [the statement preceding Lemma 3](../prime-multipliers/projection.md), strengthened as follows.

* At least two of the exponents $`[Y_i]`$ equal $`\mu`$, and all are at most $`\mu`$. Every cross gcd of labels in different positions is subpower. Impose [the pruning bound (4)](../prime-multipliers/projection.md) in all three positions.
* The first position has a fixed power saving in additive energy, as in that statement. Choose a scale $`L`$ with

```math
0<[L]\le\alpha
```

at which the following cubic saving is available. Use

```math
F(u)=\frac1N\sum_{v\in V_1} e(vu),\qquad
G_L(t)=\sum_{b\in\mathbb Z}\psi(b/L)F(bt)
```

with the [smooth band and optional center removal](../relative-heights/inputs.md#1-one-list) from the one-list setup. Use $`0<\theta<[L]/20`$ and $`4\theta+2\alpha<1`$. Require for some fixed $`\sigma>0`$

```math
\int |R_L|^3\ll N^{-\sigma}L/N \tag{1}
```

for the residual $`R_L`$ after the removal, also for the same test on the lists $`rV_1`$ of upper scale $`r Y_1`$ for any positive integers $`r\lesssim1`$. The saving may depend on the sequence.

The cubic saving for $`V_1`$ is uniform over any prescribed subpower range of $`r`$ by choosing a worst case. Sufficient conditions on $`[L]`$ are given in [the theorem](README.md).

Use an outer scale $`D\ge1`$ with $`P=L D`$ and $`[P]\le\alpha`$. For any set $`\mathcal D`$ of distinct positive integers $`d\asymp_* D`$ with $`P^+(d)\lesssim1`$, write

```math
H_P(t)=\sum_{d\in\mathcal D}|G_L(dt)|.
```

Here $`P^+`$ denotes the largest prime factor and we use $`P^+(1)=1`$. Let $`S`$ be measurable with $`|S|\lesssim P/N`$. We prove

```math
\int_S H_P^2\lesssim P/N. \tag{2}
```

If $`S`$ also satisfies [the continuous assignment bound](../prime-multipliers/assignment.md) at

```math
X=Y_1 P,\qquad K=X P/N,
```

with a fixed power saving, then for some fixed $`\eta>0`$

```math
\int_S H_P\ll N^{-\eta}P/N. \tag{3}
```

## 2. A different normalization

Put

```math
N'=N/L,\quad Y'=Y_1 L,\quad h'=Y'/N',\quad
X=Y'D,\qquad K=h'D^2.
```

By Parseval and the divisor bound on nonzero products $`bv`$ we have $`\int |G_L|^2\lesssim1/N'`$. Its frequencies have size $`O(Y')`$. Thus on cells of an equal partition at width comparable to $`1/Y'`$, the number of cells on which $`\sup |G_L|\ge1/W`$ is $`\lesssim h' W^2`$ by [the Sobolev calculation](../prime-multipliers/tests.md#1-counting-the-large-values). Here we allow $`W<1`$.

Consider a subset of $`S`$ of measure $`\Theta D/N'`$ with $`H_P\ge A`$, $`A\gtrsim1`$. For a positive measure set, retain a fraction $`\gtrsim1`$ and find $`\asymp_*\ell`$ labels at a common dyadic level $`|G_L(dt)|\asymp 1/W`$ per row with $`\ell/W\gtrsim A`$. This uses only logarithmically many levels because $`|G_L|\lesssim L`$ and terms below $`N^{-3}`$ are negligible. Use as rows the centers of cells of width comparable to $`1/X`$ meeting this restriction and let $`J`$ be their number.

The same [centered projection estimate](../dense-completion/completion.md#1-a-centered-estimate) as in the cited calculation gives

```math
\Theta K\lesssim J,\qquad
J\ell\lesssim J h' W^2 D/Y' +D\sqrt{J h' W^2}.
```

The first term is absorbed since $`W\lesssim\ell\lesssim D`$ and $`D^2/N'=D P/N`$ saves a power. Thus

```math
J\lesssim K W^2/\ell^2,\qquad \Theta A^2\lesssim1.
```

Summation over dyadic levels $`A\ge1`$ gives (2), using $`H_P\lesssim P`$.

To prove (3), assume it fails. By (2) there must be a set of measure $`\gtrsim D/N'`$ within $`S`$ with $`H_P\asymp_*1`$, by first discarding levels above $`N^\epsilon`$ and below $`N^{-\epsilon}`$ and then decreasing $`\epsilon>0`$ slowly. The preceding count gives

```math
J\asymp_* K,\qquad \ell\asymp_* W.
```

If $`[\ell]>0`$, the [multiplier graph theorem](../prime-multipliers/README.md#1-a-multiplier-graph) applies with base $`N'`$ and multiplier scale $`D`$.

Indeed $`N'`$ grows by a fixed power, $`h'`$ has strictly positive limiting exponent in that base, and $`D^2/N'`$ saves a power. Choose the integer height parameter sufficiently large and fixed. As in [the graph extraction](../prime-multipliers/tests.md#2-a-graph-at-the-original-scale), retain cells each containing measure $`\gtrsim1/X`$ of the restriction for the assignment bound, allowing subpower many neighbors of target cells. This is impossible since all $`d`$ have subpower prime factors.

## 3. A single large value

It remains that $`[\ell]=0`$, allowing $`[D]=0`$. On a set of measure $`\gtrsim D/N'`$ we have $`|G_L(dt)|\gtrsim1`$ for at least one $`d`$ per point. By (1) and summation over the $`\lesssim D`$ choices of $`d`$, we may assume that the subtracted center satisfies $`|Z_L(dt)|\gtrsim1`$.

Write $`h_1=Y_1/N`$ and $`\mu_{1,q}=N^{-1}\#\{v\in V_1:q\mid v\}`$. By [the estimates on a center](../power-heights/centers.md#2-expanding-the-integral), its reduced denominator $`q`$ and numerator $`a`$ satisfy

```math
L\mu_{1,q}\gtrsim1,\qquad
\|dt-a/q\|\lesssim 1/(Y_1 L).
```

For the second inequality use rapid decay with arbitrarily high fixed orders. The first gives $`q\lesssim h_1 L`$ and at most $`\lesssim L`$ such denominators by the divisor bound on the labels. Hence $`t`$ is within $`\lesssim1/X`$ of a fraction of denominator $`dq`$, with total assignment cost

```math
\lesssim D L\cdot D h_1 L=K.
```

This contradicts the assignment bound, proving (3).
