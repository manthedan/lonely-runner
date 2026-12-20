# Lines and the largest family

[Statements](README.md) · [Comparison](comparison.md)

## 1. On the original line

The value (1) travels unchanged with its three points. For translations, the reanchoring rule holds for almost every anchor, and the maps can be evaluated on all points by [Comparison §1](comparison.md#1-local-positions). For a fixed anchor, use composition by two generic translations differing by the required translation. In more detail at one place the difference of two values of the reanchored map agrees with the corresponding original difference at almost every pair of original inputs. This holds for almost every anchor jointly with the maps, and the conditional moments allow the inputs to be points. For almost every fixed anchor the system of differences thus transports almost surely. The set of translations with this property contains all differences of such anchors by invariance of probability. The other places leave the local chart fixed. Rational dilations scale all the differences and also preserve the ratio.

Given a prediction and an ordered pair, there is at most one third point satisfying it, since the images in even one local coordinate separate all the points. This is therefore a finite equivariant selection. By [Ratio Root, Palm §4](../ratio-root/palm.md#4-finite-normalized-selections-beyond-the-adelic-ratios) its ratio in the original coordinates must be an adèle. By [Finite Poles, Theorem 1](../finite-poles/README.md#1-statement) it lies on the original line. This argument uses the original pair law even for systems whose infinitely many local maps do not combine to a map of the adèles.

Conversely to analyze atoms, order the third points on that line using their original adèlic ratios. These ratios form a locally finite set by [Finite Poles, Corollary 2](../finite-poles/README.md#1-statement). Use successive compact shells and a fixed Borel order within each finite shell. For each index take the ratio (1) in the given system, using a cemetery symbol if absent. The result is an invariant Borel statistic at the pair. Thus in each conditional affine law, its conditional distribution given the two positions and marks depends only on those marks and the sign of the original real difference. This follows by the same [one-variable argument](../ratio-root/palm.md#3-conditional-law-and-rerooting) as for the original line.

An atom in the sense of Corollary 2 is an atom for some index. For both signs all these atoms admit a countable enumeration measurably in the marks and the invariant data. For instance encode the target space in $`[0,1]`$ and use quantiles at rational probabilities, retaining the values with positive mass in the prescribed range. Missing values can be filled with a fixed possible prediction. Thus each such success uses one prediction from a countable family. Apply Theorem 1 to these families to get Corollary 2.

## 2. Remembering the class

For each local map of an invertible system, take the approximate value $`J_v(1)`$. Almost surely it exists and is nonzero. Indeed reanchor at a typical $`a`$. Both $`a`$ and $`a+1`$ are then points of approximate continuity at which the values are distinct, by invertibility off a null set. Thus the reanchored map has a nonzero approximate value at one. The law is unchanged.

Consequently the tuple of local maps

```math
\left(J_v/J_v(1)\right)_{v\in S} \tag{4}
```

is a measurable code for the class, with conventions on the null event. We use the same space of maps modulo null sets as in [Fragments](fragments.md#2-random-functions-with-the-chart-symmetries). Equality of two codes is exactly the equivalence in Theorem 1. The code records the separate scalar classes. If two systems both come from changes on all of $`F`$ and agree in class at every finite place, the corresponding scalar tuple is an idèle. Indeed both maps take typical pairs of inputs to pairs with difference an idèle times the original difference by [Point Charts, Removal §2](../point-charts/removal.md#2-finite-coordinates).

## 3. Maximality

For positive integers $`n`$ exhaust $`G`$ by compact boxes $`D_n`$. In any candidate extension let $`\mathcal T`$ be the ordered triple list. Maximize

```math
\mathbb E\sum_{n\ge1}2^{-n}
  \frac{\#(\mathcal T\cap D_n^3)}{1+X(D_n)^3}
```

over all countable families and extensions. The quantity is at most one and every strict enlargement on an event of positive probability increases it. This choice avoids a third moment hypothesis.

Take extensions approaching the supremum and join them independently conditional on the original marked process. The joint transformations preserve the resulting law. For each fixed transformation this follows from uniqueness of conditional distributions, and the almost everywhere rules on maps persist by Fubini. Take all the extra marks together in their countable product. Earlier invariant data remain invariant. Thus the union itself comes from an allowed countable family and attains the supremum.

In this extension assign to each listed ordered triple the code of its first predicting system, using any fixed enumeration. This is unambiguous by Theorem 1. Take two copies conditionally independent given the original process. Their lists agree almost surely, since otherwise the union would improve the maximum. The codes agree by Theorem 1 on the joined law. Use a measurable enumeration of all triples downstairs and record a separate symbol for absence from the list. The two conditionally independent sequences of codes with these symbols agree almost surely, so the common conditional law is a point mass. Both the list and the assignments are therefore measurable on the original marked process.

Finally join any other extension in the same way. Its list must be contained in the maximizing list and any predicting system there has the same code at the triple. This proves Theorem 3.
