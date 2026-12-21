# Exact divisibility with larger residue classes

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose an almost cover has more than $`44\%`$ of its speeds divisible by $`g`$. If every other speed occupies a residue with about $`\sqrt N`$ labels, we can force the exact multiples of $`g`$ to almost cover by themselves when the additive orders exceed $`N^{1.5+\xi}`$, for any fixed $`\xi>0`$. This assumes no positive fraction of the speeds lies in a short progression of multiples. The theorem gives a separate cutoff at each residue and works simultaneously for many divisors.

## 1. Statement

Take sets $`V=V_N`$ of at most $`N`$ distinct positive integers with no size restriction. Assume for uniform $`t\in\mathbb R/\mathbb Z`$ that

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0,\qquad
  \sup_{q\ge1}|V\cap q[BN]|=o_B(N)
```

for every fixed $`B>0`$. Here $`q[BN]`$ denotes the first $`\lfloor BN\rfloor`$ positive integer multiples of the integer $`q`$. For an integer $`g\ge1`$ write $`W_g=V\setminus g\mathbb Z`$. For $`v\in W_g`$ define its additive order and residue multiplicity by

```math
d_v=g/\gcd(g,v),\qquad
r_v=\#\{w\in W_g:w\equiv v\pmod g\}.
```

Use the [lifting exponent](../modular-lifts/descent.md#1-statement-and-strategy) $`\beta=2.7139795787\ldots`$.

**Theorem.** Fix $`\epsilon,\xi>0`$. There exists a constant $`A_\xi>0`$ with the following property. Take any family $`\mathcal G`$ of such $`g`$ for which

```math
|W_g|\le (55/98-\epsilon)N.
```

Require for every $`g\in\mathcal G`$ and $`v\in W_g`$ that

```math
r_v\le N\exp(-A_\xi\sqrt{\log N\log\log N}),\qquad
d_v>N^\xi\max\{N^2/r_v,(N/r_v)^\beta\}.
```

A common set of $`o(N)`$ labels may be exempted from the two tests. Then for $`Q=\operatorname{lcm}(\mathcal G)`$,

```math
\boxed{p_N(V\cap Q\mathbb Z)\longrightarrow0.}
```

Thus $`|V\cap Q\mathbb Z|\ge(3/4-o(1))N`$ by [the retained mass bound](../scale-mass/README.md).

If $`r_v=N^{\rho+o(1)}`$ with fixed $`\rho<1`$, the critical order exponent in this test is $`\max(2-\rho,\beta(1-\rho))`$. For example $`\rho=1/2`$ gives $`1.5`$ and $`\rho=.9`$ gives $`1.1`$. The [earlier exact divisibility theorem](../high-order/README.md) used $`\max(2,\beta(1-\rho))`$ and a multiplicity bound $`N\exp(-A_\xi\log N/\log\log N)`$. Both improvements concern the hypotheses of the transfer. The Lonely Runner conjecture remains open.

## 2. Proof map

After polynomial normalization the [earlier transfer argument](../high-order/high-transfer.md) needs cancellation among the harmonics $`av-bw=kg`$ for $`k\ne0`$ and $`|a|,|b|\le KN`$. The new work bounds the sum of squares of the counts over $`k`$.

1. [Grid estimate](grid-harmonic.md). A count of rich lines on a Cartesian grid bounds a weighted fourth moment for dilations. We apply the estimate to residue pairs with two independent solutions of the congruence $`av\equiv bw\bmod g`$. Their lattice has few points in the box.
2. [Small support](slow-harmonic.md). When residue classes are large and all solutions lie on a line, a weighted gcd bound reduces the count to the shortest vector. A closed walk estimate and the [reciprocal-order bound](../composite-energy/orders.md) restrict the number of classes. Common coefficients are controlled by short divisors and the others by the grid estimate.
3. [Transfer](upgrade.md). With polynomially many residue classes, collinear solutions admit the earlier proof by modular lifting. Combining the estimates gives the new test and simultaneous divisibility.

## 3. Exact finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_grid.py
```

[The checks](check_grid.py) include 22,947 positive-slope lines, 487,916 solutions with nonzero harmonics at four composite moduli, two weighted gcd inequalities, 179 order groupings and 14,000 factorization inequalities. They also compare traces of four closed-walk counts to exact products of unit multipliers. The asymptotic estimates are proved separately.
