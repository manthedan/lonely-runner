# One shifted winner and one winner on a rational axis

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

This extends [Rational planes, Theorem 2](../rational-planes/README.md#3-mixed-estimate) to a mixed pair with one sparse list supported on the long axis. We use the [conditional Poisson calculation](../poisson-rows/README.md), specifically its upper bound with an arbitrary third role.

## 1. Statement

Use [the planar data](../rational-planes/README.md#1-planar-data) with $`I=N^{o(1)}`$, $`J=N^{1+o(1)}`$ and $`G=gB`$. Thus a row $`b_v`$ represents the positive integer $`v=g(A,B)b_v`$ and has denominator $`N^{o(1)}`$. A shifted row has nonzero first coordinate. Take the following two sparse lists with the original winner masks in any common containing list. Here sparsity means additive energy $`o(N^3)`$.

* $`W`$ consists of shifted rows.
* $`U`$ consists of rows on the long axis. Assume that every integral grid of length $`N^{1+o(1)}`$ contains $`o(N)`$ labels of $`U`$.

Use any sublists with the same masks. Write $`\omega_v`$ for the original winning fraction at label $`v`$. For the third role take a raw sublist $`P`$ from a fixed layer of one presentation satisfying the lift and window hypotheses of [the mixed estimate](../rational-planes/README.md#3-mixed-estimate). Allow all its rows, including any on the long axis. Each tested label has its own bounded error interval $`I_{i,v}`$, with the common error convention $`N(vt-m)`$. Put

```math
\mu_1=N^{-1}\sum_{v\in W}\omega_v|I_{1,v}|,\qquad
\mu_2=N^{-1}\sum_{v\in U}\omega_v|I_{2,v}|,\qquad
\tau=N^{-1}\sum_{v\in P}|I_{3,v}|.
```

**Theorem.** For any [scores with a fixed pair cap](../rational-planes/README.md#1-planar-data) supported on these two winners and one raw hit, at three distinct centers,

```math
\mathbb E\sum S\le\mu_1\mu_2\tau+o(1). \tag{1}
```

If $`Y`$ counts the ordered winning pairs in the first two roles and $`T`$ the raw hits of the third, then in every joint limiting count law along a subsequence with converging means,

```math
\mathbb E[YT]=\lim\mu_1\mu_2\tau. \tag{2}
```

As in the original theorem, the latter expectation is in the limiting law.

For $`v\in U`$ put $`d_v=G/(G,v)`$. Then $`d_v=N^{o(1)}`$ and $`v/G\le N^{1+o(1)}`$. Moreover $`o(N)`$ labels have $`d_v\mid L`$ for any $`L=N^{o(1)}`$. Indeed such labels are on the grid of step $`G/(G,L)`$ and length $`N^{1+o(1)}`$. Thus $`U`$ has both [denominator properties](../poisson-rows/README.md#1-the-law). Also $`W`$ has $`o(N)`$ labels in every grid of length $`N^{1+o(1)}`$, since by [the pair cuts (7)](../rational-planes/centered.md#1-splitting-by-denominators) all but $`o(N^2)`$ pairs within $`W`$ have height at least $`N^{1+c}`$ for some $`c>0`$. These cuts apply to two shifted rows independently of the third list.

If the third role is on the axis, (1) follows already by [the repeated-part bound](../poisson-rows/close.md#4-removing-triples-with-two-roles-in-a-common-part). To spell out the use of a common part, take the union of the three lists and the extraction in [the preceding section](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations). Both axis lists satisfy its condition (3) at $`G`$. Unless their union has size $`o(N)`$ it is contained up to $`o(N)`$ errors in one fixed extracted part, after subsequences. Indeed a positive fraction must be extracted in some fixed part by maximality and $`\beta_j\to0`$. A positive overlap forces its step $`G'`$ to have subpower reduced ratio to $`G`$. To see this, for $`G/G'=a/b`$ reduced use $`v=G n/d`$ with $`n\le N^{1+o(1)},d\le N^{o(1)}`$. Then $`b/(b,n)\le N^{o(1)}`$ on the overlap. Since $`b`$ is polynomial, divisor counting on $`b`$ gives $`b=N^{o(1)}`$ by counting $`n`$ with this property. Interchange the steps for $`a`$. The remaining axis labels are therefore eligible for the same part, proving the claim by maximality. In applying the repeated-part bound the remaining role can be any one of finitely many earlier parts, or the remainder after the chosen part. Negligible sublists cost $`o(1)`$ by the pair cap and distinct-center bound.

It remains for (1) to handle shifted $`P`$. We first prove (2) in a more widely spaced model with these same masks.

## 2. The high model and its conditional pair estimate

Use [the high model](../rational-planes/high.md#1-the-model) for the union $`W\cup U`$, with $`L=\lfloor N^{10}\rfloor`$, direction $`(L,L+1)`$ and common factor $`\Omega`$. Take $`\Omega`$ also divisible by $`G`$ and by a common denominator $`D_P=N^{o(1)}`$ for the presentation matrices. The starred axis speeds are exactly $`C v`$ for $`v\in U`$, where

```math
C=\Omega(L+1)/G\in\mathbb N.
```

For every sparse label $`v`$, shifted or on the axis, $`v`$ divides the new speed and the same numerator mask has winning fraction $`\omega_v`$. Impose the internal starred election as in the cited proof when needed. Dependent pairs already respect it, including **all** pairs inside the axis. Independent starred pairs have height at least $`N^{9-o(1)}`$, so this additional election has negligible cost even with the other counts present. The sparse union and its starred image are sparse by the Fourier triangle inequality and the absence of new bounded relations as in that proof. Signs are treated there by reflection.

We check [the conditional pair argument](../rational-planes/high.md#2-conditional-second-moments). Only pairs and triples involving two or more axis rows require additional estimates.

* Inside the axis the starred pair height is unchanged. By [the linear-scale pair bound](../poisson-rows/close.md#1-a-linear-scale-observation), for each fixed $`J_0`$ only $`o(N^2)`$ such pairs have height $`\le J_0N`$. The [marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) therefore gives the required constant terms on the entire starred sparse union, also on arbitrary sublists and for fixed interval dilations. The exceptional pairs for the simultaneous prime lift need only this same linear-scale bound.
* For narrow factorial scores of three sparse hits at scaled radius $`1/q`$, $`q>0`$ fixed, every triple with at least one shifted sparse hit and one axis hit has reduced triple height at least $`N^{9-o(1)}`$ by that pair. Thus use [the unrestricted raw estimate](../central-unbounded/README.md#2-a-raw-estimate). For three shifted hits use the original argument, discarding the negligible dependent pairs. For three axis hits change time by the common integer $`C`$ and apply [the mixed Poisson bound](../poisson-rows/mixed.md#1-a-product-estimate) using the original masks. One can first majorize the scores by the full capped factorial expression on the axis count alone. This gives the required $`O(q^{-3})`$ limiting upper bound independently of the fixed cap.
* In the additional-window bound, take an arbitrary fixed enlarged window of the starred presentation, including the linear windows or fixed offset combinations required in the prime argument. If the sparse pair includes a shifted label, its height suffices for the same raw estimate except for the negligible dependent pairs of shifted labels. For two sparse axis labels, the entire window and both labels can be divided by

```math
r=\gcd(C,\Omega/D_P),\qquad
C/r\mid (L+1)D_P. \tag{3}
```

Indeed $`D_P`$ clears every presentation row under consideration and $`C G=(\Omega/D_P)(L+1)D_P`$. The new axis labels are $`(C/r)v`$, with denominator properties at $`(C/r)G`$, since each relative denominator $`d_v`$ is unchanged and this last step is polynomial by (3). The original masks are gcd masks on these labels and have unit cap at centers by common scaling. Use the mixed Poisson bound with the raw third role consisting of the positive absolute window labels, omitting zero. As in the high model one truncates the sparse count and chooses one structural witness. This gives the same $`O_R(q^{-3})`$ bound at sparse radius $`1/q`$ and structural radius $`R/q`$, independently of the truncation. Temporary removal of the internal starred election only enlarges the allowed sparse observations. Whenever a score is used after division by a common integer, average it over the preimages of the new time. The conditional scores retain all pointwise caps by linearity, and distinctness of centers at simultaneous hits is unchanged on real lifts.

These estimates are on different centers. The [coincidence estimate](../progressions/coincidence.md) and uniform integrability remove the sparse-structural coincidence event in the additional-window argument. The sparse square uniform integrability used there follows first from the capped sparse factorial estimate, as in [the original prime inputs](../joint-moments/triples.md#2-uniform-integrability). The count bounds, simultaneous lift, and conditional first-moment input are now exactly those used in [the high model §2](../rational-planes/high.md#2-conditional-second-moments). The observation-only estimates allow division of its speeds by a common integer, separately from the sparse labels. Thus in the limiting law of the starred counts and ordinary lattice observation $`Z^*`$, the ordered pairs with the first label from $`W`$ and the second from $`U`$ have

```math
\mathbb E[Y^*\mid Z^*]=\lim\mu_1\mu_2. \tag{4}
```

This uses the arbitrary-sublists step of the prime argument. The common containing election gives disjoint winning centers over the entire union.

## 3. Compact exhaustion and transfer

For the mixed ordered pairs of (4), every pair of rows is independent and all but $`o(N^2)`$ satisfy the normalized determinant bound in (7) of the pair cuts. These are the pair hypotheses in [the high model §§3–4](../rational-planes/high.md#3-the-plane-supplied-by-each-sparse-pair). Indeed the two-column matrix there can be formed with the shifted row first and the axis row second. Its inverse in normalized coordinates has subpower entries by the determinant bound. All coordinates of the structural presentation relative to the two rows, the character quotient and the basis estimates then have the same bounds as there. The starred pair height still exceeds $`N^{9-o(1)}`$. Thus the line quadrature, removal of the zero level with a fixed cap, compact exhaustion and prime comparison on nonzero levels apply unchanged. Together with (4) they give (2) on the starred model for the two specified roles. In particular the complement in the full third layer used during that argument need not be shifted.

For the return to the original plane suppose now the selected third role $`P`$ is shifted. Apply [the transfer with the original winner masks](../rational-planes/transfer.md#2-transfer-with-the-winner-masks), with the following order of operations.

1. In the arithmetic comparison list the two shifted positions $`W,P`$ first and the axis $`U`$ last. The [denominator splitting, pair cuts and zero-level proof](../rational-planes/centered.md#1-splitting-by-denominators) apply in exactly this order, with a sparse list among the three. The permutation changes the sign of a primitive relation at most, and the nonzero level condition is unchanged.
2. For the compact cutoff continue to use the sparse pair $`W,U`$ as the two columns of the matrix defining $`\lambda_C`$. The determinant and size estimates of [the basis calculation](../planar-moments/compact.md#1-the-horizontal-character) only use this pair's determinant bound, the nonzero level and the representation of the third label in its bounded structural window. The resulting expansion into [admissible tests](../planar-moments/torus.md#2-admissible-tests-and-cuts) remains admissible after any permutation of the three arguments, since each test uses separate row factors, separate small numerator congruences and a joint Lipschitz factor. Grid cells can be taken with the corresponding permutation and sign choices on the cross product. Thus the arithmetic comparison applies with this cutoff and both original mask majorants.
3. As in [the removal of the squares](../rational-planes/transfer.md#3-removing-the-square-and-comparing-with-the-high-model), the nonzero-level marginal bound (12) there applies to either sparse position. All divisor counts in that comparison use only the original polynomial labels. The comparison to the common starred model and the return to the ordinary compact cutoff use the same matrix on the same sparse pair, its normalized determinant and the high starred pair height. The compact exhaustion already proved in this model gives (1).

The original pair count needed for discarding the noncompact event in this argument is uniformly integrable. For example the shifted sparse count has uniformly integrable square by [the sparse square estimate](../cluster-pairs/README.md#1-the-theorems) using its pair cuts, while the axis count has bounded second moment by the distinct-center bound. Apply Cauchy–Schwarz on sets of small probability.

## 4. Equality in the limiting law

The unstarred version of (4) follows by the same [prime argument](../rational-planes/transfer.md#4-identifying-the-limit). Here the pair estimates on axis labels are exactly the ones in §2. For the sparse narrow triples, two or more shifted labels allow [the centered upper bound](../rational-planes/README.md#2-centered-estimate). Two or more axis labels allow [the mixed Poisson bound](../poisson-rows/mixed.md#1-a-product-estimate). For two sparse labels and a fixed bounded enlargement of a presentation, split its window into shifted and axis rows after the sign choice. Two shifted labels anywhere among the three again permit the centered upper bound. Two sparse axis labels permit the mixed Poisson bound with arbitrary third role. In the remaining case the presentation label is on the axis and one sparse label is on it, so use the repeated-part bound exactly as in §1. This gives the required limiting $`O_R(q^{-3})`$ additional-window upper estimate in all cases at the fixed narrower radii. The remaining inputs are those of the unstarred prime argument just cited.

The mixed moment on the full positive window with a common interval in the last position therefore equals the product by conditional expectation and the ordinary lattice intensity. For a selected sublist and its complement, truncate the three counts at a fixed bound and omit sparse-structural coincidences as in [the identification step](../rational-planes/transfer.md#4-identifying-the-limit). Both have (1), since we have explicitly allowed axis rows in the structural position. Pass to the limiting law and then remove the truncations by monotone convergence. The two upper bounds add to the equality for the full window, giving equality separately. Approximation of the interval endpoints from both sides on a fixed mesh and then removal of the mesh proves (2) for the stated variable intervals.

[Cubic restoration with shared long axes](restoration.md) proves a separate bound for the capped third factorial score of a sparse list with several such components under winner product bounds on the remaining products. The [restoration checker](check_restoration.py) verifies both score comparisons, the grouped Bonferroni inequality, the invariant shifts and the cost aggregation.

## 5. Finite checks

The arithmetic of the additional dilation in §2 can be checked with [the script](check.py) using Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
python3 -IB check_restoration.py
```

The first script checks the common divisibility of the presentation and axis labels, the unchanged relative denominators, the bound on the remaining scale and the invariance of real-lift center comparisons. The [second script](check_restoration.py) checks the cubic scores, the Bonferroni count and the shared-axis algebra. The other arithmetic checks in [Rational planes](../rational-planes/check_rational.py) also apply.
