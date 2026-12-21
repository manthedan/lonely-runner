# A uniform excess from the two parity classes

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a stationary interval cover, discard the points with recurring time differences and those with recurring finite differences in any admissible choice of coordinates. We give a single numerical lower bound above one on the mean number of remaining intervals covering a given time. The bound is independent of the distribution of interval lengths and the number of recurrence blocks.

## 1. The result

Take the [stationary model of Mixed Neighbors](../mixed-neighbors/README.md#1-the-result). The marked process $`X`$ on $`\mathbb R\times\mathbb A_f`$ is invariant under translations and simultaneous positive rational dilations. The intensity is Haar measure times a positive finite mark measure $`\alpha`$. Ordered distinct pairs have product intensity including marks. Write $`K=\widehat{\mathbb Z}`$ with volume one. Each point with finite label in $`K`$ provides an interval of length $`\ell>0`$ given by its mark, centered at its real time. Assume almost sure coverage of zero and $`m=\int \ell\,d\alpha<\infty`$.

Let $`Y_R`$ be the list with [recurring real gaps](../independent-inputs/README.md#3-application-to-two-recurrence-tests), and $`Y_*`$ the list with [recurring finite differences after admissible changes of labels](../tree-charts/README.md#1-charts). Use the joint extension with countably many charts realizing this list. For an equivariant selection $`W`$ write $`w(W)=\int \ell\,d\alpha_W`$ for the mean multiplicity at the mark rate conditional on all affine-invariant data.

**Theorem 1.** With $`Y=Y_R\cup Y_*`$ and $`Z=X\setminus Y`$ we have almost surely

```math
\boxed{z=w(Z)>1+\frac1{64000}.} \tag{1}
```

Thus at $`m\le2`$ the entire deleted list has weight less than $`1-1/64000`$. The same holds for any sublist of it. The earlier [strict bound](../mixed-neighbors/README.md#1-the-result) allows the margin to depend on how the weight is split among blocks.

## 2. Why use parity?

If an interval of length $`L`$ ends, the next interval in a tiling might be much shorter. This would make the overlap forced by a later change of scale too small to control. We use three tests at once. The first keeps all the intervals of $`Z`$ in $`K`$. The other two use one parity class each and double the lengths. Where all three counts are near one, an interval of length at least $`L/8`$ must start close to the first endpoint. Many tiny intervals of the opposite parity would create too much overlap upon doubling.

1. [Contact at an endpoint](geometry.md) proves the local comparison and sums it over all lengths.
2. [Averaging](average.md) uses [Aligned Neighbors](../aligned-neighbors/README.md) to test all blocks on a finite list at once. The lower and upper bounds remain uniform as the list grows.
3. [Checks](checks.md) gives finite diagnostics.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
