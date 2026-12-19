# Linking the cells of a polynomial partition

[Main results and proof index](README.md)

Use the hypothetical sequence in [the proof of the theorem](README.md#2-proof) with a common primitive length band $`|j|\asymp J`$. A full family has $`\gtrsim Y^2r^2`$ marked incidences. We construct disjoint first-position sets $`A_i`$ and linked indices as required there. We use polynomial partitioning twice. Connectedness of each open cell will control the number of other cells reached by a parallel family through it.

## 1. Two nested partitions

Fix $`0<\delta<\epsilon/10`$, chosen small enough in terms of the parameters of [the additional-point argument](meso.md). Put $`h=r/F`$ for a sufficiently large subpower factor $`F=Y^{o(1)}`$ tending to infinity. We use the planar [polynomial partitioning theorem of Guth and Katz, in the form of Kaplan, Matoušek and Sharir, Theorem 2.6](https://arxiv.org/pdf/1102.5391#page=6). Applied to the given finite point set at parameter $`h^2`$, it gives a nonzero polynomial of degree $`O(h)`$ such that every connected component of the complement of its zero set contains at most $`|\mathcal P|/h^2`$ points. We use it also at parameter $`h^2 Y^{-2\delta}`$. Both parameters tend to infinity and are smaller than $`|\mathcal P|`$, since a full family requires $`|\mathcal P|\gtrsim Yr^2`$ by the [point-line bound](../slope-shift/higher.md#5-reduction-to-lines-in-a-plane).

Let the partitioning polynomials be $`f`$ and $`g`$, of degrees $`O(h)`$ and $`O(hY^{-\delta})`$ respectively. Include the boundary lines of an enclosing square in both products so that the cells used below are bounded. Use the open connected cells of the complement of the zero set of $`g`$ for the surrounding regions and those for $`fg`$ for the final regions. Each final cell belongs to one surrounding cell. The population bounds persist in every refinement. Thus the two sets of bounds are

```math
\begin{array}{c|cc}
  &\text{population}&\text{cells met by any real line}\\ \hline
  \text{surrounding}&\lesssim Y^{1+2\delta}&O(h Y^{-\delta})\\
  \text{final}&\lesssim Y&O(h).
\end{array}
```

Restricting a polynomial of degree $`d`$ to a line gives either the zero polynomial, in which case the line meets no open cell, or at most $`d`$ roots, leaving at most $`d+1`$ intervals. Each such interval lies in one cell.

Discard marks on the zero set of $`fg`$. On the lines not contained in it this loses at most $`O(h|\mathcal L|)`$ marks. The polynomial has at most $`O(h)`$ distinct lines contained in its zero set, because their linear polynomials are distinct factors up to scaling. Even counting all incidences on these lines costs at most $`|\mathcal P|+O(h^2)`$ by counting each point once and charging excess multiplicity to pairs of intersecting lines. This cost saves a fixed power. In each surrounding cell discard marks on lines with fewer than $`Y^\delta`$ surviving marks in that cell. The loss is again $`O(h|\mathcal L|)`$. Take $`F`$ large enough to make these losses negligible relative to the original number of marks.

## 2. Six-tuples within cells

In each final cell, order surviving marks on each line using the chosen orientation and group them into disjoint consecutive six-tuples. The remainders cost $`O(h|\mathcal L|)`$, negligible by the same choice. Every pair of positions determines the line and then the six-tuple, so the six-tuples on a cell of population $`n`$ number at most $`n^2`$. We can retain $`\asymp r^2`$ cells with $`\gtrsim Y^2`$ six-tuples each. Indeed cells with population below a sufficiently small subpower multiple of $`Y`$ cost negligibly by summing $`n^2`$ there, and only $`\lesssim r^2`$ other cells remain by summing their populations. A further cutoff discards the cells with too few six-tuples.

Thus in each retained cell all fifteen position pairs give simple graphs of $`\gtrsim Y^2`$ edges on $`\lesssim Y`$ integer points. Each line used has $`\gtrsim Y^\delta`$ marked points in the surrounding cell, where marks are counted before forming six-tuples. This is the input for [selecting three positions with fixed steps](steps.md) and [using extra points to remove the scalar](meso.md).

## 3. Links between cells

Use those estimates, with their auxiliary parameter $`\eta`$ and the corresponding choice of $`\delta`$ tending to zero sufficiently slowly. In each retained cell we now have two sets $`A_i,B_i`$ of size $`\asymp Y`$, their internal and mutual difference sets of size $`\lesssim Y`$, and $`\gtrsim Y^2`$ marked pairs $`x\in A_i`$, $`x+t_i j\in B_i`$ for a positive integer $`t_i`$. The two sets lie in one residue class modulo $`t_i`$ in both coordinates and have combined diameter $`\lesssim t_i J`$. The original open cell is kept as their containing region. Orientations of $`j`$ are common across parallel lines. The difference-set bound gives $`\lesssim Y`$ directions at each index.

Keep the incidence at each first point of the selected pairs. A line carries at most subpower many of these in one cell, since the points in the residue class on that line have spacing at least $`t_i |j|`$. Keep just one such incidence per line per cell. Every line has at most $`\lesssim r`$ marks as it meets at most $`O(h)`$ cells. We have a full family, so Cauchy gives $`\gtrsim Y^2r^3`$ ordered pairs of marks on the same line in distinct cells.

We claim that at most $`\lesssim Yr^3`$ triples of two distinct indices and a direction occur among these pairs. For fixed $`j`$ project each participating **open cell** onto a line perpendicular to $`j`$. Its projection is a bounded open interval by connectedness and openness. A pair on a common line implies that these intervals intersect. Assign the pair of indices to the index with shorter projected interval, breaking ties arbitrarily. For a given shorter interval, any intersecting interval of at least its length contains an endpoint or the midpoint of the shorter interval. Indeed an interval entering from outside contains an endpoint, and an interval contained in the shorter one with at least the same length coincides with it. The three parallel real lines with these projection values together meet only $`O(h)`$ cells. Thus there are $`\lesssim r`$ possible partner indices for a fixed assigned index and direction. Summing over $`\lesssim r^2`$ indices and $`\lesssim Y`$ directions there proves the claim, including both orders.

Consequently a full number of pairs belong to triples for which $`\gtrsim Y`$ parallel lines link the two cells in that direction. Apply [the common-step argument, §§2–3](../slope-kakeya/common.md#2-divisibility-of-a-triangle-determinant), with $`X^2=Y`$. We detail the bounds needed for this use.

* For each source index there are only subpower many target steps $`t_{i'}`$. Indeed for $`\gtrsim Y`$ source points $`x\in A_i`$ on distinct lines with one direction $`j`$, the determinant $`\det(j,x)`$ has a common residue modulo $`t_{i'}`$, since the target points are in the same residue class. So do the companion points $`x+t_i j\in B_i`$. Choose three uniform points from $`A_i\cup B_i`$. With probability $`\gtrsim1`$ the first two come from different source lines in this family. Their connecting line is transversal to $`j`$, so for each source pair $`x,x+t_i j`$ at least one choice of third point gives a noncollinear triple. This still has probability $`\gtrsim1`$ since the source pairs lie on distinct lines. Each such triangle has a nonzero determinant divisible by $`t_{i'}`$, by completing $`j`$ to a unimodular basis. The determinants have polynomial size. Summing the probabilities over distinct possible steps and using the elementary divisor bound gives the assertion.
* Keep one step per line and then a single step $`t`$ retaining a full family as in that argument. The linear terms in its point-line estimate are negligible since $`r\ge Y^\epsilon`$. Repeat the count of pairs and triples at this common step. The interval argument above remains valid on the original cells.
* A link by $`\gtrsim Y`$ lines now gives translates of the two first sets intersecting in $`\gtrsim Y`$ points. Indeed the displacement between partners is an integer multiple of $`j`$, with the multiple fixed modulo $`t`$ by primitivity and constrained to an interval of length $`\lesssim t`$ by the two diameter bounds. The [sumset triangle inequality](../slope-kakeya/reciprocal.md#4-passing-to-sumsets) with the translated intersection as intermediate set yields $`|A_i-A_{i'}|\lesssim Y`$.
* Prune marks with too few linked partners and cells with too few marks, keeping the link relation fixed as in the common-step proof. Its cost bounds use only $`\lesssim r`$ marks per line, $`\lesssim r^2`$ cells and $`\lesssim Y^2r^2`$ marks. This leaves $`\asymp r^2`$ indices, each carrying $`\gtrsim Y^2`$ marks, each mark with $`\gtrsim r`$ partners at linked indices on its own line.

The first sets remain disjoint. This proves all the assertions used in the global argument.
