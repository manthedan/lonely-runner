# Identifying the two recurrent lists

[Statement](README.md) · [Model](model.md) · [Reconstruction](recovery.md)

## 1. The unchanged coordinates

Almost surely every nonzero lattice vector has nonzero real physical coordinate, nonzero real hidden coordinate and nonzero $`2`$-adic physical coordinate. This follows from [(3)](model.md#1-the-lattice) on an exhaustion. Every one of the four cosets has infinitely many retained points in each enlarged physical cell $`(n!)^{-1}K`$. Indeed such a cell is preserved under the finite map. In the original coordinates first translate a representative by a lattice vector so that both finite coordinates are integral. This is possible by density of rational rows in $`F^2`$. The integer rows then preserve integrality, and their real hidden coordinates are dense in the line since there is no nonzero integer relation on the hidden column. Thus infinitely many meet the open strip (4).

The real differences within $`A`$ and within $`C`$ in any such cell are drawn from the countable list of real physical coordinates of lattice vectors. We can retain $`\Gamma`$ as extra data invariant under translations. Indeed the translation proof in [the model](model.md#3-symmetries) preserved this lattice, so the joint law of observed process and lattice is stationary. Hence in almost every real translation component of this extension the countable list is fixed. Every difference in the list that is actually observed has positive displacement rate almost surely. A given difference of rate zero has no occurrences, by the first moment of its count in a unit interval of initial times and countable translates of that interval. This proves real recurrence for all these points. Components of the extension project to components, so the conclusion holds in the process without the lattice or the four designations.

Similarly the finite differences within $`B`$ and within $`C`$ are drawn from the countable list of finite physical coordinates of lattice vectors. Use components for translations of $`F`$ and both times in $`[-m,m)`$ for positive integers $`m`$. A difference of zero rate there has no occurrences, using countably many translates of $`K`$ for the initial finite label. This proves the corresponding finite recurrence.

## 2. No other recurrences

Before the changes of coordinates, all real physical coordinates of the retained points are nonzero and distinct almost surely, and likewise their $`2`$-adic physical coordinates. Use the first and pair measures before either map. Condition on the cosets. Any given finite set of real inputs changed by $`J`$ has outputs with joint density by [the construction](maps.md#1-on-the-line). Thus no ordered pair involving a point of $`B`$ or $`D`$ has the same real difference as a different ordered pair. In detail a proposed equality using these inputs with a nonzero coefficient has probability zero. If they cancel, one changed point occurs on both sides in the same role and the other two points are unchanged, so equality forces the same pair by distinctness. Use countable exhaustion. For the finite differences involving a point of $`A`$ or $`D`$ the same reasoning works already in the $`2`$-adic coordinate.

In a stationary ergodic component every displacement of positive rate is seen infinitely often almost surely. Indeed the event of any occurrence is invariant with positive probability. A finite nonempty list of occurrences would give a stationary finite nonempty list of first locations, impossible since choosing one uniformly gives a translation invariant probability on the noncompact group. This argument applies simultaneously to all atoms in the component, since there are countably many in the relevant displacement measures. It applies on the real line and on $`F`$, using the windows in §1.

Thus $`Y_R=A\cup C`$ and $`Y_F=B\cup C`$. The lists are disjoint except for the specified common part because the full process is simple. This proves the recurrence assertions in Theorem 1.

## 3. No coverage assertion

Fix a finite radius $`R>0`$. On an event of positive probability for the random line map, all its outputs in $`[-R,R]`$ come from a fixed $`[-M,M]`$ with $`M\ge R`$, up to null sets. Indeed the output interval lies in one coarse cell almost surely and this has bounded inverse image. Also the finite map preserves $`K`$. Put $`W=\max_i w_i`$. A point covering zero in the ordinary cell therefore requires a coset representative with both finite coordinates integral in the original model and both real coordinates in

```math
[-M,M]\times[-W,W].
```

For each translate, after requiring both finite coordinates integral, the real pair ranges over a uniform translate of $`\mathbb Z^2 g_\infty`$. This follows from the representative reduction in §1 and invariance under real translations in both coordinates.

Take an integer $`J_0`$ greater than four times the area of the preceding box enlarged by one on each side. There is positive probability that the real lattice has a nonzero vector of sup norm less than $`1/J_0`$ by full support of Haar measure. If a translate meets the box it has at least $`J_0`$ points in the enlarged box, by adding successive multiples of the short vector. On this lattice event, conditional on the maps and lattice the chance of such a meeting for any of the four translates is less than one, by the expected counts and the union bound. The two positive probability events are independent. This proves failure of almost sure coverage at the chosen radius.
