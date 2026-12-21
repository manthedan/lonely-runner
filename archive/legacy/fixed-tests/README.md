# Narrow strips tested in a fixed number of directions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Take a fixed number of bounded tests in different directions on the two-torus. We compare their product on the full torus and on thin strips cut out by other linear forms. The difference tends to zero on average over a sufficiently large list of forms, even if they all point in the same direction. We apply this to one of the obstructions in the [weighted return problem](../period-two/lift.md).

## 1. The strip theorem

Fix $`k`$, $`D\ge1`$ and $`0<\kappa\le1`$. Let $`u_1,\ldots,u_k`$ be pairwise nonparallel integral covectors. Take at most $`N`$ further nonzero integral covectors $`w_v`$, none parallel to a $`u_i`$, and with at most $`N^{1-\kappa}`$ occurrences of each vector. All covectors have coordinates bounded in absolute value by $`N^D`$.

Take complex $`B_i`$ on $`\mathbb T=\mathbb R/\mathbb Z`$ bounded by one with total variation at most $`N^D`$. Let $`I_v`$ be any circular intervals of length at least $`N^{-D}`$. With normalized Haar measure,

```math
\frac1N\sum_v\left|\int_{\mathbb T^2}
  \left(\frac{\mathbf1_{I_v}(w_v x)}{|I_v|}-1\right)
\prod_{i=1}^k B_i(u_i x)\,dx\right|=o(1).
```

The error is uniform. The [full statement (6)](planes.md#1-the-estimate) allows different weights at the centers within each strip, determined by the gcd of the center index with the content of $`w_v`$. The same proof gives the discretized version on a sufficiently large prime grid with arbitrary bounded tests.

## 2. A return application

Call a list $`V`$ of at most $`N`$ distinct positive integer speeds almost covering if the probability at uniform time $`t`$ that every $`\|vt\|>1/N`$ tends to zero. The norm is distance to the nearest integer.

Take any $`X\to\infty`$, a time $`\theta`$ and $`k`$ distinct rationals $`r_i`$, with $`k`$ fixed. Suppose $`V`$ almost covers and all but at most $`(1/2-\epsilon)N`$ speeds satisfy

```math
|v(\theta-r_i)|\le1/(NX),\qquad
v r_i\in\mathbb Z\quad\text{for some }i.
```

Suppose for each $`i`$ that speeds with $`|v(\theta-r_i)|\le1/N`$ and nonintegral $`v r_i`$ obey $`v\le C N\operatorname{den}(r_i)`$, for some fixed $`C`$. Here $`\operatorname{den}`$ denotes reduced denominator. Then there are an almost-covering sublist $`W`$ and an index $`i`$, possibly depending on $`N`$, such that

```math
v r_i=\operatorname{round}(v\theta)
  \qquad (v\in W,\ \|v\theta\|\le1/(NX)).
```

There is no lower bound on the growth rate of $`X`$ and no other height assumption.

The [application theorem](application.md#1-statement) also permits bounded denominators on the main rows and measures exceptions by total length after retaining the longest interval at each rational center. There are two further sufficient conditions in place of the speed bound above. For two integral directions the [earlier result](../period-two/two.md) already dispenses with this bound. For arbitrary fixed $`k`$ we also give a [necessary inequality (11)](application.md#3-projected-counts-on-the-distinguished-lines) retaining any obstruction from the exceptional speeds projected onto the distinguished lines.

## 3. Proof map

1. [Changing steps](boxes.md) uses concatenation of box norms due to Kravitz, Kuca and Leng. Small global Gowers norm gives a small average over the changing steps.
2. [Approximation and testing](cubes.md) records the cyclic inverse theorem used and proves the uniform test bound via completion of a missing cube vertex.
3. [Polynomial averages](periodic.md) proves a power saving for bounded-complexity periodic nilsequences. The proof uses Green and Tao's quantitative equidistribution theorem on equal-sided boxes, with its erratum.
4. [The strip argument](planes.md) removes the gcd mask by averaging along the kernel. It replaces the tests one at a time in an order selected by the multiplicities of determinants.
5. [The application](application.md) uses fixed-height extraction, the cyclic averaging lemma, the projection estimates and the common-start torus theorem. It separates the finitely many small denominators before applying the projection bounds to escaping denominators.

The [finite checks](check_strips.py) compare projected center classes, common-denominator changes and a Cauchy inequality on small prime grids. They are separate from the proofs. Run with Python 3.10 or later.

```sh
python3 -IB check_strips.py
```
