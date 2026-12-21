# Uniform quadratic tails for hits in progressions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider arbitrary selections inside generalized arithmetic progressions. At a random time count the winning hits near an integer, keeping at most one label at any rational center within a progression class. A third moment bound may be unavailable because many hits can concentrate in one plane. We show that the second moments in the limiting laws have a uniform tail of order $`1/K`$ above count $`K`$, with an explicit constant independent of dimension.

The main step prices pairs in a plane by their separation in a coordinate on the circle of directions. In this coordinate the available pair mass at small separation is quadratically small. Every sufficiently large group on a plane must use many pairs of small separation.

## 1. Hypotheses

Use finitely many pairwise noncomparable presentations as in [the column theorem](../pair-incidence/README.md#1-presentations-and-observations). In one factor the original columns have the form

```math
(Bj,N(v\theta+n),k),\qquad
v=aBj+h^T k,\qquad (j,n,k)\in\mathbb Z^d\times\mathbb Z
\times\mathbb Z^s.
```

Here $`d\ge1`$, $`\det B=1/N`$, the columns of $`B`$ shrink, the speed row is integral and the minimum norm of $`(Bj,k)`$ for a nontrivial relation $`v=0`$ tends to infinity. Use uniform time modulo $`N!`$. Keep the real lattices and all principal levels. At each column we thus have the original finite coordinates of the index, numerator and layer.

Select arbitrary distinct positive speeds, one representation each, on finitely many fixed layers of these factors in fixed bounded horizontal windows. When $`d=1`$ use only nonzero layers. Prescribe centered bounded error intervals, allowing them to vary with the index. A raw hit means the scaled error $`N(v\theta+n)`$ belongs to its interval. Denote by $`w_i`$ the limiting raw mean of factor $`i`$ and put $`w=\sum_i w_i`$. These means are the limiting sums of the error interval lengths divided by $`N`$.

Use any joint limiting law recording the raw hits on the columns and their observations, along a converging subsequence. In each factor take any subcollection of raw hits with at most one on each rational line of the integral frame. Write $`T`$ for the number of hits retained over all factors. This includes the limiting count with the least speed elected at each rational center in each factor. Indeed proportional columns with positive speeds share the same center. On compact charts independent columns meeting the same center have limiting probability zero, by [the election argument](../three-marks/moments.md#4-elections), and bounded centered enlargements suffice to check the least speed.

## 2. The tail bound

**Theorem.** For every real $`r\ge2`$ we have

```math
\boxed{\displaystyle
  \mathbb E[T(T-r)_+]\le
  \frac{\pi^2}{6r}\sum_i w_i^2 + \frac{w^3}{2(r-1)}.} \tag{1}
```

The same holds for $`L=\mathbb E[T\mid\mathcal Z]`$ with any conditioning, by convexity. For $`K\ge4`$, take $`r=K/2`$ to get

```math
\mathbb E[T^2\,1_{\{T\ge K\}}]
  \le\frac{2\pi^2}{3K}\sum_i w_i^2+\frac{2w^3}{K-2}, \tag{2}
```

again also for $`L`$. In particular both squares are uniformly integrable over all these laws with bounded $`w`$. This is an estimate in the limiting laws. We make no claim of convergence of uncapped third moments from the original lists.

More precisely, let $`n_\Pi`$ count retained hits in a rational plane $`\Pi`$ of a single factor in frame coordinates. Sum over all such planes in all factors with at least two retained hits. Then for every $`0<a<1`$ and integer $`k\ge2`$,

```math
\begin{aligned}
  \mathbb E\sum_\Pi\sum_{j\ge1}(a n_\Pi-j)_+
  &\le \frac{\pi^2 a^3}{12}\sum_i w_i^2,\\
  \mathbb E\sum_{\Pi:\, n_\Pi\ge k} n_\Pi(n_\Pi-1)
  &\le\frac{9\pi^2(k-1)}{16k^2}\sum_i w_i^2.
\end{aligned} \tag{3}
```

For instance at $`k=10`$ the last coefficient is less than $`1/2`$. Each pair in a factor is used just once in the sum over planes. We impose no bound on the number of planes containing a given hit.

[Occupied lines and probability weights](lines.md) sharpens the bound by replacing each raw pair allowance $`w_i^2`$ by the square of the mean number of occupied lines in that factor. Except in specific low-dimensional blocks one can also use the occupied-line means for triples. With a common error window these sharper estimates apply to lines selected by their conditional probabilities. In particular, for the [conditional law of structural hits](../line-probabilities/README.md#2-the-law), every Borel $`f:[0,1]\to[0,1]`$ gives

```math
L_f=\sum_\ell p_\ell f(p_\ell),\qquad
\mathbb E[L_f(L_f-r)_+]
  \le \frac{\pi^2}{6r}(\mathbb E L_f)^2
  +\frac{w^3}{2(r-1)}\qquad(r\ge2).
```

The theorem also applies to limits of increasing collections of progression parts as explained in §5. It requires no almost-cover assumption and no height hypothesis beyond the presentations. It does not settle the Lonely Runner conjecture.

## 3. Projecting the columns

Fix a factor $`i`$. Use the real vertical error $`z`$ and write $`x`$ for a two-dimensional real horizontal projection.

* If $`d\ge2`$, take for $`x`$ the first two entries of $`Bj`$.
* If $`d=1`$, fix an integral linear form $`\lambda`$ nonzero on every participating layer $`k`$ and use $`x=(Bj,\lambda(k))^T`$. This choice is possible since the finitely many layers are nonzero.

Let $`\rho`$ be the intensity of the projected raw hits $`(x,z)`$. It has mass $`w_i`$ and can be written

```math
d\rho(x,z)=g(x,z)\,d\mu(x)\,dz \tag{4}
```

with $`g`$ bounded and of bounded support, $`\mu`$ a finite measure of bounded support charging no line through zero. Indeed the full real intensity on a fixed layer is bounded by horizontal Lebesgue measure in the fixed window times Lebesgue measure on the error interval bounding all tests. This follows by single time integration and the shrinking horizontal mesh. Thus we can take $`\mu`$ to be the sum over these layers of the projected horizontal measures of the bounding windows. For $`d=1`$ the projection of each layer is on a horizontal line at nonzero height, so each line through zero is still null.

The ordered distinct-pair measure of the **retained** projections in this factor is bounded by $`\rho\otimes\rho`$. Indeed such pairs have independent columns, so we may take all independent raw pairs for an upper bound. Their intensity is the product of the two raw intensities, by [the position formulas](../pair-incidence/positions.md#1-uniform-integrability). The horizontal selections are deterministic marks on separately sampled indices, with the original vertical errors given by independent Lebesgue measures. One can first use fixed vertical intervals and fixed horizontal continuity boxes, and approximate variable error intervals by rounding inward and outward to a fixed mesh and extracting the resulting finite collections of horizontal selections. The difference in the products of means tends to zero with the mesh. This proves the measure bound, applicable also to nonnegative measurable pair costs.

Within this factor each pair of retained columns lies in a unique rational plane. By (4) and the pair bound almost surely every such pair has linearly independent projections $`x,y`$. The projection to these two real coordinates is linear on the extended columns, so it is invertible on the real span of that plane. Consequently the vertical coordinate $`z`$ is one fixed linear form of $`x`$ for the whole plane. The groups of points on these planes therefore satisfy exactly the hypotheses of [the circle calculation](real.md#2-groups-with-a-common-linear-functional). Its (4) and (6) give (3) on summing over factors. Moreover, its (5) gives

```math
\mathbb E\sum_\Pi n_\Pi(n_\Pi-r)_+
  \le\frac{\pi^2}{6r}\sum_i w_i^2. \tag{5}
```

## 4. Independent triples

Call a triple independent if the extended columns in each participating factor are linearly independent. Write $`I`$ for the number of ordered independent triples retained. By [the determinant-slice estimate](../determinant-slices/README.md#1-setting) for the centered raw intervals,

```math
\mathbb E I\le w^3. \tag{6}
```

This uses the raw means even if we have elected the least speed at each center.

In a realization with $`n=T>r`$ let $`s`$ be the largest plane occupancy, setting $`s=2`$ if no pair belongs to a single factor. Then

```math
I\ge(n-1)(n-s)\max\{n,3(s-1)\}. \tag{7}
```

Every ordered pair has at least $`n-s`$ independent completions. For the other bound, take a plane with $`s`$ hits. Triples with two inside and one outside are independent, giving $`3s(s-1)(n-s)`$ ordered triples. Each outside pair has at most one dependent completion in the plane. In the same factor a different plane intersects it in at most a line, and we kept at most one hit on each line. Pairs involving another factor cannot give such a dependence. Thus at least $`3(s-1)(n-s)(n-s-1)`$ more ordered triples are independent. Together these prove (7). With no such plane all triples are independent and (7) is immediate.

We claim

```math
n(n-r)-s(s-r)_+\le\frac I{2(r-1)}. \tag{8}
```

For $`s\ge r`$ the left side is $`(n-s)(n+s-r)`$, and

```math
\frac{n+s-r}{s-1}\le\frac n{r-1},\qquad
2n\le3(n-1).
```

Use (7). If $`s\le r`$, it suffices to bound the right side of (7) from below by $`2(r-1)n(n-r)`$. As a function of $`s`$ on $`[2,r]`$, the right side of (7) decreases up to $`s=1+n/3`$ and is concave thereafter. The endpoint $`s=r`$ was handled above. At the possible interior minimum $`s=1+n/3`$ we have

```math
2(r-1)(n-r)\le\frac{(n-1)^2}{2}
  \le(n-1)(2n/3-1),
```

as needed. This proves (8).

Consequently $`T(T-r)_+\le \sum_\Pi n_\Pi(n_\Pi-r)_++ I/(2(r-1))`$ in every case. Taking expectations and using (5)–(6) gives (1).

## 5. Approximating by finitely many parts

In particular one may use (1)–(2) for counts of structural winners from growing lists, as in [the progression decomposition](../rank-cutoff/README.md#2-reduction-and-progression-classes). Use the common window $`[-1,1]`$ with separate election within each class. Assume every fixed truncation has the presentations above after finite mergers, with any omitted layers of zero density and no positive-density zero layer in dimension one. Assume also that the limiting raw means of the truncations increase to the total raw mean $`w`$.

Indeed in a common limiting law the counts from truncations, elected afresh, increase to the full count $`T`$. Before taking limits a newly added label only enlarges or adds a winning interval at each of its centers, and any additional hit requires a hit from an added label. Thus expected differences from the full count are bounded by the omitted raw means, also in the limit by truncation. Negligible layers lost at each fixed stage change no limiting count. Apply monotone convergence and use the final class means $`w_i`$ to bound the sum of squares in the finite estimates. Conditional averages of $`T`$ need no compatible systems of observations at the separate stages, by Jensen applied after passage to the limit.

## 6. Finite checks

Use Python 3.10 or later with the standard library.

```sh
python3 -IB check_projective.py
```

[The checker](check_projective.py) compares polar sectors, direction prices and cyclic gaps on 247 rational polygon examples. It verifies the independent-triple inequalities on all 8,100 subsets of size at least three in the projective plane over the field with three elements. These are diagnostics for the finite calculations. The proof is independent of the tests.
