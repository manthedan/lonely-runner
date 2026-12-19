# An upper bound with no elections

[Main results and proof index](README.md)

In the [conditional pair theorem](README.md) remove the disjoint-center assumption and retain the energy assumption. Permit even $`I_{XY},I'_{XY}`$ to depend on the two numerator gcds, with the same bound on their endpoints. For each pair on distinct directions let $`J_{XY}`$ denote the hit weight, zero unless both interval conditions hold. Use arbitrary measurable scores

```math
0\le S_{XY}(t)\le J_{XY}(t),\qquad
\sum_X S_{XY}(t)\le K \quad\text{for each }Y,t.
```

It is enough to impose the cap in **one** orientation. Then

```math
\left\|\left(\mathbb E\left[\sum_{X,Y}S_{XY}\,\middle|\,\mathcal H\right]
  -\sum_{X,Y}\mathbb E J_{XY}\right)_+\right\|_1=o(1).
\tag{2}
```

Each subtracted mean is the uniform average over the two independent numerator residues of $`\psi_{XY}|I_{XY}|\,|I'_{XY}|/N^2`$. Equivalently, we have the upper estimate after multiplication by any $`\mathcal H`$-measurable test with values in $`[0,1]`$.

**Proof.** Rounding the interval endpoints outwards to a fixed mesh of step $`\epsilon`$ increases the sum of the subtracted means by $`O_K(\epsilon)`$. Split into finitely many choices of rounded interval pairs, using zero weights off the corresponding gcd conditions. Each score splits by those same conditions, preserving the cap separately. By subadditivity and then letting $`\epsilon\downarrow0`$ it suffices to treat fixed intervals per pair.

For higher dimension we may replace $`\sum_X S_{XY}`$ by the larger $`\min(K,\sum_X J_{XY})`$ before projection. This is Riemann integrable, and still a sum of admissible scores by assigning the available total in any fixed order. We may now use the [same reduction to two dimensions](README.md#3-arbitrary-dimension), approximating the indicator of a positive conditional difference by a continuous function between zero and one. No disjointness needs to be preserved. Thus we work in the plane, conditioning on the first coordinate.

Suppose (2) fails by a fixed positive amount. Split by signs as in the planar proof. Keep only pairs with $`\mathbb E S_{XY}\ge\eta/N^2`$ for sufficiently small fixed $`\eta>0`$. The loss in the one-sided comparison is at most $`\eta`$, by the number of pairs and nonnegativity of the subtracted means. On this retained family, replacing each score by $`J_{XY}`$ would therefore violate the $`L^1`$ estimate for the full hit weights.

Repeat [the planar proof](conditional.md) with [arithmetic masks](radial.md) and the joint weights and signed intervals as in [§2 of the introduction](README.md#2-the-planar-estimate). In (7) of that proof, count only pairs of the retained family throughout. This suffices because the kernel representation uses just the selected edges. The disjoint selection hypothesis is used only in the bounded-$`J`$ branch of [§5](conditional.md#5-a-small-set-of-differences), with $`J`$ there denoting the common numerator scale. All other cases still exclude failure.

That branch gives one fixed opposite row $`Y`$ and $`\gg M`$ first rows paired with it in the retained family, all of the form $`Z/s_v`$ for a fixed integral vector $`Z`$ of content $`c`$ and distinct divisors $`s_v\mid c`$ of order $`M\to\infty`$. On their common primitive phase the available centers are $`n/c\bmod1`$ with some $`s_v\mid n`$. Their number is $`o(c)`$ by the [divisor window](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), and each radius is $`O_K(M/(cN))`$. The union thus has measure $`o(M/N)`$. The other row $`Y`$ lies on a different line, so its enclosing hit of probability $`2K/N`$ is independent of this union. The cap gives total expected score $`o(M/N^2)`$ on these pairs. This contradicts their individual lower bounds, proving (2).
