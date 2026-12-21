# Exact divisibility with few occupied residue classes

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Consider an almost cover in which the nonmultiples of $`g`$ occupy about $`\exp((\log\log N)^3)`$ nonzero residue classes, each with about the same number of labels. Their additive orders can be as small as $`N^{1+\xi}`$ for any fixed $`\xi>0`$ in the transfer below. Provided at least $`.44N`$ speeds are multiples of $`g`$ and no short progression of multiples contains a positive fraction, the multiples alone still almost cover.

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
r_v\le N\exp(-A_\xi(\log\log N)^2),\qquad
d_v>N^\xi\max\{N^2/r_v,(N/r_v)^\beta\}.
```

A common set of $`o(N)`$ labels may be exempted from the two tests. Then for $`Q=\operatorname{lcm}(\mathcal G)`$,

```math
\boxed{p_N(V\cap Q\mathbb Z)\longrightarrow0.}
```

Thus $`|V\cap Q\mathbb Z|\ge(3/4-o(1))N`$ by [the retained mass bound](../scale-mass/README.md).

The result improves the multiplicity threshold of [the grid estimate](../grid-orders/README.md), which required $`N/r_v\ge\exp(A_\xi\sqrt{\log N\log\log N})`$. In the example above take $`r_v=N\exp(-(1+o(1))(\log\log N)^3)`$ uniformly and apply the theorem with the order margin $`\xi/2`$ when $`d_v\ge N^{1+\xi}`$. The new threshold still requires growth of $`N/r_v`$ faster than every fixed power of $`\log N`$. The theorem does not settle the Lonely Runner conjecture.

## 2. Proof map

The [earlier transfer argument](../high-order/high-transfer.md) reduces exact divisibility to estimates of the counts at nonzero $`k`$ in

```math
av-bw=kg,\qquad 0<|a|,|b|\le KN.
```

The difficult case here is when all solutions for each pair lie on one line through zero and even the shortest solutions occur with many different coefficients.

1. [An adaptive factorization](adaptive.md) writes the two coefficients of a shortest solution on a dense graph as products of integers attached to the two vertices, divided by a common divisor that can vary along edges.
2. [Two kernel estimates](powers.md) control pairs having a ratio of small height and fourth moments of divisor counts. The second estimate limits how often a label is counted when the common divisor varies.
3. [Dilations of a determinant](dilations.md) counts nonzero integer multiples of determinants of two weighted planar lists. Small slopes between the multipliers are handled by a grid estimate, large ones by the first kernel.
4. [Harmonic cancellation](harmonic-divisors.md) applies this count after grouping the speeds by the common divisor. A short divisor bound controls point multiplicities, and the fourth moment allows summation across groups.
5. [Transfer](transfer.md) proves the new multiplicity threshold and combines it with the previous estimates when the number of occupied residues grows like a positive power of $`N`$.

## 3. Exact finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_few.py
```

[The script](check_few.py) checks 1,405 prime kernel identities, 21,366 least common multiple tuples, 18,769 edges with the coefficient factorization, and 8,100 groups of determinant comparisons. It also tests sampling on weighted grids, products of slopes, frequent divisors and the exponent balances. The asymptotic statements rest on the proofs.
