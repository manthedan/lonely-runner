# From the rectangular sum to conditional moments

[Main results and proof index](README.md)

Use the [hypotheses of the moment theorem](README.md#1-the-observations). We give the modifications of [the transfer for two tables](../row-colors/transfer.md).

## 1. Products with one coordinate omitted

At a fixed principal level and in a compact frame chart a rational column $`v`$ has horizontal index $`\mathcal J v`$, with the matrix $`\mathcal J`$ of [the frame calculation](frames.md). Its offset coordinates are fixed. The value of an arbitrary table omitting coordinate $`i`$ at this point depends only on $`\mathcal J_{\widehat i}`$. Right changes of frame preserve this property, including the finitely many rational changes on compact subcharts at each fixed collection of primes. Thus the full products of mark tests obey the phase comparison of that calculation. Continuous tests on compact mark spaces follow by uniform approximation with finite sums of products.

We verify two closure properties for the argument that transfers the unweighted comparison to the moments. Inside each factor first group all columns on one rational line as in [the color argument](../ray-colors/colors.md#2-approximation-on-the-box). At fixed residues a test of these columns uses a single integral index $`j`$ in a box of widths comparable to $`L_i`$. Fixed rational multiples of $`j`$ are absorbed into the table functions. For each product term the combined mark has the form

```math
f_N(j)=\prod_i f_{i,N}(j_{\widehat i}),
  \qquad |f_{i,N}|\le1.
```

Use product probability measure on the integer box. This differs by a bounded factor bounded away from zero from normalized mass $`1/N`$ per site.

Call a test restricted if it is a bounded Lipschitz function of values of fixed-complexity nilmanifold tests with polynomial maps in the $`j_{\widehat i}`$ separately. More precisely, one may take a direct product of targets of the [nilmanifold reduction](../nil-marks/reduction.md#1-setup), using on each target a polynomial map in all but one specified variable. At a fixed accuracy the resulting test is a bounded sum of products of separate tests up to uniform error, by approximation on the compact targets. This can be done uniformly for Lipschitz functions with a fixed bound by using a finite net. Restrictions to fixed slices of the variables never require higher complexity, since polynomial coefficients may be arbitrary.

Apply [the energy minimization](../ray-colors/colors.md#2-approximation-on-the-box) with restricted tests to obtain $`f_N=g_N+r_N`$. The bounded $`g_N`$ have arbitrarily good limiting $`L^2`$ approximations by restricted tests of fixed complexity at each accuracy, while $`r_N`$ are orthogonal to every sequence of such tests. We claim that $`r_N`$ are orthogonal to every fixed-complexity test on the **full** box.

If not, take full tests $`G_N`$ giving the violation along a further subsequence. Decompose $`G_N=P_N+Q_N`$ by restricted minimization again. For independent $`j,j'`$ uniform in this box, write $`j^\sigma_i=j_i`$ when $`\sigma_i=0`$ and $`j'_i`$ when $`\sigma_i=1`$. Then

```math
\mathbb E_{j,j'}\prod_{\sigma\in\{0,1\}^d}
\mathcal C^{|\sigma|}Q_N(j^\sigma)=o(1), \tag{1}
```

where $`\mathcal C`$ denotes complex conjugation. Indeed, in all factors except $`\sigma=0`$ replace $`P_N`$ in $`Q_N=G_N-P_N`$ by restricted approximants, paying arbitrarily small $`L^1`$ errors since each $`j^\sigma`$ has the box law. For fixed $`j'`$ the product of these approximated factors is now a restricted test in $`j`$ up to bounded scaling. In every such factor some coordinate is fixed and the complexity is uniform in $`j'`$. Orthogonality of $`Q_N(j)`$ against these tests is uniform by choosing worst sections along any violating subsequence. Send the approximation errors to zero after the limit. This proves (1).

Repeated Cauchy–Schwarz in the $`d`$ coordinates, as in [the differencing estimate](inverse.md#2-completion-after-differencing), bounds

```math
\left|\mathbb E_j Q_N(j)\prod_i a_i(j_{\widehat i})\right|^{2^d}
```

by the left side of (1) for any one-bounded $`a_i`$. Hence $`Q_N`$ is orthogonal to $`f_N`$ and to $`g_N`$ by the restricted approximation, so also to $`r_N`$. Since $`r_N`$ is orthogonal to $`P_N`$, the claim follows.

As in [the error estimate](../row-colors/transfer.md#2-errors-and-cancellation), the squared $`L^2`$ approximation cost at a chart column in the original, auxiliary or independent phase law is bounded by a constant times the box cost. This estimate uses only that $`\prod_i L_i\asymp N`$ and no nonzero bounded index can give a character trivial on either relevant phase torus. Here the latter assertion follows from the joint exclusion and $`M\to\infty`$. Thus after using fixed restricted approximants the [unweighted comparison](frames.md#1-phase-laws) applies to the products with a distinguished residual. Return to the actual residual in the independent calculation and apply [the isolated-line cancellation](../ray-colors/colors.md#3-cancellation-on-a-line) using full orthogonality. This also gives the approximation at an individual column. The proof never requires an approximation of the table entries by regular functions of their scaled variables.

## 2. Coefficients on the smaller systems

The [surviving-column argument](../ray-colors/shifts.md#3-the-surviving-columns) removes offsets and needs the corresponding coefficient observation on the smaller system. We give the extension of [the coefficient check](../row-colors/transfer.md#3-coefficient-observations-on-the-reduced-systems) to all $`d`$ tables.

For every fixed list of layers use the direct product of the specialized nilpotent targets of the restricted approximant. Each factor map omits a designated coordinate. In the [lower central series reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) use the diagonal mesh $`\operatorname{diag}(1/L_i)`$ for the coefficient bounds. This is equivalent to the physical mesh $`B`$ because the unit column matrix and its inverse are bounded. We may pass to a subsequence where these matrices converge.

At each homogeneous degree group the monomials by their exact coordinate support $`I\subsetneq\{1,\dots,d\}`$. Split every new scalar polynomial into these groups before scalar elimination and keep the old independent scalars. Within each support group use the ordinary integer-coefficient lattice in the independence test. Indeed projection onto that group preserves the lattice and cannot increase the maximum physical coefficient for the diagonal mesh. A bounded physical combination of the full list modulo the integer lattice would therefore give such a combination on one group with a nonzero coefficient vector. Consequently the union of the separately independent lists is independent.

A group $`I`$ is used in a given target only if $`I`$ avoids its omitted coordinate. Take rational bases and lifts separately on the product factors. Then all replacements by retained homogeneous scalars, bounded physical polynomials and rational corrections have the prescribed support in each target. When passing to the next central stage, the group law creates no mixing between targets. Within a factor the new products of terms still omit the designated coordinate. This verifies the requirement inductively, even if the same monomial is used in more than one target.

In [the evaluation on a grid of columns](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors) one can use product periods clearing all fixed denominators. Evaluation of the projected coefficient data on the retained columns thus uses exactly maps omitting one coordinate in each target. Continuous approximations to the projected coefficient tests are readable by the allowed tables on the smaller system. This proves the second closure property.

## 3. The moments and the height reduction

Now apply the [transfer with prescribed relations](../single-kernel/transfer.md), also allowing the earlier factors of [the joint comparison](../row-colors/transfer.md#4-transfer). The auxiliary law is a product by the direct-sum hypothesis. The length of the new generator in the smoothing coordinates is $`O(M/N)=o(1)`$, so the quotient separation, density estimate and phase perturbations are unchanged. Dropping a factor or offsets preserves the tests and hypotheses. All prime operations on a fixed finite block use only finitely many rational chart columns on compacta. Section 1 gives the unweighted comparisons and isolated-line cancellation for every required even moment, and §2 gives the projection in the induction on the surviving columns. All steps concerning the sparse counts themselves use the earlier ordinary and nilmanifold moment estimates, with the [five-prime substitution](../three-omissions/applications.md#1-at-the-endpoint) as in the cited joint comparison. Finite approximation extends the identities to countably many observations.

The [selection rules at arbitrary heights](../row-colors/application.md) extend as follows. For any coordinate $`i`$ the membership rule may be a union of boundedly many intervals in $`j_i`$ depending arbitrarily on $`j_{\widehat i}`$ and the fixed layer. This includes arbitrary tests on the latter indices. Use bounded Boolean combinations of these rules over all $`i`$, allowing fixed residue subgrids. At fixed mesh size $`1/K`$, replacing an interval rule by its majority value on each cell in the $`i`$th coordinate makes $`O(L_i/K)`$ errors on each fiber. Thus it changes $`O(N/K)`$ indices, as $`L_i\to\infty`$ and the number of fibers is $`O(N/L_i)`$. The bits for the finitely many cells use permissible tables, and the cell boundaries are read from the ordinary horizontal position up to null sets as in that proof. Each speed prefix and each of the finitely many bins for a shift adds only interval restrictions.

In the [integral pullback after height reduction](../translated-colors/outside.md#3-integral-presentations-after-the-height-reduction), each divisibility requirement still cuts a bounded union of residue subgrids on surviving layers, since a diverging modulus on any one coordinate would leave $`o(N)`$ labels. The offset substitution and speed scaling there leave the horizontal indices, the normalized lengths and the prescribed horizontal relations unchanged. The upper size bound cuts another interval on each fiber. The joint exclusion and polynomial height bounds therefore hold on the restricted presentations exactly as in that pullback. Passing to the finite approximations and then using the moment argument of [the selection rules](../row-colors/application.md) proves the stated application.
