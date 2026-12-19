# Second factorial moments off a subspace

[Main results and proof index](README.md)

Use [the notation of the theorem](README.md). In one list of additive energy $`o(N^3)`$ let $`C`$ be the number of hits on rows outside $`H`$, using a prescribed interval $`I_X\subseteq[-K,K]`$ per row and a zero-one election depending on its numerator gcd. At any center on a given line at most one row on that line may be elected. For centered intervals one can elect the widest interval in the primitive phase, breaking ties by any fixed order. Write $`m=\mathbb E C`$.

**Corollary.** For every $`N`$ large enough, $`\mathbb E[C\mid\mathcal H]=m`$ exactly. Moreover

```math
\left\|\mathbb E[C(C-1)\mid\mathcal H]-m^2\right\|_1=o(1).
\tag{2}
```

In particular $`\|\operatorname{Var}(C\mid\mathcal H)-m\|_1=o(1)`$. These conclusions allow arbitrary numbers of rows on each line, including one line carrying the entire list.

First, every primitive phase off $`H`$ is independent of $`\mathcal H`$ by the character criterion. This proves the first moment and shows that the contribution from pairs of different rows on the same line has constant conditional mean. The [main estimate](README.md#1-the-estimate) handles all other ordered pairs. We must check that the same-line contribution equals the sum of the corresponding products of means up to $`o(1)`$. The missing self-pair products total $`O_K(1/N)`$.

## 1. Reduction to one line

On one line, a pair of different rows with unequal contents costs $`O_K(1/N^2)`$ because the contributing centers must be distinct. Indeed at contents $`a,b`$ the signed distances of all pairs of centers come in a grid of mesh $`1/\operatorname{lcm}(a,b)`$ with multiplicity $`\gcd(a,b)`$. The overlap has size $`O_K(1/(N\max(a,b)))`$ and requires distance $`O_K(1/(N\min(a,b)))`$. Excluding zero distance gives the bound by counting nonzero grid points. Rows of equal content on the same line have disjoint elected centers with no overlap for large $`N`$.

Thus all lines with at most $`\epsilon N`$ rows contribute a total of $`O_K(\epsilon)`$, and their corresponding products of means have the same bound. It suffices to treat any sequence of single lines and then sum over the at most $`1/\epsilon`$ larger lines before sending $`\epsilon`$ to zero.

## 2. The one-line estimate

Orient all rows positively, reflecting their intervals where necessary. A positive content can occur at most twice. For fixed $`\delta>0`$ discard rows with elected fraction below $`\delta`$, keeping all other elections unchanged. Their total mean is $`O_K(\delta)`$. Their squared $`L^2`$ norm as a hit count is also $`O_K(\delta)`$ by the [square-sum estimate](../wide-grids/README.md#1-a-square-sum-estimate), since the enclosing intervals are centered at disjoint sets of rational points and have total length $`O_K(\delta)`$, counting each interval separately. The full count has bounded second moment by the same argument. Cauchy therefore bounds the discarded contribution by $`O_K(\sqrt\delta)`$.

The remaining set $`U`$ of distinct contents satisfies

```math
\#\{(a,b)\in U^2:\max(a,b)/\gcd(a,b)\le LN\}=o_L(N^2)
```

for every fixed $`L`$. Indeed apply [the dense-edge dichotomy](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to any positive proportion of such pairs. The retained-mass bound there applies to any disjoint sets of selected centers, taking unit radius parameter. One can choose one row at each retained content, so the retained mass on any positive fraction of these vertices is bounded below. The alternative puts $`\gg N`$ contents in $`g[AN]`$ for some integer $`g>0`$ and fixed $`A`$. A positive fraction have the same original orientation and hence only $`O_A(N)`$ possible sums. By Cauchy this contradicts the energy hypothesis.

Now apply [the marked pair estimate (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) on $`U`$, separating the original signs in the two slots. Use the overlap kernel of the two intervals on the line, on each side of zero separately. At displacement scale $`2/(N\min(a,b))`$, divided by $`2/(N\max(a,b))`$, the kernel has bounded support, height and variation depending only on $`K`$. Its unscaled integral over both signs is the product of the lengths. Thus (6) gives the sum of the independent products for distinct centers, up to $`o_K(1)`$ for each fixed $`\delta`$. Terms of coincident centers are absent from the actual contribution, and products with repeated content total $`O_K(1/N)`$. Sending $`\delta\downarrow0`$ proves (2).
