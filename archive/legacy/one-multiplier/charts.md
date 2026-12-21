# The dense proof with unequal exponents

[Main results and proof index](README.md)

We work in [the reduced setting](normalization.md#2-the-reduced-data). We use the argument of [A quadratic threshold for dense families](../cube-charts/README.md#2-normalization-and-projective-coordinates) and verify the changes in its hypotheses.

## 1. The rectangle determinant

The [projective chart construction](../cube-charts/chart.md) only needs the following replacement in its proof. In [§4 there](../cube-charts/chart.md#4-applying-the-observation-to-all-pairs), choose the number of rows large enough for the [rectangle determinant](../height-cap/determinant.md#1-setup) with the unequal exponents below. No multiplicities or coefficient gcds enter that determinant. The coding, finite extension and interpolation steps use polynomial heights, full edge exponent and nonzero coordinates, which we retain.

For this computation take $`x`$ as anchor, $`y_i`$ as rows and $`z_j`$ as columns. The same computation applies in every permutation, without any ordering of exponents. Write the equations as

```math
A_{ij}x+B_{ij}y_i=C_{ij}z_j
```

with signs absorbed. Take the row number $`k`$ and the even degree $`D_1`$ of the determinant, with the notation $`m=kD_1/2`$, $`n`$, $`w`$ as there. Its matrix entries are

```math
T_{ej}=\prod_i B_{ij}^{e_i} C_{ij}^{D_1-e_i},
  \qquad \sum_i e_i=m,\quad 0\le e_i\le D_1.
```

If nonsingular the same binomial expansion gives $`|\det T|\ge N^{\chi w-o(1)}`$, since the factors removed from rows and columns have subpower gcd with $`x`$. We need the upper bound

```math
|\det T|\le
  N^{mn(\beta+\gamma)-w(L-\chi-\alpha)+o(1)}.
```

When $`\chi+\alpha=L`$, this follows directly from the entries. Otherwise $`\psi+\beta=\zeta+\gamma=L`$. Multiply row $`e`$ by $`\prod_i y_i^{e_i}`$ and column $`j`$ by $`z_j^m`$. The entries become products of the factors $`C_{ij}z_j-A_{ij}x`$ and $`C_{ij}z_j`$. At degree $`s`$ in the terms $`A_{ij}x`$ the column has scalar multipliers of size at most $`N^{kD_1 L-s(L-\chi-\alpha)+o(1)}`$. The sum of these degrees for a nonzero term of the determinant is at least $`w`$ by [the degree count](../height-cap/determinant.md#2-orders-in-an-integer-determinant). Divide by the inserted factors of total exponent $`mn(\psi+\zeta)`$ to obtain the bound.

Consequently nonsingularity requires

```math
w(L-\alpha)\le mn(\beta+\gamma).
```

But $`w/(mn)`$ can be made arbitrarily close to one by the row and degree choices of [the chart argument](../cube-charts/chart.md#4-applying-the-observation-to-all-pairs). This contradicts $`L>\alpha+\beta+\gamma`$ in every permutation. Thus the required determinants vanish, and the projective chart follows on a full-exponent restriction.

## 2. The final argument

Use [the polynomial-height field and its subpower subfield](../cube-charts/README.md#3-from-a-projective-representation-to-a-sample), with the same choices of labels and geometric models on further full-exponent families. We have the bounded multilinear rank representation, primitive integer coefficients, distinct speeds within each mode and subpower speed gcds across pairs on the edges. These suffice for the [pair factorization](../cube-charts/pair.md), [uniform pair heights](../cube-charts/metric.md) and [modular sample](../cube-charts/sample.md). In detail, the first two steps concern the projective chart, using primitivity to retain the primitive coefficients after removing common content. In the modular sample the size bound on the primitive coefficients is used in the full tensor extension, and the subpower pair gcd conditions give the exceptional-pair bound. There is no need for a prescribed size of any individual coefficient.

If $`\theta=\max(\alpha,\beta,\gamma)<1`$, use the sharper bound $`N^{\theta+o(1)}`$ instead of $`N^{1+o(1)}`$ there. In [the extension step](../cube-charts/sample.md#1-extending-the-integral-tensor), with $`\eta`$ the sum of the three pair heights in exponent notation, the integral tensor is bounded on edges by $`N^{\theta+\eta+o(1)}`$. The [full tensor extension](../cube-charts/extension.md#1-making-the-full-tensors-integral) preserves that exponent on the product. Thus (2) of the modular sample has upper bound $`N^{\theta+3\tau+o(1)}`$. In [the simultaneous residue sample](../cube-charts/sample.md#3-rectangles-and-cancellation), take $`\epsilon,\tau>0`$ sufficiently small with $`\theta+3\tau+2\epsilon<1`$. The numerator $`a A'+b B'+c C'`$ there is a nonzero multiple of the sample prime of size $`N^{1-\epsilon+o(1)}`$, yet is bounded in absolute value by $`N^{\theta+3\tau+\epsilon+o(1)}`$. This is impossible.

Suppose now $`\theta=1`$. The samples are those of the cited proof. To apply its [descent proposition](../cube-charts/descent.md#1-statement), we need rigidity of replacement speed functions. If three such ratios do not all coincide with a common constant, no two coincide identically, by separation of variables and the given equation with no zero coefficient function. Thus on deleting proper closed exceptional sets they are pairwise distinct. As in [the original rigidity argument](../cube-charts/rigidity.md), evaluating the replacement functions gives rational labels of polynomial height and a second equation on a full exponent of edges. This contradicts [the one-multiplier argument](rigidity.md). Hence the required rigidity holds.

The [final cross-ratio calculation](../cube-charts/README.md#4-the-contradiction), using the [second version for triples outside the original family](../cube-charts/fraction.md#2-a-triple-with-a-prescribed-relation), gives two linearly independent relations at a sampled triple, one of height $`N^{o(1)}`$ and one of height at most $`N^{1+o(1)}`$. The largest sampled speed has exponent greater than one by [the reduced data](normalization.md#2-the-reduced-data), and the triple gcd is subpower. Their cross product is a nonzero integral multiple of the primitive speed triple, impossible at height $`N^{1+o(1)}`$. This proves both theorems.
