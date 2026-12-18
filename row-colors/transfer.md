# Conditional moments with overlapping tables

[Main results and proof index](README.md)

## 1. Unweighted tests

Use the [hypotheses of the theorem](README.md#1-two-tables-of-index-colors). For each new factor put $`L=N^{1/d}`$ and $`\delta_d=1/(100d^2)`$. On any subsequence we may extract further, for all factors in a fixed finite family, to obtain the following cases.

1. If $`M\gg N`$, drop its prescribed relation. A fixed reduction in the constant of the joint exclusion ensures that no nonzero multiple of this relation can occur in the box.
2. If $`M\le N^{1-1/d-\delta_d}`$, the [averaging theorem](../single-kernel/averages.md) applies with a fixed positive power margin.
3. Otherwise take $`M=o(N)`$ with $`M\ge N^{1-1/d-\delta_d}`$. Prescribe the relation in the auxiliary phase law and use the [one-row comparison](row.md) or the [two-block comparison](incidence.md#2-two-row-blocks).

The first two cases allow arbitrary full-index colors. For the third kind of factor the [auxiliary law](tail.md) has the ordinary Haar limit at every fixed principal level. It also agrees with the independent phase law up to $`o(1)`$ for continuous compact chart weights times products of the permitted colors evaluated at fixed rational columns $`v`$. Indeed the original index at such a column has horizontal part $`Tv`$ with $`T=(J,H)`$, and all its offset entries are fixed on the chart. Products of arbitrary colors on the first and second tables give exactly the multiplier (4) of [the two-block comparison](incidence.md#2-two-row-blocks). Linear phases can be split between the two tables. In dimension two we have only one arbitrary table, and all the linear phases on the omitted row combine as in (2) of [the one-row comparison](row.md). Fixed residue restrictions are constant on charts of a sufficiently fine level, and right changes of frame preserve row support. One may sum such products and take uniform approximations. This covers all continuous tests on the compact color spaces. Restrictions by ordinary events with null boundary use ordinary Haar convergence and boundedness.

We need a decomposition of the colors with a cancellation property on a line of columns. Combine all proportional columns in a factor as in [the decomposition on a box](../ray-colors/colors.md#2-approximation-on-the-box). On splitting fixed residues, each resulting argument on a line is an integral horizontal index $`j=Tu/b_0`$ for a nonzero fixed integral column $`u`$ and positive integer $`b_0`$. Any rational multiples of this value are absorbed in the functions of the same blocks. The index box is a fixed product box in the scaled coordinates $`j_i/L_i`$, large enough for all evaluations on the chart.

### One arbitrary table and linear phases

In the one-table case we obtain factors

```math
f_N(j_I)e(\alpha_N^T j).
```

Use the [color decomposition](../ray-colors/colors.md#2-approximation-on-the-box) on the index box in the coordinates of $`I`$, with volume parameter $`N_I=\prod_{i\in I}L_i`$. Write $`f_N=g_N+r_N`$, where the structured approximants are fixed-complexity nilmanifold tests on $`j_I`$ alone.

The lifted residual $`r_N(j_I)e(\alpha_N^T j)`$ on the whole index box is orthogonal to all fixed-complexity nilmanifold tests in $`j`$ with mass $`1/N`$ per site. Indeed for each fixed choice of the omitted coordinate the resulting test in $`j_I`$ has complexity bounded uniformly, since the coefficients of the polynomial sequence may be arbitrary. The error is uniform by picking the worst slice on any violating subsequence and applying orthogonality there. Summing over the slices costs a bounded factor because $`N\asymp N_I\prod_{i\notin I}L_i`$. The ordinary box $`L^2`$ approximation errors lift with the same bound. The lifted functions may be cut off on the full box when using the independent-law estimates, by taking it large enough to include all the actual evaluations on the chart. On the chart itself one still evaluates only the displayed factors without needing any extra index cutoffs.

### Two arbitrary tables

We explain why the restricted observation class suffices for the projection step in the conditional transfer. In a horizontal box write the variables as $`(x,y,w)`$ on the blocks $`B_0,U,V_0`$ respectively. Use the product probability measure on this box, which differs from the original normalized counting measure by a bounded scalar bounded away from zero. Call a test **restricted** here if it is a fixed-complexity nilmanifold test using polynomial maps on $`(x,y)`$ and on $`(x,w)`$ in separate target groups, followed by a bounded Lipschitz function of the two outputs. As usual fixed finite products, scalar combinations with projection to the unit disc, and conjugations are allowed by increasing the complexity. At fixed accuracy such a test is a bounded sum of products of separate continuous tests up to uniform error. The approximation can be made uniformly in the polynomials, by approximating on the compact targets, and uniformly for a fixed Lipschitz bound by a finite net.

After combining proportional columns and uniformly approximating continuous tests, each color on a line is a product $`f_N=F_N(x,y)H_N(x,w)`$ of arbitrary one-bounded functions. Perform [the ordinary energy minimization](../ray-colors/colors.md#2-approximation-on-the-box) using restricted tests in place of all nilmanifold tests. It gives $`f_N=g_N+r_N`$, with $`g_N`$ approximable in $`L^2`$ by fixed-complexity restricted tests and $`r_N`$ orthogonal to every such test. We claim that $`r_N`$ is in fact orthogonal to **every** fixed-complexity nilmanifold test on the full index box.

Here is a verification by conditional box averages. If the claim fails, along a further subsequence choose offending full nilmanifold tests $`G_N`$ and apply the same restricted minimization to them. Write $`G_N=P_N+Q_N`$ with $`P_N`$ approximable by restricted tests and $`Q_N`$ orthogonal to them. Then

```math
\mathbb E_{x,y,y',w,w'}
Q_N(x,y,w)\,\overline{Q_N(x,y',w)}
\,\overline{Q_N(x,y,w')}\,Q_N(x,y',w')=o(1). \tag{1}
```

Indeed in the last three positions replace $`P_N`$ by a fixed approximation, at arbitrarily small $`L^1`$ cost by boundedness and the product measure. For fixed $`y',w'`$ these three factors then give a restricted test in $`(x,y,w)`$ after scaling by a bounded constant. Each is a section of a fixed-complexity polynomial nilmanifold test in at most one of the two allowed variable blocks, so their complexity is uniform in the fixed values. The orthogonality of the first factor bounds the resulting average by $`o(1)`$, uniformly by choosing worst sections. Sending the approximation error to zero proves (1).

By two applications of Cauchy–Schwarz at fixed $`x`$ and then Hölder in $`x`$, (1) implies

```math
\mathbb E Q_N(x,y,w) A_N(x,y)B_N(x,w)=o(1)
```

for all bounded functions $`A_N,B_N`$. Thus $`Q_N`$ is orthogonal to $`f_N`$ and to $`g_N`$ by the restricted approximation. Also $`r_N`$ is orthogonal to $`P_N`$ by construction. Consequently it is orthogonal to $`G_N`$, a contradiction. This proves the claim.

## 2. Errors and cancellation

In chart products involving $`r_N`$ or $`g_N`$, first replace $`g_N`$ by approximants of **fixed** complexity. The following bound controls the errors directly in both phase laws.

On a fixed compact frame chart evaluating a fixed nonzero rational column, clear its denominator. For any prescribed value $`j`$ of the original horizontal index used by the test, the cleared column has original coordinates $`(b j,n,k)`$ with $`b`$ fixed and positive, $`k`$ in a bounded fixed list and $`n`$ integral. The cleared indices are integral after passing to the chosen residue class. The bounded vertical window requires

```math
|N(\theta b j+n+\phi k)|\le C
```

in the phase coordinates. Since $`|Bj|`$ and $`|k|`$ are bounded, for $`(j,k)\ne0`$ the vector $`(bj,k)`$ does not belong to the prescribed relation lattice for all sufficiently large $`N`$. Its character on the connected auxiliary phase torus is nontrivial, hence uniform modulo one. This also holds on the independent phase torus and under the original one-time law by the absence of bounded relations. The probability that a suitable $`n`$ exists is therefore $`O(1/N)`$. For $`(j,k)=0`$ the window forces $`n=0`$, impossible on a nonzero column. A compactly supported unfolded chart has bounded multiplicity by discreteness, so in each law the integral of a squared error at this column is bounded by a constant times its normalized squared error on the horizontal index box. The proof applies unchanged to fixed rational changes of column.

With the errors removed at fixed accuracy, each isolated-line test has the same unweighted integral as in the independent calculation up to vanishing error and the chosen approximation loss. Return to the original residuals in the independent calculation, then apply full nilmanifold orthogonality and [the cyclic inverse argument](../ray-colors/colors.md#3-cancellation-on-a-line). This gives cancellation for all required chart products. The same bound gives the single-form approximation.

## 3. Coefficient observations on the reduced systems

We check the additional closure needed in the [surviving-column argument](../ray-colors/shifts.md#3-the-surviving-columns). After dropping offsets we must read a projected coefficient observation on the reduced system. As usual we may specialize to the finitely many layers under consideration and take the direct product of the resulting groups.

### One arbitrary table and linear phases

The structured approximants originally use polynomial coordinates on $`j_I`$ alone and linear phases on the full $`j`$. Perform the [reduction into independent scalars](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) as follows.

First reduce the nilmanifold tests on $`j_I`$ alone using diagonal mesh $`\operatorname{diag}(1/L_i)_{i\in I}`$. This produces a scalar list of homogeneous polynomials on $`j_I`$ independent also for the full horizontal mesh. In fact if an integer combination plus an integral polynomial pulled back by $`B^{-1}`$ had bounded physical coefficients, restrict to

```math
x=Bj,\qquad j_i=L_i y_i\ (i\in I),\qquad
j_i=0\ (i\notin I).
```

The map in $`y`$ here has bounded norm, so this would contradict independence on the smaller mesh. The converging physical coefficients from that reduction remain bounded in the full physical variables because each row $`(B^{-1})_i/L_i`$ is bounded. Pass to a further subsequence for convergence.

Now append the full linear phases using the degree-one elimination of [independent scalar coefficients](../nil-marks/reduction.md#2-independent-scalar-coefficients), with the old list retained. Use a direct product of the old target with tori for these phases, working in their simply connected covering groups. The new retained full linear polynomials enter only the central additive factors. Old scalar directions may acquire components in those factors. This gives an admissible joint reduction because the old factorization is unchanged on projection, and all new components commute. The outside physical and bounded-denominator factors are handled on compacta and fixed congruence levels as in that reduction.

In the [evaluation grid](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors), the actual coefficient values at fixed integral columns therefore consist of polynomial nilmanifold tests on $`j_I`$ and linear phases on the full $`j`$. Indeed one may take a product period lattice in the target of the evaluation, clearing all fixed rational denominators on both factors. Projection onto a retained layer subspace just retains the same formulas on those columns. A continuous test on the projected coefficient space is therefore readable to arbitrary precision from the permitted colors on the smaller system. The permitted color statement is for arbitrary finite collections of phases, so the number of extra phases in a fixed approximation causes no difficulty.

### Two arbitrary tables

Take the direct product of the two nilpotent targets and perform the [central-series reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) in that product, with the full physical mesh. At every step we can retain independent scalars supported on the allowed blocks.

Use the diagonal mesh $`\operatorname{diag}(1/L_i)`$ when testing scalar independence and bounding the physical corrections. This gives equivalent coefficient bounds to $`B`$, as $`B\operatorname{diag}(L_i)`$ and its inverse are bounded uniformly. Pass to a subsequence on which these matrices converge. At each degree separate the monomials into three classes.

* Monomials involving only $`x`$ can occur in either target.
* Those involving $`y`$, and using only $`(x,y)`$, can occur in the first target.
* Those involving $`w`$, and using only $`(x,w)`$, can occur in the second target.

Split each new homogeneous polynomial accordingly and perform scalar elimination separately within each class, keeping previously retained scalars. The tests for independence use the full integer polynomial lattice even when working within a class. Indeed projecting the correcting integer polynomial onto a class preserves integrality and the bound on physical coefficients for the diagonal mesh. Conversely, a failed independence test on the union of the lists would project to one on at least one class with nonzero coefficient vector. Thus the resulting union satisfies the required full independence.

Choose rational central bases and lifts separately in the two targets. Directions for $`y`$ or $`w`$ monomials retain the stated support under all linear operations. The physical and bounded-denominator corrections likewise retain it as polynomials in the original indices, by the projections just described. At the next central stage the group law within either target creates only monomials in its own block. This proves the assertion by induction. Converging coefficients in the diagonal physical coordinates still converge after the bounded convergent change of variables above. Full linear phases are already included by multiplying the two block phases.

In [the evaluation argument](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors) use a product period lattice clearing the required denominators in each target. The coefficient values at the fixed integral columns are again separate marks of the two blocks. Projection away from offset layers has the same property by evaluating on the retained columns. Uniform approximation on the compact products gives precisely the permitted observation on the smaller system.

## 4. Transfer

Apply [the transfer argument](../single-kernel/transfer.md) with the [joint treatment of translated blocks](../translated-colors/README.md#2-joint-version). The auxiliary phase laws are independent across factors. The new arguments are needed only on blocks of the third kind in §1. The prescribed block in the third case has scaled length $`O(M/N)=o(1)`$ in its smoothing coordinates. The quotient separation, density bound and perturbation estimate consequently hold for the joint system. Dropping offsets or factors preserves the hypotheses. Fixed rational translations of the smaller parameter torus from the divided row preserve the auxiliary law. Changed-column products use the cancellation of §2, and the surviving-column induction uses exactly the projections just checked. The prime graph expansion involves only finitely many common-source rational columns at each fixed prime cutoff. Thus §2 gives the isolated-line estimates for every required even moment. All remaining bounds in the transfer involve the ordinary and nilmanifold laws or the original counts. The argument proves both formulas and permits countably many factors under the usual finite subsystem conditions.

For clarity, the exponent in these applications of the earlier proofs may always be taken to be the [fourth-stage exponent](../fourth-stage/applications.md#2-conditional-moments). The three-center bound, uniform integrability and additional lattice window estimate are available there with this hypothesis on the sparse list, as are the pair formulas for nilmanifold marks and critical relation length. The affine-row, transverse and translated-fiber arguments are unweighted calculations, with no restrictions on the sparse list. The transfer uses the pair exponent only through those earlier moment estimates.
