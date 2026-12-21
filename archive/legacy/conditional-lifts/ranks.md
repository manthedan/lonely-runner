# When one side has a polynomial relation

[Main results and proof index](README.md)

Work on a dense graph of row and column labels of exponents $`u,v>0`$. Thus it has $`N^{u+v-o(1)}`$ edges. Suppose the ratios $`R(i,j)=B_{ij}/C_{ij}`$ of nonzero integer entries satisfy

```math
y_i B_{ij}\equiv z_j C_{ij}\pmod M
```

with units $`y_i,z_j`$. Use bounds $`H_B,H_C`$ on the entry magnitudes, and assume

```math
[M]>\tfrac43[H_B H_C]. \tag{1}
```

The $`y_i,z_j`$ need not be distinct here.

Say there is **concentration on $`m`$ rows** if, along a subsequence at some fixed degree bound, $`N^{mu-o(1)}`$ ordered choices of $`m`$ rows each carry a nonzero homogeneous rational equation in their $`m`$ slopes valid on $`N^{v-o(1)}`$ common columns. Define concentration on columns by transposition. Inverting all slopes makes no difference because one can clear the denominators in any such equation.

**Claim.** Let $`k=5`$ or $`6`$. Suppose there is no concentration on $`k`$ rows or on five columns. Then $`B,C`$ cannot have rational completions of ranks $`r,s`$ with $`r+s\le k+1`$ on a dense subgraph. Only the original entries on that subgraph need be integral and bounded.

## 1. Counting equations

Suppose such completions exist. Write them as $`U_i^\top V_j,\ P_i^\top Q_j`$ with rational vectors of lengths $`r,s`$, after restricting to the subgraph. Interchange the matrices and invert the units if necessary for $`r\ge s`$. First $`r+s=k+1`$. Indeed otherwise fix any $`k`$ rows. Central monomials on their slopes of width $`2D'`$ and total degree $`kD'`$ become forms in $`(V_j,Q_j)`$ of bidegree $`(kD',kD')`$, after multiplication by all $`k`$ denominators to power $`2D'`$. The latter space has dimension

```math
D(kD',r)D(kD',s)=O((D')^{r+s-2})
```

using [the monomial count](powers.md) and the former has dimension $`\gg (D')^{k-1}`$ as a formal monomial space. The lower bound follows by choosing the first $`k-1`$ exponents in a sufficiently small relative neighborhood of $`D'`$. At large fixed $`D'`$ this gives a nonzero homogeneous equation on the slopes. By power means a dense graph gives $`N^{ku-o(1)}`$ choices of $`k`$ rows with $`N^{v-o(1)}`$ common columns, a contradiction.

We use the same calculation modulo polynomial identities. For $`r+s=k+1`$ let $`D_*(m,n)=D(m,r)D(n,s)`$.

* If all the evaluated points satisfy a nonzero bihomogeneous rational equation of fixed bidegree $`(x,y)`$, the dimension available in bidegree $`(n,n)`$ is at most

```math
D_*(n,n)-D_*(n-x,n-y)=O(n^{k-2}).
```

* If they satisfy two coprime equations of fixed bidegrees $`(x,y),(x',y')`$, the dimension is $`O(n^{k-3})`$. Indeed also subtract $`D_*(n-x',n-y')`$ from the previous difference and add $`D_*(n-x-x',n-y-y')`$ for the intersection of the spaces of multiples. Coprimality identifies the intersection with multiples of their product. These estimates are first and second finite differences of a polynomial of total degree $`k-1`$ for large $`n`$.

Thus on any dense subgraph a single equation on $`(V_j,Q_j)`$ contradicts the $`k`$-row condition. For $`k=5`$ likewise a single equation on $`(U_i,P_i)`$ is impossible. For $`k=6`$ two coprime equations on $`(U_i,P_i)`$ are impossible by applying the second calculation to five columns. A linear equation in either alphabet separately there is also impossible. It would lower the corresponding matrix rank on a dense subgraph, which we have just excluded using the $`k`$-row condition.

## 2. A complete block

Set $`a=2`$ for $`k=5`$ and $`a=7`$ for $`k=6`$. We use all bidegrees $`(x,y)`$ with $`0\le x,y\le a`$. For $`k=6`$, if any nonzero equation of such a bidegree on $`(U_i,P_i)`$ holds along a subsequence on the rows of a dense subgraph, restrict to that graph and then to one irreducible factor $`H`$ on a dense subgraph. Factors are bihomogeneous, by comparing minimum and maximum degrees separately in each alphabet, and we can keep the bidegree $`(x,y)`$ of $`H`$ fixed. Remove the singular points of $`H`$, at a power saving in the edge count. Indeed some partial is nonzero and coprime to $`H`$, so a dense graph on those points would contradict Section 1.

In this case every polynomial of the indicated bidegrees vanishing on a dense subgraph must be divisible by $`H`$, again by Section 1. In the other cases only the zero polynomial can vanish there. These assertions apply to rational polynomials allowed to vary with $`N`$. In particular they give a uniform power saving on the edge count for the zero set of **any** polynomial outside the stated space, since otherwise one could choose witnesses on a subsequence and fix their bidegree. The same is true on columns with only the zero polynomial allowed.

Take $`R=D_*(a,a)`$. We can choose a complete $`R`$ by $`R`$ block such that all these bidegrees have precisely the stated spaces of vanishing equations. First discard any rows or columns of degree below the full opposite-side size up to a sufficiently slowly vanishing power, so the loss in the edge count is negligible. On the resulting vertex sets each forbidden polynomial costs a power saving in the count of its vanishing vertices, by counting their incident edges before this deletion. The number of complete blocks is $`N^{R(u+v)-o(1)}`$ by two applications of the power mean. Repetitions are negligible. When selecting the rows in order at one of the indicated bidegrees, each new evaluation must increase the rank until the desired rank is reached. In fact if the previous evaluations still miss that rank, choose a polynomial vanishing on the preceding rows outside the allowed space of equations. A failure of the rank increase requires the new row to be one of the power-saving number of zeros. Counting all other positions trivially shows that the number of blocks with any such failure has a power saving. The same holds for columns, proving the assertion.

The block has the stated ranks since each individual alphabet spans its coordinate space there. In particular we can pass to the integral factorizations on the block for [the determinant](powers.md). Its first rank condition holds by construction.

## 3. The derivative budget

If the row evaluations have no equation of bidegree $`(a,a)`$, take $`T=0`$. Otherwise we are in the case of $`H`$. A polynomial $`G`$ of bidegree $`(a,a)`$ vanishing to order at least $`j`$ at every row is divisible by $`H^j`$. Indeed for $`j=1`$ this follows from the block property. At the induction step $`G/H^{j-1}`$ vanishes at every row since $`H`$ vanishes simply there, so is again a multiple of $`H`$. This uses the block property in the smaller bidegree.

Choose derivative evaluations greedily in increasing order as in [the second rank condition](powers.md). After all orders below $`j`$, the remaining dimension is at most $`D_*(a-jx,a-jy)`$. Summing the ranks still needed over $`j\ge1`$ gives

```math
T\le\sum_{j\ge1}D_*(a-jx,a-jy).
```

There is no linear $`H`$. Thus the sum is bounded by its largest value among $`(1,1),(2,0),(0,2)`$, with the following restrictions. When $`s=1`$, the single second-alphabet variable is nonzero at each row, so $`y=0`$ by irreducibility. When $`s=2`$, a homogeneous polynomial in the second alphabet alone of degree at least two cannot be irreducible and vanish at a nonzero rational point, by the linear factor there. Thus we may omit $`(0,2)`$ also in this case.

The [exact arithmetic](check_powers.py) gives the following bounds. Use $`A`$ from the matching formula in [the determinant calculation](powers.md#2-exact-count).

| $`k`$ | $`(r,s)`$ | $`a`$ | $`R`$ | $`A`$ | Upper bound on $`T`$ |
| --- | --- | --- | ---: | ---: | ---: |
| 5 | $`(3,3)`$ | 2 | 36 | 54 | 0 |
| 5 | $`(4,2)`$ | 2 | 30 | 48 | 0 |
| 5 | $`(5,1)`$ | 2 | 15 | 24 | 0 |
| 6 | $`(4,3)`$ | 7 | 4320 | 28560 | 4326 |
| 6 | $`(5,2)`$ | 7 | 2640 | 16632 | 2772 |
| 6 | $`(6,1)`$ | 7 | 792 | 4620 | 314 |

In all cases $`aR/(A-T)\le4/3`$. Thus (1) contradicts the modular determinant bound, proving the claim.

## 4. Application to a family of multiaffine equations

Keep the hypotheses of the claim for $`k=5`$ or $`6`$, taking reduced fractions $`B_{ij}/C_{ij}`$ of polynomial height. Call a row tuple of length $`k+2`$ marked if on $`N^{v-o(1)}`$ common neighbors there are fixed homogeneous irreducible multiaffine equations over $`\mathbb Q`$ on **every** $`k+1`$ of these rows. Each equation should have all partials in its $`k+1`$ positions nonzero at the given entries and polynomially bounded integral coefficients. We show that $`N^{(k+2)u-o(1)}`$ marked tuples with these uniform bounds are impossible.

Use [the rational family construction](../dense-endpoint/triples.md#4-a-common-rational-family) with $`k`$ initial variables. We give the argument for both $`k`$ and both list sizes. At every fixed degree bound the absence of concentration on $`k`$ rows gives a power saving in the number of exceptional $`k`$-tuples and in the number of common neighbors satisfying any one nonzero homogeneous equation on a nonexceptional tuple. Remove the tuples having any exceptional $`k`$-subset at the cost of a power saving for that degree. Use a sufficiently slow diagonal to impose all fixed degree bounds eventually.

Fix the first $`k`$ labels and another reference label, leaving $`N^{u-o(1)}`$ choices of the last label $`i`$. For the common columns $`j`$ in each chosen tuple write $`T_j`$ for the vector of the first $`k`$ slopes. The reference and variable slopes there are rational functions of $`T_j`$ by solving the corresponding equations. Their numerators and denominators are coprime homogeneous multiaffine forms of consecutive degrees. The denominators are nonzero by the derivative condition. Distinct reference functions can agree on at most $`N^{v-\eta}`$ columns for some fixed $`\eta>0`$, by cross multiplication and nonconcentration. For $`m`$ such functions each realized at $`N^{v-o(1)}`$ columns, Cauchy gives

```math
m^2N^{v-o(1)}\le mN^{v+o(1)}+m^2N^{v-\eta}.
```

Thus $`m=N^{o(1)}`$. Retain one reference and a common numerator degree of the variable functions on $`N^{u-o(1)}`$ labels.

For each such label all the chosen equations become identities after substitution into independent variables, by clearing denominators and nonconcentration. Any $`k`$ functions among these $`k+2`$ are algebraically independent by [single replacement](../dense-endpoint/triples.md#3-equations-on-seven-coordinates). Indeed the irreducible equation on adjoining a new position to independent positions remains irreducible over the function field of all but one of the old positions and has positive degree in both remaining arguments. Algebraicity of the new position over that field would force its minimal polynomial to divide every coefficient in the old argument. By multiaffinity we can then use any $`k`$ functions to recover the other two rationally. The [pencil argument](../dense-endpoint/pencils.md) gives a sublist of size $`N^{u-o(1)}`$ on which the variable functions $`P_i/Q_i`$ have

```math
\dim\langle P_i\rangle+\dim\langle Q_i\rangle\le k+1.
```

Write $`T_j=t_j/b_j`$ with integral vectors $`t_j`$ and positive integers $`b_j`$ of polynomial height. The vectors $`t_j`$ satisfy the homogeneous nonconcentration required in [the common-divisor theorem](../dense-endpoint/contents.md#1-a-common-divisor-theorem), by choice of the first $`k`$ labels. Apply that theorem after transposing, with the vectors $`t_j`$ as point labels. The proof uses exponents $`v,u`$ in place of one on the two sides. In particular it gives $`N^{Ku+v-o(1)}`$ choices of one point and $`K`$ functions, then $`N^{v-o(1)}`$ points for some fixed $`K`$ functions. The local power savings use the respective opposite-side exponents, and the auxiliary-form argument is unchanged. This is the [unequal-side use](../dense-endpoint/modular.md#3-otherwise).

Consequently the common divisors of $`P_i(t_j),Q_i(t_j)`$ agree with products of row and column factors on a dense subgraph. The slope there is $`P_i(t_j)/(b_j Q_i(t_j))`$. Any additional common divisor after cancelling the stated products divides $`b_j`$ and hence can be fixed per $`j`$ on a dense subgraph by the divisor bound. Keep a common sign for the reduced fractions on a dense subgraph as well. Thus the original integer entries on these edges admit rational completions of ranks with sum at most $`k+1`$, using the indicated two evaluation spaces up to row and column scalings. The claim rules this out.
