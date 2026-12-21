# Two costs for differential directions

[Main results and proof index](README.md)

## 1. Local conclusion

Use the [modular fraction table](../slope-translate/local.md#1-incidences). Fix $`k,d`$ and $`l=k-d\in\{2,3\}`$ with $`d\ge3`$. The columns in one class on $`k`$ rows have entries

```math
y_i=A_i/C_i,\qquad |A_i|\le N^{\alpha+o(1)},
  \quad C_i=N^{\alpha+o(1)}
```

in lowest terms, with prescribed differences modulo $`M_*=N^{x+o(1)}`$ and with unit denominators there. Let $`\delta,\gamma`$ be positive with

```math
\delta<2\alpha/(l+1),\qquad\gamma<2\alpha/l,\qquad
0<x-2\alpha-\delta,\qquad
x-2\alpha-\gamma\le(x-2\alpha-\delta)/2. \tag{9}
```

Take $`\delta<\gamma`$. Write $`W`$ for the limiting mean normalized degree of the [translation-invariant basis](../slope-translate/determinant.md#1-translation-invariant-polynomials), and $`M'`$ for the weighted order bound proved below. Suppose

```math
xW>k\alpha+(x-2\alpha-\delta)M'. \tag{10}
```

At every column we obtain one of the following.

* An active equation on at most $`d`$ positions.
* A nonzero integral vector of sup norm at most $`N^\delta`$ annihilating the squared denominators $`(C_i^2)`$.
* $`l`$ independent integral vectors of sup norm at most $`N^\gamma`$ annihilating those same squares.

All the equations are from bounded lists determined by the class. Degrees are bounded and integral coefficient heights polynomial. In the last two cases the vectors belong to the transformed gradient span of a system from such a list at the column, so [recovery from the gradient](../slope-translate/orders.md#1-gradients-and-normalized-recovery) applies. If $`W>2M'`$, the exponent $`x`$ in (9)–(10) may also be any lower bound on the actual combined exponent. The last case is needed because we give smaller cost to some differential directions. We use the [packing estimate](packing.md) to handle it on long blocks.

## 2. Algebraic tests

Allow auxiliary coordinates at a column, with a bounded list of polynomial equations in the $`y_i`$ and these coordinates, invariant under common translation in $`y`$. The system is satisfied at the given column and auxiliary values. Every system, degree, number of variables and number of branches below has bounded size, with bounds depending on the fixed parameters including a fixed width $`D`$, and with polynomial coefficient heights. All actual coordinates used have polynomial rational height.

The relevant span before the transformation is

```math
B=\{\lambda\in\mathbb Q^k:
(\lambda,0)\ \text{is in the gradient span of the system}\},
```

using zero on the auxiliaries. Thus $`B`$ annihilates the all-ones column. The transformed span is

```math
W_y=B\operatorname{diag}(C_i^{-2}).
```

The proof of [gradient recovery](../slope-translate/orders.md#1-gradients-and-normalized-recovery) works verbatim with the auxiliaries among the eliminated coordinates. Specifically a nonzero pivot in a row supported on that pivot and specified known slots is a rank test on the joint gradient matrix. Normalize by subtracting one known slot and project the solution and rank conditions onto the specified differences. If the pivot difference could be transcendental over the other specified values, differentiation fixing those values would contradict this rank test. The elimination and specialization therefore give a polynomial on those differences with nonzero pivot derivative at the column as there. This works also for combinations of rows from several systems using separate auxiliaries. In particular any nonzero row supported on at most $`d`$ positions gives an active equation as in our first outcome.

After adjoining equations to the system, one may further enlarge it as in the [formal arc construction](../slope-translate/orders.md#2-testing-tangent-directions-to-bounded-order), now in all variables jointly. For any fixed order $`m`$, test independent gradients and solve their equations for pivot coordinates. If restriction to this formal graph of another equation first fails at order $`j\le m`$, impose one of its order-$`j-1`$ derivatives along the graph obtained by pivot differentiation and clearing denominators. This raises the rank. The operations preserve translation invariance. Thus every vector in the final tangent space, meaning the joint gradient kernel, has a polynomial arc through the point with that first derivative satisfying the required equations through order $`m`$. In particular every vector of

```math
L=B^\perp
```

lifts to such an arc by taking the projection onto the $`y`$ slots. After any increase one may test for all three outcomes of §1. If none holds, every $`d`$-slot projection of $`L`$ is onto, so $`\dim B\le l`$.

## 3. Flags and the iterative test

Fix large integer $`b_0`$ and put $`\rho=1+1/b_0`$. Take the translation-invariant space $`\mathcal V`$ of individual width $`D`$ as in the cited basis, with $`D`$ even, total degree at most $`m=kD/2`$, dimension $`n`$ and basis total degree sum $`w`$. These are fixed once $`D`$ is chosen. Take arc order $`m`$ in §2.

At each column with none of the three outcomes yet, define $`E_y\subset W_y`$ as the span of the integral vectors in $`W_y`$ of Euclidean norm at most $`N^\gamma`$. Thus $`e=\dim E_y\le l-1`$. Let

```math
F_y=E_y\operatorname{diag}(C_i^2)\subset B.
```

Adjoin as auxiliary data a basis of the space $`F_y`$ and a basis for $`F_y^\perp`$. Use polynomial size rational entries, available by the definition and minors. Require only that the two arrays are mutually orthogonal, with their given sizes. They remain bases of complementary dimensions formally about the actual values by nonsingularity of fixed minors.

For a current collection of such columns with flags define

```math
\mathcal V_j=\{P\in\mathcal V:\text{ all derivatives of cost }<j
\text{ vanish at all these columns}\}
  \qquad (j\in b_0^{-1}\mathbb N,\quad j\le 2m+1).
```

Each differential input from $`F_y^\perp`$ costs $`\rho`$, an unrestricted input costs two. Evaluation costs zero and repetitions are allowed. Use the supplied basis and the coordinate basis as tests. Thus $`\mathcal V_{2m+1}=0`$. Use integer polynomial-height bases obtained by minors. At each column impose all the defining equations of the spaces $`\mathcal V_j`$, using the flag variables in differential inputs. Apply §2, testing for all three outcomes.

Here are details ensuring only bounded lists are required. Begin with no equations. Whenever $`B`$ increases at a column, keep its equations with their auxiliaries and restart this construction with a fresh flag on that subcollection. This happens at most $`k`$ times along any branch. On the collection left over where $`B`$ did not change and none of the outcomes was obtained, keep the old flags. Recompute the spaces on that subcollection and repeat if any increases. The spaces are nested in the previous ones in the increasing direction, with at most $`(2m+1)b_0 n`$ strict increases in sum of dimensions. One can take the union of all bounded lists of new tests on these columns without splitting the collection according to choices of §2. The equations used for defining the spaces only depend on the actual flags. Break any choices of actual flags deterministically. In particular all subcollections and lists are determined by the given data on these $`k`$ slots only.

Consequently, if the conclusion fails, some nonempty collection remains where these spaces are unchanged, every imposed equation admits the arcs of §2 and the flags still arise from the actual transformed spans. Use this collection below.

## 4. The weighted determinant

Write $`J=(2b_0)^{-1}\sum_{0<j\le 2m}\dim\mathcal V_j`$ over the cost mesh. We have

```math
xw\le kDn\alpha+(x-2\alpha-\delta)J+o(1). \tag{11}
```

At a column use the [integral perturbation](../slope-translate/determinant.md#3-the-determinant-inequality)

```math
\widetilde A_i=A_i+a_i t_i,\qquad
\widetilde C_i=C_i+c_i t_i,\qquad
a_i C_i-c_i A_i=M_*,
  \qquad |a_i|,|c_i|\le N^{x-\alpha+o(1)}.
```

Take the vector of basis polynomials at the new quotients, multiplied by $`\prod_i\widetilde C_i^D`$. In $`t`$ coordinates, inputs in $`E_y^\perp`$ cost $`\rho`$ and arbitrary inputs cost two. Indeed the diagonal derivative of the quotient map takes $`E_y^\perp`$ onto $`F_y^\perp`$. Terms of the chain rule grouping two or more inputs cost at most their combined costs since they may use an unrestricted input. This applies also to the local inverse and to multiplication or division by the nonzero prefactor. Hence the annihilator of all columns differentiated at zero with cost below $`j`$ is precisely $`\mathcal V_j`$.

We need an additional property for projection. At total cost $`j`$, when paired against $`\mathcal V_j`$, any differential with one input in $`W_y^\perp`$ vanishes, even if that input is charged only $`\rho`$. To see this first work directly in the $`y`$ coordinates and use a direction in $`L=B^\perp`$. With this input removed, the remaining differential vanishes along the arcs of §2 through order one. Here cost-$`\rho`$ inputs must be continued using the supplied auxiliary bases along the arc, and arbitrary inputs can be fixed. Differentiate that vanishing identity at zero. Each term differentiating one of the cost-$`\rho`$ inputs raises the remaining cost by at most $`2-\rho<\rho`$, hence still gives zero.

Thus only the term inserting the tangent direction remains, proving the required vanishing. Passing back to the $`t`$ coordinates, any chain-rule grouping of at least two inputs has replacement cost at most $`2<2\rho`$, and losing an input to the prefactor also drops cost. The pure first-derivative substitution takes $`W_y^\perp`$ to $`L`$. This proves the additional property. The strict perturbation of the smaller cost above one is used in both arguments.

Consequently orthogonal projection of inputs to $`W_y`$ changes a differentiated column by a combination of columns of strictly smaller cost. We specify small projections of integral inputs spanning the two required spaces.

* For arbitrary inputs the integer lattice projects onto a lattice in $`W_y`$ with dual $`W_y\cap\mathbb Z^k`$. The latter has shortest nonzero length $`>N^\delta`$, so one can use projections spanning the space with lengths $`O_k(N^{-\delta})`$ by [the projected lattice estimate](../nine-rows/tangent.md#2-a-lattice-observation).
* For cost-$`\rho`$ inputs project $`\mathbb Z^k\cap E_y^\perp`$ to $`W_y\cap E_y^\perp`$. Its dual there is the projection of $`W_y\cap\mathbb Z^k`$ onto the same space. Indeed a dual vector defines an integral functional on $`\mathbb Z^k\cap E_y^\perp`$, and can be extended to an integral functional on $`\mathbb Z^k`$ because this sublattice is primitive. The extension differs from the vector by an element of $`E_y`$, giving the assertion. A nonzero projection in this dual has length $`\gg_k N^\gamma`$. Otherwise take a lattice vector giving that projection and multiply by a bounded positive integer to bring its $`E_y`$ component within $`N^\gamma/2`$ of the integral span of independent defining vectors of length $`\le N^\gamma`$ for $`E_y`$. This is possible by pigeonholing multiples of its coordinates modulo one into cubes of side $`1/(2k)`$, with multiplier at most $`(2k)^k`$.

After subtracting the integral combination this would give a vector in $`W_y\cap\mathbb Z^k`$ of length $`\le N^\gamma`$ outside $`E_y`$, impossible. Thus the required spanning projections of cost-$`\rho`$ inputs of length $`O_k(N^{-\gamma})`$ exist by the same transference bound.

Use these sets of integral inputs to select a basis of differentiated columns greedily in increasing cost. Their projected spans suffice by the projection property and induction in cost. In particular the total cost divided by two equals $`J`$ by the annihilator dimensions. The resulting nonzero integral determinant is divisible by $`M_*^w`$ by [the translation argument](../slope-translate/determinant.md#3-the-determinant-inequality), which allows all integral inputs. The value is unchanged upon projecting each input since the lower-cost columns are spanned by earlier ones. After projection the exponent bound on each entry starts at $`kD\alpha`$ and increases per unrestricted input by at most $`x-2\alpha-\delta`$, and per cost-$`\rho`$ input by at most $`x-2\alpha-\gamma`$, all up to $`o(1)`$. Indeed an input replaces one linear factor of initial exponent at most $`\alpha`$ by a coefficient of exponent at most $`x-\alpha`$ times a projected component. Use (9) and expand the determinant to obtain (11).

## 5. Orders at the limit

At one remaining column with flags use the projected tangent space $`L`$. It projects onto every $`d`$ slots, and lies in $`F_y^\perp`$ by construction. Take $`0\ne P\in\mathcal V_j`$ and let $`R`$ be the first nonzero homogeneous part of $`P(y+Y)`$. At every $`z\in L`$ the polynomial $`R`$ vanishes at all differential tests of cost below $`j`$, with cost-$`\rho`$ inputs in $`F_y^\perp`$. Indeed use the arc with derivative $`z`$ and continue the inputs as in §4. At derivative order $`a\le\deg R`$ take the coefficient at power $`\deg R-a`$ in the corresponding equation. This gives exactly the stated vanishing, and larger orders vanish trivially.

Use the [additive order test](../slope-translate/orders.md#3-a-bound-on-the-derivative-cost). Write $`a`$ for the first exponent of $`R`$ in the basis order. Choose

```math
0\le i\le l,\qquad I\subset\{i+2,\ldots,k-1\},
  \quad |I|=l-i,\qquad J_0=[1,i]\cup I.
```

Give slot $`u`$ weight $`b_u=(D+2)^u`$. Take the $`d`$ slots outside $`J_0`$ as free, with values $`t^{b_u}`$ for $`t\downarrow0`$. A linear section to $`L`$ can be chosen with every other slot comparable in magnitude to $`t^{b_{i+1}}`$, by surjectivity on every $`d`$ slots as in the cited argument. In $`R`$ substitute $`Y_u=t^{b_u}X_u`$ and replace $`X_u`$ by its inverse at $`u\in I`$, clearing by $`X_u^D`$ there. Divide out the leading power of $`t`$. The polynomial tends to a monomial, while the points in the new coordinates tend to one on the free slots and zero on $`J_0`$. Its exponents on $`J_0`$ are

```math
d_u=\begin{cases}
  a_u&1\le u\le i,\\
  D-a_u&u\in I.
\end{cases}
```

For each $`t`$ use for cost-$`\rho`$ inputs the inverse image of $`F_y^\perp`$ by the coordinate derivative to the $`Y`$ variables. All differential vanishings of cost below $`j`$ persist, by the chain-rule calculation of §4. Pass to a convergent subsequence of these subspaces using compactness. The limit has dimension at least $`d+1`$ since $`e\le l-1`$, so contains a nonzero vector supported on $`J_0`$. The vanishings for the limiting monomial hold with cost-$`\rho`$ inputs from this subspace, by approximating any finite list of such inputs before passage to the limit.

Use $`d_u`$ copies of this vector at any $`u`$ where it is nonzero, with unrestricted coordinate inputs at the exponents of all other omitted slots. This differentiates the monomial to a nonzero value at the limiting point. Thus

```math
\frac{j}{2D}
  \le \min_{i,I}\left(\sum_{u\in J_0} d_u/D
  -\frac12\min_{u\in J_0} d_u/D\right)
  +\frac1{2b_0}. \tag{12}
```

When $`l=2`$ we can replace the inner minimum by $`d_{u_0}/D`$ for a specified $`u_0`$. Reorder slots initially so that, if $`e=1`$, the generator of $`F_y`$ is nonzero at all of the first $`k-1`$ slots. This is possible since it is supported on at least $`d+1=k-1`$ positions by §2. Put $`u_0`$ equal to the omitted slot **other** than $`\max I`$ if $`I`$ is nonempty, and other than $`1`$ otherwise. Indeed for $`e=1`$ the normal to the cost-$`\rho`$ subspace after substitution has entries of order $`t^{b_u}`$ at the noninverted slots of its support and of order $`t^{2b_{i+1}-b_u}`$ at the inverted slots. The largest in absolute order is at $`\max I`$ if present, or at slot $`1`$ otherwise. The limiting subspace therefore contains the $`u_0`$ coordinate direction. When $`e=0`$ the conclusion is automatic.

Use $`M'`$ equal to an upper bound for the mean of the right side of (12), omitting $`1/(2b_0)`$, on the limiting polytope of [the additive basis](../slope-translate/sections.md#1-limits-of-the-counts), with the above replacement allowed at $`l=2`$.

For each $`j`$ echelonize the translated space $`\mathcal V_j`$ at this column, using lowest degree first and then this monomial order. Its dimension counts different exponents to which (12) applies. Each fixed exponent appears for at most $`2b_0 D`$ times its bound in (12) different positive $`j`$ on the cost mesh. Therefore

```math
J/(Dn)\le M'+1/(2b_0)+o_{D\to\infty}(1).
```

Since $`w/(Dn)\to W`$, this contradicts (11) under (10), choosing first $`b_0`$, then $`D`$ sufficiently large, before taking $`N\to\infty`$. If the actual exponent is $`x+\sigma`$ with $`\sigma\ge0`$, use it in the perturbation, gaining $`\sigma w`$ on the left side of (11) and costing at most $`2\sigma J`$ on the right, since each input costs at least one. The same limits give the contradiction under $`W>2M'`$. This completes the local assertion.
