# From a common box to the configurations in the descent

[Main theorem](README.md)

We prove [the exterior comparison (1)](../relative-grid/exterior.md) in its positive-power range with the new height bound. Take $`P=N^{\omega+o(1)}`$, $`\omega>0`$, and actual labels at most $`N^{1+\alpha_0}`$ as in [Exterior Scores](../exterior-scores/README.md#1-the-estimate). We use this comparison for three winner positions from one sparse list. We keep all its hypotheses except the old bounds on the sizes of $`P`$ and of the actual labels. Throughout, subpower refers equivalently to base $`P`$ or $`N`$.

Use [the coordinate change](../relative-grid/exterior.md#2-changing-coordinates) to the actual labels, splitting the products by denominator layer when needed. In particular the rank-two exclusion in case 1 passes to the actual labels, the assigned boxes in case 2 may have all steps multiplied by the common $`G`$, and the aligned translates in case 4 can use the step of the corresponding grid piece. Each such latter change costs a subpower in lengths, number of pieces and the coefficients in the forbidden relation. Indeed the ratio between $`Gb`$ and a class piece step has subpower numerator and denominator. All the positive gaps in that section can be decreased by fixed factors. Initially assume subpower counts and volume losses in case 2.

[Exterior Scores](../exterior-scores/README.md#1-the-estimate) gives the required comparison at once in case 1 and when there are at least two grid positions. Its pair gap follows from $`H_{ij}>NP^\lambda`$. The winner masks are nonincreasing under divisibility, and the pair cap and the square of the enclosing winner count give uniform integrability.

It remains to rule out a common box in cases 2–4 with at least two ordinary positions. If no fixed exponent worked for that exclusion, passage to a subsequence and selection of one product at each stage would give a centered integral box of rank at most two and volume $`\le N^{1+o(1)}`$ containing at least $`N^{1-o(1)}`$ labels from **each** of the three positions. We work on this sequence.

## 1. Three elementary observations

Write $`u x=u_1x_1+u_2x_2`$ with $`|x_i|\le M_i`$, and use [the normalized norms and compatibility definition](../relative-exterior/README.md#1-allowed-configurations). A box holding $`N^{1-o(1)}`$ distinct labels of an ordinary list must have two positive lengths. It is injective on its $`N^\delta`$ dilate for sufficiently small fixed $`\delta>0`$. Indeed a nonzero kernel vector in the doubled dilate gives

```math
|u_1|/(u_1,u_2)\le 2N^\delta M_2,\qquad
|u_2|/(u_1,u_2)\le 2N^\delta M_1
```

by the primitive kernel direction. Hence all positive values are on a grid of length $`N^{1+\delta+o(1)}`$, which is excluded. The case of a zero step or zero length already gives such a grid.

Suppose a set of $`N^{1-o(1)}`$ distinct values in such a box belongs to an ordinary position. Its chosen integer indices span a plane. Otherwise they are integral multiples of one primitive vector with coefficient at most $`\max M_i`$, again a grid. Two of these indices have absolute determinant at least $`N^{1-o(1)}`$, and the subgroup they generate **together with all the other indices** has index $`N^{o(1)}`$ in $`\mathbb Z^2`$. For details, triangulate the convex hull of the indices, their negatives and zero using every point as a vertex. There are at least a constant times the number of points in triangles, each of area at least half the subgroup index. The hull has area $`O(M_1M_2)`$. Also the whole hull has area at most four times the largest absolute determinant, by expressing all the points in a pair realizing it. These arguments about determinants and index only need the spanning condition and the size bounds.

Finally, suppose two such boxes, each with the stated injectivity, have $`N^{1-o(1)}`$ distinct matching values at index pairs $`(x,y)`$ with both projections spanning. The matching pairs span exactly two dimensions. Indeed include zero and negatives, and let $`r`$ be their rank. The $`R`$-fold sums of these pairs, for $`R=\lfloor N^{\delta/2}\rfloor`$, contain at least $`\gg R^r N^{1-o(1)}`$ distinct points. Triangulate their original convex hull in its span, using all points as vertices. Each full simplex gives $`\binom{R-1}r`$ sums from positive integer coefficients totaling $`R`$, disjoint between simplices by relative interiors. Every vertex lies in some full simplex. On the other hand the sums project injectively to the first two coordinates since the values agree and the second box is injective at this scale. This allows only $`O(R^2 N^{1+o(1)})`$ points. Thus $`r=2`$.

It follows that the pairs are the graph of an invertible rational map $`x=Ay`$ on their second projection. The two step rows satisfy $`u'=u A`$. The norms of the map and its inverse are subpower by Cramer's rule on a pair of large determinant in the source of each map, normalizing by the respective lengths. Their denominators are subpower too, since each map takes an index-$`N^{o(1)}`$ subgroup to integral vectors. This proves compatibility at subpower distortion.

## 2. The incompatible pair

In case 2 match the common box against each of the two assigned boxes separately. Keep one common subpower denominator $`d`$ among the assigned representations in each match. This retains $`N^{1-o(1)}`$ labels. Multiply those labels and the common step row by $`d`$ and enlarge the assigned bounds by a subpower to make the matches integral. The scaled labels still obey the ordinary grid exclusion at a smaller exponent. Thus both boxes and both projections satisfy §1. The maps back to the unscaled common box cost only a further factor $`d`$ in norms and denominators. Composition gives subpower compatibility between the assigned boxes. Removing any common multiplication of their steps preserves that compatibility. This contradicts the fixed incompatibility gap.

For the fixed-tolerance assertion of case 2, if arbitrarily small fixed positive exponents in the counts and volumes failed at one tolerance, select a sequence with those exponents tending to zero and discrepancy bounded below. All other fixed gaps stay fixed. The preceding proof then applies with subpower counts and volume losses, a contradiction. This argument uses the comparison for the whole family of disjoint products at once.

## 3. One grid and two ordinary positions

Let the grid have step $`b`$ and length $`N^{1+o(1)}`$. Consider the indices in the common box of the $`N^{1-o(1)}`$ values from this grid. If they span a plane, the row $`u/b`$ is integral on their generated subgroup. By §1 its denominator is subpower. Its values at a pair of indices with large determinant are bounded by $`N^{1+o(1)}`$, so Cramer's rule bounds it by $`N^{1+o(1)}`$ everywhere in the box. Clearing the denominator puts every positive value on one short grid, impossible for the ordinary positions. More explicitly, if $`d u/b`$ is integral, the new step can be $`b/(b,d)`$.

Otherwise the indices are multiples of a primitive direction. At least one length is $`N^{1-o(1)}`$, so the other is subpower. The direction must run along the long axis since it allows $`N^{1-o(1)}`$ different multiples. Denote the long step by $`c`$ and the other by $`a`$. The reduced numerator and denominator of $`c/b`$ are subpower. Indeed $`c k=b n`$ for $`N^{1-o(1)}`$ different pairs with $`|k|,|n|\le N^{1+o(1)}`$. Consequently all box values lie on subpower many translates at step $`b`$ of length $`N^{1+o(1)}`$, by fixing the short coordinate and splitting the long one into residue classes. This contradicts any required translate exclusion, covering case 3 and the first alternative with one grid in case 4.

In the last alternative of case 4 let $`u_i^*`$ be the two prescribed translate origins. In each ordinary position take a matched value off the long axis. Such a value exists by the ordinary grid exclusion. Thus

```math
u_i^*=a y_i+c k_i+b l_i,\qquad
1\le |y_i|\le N^{o(1)},\quad
|k_i|,|l_i|\le N^{1+o(1)}.
```

Eliminating $`a`$ and clearing the denominator of $`c/b`$ gives the forbidden relation [in case 4](../relative-grid/exterior.md#1-the-configurations), with nonzero subpower coefficients at both origins and coefficient at most $`N^{1+o(1)}`$ in absolute value at $`b`$. This finishes the comparison.
