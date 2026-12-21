# Suppressing both lists in a window

[Results](README.md) · [Short vectors](groups.md)

We apply Theorem 3 to prove Theorem 1. We give the order of observation and restriction since the two lists can be dependent.

## 1. Common choices

Begin with the positive invariant event in Theorem 1. Fix $`\epsilon>0`$. Since the rate sums are finite and each summand in the forecasts is at most the point rate times $`|I|`$, we can keep fixed finite initial lists with combined omitted contribution below $`\epsilon`$ on a further positive event. Use the rate bound for this cut, invariant by [the component formulas](../residue-phases/components.md). Fix the positive indices, their dimensions, positive lower rate bounds and the pattern of blocks within each family, also by invariant restrictions. We use one representative per block present in each family.

Choose a common $`\tau=1/n`$ with

```math
|I|\sum_i b_i(\tau)<\epsilon
```

on a further positive invariant event. This is by monotone convergence, using both finite lists together, with any overlap counted in each list. It suffices to make the sum of the probabilities $`u_i(I,\tau)`$ for these lists arbitrarily small. Write $`p_i`$ for the probability of an actual point in the interval and ordinary finite cell in the appropriate component. We have

```math
\tau u_i(I,\tau)\le p_i. \tag{14}
```

Indeed given a lattice translate with any large site, select one. The conditional probability of its use is at least $`\tau`$.

Bound the sum of all selected point rates by a fixed $`C`$ by a further positive invariant cut. Choose $`H>0`$ large enough that $`I`$ is contained in the centered width-$`H`$ window. We use $`H<h<2H`$ throughout. Take $`\gamma>0`$ with $`2HC\gamma<\tau\epsilon`$.

## 2. Cuts in the two families

Use first the [finite displacement cuts](../finite-copies/small.md#1-a-uniform-estimate). They are restrictions invariant under (2), defined for all widths. Require fixed upper and lower bounds on $`h\Delta_i`$, where $`\Delta_i`$ is the unnormalized covolume of the finite-family lattice at the current width. Take the boxes of (13) there with fixed radii and factorial denominators, so the difference probability for two independent positions from the typical law on the centered width is $`>1-\gamma`$. Impose the comparison bounds (15) there from each representative to the other indices in its block, with fixed constants. These cuts exhaust by the cited argument so they can all hold on a positive subset in the width interval.

Next use the [observations for the real family](../real-hulls/windows.md#1-what-can-be-observed). Require bounds on $`\Delta_i,\Delta_i^{-1}`$, and take the boxes of (14) there with fixed constants so the corresponding probabilities of differences in them are $`>1-\gamma`$. Take fixed upper bounds for the norms of the comparison maps in [§2 there](../real-hulls/windows.md#2-comparisons-within-a-block). These cuts need not be invariant under all dilations. They are available in the additional real observations of Theorem 3 and can be imposed on a further positive subset. These tests can use the nonrepresentative indices, whose finite-place observations have their own invariant exceptional lists.

In every index some translate of the box therefore has typical-point mass greater than $`1-\gamma`$, by averaging. For every positive integer $`J`$ we can now require a nonzero vector of unnormalized length below $`1/J`$ in **every** selected lattice on a positive subset. Indeed apply Theorem 3 on the invariant restrictions, and use the positive set specified by the widths and the additional real observations. Demand sufficiently short vectors in the normalized lattices of the representatives. The covolume cuts and the comparisons then give the required vectors. On the finite side this includes the fixed integer multiplier clearing the inclusions of the finite modules, as in (15) of the cited finite displacement proof.

## 3. Counting translated sites

In either family an actual point outside the indicated translate costs at most $`2H c_i\gamma`$ in probability, by the first moment in its component of rate $`c_i`$. Here we use $`I`$ on the real side and enlarge to the centered width on the finite side.

An actual point inside gives $`J`$ distinct sites in the full translated lattice by adding the first $`J`$ nonnegative integer multiples of the chosen vector. For a real index its time lies in $`I`$ enlarged by one on each side after these additions, the real hidden radius increases by at most one, and the finite hidden regions are unchanged. For a finite index the finite position remains in $`K`$, the real hidden radius increases by at most one, and the finite hidden regions are unchanged. No time test is imposed on the added sites for a finite index.

The expected counts of full lattice sites in these enlargements are bounded by a common fixed $`C'`$ by uniform translation. This is precisely the volume computation of [Real Hulls §3](../real-hulls/windows.md#3-the-empty-intervals) and [Finite Copies §1](../finite-copies/small.md#1-a-uniform-estimate) with the imposed bounds. Thus

```math
p_i\le 2H c_i\gamma+C'/J.
```

All these estimates concern the original component probabilities individually. We only selected samples where their bounds hold. No assertion of uniform lattice translation after conditioning on both families is used.

Take $`J`$ sufficiently large after all the cuts. By (14) the combined sum of the retained $`u_i(I,\tau)`$ is below $`2\epsilon`$ on a positive set. Therefore $`U_R(I)+U_F(I)<4\epsilon`$ there. The sum is independent of the auxiliary choices and the width, so this is a positive-probability conclusion in the original ordered law on the given event. This proves (1).
