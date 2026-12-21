# Four conjugate roots and a twelve-label height bound

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We lower the [weighted triple exponent](../three-omissions/README.md) to

```math
\boxed{ b=\frac{5+f_6+f_7+f_8}{5}=2.703552717704963\ldots}
```

where

```math
f_6=\frac{1843278661}{619634649},\quad
f_7=\frac{2481544970831731}{879752233213599},\quad
f_8=\frac{47316817313997889}{17381517847713381}.
```

The earlier proof spent a fifth prime when the coefficients were largest. We use a two-omission estimate on nine positions first. To make the later tests fit, we extend compatible roots four at a time. A common sign for the next position then follows from pairwise intersection of subsets of a two-element set.

## 1. Weighted triples

Use [the weighted hypotheses](../three-omissions/README.md#1-weighted-triples) on ordered triples of distinct elements of a set of at most $`N`$ positive integers bounded by a fixed power of $`N`$. In particular $`h`$ is the height of the chosen primitive relation, $`w`$ its weight, and $`D`$ the largest speed divided by the triple gcd.

**Theorem.** On any subfamily of total weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N h\to\alpha`$ and $`\log_N D\to\mu`$, if $`\mu\ge b-2^{-14}`$ then

```math
\mu\le b,\qquad
1-\alpha\le\frac{5(b-\mu)}{f_6+f_7+f_8-8}\le 9.657(b-\mu).
```

In fact there is an absolute $`\zeta>0`$ such that, for some $`\eta>0`$, eventually

```math
\sum_{D>N^{b-\zeta}} w\le N^{2-\eta}.
```

[The recovery argument](recovery.md) proves the exponent comparison using [the local estimate](local.md). At $`\mu=b`$ it requires $`\alpha=1`$, excluded by [the dense exponent 2.7](../dense-shift/README.md#1-weighted-triples). Thus the strict power saving follows by [normalization and diagonal choice](../dense-endpoint/triples.md#6-a-uniform-strict-improvement). Indeed if every strict margin failed we could normalize and take dyadic bands of weight at least $`N^{2-o(1)}`$ with limiting height exponent at least $`b`$. The comparison and dense estimate just excluded this.

## 2. Applications

The [qualitative applications to pairs and moments](../three-omissions/applications.md#1-at-the-endpoint) hold with $`b`$ in place of the preceding exponent. The central weight deletion for coefficients $`h\ge N^\lambda`$ with any fixed $`\lambda>0`$ follows already from the strict power saving after the same displacement cuts, or from the qualitative divisor argument there. For the other comparisons $`b>2.70`$ suffices. In the mixed third moment application take a pair exponent $`\mu>b`$ as before. For the common modular box step one can use the [balanced lift](../dense-shift/README.md#2-rational-lifts) at exponent $`2.7`$, since the two support exponents in [the common-box argument](../level-pairs/collapse.md#2-two-lists-in-a-common-modular-box) are each at least $`\sigma`$ and hence $`r=\sigma`$ for numerator and denominator bounds of exponent $`\sigma`$. The required modulus inequality is strict, also when $`\sigma=0`$.

The result applies to general coefficient exponents. It does not settle the Lonely Runner problem.

## 3. Exact checks

Use Python 3.10 or later, with assertions enabled.

```sh
python3 -IB check_score.py
python3 -IB check_words.py
```

The [score check](check_score.py) verifies the numerical margins and 1,438 support patterns. The [word check](check_words.py) uses the earlier packed integer recurrence with the specified repeatable gaps. These check finite calculations only.
