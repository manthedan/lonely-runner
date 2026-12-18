# Reducing the four-column test to a geometric model

[Main results and proof index](README.md)

We prove the reduction for [the main theorem](README.md#1-the-four-column-condition). A dense restriction of the incidence graph means one with $`N^{2-o(1)}`$ edges. One may pass to subsequences freely, starting from a hypothetical failure of the conclusion by a fixed power.

## 1. The projective ratio spaces

A rational product of a row term and a column term on a dense restriction suffices by [the rectangle argument](../marker-lifts/curve.md#1-two-reductions). The same argument settles $`M>N^5`$, so take $`M=N^{\mu+o(1)}`$, $`2+\xi\le\mu\le5`$. We reduce all the fractions.

We first describe the reduction on a dense incidence graph. Section 2 specifies the incidence graphs to which to apply it while preserving the witnesses for the four-column condition.

By [projective completion](../marker-lifts/projective.md#1-a-projective-completion-without-a-rank-assumption) on a dense restriction the fractions are given by a rational function $`\kappa`$ on a product of fixed-dimensional labels. Work over the field $`E`$ of sequences of rationals of polynomial height in a nonprincipal ultraproduct. Use [the selection of models](../cube-charts/pair.md#1-choosing-the-geometric-setting) in two modes, including the original indices if necessary. This gives smooth projective geometrically integral models $`X_0,Y_0`$ over $`E`$. Each has a dense set of $`E`$-points from labels. Throughout this chapter a statement on a general tuple means a statement on a nonempty Zariski open. Delete isolated labels and prune to minimum degree $`N^{1-o(1)}`$.

Here are the properties of this setup we will use.

* Every proper closed subset of either model or of a fixed product of the models contains only a power-saving fraction of the corresponding list of labels or tuples, with a uniform saving for bounded degree. Indeed minimizing the sum of the two dimensions on dense restrictions gives the assertion on either side. For a fixed degree a witnessing polynomial on a full-exponent list can always be chosen over $`E`$ by taking minors. On a product, expand a polynomial in a basis of functions of the last variable and apply the assertion first to that variable and then recursively to the coefficients.
* One may pass to a smooth projective model of a rational image of either factor, discarding labels outside the fixed opens as needed. This retains nonconcentration by pullback, including its uniform version by the same minors test. Fixed rational expressions over $`E`$ give polynomial-height rational presentations at finite labels. Polynomial identities transfer on the corresponding opens by clearing denominators. Geometric calculations over $`\bar E`$ will be used for ranks, intersections and identities. They need not give rational coefficients.
* In particular all these properties hold on further full-exponent restrictions of a label list, with repetitions allowed in the image. Countably many estimates for fixed parameters can be implemented by a diagonal choice. One first imposes any fixed finite number with the prescribed margins, then increases that number sufficiently slowly.

Choose reference points $`x_*,s_*`$ over $`E`$ and normalize

```math
R(x,s)=\frac{\kappa(x,s)\kappa(x_*,s_*)}
{\kappa(x,s_*)\kappa(x_*,s)}.
```

On either mode take the rational image given by finitely many general evaluations of $`R`$ in the other variable, with a smooth projective birational model. Denote the resulting **projective ratio spaces** by $`X,Y`$. Thus each represents functions of the other variable up to a common scalar. We explain why finitely many evaluations suffice, and why these images still carry the kernel.

On affine opens present $`R`$ as a ratio of two finite sums of products of functions of the two variables. To compare two row functions, their cross difference after clearing the denominators lies in a fixed finite-dimensional space of functions of the column variable. Evaluations at sufficiently many general $`E`$-points separate this whole space, by taking successive points where a remaining nonzero function is nonzero. Hence equality of the recorded values gives equality of the corresponding functions wherever the comparison is defined. The same argument applies to columns. Consequently $`R`$ is constant on the geometric generic fibers of the product of the two image maps, so it descends to a rational function on $`X\times Y`$, still denoted by $`R`$. For this descent one may use the equalizer of the two maps from a field extension $`L/K`$ to $`L\otimes_K L`$, where the extension is that of the two function fields. The tensor product is reduced in characteristic zero, and agreement on the geometric generic fibers gives equality in it. The equalizer is $`K`$, by expanding in a vector space basis.

We can now write the fractions on the remaining edges as

```math
a_{ij}=u_i v_j R(x_i,s_j), \tag{1}
```

where $`x_i\in X`$, $`s_j\in Y`$ come from labels, and the separate nonzero rational factors have polynomial height. Generic ratios $`R(x,s_j)/R(x,s_0)`$ for finitely many reference columns give a birational map on $`X`$. In detail, equality of the ratios implies proportionality of the two row functions by the same cross-difference test. The normalization at $`s_*`$ removes the proportionality. Thus the ratios separate points on a dense open, which gives birationality in characteristic zero. The column statement is the same. The reference may vary on a dense open, since the cross-difference test with a proportionality scalar uses the same finite-dimensional function space.

## 2. The test and the split case

We must keep enough incidences belonging to the same four-tuples when passing to a projective completion. Call the $`N^{5-o(1)}`$ choices of a row and four incident columns in the hypothesis **witnesses**. Regard the four column roles as separate copies of the original list.

For the first role, discard witnesses on pairs of a row and the indicated column having too few extensions, so that every retained pair occurs in $`N^{3-o(1)}`$ witnesses. For example if there are currently $`A`$ witnesses, use cutoff $`A/(2N^2)`$, losing at most half. Apply projective completion on the resulting dense incidence graph of pairs. Keep all witnesses over its retained pairs, still $`N^{5-o(1)}`$ witnesses. Repeat in order for the other three roles. The earlier representations stay valid. All four completions now hold on the corresponding projections of one common set of $`N^{5-o(1)}`$ witnesses.

For the model selection in Section 1 combine the four lists of row coordinates into one row vector per row. Minimize the sum of the five closure dimensions over full-exponent restrictions of the witness set and use one column model per role. Prune each vertex of each role to degree $`N^{4-o(1)}`$ in the witness set, for example by deleting vertices of current degree below the initial number of witnesses divided by $`10N`$. The proof of nonconcentration is unchanged. Every restriction of a single mode to $`N^{1-o(1)}`$ labels retains the full witness exponent by this minimum degree, and the assertion for products follows by induction as before. In particular a proper exceptional closed set of the four column parameters rules out only a power-saving fraction of all witnesses.

Write $`X_0`$ for the common row model and $`\kappa_\ell(x,s_\ell)`$ for each of the four kernels with its own column model. Suppose that for each $`\ell=1,2,3`$ the effective row space constructed in Section 1 for $`\kappa_\ell`$ has dimension at least three. Fix a general $`s_0`$ over $`E`$. For each of the other roles the functions

```math
\kappa_\ell(x,s_\ell)/\kappa_0(x,s_0)
```

as $`s_\ell`$ ranges over general $`E`$-points generate a field of transcendence degree at least three over $`E`$. Indeed their quotients contain the ratios of reference evaluations in Section 1. We can select one function from each of the three roles so that the three are algebraically independent. At each step all the functions of the new role cannot be algebraic over the field generated by the at most two previous choices.

For the bound $`D_0`$ in the test, the corresponding monomials of total degree at most $`D_0`$ are therefore linearly independent functions of the row. This last assertion persists on a nonempty open of the four column models, by a nonzero evaluation minor. There is a four-tuple there with $`N^{1-o(1)}`$ witnessed rows, since the exceptional tuples cost a power saving. The same monomials evaluated on these rows have full rank by nonconcentration. Indeed any loss of rank has a polynomial witness of bounded degree after clearing denominators, and a dependence at the finite labels can be chosen with polynomial-height rational coefficients by minors. This contradicts the prescribed nonzero polynomial for the four-tuple.

Consequently at least one of the three roles gives an effective row space of dimension at most two. Keep that incidence graph, with $`N^{2-o(1)}`$ edges by projection. Use the representation (1) for that kernel and denote its effective spaces by $`X,Y`$.

A space of dimension zero gives the rational product at once. In dimension one use [the curve proof](../marker-lifts/projective.md#3-the-dimension-one-case), which allows the row scalar in (1) and incorporates the column scalar into the chosen rational functions. This works with the roles interchanged as well. Thus in a remaining failure $`X`$ is a surface and $`\dim Y\ge2`$.

For a rational function on the smooth product, its zero and pole divisors are linearly equivalent and have no common divisorial component. Write $`\mathcal L`$ for their line bundle. After removing all components from the individual factors, the restrictions to the row surface at general columns give the moving zero and pole divisors $`P_s,Q_s`$. The line bundles $`\mathcal O_X(P_s)`$ and $`\mathcal O_X(Q_s)`$ vary by the same Picard twist, since the removed divisors on the row surface are fixed. The [product decomposition](../cube-charts/metric.md#3-a-hilbert-pairing) shows that this variation is constant exactly when $`\mathcal L`$ is an exterior product. In the decomposition, the nonconstant part is given by the homomorphism from the Albanese of the parameter variety to the connected Picard variety of the opposite factor. Thus nonconstant variation holds on both sides or on neither. Geometric splitting implies splitting over $`E`$ by using the rational origins and descent of triviality on the remaining factor of the decomposition.

If the bundle splits, the [split case of the lifting theorem](../marker-lifts/projective.md#2-the-split-case) applies. To check this despite the factors $`u_i,v_j`$, resolve the rational maps $`X_0\to X`$, $`Y_0\to Y`$ separately. The pullback of $`\mathcal L`$ splits. A common divisor acquired by the two pulled-back sections is also from a single factor. Indeed over dense opens each of the two dominant maps is flat, hence there the inverse image of the common locus of codimension at least two still has codimension at least two. A prime divisor in the remaining product complement is pulled back from one side. Removing such divisors and multiplying the ratio by rational functions of individual modes therefore preserves splitting for the original kernel $`\kappa`$. The same observation applies on subsequent birational models. In the opposite direction, a split bundle upstairs would imply splitting on the original smooth models by pushing the divisors down in the birational case.

We may consequently assume nonconstant variation. The proof now proceeds on [the row surface](surface-blocks.md#1-model-assumptions).

## 3. A sufficient condition using surfaces over the complex numbers

Suppose that on the given edges one has

```math
a_{ij}=w_i\,F_j(p_i)/G_j(p_i)
```

with nonzero evaluations. The $`p_i`$ lie on a complex projective algebraic set of dimension at most two and sum of component degrees at most $`\Delta`$ in a fixed-dimensional projective space. The forms in each pair have the same degree, at most $`K`$. All points, nonzero scalars and coefficients in this description may be complex, with no height restrictions. The set and all the data may vary with $`N`$, keeping $`\Delta,K`$ fixed.

On any four columns with common rows the three ratios can be expressed with one common denominator and numerators of degree at most $`4K`$, all homogeneous of the same degree. The monomials of total degree at most $`D_0`$ in these three ratios therefore have a common denominator and numerator degrees at most $`4KD_0`$. Homogeneous forms of any fixed degree $`n`$ on the algebraic set restrict to a space of dimension at most $`\Delta\binom{n+2}{2}`$. Indeed sum the bounds on the reduced irreducible components. On a component use a general hyperplane, which cuts a reduced section by Bertini in characteristic zero. Multiplication by the hyperplane section gives the exact sequence of line bundles, so the increase in the dimension of global sections from degree $`n-1`$ to $`n`$ is at most the dimension at degree $`n`$ on the cut. Starting with the degree bound for a finite set of points and summing twice gives the assertion.

Choose $`D_0`$ large enough that

```math
\binom{D_0+3}3>\Delta\binom{4KD_0+2}2.
```

This proves the four-column condition. Since the actual ratios are rational, one can use a polynomial over the rationals by taking a linear dependence of the evaluation columns. No interpolation of the original complex presentations is required.
