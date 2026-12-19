# Using the short vectors in the covering problem

[Statement and proof index](README.md)

## 1. A single marked component

Take one planar color of rate $`c>0`$, in a component with $`\nu([0,\delta])<\zeta<1/2`$. Use the [subgroup and body](drift.md#2-the-shape-and-the-subgroup) $`D,B`$ associated to this threshold, with rank $`n`$ and volume ratio

```math
M=\frac{\operatorname{vol}_{n-1}(B)}
{\operatorname{covol}_n\{(L(v),P(v)):v\in D\}}.
```

For an integer $`J\ge1`$, suppose there is a nonzero $`h\in D`$ satisfying

```math
|L(h)|<1/J,\qquad P(h)\in B/J. \tag{1}
```

Fix $`R\ge1`$ with all interval radii $`1/x\le R`$. We claim that the probability in this component that the color covers time zero is at most

```math
\frac{2(R+1)(n+2)^{n-1}M}{J}
  +4Rc\zeta. \tag{2}
```

Take the $`N_T`$ points of the color in $`[0,T]`$. If $`N_T>0`$, choose a reference among them minimizing the number of exceptions, meaning the points whose displacement from that reference lies outside $`H_\delta`$. The expected number of exceptions has upper limit at most $`2c\zeta`$ after division by $`T`$. Indeed for $`N_T\ge cT/2`$ the minimum is bounded by the total number of exceptional ordered pairs times $`2/(cT)`$, and we use [the triangular estimate](support.md#1-a-limiting-distribution-preserved-by-projection). For smaller counts the cost is at most $`cT/2`$ on an event of probability tending to zero by mean-square ergodicity. The empty sample has cost zero.

The remaining points have displacements in $`D`$, with hidden coordinate in $`B`$. Pick a maximal subfamily separated in real time by at least one. Shift its displacements by $`j h`$ for $`1\le j\le J`$. All the resulting lattice vectors are distinct, by (1) and $`h\ne0`$. They have real coordinate in an interval of length at most $`T+2`$ and hidden coordinate in $`2B`$.

The number of such vectors is at most

```math
(T+O_\xi(1))(n+2)^{n-1}M. \tag{3}
```

Indeed choose $`n`$ linearly independent vectors from $`H_\delta`$, generating a subgroup of finite index in $`D`$. In each coset of this subgroup take the disjoint fundamental cells from this basis at the lattice points being counted. Their union enlarges the real interval by a fixed additive length, while all hidden coordinates are in $`(n+2)B`$ by convexity, symmetry and the choice of the vectors. Divide the volume by the covolume of this subgroup and sum over the cosets, giving (3). No uniform bound on the additive error across components is needed.

By maximality the nonexceptional points cover length at most $`2(R+1)`$ times the size of the separated subfamily. Bound its size by (3) divided by $`J`$. Add at most $`2R`$ per exception. Intervals from points outside the counting window can cover at most $`2R`$ of that window. Taking expectations, dividing by $`T`$ and letting $`T`$ go to infinity gives (2) by stationarity.


## 2. Several planar colors

Suppose the sum of the weights of planar classes exceeds $`m-1`$ on an event of positive probability. By countable choices there are $`b,\eta`$ as in [the tuple marking](classes.md#1-marking-a-tuple) and $`\epsilon>0`$ so that, on an event of positive marked probability, all selected classes are planar and their combined weight exceeds $`m-1+\epsilon`$. Condition on the speed rates as there, choosing a tuple of rates with this strict inequality and with the planar event still of positive probability. Write $`c_i`$ for the selected point rates and $`w_i=\int(2/x)\,\beta_i(dx)`$ for their weights.

Take $`\zeta>0`$ small enough that $`\zeta<1/2`$ and $`4R\zeta\sum_i c_i<\epsilon/4`$. By [the limiting distributions](support.md#1-a-limiting-distribution-preserved-by-projection), choose a common $`\delta>0`$ sufficiently small that all colors are planar and have $`\nu_i([0,\delta])<\zeta`$ on a set of components of positive probability. Restrict to this set. Planarity is preserved by the [direction-space criterion](drift.md#1-when-a-plane-carries-positive-density) and preservation of the direction, and the other restrictions are preserved as well.

For each color the parameters $`M,n`$ in §1 and $`b_0`$ of [the rank-two normalization](drift.md#3-restriction-to-the-direction-space) are finite, positive and preserved. Impose a common finite upper bound $`A\ge1`$ on $`M,n,1/b_0`$ with positive probability, and take the normalized restriction. We are restricting the law of the components here. All the component conclusions still apply, and we need no pair law for the mixture after this last restriction.

Choose $`J`$ so large that the sum over colors of the first terms in (2) is less than $`\epsilon/4`$ uniformly under this restriction. Use the [joint lattice construction](lattices.md#3-transformation-of-the-lattice) and the [simultaneous short vectors](joining.md) with $`\tau=1/(AJ)`$. With positive probability every color has a vector as in (1). Indeed integrality in both finite coordinates means the vector comes from the group's $`D_U`$ by [the module identity](lattices.md#2-recovering-the-second-finite-coordinate). Its real second coordinate has absolute value below $`b_0/J`$, so its hidden projection is in $`B/J`$ by the definition of $`b_0`$. The physical real coordinate has absolute value below $`1/J`$.

In a component with all these vectors the selected colors together cover time zero with probability at most $`\epsilon/2`$ by (2) and the union bound. The unselected points have expected number of intervals over zero equal to $`m-\sum_i w_i<1-\epsilon`$ by their component first intensity. This contradicts coverage. It suffices that ordinary coverage holds almost surely before marking, as is the case under the [stated assumptions](README.md#1-setting).
