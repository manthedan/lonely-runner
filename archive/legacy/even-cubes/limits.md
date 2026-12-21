# Eight limits for normal coverings

[Main results and proof index](README.md)

**Guide to the AI-assisted preprints, 17 December 2026.** These proposed proofs await independent review. In [Kourovka Notebook, Problem 20.17](https://arxiv.org/pdf/1401.0300#page=163), D. Bubboloni, C. E. Praeger and P. Spiga ask for the remaining parity limits of the normal covering numbers of symmetric and alternating groups. For a finite noncyclic group $`G`$, $`\gamma(G)`$ is the smallest number of proper subgroups needed for their conjugates to cover $`G`$.

Here are the limits of $`\gamma(G)/n`$ as the degree $`n`$ tends to infinity. Bold entries are the three lower limits for which [Eberhard and Mellon, Theorem 6.1](https://arxiv.org/pdf/2410.06999#page=18) give intervals. That theorem and the works it cites give all five other entries, including the previously known odd symmetric upper limit.

| Group | Degree | Lower limit | Upper limit | Source for lower limit |
| --- | --- | --- | --- | --- |
| $`S_n`$ | even | $`1/6`$ | $`1/4`$ | [Eberhard and Mellon](https://doi.org/10.1112/blms.70154) |
| $`S_n`$ | odd | **1/6** | $`1/2`$ | [Odd-order primitive cubes](../../../odd-cubes/) |
| $`A_n`$ | even | **1/6** | $`1/4`$ | [Even-order primitive cubes](README.md) |
| $`A_n`$ | odd | **4/15** | $`1/3`$ | [Odd-order primitive triples](../odd-normal-coverings/) and [exact formula](../coprime-odd/alternating.md) |

Without a parity restriction, taking the smaller lower limit and larger upper limit gives $`1/6`$ and $`1/2`$ for $`S_n`$, and $`1/6`$ and $`1/3`$ for $`A_n`$.

## Where the three entries come from

A permutation with $`k`$ cycles has sign $`(-1)^{n-k}`$. Record the set of subset sizes accounted for by intransitive maximal subgroups in a minimum cover enlarged to maximal subgroups. Each such subgroup supplies two complementary sizes, possibly equal. The missing sizes form a symmetric subset $`X`$ of $`\{1,\ldots,n-1\}`$, so that $`\gamma(G)\ge(n-1-|X|)/2`$.

* For odd $`S_n`$ and even $`A_n`$, [permutations with four cycles](../../../odd-cubes/#7-the-group-application) show that $`X`$ has only $`o(n^3)`$ primitive cubes. The two parity arguments bound $`|X|`$ by $`(2/3+o(1))n`$. This gives $`1/6`$ from below. [Eberhard and Mellon, Proposition 2.5](https://arxiv.org/pdf/2410.06999#page=6) gives the reverse bound along products of consecutive primes starting at three and two, respectively.
* For odd $`A_n`$, permutations with three cycles lead to primitive additive triples. The [robust bound](../odd-normal-coverings/) gives $`|X|\le(7/15+o(1))n`$, hence $`4/15`$ from below. Along odd multiples of fifteen the [exact value](../odd-normal-coverings-exact/) is $`4n/15+2`$ for large $`n`$. The [full odd-degree theorem](../coprime-odd/alternating.md#1-formula) goes further than is needed for this limit.

## Scope of verification

The proofs use written arguments, including classification results cited in the group reductions. [Uniform primitive triple removal](../coprime-finite-primes/primitive-removal.md) is used in both cube arguments. See also the [odd-order arithmetic](../../../odd-cubes/tail.py), the [even-order arithmetic](check.py) and the [certificate checks for the triple bound](../odd-normal-coverings/check.py). The checks verify finite parts. None of these three complete arguments has been formalized in Lean.

The two cube results give a sharp uniform asymptotic bound. Determining the maximum size at each order in [Eberhard and Mellon, Problem 1.3](https://arxiv.org/pdf/2410.06999#page=3) is a separate question.
