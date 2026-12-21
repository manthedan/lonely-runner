# Lines in a finite collection of classes

[Main results and proof index](README.md)

Use the [setting of the theorem](README.md#1-setting), keeping all of $`W`$ and just a fixed finite collection of structural parts. Use a fresh election within each retained structural class. For this chapter $`S,T,t`$ refer to these restricted lists, count and mean. We prove the theorem for them with an enlarged conditioning $`\mathcal Z`$ that includes the lattice data.

## 1. Columns and occupied lines

Use one merged presentation for each retained class. Recall that its extended columns take the form

```math
Y=(Bj,z,k),\qquad z=N(v\theta+n),\qquad
v=aBj+h^T k,\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

The selected labels use bounded horizontal boxes and finitely many fixed layers $`k`$. Take larger bounding boxes with null boundary. Use the [polynomial bounds on windows](limit.md#1-mergers-and-candidate-lines) and omit zero layers in dimension one. The different classes have pairwise noncomparable bases. Use uniform time modulo $`N!`$.

Work in a limiting law on the ordinary lattice charts. Each class has a countable family of rational lines in its integral frame. A line is occupied if some selected column in it has $`|z|\le1`$. Use separate families in separate classes. Write $`B_i`$ for the indicator of occupancy of line $`i`$. At each observation only finitely many lines can have a hit, since the bounding windows are compact.

We have $`T=\sum_i B_i`$. Indeed, on compact charts with fixed column choices the [election argument](../three-marks/moments.md#4-elections) identifies coincidences of rational centers within a class with proportionality of columns, up to a null event. Distinct selected speeds are positive. At a common center the longest interval contains the others, so a nonempty line has exactly one winning hit. The same argument works with all the bits specifying the selected horizontal indices retained in the joint extraction.

Take $`\mathcal Z`$ to include ordinary observations at all levels together with the countably many coefficient observations from [the construction for arbitrary colors on planes](../plane-colors/limits.md#1-building-one-system-of-observations). We use every required horizontal selection bit at a primitive column and its multiples. Retain all joint limits on a common further extraction. Any finite collection of these observations at fixed levels can be recovered in one simultaneous reduction there. We use the conditional law of the horizontal bits given $`\mathcal Z`$ established in that construction.

Conditional on $`\mathcal Z`$ put $`p_i=\mathbb E[B_i\mid\mathcal Z]`$. The following properties hold.

* Any three indicators on different lines are conditionally independent. Indeed in the same plane this is the [plane theorem](../plane-colors/README.md#1-the-law). Otherwise use [a line outside a plane](../three-marks/README.md#1-conditional-independence) and [pair independence](../pair-incidence/README.md#2-conditional-independence). This includes lines in different factors. In dimension one only lines using nonzero layers can contribute, so the [affine cases](../three-marks/README.md#3-horizontal-dimension-one) apply.
* We have $`\mathbb E[X\mid\mathcal Z,B_i,B_j]=m`$ for $`i\ne j`$. Use the [conditional first moment with a plane observation](../pair-sparse/README.md#1-statement). A single eligible line can be completed to an eligible pair. For a nonzero layer take a nonzero linear column and for two linear columns use $`d\ge2`$. The conditional means of $`X`$ and $`(X)_2`$ given $`\mathcal Z`$ are $`m`$ and $`m^2`$, by [the marked moment theorem](../marked-pairs/README.md#1-the-result).

For clarity about conditioning, we can use an increasing sequence of finite coefficient systems, each at all levels. Start with the listed tests defining the plane observations and include successively their fixed accuracy approximations. When enlarging a system, also include in the [simultaneous reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) the old middle polynomial maps as **group-valued** maps. Their factorization there is exact before taking any cosets. Thus for each fixed old period the resulting full observations recover their values modulo that period at all fixed integral chart columns, by [reading the right factor](../nil-marks/reduction.md#4-reading-the-right-factor) and [the recovery formula](../nil-marks/coefficients.md#2-the-observation). Use sufficiently divisible new levels and diagonalize over the old periods. The [finite interpolation grid](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors) then recovers all old coefficient levels. This construction is allowed in the plane argument, whose cancellation is tested against each finite observation system. Use the sigma field of the increasing union. The finite-system conditional identities pass by martingale convergence, including products of bounded conditional means.

For hits in a bounded window of a fixed chart there is only a finite list of possible columns. A hit on a given line uses just its primitive column's bits, including at positive and negative multiples, and the observed positions. Exhausting by compact charts gives the assertions for all the lines. As all choices are countable on the charts we may index the lines measurably using $`\mathcal Z`$. In particular we may sort the possible lines by decreasing $`p_i`$ and append zeros.

## 2. Applying a weight to a winning column

Let $`\ell(Y)`$ be the line of a column $`Y`$. We will apply a bounded continuous weight $`f(p_{\ell(Y)})`$ at each winning hit. The important point is that a fixed approximation to this weight can be tested at each original index separately.

On the selected columns in the bounding windows the weights can be approximated, with a uniform bound, by finite sums of tests of the following form, interpreted in the limiting law.

```math
g_N(j)\,1_{\{z\in I\}}\,1_{\{b\mid n\}}. \tag{4}
```

Here the layer is fixed, $`g_N`$ is a bounded deterministic function of the original horizontal index, $`I\subset[-1,1]`$ is an interval and $`b`$ is a fixed positive integer. Approximation means almost sure convergence at every candidate column in a common further extraction. The uniform bound applies to the combined weight.

First consider an arbitrary horizontal bit $`C_N(j)`$ on a fixed layer. Its conditional mean given $`\mathcal Z`$ at an integral chart column is approximable by horizontal marks. Indeed at any one of the increasing systems the [single-column formula](../pair-incidence/polarization.md#3-conditional-independence-and-one-column-laws) writes this conditional mean as a measurable function of

```math
Bj,\qquad j\in\widehat{\mathbb Z}^{\,d},
  \qquad\text{the coefficient restricted to this axis}.
```

The notation for the middle entry means the original horizontal residues at all levels. The last entry is read before taking limits from the original polynomial on multiples of $`j`$, by [the sampling formula](../pair-incidence/polarization.md#1-sampling-several-independent-horizontal-indices). All three entries depend on the original horizontal index alone. The single-column formula applies to nonprimitive integral columns as well.

On the bounded windows the expected counting measure of columns is finite. Approximate the measurable functions above in this measure by continuous functions of finitely many levels with values in $`[0,1]`$. These approximations are limits on the charts of deterministic horizontal marks, by the definition of the coefficient observations. Use martingale convergence as the systems increase. We get almost sure approximation at all the columns by taking a subsequence with summable integrated errors. The conditional means here are those of the same prescribed bit at every eligible column on the layer. No choice depending on the rest of the chart is needed for the approximating mark.

To apply this fact, fix the candidate $`Y`$ and enumerate $`r\in\mathbb Q\setminus\{0\}`$. Occupancy of its line is the union of the tests for $`rY`$. If $`r=a/b`$ in lowest terms with $`b>0`$, its test requires that

* $`rk`$ is an allowed layer, $`rj`$ is integral and the label at $`(rj,rk)`$ is selected,
* $`b\mid n`$ and $`|rz|\le1`$.

The first bullet is a horizontal bit, taken to be zero at every index outside the selection. For each fixed $`r`$ the stated integrality tests give exactly the allowed column in the chart, since all levels are retained. In particular an integral frame change preserves divisibility of the full index by $`b`$. These relations, including membership bits, hold also in the limiting law by retaining the countably many horizontal tests. Error endpoints are null for the column intensities.

For a finite union use inclusion-exclusion. Each intersection uses one horizontal bit for the whole first bullet and products of the displayed vertical tests, which are $`\mathcal Z`$-measurable. Conditional expectation and the preceding approximation therefore give finite sums of the form (4). Increase the finite union to get $`p_{\ell(Y)}`$ by conditional monotone convergence. Clip approximations to $`[0,1]`$ and apply $`f`$. This remains a finite sum of the same form. Indeed on each Boolean atom of the finitely many vertical tests the result is a deterministic horizontal mark. Expand the atoms back into intersections, using least common multiples for divisibility. Equivalently, approximate $`f`$ and clipping uniformly by continuous polynomial operations on the bounded range at each fixed truncation.

We will also include the test that the candidate wins. A competing smaller speed at its center must hit the bounding error interval, hence in the limit belongs to the same line. It corresponds precisely to a selected multiple $`rY`$ with $`0<r<1`$. Excluding a finite list of such multiples is itself a Boolean combination of tests (4). Taking the list to exhaustion gives the full winner test. All weights including this test can thus be approximated as above, with a bound depending only on $`\|f\|_\infty`$. Use a diagonal sequence on the finite column intensities if needed.

## 3. The two weighted formulas

Keep the original raw selected labels at every use of (4). Write $`R`$ for the total number of their raw hits in the window. All formulas in this section take place in the limiting law.

For the first identity of (2), sum over pairs of columns on distinct lines. Within a class these are the independent pairs. Across classes take the product of the respective single-column observations. Their intensity gives the product of the single means for any two tests (4), by [the pair formula with horizontal marks and numerator residues](../pair-incidence/positions.md#2-the-two-numerators). Indeed the two horizontal weights there are a product on separately sampled indices. For different classes one uses the product Haar law for the unmarked positions and [conditional independence of the two marks](../pair-incidence/README.md#2-conditional-independence) with ordinary observations. The single conditional densities then use only the corresponding horizontal positions and finite horizontal coordinates. These formulas apply with the deterministic horizontal selections included in the weights.

The count of raw ordered pairs on distinct lines is integrable by that formula applied without other restrictions. Thus we can pass by bounded domination from the finite expansions to the weighted winners of §2. Each occupied line then contributes once. The resulting single means are $`\rho(f),\rho(g)`$ by conditioning on $`\mathcal Z`$. This gives the first line of (2), including its equality with the probability expression by conditional independence.

For the second identity take a raw count with (4). First suppose $`g_N`$ is a horizontal selection. Use time $`\theta'=\theta/b`$. The vertical condition at the chosen structural labels becomes

```math
N(v\theta'+n')\in I/b,\qquad n'=n/b.
```

The sparse count $`X`$ at the old time becomes the sparse count for the speeds $`bw`$, $`w\in W`$, at the new time. Common multiplication preserves their winner masks, energy and pair heights. Moreover $`\theta'`$ is uniform modulo one since $`N!/b`$ is eventually integral.

Apply [the two sparse positions and one raw selection formula](../level-pairs/README.md#1-statements), Theorem 1, with this new sparse list and the unchanged structural labels. The formula has no hypothesis on pairs between the two lists. The structural horizontal selection is still arbitrary. Thus the expectation of $`(X)_2`$ times this raw count is $`m^2`$ times the count's mean. This use requires only the joint count law, even though other data at the original time were retained in the extraction. The result extends to bounded horizontal weights by linearity and uniform step approximation, extracting also the step tests when necessary. Indeed $`(X)_2 R`$ is integrable by the very same theorem on the full raw counts with $`b=1`$.

Use linearity again for the finite expansions. Their combined weights are uniformly bounded and converge at every candidate column. Domination by a constant times $`(X)_2 R`$ therefore proves the second identity of (2). As in the main limiting argument the identities for continuous functions determine the corresponding measures, giving also all bounded Borel tests.
