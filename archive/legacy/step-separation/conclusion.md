# The covering argument after the cubic estimates

[Statement](README.md) · [Decomposition](groups.md) · [Cubic estimates](moments.md)

We detail the substitutions in [the proof for mixed lists](../mixed-subcover/README.md#2-the-limit-case). We no longer assume a bound of $`N^{4/3+o(1)}`$ on the overall speeds.

Let $`G`$ be the one-dimensional presentation classes, $`P`$ the higher-dimensional ones and $`W`$ the sparse list, on the [minimal prefix after the indicated deletions](groups.md#3-presentations). As in that proof let $`e`$ indicate any hit from $`G`$, let $`T`$ sum the counts of internal winners in the classes of $`P`$, and let $`X`$ count the internal winners of $`W`$. In the joint limit $`X+T+e\ge1`$ almost surely. Use the parameters

```math
g=\mathbb E e,\qquad r=\mathbb E T,\qquad
t=r+g,\qquad m=\mathbb E X,\qquad w=\lim 2|W|/N.
```

For fixed mergers, the [substitution lemma](../free-colors/README.md) gives the conditional laws and mixed identities of [the setup](../mixed-subcover/setup.md#2-counts-and-conditioning) other than (5) and (6). In particular the conditional pair formula uses the sparse energy bound at arbitrary polynomial height, and the conditional single formula allows two additional line patterns. The omitted (5) and (6) are exactly [our (11) and (9)](moments.md). Neither requires conditioning on $`G`$. For the corresponding finite sets of shifted times, use the same deterministic interval cuts on the errors and then [the two-time exhaustion](../mixed-subcover/setup.md#3-displacements-and-mixed-products). That argument needs only tightness of the velocities scaled by the chosen shifts, the slab bound for fixed positive-density layers, and the product formulas just established. In particular the total degree three products with two sparse positions use (11) before removing the fixed merger and velocity cutoffs.

Suppose $`g<1`$. The [prime averaging step](../free-colors/README.md#4-prime-averaging) gives $`m\ge1`$, including if $`G`$ is empty. By [the boundary estimates](../mixed-subcover/edges.md), $`g<3/5`$ and $`t>5/9`$. The choice of the displacements there uses the minimal prefix and the mass bound, with no further exponent test. In particular the required tightness for shifts holds. Apply the [common interval bound](../mixed-subcover/mesh.md), [departure argument](../mixed-subcover/impulses.md) and [pricing contradiction](../mixed-subcover/pricing.md) for $`t\ge5/9`$. These estimates use the count laws, the common intervals and the fixed numerical inequalities with their original ranges. The departure argument isolates the two-sparse, one-structural term before using its expectation, exactly the unconditioned (11). This contradicts $`g<1`$.

It follows that the one-dimensional classes alone almost cover. They admit tight approximations by finitely many translated progressions of length $`O(N)`$. The [assignment of these progressions](../affine-subcover/README.md#5-translated-progressions-give-the-required-family) uses the step ratios and layers, without any overall speed bound. Apply [the transverse label theorem](../affine-reduction/README.md#2-transverse-labels) to get almost coverage by the linear labels in one factor. As in [the passage back to a grid](../affine-subcover/README.md#4-applying-the-two-time-criterion), this factor must supply more than $`.51N`$ labels, so it belongs to a fixed finite initial family up to subsequences. For assignment bound $`A`$ its corresponding linear labels lie in

```math
\frac{a_0}{\gcd(a_0,A!)}[A\,A!\,N]
```

for an integer step $`a_0`$. Increase $`A`$ sufficiently slowly that $`A\,A!\le H_N`$ and use tightness. This proves the required almost cover on one grid along a further subsequence of every subsequence. The [final step of the reduction](README.md#2-reduction-and-conclusion) recovers the asserted assigned group.
