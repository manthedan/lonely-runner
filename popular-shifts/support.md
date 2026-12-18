# Equations on small sets of rows

[Main results and proof index](README.md)

## 1. Local assertion

Use [the determinant](determinant.md#3-a-space-with-prescribed-vanishing-order), including its notation $`k,\ell,d=k+\ell`$, $`p=[P]`$, $`\sigma=2k-\beta`$ and $`j\in\{5,6,7,8\}`$. Assume $`p\ge p_j`$ from the [numerical choices](numbers.md). We work with ordered tuples of rows incident to one common column. At each stage the list data consist of the specified row labels and their slope residues modulo the earlier modulus $`P`$, together with the fixed graph data. The column is unknown.

An equation is a nonzero homogeneous polynomial vanishing at the given slopes including the scalar $`X`$. It is active if all its participating partial derivatives are nonzero there. At least one ordinary variable participates, since a nonzero homogeneous form in the scalar alone cannot vanish at $`X`$. A success is an active equation involving at most $`j-2`$ ordinary variables. The lists of equations will have bounded sizes, bounded degrees and polynomial heights.

**Proposition.** Start with a sufficiently long fixed tuple of neighboring rows, making the exclusions of §2 before prime selection. On a sufficiently long block homogeneous for the finite patterns below we have the following.

1. Every $`j+1`$ positions have a success from their list.
2. Either every $`j`$ positions already have a success from their list, or on every $`j`$ positions there are active preliminary equations on each $`j-1`$ of them from that same list. Each preliminary equation uses all $`j-1`$ selected ordinary variables.

In this proof whenever we prepare equations we include their [active reductions](../jet-height/nested.md#2-preparing-a-list-of-equations), allowing factorization into irreducible polynomials over $`\mathbb Q`$ as needed. A nonzero equation can be reduced by taking partial derivatives that still vanish, selecting a vanishing irreducible factor and decreasing degree whenever any participating partial derivative vanishes. All these operations preserve the required degree and height bounds. Lists include all bounded choices, with smaller supports allowed.

## 2. Exclusions at one column

Use the ordinary and scalar cutoffs $`T=N^\delta`$ and $`S=N^{\delta+\sigma}`$, with $`\delta`$ from [the numerical choices](numbers.md). We have $`2\delta+\sigma<k`$.
The row weights at each column are $`N^{-\ell}`$ on the retained entries. Their sum is at most $`N^{k+o(1)}`$ by the [degree count](determinant.md#1-the-two-cases). Product labels $`h_i=a_i b_i/g_i`$ have subpower atom bounds. In fact both $`a_i/g_i`$ and $`b_i`$ divide $`h_i`$, and $`g_i`$ is subpower. Given $`a_i,b_i`$, the equation determines $`z_i`$ modulo $`|a_i|/(a_i,X)`$, of exponent $`k>\ell`$. Then $`y_i`$ is determined. The scalar label $`-v`$ is fixed at a column.

We use [packing](../branches/packing.md) with $`s`$ slots of rank $`r`$, $`1\le r<s`$, $`s-r\le2`$, both in its ordinary form and in the following version.

Suppose a block of $`K`$ ordinary labels together with the scalar admits rational rows $`v_i`$ of length $`r`$, with polynomial height of fixed exponent independent of $`K`$, every $`r`$ independent, and $`v_i b_*=h_i`$ for one common column $`b_*`$. Suppose on every $`s-1`$ ordinary positions together with position zero the rows have a nontrivial integral dependence with coefficients bounded by $`T`$ on ordinary positions and $`S`$ at zero. For $`K`$ sufficiently large the product weight of all such tuples of ordinary labels is at most $`N^{Kk-\eta}`$ for some $`\eta>0`$.

Use the first $`r`$ ordinary vectors as coordinate basis. Initially specify their labels and the vector at zero. In each removal use $`s-1`$ ordinary positions outside the basis together with position zero. Follow [packing §§2–3](../branches/packing.md#2-choosing-the-position-to-remove), writing $`v_j=a_j/q_j`$ in primitive integer coordinates with positive denominator. The signed integers $`m_j`$ there have $`|m_j|\le T`$ on ordinary indices, $`|m_0|\le S`$. Remove an **ordinary** index $`i`$ maximizing $`|m_i|`$ among ordinary indices. This maximum is nonzero because $`v_0`$ is nonzero. Arrange $`m_i>0`$ as there.

The modulus calculation is unchanged. Temporarily use $`l=s-r`$ and $`m_i=de`$ as in that proof. There are $`N^{o(1)}`$ choices of $`d`$ and of the known-prime factors of the dependence, and at most $`e^{l-1}d^l`$ residue tuples modulo $`de`$ for the other $`m_j`$. Each lifts in $`O_s(S/(de))`$ ways since only index zero has not been bounded by $`m_i`$. Summing in $`e\le T/d`$ now costs

```math
O_s\left(Sd^{l-1}\sum_{e\le T/d}e^{l-2}\right)
  \ll ST^{l-1}(1+\log T).
```

The recovered numerator vector $`a_i`$ determines $`q_i,h_i`$ up to subpower choices as in that proof. The resulting exponent per recovered position is at most $`2\delta+\sigma<k`$. The initial basis, scalar row and unreduced positions cost a fixed power independent of $`K`$, proving the claim. Ordinary packing uses $`2\delta<k`$.

Exclude these tuples on each required fixed subtuple. Also exclude any tuple with a nontrivial integral relation between $`j`$ ordinary product labels and the scalar whose coefficients are at most $`N^{\delta_0}`$ in absolute value on ordinary positions and $`N^{\delta_0+\sigma}`$ on the scalar. Here $`\delta_0`$ is the pilot cutoff in [the numerical choices](numbers.md). There are at most

```math
N^{(j+1)\delta_0+\sigma+o(1)}
```

coefficient choices, and each relation fixes one ordinary product label from the rest, as the scalar is nonzero. By the atom bound and $`(j+1)\delta_0+\sigma<k`$ this costs a power less than $`N^{jk}`$ in product weight. All exclusions use only boundedly many subtuple sizes, support sizes, ranks and height exponents. They cost a negligible fraction in the [incidence count](records.md#1-primes-and-incidences).

## 3. Equations on one fewer ordinary slot

Include the tests in this construction and those below in the bounded lists, padding a smaller tuple with additional labels when needed. Thin by finite Ramsey for success and its support pattern at each size, as well as the other finite colors below. Suppose there is no direct success using just $`j`$ labels.

Apply [the determinant procedure](determinant.md#4-differential-determinant) with the pilot cutoff. Every actual column is good in this procedure, since a short vector causing removal would give a forbidden relation in §2. By the [pilot inequality](numbers.md#1-the-determinant-tests) one has

```math
J>C_{\mathrm{pilot}}=(D+1)\sum_{r=1}^D r^{j-1}.
```

Choose a nonzero form in $`V_1`$ and an irreducible factor $`F`$ vanishing at the point. The factor must involve at least $`j-1`$ ordinary slots, by absence of success. If every retained derivative equation is divisible by $`F`$, all elements of $`V_l`$ are divisible by $`F^l`$. Indeed with smaller multiplicity $`q`$ in a basis element, the derivative of order $`q`$ in any variable occurring in $`F`$ has nonzero residue modulo $`F`$, by characteristic zero and irreducibility. Hence

```math
\dim V_l\le(D+1)\max(0,D-l+1)^{j-1}.
```

At least $`j-1`$ ordinary degrees of the quotient by $`F^l`$ are bounded by $`D-l`$, the remaining one by $`D`$. For each monomial the scalar exponent is fixed by homogeneity once all ordinary exponents are given. This gives $`J\le C_{\mathrm{pilot}}`$, impossible.

Take a retained derivative polynomial not divisible by $`F`$. To omit any one specified ordinary slot, either $`F`$ already omits it, or take the resultant with this other polynomial eliminating that variable. The resultant is nonzero by irreducibility and homogeneity of the two inputs makes it homogeneous in the remaining variables. It vanishes at the point. Since a smaller support succeeds, the active irreducible reduction gives an equation on all the other $`j-1`$ ordinary slots, with the scalar allowed. Call these the preliminary equations.

This proves part 2 of the proposition. Suppose also that no success is available even using $`j+1`$ labels. Up to a nonzero scalar, the preliminary equation on any $`j-1`$ positions is independent of which additional label completes them. Otherwise two nonassociate irreducible choices involving all those positions give a nonzero resultant eliminating one ordinary variable and hence a success on the remaining $`j-2`$ positions, using at most $`j+1`$ labels. Thus in tests on a $`j`$-tuple we can use the same preliminary equations by completing within that $`j`$-tuple.

## 4. The common matrix in the removed case

Now repeat the determinant procedure at the regular cutoff. Set $`r_0=j-2`$. Thin for good or removed on all $`j`$-tuples. Consider a removed block. Each preliminary equation gives a transformed gradient with full ordinary support. On any $`j`$ ordinary positions take two such gradients, omitting respectively distinct positions $`i,l`$. They are independent by the entries at $`i,l`$. Adding any further preliminary gradient there, or any gradient of the retained system at the removal, cannot give rank three. Otherwise cancelling $`i,l`$ would give a success by [the gradient projection criterion](../branches/normals.md#1-a-criterion-for-a-projected-equation), with only these $`j`$ labels used. Indeed undoing the common triangular transform preserves the vanishing of the two ordinary entries. Its diagonal entries are nonzero, and it is compatible under extending by zero, as proved in [the determinant calculation](determinant.md#4-differential-determinant).

Use these preliminary gradients as linear equations on formal product labels. A common kernel of dimension $`r_0+1`$ results, with any $`r_0`$ ordinary positions and the scalar as a free basis. Indeed one additional coordinate is determined by its preliminary equation with those $`r_0`$ positions. Two additional coordinates are then determined consistently with all the preliminary equations on their $`j=r_0+2`$ ordinary positions by the rank calculation. Change one ordinary basis position at a time. Each change is invertible by full ordinary support. For each outside variable the old and new descriptions agree on the $`j`$ positions consisting of both bases and this variable. Since all bases are connected by such exchanges, all preliminary gradient equations hold in this common kernel. The rows representing its coordinate functions in one basis have polynomial height independent of the block length, by solving for each ordinary position from one preliminary gradient. The kernel contains the product labels by Euler's identity. Each removed short vector annihilates it by the same rank calculation.

Thin for whether the short vectors have nonzero scalar coefficient. If so, the ordinary rows span the scalar row and hence have rank $`r_0+1`$. Thin by Ramsey for independence of $`r_0+1`$ ordinary rows. The rank cannot drop on any subblock containing $`j`$ positions, by the same short-vector relation. Thus every $`r_0+1`$ rows are independent on a long subblock, including choices with the scalar. This contradicts §2 with $`r=r_0+1`$, $`s=j+1`$.

If the scalar coefficients of the short vectors vanish, thin in the same way. The ordinary rows alone have rank $`r_0`$ or $`r_0+1`$ on the resulting long block, with every subset of that size independent. Restrict the representation to a basis of their span. It still has bounded polynomial height by minors, and ordinary packing applies with this rank and $`s=j`$. Both alternatives are impossible.

## 5. Orders in the good case

On a long block of good $`j`$-tuples use thinning to arrange common leading exponent sets for echelon bases of $`V_q`$ at each order $`q`$, taking the lexicographically smallest exponents in the order scalar, then ordinary positions from left to right. Choose $`r_0`$ ordinary positions and the scalar as free variables. Leave at least three extras in each of the $`r_0+1`$ gaps between the ordinary free positions including both ends. Use the preliminary equations on these $`r_0`$ positions with each extra. Impose all final derivative equations on these same free variables with any two extras.

Apply [simultaneous lifting](../simultaneous-roots/lift.md#1-a-common-algebraic-solution). A failed test gives a success, since each test uses at most one derivative equation and the preliminary equations at its two extras. The scalar is treated as a variable for lifting, even though its original value is fixed. A failed test would give a homogeneous equation vanishing at that original point, necessarily involving at least one ordinary variable. Thus every algebraically independent complex tuple at the free positions lifts simultaneously to a solution.

Use [the leading monomial argument](../branches/branches.md#4-the-bound-on-orders). In a block of $`K`$ ordinary positions take $`A_i=B^{K-i}`$ with the scalar at $`i=0`$, $`B>\max(D,E)+1`$. This realizes the same lexicographic order on all subtuples. Let the free values be algebraically independent and of the form $`\epsilon^{A_i}(1+o(1))`$ as $`\epsilon\downarrow0`$. Mark each extra with zero if its absolute value is at most $`\epsilon^{A_i}`$ and one otherwise. In each gap select two positions of one common sign. Pass to a subsequence with choices fixed, giving a word $`s`$ of length $`j-1`$.

For every $`1\le i<l\le j`$ insert two extras in the ordinary slots $`i,l`$, taken in order from gaps $`i,l-1`$ with the selected signs. At any leading exponent $`e`$ in the basis of $`V_q`$, use the basis element there with that exponent. Rescale each argument by its respective $`\epsilon^{A_i}`$ in the original block and remove the least power of $`\epsilon`$ from the polynomial. Invert the two normalized extra variables of sign one, if any, clearing denominators to power $`D`$. The limiting polynomial is a nonzero monomial, by the ordering of leading exponents. The normalized free coordinates, including the scalar, tend to one. The extra variables after these changes are bounded. Passing to a convergent subsequence, the monomial still vanishes to order at least $`q`$ at the limit. Therefore

```math
q\le |e_i-Ds_i|+|e_l-Ds_{l-1}|.
```

This holds for all placements because the leading exponent sets are common.

There is a further restriction on these leading exponents. Since every polynomial in $`V_q`$ belongs to the transformed order-$`h`$ space, all the leading exponents satisfy

```math
e_i+\sum_{a<i}(2e_a-D_a)\le M-h
  \qquad(0\le i\le j),\qquad D_0=E,\quad D_i=D\ (i>0).
\tag{1}
```

Indeed, the diagonal substitution by the labels preserves supports and carries the prescribed point to one with no zero coordinates. At each step take the least power $`e_i`$ of the current variable, in a nonzero homogeneous polynomial of degree $`M'`$ and order at least $`h'`$ at the current point. Divide out the current variable to power $`e_i`$. This preserves the order there, so $`e_i\le M'-h'`$. Set the variable to zero to obtain its nonzero coefficient at the least power. Taylor expansion in the discarded variable about its original value shows that the resulting order at the remaining point is at least $`h'-(D_i-e_i)`$. The degree drops to $`M'-e_i`$. Continuing in lexicographic order gives (1), also when the running lower bound on the order is negative.

At each possible leading exponent the number of orders $`q`$ for which it occurs is at most the minimum of $`|e_i-Ds_i|+|e_l-Ds_{l-1}|`$ over all $`i<l`$ in the ordinary slots. Summing only over the capped degree-$`M`$ exponents satisfying (1) gives $`J\le C_{\mathrm{clip}}`$, contradicting [the regular inequality](numbers.md#1-the-determinant-tests).

All thinnings above use only finite patterns, including the leading supports of echelon bases and the positions of the short-vector supports. The tests are fixed on local tuples first, so prime selection can impose all required nonvanishing conditions before thinning. The contradiction proves the local assertion.
