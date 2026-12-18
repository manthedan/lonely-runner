# Occupied lines and probability weights

[Main results and proof index](README.md)

We sharpen the [tail bounds](README.md#2-the-tail-bound) by using the mean after merging hits on each rational line. This is useful when a small set of lines carries many raw hits. For common windows we can also restrict to lines chosen by their conditional probabilities.

## 1. Occupied lines

In the finite setting of [the main theorem](README.md#1-hypotheses), write $`t_i`$ for the expected number of occupied lines in factor $`i`$, so $`t_i\le w_i`$. Call the following blocks of layers exceptional.

* In each factor of horizontal dimension two take the zero layer alone.
* In each factor of horizontal dimension one group the nonzero layers by their rational directions through zero. Use one block per direction.

Omit empty blocks. All columns on a line in a block have layers in that same block. Let $`t_D,w_D`$ be the mean number of occupied lines and the raw mean in block $`D`$. Write

```math
t=\sum_i t_i,\qquad
J=t^3+\sum_D(w_D^3-t_D^3)\le w^3.
```

The inequality follows by expanding cubes over the blocks and the remainder, since $`t_D\le w_D`$ and the same comparison holds in the remainder.

**Theorem.** The estimates (1)–(3) of [the main theorem](README.md#2-the-tail-bound) hold with

```math
\sum_i t_i^2\quad\text{in place of }\sum_i w_i^2,
  \qquad J\quad\text{in place of }w^3. \tag{1}
```

We may still take any subcollection as in the main theorem, since enlargement to all occupied lines only increases the left sides, including the sums on planes.

Choose one raw hit per occupied line, the one of least speed among the hits on that line. The choice does not require equal error windows. On a given line with positive labels, their order is the order of the positive proportionality ratios. Such statements are read on the integral frame charts with fixed columns and hence hold also in the limit.

At every candidate, approximate the representative test by excluding hits at finitely many fixed rational multiples $`a/b\in(0,1)`$ of its column, taken in lowest terms. To check for such a hit one tests the layer, divisibility of the horizontal index by $`b`$, horizontal selection at the new index and vertical divisibility $`b\mid n`$, and tests the candidate error $`z`$ against the new interval multiplied by $`b/a`$. This is valid because all original finite levels are recorded and the frame change is integral. As the rationals are exhausted these approximations decrease to the desired representative indicator. Indeed every competing column on that line has one of these ratios to the candidate, and compact chart restrictions involve only finitely many column choices. The needed horizontal bits and interval data can all be retained in a common extraction.

For a finite list use inclusion-exclusion. On the original raw window each intersection is specified by a horizontal mark, a fixed numerator congruence condition and an error interval allowed to depend on the horizontal index. Thus we have two product formulas.

* The ordered pair measure of distinct representatives within a factor in the real coordinates $`(x,z)`$ of [the projection argument](README.md#3-projecting-the-columns) equals the square of the representative intensity. Indeed these are the independent-column pairs with both representative tests imposed. Apply [the marked pair formula](../pair-incidence/positions.md#2-the-two-numerators) to the two separate finite expansions with extra real rectangle tests. Rounding variable intervals inwards and outwards on a fixed mesh and then decreasing the mesh gives the formula, as in the main proof.
* For any triple of layers outside a common exceptional block, the mean number of independent ordered triples of representatives is the product of the three individual means. Apply [the three-column formula](../three-marks/moments.md#3-arbitrary-index-tests) in the same way. Its dimension condition holds here. A factor using $`b`$ columns whose layers have rank $`s`$ must have $`b-s\le d`$. For three columns this fails precisely in the exceptional blocks, and with at most two columns the nonzero layer condition in dimension one suffices.

In both assertions we first use legal products of separate tests, then sum the expansions. They give the stated limits on taking longer lists of ratios, by domination by the integrable counts of independent raw pairs and triples in the bounding windows. The representative intensity in the first formula is dominated by the raw intensity and therefore still has the form (4) of the main theorem. It has mass $`t_i`$, giving the first improvement in (1). In the second formula use the [determinant-slice bound](../determinant-slices/README.md#1-setting) on the original centered raw tests for triples in a common exceptional block. This gives precisely the upper bound $`J`$ for independent triples, proving the other improvement.

## 2. Restricting by probabilities

Use now the common window $`[-1,1]`$ and the finite setting of [conditional probabilities of structural hits](../line-probabilities/finite.md#1-columns-and-occupied-lines). We need just the structural observations, without restrictions on a sparse list. For each line $`\ell`$ write $`B_\ell`$ for its occupancy indicator and $`p_\ell`$ for its conditional expectation given the observation $`\mathcal Z`$ there.

Take any Borel $`f:[0,1]\to[0,1]`$. Given the realization, retain each occupied line independently with probability $`f(p_\ell)`$. Denote the resulting count by $`T_f`$, and set

```math
L_f=\mathbb E[T_f\mid\mathcal Z]
  =\sum_\ell p_\ell f(p_\ell),\qquad
t_f=\mathbb E L_f.
```

For example take $`f=1_{[\alpha,1]}`$ for fixed $`0<\alpha<1`$. No extra randomization is needed in that case.

**Theorem.** The same strengthened estimates hold for this thinned count (and the bounds (1)–(2) of the main theorem also for its conditional average), with the $`t_i,t_D,t`$ of §1 replaced by their thinned means, retaining the original $`w_D`$. In particular

```math
\mathbb E[L_f(L_f-r)_+]\le \mathbb E[T_f(T_f-r)_+]
  \le\frac{\pi^2}{6r}t_f^2+\frac{w^3}{2(r-1)}
  \qquad(r\ge2). \tag{2}
```

Indeed each position in the independent pair and triple formulas uses a separate line, so include the weight $`f(p_\ell)`$ on each representative. For continuous $`f`$, the [winning column approximation](../line-probabilities/finite.md#2-applying-a-weight-to-a-winning-column) gives almost sure approximation at the candidates by uniformly bounded combinations of the same kind of tests as in §1. The uniform bound is on the combined test. The product formulas therefore follow as in §1, with exactly the same domination on the original raw windows. The conditional probability approximation uses the structural single-column laws alone.

For Borel $`f`$ approximate by continuous functions in $`[0,1]`$ converging almost everywhere for the finite measure $`A\mapsto\mathbb E\sum_\ell B_\ell 1_{\{p_\ell\in A\}}`$. They converge almost surely on all occupied lines. Domination by the same independent raw counts gives the formulas again. This proves the assertion.

## 3. The countable law

The bound (2) applies also to the [countable law after sorting](../line-probabilities/limit.md#2-sorting-the-probabilities). In this statement use the same $`f`$ for all lines and $`w`$ the full structural raw mean. Indeed give each sorted slot an independent uniform randomizer on $`[0,1]`$, independent of all data. For continuous $`f`$, the thinnings in any fixed number of slots converge jointly in law from the finite stages, since equality of the randomizer to the retention probability has probability zero. The remaining slots contribute vanishing first moment uniformly in the limit by the tail estimate there. Hence the thinned means converge and the thinned counts converge in distribution. The bound for these counts passes by truncating the nonnegative left side, before removing the truncation. For Borel $`f`$ approximate in the occupied-line measure as above. The same randomizers give almost sure convergence of the thinned counts because there are only finitely many occupied lines almost surely. Their means converge by domination by the integrable total count. Use Fatou again, then Jensen for the conditional average. This last argument requires no compatible indexing of lines by factor across the finite stages.
