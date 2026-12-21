# From the lists to designated records

[Main results and proof index](README.md)

## 1. Coordinate rigidity

Write $`P`$ for any progression (2) containing even one full record (1). Both lengths and both steps must be nonzero, since on a one-dimensional grid the reduced label height is at most its length, here $`\lesssim N`$. Put $`g=(a,b)`$. Since $`g`$ divides the three labels,

```math
N^{1+\beta}\lesssim D_0\le
  (|a| I+|b| J)/g
  \le 2 I J\max\left(\frac{|a|}{gJ},\frac{|b|}{gI}\right).
```

Thus the primitive kernel vector $`(b/g,-a/g)`$ has maximum norm after division by the side lengths at least $`\gtrsim N^\beta`$. This gives the asserted enlarged injectivity. Also the sum of the three vectors of coordinates multiplied by $`A,B,C`$ respectively is a kernel vector of such norm $`\lesssim N^\alpha`$, hence zero.

If two vectors of coordinates were dependent, so would be all three since no coefficient vanishes. They would be integer multiples of one primitive vector and the three labels would lie on a common grid of length at most $`\max(I,J)\lesssim N`$, impossible. This proves the last claims of Theorem 3.

## 2. The grid case with designated records

Keep the original range of contents throughout, applying Corollary 2 when needed in §4. Normalize as in [Grids §1](grids.md#1-normalization), using the designated records throughout. We argue by contradiction at fixed power tolerances for volume, count and the number of labels per list, obtained by taking a subsequence if necessary.

If one position on a grid of length $`\lesssim N`$ accounts for $`\gtrsim N^2 H`$ designated records, apply [Grids §2](grids.md#2-a-grid-in-any-one-role) with the following detail. Before the degree pruning there, retain edges carrying $`\gtrsim H`$ records each. This is possible with $`\gtrsim N^2`$ surviving edges since there are $`\lesssim H`$ records per edge. One can take a lower cutoff of half the total count divided by $`N^2`$.

Take a remaining vertex $`y_0`$ and all the edges at its neighbors $`z`$. This gives $`\gtrsim N^2`$ edges and $`\gtrsim N^2H`$ records. For every such edge $`(y,z)`$,

```math
u(y-y_0)\in g'[-2L',2L'],\qquad
vz\in -u y_0+g'[-L',L']
```

by (4) applied twice at $`z`$. Thus the one progression constructed there contains all three labels for all these records. Also $`\gtrsim N`$ distinct $`x`$ occur by the bound per $`x,y`$. This proves the required result in the grid case.

Consequently the argument of [Grids §3](grids.md#3-removing-grids) gives the exclusions (5) while retaining $`\gtrsim N^2H`$ designated records. The choice of $`\kappa`$ here uses only the assumed failure of Theorem 3.

## 3. Merging two progressions

We use the following elementary observation. Suppose two centered progressions $`P_1,P_2`$ of type (2) have a common set $`S`$ of $`\gtrsim N`$ labels from one list satisfying (5). Then $`P_1`$ is contained in the image under the steps of $`P_2`$ of a box with the two side lengths enlarged by subpower factors and with both coordinates in $`r^{-1}\mathbb Z`$ for a single positive integer $`r\lesssim1`$.

First each progression is injective with both lengths enlarged by $`m=\lfloor N^{\alpha\kappa/4}\rfloor`$. Indeed a missing coordinate or zero step puts $`S`$ on a grid of length $`\lesssim N`$. Otherwise failure gives a nonzero kernel vector in the doubled enlarged box, hence the primitive kernel vector lies in it. Using the inequality in §1 with the norm now at most $`2m`$ puts $`S`$ on the grid of step $`g`$ with length at most $`4m I J\lesssim mN`$, again contrary to (5).

Use the set $`\mathcal U\subset\mathbb Z^4`$ of simultaneous representations of the labels of $`S`$, adjoining the origin. Either projection onto the corresponding two coordinates spans the plane. Otherwise it lies on an integral line through the origin, giving a grid of length at most $`\max(I,J)\lesssim N`$. Write $`r_0`$ for the rank of $`\mathcal U`$. The $`m`$-fold sumset satisfies

```math
|\mathcal U|m^{r_0}\ll |m\mathcal U|\lesssim m^2 N.
```

Indeed triangulate the convex hull in its span using all points. Such a triangulation can be obtained by triangulating the vertices first and inserting successive points, subdividing all simplices incident to the face whose relative interior contains the new point. There are at least $`|\mathcal U|/(r_0+1)`$ full simplices by counting vertices. Each gives $`\binom{m-1}{r_0}`$ different sums in the interior of its dilation by $`m`$, using strictly positive integer multiplicities of sum $`m`$. Interior sums from different simplices are disjoint. For the upper bound, the first two coordinates of any sum determine its label, which determines the last two coordinates by enlarged injectivity. Thus $`r_0=2`$.

Consequently the second projection is an invertible rational linear function of the first. Let $`I_s,J_s`$ be the lengths for $`P_s`$. The convex hull of the first projection of $`\mathcal U`$ has area $`\gtrsim N r`$, where $`r`$ is the index in $`\mathbb Z^2`$ of the lattice generated by that projection. This follows by the same triangulation, each triangle having area at least $`r/2`$. Since $`I_1 J_1\lesssim N`$, the index $`r`$ is subpower, and the map takes $`\mathbb Z^2`$ into $`r^{-1}\mathbb Z^2`$.

Some two vectors in the first projection have determinant of absolute value $`\gtrsim N`$. In fact a maximizing pair spans a parallelogram whose dilation in both signs covers the projection, by Cramer's rule, and the convex hull has area $`\gtrsim N`$. In the basis of that pair every point of the original box has coefficients $`\lesssim I_1 J_1/N\lesssim1`$ in absolute value. The images therefore have coordinates bounded by $`I_2,J_2`$ times subpowers. The identity between the labels defined by either projection extends linearly. This proves the observation.

## 4. Localization

For each fixed sufficiently small $`\lambda>0`$, peel pieces in each role as long as at least $`N^{1-\lambda}`$ labels lie in a centered progression of volume at most $`N^{1+\lambda}`$. Use at most $`N^\lambda`$ disjoint pieces per role. The designations involving a remainder in any one position have a power saving in total count by Theorem 1 or Corollary 2 applied to that remainder and the other full lists. Indeed there is then no common progression at that tolerance. Let $`\lambda`$ decrease to zero sufficiently slowly that all three savings remain negligible compared to the retained count. We now have subpower many pieces of the required type, so a triple of them carries $`\gtrsim N^2 H`$ designated records.

Apply Theorem 1 or Corollary 2 on just the labels participating in those records, to obtain one centered progression $`P`$ of volume $`\lesssim N`$ containing $`\gtrsim N`$ such labels from each list. For each of the three pieces its own enclosing progression can be expressed in the coordinates of $`P`$ as in §3. We can use a common subpower denominator by taking the product of the three obtained denominators. As in [Grids §2](grids.md#2-a-grid-in-any-one-role), the integral values in the resulting rational box lie in one centered integral progression of volume $`\lesssim N`$. This now includes all three pieces, so captures the required records and populations. Restoring the normalization proves Theorem 3.
