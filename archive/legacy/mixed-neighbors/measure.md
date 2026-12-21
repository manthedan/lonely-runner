# Short vectors in two families

[Statement](README.md) · [Comparison](compare.md)

## 1. A restricted measure

Use the joint ordered extension of [Theorem 1](README.md#1-the-result) with countably many charts, ordering cosets as in [Several charts §1](../tree-charts/several.md#1-a-common-observation). The independent order choices given the data and the action there apply simultaneously by countability. Use any event $`E`$ of positive probability invariant under translations and dilations.

Specify two finite lists of blocks by indices of representatives, $`A\subseteq D`$. Use $`Y_A,Y_D`$ for the unions. Each list is allowed both real and finite indices. Use the original coordinates for the real indices and any of the charts for the finite ones. We allow empty lists. Occurrences of blocks, coset identifications within each family and invariant rates can be read on invariant events. Split $`E`$ into countably many such pieces, using fixed patterns, taking one representative per distinct block within each list and giving priority to $`A`$. Fix ranks, positive lower bounds on the selected rates and the class rates, and a value of the [finite list of users](../real-hulls/modules.md#1-a-common-group-of-dilations) $`S=J_\infty`$ of the real place in the real representatives. These countable cuts exhaust almost surely.

Take the measure on samples times $`dh/h`$ for a width $`h>0`$. Use the joint extension in [Mixed Frames](../mixed-frames/README.md#1-setting), with auxiliary bases and action

```math
(X,h)\longmapsto (D_tX,th), \tag{2}
```

for every positive rational supported outside $`S`$. For a real representative use its compensated lattice, and for a finite representative the centered window of width $`h`$. All have covolume one. Include as additional coordinates

* the [local directions](../real-flags/observations.md#1-information-in-the-local-frames) of the real representatives, in local frame coordinates,
* all [comparison and hidden box observations](../joint-hulls/windows.md#2-cuts-in-the-two-families) for the selected blocks, using the current width on the finite side.

Use the countable tests with integer radii, factorial denominators and rational thresholds, along with rates and block data. Each coordinate is invariant outside its finite exceptional list. For further real cosets include the additional user lists as needed.

Apply [Mixed Frames, Theorem 1](../mixed-frames/README.md#2-result), with the extension to several charts detailed in §4. Use the [partition proof](../mixed-frames/product.md#1-the-partition), always dropping an index outside $`A`$ when a link joins an index inside to one outside. This is possible since the [link (7)](../mixed-frames/links.md#1-an-index-that-can-be-omitted) can be inverted. Thus every dropped index from $`A`$ is controlled by a retained index from $`A`$, including along chains. For an empty tuple use no auxiliary data. Take any positive piece. Normalize its width marginal to $`dh/h`$ and denote integration by $`\langle\cdot\rangle`$. On tests of ordered sample and width alone this multiplies their original measure by a bounded nonnegative density $`e(X,h)`$ invariant under (2), by projecting away the auxiliary frames. Consequently

* $`e`$ is unchanged by finite translations outside $`S`$, by [Real Flags, Observations §2](../real-flags/observations.md#2-a-class-of-observations),
* the [conditional bounds of Proposition 3 there](../real-flags/observations.md#2-a-class-of-observations) hold on the restricted measure given the intrinsic observations there, which can include $`e`$ itself.

This conditioning can read the lattices up to the isometries allowed, any **defined** real directions, and the finite splittings, the latter on the finite translation component. The first intensity of $`Z`$ is unchanged given the observations, and the conditional probability of a point of $`Y_A`$ or $`Y_D`$ respectively in $`I\times K`$ is at most the sum of the [forecasts (1)](../residue-phases/README.md#1-setting-and-observations) over the selected blocks. Use the individual coset estimates before summation.

In sums over the final pieces use their masses $`\pi`$ under the law conditional on $`E`$ on the strip $`1\le h<2`$, divided by $`\log 2`$. Thus $`\sum\pi=1`$. On intrinsic tests the sum of their normalized integrations with weights $`\pi`$ is the original conditional integration given $`E`$ times $`dh/h`$. This identity holds on every compact width interval since the partition exhausts, with the width marginal on each piece proportional to $`dh/h`$.

## 2. Two retained tuples

Use $`I\subseteq J`$ for the indices retained from $`A,D`$ respectively, with ranks $`r_i`$. Write

```math
B_i=\{\lambda_1(\Lambda_i)<\delta\},\quad
b_i=\Pr_{\mathrm{Haar}}(B_i),\qquad
B_L=\bigcap_{i\in L}B_i,\quad b_L=\prod_{i\in L} b_i
  \qquad (L=I,J).
```

Given $`h`$ and all the base coordinates $`\Theta`$ of Mixed Frames including the comparison bounds, the retained lattices are independent Haar. Thus

```math
\Pr(B_L\mid h,\Theta)=b_L>0. \tag{3}
```

Use probability one for an empty tuple. This conditioning can be different from §1. We have not asserted a first intensity given arbitrary auxiliary frames.

## 3. Disappearance in a box

Take either $`(L,W)=(I,Y_A)`$ or $`(J,Y_D)`$. Fix a compact interval $`Q\subset(0,\infty)`$ of widths and a time interval $`I_0`$ contained in the centered width-$`h`$ interval for every $`h\in Q`$. Then

```math
\left\langle 1_{\{h\in Q\}} 1_{B_L} 1_{\{W(I_0\times K)>0\}}\right\rangle
  =o(b_L)\qquad(\delta\to0). \tag{4}
```

Here $`W(C)`$ counts points in $`C`$. Use the forecast bound of §1. Its right side is a sum of component statistics, so we may evaluate it in the auxiliary extension. Apply the [simultaneous window proof](../joint-hulls/windows.md), with the following details on the relative error.

For any $`\rho>0`$ we may discard a set in width and base of measure $`<\rho`$ on this fixed range. By (3) it costs $`O(\rho b_L)`$ with the test $`B_L`$, as each forecast is bounded by $`|I_0|`$ times the rate of the list. Keep finitely many cosets with forecast tail at most $`\rho`$, and fix a mass threshold with total low-mass cost at most $`\rho`$. Use bounded comparison factors to transfer shortness to all those cosets. Indeed Mixed Frames bounds the shortest lengths for omitted representatives and the [within-block comparisons](../joint-hulls/windows.md#2-cuts-in-the-two-families) then give shortest lengths $`O(\delta)`$ in unnormalized units. The real compensation and its inverse have bounded norms over $`Q`$. All comparison factors and covolume bounds can be imposed by exhaustion on the base.

Use the hidden boxes in the same reference, taking the typical-point errors sufficiently small for total forecast cost at most $`\rho`$ after dividing by the chosen mass threshold. For a fixed integer $`D`$, once the shortest lengths are below $`1/D`$, an actual point inside its hidden box forces $`D`$ translated candidate sites in a fixed enlargement, by adding successive multiples of the short vector. Their expected number in the appropriate original component is bounded in terms of the cuts by the lattice volume formula. Thus the remaining forecast costs $`O_{\mathrm{cuts}}(1/D)`$ by [the large-candidate inequality (14)](../joint-hulls/windows.md#1-common-choices). These are bounds on component probabilities, using no uniform translation law after joint conditioning. Take the upper limit after division by $`b_L`$, then send $`D`$ to infinity and $`\rho`$ to zero.

## 4. Several changes of coordinates

These arguments also apply with several finite lists on the [ordered joint extension](../tree-charts/several.md#1-a-common-observation). We verify the inputs to be used below as well as (4).

* Take distinct blocks within each list, allowing any relations across lists. Each chart identifies $`K`$ with itself and the common-child test for any prime is unchanged. On the joint extension the finite translation component is the same for the different chart actions. In particular each finite splitting and lattice is invariant under the original finite translations and has the [finite frame change](../finite-neighbors/frames.md#1-the-frame-data) under (2). The local rules at the real indices are unchanged.
* As in [the argument for several charts](../tree-charts/several.md#2-the-joint-lattice-argument), the lattice proof uses only the single-factor marginal hypotheses at finite indices. More precisely, in Mixed Frames the right actions and the determinant formula are unchanged, and the [real marginal argument](../mixed-frames/real.md#3-adding-joint-observations) allows joint observations on any such extension. All finite indices obey the same determinant test, so dual links are still excluded in ranks above two. The [partition](../mixed-frames/product.md#1-the-partition) can remove a linked index even across charts. In the remaining proof of the product law each finite factor uses the individual arithmetic estimates in its original marginal, with the same bound by domination. Neither the symmetry of some factor nor the full projection in an active factor needs independence across charts. This gives exactly the product conclusion used in §§1–2.
* In the conditional bounds with $`e`$, the original real data satisfy the same marginal estimates. For a finite coset on another chart the averaging over $`(M/p)K`$ used in [Real Flags](../real-flags/observations.md#3-the-projection-argument) is unchanged, by the Haar-preserving reanchoring formula [for the finite translations](../tree-charts/charts.md#1-the-new-translations). Indeed each chart preserves this compact open subgroup. Thus the single-phase bound works on every list as in (4) of the cited argument for several charts. The finite shape and comparison estimates for (4) use one chart at a time.
