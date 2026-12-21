# Conditional pair estimates for sparse speeds in Lonely Runner

**AI-assisted research preprint for independent review, 17 December 2026.**

[Repository index](../../../README.md)

How often do two bad intervals cover the same random time once we know the lattice data of several arithmetic progressions? For a sparse list and a marked progression, the conditional mean of the number of pairs equals the product of the two conditional means. For two hits from the sparse list we obtain an upper bound in terms of the largest mean of the test after prescribing a single primitive point on one observed lattice. We apply these estimates to the intervals that start or stop covering a time after a small displacement.

## Results and proof index

Take $`N\to\infty`$. A speed $`v`$ is a positive integer, and a hit means $`|N(vt-m)|\le1`$ for some integer $`m`$. At the center $`m/v`$ the least speed having that center wins, since its interval contains the others there. Choose the winners in a list once and retain this choice even when counting a sublist. The sparse set $`W`$ has at most $`N`$ speeds and meets every generalized arithmetic progression of fixed rank and volume at most $`CN`$ in $`o(N)`$ speeds, uniformly for fixed rank and $`C`$. A progression's volume is the product of its side lengths. The winner assignment can be internal to $`W`$ or inherited from a containing list.

Use the [lattice observations](../progressions/bases.md) of the [first-moment theorem for the sparse list](../progressions/external.md). These record the horizontal progression indices, the vertical errors and all principal congruence levels. The observed factors have pairwise noncomparable bases on every further subsequence. In each factor the horizontal basis shrinks with determinant $`1/N`$ and the presentation has no bounded nonzero relation. Horizontal dimension one is permitted only for a linear lattice without offsets. Write $`Z`$ for the joint observation. Its limiting law is product Haar. We work in joint weak limits of observations and counts, extracting their means as needed.

1. [The mixed identity](mixed.md) treats a sparse winner count $`A`$ of limiting mean $`M`$ and a raw structural count $`X`$ on an arbitrary selection of indices of bounded denominator from one observed factor of horizontal dimension at least two. It also treats joint membership marks of rational multiples of one observed primitive point.
2. [Superlattices of prime index](escape.md) proves a uniform convergence result for random superlattices and bounds the positive deviations of the prime average of a lattice test.
3. [Two sparse hits](pairs.md) bounds the number $`Y`$ of ordered pairs of winners at distinct centers from two sublists of $`W`$, of limiting means $`M_1,M_2`$. The sublists can overlap.

The two count estimates are

```math
\mathbb E[A X\mid Z]=M\mathbb E[X\mid Z],\qquad
\mathbb E[Y F(Z)]\le M_1 M_2\,\mathcal B(F).
```

Both allow fixed bounded intervals of scaled error for sparse counts and arbitrary speed sizes. For a nonnegative bounded continuous test $`F`$ at finitely many factors and levels, $`\mathcal B(F)`$ is the larger of the ordinary mean and the supremum of the means with **one** primitive point prescribed on **one** factor. The point's layer, residue and position may all be specified. See [Escape (1)](escape.md) for the probabilities and [Pairs §6](pairs.md) for measurable tests in the limiting law.

In particular $`\mathcal B(F)\le\|F\|_\infty`$. For a product of nonnegative tests of mean one on distinct factors, only the largest individual bound enters. For example, if each of $`k`$ such tests is supported on an event of probability $`b`$ and bounded by $`2/b`$, their product is supported on an event of probability at most $`b^k`$, while its bound is at most $`2/b`$.

The mixed proof obtains uniform integrability of the product with a full unmarked count **at distinct centers**. The sparse pair proof instead uses a raw count cutoff and bounds the moment in a weak limit. It does not establish convergence of the untruncated second moments, full independence of the sparse list, or independence of marks on several structural rays.

## Application to two times

Suppose the winning intervals of $`W`$ together with finitely many raw structural parts almost cover the circle, meaning the uncovered probability tends to zero. Use any structural selections allowed by the mixed identity, at horizontal dimensions at least two, in bounded index windows with fixed denominators. There is one further scale assumption for this application. Take $`B_N>0`$ so all $`x=v/B_N`$ for $`v\in W`$ lie in a common compact subinterval of $`(0,\infty)`$ and each structural linear functional and offset vector is $`O(B_N)`$ in physical coordinates.

Let $`\omega_v`$ be the fraction of centers $`m/v`$ won by $`v`$. Extract the limits of the structural functionals and offset vectors divided by $`B_N`$, and of the measures

```math
\zeta_N=\frac2N\sum_{v\in W}\omega_v\delta_{v/B_N}
\Longrightarrow\zeta,\qquad M=\zeta((0,\infty)).
```

Compare uniform time $`t`$ with $`t+h/(NB_N)`$ for fixed $`h>0`$. In a joint limit let $`A`$ count sparse winners at the first time, $`B`$ the sparse departures and $`D`$ the sparse arrivals. Thus $`A-B`$ counts common sparse hits. Let $`C,C'`$ count the raw structural hits at the two times. Use a nonnegative bounded continuous test $`F=F(Z)`$ at finitely many permitted factors and levels with $`\mathbb E F=1`$, evaluated on the **first** observation. Put

```math
s=\mathbb E[FC],\qquad s'=\mathbb E[FC'],\qquad
R=\mathcal B(F),\qquad d=\int\min(1,hx/2)\,d\zeta(x).
```

**Displacement inequality.** Under these hypotheses,

```math
\boxed{M+s\ge1+d(1-s')-R d^2.} \tag{1}
```

The same conclusion holds for nonnegative measurable densities in the limiting law as in [Pairs §6](pairs.md) when the bound and expectations used are finite.

### Departures and arrivals

At ratio $`x`$ the two error sets in the first time coordinate are

```math
[-1,1]\setminus[-1-hx,1-hx],\qquad
[-1-hx,1-hx]\setminus[-1,1],
```

respectively. Each has length $`\min(2,hx)`$ and lies in a fixed enlarged interval. For large $`N`$ a given speed cannot change its integer numerator within the enlarged interval. Endpoint conventions affect only null events.

Take finite partitions of the compact ratio range with mesh tending to zero and interior division points avoiding atoms of $`\zeta`$. In a cell the interval hull and common interior of either type of error set differ in length by $`O(h\,\mathrm{mesh})`$. We may take a joint extraction for all these countably many comparisons. The fixed-interval conditional first moment in [Mixed §1](mixed.md) gives $`\mathbb E[FA]=M`$ and

```math
\mathbb E[FB]=\mathbb E[FD]=d.
```

For $`BD`$ use upper hulls and count **only distinct centers**. A true departure and arrival cannot occur at the same winning center, but their upper hulls can overlap there. Apply [Pairs (1)](pairs.md) to each ordered pair of cells, even when the hulls overlap. The sum tends to the upper bound $`R d^2`$. The same comparison for two departures gives

```math
\mathbb E[FBD]\le R d^2,\qquad
\mathbb E[F(B)_2]\le R d^2.
```

### The shifted structural count

For a structural point of horizontal position $`b`$ and layer $`k`$ the added height is $`h(a(b)+h_0^T k)/B_N`$, where $`a,h_0`$ are its factor's linear functional and offset vector. In the bounded windows this converges uniformly to $`h(\bar a(b)+\bar h_0^T k)`$ with the limiting normalized data. The boundary of the resulting height band has zero unmarked intensity by integration in height. The count is dominated by the full enlarged unmarked count after clearing the denominator. In particular $`C'`$ can be read from the limiting marked incidences at the first time.

Use [Mixed (1)](mixed.md) for this band and the sparse interval upper and lower bounds in each cell, then decrease the mesh. This gives $`\mathbb E[FBC']=d\,s'`$ by summing over the finitely many structural parts. It requires no independence among their marks.

### Combining the estimates

Both times are uniform. Almost coverage gives $`A+C\ge1`$ and $`A-B+D+C'\ge1`$ almost surely in the joint limit. These imply

```math
B\le A-1+C+B(D+C').
```

For $`B=0`$ use first-time coverage. If $`A-B\ge1`$ then $`A-1\ge B`$. In the remaining case $`A=B>0`$ and second-time coverage gives $`D+C'\ge1`$. Multiply by $`F`$ and take expectations to obtain (1).

If coverage also uses an omitted family, let $`E,E'`$ be the events of any hit from that family at the two times in a joint limit. Add $`\mathbf1_E+B\mathbf1_{E'}`$ to the pointwise right side. If the **tested** probabilities $`\mathbb E[F\mathbf1_E],\mathbb E[F\mathbf1_{E'}]`$ are at most $`b,b'`$, subtract

```math
b+\sqrt{(d+R d^2)b'}
```

from the right of (1), by Cauchy–Schwarz in the probability with density $`F`$ and the bound $`\mathbb E[FB^2]\le d+R d^2`$.

For fixed bounded $`F`$, $`s'\to s`$ as $`h\downarrow0`$ by the integrable enlarged structural count and the null boundary. An unbounded test requires integrability of that enlarged count under the test for the same argument. If $`M>0`$ then $`d>0`$ and $`d\to0`$, so in the absence of omitted families $`s<1`$ gives a strict gain over the first-moment inequality $`M+s\ge1`$ for sufficiently small fixed $`h`$. This conclusion is pointwise in the test. A density concentrated on a short lattice vector can have large $`\mathcal B(F)`$ when that vector itself is prescribed. The inequality gives no uniform gain for increasingly singular tests and no general contradiction to almost coverage. It leaves the Lonely Runner Conjecture open.

## Finite checks

Run [check.py](check.py) in this directory using Python 3 and its standard library.

```sh
python3 -IB check.py
```

The script checks 7,830 determinant cases, 23,520 signed congruences, 30,968 inverse branches, 130 winner mask cases, 7,168 valuation sorting cases and 16,710 instances of the two-time integer inequality. These calculations do not verify the limiting arguments.
