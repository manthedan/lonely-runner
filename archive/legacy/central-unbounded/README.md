# Three hits at arbitrary heights

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Among triples with large reduced height, we bound the total weight of simultaneous visits to small intervals. The speeds can be arbitrary positive integers, even after dividing out the common factor of each list. The proof combines a path count for exact relations with a use of disjoint occurrence on the prime-power coordinates of a random lift.

## 1. The interval estimate

Let $`N\to\infty`$. Take three lists of $`O(N)`$ distinct positive integer speeds each. Lists may coincide or overlap. Suppose at least one list $`V`$ has additive energy

```math
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}=o(N^3).
```

Fix $`K>0`$. In each list prescribe a radius $`r_v\in[0,K]`$ per label. Use uniform time $`t`$ modulo one and hits

```math
|vt-n_v|\le r_v/N,\qquad n_v\in\mathbb Z.
```

The center is $`n_v/v`$ modulo one. Use a common lift of time for all numerators.

Choose measurable scores $`0\le S(x,y,z;t)\le1`$ on ordered triples of labels, one in each of the three roles, periodic in $`t`$. Use the following conditions.

* A positive score requires three hits at three different centers.
* At fixed $`t`$ and labels in any two positions the sum of scores over the other position is bounded by a fixed constant $`K_1`$.
* At each time in each role, at most one label at any given center may participate in positive scores. This election can depend on time.

Put $`D=\max(x,y,z)/\gcd(x,y,z)`$ on a triple. Use $`b=2.702`$ or any fixed $`2.70<b<2.702`$ strictly above the [weighted threshold](../return-pairs/threshold.md) used there.

**Theorem 1.** Assume $`D\ge N^{b-o(1)}`$ uniformly on positive scores. Then

```math
\sum_{x,y,z}\mathbb E S(x,y,z;t)
  \le\prod_{i=1}^3\left(\frac2N\sum_{v\text{ in list }i} r_v\right)+o(1).
```

The right side is the full product, including low triples. For example, it is enough that all but $`o(N^2)`$ pairs between two specified roles have reduced height $`\max(x,y)/\gcd(x,y)\ge N^{b-o(1)}`$. Indeed the bad pairs cost $`o(1)`$ by the cap and [the distinct-center bound](../polynomial-height/denominators.md), and the triple height dominates each pair height.

This extends [the varying-width estimate](../positive-grid/widths.md). There is no polynomial upper bound on the speeds and no score restriction involving the total number of active centers. The result does not require almost coverage.

## 2. A raw estimate

There is a version dispensing with elections, at a different threshold.

**Theorem 2.** Keep the energy assumption, the score bound by one, the different-center condition and the cap at any two fixed labels. Multiple labels can now participate at a center within a role. Put

```math
d_7=\frac{82418}{29689}=2.77604\ldots.
```

For every fixed $`\xi>0`$ and any family $`\mathcal T`$ of triples satisfying $`D>N^{d_7+\xi}`$,

```math
\sum_{\mathcal T} \mathbb E S(x,y,z;t)
  \le\sum_{\mathcal T}\frac{8 r_xr_yr_z}{N^3}+o(1).
```

Here both sums can be restricted to the same arbitrary family. This follows from a statement about primitive relations alone.

Call a score central with respect to a prescribed primitive integral relation $`a`$ on $`(x,y,z)`$ if it is supported where

```math
a\cdot(x,y,z)=a\cdot(n_x,n_y,n_z)=0.
```

There is one prescribed normal $`a`$ per triple. For these central scores on $`D>N^{d_7+\xi}`$ the expected total is $`o(1)`$, even without energy assumptions if the minimum $`\|a\|_\infty`$ tends to infinity. The [polynomial cutoff](polynomial.md) first proves this at every exponent above three. The [first improvement](strict.md) crosses below three by counting slopes along short paths and using a determinant at one auxiliary prime. The [seven-row argument](shorter.md) reaches $`d_7+\xi`$ by allowing sparser matrices and using two auxiliary primes. Its [weighted matrix estimate](matrix.md) uses the [central monomial count](../height-cap/determinant.md) for six and seven rows. We use only that every score is nonnegative and the fixed completion cap besides the stated support restrictions.

## 3. A consequence for single lists

Let $`V`$ have $`O(N)`$ arbitrary positive integers, additive energy $`o(N^3)`$ and pair height at least $`N^{b-o(1)}`$ except on $`o(N^2)`$ pairs. Count the occupied distinct centers $`X`$ with the given radii. At each time take any one representative per occupied center. For every fixed integer $`k\ge1`$, give each ordered triple of different representatives score $`\min(1,k/(X-2))`$ when $`X\ge3`$. The hypotheses of Theorem 1 with the pair exception apply. Thus, writing $`m=2\sum_v r_v/N`$,

```math
\mathbb E[X(X-1)\min(k,(X-2)_+)]\le m^3+o(1).
```

In particular the squares are uniformly integrable, and every distributional limit along a subsequence on which $`m`$ converges satisfies $`\mathbb E[X(X-1)(X-2)]\le(\lim m)^3`$, by truncation and then monotone convergence. Both consequences allow arbitrary further deletions.

## 4. Proof guide

[Charging the product once](charge.md) proves both interval theorems. The dependencies divide into two parts.

1. For central scores [at large heights](polynomial.md) we use [the marked grouping method](../xi/marked.md) without its assumption on marks. The remaining parallel vectors require control of products of the coefficients along paths. We measure endpoints by two coordinates, a congruence and a short real interval, and count all possible continuations with both coefficient lists fixed. The [anchoring argument](anchored.md) then gives the lower exponent $`b`$ under two additional conditions on speed ratios and gcds. Only at this step do we use [the weighted determinant bound](../ordered-slots/README.md).
2. Violations of these extra conditions are charged on whole products of sublists. A [speed cut](fast.md) handles one fast label. For [the gcd cut](cuts.md) the labels are first written as rational multiples of one common speed, then we sample levels in their prime factorizations. [Disjoint occurrence on the lifts](projected.md) allows all three lists to involve varying denominators. The estimate uses [concentration of projected counts](../center-frequency/support.md) and [Reimer's inequality](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/proof-of-the-van-den-bergkesten-conjecture/8732DD27B55177AA737CC41A423186F2).

The estimates give restrictions at large reduced height. They leave the general Lonely Runner Conjecture open.

## 5. Finite checks

Run the [arithmetic verifier](check_centers.py) and the [matrix verifier](check_matrix.py) from this directory with Python 3.10 or later.

```sh
python3 -IB check_centers.py
python3 -IB check_matrix.py
```

The first script checks disjoint certificates in 119,164 families of congruences, compares 3,750 projected interval pairs including 1,870 instances with an interval longer than one period, and tests the rare-digit selection on 40,200 valuation ranges. It also verifies 1,020,100 exponent choices in the endpoint comparison and computes the exact size and order sum of the ten-row determinant.

The second script computes the six-row and seven-row limits, tests the matrix inequalities on 44,851 one-step and 661 two-step parameter tuples, and checks 186,316 congruences after normalization to units. The general proofs are independent of these examples.
