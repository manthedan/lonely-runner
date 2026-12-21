# Determinants with a real window and a congruence

[Main results and proof index](README.md)

This note supplies the algebraic inputs to [the short-path comparison](mixed-record.md). We use the notation of [the path matrix](../central-unbounded/matrix.md#1-statement) and set

```math
A=(p+q)/2>0.
```

Here $`p,q`$ are the exponents of the numerator and denominator. Consider any fixed ordered row labels with a common column. Their block is known from the row labels. Work on common columns with their slopes units in one projective class modulo $`P`$, coprime to the block modulus $`M`$. Take $`P=1`$ for no earlier information. Put

```math
x=[MLP],\qquad \bar x=x-\tfrac1{10}|p-q|.
```

We use limiting exponents throughout. For any finite-dimensional local estimate one may pass to a subsequence fixing the required limits, including those of $`M,L`$. Uniform conclusions follow for fixed positive margins, since a violating sequence permits such a passage.

## 1. Perturbing the slopes

Take the [weighted determinant setup](../ordered-slots/widths.md#1-the-normal-inequality), using $`k`$ slots with box widths $`d_iD`$ and fixed total $`hD`$, $`S=\sum d_i`$. Let $`n`$ be the monomial count and $`w`$ the order lower bound there. Use the [normal procedure](../branches/normals.md#2-good-columns-and-short-vectors) on the rational slopes $`a_i/b_i`$, now in reduced form, at short-vector cutoff $`N^\delta`$. It uses exactly the same diagonal $`\operatorname{diag}(1/b_i^2)`$ and signed product labels $`a_i b_i`$. It depends only on the local labels, earlier class and fixed matrix. When $`x>2A`$, its good-column inequality becomes

```math
xw\le D n\big(S A+(h-S/2)(p-q)\big)+(x-2A-\delta)J, \tag{1}
```

where $`J=\sum_{j\ge1}\dim V_j`$ and $`V_j`$ is the space of rational polynomials on the monomial slice vanishing to order $`j`$ or higher on all good columns. We need (1) only for a nonempty good set.

Here is the verification. Choose integer perturbations $`a'_i,b'_i`$ satisfying

```math
a'_i b_i-a_i b'_i=MP,\qquad |b'_i|\le b_i,
  \qquad |a'_i|\le N^{x-q+o(1)}.
```

This is possible by solving for $`b'_i`$ modulo $`b_i`$ and using $`x>p+q`$. Put $`\widetilde a_i=a_i+t_i a'_i`$ and similarly for $`\widetilde b_i`$. In each evaluation column take coefficient vectors, as polynomials in the separate $`t_i`$, of the integral entries

```math
\prod_i \widetilde a_i^{e_i}\widetilde b_i^{d_iD-e_i}.
```

Each slope as a linear fractional map is invertible at zero with derivative $`MP/b_i^2`$. Consequently the greedy coefficient order sum for a basis is $`J`$, by [the derivative argument](../jet-height/second.md#4-multiplicities-at-the-original-columns).

Modulo $`MP`$ the perturbed pairs remain on the same congruence lines since $`b_i`$ is a unit there. The slopes have a common projective class for this modulus by CRT and the path congruence. Scale by row and column units so the numerator equals the denominator modulo $`MP`$, using the fixed total degree as in [the rectangle determinant](../height-cap/determinant.md#2-orders-in-an-integer-determinant). The binomial expansion then proves divisibility of any such determinant by $`(MP)^w`$. The order bound uses the binomial vectors on the slice, including when the coefficient vectors come from different orders at one point. The same divisibility holds for integral combinations of direction derivatives.

In the real estimate, an original numerator costs $`p`$, an original denominator $`q`$, and a first-order term in either coordinate costs at most an additional $`x-2A`$. When $`L>1`$ write $`T_i`$ and $`T_j`$ for the row and column keys. Expand around $`\widetilde b_i T_j/T_i`$ in place of $`\widetilde a_i`$. The constant term of the difference costs at most $`N^{p+o(1)}/L`$ by the real estimate in the matrix. Its linear term is

```math
a'_i-b'_i T_j/T_i
  =MP/b_i+(b'_i/b_i)(a_i-b_i T_j/T_i)
```

and costs at most $`N^{x-q+o(1)}/L`$. Thus each difference factor gains $`1/L`$. Indeed the row factors $`\prod T_i^{-e_i}`$ and column factors $`T_j^{hD}`$ in the binomial expansion are consistent with these costs since $`T_j/T_i`$ has exponent $`p-q+o(1)`$ throughout. The same order sum $`w`$ gives the gain $`L^{-w}`$. At $`L=1`$ the direct size bound suffices.

Finally the normal procedure replaces the integral directions by real directions of length $`O(N^{-\delta})`$ in the real bound, leaving the determinant unchanged. To recall the reason, the span of transformed gradients of the equations of orders below $`j`$ captures the order-$`j`$ pairing with $`V_j`$ in each direction, because lower derivatives vanish and the slope derivatives have a common multiple of the indicated diagonal. Thus projecting an input to the full transformed gradient span changes its order-$`j`$ column by lower-order columns. A good column has a basis of projected integer directions of length $`O(N^{-\delta})`$ by duality as there. Greedy selection in increasing order gives the same determinant after replacing each input by its projection. Consequently its upper bound is

```math
N^{D n(hp+(S-h)q)+(x-2A-\delta)J+o(1)} L^{-w}.
```

Comparison with the divisibility proves (1). All spaces, basis equations and tests have the original polynomial height bounds because the slope entries themselves have polynomial height. The possibly much larger keys are only used in estimates.

## 2. Testing lower thresholds

The earlier local arguments are usable whenever $`\bar x> f A`$ at their reported thresholds $`f<3`$. Two details concern replacing the exact exponent by a smaller one and using slices away from their midpoint.

For each central slice of equal widths, $`J\le w`$. In fact take a single good column. Its slope entries are nonzero. The matrix of partials through order $`j`$ evaluated there has, after invertible row and column scalings, the rank of the binomial vectors of degree at most $`j`$ on the monomial slice. For $`j\le hD`$ this rank equals the coefficient $`n_j`$ of degree $`j`$ in the box generating polynomial. To see the lower bound, on the vector space with basis $`v_e`$ indexed by all integer points of the box, use the operators

```math
U v_e=\sum_i(e_i+1)v_{e+\mathbf e_i},\qquad
T v_e=\sum_i(d_i D-e_i+1)v_{e-\mathbf e_i}
```

omitting out-of-box terms. They are adjoint for squared norms $`\prod_i\binom{d_iD}{e_i}`$ and $`TU-UT`$ acts on degree $`j`$ by $`SD-2j`$. Thus $`U`$ is injective below the middle. The powers $`U^{hD-j}`$ on degree $`j`$ give precisely the binomial coefficient vectors up to a factorial. This proves the rank assertion, using also the earlier upper bound by raising degrees. Summing the deficiencies through degree $`hD-1`$ gives $`w`$ at one column, hence $`J\le w`$ for the collection.

Thus (1) for central slices remains valid at any smaller exponent $`x_0`$ in place of $`x`$. For the unequal slices in [the ordered argument](../ordered-slots/volume.md#1-sections) one needs the inequality only after obtaining the clipping bound $`J/(Dn)\le M_0+o_D(1)`$, where $`M_0`$ is the reported section mean. In that case

```math
\frac{w-J}{Dn}\ge W-M_0-o_D(1)>10|h-S/2| \tag{2}
```

for the off-center shapes. For example the two noncentral shapes have $`|h-S/2|=3,1`$ respectively, and $`W-M_0>30,10`$ by the same volume calculation. This is unchanged by taking complements, which is necessary for the two possible orientations. For the middle slice with unequal widths the first inequality still gives a positive lower bound. Therefore, in all uses of (1), we may put any $`2A<x_0\le\bar x`$ and deduce

```math
x_0 w\le D n S A+(x_0-2A-\delta)J. \tag{3}
```

For the off-center shapes one may first derive the clipping bound conditionally on the absence of local success, and only then apply this implication. The clipping bound itself is algebraic and uses no determinant inequality.

## 3. The permissible local tests

At each column use neighboring rows weighted by the rescaled entries from [the selection in the matrix proof](../central-unbounded/matrix.md#3-a-family-of-columns-with-one-extra-residue), through (5) there. We assume $`r-t\ge A`$. The signed product labels $`a_{ij}b_{ij}`$ have height at most polynomial. Each value determines the slope up to subpower many choices by divisibility, so also the row up to subpower many choices by the keys. Individual weights are at most one. Thus the total weight per column has exponent $`r-t`$ and atoms have weight at most $`N^{o(1)}`$. Multiplication by $`N^{A-(r-t)}`$ gives exactly the hypotheses on the label weights in [packing](../branches/packing.md) and [the radial restriction](../nine-rows/tangent.md#1-a-restriction-on-the-row-labels) with exponent $`A`$. The exclusions concern products of a fixed number of these weights. Their relative cost is unchanged by this multiplication.

For clarity, the radial determinant in [the preliminary argument](../branches/prior.md#1-equations-on-all-projections) also uses (3). This follows by projecting away only the direction of the product labels in §1, using [the radial calculation](../nine-rows/tangent.md#3-using-these-directions-in-the-determinant) with the common derivative multiplier $`MP`$. The spacing, atom and exceptional tuple tests in these local arguments use only the signed product labels. None requires the numerators and denominators separately to have exponent $`A`$.

We can therefore use the following results on a long homogeneous block at the stated thresholds. Write $`X`$ for any effective combined exponent with $`2A<X\le\bar x`$. Wherever a result requires a strict upper bound $`3A`$, use a smaller $`X`$ between the stated lower threshold and $`3A`$. This is justified by (3).

* The [initial nine positions](../four-branches/recovery.md#1-first-test-on-nine-positions) are available for $`X>2.672 A`$.
* For $`k=6,7,8`$ use [the ordered local assertion](../ordered-slots/widths.md#2-the-local-assertion) at $`X>f_k A`$ with

```math
f_6=2.973012,\quad f_7=2.820075,\quad f_8=2.71739.
```

Here the available exponent for packing is $`A`$ itself. All tests including [simultaneous root changes](../ordered-slots/order.md) are polynomial tests in the actual slopes and bounded lists of homogeneous equations of bounded degree and polynomial height. The preceding sections supply their determinant and exclusion inputs.
* The older [two-omission local assertions](../fourth-stage/recovery.md#1-two-omitted-positions-on-six-rows) on $`k=6,7,8`$ use $`X>c_k A`$ at the constants there. Finally, when $`X>c_6 A`$ the [ordinary derivative estimate](../jet-height/second.md#1-the-statement) on six positions applies since $`c_6>374/127`$. This last case uses (3) with no projection and $`\delta=0`$.

The bounded lists are made before selecting the next prime, using the local labels and only their previously known projective class. The fixed matrix is used for all such lists, so no choice of the current common column or extra row positions enters their construction. In particular the terms $`T_v`$ and the bounds involving $`L`$ enter the determinant estimates, not the lists.
