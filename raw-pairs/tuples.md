# From one row to tuples of arbitrary fixed length

[Main results and proof index](README.md)

We prove [Theorem 3](README.md#3-repeated-rows). Use a regular extremal family, and take a full restriction fixing the signs, regularizing again. The row exponents $`r`$ persist, since a full restriction has at most the old number of rows and degrees at most their old sizes. The original full count exponent is $`2+h`$. By the [row comparison](../raw-relations/rows.md#3-a-projection), all three coefficient exponents equal $`h`$.

## 1. Pair entries and projection tests

Fix an ordered row $`x,y,c`$ and use the labels and coefficients of Theorem 3. Put $`J=\gcd(x,y)`$. Use the two-dimensional vectors

```math
u_x=(c,0),\qquad u_y=(0,c),\qquad
u_{z_i}=(-a_i,-b_i).
```

For labels $`v,w`$ put

```math
D_{vw}=\frac Jc \det(u_v,u_w).
```

Thus

```math
D_{xy}=Jc,\qquad D_{x z_i}=-J b_i,\qquad D_{y z_i}=J a_i,
  \qquad D_{z_i z_j}=\frac{J(a_i b_j-a_j b_i)}c. \tag{10}
```

The last entry is integral since multiplying the determinant by either $`x`$ or $`y`$ gives a multiple of $`c`$. It is nonzero for different completions since otherwise $`z_i/z_j`$ would have height at most $`N^{h+o(1)}`$. The skew matrix has rank two by construction. The vector identities of cofactors give (7) since the linear form with coefficients $`x/c,y/c`$ takes every $`u_v`$ to $`v`$.

We first work with the $`N^{2+h+r+o(1)}`$ ordered pairs of distinct completions. We may impose the following properties on all but a proportion tending to zero.

* For every triangle on $`x,y,z_i,z_j`$, the three entries have exponent $`h`$ and pairwise subpower gcds.
* In the primitive equations of these triangles, the number of possible third labels at given first two labels and opposite coefficient is at most $`N^{r+o(1)}`$, in each order of positions. Count over all retained pairs, allowing a fixed number of triangle types and positions.

For the triangles containing both $`x,y`$, this follows from regularity, $`J`$ subpower and the [coefficient gcd theorem](../critical-rows/README.md#1-statements). To make the proportion assertion precise, any set of records of exponent strictly below $`2+h`$ gives pairs of exponent strictly below $`2+h+r`$. We can therefore impose every fixed positive tolerance outside negligible proportion, then let that tolerance decrease slowly.

For either triangle containing both completions we use the [extremal projection rule](../raw-walks/minimal.md#2-the-multiplicity-after-division). For example $`x,z_i,z_j`$ have equation

```math
D_{z_i z_j} x+J b_j z_i-J b_i z_j=0.
```

On every collection of pairs of exponent $`2+h+r`$, the projection gives $`N^{2+h+o(1)}`$ distinct records, with only subpower common factor on all but a negligible fraction. The same applies to $`y,z_i,z_j`$ by exchanging $`x,y`$. After primitive normalization all coefficient exponents must therefore equal $`h`$ up to errors tending to zero, by [the coefficient restrictions](../raw-walks/prepare.md#1-restrictions), which also give the pairwise gcds. Any exceptional set for a fixed tolerance retaining the pair exponent would contradict those restrictions.

For the degree upper bound, collect the primitive projected equations after these deletions. In any orientation, the equations in rows of degree at least $`N^{r+\epsilon}`$ for fixed $`\epsilon>0`$ must have exponent strictly below $`2+h`$. Otherwise [regularization and row comparison](../raw-relations/rows.md#2-rows-of-completions) give a larger extremal degree, a contradiction to maximality of $`r`$.

Hence their preimages on pairs are negligible by the same projection rule. This justifies both properties.

In addition we may require that each retained primitive $`x,z_i,z_j`$ triangle has at least $`N^{r-o(1)}`$ preimages among all original ordered pairs of completions. For fixed $`\epsilon>0`$ the triangles with fewer than $`N^{r-\epsilon}`$ such preimages together cost at most $`N^{2+h+r-\epsilon+o(1)}`$ pairs by the raw upper bound. Send $`\epsilon`$ to zero slowly. This test refers to the original preimage count before any of the deletions and may also be imposed with $`y`$ in place of $`x`$.

## 2. Triangles of three completions

Take ordered tuples with three different completions, of count $`N^{2+h+2r+o(1)}`$. Keep the tests of §1 on each pair. These tests can be imposed with fixed positive error tolerances at a strict saving in the exponent of the discarded tuples. In fact, a set of pairs with exponent strictly below $`2+h+r`$ contributes tuples of exponent strictly below $`2+h+2r`$ by the upper bound on row sizes. The exceptional sets for fixed tolerances in §1 have just this strict saving, by the arguments on arbitrary full-exponent sets there. When using decreasing tolerances in §1 we take them sufficiently slowly for this step and for every fixed $`k`$ under consideration.

First,

```math
\gcd(D_{z_i z_j},D_{z_i z_l})\le N^{o(1)}
  \quad (i,j,l\ \text{distinct}).
```

To verify this compare the two projected triangles with labels $`x,z_i,z_j`$ and $`x,z_i,z_l`$. Both have coefficient $`-J b_i`$ opposite $`x,z_i`$, up to sign, and a common factor of subpower size in each triangle by §1. Thus in the primitive equations the two opposite coefficients are equal up to a rational multiplier of subpower height. We use the exclusion of specified divisors in [the minimal height argument](../raw-walks/minimal.md#1-a-divisor-fixed-by-a-row).

Suppose the gcd were at least $`N^\epsilon`$, for some fixed $`\epsilon>0`$ on a collection of tuples retaining exponent $`2+h+2r`$. At each projected row fixing $`x,z_i`$ and the normalized opposite coefficient of the first triangle, consider the possible first triangles and their primitive coefficients of $`x`$. There are at most $`N^{r+o(1)}`$ such triangles by §1.

A pair of primitive projected triangles determines the tuple up to $`N^{r+o(1)}`$ choices. Indeed the first determines $`b_i`$ up to subpowers by (10) since the removed gcd and $`J`$ are subpower. Use the original row $`x,z_i,b_i`$ to find $`y`$. Everything else follows from the label triples by primitive uniqueness. Hence there are at least $`N^{2+h+r-o(1)}`$ distinct pairs of primitive triangles here.

Choose in each projected row a first triangle with the most possible second triangles. This gives $`N^{2+h+o(1)}`$ distinct second triangles. To see the lower bound, the choice costs at most $`N^{r+o(1)}`$ and the second triangle allows only subpower choices of the first row by the opposite coefficient comparison. Each first triangle has only subpower many divisors of the coefficient of $`x`$. These lists now specify, at the row of the second triangle, a divisor of its coefficient of $`x`$ of exponent at least $`\epsilon/2`$, since the removed gcds are subpower. The second triangles give a full restriction in an extremal projected family. Indeed the preimages in §1 of these second triangles have exponent $`2+h+r`$, by the additional preimage test at the end of §1. The projection rule therefore allows regularization with exponent $`r`$. This contradicts the specified-divisor exclusion.

We have proved the desired gcd bound. Its proof gives a strict saving on exceptions at each fixed tolerance among tuples passing the earlier tests, by the same argument on any set retaining the tuple exponent.

Now take the three-completion triangle $`z_i,z_j,z_l`$ alone. Its primitive equation determines $`D_{z_i z_j}`$ up to subpowers by the gcd bound just proved. There are at most $`N^{r+o(1)}`$ choices for $`x`$ by §1, using that entry opposite $`z_i,z_j`$ after guessing the removed factor. Each choice fixes the primitive equation on $`x,z_i,z_j`$, hence $`b_i`$ up to subpowers. This leaves $`N^{r+o(1)}`$ choices for $`y`$ as before.

Thus there are $`N^{2+h+o(1)}`$ distinct three-completion triangles, by the tuple count and the raw upper bound. The same row-degree test as in §1 now applies to them too, since each primitive triangle has at most $`N^{2r+o(1)}`$ preimages.

## 3. All positions

For $`k\ge3`$ take the $`N^{2+h+(k-3)r+o(1)}`$ tuples in the statement. This count follows directly from regularity, distinguishing ordered different completions. For $`k=3`$ only the original equations are involved, and for $`k=4`$ only §1 is needed. Impose all preceding applicable tests on every choice of positions.

To detail the order of selection, at each stage remove exceptions to one fixed positive tolerance for the new test on the relevant tuples of length three, four or five. The proof gives a strict exponent saving for these exceptions with the earlier tests imposed at tolerances already tending to zero. It therefore gives a strict saving in the full tuple count too, since a shorter tuple containing $`x,y`$ can be extended by at most $`N^{r+o(1)}`$ choices at each further position. Decrease the new tolerance sufficiently slowly to discard only a negligible fraction of the full tuples. There are only finitely many stages and choices of positions. This gives one collection with all the required bounds and full count exponent.

In particular, for any two labels and their entry the row-degree bounds give at most $`N^{r+o(1)}`$ choices for a third label in any given position. The entry determines the relevant primitive opposite coefficient up to subpowers. Conversely, three labels determine the primitive equation by uniqueness, hence their three entries up to subpowers. So from any three positions we have at most $`N^{r+o(1)}`$ choices for each additional label. The original tuples count only once by their labels by the same uniqueness.

It follows that every three positions have $`N^{2+h+o(1)}`$ projections, using the raw upper bound and the full tuple count. The upper and lower counts on any $`j`$ positions follow in the same way.

For the regularization assertion, first restrict the tuples so that every nonempty fiber of each three-position projection has size $`N^{(k-3)r+o(1)}`$. This is possible simultaneously by the regularization argument of [rows §2](../raw-relations/rows.md#2-rows-of-completions), since each set of projections has size at most $`N^{2+h+o(1)}`$. All the count conclusions still hold. Now any full set of projected equations comes from a set retaining the tuple exponent. Triangles involving both $`x,y`$ inherit the original regularity on further full restrictions. For those with exactly one of $`x,y`$, a set retaining the tuple exponent comes from a full set of pairs of completions by the extension bound. So the extremal projection rule in §1 applies to give the assertion.

Finally consider $`z_i,z_j,z_l`$. First keep a regular full restriction of the projected equations on $`x,z_i,z_j`$. By the preceding fiber argument this keeps the tuple exponent too. Then there are at most $`N^{2+h-r+o(1)}`$ choices for $`z_i,z_j,D_{z_i z_j}`$ since each normalized row at these two positions has $`N^{r+o(1)}`$ completions in $`x`$, and the removed factor is subpower. The same entry up to subpower factors is the opposite coefficient in the primitive equation at $`z_i,z_j,z_l`$. The latter equations still number $`N^{2+h+o(1)}`$ by reversal. Thus regularization gives row exponent at least $`r`$ and hence exactly $`r`$ by maximality. This proves Theorem 3.
