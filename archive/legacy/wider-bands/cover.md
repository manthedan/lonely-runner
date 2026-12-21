# The covering obstruction

[Theorems](README.md) · [Combining the estimates](assembly.md)

## 1. The moment arguments with wider bands

We apply [the proof for bounded width constants](../narrow-cover/cover.md), with Theorem 3 in place of [the original three-band comparison](../narrow-cover/bands.md#1-the-raw-estimate). We specify why every needed step works for $`R=N^{o(1)}`$.

After polynomial reduction and the minimal-prefix and presentation reduction use the same lists $`W,P,G`$ as in [that proof](../narrow-cover/cover.md#1-preparing-the-lists). The list $`W`$ is sparse, and $`P,G`$ come from the higher-dimensional and one-dimensional progression classes respectively. Division by a common integer divides $`M`$ by the same integer without changing $`R`$. The translated progressions persist with at most their old lengths. The additional list $`U`$ meets $`W\cup P`$ in $`o(N)`$ labels by exactly the translated-progression argument there, independent of the band widths. Hence $`W\cup P`$ satisfies the approximation by $`\mathcal B_C(M,R)`$ up to arbitrarily small proportions.

Each positive-density retained layer of a fixed higher-dimensional merger has a positive proportion in some one band for fixed sufficiently large $`C`$. The [fiber argument](../narrow-cover/cover.md#2-full-layers-are-in-single-bands) now gives $`|a_i|L_i\ll M R/N`$ for each horizontal speed coefficient and its index scale, and $`|h-uM|\ll M R/N`$ for the layer offset $`h`$, with $`u`$ a fixed positive rational. Thus the full layer in each fixed enlarged box lies in a single band of width $`O(MR/N)`$. The constant in this last bound can be absorbed into a new subpower $`R`$ for that use of Theorem 3.

Within one band the negligible common-center estimate and bounded second moments follow from (4)–(5) in [Relations](relations.md#1-geometry-and-repeated-centers). Between any two bands only the exact ratios of their fixed rational centers can contribute nonnegligibly at the same center. Indeed multiplying labels from each band by the fixed numerator of the opposite band center after clearing denominators puts them in one band. The argument for [repeated centers and finite masks](../narrow-cover/bands.md#2-repeated-centers) therefore applies. Distinct rational band centers still give disjoint bands for all large $`N`$.

For the mixed comparison at two sparse positions and one selected full layer, these are precisely the changes in [the centered comparison and complement argument](../narrow-cover/mixed.md#1-a-full-layer-and-a-selection). Theorem 3 gives the required upper bound for each selection at bounded cutoffs. A sparse list has $`o(N)`$ labels in exact ratio with the layer by its $`O(N)`$ pair-sum bound, giving the same negligible coincidence probability across these two kinds of lists. The full box has the product law against the sparse pair by conditional means. Taking the complement gives equality on each selection in the limiting law.

In [the recovery of arbitrary intervals](../narrow-cover/mixed.md#2-recovering-arbitrary-intervals) a time shift by $`\sigma/(NM)`$ now changes the scaled errors by $`\sigma u_i+O_\sigma(R/N)`$ in each position. The total boundary probability is $`O_\sigma(R/N)=o(1)`$. Thus translation along the limiting direction and all the reflection arguments remain valid. The fixed dilations implementing [numerator tests](../narrow-cover/mixed.md#3-numerator-tests-and-elections) preserve the wider-band property.

Consequently [the exhaustion and limiting argument](../narrow-cover/cover.md#3-mixed-moments-and-passage-to-the-limit) gives the same exact unconditional mixed identity. The estimates on omitted labels there use only their number and a fixed enclosing window. For the sparse third moment, apply Theorem 3 to $`W\cap\mathcal B_C(M,R)`$ with the original winning masks and centered shortened intervals, and use the same pair cap for the omitted labels. These give both inputs of [the shortened interval criterion](../raw-common/README.md#1-criterion). It gives (1) for $`V`$ in place of $`U`$.

## 2. The last restriction and positive exponent

For fixed $`C,L`$ any grid $`g[LN]`$ contains only $`O_{C,L}(1+R)`$ labels of $`\mathcal B_C(M,R)`$. Indeed if the intersection is nonempty then $`M/g\le 2CLN`$ eventually, and each band has length $`2MR/N`$. This count is $`o(N)`$. Hence $`B`$ meets every such grid in $`o_L(N)`$ labels uniformly at fixed $`L`$ by its approximation property. For any $`H_N\to\infty`$ choose $`H'_N\le H_N`$ tending to infinity sufficiently slowly to make this true at $`L=H'_N`$. Apply the grid conclusion for $`V`$ with $`H'_N`$ and remove the remaining labels of $`B`$ at cost $`o(1)`$ by the union bound. This proves Theorem 2.

If Theorem 1 fails for some fixed $`C`$, take growing $`N`$ with $`p_N(V)<1/j`$ and $`V\subset\mathcal B_C(M,N^{1/j})`$ for successive integers $`j\to\infty`$. These lists meet Theorem 2 with $`U`$ empty and $`R=N^{o(1)}`$, contradicting (1). This proves Theorem 1.
