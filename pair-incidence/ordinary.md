# Mixing on the ordinary fiber

[Main results and proof index](README.md)

We prove the [joint weight theorem](README.md#3-an-arbitrary-joint-weight) for the ordinary observation. Use the principal levels $`m,m'`$ of [the fiber calculation](fiber.md#3-the-linear-fiber), with fixed types and residues there. Consider a bounded continuous test $`F`$ with mean zero on each of those fibers at fixed positions, on bounded position windows. We will show that its limiting integral with any bounded horizontal pair weight vanishes.

Use [the shift reduction and prime comparison](lifts.md). In the case left by the reduction, the centered block costs in §4 there are summable. It remains to bound the prime means $`T_p F`$. The desired estimate for their unweighted absolute pair integrals is $`o_F(p^{-2})`$, except for certain offset modes in quotient dimension one, where we use a block bound directly.

## 1. Transport of the prescribed data

The prime step takes the source linear lattice to its image by $`J=\operatorname{diag}(I_d,p)`$ followed by an enlargement of index $`p`$. In a linear frame $`M`$ of the source, the target has frame $`J M C_0`$, where $`C_0`$ gives the enlargement of $`\mathbb Z^D`$ along a uniform line modulo $`p`$ and is congruent to $`I`$ locally modulo $`m'`$. Its inverse is integral. The possible prime lines are uniform independently in different factors. The offsets are carried by $`J`$, up to their new periods.

For a primary factor with $`l>0`$, the old saturated linear span gains index one or $`p`$ in its new saturation. In the second case the line lies in the span of the saturated linear tuple modulo $`p`$, an event of probability $`O(1/p)`$ since $`n=D-l\ge1`$. Such a line cannot give the prescribed target type $`R`$ since $`p\nmid\det R`$. Outside this event the type and saturated residues are unchanged. For $`l=0`$ there is no exception. In [the affine columns (4)](fiber.md#1-separating-the-layers) one can carry the offset lifts by $`J`$ and use the new integral vector $`C_0^{-1}c_i`$, unchanged modulo $`m a_i`$. Thus the required offsets at the old level $`m`$ transform exactly as obtained by solving (4) at the target positions.

Consequently it suffices to mix on the indicated linear fibers at level $`m'`$ and on free offsets at level $`m`$. We can ignore the exceptional lines by assigning the transformed test value zero there. The nonexceptional correspondence sends the source invariant probability on a fiber to the target invariant probability at the new positions, by equivariance under the conjugated stabilizer and transitivity. For the free offsets the torus map onto the new torus sends uniform probability to uniform probability. Thus the correspondence is a contraction on the corresponding $`L^2`$ spaces.

For this calculation fix the real target positions. Source positions are obtained by dividing the vertical coordinates by $`p`$. Outside a null set, in each factor the $`l`$ saturated linear columns have independent horizontal projections. Indeed $`l\le d`$ and we have product real intensity before the fixed integral changes. For modes requiring the prime mean estimate it suffices to prove $`L^2`$ mixing over the fibers at these fixed target positions. Integration then gives the stated $`o_F(p^{-2})`$ by bounded convergence and the Jacobian for the two error coordinates. The reference incidence of any fixed type and residues is bounded by [the full position intensity](positions.md#2-the-two-numerators), which suffices also for this passage.

## 2. Linear lattices and shears

A factor with no prescribed linear columns uses the [ordinary prime mixing theorem](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). For $`l\ge1`$ work in [the block coordinates (5)](fiber.md#3-the-linear-fiber) with determinant-one reference frames carrying the first $`l`$ unit vectors to the respective real saturated bases. Between these frames the map $`J`$ fixes the first $`l`$ unit vectors and has determinant $`p`$. Absorb a factor on the right in their real stabilizer into the source variable. This preserves the source probability. We need only treat

```math
\operatorname{diag}(I_l,p^{1/n} I_n)
```

on the linear lattices, as in the [one-column fiber calculation](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber).

A nonexceptional line projects to a uniform line in $`\mathbb F_p^n`$. Let $`C`$ be a basis of the corresponding index-$`p`$ enlargement of $`\mathbb Z^n`$ congruent to $`I`$ locally modulo $`m'`$, with determinant $`1/p`$. Choose an integral row $`\ell`$ such that $`Cz`$ is integral precisely when $`\ell z=0\bmod p`$ for $`z\in\mathbb Z^n`$. The $`p^l`$ lifts of this line give

```math
A'=p^{1/n}AC,\qquad X'=XC+(m'/p)c\ell,
  \qquad c\in\{0,\ldots,p-1\}^l. \tag{7}
```

The second term gives every homomorphism from the cyclic enlargement quotient to $`(p^{-1}\mathbb Z/\mathbb Z)^l`$ while retaining the old level.

For tests independent of $`X'`$ this is the usual prime correspondence in dimension $`n`$, mixing by [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step) for $`n\ge2`$. For $`n=1`$ the quotient base is a point. For a nonzero Fourier mode in any row of $`X'`$ take a compact target base chart. Let $`\delta`$ be the principal integral basis change reducing $`A'`$ there. Averaging over $`c`$ kills the mode unless $`C\delta v`$ is integral for its nonzero frequency column $`v`$. For a fixed source $`A`$ this is eventually impossible since

```math
0<|C\delta v|\le p^{-1/n}\|A^{-1}\|\,O_{\mathrm{chart}}(|v|).
```

This proves the shear assertion also for $`n=1`$. Approximation on charts and contraction give the linear mixing.

## 3. Free offsets

Use the [offset Fourier calculation](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step) in the original physical variables. A nonzero frequency on one target offset is $`v/m`$ with $`v`$ a bounded vector of the target dual lattice in a compact chart. The pullback $`J^T v`$ belongs to the source dual lattice and annihilates the prime line modulo $`p`$. Thus for a fixed source frame, a given tuple of pulled-back frequencies with some entry outside $`p`$ times the source dual occurs with probability $`O(1/p)`$ under the nonexceptional line law. Cauchy–Schwarz on the averages for each such tuple and Parseval on the source tori give a cost $`O_F(1/p)`$ in squared norm. Indeed the probability supplies that factor, and the sum of the averaged squared Fourier coefficients is bounded by the averaged squared norm of the test.

When $`n\ge2`$, a surviving nonzero entry in $`p`$ times the dual requires a nonzero dual vector $`J^T v/p`$ of horizontal size $`O_F(1/p)`$ and vertical size $`O_F(1)`$. The source saturated positions approach $`l`$ independent horizontal vectors. Identify the source fibers by continuous determinant-one frames through this limit. Almost every limiting fiber point has no nonzero pure vertical dual vector. Such a vector would be in the annihilator of the prescribed horizontal subspace. The dual lattice in that annihilator is the unrestricted Haar quotient dual in dimension $`n\ge2`$, where any fixed line is null. Discreteness in convergent frames and bounded convergence now show that the source exceptional probability tends to zero. This proves vanishing of the prime means in $`L^2`$ for these offset modes.

For $`n=1`$ a target frequency pairing nontrivially with any saturated linear column has pullback outside $`p`$ times the source dual since this pairing is a bounded nonzero integer on the chart. The previous Parseval estimate applies. For modes where every frequency annihilates the linear span, use the coordinates

```math
\eta_i=\det(y_{0,1},\ldots,y_{0,l},W_i)/m\bmod1
```

for the free offsets $`W_i`$, where the $`y_{0,j}`$ are the real saturated linear columns. They begin a unimodular basis, so the determinant character generates precisely the dual frequencies annihilating them. These coordinates are jointly uniform given the linear observation and chosen columns. On nonexceptional prime lines $`\eta'_i=p\eta_i`$ since $`J`$ has determinant $`p`$.

Consequently a fixed nonzero tuple of frequencies $`k`$ in these coordinates contributes a term

```math
e(p k\cdot\eta) F_p^*,\qquad
e(s)=\exp(2\pi i s),
```

where $`F_p^*`$ is bounded and independent of these free offsets, possibly using the other factors and the primary linear data. We can fix $`k`$ on each chart. Sum the prime means of these terms times $`p`$ over a dyadic block before taking absolute values and dropping the horizontal weight as in [the centered block argument](lifts.md#4-centered-terms-on-prime-blocks). In the reference law, conditional on the indicated linear data, pair and other factors, the frequencies $`pk`$ are orthogonal. Hence the expected absolute sum is $`O_F(Q^{3/2})`$. The narrow pair incidence is $`O_F(Q^{-2})`$, giving a cost $`O_F(Q^{-1/2})`$ also for partial blocks.

## 4. Exhaustion of the levels

The independent prime lines in different factors give the product of these operators. Work first with finite sums of product tests on compact base charts and finite Fourier modes. After centering on the fiber, any term with a nonzero offset frequency has one of the bounds in §3. For the remaining terms use linear mixing on the product, subtracting the product mean by telescoping. Free offset modes of nonprimary factors are included in ordinary prime mixing. For each fixed prime or block the integrals after dropping the pair weight pass to reference incidence by [uniform integrability](positions.md#1-uniform-integrability). The $`L^2`$ estimates, integrated as in §1 with multiplier $`p`$, cost $`o_F(1/p)`$. The two block estimates give summable costs. Equation [(6)](lifts.md#3-a-simultaneous-lift) and $`H_P\to\infty`$ prove vanishing.

Fiber averages of compact continuous chart tests are continuous in local position charts by translation of the invariant probability and dominated convergence. Such averages, depending on positions, types and indicated residues, may be subtracted even without compact lattice support. They are bounded, their prime transforms are constant on the corresponding nonexceptional fibers, and their pair integrals are controlled by uniform integrability. General test approximation is also valid directly in the limiting integral since its density is bounded and conditional expectation is a contraction in $`L^1`$.

We have proved vanishing after subtracting the ordinary fiber average over the variables described in [Fiber §§3–4](fiber.md#3-the-linear-fiber). Increase the levels by divisibility. The observed ordinary data and column indices exhaust the full incidence observation. The conditioning data of those fiber averages are the real positions, linear types, saturated residues and residues in (4). They too increase to exactly the positions and original finite coordinates by [the type calculation](fiber.md#2-saturated-type). Thus the limiting density depends only on these data by convergence of conditional expectations. The [empirical identification (3)](positions.md#2-the-two-numerators) now proves the ordinary joint weight assertion. In particular for product marks the density factors by independent sampling of the two indices. This last conclusion uses the full levels.
