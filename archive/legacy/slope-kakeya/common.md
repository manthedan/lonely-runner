# A common integer step

[Main results and proof index](README.md)

Use the configuration and conventions of [the neighbor count](adjacent.md). We derive a family of $`\asymp r^2`$ clusters with a common positive integer $`t\lesssim X^{1/3}`$. A cluster consists of point sets $`A,B`$ in a square of side $`\lesssim Jt`$, with

```math
|A|,|B|\asymp X^2,\qquad |A-A|,|B-B|,|A-B|\lesssim X^2, \tag{1}
```

and $`A\cup B`$ lies in a single residue class modulo $`t`$ in both coordinates. The $`A`$ sets are disjoint across clusters. They retain $`\asymp X^4`$ incidences each. Each retained incidence at $`x\in A`$ has primitive line direction $`j`$ oriented so that $`x+t j\in B`$. Thus the number of directions used at this cluster is $`\lesssim X^2`$.

For each retained incidence there are $`\asymp r`$ other clusters with retained incidences on the very same line. Each of these clusters is linked to the initial cluster by $`\asymp X^2`$ parallel lines in this direction through the respective $`A`$ sets. These parallel lines need not themselves have retained incidences. In particular the two $`A`$ sets have translates meeting in $`\gtrsim X^2`$ points.

## 1. Clusters in a common square grid

For fixed $`0<\delta\le1/1000`$, use [adjacent §3](adjacent.md#3-two-sets-with-small-difference-sets) with the surrounding squares from §1 there. In each chosen final square the [additional points](meso.md) and the [scalar recovery](reciprocal.md#1-the-statement) give $`|A-B|\lesssim X^{2+C\delta}`$ for an absolute $`C`$. The point and incidence counts retain their full exponents. By taking $`\delta\downarrow0`$ sufficiently slowly we obtain (1) throughout. This diagonal choice is valid since all estimates at each fixed $`\delta`$ are uniform over the chosen squares. It suffices to use a sequence of fixed $`\delta`$ tending to zero and wait for the finitely many required subpower allowances at the current stage to be bounded by $`X^\delta`$.

Keep one dyadic range $`T\le t_A<2T`$ of the local steps $`t_A=s_2`$ retaining $`\asymp r^2`$ clusters, indexing them by their first sets. Each pair $`x,y`$ used there has distance $`\asymp JT`$. Choose a common grid of side $`S=JT X^{o(1)}`$ with $`S`$ at least all these distances. Within each cluster keep $`x`$ in one grid square and $`y`$ in it or a neighboring square, retaining $`\gtrsim X^4`$ pairs. Indeed first squares with fewer than a sufficiently small subpower multiple of $`X^2`$ first points cost negligibly since every second point has at most nine possible first squares. Only subpower many first squares remain. Each original final square has side $`\gtrsim S`$ since it contained a pair. Thus the chosen first squares have multiplicity $`\lesssim1`$ by disjointness of the original squares, and we may retain distinct first squares. Here $`X\lesssim S\lesssim X^{3/2}`$.

In each cluster we mark the incidences at the first points of the selected pairs. Each marked line meets at most $`\lesssim1`$ first points in that cluster, by the common residue class and primitivity, since its intersection points with that class are spaced by at least $`t_A|j|\gtrsim S`$. Keep just one occurrence per line in each cluster. By (2) of [adjacent](adjacent.md#1-two-square-counts) we may discard directions for which a strip of width $`10S`$ meets more than a sufficiently large subpower multiple of $`r`$ chosen first squares. This leaves a full family. Thus each line has marks in $`\lesssim r`$ clusters, and for fixed cluster and direction the targets of those marks across all lines through that cluster lie in $`\lesssim r`$ clusters. Indeed the strip containing all parallel lines through the first square has width at most $`2S`$.

## 2. Divisibility of a triangle determinant

There are $`\gtrsim X^4r^3`$ ordered pairs of marks on the same line in distinct clusters by Cauchy, since there are $`\lesssim X^4 r`$ lines. Call a triple of two distinct clusters and a direction good if $`\gtrsim X^2`$ lines in that direction have such pairs between them. More precisely choose a sufficiently small subpower multiple of $`X^2`$ as the threshold. There are only $`\lesssim r^2 X^2 r`$ triples to consider by §1, so pairs on the other triples are negligible. Goodness is always measured using these original sets of marks, even after further selections.

For each initial cluster $`A`$, there are only $`\lesssim1`$ possible steps $`t_{A'}`$ at clusters $`A'`$ in good triples with it. Indeed fix any such target and witnessing direction $`j`$. For $`\gtrsim X^2`$ points $`x\in A`$ the determinant $`\det(x,j)`$ is constant modulo $`t_{A'}`$, since corresponding target points differ from them by integer multiples of $`j`$ and are congruent modulo $`t_{A'}`$. Take three independent uniform points $`x_1,x_2,x_3`$ of $`A`$. With probability $`\gtrsim1`$ all three have that property and are noncollinear. Collinear triples have probability $`\lesssim X^{-1/2}`$ since even an arbitrary line in the square has $`O(1+S)`$ integer points. For such a triple,

```math
0\ne \det(x_2-x_1,x_3-x_1)\equiv0\pmod {t_{A'}}.
```

Indeed $`j`$ can be completed to a unimodular basis. The nonzero determinant has size $`\lesssim X^3`$, so has only subpower many divisors. Summing the probabilities over distinct proposed steps proves the claim.

## 3. Choosing one step

As each line has $`\lesssim r`$ marks, there are $`\gtrsim X^4 r`$ lines with $`\gtrsim r^2`$ good pairs. On each such line there is a mark with $`\gtrsim r`$ good partners. By §2, some one target step occurs $`\gtrsim r`$ times there. Assign the line this step and keep just these marks. We still have a full family of incidences. Each line and each cluster now belongs to a single step.

One step alone suffices. Write $`n_t`$ for the number of first points in clusters assigned step $`t`$ and $`l_t`$ for the number of lines of this step. Let $`n=\sum_t n_t\lesssim X^2 r^2`$ and $`l=\sum_t l_t\lesssim X^4 r`$. For any subset of steps $`E`$ the point-line estimate and Hölder bound the incidences there by

```math
O\left(n+l+(\max_{t\in E} n_t)^{1/3} n^{1/3} l^{2/3}\right).
```

The bound with maximum $`n`$ is $`\lesssim X^4 r^2`$. Hence steps with $`n_t`$ smaller than a sufficiently small subpower multiple of $`X^2r^2`$ contribute negligibly. Only subpower many steps remain, giving a single step retaining a full family.

For this family repeat the first paragraph of §2 with a fresh goodness threshold. Every good triple yields $`\gtrsim X^2`$ lines in the specified direction with points $`x\in A`$ and $`x'\in A'`$ on each. Write $`x'-x=n'j`$ with $`n'`$ integral. This fixes $`n'`$ modulo $`t`$ by the two residue classes and primitivity. Its possible real range on these lines has diameter $`O(S/|j|)\lesssim t`$ by projecting the two squares onto the common direction. Thus some single $`n'`$ works on $`\gtrsim X^2`$ lines, giving the claimed dense intersection after translation.

Finally prune to minimum degrees. Start with $`\gtrsim X^4r^3`$ ordered good pairs in the new family, keeping the definition of goodness fixed in the pruning. Delete any cluster containing fewer than $`\epsilon X^4`$ marks, and any mark having fewer than $`\epsilon r`$ good partners still present on its line, iterating until stable. Here $`\epsilon=X^{-o(1)}`$ is sufficiently small. Each deleted cluster loses at most $`\epsilon X^4`$ marks, each incident to at most $`\lesssim r`$ good pairs. Each singly deleted mark costs at most $`2\epsilon r`$ pairs. The total loss is negligible since there were $`\lesssim r^2`$ clusters and $`\lesssim X^4r^2`$ marks. The surviving marks have all the asserted properties, and there are $`\gtrsim r^2`$ surviving clusters by the upper bounds. This proves the construction.
