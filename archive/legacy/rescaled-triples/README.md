# Small relations at three distinct centers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The central contribution of three simultaneous hits is negligible when the relation height grows sufficiently slowly and each pair has bounded completion scores. We allow unequal pair gcds and arbitrarily large speeds.

## 1. Statement

Take at most $`N`$ distinct positive integers in each of three positions. Time is uniform modulo one. A hit at speed $`x`$ means $`|xt-n_x|\le 1/N`$ with $`n_x`$ integral, using any real lift of time. Choose a primitive relation

```math
a_1 x_1+a_2 x_2+a_3 x_3=0,\qquad
a_1a_2a_3\ne0,\qquad h=\max |a_i|
```

for each participating ordered triple. Let $`W`$ be a nonnegative periodic score per triple, supported on simultaneous hits satisfying the central equation $`\sum_i a_i n_{x_i}=0`$. Assume that at each time, for each fixed pair of labels in any two positions, the sum over all third labels is at most one. Require

```math
w=N^2\int W(t)\,dt\le 1/h.
```

Fixed common factors in the bounds are allowed by rescaling.

**Theorem.** Suppose the least $`h`$ in use tends to infinity,

```math
\log h\le(\log N)^{1/2000},
  \qquad \frac{\max(x_i,x_j)}{\gcd(x_i,x_j)}\ge N^{1+\epsilon}
  \quad(i\ne j)
```

for some fixed $`\epsilon>0`$. Then $`\sum w=o(N^2)`$. No common speed bound or equality between the pair gcds is assumed.

This concerns the capped contribution from three retained intervals at different centers. The individual bound then follows, up to a fixed factor, from [the single-triple estimate](../short-relations/README.md#2-the-contribution-of-a-triple). At the stated heights any independent relation of height at most $`h`$ would force the primitive speed vector to have height at most $`2h^2`$ by the cross product. Thus the selected primitive relation is shortest for all sufficiently large $`N`$. For a score allowing one discarded interval, the load on the pair consisting of the other two intervals may be larger. The theorem alone does not settle the almost-cover problem.

## 2. Plan

The obstruction to a direct argument is that many speeds can be written as an integer divided by many different divisors. We group such speeds before estimating the size of the coefficients. The parameter of the proof will measure how many different coefficient ratios are needed after grouping.

1. [Congruences](congruences.md) proves pair estimates using the central equation on hit numerators.
2. [Choosing a scale](classes.md) selects the groups, a bound on their sizes and a frequent range of adjusted slopes.
3. [Coordinates](coordinates.md) gives vector identities for a positive part of the weight, first on groups and then on individual labels.
4. [Prime factors](factors.md) separates each original coefficient into a part fixed by its own speed, a part coming from differences in coordinate valuations and a small error.
5. [Entropy](entropy.md) shows that the valuation differences give little choice in aggregate.
6. [Regrouping](regrouping.md) uses the fixed factors to make new groups. Optimality of the original choice contradicts the large number of adjusted slopes.

## 3. Finite checks

The [first check](check_projections.py) tests congruences and the entropy projection bounds on binary cubes. The [second](check_vectors.py) checks numerical margins, primitive linear forms and divisibility in rational vector relations. Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_projections.py
python3 -IB check_vectors.py
```
