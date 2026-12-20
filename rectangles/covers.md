# The cost of covering the rows

[Main results and proof index](README.md)

## 1. Distinct denominators at a bin

Use the first bullet of [the graph hypotheses](../path-repetitions/README.md#2-the-graph), so each row $`x`$ has $`\asymp_*\ell`$ distinct prime labels $`p`$ with $`px`$ in a chosen bin modulo one. We use $`1/4\le\beta\le.34`$, $`2\le k\le3.1`$, $`0\le t\le1/8`$. For $`t=0`$ retain the assignment hypothesis there.

**Lemma 2.** For fixed $`\epsilon>0`$ we cannot cover $`\gtrsim K`$ rows by a family $`(d,U)`$ of total cost

```math
\sum dU\le K P^{(1-\beta)/2-\epsilon}. \tag{1}
```

Here $`d`$ is a positive integer and $`U\ge1`$. This item covers the arcs of radius $`U/X`$ around **all** fractions of denominator $`d`$.

Suppose otherwise. Assign one fraction and bound to each of the covered rows. Reduce the fraction, replacing $`d`$ by its reduced denominator. This enlarges the family cost by at most subpower factors by the divisor bound. With $`x\in[0,1)`$ take a real lift $`a/d`$ of the fraction. Decrease the radius parameter to $`\max(1,X|x-a/d|)`$ for the purpose of grouping rows. Keep dyadic scales $`D,V\ge1`$ with

```math
d\asymp D,\qquad \max(1,X|x-a/d|)\asymp V
```

on $`\gtrsim K`$ rows. With $`W=D V`$ and $`n`$ distinct remaining denominators we have $`nW\lesssim K P^{(1-\beta)/2-\epsilon}`$. In particular $`W/Y`$ saves a power. Omit labels dividing the denominator, costing boundedly many per row.

At each incident bin center $`y`$ we have a reduced fraction $`b/d`$ with

```math
|y-b/d|\lesssim V/Y,\qquad b\equiv p a\bmod d.
```

Here and throughout we take consistent real lifts, including at the cut of the circle. The fraction is unique for its denominator since $`W/Y`$ saves a power. Its value fixes the integer branch of $`p x-y`$ modulo $`p`$ since $`p\nmid d`$. Thus a given denominator accounts for $`\lesssim P`$ edges at this bin, by the spacing at resolution $`X`$ applied at each prime and branch.

Two distinct denominators $`d,e`$ occur together at $`\lesssim W^2/Y`$ bins. Indeed the two fractions $`b/d,c/e`$ satisfy

```math
0< |be-cd|\lesssim D^2 V/Y.
```

A fixed nonzero multiple of $`(d,e)`$ has $`O((d,e))`$ representations of this form since $`b,c=O(D)`$. Each pair of fractions lies at distance $`\lesssim V/Y`$ from at most $`\lesssim V`$ bins. This proves the estimate, so the number of pairs of distinct denominator groups summed over bins is at most

```math
\lesssim n^2 W^2/Y\lesssim K P^{-2\epsilon}. \tag{2}
```

At bins with at least two denominators we can bound the total edge count there by $`P`$ times (2), up to subpowers. More precisely, the total number of groups there is also at most

```math
\lesssim \sqrt{R K P^{-2\epsilon}}
  \lesssim K P^{-t-\epsilon}
```

by Cauchy and (2). Thus these bins contribute a negligible part of the $`\gtrsim K\ell`$ edges. At the remaining bins all the edges together number $`\lesssim RP`$. This is already impossible when $`t>0`$.

## 2. Four labels at one denominator

Take $`t=0`$. Keep bins with a unique denominator in this count and prune rows and bins of too small degree to obtain degrees $`\asymp_* P`$ on both sides. Indeed both sides have $`\lesssim K`$ vertices with $`\gtrsim K P`$ edges and the degree upper bounds are $`\lesssim P`$. All positive degrees in each separate denominator now have this same size since edges preserve the denominator.

Fix one $`d`$ with $`m_d`$ surviving rows. Take four-step paths from rows to rows with four distinct labels. There are $`\gtrsim m_d P^4`$ by the degrees and the subpower multiplicity at fixed label. At fixed row endpoints $`x,x'`$ use their assigned fractions and put $`u=X(x-a/d), u'=X(x'-a'/d)`$. There are coprime products $`A,B`$ of two labels each with

```math
A a-B a'\equiv 0\bmod d,\qquad |A u-B u'|\lesssim P^2.
```

In fact the four equations between the assigned values are exact modulo one by the bin identities. For residuals the equations are $`p u=P Y(y-b/d)+O(P^{1+o(1)})`$ on the edges. Eliminate the two bin residuals and the middle row residual to get the bound.

The congruence gives a lattice of index $`d`$, and the strip within the square of side $`\lesssim P^2`$ has area $`\lesssim P^4/V`$ using $`|u|\asymp_* V`$ at positive exponent and the whole square otherwise. At rank two triangulate the integral points in this region, counting triangles of area at least $`d/2`$. At lower rank use coprimality, taking the full centered region including the origin. Thus there are $`\lesssim1+P^4/W\lesssim P^4/W`$ pairs since $`k+(1-\beta)/2<4`$. Each pair gives subpower many paths by factoring $`A,B`$ and using the fixed-label bounds at both sides. Comparing the counts gives $`m_d\gtrsim W`$ uniformly.

Summing over the surviving denominators shows that their common-radius family at width $`O(V)/X`$ has cost $`\lesssim K`$. This contradicts the assignment bound, proving Lemma 2.

## 3. Absorbing a small positive exponent

For $`t>0`$ we can first remove rows until the assignment ratio is $`\lesssim P^{-.1}`$ while losing a negligible fraction. Indeed every violation at the original scales $`X,K`$ gives a family of cost $`\lesssim K P^{.1}`$ covering at least $`K P^{-.1}`$ remaining rows. Delete those covered rows and repeat. There are $`\lesssim P^{.1}`$ steps by disjointness. The union of the families has cost $`\lesssim K P^{.2}`$ and hence could not have covered $`\gtrsim K`$ rows by (1).

Consequently, on taking a diagonal limit from graphs with $`t>0`$ tending to zero, we can retain the assignment hypothesis with a fixed exponent when applying the result at $`t=0`$. We can use all pairs of distinct labels in the limiting graph.
