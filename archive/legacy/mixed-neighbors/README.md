# Strict excess outside all recurrence blocks

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Suppose random marked intervals from a stationary process cover the line. Some of the centers have repeated displacements in real time, others in their finite labels. Delete **all** the blocks of both kinds, counting shared points just once. The remaining intervals must have mean multiplicity **strictly greater than one**. We allow arbitrarily long and arbitrarily short intervals of finite total mean length.

## 1. The result

Use the [ordered stationary process](../residue-phases/README.md#1-setting-and-observations) on $`G=\mathbb R\times F`$, $`F=\mathbb A_f`$, with $`K=\widehat{\mathbb Z}`$ of volume one. Thus there is translation invariance and invariance under simultaneous positive rational dilations $`D_t`$. The first intensity including marks is $`dg\,\alpha(dx)`$ with $`\alpha`$ a positive finite measure. The ordered factorial pair intensity is the product on positions and marks. Each mark specifies a length $`\ell(x)>0`$ with $`m=\int\ell(x)\,\alpha(dx)<\infty`$.

A point with label in $`K`$ supplies the interval of that length centered at its real time. Assume almost sure coverage of zero, equivalently almost sure coverage of almost every time. For an equivariant sublist $`W`$ use its [invariant rate](../independent-inputs/location.md#2-the-atoms) on the marks and weight

```math
w(W)=\int \ell(x)\,\alpha_W(dx).
```

The weight is the mean number covering a given time, conditional on the data invariant under translations and dilations. It can be random.

Use the list $`Y_R`$ of points with [recurring real gaps](../independent-inputs/README.md#3-application-to-two-recurrence-tests) and the list $`Y_*`$ of points with recurring finite differences [after admissible changes of labels](../tree-charts/README.md#1-charts). The latter includes the original finite list. Work on the joint extension with countably many charts realizing this union. Use [real blocks](../real-hulls/README.md#1-the-law) and [finite blocks](../finite-frames/README.md#1-a-product-law) in the respective lists. Each groups occupied cosets by rational identification of their physical and drift directions. The number of cosets in a block can be infinite.

**Theorem 1.** Put $`Y=Y_R\cup Y_*`$, $`Z=X\setminus Y`$ and $`z=w(Z)`$. Almost surely

```math
\boxed{z>1.} \tag{1}
```

More precisely there is a constant $`c>0`$ depending only on the length intensity measure $`\ell_*\alpha`$ such that, simultaneously for every $`n\ge1`$ and union $`Y_A`$ of at most $`n`$ blocks in these lists,

```math
w(Y\setminus Y_A)+n(z-1)\ \ge\ c.
```

In particular, when $`m=2`$ the deleted weight is strictly below one. This improves [the non-strict bound](../tree-charts/README.md#2-coverings-and-finite-tests) for intervals. We do not obtain a positive numerical margin independent of the distribution across blocks. The [single-direction estimate](../recurrence-weight/README.md#2-bounds) already has such a margin for the original lists at $`m\le2`$.

## 2. How to test strictness

Condition on short vectors in the lattices of the selected blocks. The probability that these blocks supply any center in a fixed box tends to zero. If the remaining intervals have mean one, then they should nearly tile that box. This forces near contact between an ending interval and a starting one with probability bounded below. Replace one prime at which the labels of such a pair agree by another of comparable size. Either all the short vectors can be attributed to new choices, or one can change scale again, keeping an old short vector and forcing a substantial overlap instead. The latter comparison counts roots even when more than one neighbor approaches a root.

The second change asks for short vectors in a **larger** collection of blocks. This makes the omitted weight arbitrarily small while we still count only the original indices at which an old vector was possible. The comparison uses [sharp sampling estimates](../sharp-lines/README.md) because the larger collection can be arbitrarily long.

1. [The joint measure](measure.md) chooses which short vectors to test and establishes the conditional estimates. Some real and finite lattices may be linked.
2. [The comparison](compare.md) extends the [neighbor test for finite frames](../finite-neighbors/README.md) to the joint law. In real factors a local rule that holds for a typical prime need not automatically hold at a pair. We use the [weighted pair exchange](../real-flags/README.md#2-replacing-one-prime).
3. [Intervals](intervals.md) gives the contradiction, including the choice of length cutoffs and the averaging over pieces.
4. [Checks](checks.md) gives finite tests for the argument.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
