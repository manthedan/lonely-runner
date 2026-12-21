# Conditional distributions

[Main results and proof index](README.md)

## 1. Building one system of observations

Use the boxes and the notation in [Cancellation §1](cancellation.md#1-a-residual-on-one-line). For every indicator $`f_N`$ of a finite pattern of the bits on a line, and each positive integer $`C`$, on $`B_C`$ use the [box approximation](../ray-colors/colors.md#2-approximation-on-the-box)

```math
f_N=g_N+r_N,\qquad 0\le g_N\le1.
```

The functions are extended by zero outside the box. We take the real interval as range of the approximants, as in [the finite-type argument](../rado-speeds/counting.md#1-the-structured-functions-cover-a-box). Then $`r_N`$ satisfies (1) of the cancellation argument. Also, for each $`h\ge1`$ a nilmanifold test $`g_{N,h}`$ with values in $`[0,1]`$ and bounded complexity depending on $`h`$ satisfies

```math
\limsup_N\frac1N\sum_{j\in B_C}|g_N(j)-g_{N,h}(j)|^2\le 1/h.
\tag{1}
```

Use diagonal extraction for these countably many approximations. This can be done by successive subsequences, retaining convergence of the best errors at each fixed complexity and the errors and distances to the chosen approximants. The residual orthogonality persists under further extraction.

Retain the original ordinary data, the prescribed nilmanifold tests and all the fixed-accuracy tests just chosen. We can arrange that these are measurable from countably many coefficient systems, including the ordinary levels, under joint convergence on local frame charts. Here are details on simultaneous observations.

* For each finite initial collection use [the simultaneous reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) and its coefficient system at all levels. The output functions of the fixed-accuracy tests have uniformly convergent subsequences by compactness and a fixed Lipschitz bound for each. Thus each test at a fixed column is read from that system, by the [recovery formula](../nil-marks/coefficients.md#2-the-observation).
* Any finite number of these coefficient systems at fixed levels can themselves be observed in a single reduction. Indeed by [interpolation in a frame](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors), each such system on a chart is determined continuously by the ordinary data and values of polynomial nilmanifold marks at a fixed finite grid of columns. Those values use the original polynomial at each horizontal index, and the finitely many required marks can be reduced jointly. Equivalently use the logarithm of a group quotient as in [the plane interpolation](cancellation.md#3-interpolation-away-from-one-direction), on an integral grid determining all polynomial coefficients in the full frame. This argument requires no joint independence of the scalar lists of separately chosen systems.

Take a further subsequence retaining all these systems and all the bit values and decompositions on a countable atlas with null chart boundaries. This is possible by tightness of the ordinary law, compactness of coefficient fibers on compact charts, boundedness of the functions and countable extraction. Denote by $`\mathcal Z`$ the sigma field from the ordinary and coefficient systems. This specifies our observations without requiring a single infinite-dimensional nilmanifold.

## 2. Passing to the conditional law

Consider a compact chart and a finite set of primitive columns on distinct lines in one rational plane there. Use cylinders in the bits and a box $`B_C`$ containing the relevant horizontal indices throughout the chart. This is possible since the real positions stay bounded. Each limiting $`g`$ at such a column is $`\mathcal Z`$-measurable on the chart. Indeed, the finite mean squared error against $`g_{N,h}`$ on this chart is bounded by a fixed constant times the sum in (1) with its $`1/N`$ normalization. For each possible horizontal index of the column and bounded vertical window $`[-R,R]`$, the expected number of original vertical integers giving that window is $`2R/N`$, by integrating in time at a nonzero integral speed. There is no zero speed in the fixed box for large $`N`$, with the possible exception of the zero index on the zero layer, where no nonzero pure vertical point lies in the window. Thus (1) gives $`L^2`$ approximation by the observed limiting tests. We can exhaust by compact sets with null boundaries to use joint convergence.

Expand the product of cylinder indicators using the decompositions. Every term containing a residual has conditional mean zero given $`\mathcal Z`$ by the [cancellation claim](cancellation.md#1-a-residual-on-one-line), first tested against continuous functions of finitely many observations using §1, then by bounded approximation. This works also with a single residual alone, by completing its line to the plane and using just one function in (2) there. Thus the conditional mean of each indicator is its corresponding $`g`$ and the conditional mean of the product is the product of those $`g`$'s. This proves (1) of [the theorem](README.md#1-the-law) for finite patterns. Bounded monotone classes give the general assertion. All the plane and line choices on the atlas form a countable list, so a common full-measure set suffices and measurable choices are allowed.

The same proof covers any rational plane in the extended frame, even one using offset coordinates. In horizontal dimension one require a plane not contained in the zero layer. Indeed in a saturated basis the two layers are fixed and in this last case at least one is nonzero, as required in [the affine version](../pair-incidence/README.md#2-conditional-independence). Apply the joint-weight assertion on these layers, using each color function on its own fixed layer, and include these countably many choices when forming the approximations. The horizontal arguments $`j(v_i)`$ and the restriction (3) of the coefficient are unchanged, since the original coefficient uses only horizontal indices. For two columns on fixed layers the original finite vectors include these layers. Integrate their two free vertical integers as before.

## 3. Examples

Take $`d\ge2`$ and an irrational number $`\alpha`$. Give a column the bit

```math
1_{\{\{\alpha j_1\}<1/3\}},
```

where the inner braces denote fractional part and $`j_1`$ is the first horizontal index. The linear scalar $`\alpha j_1`$ is independent in the sense of the [scalar condition](../nil-marks/reduction.md#2-independent-scalar-coefficients), since a fixed nonzero multiple remains a positive distance from integral coefficients and the columns of $`B`$ shrink. Conditional on the ordinary data, the linear coefficient is Haar at each level. On a saturated pair $`b,c`$ of zero-layer columns its two evaluations modulo one are therefore independent uniform phases. This follows by completing the pair to an integral basis and using the linear coefficient torus. The phase at $`b+c`$ is their sum modulo one. In particular the three bits individually have mean $`1/3`$ and are pairwise independent, but their joint probability of being one is $`1/18`$ by the area of the triangle with phase sum below $`1/3`$. The product of the three means is $`1/27`$. Including this phase among the coefficient systems makes all three bits measurable.

For a different application fix any selection of original labels, and include at each primitive column the selection bits at all positive integer multiples. At a bounded real window the event that some such multiple belongs to the selection and to the window is determined by the bits on this line and the ordinary data. The same holds with rational multiples subject to the appropriate finite-coordinate tests, by retaining the corresponding horizontal bits. Thus within a plane, given $`\mathcal Z`$, the number of occupied lines in any finite set has probability generating function

```math
\prod_\ell (1-p_\ell+p_\ell z).
```

The probabilities can include all correlations between rational multiples on their own line. When the window can be met on only finitely many lines for each observation, the formula applies by partitioning according to the possible lines.
