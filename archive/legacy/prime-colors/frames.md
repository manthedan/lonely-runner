# Changing the frame while preserving the horizontal indices

[Statement](README.md) · [Matching estimate](matchings.md) · [Row estimate](row.md)

## 1. The test to be averaged

We retain the joint limit of [the plane argument](../plane-colors/limits.md) and use its decomposition $`f_N=g_N+r_N`$ for each indicator of a pattern of bits in a bounded horizontal box. The bounded residual $`r_N`$ is extended by zero. On any compact chart its limiting value at a fixed nonzero integral column of the indicated layer has conditional mean zero given $`\mathcal Z`$. This uses [plane cancellation](../plane-colors/cancellation.md#1-a-residual-on-one-line), which allows nonprimitive columns. Include bounded residuals and all required functions as marks by quantization.

Let $`U`$ be a relatively compact chart of ordinary frames at level one with null boundary. Thus a lattice with offsets in $`U`$ has a unique representative $`M`$ in the chosen section. Its original orientation at fixed level $`m`$ is denoted by $`\gamma_m`$, with the [usual convention](../progressions/bases.md#1-presentations). We use tests supported on $`U`$, continuous in $`M`$ there. It suffices to prove vanishing of the integral of

```math
1_U(M) W(M,\gamma_m)\prod_{i=1}^s f_{i,N}(j(v_i)), \tag{5}
```

in the limit. All functions have modulus at most one. The $`v_i\in\mathbb Z^{D+r}`$ are fixed pairwise nonproportional nonzero columns in the indicated layer and $`j(v_i)`$ are their original horizontal indices. The first factor $`f_{1,N}`$ is a residual as above. We allow additional bounded horizontal factors on the other columns. Use further subsequences whenever necessary for the retained cylinder laws.

Here is why these tests suffice. For (1), expand products of the decomposed indicators. The terms containing just the approximants $`g_N`$ give the required means by [the plane argument](../plane-colors/limits.md#2-passing-to-the-conditional-law). For any other term take one residual first. To insert a continuous coefficient test at any fixed level, we may take additional factors at finitely many distinct new directions, avoiding all the given ones. Indeed use [polynomial interpolation](../plane-colors/cancellation.md#3-interpolation-away-from-one-direction) in the full frame. For each homogeneous degree, evaluations at integral vectors avoiding the finite list of lines determine the form. For $`r=1`$ we use only $`(z,1)`$ with $`z\in\mathbb Z^D`$, since dehomogenization at one is injective on each homogeneous degree. For $`r=0`$ the admissible primitive directions suffice by homogeneity. Choose finitely many of these evaluations with full rank, and increase the period level by the denominators in a rational left inverse for each degree. Equality at the new levels of the polynomial restrictions to the chosen lines implies equality of the full coefficient at the requested level, by applying the left inverses to the logarithm of the quotient of two representatives as in the cited argument. Each restriction is itself given by horizontal data on that column. Continuous approximation by products on the resulting compact image and ordinary tests proves the reduction. For several fixed observation systems we do this jointly, combining factors on the same auxiliary direction.

## 2. Shifts at all primes of one size

Let $`P`$ be large and $`\mathcal P`$ the primes $`P\le p<2P`$, all prime to $`m`$. Write $`M_0=|\mathcal P|\asymp P/\log P`$. Keep $`P`$ fixed until after the limit in $`N`$. For each $`p`$ let $`b=b_{N,p}`$ be the largest power of $`p`$ dividing all coefficients of $`v_N`$. Define $`v^\circ=v_N/b`$. We can fix the reduction of $`v^\circ\bmod p`$ along a further subsequence, simultaneously for all fixed primes.

For this $`p`$ first discard (5) if any of the $`s`$ columns has $`v^\circ(j,k)=0\bmod p`$. In the limiting law the resulting error is $`O_s(1/p)`$. In the linear case, under the uniform orientation at $`p`$, each fixed column has uniform nonzero linear coordinates modulo $`p`$ for all sufficiently large primes. In the affine case these coordinates are uniform without restriction. If the horizontal coefficients of $`v^\circ`$ vanish modulo $`p`$, its constant term is a unit in that case.

For each of the $`p`$ residues $`a\bmod p`$ choose an integer representative divisible by $`m`$. Transform time and vertical indices by

```math
t'=pt+a/b,\qquad n'=pn-a v^\circ(j,k).
\tag{6}
```

This multiplies vertical errors by $`p`$ and preserves all original horizontal indices and layers. From the frame at $`t'`$ the one at $`t`$ is obtained by taking the sublattice

```math
n'+a v^\circ(j,k)=0\bmod p \tag{7}
```

and dividing vertical errors by $`p`$. This inverse uses only the ordinary data at levels $`p,m`$ to recover the source at level $`m`$. In particular $`n\equiv p^{-1} n'\bmod m`$. The resulting target integral uses uniform time modulo $`N!`$, since the integrand has period dividing $`pm`$ and the image interval has length $`pN!`$ for all shifts. This holds even for moving $`b`$, using the period of the target counts, frames and horizontal colors.

Average (5) over (6), first over $`a`$ and then over $`p`$, with the respective weights $`1/p`$ and $`1/M_0`$. It gives the old integral up to the stated deletion. All target times have the same law, so we may perform this average on one target observation.


## 3. Matchings in a common box

Put $`L=P^{1/D}`$ and $`J_u=\operatorname{diag}(I_d,u)`$. Left multiply the real target frame in its first $`D`$ coordinates by $`LJ_P^{-1}`$. This gives another ordinary Haar frame in the limit, with the same law for every $`P`$. Restrict this new frame to finitely many relatively compact section charts of total measure at least $`1-\eta`$, with null boundaries, partitioning overlaps. The cost is at most $`\eta`$, since each summand is bounded by one. Denote the new representative by $`M_*`$, its original orientation by $`\gamma`$ and its first $`D`$ rows by $`M_*^{\mathrm{top}}`$. Work on one such chart.

In integer frame coordinates the chosen source section for a given $`p,a`$, if attained, is described by an integer matrix

```math
C=\begin{pmatrix} U_0 & Z\\ 0&I_r\end{pmatrix},\qquad
\det U_0=p.
```

The columns give a basis of (7), with offset lifts when $`r=1`$. The first $`D`$ rows of the source representative and its orientation at level $`m`$ are

```math
M^{\mathrm{top}}=L^{-1}J_{P/p} M_*^{\mathrm{top}} C,\qquad
\gamma_m^{\mathrm{src}}=\operatorname{diag}(J_{1/p},I_r)\gamma_m C
\pmod m. \tag{8}
```

Hence each such matrix has entries $`O_\eta(L)`$, since the upper-left block of $`M_*`$ has bounded inverse and both sections are bounded. There is at most one such matrix per $`p,a`$ by uniqueness on the source chart. The columns $`C v_i`$ are all indexed by their first $`D`$ entries in a fixed box $`[-C_0 L,C_0 L]^D`$ of $`O_\eta(P)`$ vertices, using $`C_0`$ independent of $`P`$. Use $`s`$ separate copies of this box.

At fixed $`P`$ we may pass to the joint limit in these descriptions. There are just finitely many candidate matrices on the restricted sections, their eligibility is determined by congruences and real chart tests, and the chart boundaries are null by the source and target laws. The target labels are read from the ordinary bit and function observations at these finitely many columns, with change of section if required. These changes of section can be read on the original charts since $`P`$ is fixed.

Each $`p`$ now gives a weighted matching on the $`s`$ copies. For each $`a`$ giving a source frame on the test chart with all the columns retained, include the edge

```math
(C v_1,\ldots,C v_s)
```

with weight $`(P/p) W(M,\gamma_m^{\mathrm{src}})`$. The edges are disjoint since any retained column determines $`a`$ uniquely in (7). On conditioning only on $`M_*`$ and $`\gamma_m`$, the matchings are independent over $`p`$. Indeed the other data used to form a matching are just $`\gamma\bmod p`$, independently uniform by the [ordinary Haar law](../progressions/bases.md#2-joint-haar-law). Meanwhile all the horizontal factors in (5) are values on the corresponding vertices of the target. The supremum in (3) permits their dependence on the orientations. Thus the averaged integral changes by $`o(1)`$ as $`P\to\infty`$ on replacing each matching by its conditional average **with the vertex values held fixed**.

## 4. The averaged weight

Let $`A`$ denote the first $`D`$ rows of $`C`$ and $`n_0=D+r`$. In the average just obtained each candidate matrix $`C`$ can occur at just one prime, given by $`\det U_0`$. For fixed $`p,a`$, the row in (7) in target frame coordinates has a uniform nonzero linear part modulo $`p`$, since before applying $`\gamma`$ its $`n'`$ coefficient is one. If $`r=1`$ the constant part is uniform independently by the offset translation in $`\gamma`$. Thus the probability of (7) on every column of this $`C`$ is

```math
\frac{p-1}{p^D-1}\ p^{-r}.
```

Indeed $`U_0`$ has column rank $`D-1\bmod p`$ by its determinant, and each offset prescribes one value of the constant part. The extra retention restrictions can only decrease the probability. Averaging in $`a`$ and dividing by $`M_0`$ bounds the absolute coefficient of $`C`$ by

```math
O(\log P/P^{D+r})= O(L^{-D n_0}\log P).
```

Consequently the remaining integral is the expectation, over the restricted target chart, of

```math
L^{-D n_0}\sum_{A} W_A
\prod_{i=1}^s F_i(A v_i). \tag{9}
```

Here $`A`$ ranges in a fixed multiple of the $`L`$-box of integer $`D\times n_0`$ matrices, the weights $`W_A`$ are bounded by $`O(\log P)`$ and depend only on $`M_*,\gamma_m`$. Put zero weights for all ineligible matrices, including those without the prescribed prime determinant. In particular we require no cancellation estimate for a prime indicator. The functions $`|F_i|\le1`$ are the limiting horizontal factors at the indicated target columns, with the layer coordinate implicit.
