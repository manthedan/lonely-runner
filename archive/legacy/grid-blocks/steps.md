# Verifying the test on many grids without pair separation

[Results](README.md) · [The large-pair test](scores.md#1-lists-and-measures) · [Covering argument](cover.md)

## 1. Step condition

Use at most $`N^{o(1)}`$ different steps, with grids of length $`N^{1+o(1)}`$. For this chapter all speeds and steps are polynomially bounded. Assign each speed to one grid containing it. For any three different steps divide by their common gcd and write the results in decreasing order $`x\ge y\ge z`$. Suppose for a fixed $`\eta>0`$ at least one of

```math
\begin{aligned}
  &x\le N^{1-\eta},\qquad x\ge N^{1+\eta},\\
  &x\ge N^\eta y,\qquad
    \max(\gcd(x,y),\gcd(x,z),\gcd(y,z))\ge N^\eta
\end{aligned}
\tag{12}
```

holds throughout. The exponents here describe **step triples**. No condition is imposed separately on step pairs.

Use the [two score settings](scores.md#1-lists-and-measures) with the sparse labels so assigned. Any fixed dilation of the sparse roles is absorbed into the grid indices, keeping the same steps. In the mixed test take the entire raw box on a single grid with a step satisfying (12) together with the original steps. This includes replacing an original step by another with reduced ratio height $`N^{o(1)}`$ as explained below. We show the large-pair test (4) of [Localization](local.md#2-three-tests-on-rectangles).

For a fixed $`\delta>0`$ in that test we need only products of three grids whose steps in pairs have

```math
H(a_i,a_j)\ge N^{\delta/2}.
\tag{13}
```

Indeed the corresponding label pair height is at most $`N^{1+o(1)}H(a_i,a_j)`$, since the common step gcd divides the speed pair. These products have distinct steps. On replacing one step by another of reduced ratio height $`N^{o(1)}`$, its old representative and the other two representatives must still be distinct on these products. Condition (12) persists with a decreased $`\eta`$. For this, clear the three denominators, multiplying the three steps by subpower integers up to common scaling. The gcd of any subset increases by a factor dividing the product of the three multipliers. Hence each normalized pair gcd and each ordered size changes at most by a subpower factor in either direction.

In each role drop labels of index $`u`$ in $`v=a_i u`$ outside the conditions

```math
u=N^{1+o(1)},\qquad
\max_j\gcd(u,a_j)\le N^{o(1)}.
\tag{14}
```

This costs only $`o(N)`$ labels by [the divisor count](../step-separation/groups.md#1-cleaning-the-indices) with uniform subpower factors chosen sufficiently large. Their score costs $`o(1)`$ by the pair cap. All electing lists and global cutoffs remain unchanged.

Take any rectangle and restrict all three role lists accordingly. It suffices to bound scores on **all** products satisfying (13) by the sum of their products of single masses, plus $`o(1)`$. All products are disjoint by the assignment. We may subdivide a raw list of size $`O(N)`$ into boundedly many lists of size at most $`N`$ whenever needed, with all cutoffs unchanged.

## 2. The two mixing ranges

Fix $`D=N^{o(1)}`$ tending to infinity so fast that the number of products, the losses in (14), the divisor bound at the fixed polynomial height and the integer $`D_N`$ of [the projection proof](../projected-hits/cuts.md) are all $`D^{o(1)}`$. Treat products with $`x/y\ge D`$ or with a normalized pair gcd at least $`D`$ in Section 3.

On the remaining products $`x/y=N^{o(1)}`$ and all normalized pair gcds are $`N^{o(1)}`$. We have $`x\ge N^{\delta/2}`$ by (13). By (12) we have just two ranges.

* On $`x\le N^{1-\eta}`$ apply [three-grid mixing below the linear step scale](../triangle-lifts/README.md#1-product-upper-bound) to all these products together with height parameter $`x`$, choosing its lower and upper margins sufficiently small. Its common factor is the gcd removed from the three steps. Both larger normalized steps are within a subpower factor of $`x`$, and the sparse marks of the original election are nonincreasing in divisibility. Indeed losing a center persists on multiplying its numerator. This holds also with the fixed dilation. Use unit marks for the raw position. The score has the required distinct centers and pair caps, and the fixed cutoff supplies uniform integrability.
* On $`x\ge N^{1+\eta}`$ apply [the plane product bound](../high-steps/planes.md#1-product-criterion) with $`\rho=0`$ and the actual steps before removal of their common factor. The height there is $`x`$ and the pair bounds follow from (13). The sum condition on relation lengths holds since the number of products is subpower. All marks are gcd-dependent, and the same cutoff applies.

The respective products of single masses are those of the original lists in the specified rectangle after (14).

## 3. Separable products

For a product with $`x/y\ge D`$ take the first position in this ordering as the outside role. Otherwise use any qualifying pair gcd in Section 2, taking the two positions of the pair as the inside roles. Use a fixed tie rule. We need estimates whose errors sum over the products. We also need to retain the original election, even when the inside labels are assigned to many nearby steps.

Modify only the inside sparse masks as follows. For a label $`v`$ assigned to step $`a`$, use the same mask function evaluated at $`\gcd(n,v/a_0)`$ with

```math
a_0=a/\gcd(a,D_N).
```

The sum over **all labels** of expected absolute changes of hit indicators is $`o(1)`$, by the [small and large prime calculation](../high-steps/covering.md#3-rectangles-defined-by-divisibility) applied label by label with $`G=a`$. Thus one may omit the times of any such change for all products together at cost $`o(1)`$ by the fixed cutoff. In an upper bound reinstate all times on the right with these modified inside counts and original outside marks.

For each product write $`Z`$ for the outside count as in [Scores §2](scores.md#2-one-outside-position), using at most $`K`$ labels per center in an outside raw group. Let $`F`$ count the inside pairs with distinct centers and the modified marks, clipped at $`K^2`$. The right side just described is the sum of $`\mathbb E Z F`$ over the products. For an absolute $`c>0`$,

```math
\mathbb E Z F=\mathbb E Z\,\mathbb E F+O_{K,R}(D^{-c}).
\tag{15}
```

For the fast case (14) gives a speed ratio at least $`D^{1-o(1)}`$ between the outside and both inside groups. The boundary proof of [the fast test](../step-separation/products.md#2-treating-one-role-separately) gives (15), since the modifications use only the numerators and introduce no new endpoints.

Otherwise let $`Q`$ be the gcd of the two inside steps and put $`Q_0=Q/\gcd(Q,D_N)`$. The modified $`F`$ is measurable in $`Q_0t`$ modulo one, as $`Q_0`$ divides both corresponding $`a_0`$. For the outside step $`a`$ we have $`Q/\gcd(Q,a)\ge D`$. Thus

```math
d=Q_0/\gcd(Q_0,a)\ge D^{1-o(1)}.
```

At an outside label $`a u`$ the denominator relative to $`Q_0`$ is $`d/\gcd(d,u)\ge D^{1-o(1)}`$ by (14), since $`d`$ divides either inside step. The number of distinct such denominators is $`D^{o(1)}`$. By [the quantitative projection theorem](../projection-cuts/README.md#1-the-projection-theorem) applied to $`Z/K`$ we get (15). Thus all errors in (15) total $`o(1)`$.

## 4. Aggregating the inside comparisons

In (15) replace $`\mathbb E Z`$ by the original outside single mass for an upper bound. For any fixed pair of inside groups these outside coefficients sum to $`O_R(1)`$ since each outside group occurs at most once for the given positions.

For two sparse inside roles use (7) of [Scores](scores.md#2-one-outside-position) in its total absolute error form directly with the modified masks. The marked pair formula allows arbitrary gcd masks in $`[0,1]`$ at distinct centers, including the modifications. The sum of absolute errors is $`o(1)`$, so the bounded outside weights are harmless. Replacing the modified means by their original values also costs $`o(1)`$ in sum by the total expected change in Section 3 and the bounded total single masses.

For a sparse and a raw inside role there is just one raw grid. Let $`T`$ be its tested count. For the sparse grid $`i`$ write $`X_i'`$ for the modified tested count and $`c_i`$ for the sum of the relevant outside single masses. Then $`F\le X_i'\min(K^2,T)`$. Summing thus costs at most

```math
\mathbb E\left[\left(\sum_i c_i X_i'\right)
  \min(K^2,T)\right].
```

Replace $`X_i'`$ by the original sparse counts here, at cost $`o(1)`$ since the $`c_i`$ are bounded. Now (8) of [Scores](scores.md#2-one-outside-position) with sparse weights $`c_i`$ gives the required upper bound. This avoids summing separate qualitative errors over the grid indices.

The outside position and the other roles admit only finitely many orderings. Summing also the products of Section 2 proves the large-pair test.
