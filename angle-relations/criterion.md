# A criterion using bounded relations

[Main results and proof index](README.md)

Use [the comparison without elections](angular-raw.md). In place of energy sparsity impose the condition

```math
\#\{(X_1,X_2,X_3):\text{pairwise distinct directions},
\ \sum a_i X_i=0\}=o(N^2) \tag{C}
```

for **each fixed** triple of nonzero integers $`a_i`$. Here and below we count one entry from each list. Then the same conclusion holds. Conversely, if (C) fails the comparison fails on some family of triples, even for unit weights and ordinary centered hits with $`K=1`$.

The converse is immediate. Fix coefficients violating (C), divided by their gcd. A fixed pair determines the third row, so scoring all simultaneous hits in the indicated family has cap one. Each triple has probability $`\gg_a N^{-2}`$ since the first two phases are independent and on a small enough box of side comparable to $`1/N`$ about zero at least one of the $`|a_3|`$ equally likely branches in the third phase also hits. This phase law holds in any dimension by the primitive kernel argument in [the level calculation](../angle-products/angular-masks.md#1-integer-levels). The independent charge over the family is $`O(N^{-1})`$.

For sufficiency we only need to replace the uses of energy sparsity in the proof. We use [the box lemma](box-density.md) at two steps. It rules out a common invertible rational linear change placing subsets from the three lists into the centered integer box of that lemma with $`M=O(N)`$ while keeping $`\gg N^3`$ triples in pairwise distinct directions. Indeed $`M\gg N`$, and some bounded coefficient tuple would occur $`\gg N^2`$ times, contradicting (C) by passage to a subsequence.

## 1. Central scores

Changing signs on fixed sublists preserves (C), since it only changes the signs of the coefficients. In the dimension reduction take the integer $`B`$ sufficiently large at each $`N`$ to preserve in both directions all relations with coefficients bounded by $`N`$, by the polynomial identity test. This gives (C) in the planar lists.

In the central reduction, the sum on triples with bounded normal height is negligible by (C) and the $`O_K(N^{-2})`$ bound for each pair. Thus we may require the least normal height on the remaining triples to tend to infinity arbitrarily slowly. Use [the central estimate](../central-unbounded/polynomial.md#1-statement) with the minimum-height hypothesis in place of energy sparsity. As before we can choose the one-dimensional restriction parameter arbitrarily large, so at this step $`D>N^5`$ suffices. The normal given by each triple's primitive planar relation remains an integer relation after restriction, and we may again preserve the coefficient tests through $`N`$ to exclude shorter ones. This completes the only change to [the first section](angular-raw.md#1-fourier-estimate-with-a-joint-mark).

## 2. Bounded denominators in the common ellipse

In [the spread case](angular-raw.md#3-triples-spread-over-many-directions), suppose $`D`$ is bounded. Multiply the rational map $`T`$ by a bounded common multiple of the denominators. Its images are integral and lie in an ellipse of the form $`\|Uq\|\le R'`$ with $`(R')^2\ll N`$, $`|\det U|=1`$. This ellipse contains two independent lattice vectors.

Take a shortest nonzero vector $`b`$ of $`U\mathbb Z^2`$. It is primitive. Choose a lattice basis $`(b,c)`$ with the projection of $`c`$ on $`b`$ of length at most $`\|b\|/2`$ in absolute value, by adding a multiple of $`b`$. Its perpendicular projection has length $`1/\|b\|`$, at least $`\sqrt3\|b\|/2`$ by minimality.

Each vector of length at most $`R'`$ has integral coordinates in this basis bounded by $`O(R'/\|b\|)`$ and $`O(R'\|b\|)`$ respectively. Each bound can be taken at least one by independence. The coordinate change from $`q`$ is unimodular since $`b,c`$ are a basis after applying $`U`$. This gives the forbidden integer box.

## 3. Bounded denominators along one direction

In [the shared-direction case](angular-raw.md#4-triples-sharing-a-direction), suppose $`D_2`$ is bounded, so $`A,D_1`$ are bounded as well. Fix both transverse values, hence $`a,b`$, both denominators $`s_1,s_2`$, and a sign while retaining $`\gg N^3`$ triples. In particular the two transverse values have ratio $`a/b`$ with $`a,b`$ bounded. We have

```math
a x_1-b x_2=\pm z_1 r_1/s_1,\qquad
w=z_2r_2/s_2,\qquad z_1/z_2=\alpha/\gamma
```

with $`\alpha,\gamma`$ bounded and $`r_1,r_2\ll N`$.

We can restrict to $`\gg N`$ first rows supporting $`\gg N^2`$ triples each. Some second row $`(x_2^*,v_2)`$ occurs with $`\gg N`$ of these first rows, since each first row has $`\gg N`$ second neighbors. Restrict to all triples on these first rows, keeping $`\gg N^3`$.

Apply the invertible rational map

```math
(x,v)\longmapsto
  \left(\frac{x-vx_2^*/v_2}{z_1},\frac{a v}{v_2}\right).
```

The second coordinate is $`b,a,0`$ in the three roles. The first on the first role is $`\pm r_1^*/(a s_1)`$ from the edge to the fixed second neighbor. For every other second neighbor the first coordinate is the corresponding signed difference of two $`r_1`$ values divided by $`b s_1`$, by subtracting edges. For the third role it equals $`\gamma r_2/(\alpha s_2)`$. Thus we can clear bounded denominators in the first coordinate to obtain integral rows in a box of side lengths $`O(N)`$ and $`O(1)`$. This too contradicts (C). All other steps apply unchanged.
