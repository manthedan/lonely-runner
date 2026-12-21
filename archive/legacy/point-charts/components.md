# Connected components and recurring displacements

[Statements](README.md) · [Volume](volume.md) · [Removal](removal.md)

## 1. Applying the theorem on a component

Attach one independent uniform label in $`[0,1]`$ to each connected component, keeping the label constant on the component. This preserves all the required symmetries. One can enumerate the points, use connectivity by finite paths and sample at the least index of each component. Conditionally the labeling law is independent of the enumeration. The labels of different components are almost surely distinct.

Condition on the joint affine-invariant field $`\mathcal I`$. The [conditional intensity calculation](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) applies to these extra marks. In almost every conditional law the positions with the enlarged marks have first intensity Haar times a fixed rate on marks, and ordered factorial pair intensity its square. The original mark rate is unchanged. For the component labels the product measure of equality off the atoms of their rate is zero. Counting pairs in a compact exhaustion shows that **every nonsingleton component has an atom for its label**. Its points have positive rate and the two required intensities including ordinary marks.

Enumerate the atoms measurably by their masses, breaking ties by the labels. For each atom sum differences along paths, well defined by the cycle hypothesis. Apply Theorem 1 to the corresponding points in this conditional law. Use the same expanding complementary boxes for every strictly positive rate. Convergence in probability on almost every component gives convergence in probability on the mixture, yielding measurable maps. For a missing index take the identity. Each resulting map is defined on the entire coordinate space. They have the symmetries required in [Reconstruction §3](reconstruction.md#3-the-conditional-intensities), so the first and pair intensities of the **full** process conditional on the maps are unchanged in each conditional law.

By (3) changing one coordinate of all points by any one of the resulting maps therefore gives a locally finite process with first intensity multiplied by $`C`$ and ordered factorial pair intensity by $`C^2`$, in the conditional law. The multiplier is a constant there since it is $`\mathcal I`$-measurable. This proves Theorem 2. We need no comparison across components between the choices of additive origin.

An extension by extra data does not affect the translation-component mean of an original observable. Indeed averages of its translates over increasing factorial subgroups in the finite case or increasing intervals on the line have the same limit upstairs as downstairs by the mean ergodic theorem, using truncation for integrable observations. We may also compute these means after conditioning on $`\mathcal I`$. First use bounded observations and $`L^2`$ convergence along a subsequence both globally and in almost every conditional law.

## 2. An identity for the rates

Call a map satisfying the symmetries in Theorem 1, invertible modulo null sets and with (3), a chart of volume factor $`C`$. For such a chart in a joint extension the new translations of $`U`$ preserve the probability and have the same invariant field as the original ones, by [Removal §1](removal.md#1-a-constant-volume-factor). Work as above conditionally on the affine-invariant data, so that $`C`$ is fixed. Denote the common $`U`$-invariant field by $`\mathcal H`$.

Take nonnegative weights $`f_{ij}`$ on ordered distinct pairs unchanged by reanchoring in $`U`$. We use restrictions to compact complementary windows, bounded original differences and Borel tests on $`J(u_j)-J(u_i)`$. We can include a restriction to connected pairs or edges between distinct points with a specified component label. For bounded sets $`A,B\subset U`$ of positive volume we have

```math
\frac{1}{|B|}\mathbb E\left[\sum_{i,j}1_B(J(u_i)) f_{ij}
  \ \middle|\ \mathcal H\right]
  =\frac C{|A|}\mathbb E\left[\sum_{i,j}1_A(u_i) f_{ij}
  \ \middle|\ \mathcal H\right]. \tag{10}
```

To see this insert into the second sum the integral of $`1_B(J(u_i)-J(a))`$ over $`a`$, equal to $`C|B|`$. Subtract $`a`$ in the input using stationarity. In the new sample the two indicators become $`1_A(u_i+a)`$ and $`1_B(J(u_i))`$. Integrating in $`a`$ gives the other expression. All operations are valid with an extra indicator in $`\mathcal H`$, proving (10).

Thus the displacement measures for a component agree up to a positive factor in the two coordinate systems. To test atoms of the full graph, one may work separately on the countably many labels, since the measure is their sum. Exhausting by the bounds on the original differences does not change the union of atom lists. Indeed the full measure is the increasing limit, and an atom of positive mass has positive mass at some finite stage. The output uses exactly the complementary windows of [Free Charts](../free-charts/README.md#1-charts).

Consequently each recurrent point in a graph belongs to the recurrent list for one of its component charts applied to all points. Conversely for any chart of positive volume factor use the complete graph with (2). This graph is allowed by the conditional first intensity and (3), and (10) gives precisely the chart recurrence list. These statements also hold for a countable family of graphs in one extension. The conditional calculations use only countably many windows and a countable generating ring of displacement tests to identify the measures. In particular they apply to their random atoms.
