# Scores on one rational plane

[Proposition 2](README.md#1-result)

Assume the data of Proposition 2. Constants may depend on all fixed parameters. The first step makes sure that positive-density sets of remaining labels have nonvanishing hit probability. This controls low primitive row relations on the **torus**. We treat the central level on the actual time circle separately.

## 1. Trimming by time

Fix an integer $`K>0`$. In each role and at every rational center retain the first $`K`$ incident labels, in increasing speed order, before considering intervals or marks. For a given label $`v`$ this depends only on $`(v,n)`$, since at $`n/v`$ the incident labels are the multiples of $`v/(v,n)`$. Omit positive scores using any unretained numerator. If such a hit occurs, at least $`K`$ earlier labels hit on the enclosing windows of radius $`R/N`$ at that time. By the first moment these omissions are supported on times of measure $`O_R(1/K)`$.

Next in each role omit labels whose retained fraction among numerators modulo that label is below $`\eta>0`$. Any remaining score thereby lost is supported on the retained hits of these labels, of total time measure $`O_R(\eta)`$. For fixed $`K,\eta`$ the lists left after these two cuts satisfy [Plane Normals (3)](../plane-normals/README.md#2-nonzero-levels-and-marks), by [the sufficient condition there](../plane-normals/levels.md#1-excluding-bounded-height-relative-to-n). We can take $`R>0`$ by enlargement of the enclosing windows. The original sparse list remains sparse.

Use the subpower modulus $`D_N`$ of [Two Grids §2](../two-grids/README.md#2-separable-products). Replace each mark by

```math
p'_{i,v}(n)=p_{i,v}((v,n,D_N)).
```

Uniformly on polynomial labels, the fraction of numerators with $`(v,n,D_N)\ne(v,n)`$ is $`o(1)`$ by the [small and large prime calculation](../high-steps/covering.md#3-rectangles-defined-by-divisibility). Thus we may exclude the times of all such hits in the original full lists, a set of measure $`o(1)`$. On the complement the original marks agree with the replacements even for nonmonotone marks. The omitted score in this section tends to zero in expectation by uniform integrability, taking $`N`$ to infinity first and then $`K\to\infty,\eta\downarrow0`$. All scores below are restricted to the retained part of the original scores.

## 2. Integer rows

Split each disjoint product by individual row denominators and by which coordinates are zero. There are still only $`N^{o(1)}`$ products. Two rows proportional over $`\mathbb Q`$ cannot appear together in a scored triple by (1), since each nonzero coordinate has height at most $`N^{1+o(1)}`$ and the denominators have subpower size. In particular at most one row can be on the long axis. If that role occurs we may suppose $`I=N^{o(1)}`$ after subsequences. Indeed with $`I`$ at least a fixed power of $`N`$, the entire long axis supplies only $`N^{o(1)}J=o(N)`$ labels. Any such deletion costs $`o(1)`$ on summing over the original lists by the pair cap and the $`O_R(N^{-2})`$ probability bound at every pair of distinct centers from [Exterior Scores](../exterior-scores/normals.md#1-a-pair). Similarly omit all rows with zero second coordinate.

Within one product let $`D`$ be the product of the three denominators, and use rows $`b_v=D(x_v,y_v)`$ with bounds $`I'=\lceil DI\rceil`$, $`J'=\lceil DJ\rceil`$. Put

```math
w_v=(A,B)b_v,\quad H=\max(AI',BJ')/N,\quad K'=I'J'/N.
```

Here $`H`$ is in a fixed positive polynomial range by (3), $`K'=N^{o(1)}`$, and $`w_v`$ is a positive integer with $`v=(c/D)w_v`$. Pair heights and centers being distinct at a common lift are unchanged on using the speed $`w_v`$ and parameter $`s=(c/D)t`$. In particular simultaneous hits at distinct centers remain distinct on the new lift. The error $`N(vt-n)=N(w_v s-n)`$ is unchanged.

We can use scalar time $`s`$ averaged over its unit period for conditions invariant under the shifts $`n_i\mapsto n_i+w_{v_i}`$. For numerator tests modulo $`D_N`$ use the enlarged period $`D_N`$ in $`s`$. Indeed if $`c/D=u/z`$ with $`u,z`$ positive integers, average first over $`0\le t<z D_N`$. Original scores use an integer number of their periods. The interval for $`s`$ consists of $`u`$ periods of length $`D_N`$. This change is used for the periodic majorants and the estimates for individual cuts. The restricted score itself need not be periodic with unit period in $`s`$.

Let $`a`$ be the primitive normal to the three rational rows, unchanged by the common dilation $`D`$. We consider the level $`\ell=a\cdot n`$, invariant under the shifts just discussed.

## 3. Cuts and the central level

Apply [Planar Moments, Torus §4](../planar-moments/torus.md#4-using-the-upper-bound) on these products with its cut parameter enlarged to a common subpower $`Q`$ tending to infinity. Take $`Q`$ so large that the number of products and all fixed preliminary subpower bounds, including $`K',1/K'`$ and the relevant divisor counts through polynomial height, are $`Q^{o(1)}`$. The proof there permits this change. Here are details on the summed errors.

* On shifted rows (first coordinate nonzero) require content at most $`Q^3`$. The number excluded per list and product is $`O(NK'/Q^3)`$ by counting common divisors with both coordinates nonzero. No such test is needed on a long-axis row.
* At each pair require absolute determinant of the normalized rows $`(b_{v,1}/I',b_{v,2}/J')`$ at least $`Q^{-8}`$ and speed gcd in the $`w`$ variables at most $`Q^{10}`$. Require $`w_v\ge NH Q^{-8}`$ on shifted rows. The bounds in [Relative Grid, Planes §2](../relative-grid/planes.md#2-the-cuts), using the determinant, gcd and velocity estimates there, exclude

```math
O((NK')^2(Q^{-4}+1/J'))
```

pairs per product. The estimates here depend on the row box and the normalized kernel gap $`H/K'`$ alone. Each pair has a shifted member and $`J'\ge N^{1/2-o(1)}`$.
* For a pair $`v,v'`$ require $`|w_v n_{v'}-w_{v'} n_v|\ge H Q^{-20}`$. This excludes distinct-center probability $`O_R(Q^{-12}/N^2)`$ per pair by counting nonzero displacements and using the larger speed. Indeed at simultaneous hits the lifted centers are each within $`R/N`$ of $`s`$, so distinct lifted centers are also distinct modulo one for large $`N`$.

Each of these errors is summable with the pair cap. On the nonzero levels where the extra multiplier gcd cuts in [Planar Moments, Residues §1](../planar-moments/residues.md#1-claim-and-notation) are used, the cited [multiplier cut proof](../dense-boxes/transverse.md#3-the-multiplier-cuts) gives a fixed power saving. Indeed the common multiplier gcd divides the nonzero integer target $`k=O_R(K')`$, the pair speed gcds are subpower, $`H`$ has fixed positive exponent, and polynomial labels have subpower divisor counts.

On the central level $`\ell=0`$, keep only normals with $`\|a\|_\infty\le Q^{30}`$. By the [minor count](../no-kernel/geometry.md#3-two-coordinate-minors) applied as in [Relative Grid, Planes §3](../relative-grid/planes.md#3-central-terms), the omitted score costs per product at most

```math
O_R\left((K')^2 Q^{10}\sum_{j>Q^{20}}\frac{\tau(j)}{j^2}\right)
```

up to the constant cap. In fact an opposite coefficient divides the nonzero pair minor and the nonzero pair displacement on this level. The determinant cut ensures that if all opposite coefficients used in this estimate are at most $`Q^{20}`$ then the sup norm is at most $`Q^{30}`$. The displayed cost tends to zero after summation.

Recombine the products at the original speeds. A retained central triple has a nonzero primitive relation of subpower height, with all entries nonzero and with (1) and the original pair cap. The sparse role is still one of the original lists. Thus [Harmonic Projections Theorem 2](../harmonic-projections/README.md#2-hits-and-the-single-grid-question) shows the entire central contribution tends to zero. Lists of size $`O(N)`$ may be divided into boundedly many lists of size at most $`N`$.

## 4. Transfer at nonzero levels

Round the interval endpoints outwards to a mesh of fixed small width $`\zeta`$. Split each product by the rounded intervals and use Lipschitz majorants in $`[0,1]`$ supported on their $`\zeta`$-enlargements. Keep the modified marks. On the products at nonzero levels we can now drop the score restrictions except the cell and arithmetic cuts of [Planar Moments, Torus §2](../planar-moments/torus.md#2-admissible-tests-and-cuts). We use the union of cells meeting the preceding cuts. Each required separation persists up to a fixed factor, since cell width is a negative power of $`N`$. In the notation there the three multiplier coordinates before the cell discretization are the signed pair displacements divided by $`H`$. When all rows are shifted, the first two positions may be chosen arbitrarily. With an axis row take it last.

The comparison in that section applies. The modified marks are separate bounded row weights once one numerator residue per role modulo $`D_N`$ is specified. Thus the sum over residue choices has subpower cost. The real errors have fixed Lipschitz tests with bounded support, allowing fixed rescaling as in [Torus §1](../planar-moments/torus.md#1-the-two-laws). The power error from the end of [Torus §3](../planar-moments/torus.md#3-integer-and-real-fibers) sums to $`o(1)`$ over the products. To see the uniformity, if a common power saving failed on a subsequence, take a product at each stage with error exponent tending to zero or worse. The hypotheses of that comparison, with uniform subpower allowances and fixed power ranges, hold on these products too. Further extraction gives a fixed power saving, a contradiction. The cell mesh exponent can be chosen after subsequences as there. Equivalently one can use the [power-error statement of Plane Kernels](../relative-grid/plane-kernels.md) for nonnegative tests.

Here the uniform error can be stated directly for the positive excess over the **full** torus upper bound. Indeed after comparison we may drop the grid restrictions on the torus and replace the Lipschitz functions by the enlarged interval indicators, by positivity. Thus neither side of this one-sided estimate requires a mesh choice in selecting the worst products.

The torus result now gives precisely the left side of [Plane Normals (4)](../plane-normals/README.md#2-nonzero-levels-and-marks) with enlarged intervals and modified marks. The physical modulus used there for a mark is equivalent to its period dividing $`D_N`$ in the comparison, by uniform reduction on the level. The normalized error and primitive coefficient vector are independent of the common row dilation. Only independent pairs in all three orientations occur on the selected cells, and we sum the full torus upper bound just over triples with that property.

Recombine the denominator products before applying Plane Normals to the original rational plane and the retained lists from §1. The products specify a subset of label triples with no repetitions. We therefore obtain the sum of products of the new single masses over these triples, up to $`o(1)`$. Insert any omitted triples from the products in this nonnegative sum. The total change on going back to original intervals and marks is $`O_R(\zeta)+o(1)`$ since every single mass changes by $`O(\zeta/N)+o(1/N)`$ uniformly, and each is $`O_R(1/N)`$. Letting $`\zeta,\eta`$ go to zero and $`K`$ to infinity proves Proposition 2.
