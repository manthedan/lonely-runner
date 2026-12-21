# A smaller loss in the additive energy alternative

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Write

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V)
```

for a uniform time on the circle. Let $`E(V)`$ count ordered solutions to $`x+y=z+w`$ in $`V^4`$. Use the exponent

```math
\beta=2.71397957871768\ldots
```

of [Compatible branches, Theorem 1](../branches/README.md#1-a-bound-for-weighted-triples).

## 1. A quantitative energy alternative

Fix

```math
\frac{2\beta-3}{3\beta-5}=0.77275827485\ldots<\kappa<1.
```

For instance $`\kappa=0.773`$ works. There are $`\delta>0`$ and $`N_0`$ such that for $`N\ge N_0`$ and any set $`V`$ of at most $`N`$ distinct positive integers with $`p_N(V)<\delta`$, at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs $`x,y\in V`$ have $`\max(x,y)/\gcd(x,y)\le N^{\beta-\delta}`$. For some positive integer $`g`$,

```math
|V\cap g\{1,\ldots,\lfloor N^{\beta-\delta}\rfloor\}|
  \ge N\exp(-O(\log N/\log\log N)).
```

2. The energy satisfies

```math
E(V)>N^3\exp(-(\log N)^\kappa).
```

The first conclusion gives a grid containing $`N^{1-o(1)}`$ speeds. Its constants are ineffective. In the second alternative the [small difference set conclusion](../long-paths/README.md#3-consequence-for-a-positive-fraction-of-the-list) holds with $`K=\exp((\log N)^\kappa)`$ if $`p_N(V)<\delta/2`$ and the first alternative fails. In particular a fixed positive fraction of the list then lies in disjoint subsets of size $`\gg N/K`$ and difference set size $`\ll K^9 N`$.

This sharpens the [long path argument](../long-paths/README.md), which yields an unspecified exponent below one in the energy bound. The case of very high energy remains open.

## 2. What changes in the proof

Only the last step of [the reduction](../long-paths/reduction.md#5-the-subpolynomial-range) changes. On a hypothetical counterexample sequence we get weighted relation heights $`H`$ with

```math
\tfrac18(\log N)^\kappa\le\log H=o(\log N),
```

and every pair height in those relations is at least $`N^{\beta-o(1)}`$. Indeed the same coefficient count by Cauchy–Schwarz applies with $`L_0=\exp((\log N)^\kappa/8)`$, and the pair lower bound is (5) there together with $`D>N^{\beta-o(1)}`$. If no such band exists, the preceding deletions have already given a contradiction. The [weighted path estimate](proof.md) excludes every remaining band. As in [the earlier deduction](../long-paths/README.md#1-main-theorem), first take counterexamples to the pair and energy alternatives at fixed polynomial height, then use the fixed height theorem for arbitrary speeds. The argument for the grid uses only the pair alternative. The small difference set deduction uses only the energy threshold after a bounded fraction of the speeds is discarded.

The main change is that the count of divisors up to $`H`$ of a polynomially bounded integer can be a positive power of $`H`$. A displacement bound still lets us discard normalized coefficients with many small prime factors. We charge the new loss only on the three pair gcds divided by the common gcd. Changing the fixed speed in a path when necessary leaves enough room for this loss.

## 3. Finite checks

The [arithmetic checks](check_divisors.py) use only Python 3.10 or later. Run them with assertions enabled.

```sh
python3 -IB check_divisors.py
```

They check the exponent inequalities, including the change of fixed speed, and elementary divisor counts. The asymptotic arguments are proved in the text.
