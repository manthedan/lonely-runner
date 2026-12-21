# Three different centers with one discarded hit

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We estimate a small-coefficient part of the [central score](../triple-heights/central.md#2-the-capped-mixed-term). At one center many speeds can hit at once. We allow their scores to add without a fixed bound there. The proof uses the fraction of numerators at which each candidate speed would be the least speed at its center.

## 1. Result

Let $`N\to\infty`$. In each of the three positions $`x,y,z`$ take at most $`N`$ distinct positive integers. Time $`t`$ is uniform modulo one. At a hit of speed $`v`$ we have $`|vt-n_v|\le1/N`$ with $`n_v`$ integral. Its center is $`n_v/v`$ modulo one. Work with lifts near $`t`$ for the scalar equations.

For each label $`x`$ let $`\alpha_x`$ be the fraction of numerators modulo $`x`$ for which no smaller label in the first position has the same center. Equivalently, the numerator avoids divisibility by $`x/\gcd(x,v)`$ for every smaller $`v`$ in that position. We can also take this fraction relative to any fixed list containing all first-position labels. Assume

```math
\alpha_x\ge\delta>0
```

for a fixed $`\delta`$, at every participating first-position label.

Each participating ordered triple has one primitive integral equation

```math
a x+b y+c z=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|).
```

Give it a nonnegative measurable periodic score $`W(x,y,z;t)`$ supported on three simultaneous hits at **different centers** with $`a n_x+b n_y+c n_z=0`$. Put

```math
w(x,y,z)=N^2\int_0^1 W(x,y,z;t)\,dt\le1/h.
```

Require the following bounds at each time.

* At each fixed $`x,y`$ the sum over $`z`$ is at most one. At each fixed $`x,z`$ the sum over $`y`$ is at most one.
* At each fixed $`y,z`$ group the possible $`x`$ by their hit centers. The sum over centers of the **maximum** score in each group is at most one.

The pointwise bounds and the individual bound can all allow fixed common factors, by rescaling. Suppose each participating pair satisfies

```math
\frac{\max(v,v')}{\gcd(v,v')}\ge N^{1+\epsilon}
```

for some fixed $`\epsilon>0`$.

**Theorem.** If the minimum $`h`$ tends to infinity and $`\log h\le(\log N)^{1/2000}`$, then $`\sum w=o(N^2)`$. No upper bound on the speeds is used.

For the mixed score a discarded hit at $`x`$ and two retained hits at $`y,z`$ have score $`\min(1,2/(X-2))`$, where $`X`$ counts the active centers. At each contributing time $`X\ge3`$. Thus each of the three time bounds holds with constant two, even if many discarded $`x`$ occur at the same center. The individual estimate follows up to a fixed factor from [the single-triple calculation](../short-relations/README.md#2-the-contribution-of-a-triple). At the stated heights any independent relation of height at most $`h`$ would force the primitive speed vector to have height at most $`2h^2`$ by the cross product. Thus the selected primitive relation is shortest for all sufficiently large $`N`$. For three retained hits one may instead use [the three-pair estimate](../rescaled-triples/README.md), which has no lower bound on retained fractions.

## 2. Choosing a sublist in an almost-cover argument

For a list of at most $`N`$ labels retain only labels whose original $`\alpha_v`$ is at least $`\delta`$. On the new list these fractions can only increase. The change in the uncovered probability is at most

```math
\frac2N\sum_{v:\ \alpha_v<\delta}\alpha_v\le2\delta,
```

since loss of a covered time requires loss of an original least-speed hit. All subsequent hits and winner choices are computed anew on the sublist.

In the setting of [the two-displacement inequality](../short-relations/moments.md#applying-the-shifts) the original $`1/80`$ score surplus for an almost cover then becomes at least $`1/80-O(\delta)-o(1)`$. Indeed the retained mean still exceeds $`2/5`$ for small fixed $`\delta`$ and large $`N`$. The two required shifts are available. In the two integer inequalities the error is bounded by an absolute constant on the event that either total is zero, now of probability at most $`4\delta+o(1)`$. The first and second moment estimates and the algebraic comparison to the cube of the raw mean apply to the sublist unchanged under their original hypotheses. Thus one can fix $`\delta`$ sufficiently small to preserve a positive surplus. This observation does not control the other coefficient ranges.

## 3. Proof index

1. [Grouping and choosing a scale](classes.md) gives a growing parameter $`T`$ and a pair of positions supporting many different coefficient ratios after grouping.
2. [Representing the groups](coordinates.md) yields rational vector identities even when the last pair has no completion bound.
3. [The initial factor estimates](factors.md#1-initial-estimates-with-two-pairs) supply two arithmetic bounds needed for [the count at one center](centers.md). Most contributing numerators can be made eligible for retention by removing a short list of prime factors. This lets us distinguish the labels at a common center. We thereby obtain a pointwise bound $`\exp(T^{.75})`$ at the last pair.
4. [Separating shared primes](factors.md#2-a-partition-to-control-shared-primes) partitions the weights with a bounded entropy cost and controls factors of the original coefficients.
5. [The entropy comparison](entropy.md) recovers nearly the whole logarithmic size of each coefficient from its own label in a cell of the partition.
6. [Regrouping](regrouping.md) contradicts the original choice of scale.

## 4. Finite checks

Run the following with assertions enabled.

```sh
python3 -IB check_centers.py
python3 -IB check_entropy.py
```

The first script checks the deletion variance and the tree distinguishing smaller competitors in families of divisors. The second enumerates weighted binary triples, testing the two median cuts, the simultaneous upper-event information bound and the projected events with two or three indicated positions. Both use exact arithmetic. The asymptotic estimates are proved above.
