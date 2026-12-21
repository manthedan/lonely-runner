# Exchanging a multiplier with a numerator in a sparse pair

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a mixed third moment at arbitrary polynomial heights. One sparse list can use arbitrary subsets in long groups of consecutive multiples. There is no group assumption on the other sparse list. A rational change of time exchanges prime factors of the first multiplier with prime factors of the second numerator relative to a marked column. We show that enough exchanges preserve the second election to approximate any fixed enlargement of the marked window. We then use concentration on that enlarged window.

## 1. Statement

Let $`N\to\infty`$. A sparse list here consists of $`O(N)`$ distinct positive integers of polynomial size and has additive energy $`o(N^3)`$. Use two sparse lists. For the first one assume a sparse enclosing list $`W`$ partitioned into groups

```math
b_i[1,L_i],\qquad \min_i L_i\longrightarrow\infty,
```

with positive integer bases and lengths. Require [negligible cross-group loss](../escaping-fiber/README.md#1-statement) on $`W`$, meaning

```math
\frac1N\sum_{w\in W}\frac1w
\#\{0\le n<w:\exists w'<w\text{ in another group},\ w\mid nw'\}
  \longrightarrow0. \tag{1}
```

The actual first list can be any subset of $`W`$. On the second list $`V`$ there is no further hypothesis. The lists may overlap.

Use uniform time $`t`$ modulo $`N!`$. For each list elect the least speed at each center $`n/w`$ separately. Count the winners with scaled error $`N(wt-n)`$ in a bounded interval varying arbitrarily with the label, including empty intervals. For the second list one may more generally retain at most one label at each center by masks

```math
f_w(n)\in\{0,1\},\quad f_w(n+w)=f_w(n),\quad
f_w(kn)\le f_w(n)\quad(k\in\mathbb N,\ k\ge1),
```

as in [the conditional pair theorem](../slope-colors/README.md#1-statement). Use $`m_1,m_2`$ for limiting single means and $`Y`$ for the count of ordered pairs of hits at **distinct** centers in the real lift near $`t`$.

Use one fixed layer of [the observed presentation](../marked-profiles/README.md#1-counts-and-profiles), in horizontal dimension at least two, with polynomial size bounds in fixed windows. Let the speed form on the layer be $`v=s_N j+h_N`$. Take a raw count $`T`$ with arbitrary horizontal selection of the indices $`j`$ in a bounded window, arbitrary uniformly bounded scaled error intervals by label, and optionally $`m\mid l`$ on the numerator for any fixed $`m\ge1`$. Pass to profinite limits $`s,h`$ of the coefficients and let $`\mathcal B`$ consist of primes where all entries of $`(s,h)`$ vanish modulo $`p`$. Assume

```math
\liminf_{B\to\infty}
  \frac{\sum_{p\le B,\ p\in\mathcal B}1/p}{\log\log B}=0. \tag{2}
```

In particular this holds if the layer coefficients have gcd one.

**Theorem.** In any such joint limiting law,

```math
\mathbb E[YT]=m_1m_2\mathbb E T. \tag{3}
```

The result applies without any lower bound on the reduced heights of pairs in either sparse list. It extends the long-group calculation in [Mixed third moments for intervals of multipliers](../scaled-groups/README.md), including selections varying arbitrarily inside the groups. It concerns a third product in a limiting law. It supplies no general law of the full count vector.

## 2. Reduction and proof index

We can use the entire enclosing list in the first position. Within a group the least multiplier at a center is the denominator $`d`$ of $`b_i t_0`$ at that center $`t_0`$ modulo one. In the actual sublist use the first available multiple $`ad`$ of this denominator. It is determined by $`i,d`$ alone. Accordingly test the primitive winner at $`b_i d`$ in the interval for $`b_i ad`$ divided by $`a`$, using the empty test if there is no such multiple.

This substitution works in probability, and the single means agree up to $`o(1)`$. Indeed all hit intervals lie within the same symmetric enclosing test at the within-group primitive winner. Every such primitive hit suppressed in the global election on $`W`$ has total expected cost $`o(1)`$ by (1). At a center without any suppressed primitive hit in this test, the only possible group contributing a hit is the group of the global primitive winner. A smaller actual competitor elsewhere would itself give an enclosing hit in that other group, by nesting. Thus the discrepancy of counts is bounded by a constant times the number of suppressed primitive hits. This gives the substitution also in products in limiting laws. Henceforth elect globally on $`W`$.

By step approximation and positivity we may take each scaled error interval fixed after a horizontal selection, chosen separately in the three positions. Indeed first take the endpoints from a fixed mesh, splitting the labels into the corresponding selections without changing any masks. The result for these tests gives it for the upper and lower mesh approximations, whose means differ by $`O(\text{mesh size})`$. All extractions needed can be made together on countably many tests. When applying results stated for lists of size at most $`N`$, first split the labels into a bounded number of parts, keeping the same retention masks.

* [The assignment lemma](assignments.md) constructs couplings among prime assignments at almost prescribed ratios, preserving one decreasing Boolean test.
* [The product incidence](incidence.md) realizes the masked sparse pair and the marked column on physical coordinates. It supplies the decreasing Boolean test to be preserved.
* [The change of time](transport.md) transfers this measure at a fixed block of primes and couples the individual transfers.
* [Removing high numerator digits](averaging.md) gives ordinary sparse tests on the enlarged window. The [broad residual estimate](../marked-profiles/broad.md) then proves (3).

## 3. Checks

[The exact test](check.py) uses Python 3.10 or later with assertions enabled. It checks the primitive substitution, finite exchanges, and preservation of assignment masses. The limiting proof does not depend on the finite calculations.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
