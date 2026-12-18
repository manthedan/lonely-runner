# Conditioning on low-degree marks

[Main results and proof index](README.md)

Use [the presentations in Colored factors](../colored-factors/README.md#1-presentations) and the notation of [the line-event theorem](README.md#2-line-events). Write $`Z`$ for all ordinary data, at all principal levels. We work first on finitely many specified rational lines, using primitive integral vectors $`c_i`$ in fixed frame charts. The integer $`d\ge2`$ below is a parameter of the conditional result and is independent of the horizontal dimensions.

## 1. Bit approximations

We recall the exact part of [the line-blocking proof](../line-blocking/README.md#2-applying-the-coefficient-law) needed here. For bits at the representatives, including joint patterns on fixed rational multiples, use the limiting structured functions $`G_i`$ there. Extend the observations to include the full ordinary and structured data $`\mathcal Z`$ in [Colored factors](../colored-factors/README.md#2-joint-observations). For line events $`A_i`$ specified by the bits, the formulas before averaging out the structured data are

```math
\Pr(A_i\mid\mathcal Z)=G_i,\qquad
\Pr\left(\bigcap_i A_i^c\,\middle|\,\mathcal Z\right)
  =\prod_i(1-G_i).
```

Here $`G_i`$ has $`[0,1]`$-valued approximations $`G_{i,j}`$ in $`L^1`$, each read from $`Z`$ and the restriction of finitely many fixed-complexity polynomial nilsequences to its own line. All this holds on an extension retaining any countably many additional such tests. In particular the horizontal residuals are orthogonal to tests of every fixed complexity, so adding the auxiliary polynomial tests below does not change these formulas. The same argument works with ordinary events restricting the charts, and by compact exhaustion.

Use a countable list of the full nilsequence tests for these approximations, including any prescribed low-degree tests. Take an increasing sequence of finite stages including each $`G_{i,j}`$ by stage $`j`$, and including every prescribed test eventually. For countably many line events one can use the first $`j`$ events at stage $`j`$. In each factor specialize the polynomial marks to their relevant layers, as in [the reduction](../nil-marks/reduction.md#1-setup). For a rational multiple of a primitive representative, one can equivalently substitute its fixed multiplier into the mark polynomial on the original horizontal variable at the representative. Ordinary congruence conditions use $`Z`$.

## 2. Nested coefficient observations

At each finite stage in each factor apply [the reduction to independent scalar lists](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) and [the associated coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure). Write the scalar list as $`P_{i,N}`$ with corresponding homogeneous degrees $`b_i\ge1`$ and rational Lie vectors $`Y_i`$. Use $`U`$ for the coefficient group, in frame coordinates, with Lie algebra

```math
\mathfrak u=\bigoplus_b \mathcal P_b(F)\otimes V_b.
```

Here $`V_b`$ is the span of the generators $`Y_i`$ of degree $`b`$ and the iterated brackets of total degree $`b`$. Use the lattices $`\Lambda(m)`$ of that construction. The coefficient variable $`z`$ in frame coordinates is Haar on $`U/\Lambda(m)`$ conditional on $`Z`$, jointly a product across factors. This holds by the stated law and conditioning first on any finer ordinary level, as in the line-blocking proof. All ordinary data can also be retained in factors not yet used.

Here are two details about making these choices.

* Retain the previous scalar list when reducing each new target group. This is allowed by [the extension procedure](../nil-marks/reduction.md#2-independent-scalar-coefficients). If a new coefficient involves a previous scalar, extend its $`Y_i`$ in the new target. Any new independent scalar has zero projection onto all old targets. In the direct product of targets the new coefficient group therefore projects onto the old one, degree by degree. The rational projection sends a sufficiently divisible new lattice level into any given old lattice level, by clearing the fixed rational changes of basis. This gives the original observation at the old level by the exact finite formula. The same holds after truncating homogeneous degrees. Countably many subsequences can be handled by a diagonal choice.
* For a target of filtration degree at most $`d-2`$ with polynomial coordinates of degrees bounded by the respective weights, the projection of $`V_b`$ to that target vanishes for $`b\ge d-1`$. To see this run the reduction on that target through its rational filtration, starting with the abelian quotient and then its successive central layers. At weight $`a`$ all scalar polynomials used have degree at most $`a`$. This is preserved since brackets add lower bounds for weights, and physical substitutions are linear. Splitting a homogeneous scalar by its physical part, rational part and retained scalars changes no degree. Thus a degree-$`b`$ scalar contributes to that target only in weights at least $`b`$, and the same is true for iterated brackets. Filtrations start with the whole Lie algebra in weight one, so each successive layer is central modulo later layers. In degree zero only constant marks are needed.

Define $`\mathcal A_j`$ by $`Z`$ and the stage-$`j`$ coefficient observations at **all** levels, projected to degrees $`b<d-1`$. This projection is a group quotient since the omitted degrees form an ideal. The fields increase by the first point above. All prescribed low-degree marks are included in their union up to completion, by the second point and [the observation formula (3)](../nil-marks/coefficients.md#2-the-observation).

## 3. Reading the low degrees from horizontal tests

In fact $`\mathcal A_j`$ is generated over $`Z`$ by countably many horizontal nilmanifold marks of degree at most $`d-2`$. Take the quotient retaining degrees $`b<d-1`$, and use the same truncation of the one-variable restriction group $`U'`$ of [the line calculation](../line-blocking/fibers.md#1-restricting-a-polynomial-to-a-line). At a fixed level the restriction of the truncated coefficient to a primitive integral line $`c`$ is obtained from the polynomial mark on its original horizontal index $`J`$ with logarithm

```math
\sum_{i:\ b_i<d-1} u^{b_i}P_{i,N}(J)Y_i,
```

where $`u`$ is the formal variable of the one-variable group. This is the restriction of [the finite coefficient observation](../nil-marks/coefficients.md#2-the-observation) after transforming to frame coordinates. The horizontal input on the line is $`uJ`$. Right changes by the lattice project to right changes by the one-variable lattice.

This mark is admissible with the required degree. Filter by increasing powers of $`u`$, using weights $`b`$ for $`u^b V_b`$. The rational basis scaled by the lattice modulus in each weight, in order of increasing weights, has ideal tails. In these coordinates the group law on logarithms is triangular with integral coefficients by the chosen lattice scaling. Ordered exponential coordinates therefore give the same integral lattice, by successively subtracting the corrections from earlier weights. Polynomial degrees stay at most the weights under this triangular conversion because the brackets add weights. Continuous functions on the compact nilmanifold can be observed by a countable separating family of Lipschitz tests.

It suffices to know the restrictions on finitely many primitive integral vectors at all levels. Choose the vectors so that evaluation is injective on each of the finitely many scalar homogeneous polynomial spaces in the truncation. Such choices exist by homogeneity and Zariski density of integer points, with a fixed rational left inverse for each evaluation matrix. To determine a given level of the coefficient take the restrictions at a sufficiently divisible finer level clearing the denominators of these left inverses. If two elements have identical such restrictions, the logarithm of their group difference has evaluations in the finer lattices. Applying the left inverses puts its coefficients in the desired lattice. This recovers the coarser quotient point, measurably by compactness. Choices of representatives of the ordinary frame are handled on charts. The case $`d=2`$ involves no additional marks.

Let $`\mathcal A=\bigvee_j\mathcal A_j`$. We can therefore take $`\mathcal A\subseteq\mathcal Z`$ by including these tests as in §1. The finite reductions are determined after extraction from the original approximation lists. The extra tests recover these same finite quotient variables and require no further reduction in the construction of $`\mathcal A`$.

## 4. Conditional inequalities

For fixed $`j`$ every $`G_{i,j}`$ is given, conditional on $`Z`$, by the one-line restriction of the stage-$`j`$ coefficient variable at some sufficiently divisible level. Given also the low degrees at that level, apply [the coefficient calculation](limits.md#3-freezing-low-degree-polynomial-coefficients). For multiple factors use a common prime and a common sampling parameter in $`\mathbb F_p^d`$, with independent $`W`$ variables and base representatives across factors. Choose the linear forms used to define the Vandermonde directions separately on the different factor spaces, making all the resulting projective directions distinct across the whole list. This again avoids only finitely many proper algebraic sets.

Apply this at each successively finer common level and take conditional expectation limits. This yields

```math
\mathbb E\left[\prod_i(1-G_{i,j})\,\middle|\,\mathcal A_j\right]
  \ge\Psi_d\left(
  (\mathbb E[G_{i,j}\mid\mathcal A_j])_i
\right).
```

When $`k\le d`$ the left side equals the product of the individual conditional means of $`1-G_{i,j}`$, by the independent-forms case of [the sampling rule](limits.md#1-a-sampling-rule). Both statements apply first to fixed finite lists of bits.

Replacing $`G_{i,j}`$ by $`G_i`$ in these expressions costs $`o(1)`$ in $`L^1`$ by contraction, boundedness and continuity. Now conditional expectations with respect to the increasing $`\mathcal A_j`$ converge to those with respect to $`\mathcal A`$. The formulas of §1 and $`\mathcal A\subseteq\mathcal Z`$ give [the asserted inequalities](README.md#2-line-events).

As in [the line-blocking proof](../line-blocking/README.md#2-applying-the-coefficient-law), one countable algebra of continuity sets for each compact metrizable color suffices, with all finite joint patterns on a line and all chart positions. Ordinary restrictions and choices of positions pass by partition, and finite combinations with $`\mathcal A`$-measurable events are allowed by the same argument. For general events on the indicated lines, approximate in probability by the algebra thus generated and use $`L^1`$ continuity of conditional expectations. All finite subfamilies are treated in this one extraction.
