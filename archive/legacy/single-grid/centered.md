# The centered moments after extracting the axes

[Main results and proof index](README.md)

## 1. The two assertions

Let W be a sparse list of $`O(N)`$ distinct positive integers at most $`N^{4/3+o(1)}`$, [free of a positive grid](classes.md). Elect the smallest label at each rational center in W or in a fixed containing list. Use its fraction of allowed numerators as before. Write $`X_q`$ for the number of winning hits from W at radius $`1/(qN)`$, $`q>0`$ fixed, and put $`w_N=2|W|/N`$. Write

```math
F_k(x)=(x)_2\min((x-2)_+,k),
```

where $`(x)_2=x(x-1)`$.

We prove both centered assertions of [the earlier aggregation theorem](../near-linear-grid/aggregation.md#1-statements).
For fixed positive integer k,

```math
\mathbb E F_k(X_q)\le w_N^3/q^3+o(1). \tag{1}
```

For $`|W|\le N`$, with the election inside W, along subsequences with $`w_N\to w`$ and $`\mathbb E X_1\to m`$, we also have for $`k\ge8`$

```math
\limsup_N\mathbb E F_k(X_1)
  \le w^3-6(m-1)_+(w-m). \tag{2}
```

## 2. Partitions

Use the score $`\min(1,k/(X_q-2))`$ on ordered triples of distinct winners at $`X_q\ge3`$, zero otherwise, with $`q=1`$ for (2). Its sum is the stated capped factorial and the pair cap is k. Use the [classes of W](classes.md#1-large-rational-classes) and the notation in [Products](products.md). Keep finitely many large classes $`A_i`$ at $`G_i`$ and the separated remainder D at a cost of deleting at most $`(\varepsilon+o(1))N`$ labels. Split D as there into grid labels B and ordinary labels O, and O into $`T_0,T_i`$ for the fixed steps, at cost at most a further $`2\varepsilon N`$ deletions.

All triples involving deleted labels cost $`O_k(\varepsilon)+o(1)`$ in (2), or $`O_{k,q}(\varepsilon)+o(1)`$ in (1), by the fixed cap and distinct-center bound. For (1) keep the original masks on the remaining list. For (2) elect again on that list. Indeed at each time if Y of the original winners survive then their aggregate contribution to triples among them is at most $`F_k(Y)`$. They remain winners after deletion, and $`F_k`$ is nondecreasing on nonnegative integers. Also the new mean differs from the old by $`O(\varepsilon)+o(1)`$ since the total count can only go down and the decrease is at most the deleted hits. The raw mean changes by at most the same order. It therefore suffices for (2) to work on this list with its own means, up to errors tending to zero with $`\varepsilon`$.

Within each $`T_i`$ with $`i>0`$ use [the plane decomposition](classes.md#3-the-planes-over-a-given-step), retaining finitely many parts $`W_{ij}`$ and a remainder $`R_{i,J_i}`$. Take the truncation indices $`J_i`$ sufficiently large that the sum of the remaining $`\beta_{i,J_i}`$ is at most $`\varepsilon`$, using the notation of Classes (3) for each extraction. Let

```math
O_0=T_0\sqcup\bigsqcup_i R_{i,J_i}.
```

Order the finitely many $`W_{ij}`$ by increasing j for each i, in any ordering across the axes, and put $`O_0`$ last. By Classes §3, for every chosen $`W_{ij}`$ its rational plane enlarged by any subpower meets the union of all **later** ordinary parts in $`o(N)`$ labels. This uses the translate exclusion for parts from different axes. In applying a result requiring convergence we pass to a common subsequence for the finitely many means.

## 3. Products outside a single plane

Except as specified below, the sum of scores on each ordered product among the $`A_i`$, B, $`W_{ij}`$ and $`O_0`$ costs at most the product of the three winning means of those parts in the upper limit. The masks remain global on the list under consideration. Allow also a total extra $`O_{q,k}(\varepsilon)`$ in the upper limit. The exceptions are

```math
W_{ij}^3,\qquad
W_{ij},W_{ij},A_i\text{ in every order},
  \qquad O_0^3. \tag{3}
```

Here repeated positions denote the corresponding ordered product.

To check the claim, first take any two labels from the same $`A_i`$ as positions. The product bound follows from [the mixed Poisson theorem](../poisson-rows/mixed.md#1-a-product-estimate) since both have the same diffuse denominator hypotheses. For all other products involving some $`A_i`$ or B the pair comparisons in [Products §1](products.md#1-the-arrangements) follow from Classes §1 and separation in measure on D. Split $`O_0`$ by its finitely many pieces. Products §1 gives the desired comparison unless one position is from $`A_i`$ and both others from its aligned list $`T_i`$. On these use [Classes §4](classes.md#4-pairs-of-aligned-pieces-against-one-axis). The only additional errors for each i arise when both positions are in its remainder $`R_{i,J_i}`$. Summing over the three placements and axes gives the stated total by the choice of $`J_i`$.

There remain triples from the ordinary list O alone. If the three labels are not in the same part among the $`W_{ij}`$ and $`O_0`$, the earliest of their parts is one of the $`W_{ij}`$. Take a second position from a later part. Use [the prescribed-part estimate](../near-linear-grid/aggregation.md#3-products-meeting-different-parts).

Indeed the earlier role is in its assigned centered box with subpower enlargement and individual subpower denominators. The later role meets every such enlargement in $`o(N)`$ labels by §2, so the extension for ordinary lists in that estimate applies. All three roles are sparse with ordinary grid exclusion. This proves the claim.

For (1), replace all the resulting winning means by their raw bounds. At the first two kinds of exceptional products in (3) use [the centered estimate on rational planes](../rational-planes/README.md#2-centered-estimate). This gives the product of raw means, since every such product uses two shifted positions in one plane and the remaining position is in the same plane. For $`O_0^3`$ use [the ordinary bound (1)](../near-linear-grid/aggregation.md#1-statements) with the same containing election. Indeed the score sum on this product is at most its own capped expression. Summing and taking $`\varepsilon`$ to zero gives (1).

## 4. Restoring the discarded hits

We verify the bounds on changes of election needed for (2). On each $`W_{ij}`$, each $`A_i`$ and $`O_0`$, the difference between its winning mean in the list of §2 and its mean in its own internal election tends to zero. This implies the same assertion upon internal election within $`W_{ij}\cup A_i`$ for either of those parts.

If speed v loses a center to a smaller competitor u, write $`u/v=a/b`$ in lowest terms. The numerator at v is divisible by $`b\mid v`$. Uniformly in v,

```math
\sum_{b\mid v,\ b>L}1/b\le \tau(v)/L=o(1)
```

with L sufficiently large subpower, since the labels are polynomially bounded. Losses with $`b>L`$ thus cost $`o(1)`$ in expected hits. For $`b\le L`$ the following cases suffice.

* If either v or u lies in $`A_i`$ and the other outside it, the outside label lies in [Exterior (1)](exterior.md#1-arrangements-involving-a-fixed-grid-class) at $`G_i`$ with subpower allowances. Its possible set has size $`o(N)`$ by Classes §1.
* If v belongs to O and u to B, v lies in one of subpower many grids of length $`N^{1+o(1)}`$. Indeed take each assigned grid of B and each pair $`a,b\le L`$, then impose integrality after multiplication by $`b/a`$. This gives $`o(N)`$ possibilities in O by its grid exclusion.
* Between two different ordinary parts, the label of the later part belongs to the earlier plane enlarged by subpower factors. Its possible set has size $`o(N)`$ by §2.

Such negligible sets cost $`o(1)`$ also when the competitor is the one in this set. In that case a lost internal winner gives a hit of the smaller competing label at its center, and distinct lost centers require distinct hits.

It now suffices to apply [the several-plane restoration bound](../axis-pairs/restoration.md#4-several-planes-and-axes). The groups are the axes $`A_i`$ with their respective parts $`W_{ij}`$. All the shifted and axis conditions hold by Classes §§1 and 3. The ordinary remaining part $`O_0`$ has the required upper limit on its own cube by [the ordinary bound (2)](../near-linear-grid/aggregation.md#1-statements) with local election if its mean is at least one, and by the ordinary bound (1) otherwise. The same domination by a local capped expression as in §2 justifies this use. B uses the winning product on its own cube, which also satisfies the optional bound. By §3 the remaining nonexceptional products have their winning product bound with total extra $`O_k(\varepsilon)`$. This error simply adds to the upper limit in the cited restoration bound. Taking $`\varepsilon`$ to zero with the changes of means in §2 gives (2).
