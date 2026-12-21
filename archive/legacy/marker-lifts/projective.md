# Projective completions and a geometric sufficient condition

[Main results and proof index](README.md)

## 1. A projective completion without a rank assumption

Take the [main hypotheses](README.md#1-statement) except for the matrix rank assumption. Reduce each pair $`B_{ij},C_{ij}`$ to primitive integral representatives. We work along subsequences, so one can start with any hypothetical sequence failing the main conclusion by a fixed power. As in [the proof of the theorem](README.md#2-dense-restrictions-and-integral-extension), we can assume $`N^{2+\xi}\le M\le N^5`$.

**Proposition.** On a dense restriction the projective pairs $`[B_{ij}:C_{ij}]`$ admit a bounded-rank completion with polynomial-height rational entries. Here one nonzero rational scalar per edge, multiplying both entries, is allowed.

This follows by the one-variable version of [the rational chart construction](../cube-charts/chart.md). We give the specialization because it requires no multiplicity assumption on the coefficients.

Take a generic tuple of one row $`y`$ and a growing sequence of columns $`z_1,z_2,\ldots`$, with all the pairs present, as in [the coding step](../cube-charts/chart.md#1-a-generic-rectangle-and-coding). Use representatives between 1 and $`M`$ for label values. For each fixed $`m`$ the number of choices with $`m`$ specified distinct columns and one row is $`N^{m+1-o(1)}`$ by the power mean on degrees. Consequently the identical countable diagonal choice gives genericity for all deterministic predicates used there. A true predicate on the chosen row and any finite set of $`m`$ opposing positions holds on $`N^{m+1-o(1)}`$ tuples. Write $`J`$ for the field of encoded polynomial-height rationals obtained on finitely many opposing positions with a subpower index, allowing access to the input system. The row value $`y`$ is transcendental over $`J`$ by distinctness and the genericity condition.

For any $`k`$ opposing positions use all rows incident to them. Write $`f_1,\ldots,f_k`$ for the corresponding ratios $`B/C`$. For $`k`$ sufficiently large in terms of $`\xi`$, there is a nonzero polynomial relation on them over $`J`$. Indeed take

```math
\mathcal E=\{e\in\{0,1\}^k:\textstyle\sum_i e_i=k/2\},\qquad
n=\binom{k}{k/2},\qquad w=kn/2-(2^k-n)/2
```

with $`k`$ even. Use the determinant with rows $`e\in\mathcal E`$ and columns the choices of the variable label $`y`$, with entries $`\prod_i B_i^{e_i}C_i^{1-e_i}`$. The [modular divisibility argument](../height-cap/determinant.md#2-orders-in-an-integer-determinant) gives $`M^w`$ dividing every maximal determinant of order $`n`$. Only the part of that proof for the auxiliary modulus is used, with modulus $`M`$ and units $`r_i=z_i`$ and $`s=1/y`$. It applies because the ratios are congruent to $`r_i s`$. Equivalently, scale rows and columns by units to replace $`B_i`$ by $`B_i/(r_i s)`$, expand the differences from $`C_i`$ and use the order sum bound there. Since $`w/(kn)\to 1/2`$, this forces vanishing by the bound $`N^{kn+o(1)}`$ on the determinant. Fixed-order minors on all common rows give the equation deterministically and with polynomial height, including if fewer than $`n`$ rows are present.

It follows that $`y`$ and all the ratios in the generic tuple generate a field of finite transcendence degree over $`J`$. Take a transcendence basis consisting of $`y`$ and finitely many ratios. The [uniform cover obstruction and finite extension argument](../cube-charts/chart.md#2-a-uniform-obstruction-to-small-covers) apply without change. Their hypotheses concern polynomial-height records obtained by fixed rules on the generic tuple, and their proofs use only the genericity above, with at most $`N`$ choices of the variable label when the opposing labels are fixed. The extension over the transcendence basis is therefore finite. Thus all ratios are rational functions of $`y`$ and finitely many of the ratios over $`J`$.

Choose a column position unused in those generators. The identity for its ratio transfers to a dense family as in [the chart construction](../cube-charts/chart.md#4-applying-the-observation-to-all-pairs). More explicitly, for every fixed positive rational $`\tau`$ the predicate with the coefficient index searched up to $`N^\tau`$, requiring all indicated edges, height bounds and nonzero denominators, holds on a full-exponent family. Pass diagonally to a subpower index bound and fix the index by pigeonholing. Now fix all opposing positions except the chosen one, retaining $`N^{2-o(1)}`$ edges. The numerator and denominator of the rational expression are polynomials of bounded degree in row records depending only on $`y`$, with polynomial-height coefficients depending only on the remaining column. Expansion into monomials gives the asserted projective completion.

## 2. The split case

Represent a projective completion by rational vectors of polynomial height in the two modes and a fixed pair of bilinear forms with polynomial-height coefficients, by linear algebra. Use [the choice of geometric models](../cube-charts/pair.md#1-choosing-the-geometric-setting) over the polynomial-height field $`E`$. As there, adjoin a constant coordinate and distinct integer indices to the initial affine labels, minimize the sum of the two closure dimensions on dense restrictions, prune, and pass to smooth projective birational models $`X,Y`$. The two dimensions are positive. A fixed proper closed subset of either mode or their product captures a power-saving fraction, and the projected row points under any fixed finite linear projection $`X\to\mathbb P^{\dim X}`$ satisfy the polynomial nonconcentration hypothesis of [the common-divisor theorem](../dense-endpoint/contents.md#1-a-common-divisor-theorem).

The ratios give a rational map $`X\times Y\dashrightarrow\mathbb P^1`$. Represent it by two sections $`s_1,s_2`$ of a line bundle $`\mathcal L`$ with common zero locus of codimension at least two. As in [the divisorial construction](../cube-charts/pair.md#2-removing-divisorial-content), take at each prime divisor the negative minimum order of the two rational coordinates, forming a Cartier divisor on the smooth product.

**Corollary.** If $`\mathcal L`$ is an exterior product $`\mathcal L_X\boxtimes\mathcal L_Y`$, the conclusion of the main theorem holds. This includes the case where either variety has trivial Albanese, by [the product decomposition of line bundles](../cube-charts/metric.md#3-a-hilbert-pairing), using rational points as origins. Thus for an unresolved sequence the mixed homomorphism between the Albanese of one mode and the dual Albanese of the other must be nonzero.

To prove the corollary choose projective embeddings and finite generating lists of sections $`P_a,Q_b`$ for

```math
\mathcal L_X^{-1}\otimes\mathcal O_X(k),\qquad
\mathcal L_Y^{-1}\otimes\mathcal O_Y(k)
```

for $`k`$ sufficiently large. The products $`s_\nu P_a Q_b`$ are sections of $`\mathcal O(k,k)`$ with common zero locus of codimension at least two. As in the cited construction they are given by bihomogeneous polynomials $`W_{\nu ab}`$ after $`k`$ is large enough, with integral coefficients of polynomial magnitude after common scaling. At all edges outside a power-saving exception,

```math
W(x_i,x'_j)=\pm g_{ij}(B_{ij},C_{ij})\otimes p_i\otimes q_j,
```

where $`x_i,x'_j`$ are primitive integral lifts of the labels on the models, $`p_i,q_j`$ are primitive integral representatives of the generating section evaluations, and $`g_{ij}`$ is the positive gcd of the entries of $`W(x_i,x'_j)`$. All the integers are polynomially bounded. The identity follows in rational trivializations and then by primitivity.

Use [the projection and specialization argument](../cube-charts/pair.md#3-a-projection-of-the-common-zero-locus) with one column variable. Over the function field of $`Y`$ the common zero locus has dimension at most $`\dim X-2`$. Under the fixed finite projection of $`X`$ its image therefore admits two coprime homogeneous vanishing forms. Powers of these pull back into the ideal generated by $`W`$ and the equations of $`X`$, by the Nullstellensatz on the cone. Specializing in $`Y`$ and clearing denominators as there gives two coprime integral forms per column of bounded degrees and polynomial height, both values at the projected row divisible by $`g_{ij}`$. Remove zero values and failed specializations with a power saving. Thus [the arithmetic factorization argument](../cube-charts/pair.md#4-arithmetic-factorization) gives

```math
g_{ij}=l_i h_j
```

on a dense family. Here there are at most $`N`$ columns, and the only extension of the common-divisor theorem used is the one for an integer dividing both values.

Fix a common sign and one nonvanishing coordinate apiece in $`p_i,q_j`$ on a dense family by pigeonholing. Each corresponding polynomial $`W_{\nu ab}`$ gives a bounded-rank matrix upon evaluation. Dividing by the signed row and column factors now gives bounded-rank rational matrix completions of the primitive **integral** representatives. The [main theorem](README.md#1-statement) applies to them.

## 3. The dimension-one case

The independent [curve argument](curve.md) also gives the conclusion when either model has dimension one, even for a line bundle with nonzero mixed homomorphism. Here is the passage to its hypotheses when $`X`$ is the curve. Interchange the lists and reciprocate the ratios in the other case.

Over $`E`$ take a birational plane model of $`X`$ by choosing a nonconstant rational function $`t`$ and a primitive element $`s`$ for the finite separable extension of $`E(t)`$. The plane equation of $`(t,s)`$ is absolutely irreducible by geometric integrality. Its polynomial-height rational specializations remain absolutely irreducible along the ultrafilter, as in [the finite extension argument](../cube-charts/chart.md#3-the-finite-extension-argument). Work on the fixed open sets of this birational map. The rational row coordinates on the plane model and the column coordinates give presentations of the ratio by a pair of rational expressions. Clear denominators and homogenize in the plane coordinates to obtain a pair of homogeneous forms in those coordinates of the same bounded degree for each column. Their coefficients and the plane points are rational of polynomial height on the sequence. Undefined maps, degree failures and zero evaluations cost at most a power-saving fraction by the nonconcentration choice of models. This gives the hypotheses of [the curve theorem](curve.md) with $`u_i=1`$.

Consequently a remaining counterexample must have both dimensions at least two as well as a nonzero mixed homomorphism.
