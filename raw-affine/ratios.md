# Weighted affine triples

[Main results and proof index](README.md)

Let $`X,Y,Z`$ be sets of at most $`N`$ reals each. Count triples of pairwise distinct values $`x\in X,y\in Y,z\in Z`$ with

```math
(x-y)/(z-y)=a/b,\qquad b>0,\qquad \gcd(a,b)=1.
```

The height $`h=\max(|a|,b,|b-a|)`$ is invariant under permuting the three values. For any such sets the reciprocal sum is $`\le N^{2+o(1)}`$. Indeed heights above $`N^2`$ cost at most $`N`$, and at each fixed $`y`$ use [the kernel estimate](trace.md#1-a-kernel-estimate) on the nonzero offsets $`x-y,z-y`$, with $`\ell^2`$ norms of the two indicator vectors at most $`\sqrt N`$.

We prove Theorem 1, that $`E_+(X)\le N^{3-\kappa}`$ implies a bound $`O_\kappa(N^{2-\delta})`$ for some $`\delta>0`$. Decrease $`\kappa`$ to lie in $`(0,1]`$ if necessary. Suppose to the contrary the sum is at least $`N^{2-o(1)}`$ along a sequence.

## 1. A height range and bounded paths

For any fixed ratio there are at most

```math
\sqrt N\,(E_+(X)E_+(Y))^{1/4}\le N^{2-\kappa/4}
```

triples. Apply Cauchy to the number of representations of $`az`$ by $`bx+(a-b)y`$, and bound the mixed energy by Cauchy on the two difference counts. Thus the total reciprocal weight with $`h<N^{\kappa/10}`$ is $`O(N^{2-\kappa/4+\kappa/10})`$, summing $`O(j)`$ coefficient pairs for each integer height $`j`$. Removing the tail $`h>N^2`$ as well gives a dyadic range

```math
N^{\kappa/10}/2\le H\le N^2,\qquad H\le h\le 2H
```

with at least $`H N^{2-o(1)}`$ triples.

Put $`\epsilon=\kappa/1000`$. Use the [divisor list lemma](trace.md#2-divisor-lists-at-starting-vertices) with this $`\epsilon`$ and $`C=3`$, writing $`\gamma`$ for its saving. Fix a large integer $`K`$ with $`3/K<\min(\epsilon,\gamma/2)`$.

At each $`y`$, make a bipartite graph on copies of $`X\setminus\{y\}`$ and $`Z\setminus\{y\}`$ using these triples. We can partition its vertices into clusters of radius at most $`K`$ retaining a fraction $`\ge N^{-3/K}/2`$ of edges inside clusters. In the current graph choose a nonisolated root and examine balls of radii $`0,\ldots,K`$, measuring their volumes by sums of current degrees. Volumes range between $`1`$ and $`2N^2`$, so at some step the factor of increase is at most $`N^{3/K}`$. Remove the larger ball as one cluster. At least half the smaller volume in edges is retained inside this cluster, and at most the larger volume in edges is removed. Iterate, assigning isolated vertices to singletons.

Normalize every nonzero offset $`u-y`$ in the cluster by the root offset. Write the result in lowest terms as $`A_{yu}/B_{yu}`$, $`B_{yu}>0`$, using the copy of $`u`$ in question. All entries have magnitude $`\le (2H)^K`$ since the normalized offset is the product of at most $`K`$ successive ratios or inverses. Thus each retained triple satisfies

```math
b\mid B_{yx}|A_{yz}|.
```

## 2. Divisibility after changing the anchor

Discard triples with $`\gcd(b,B_{yx})\ge N^\epsilon`$. To bound them **fix $`x`$**, and at the starting vertex $`u=x-y`$ use the list of divisors of $`B_{yx}`$ at least $`N^\epsilon`$. This is well defined because the copy of $`x`$ from $`X`$ is assigned once at each $`y`$. List sizes are subpower by the fixed $`K`$ and the divisor bound. The endpoint is $`v=z-x`$. The signed ratio

```math
u/v=a/(b-a)
```

is reduced up to an overall sign, with height between $`H/2`$ and $`2H`$. The discarded triples have a listed divisor dividing the sum of the reduced numerator and denominator. Two applications of the lemma and summation over $`x`$ give $`O(N^{2-\gamma}H)`$ discarded triples. The saving here was chosen independently of $`K`$.

There remain at least $`N^{2-2\epsilon}H`$ triples for large $`N`$. For each $`y,z`$ there are now at most $`N^{\epsilon+o(1)}`$ choices of $`b`$, since dividing it by $`\gcd(b,B_{yx})`$ leaves a divisor of $`|A_{yz}|`$. Use the indexed progressions

```math
P(y,z,b)=y+d[-2H,2H]_{\mathbb Z},\qquad d=|z-y|/b.
```

Both $`x`$ and $`z`$ belong. Count distinct indices even when progressions coincide. Those with fewer than $`N^{-4\epsilon}H`$ points of $`X`$ account for at most $`N^{2-3\epsilon+o(1)}H`$ triples. Each other index accounts for at most $`4H+1`$ triples. Thus there are at least $`N^{2-3\epsilon}`$ rich indices.

## 3. Short ratios inside the progressions

Set $`B=\lfloor N^{\kappa/20}\rfloor`$. Call an ordered pair of distinct points of $`X`$ good if another point of $`X`$ forms with it a triple of height at most $`B`$.

Each rich index contains at least $`N^{-8\epsilon-o(1)}H^2`$ good pairs. Work in integer coordinates. For each $`1\le q\le H/B`$ take all offsets of $`q[1,B]_{\mathbb Z}`$ meeting the coordinate range. There are $`O(H)`$ offsets and their summed occupation by the specified points of $`X`$ in the progression is at least $`BN^{-4\epsilon}H`$. Hence the sum of squared occupations is $`\gg B^2N^{-8\epsilon}H`$. Removing diagonals costs $`O(BH)`$, and offsets with fewer than three points cost $`O(H)`$ additional ordered pairs. Both costs are negligible. Sum over $`q`$. Each ordered pair occurs at most $`B N^{o(1)}`$ times, since $`q`$ must divide its coordinate difference and there are at most $`B`$ offsets for a given $`q`$. Three points in any of these offsets have height at most $`B`$, proving the claim.

## 4. Controlling repetitions

For each $`r\in X`$ let $`D_r`$ consist of all positive steps of rich indices containing $`r`$. For $`s\in X\setminus\{r\}`$ put

```math
L_{rs}=\#\{d\in D_r:s-r\in d[-4H,4H]_{\mathbb Z}\}.
```

Each step has another point of $`X`$ as witness, so $`|D_r|\le 8NH`$ and $`\sum_{s\ne r}L_{rs}\gg N^{-4\epsilon}H |D_r|`$. Two step ranges for $`d,e`$ intersect away from zero in at most $`8H/H(d/e)`$ points, with none for height above $`4H`$. The kernel estimate now gives

```math
\sum_{s\ne r}L_{rs}^2\le N^{o(1)}H|D_r|.
```

Cauchy implies $`H|D_r|\le N^{1+8\epsilon+o(1)}`$, and summing the squares over $`r`$ too gives at most $`N^{2+8\epsilon+o(1)}`$.

Each ordered pair $`r,s`$ belongs to $`O(H^2 L_{rs})`$ rich indices. With the step fixed, there are $`O(H)`$ choices for the coordinate of $`r`$ fixing $`y`$, and $`O(H)`$ choices for the signed coordinate of $`z`$ fixing both $`z`$ and $`b`$. This uses no membership of $`y,z`$ in $`X`$. The lower counts from §§2–3 yield

```math
\sum_{(r,s)\ {\mathrm{good}}}L_{rs}\ge N^{2-11\epsilon-o(1)}.
```

There must be at least $`N^{2-30\epsilon-o(1)}`$ good pairs by Cauchy. But the fixed-ratio estimate in §1 with all three sets $`X`$ gives $`O(B^2 N^{2-\kappa/2})`$ such pairs. This contradiction proves the theorem.
