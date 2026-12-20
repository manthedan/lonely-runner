# Matching a common plane

[Results](README.md) · [Reduction](reduction.md)

Use the original integer labels on the reference rectangle and the restricted score $`S'`$. Thus all labels have reduced ratios of polynomial height to one common label. We still allow their absolute sizes to be arbitrary.

## 1. A common representation

We can use [Plane Scores, Proposition 2](../plane-scores/README.md#1-result) with marks one on any three sublists having the common representation

```math
v=c(Ax_v+By_v),\qquad
|x_v|\le I,\quad |y_v|\le J,\quad \operatorname{den}(x_v,y_v)=N^{o(1)},
```

where $`c`$ is positive rational, $`A,B`$ are coprime positive integers, $`1\le I\le J`$, $`IJ=N^{1+o(1)}`$. Require

```math
N^\rho\le\max(AI,BJ)/N\le N^{C_1} \tag{13}
```

for fixed $`\rho,C_1>0`$. Thus on any subpower number of disjoint products in these sublists the sum of $`\mu'`$ is at most the sum of $`\pi`$ plus $`o(1)`$. We explain why the polynomial height assumption on $`v`$ itself can be dropped here.

* In [the trimming step](../plane-scores/plane.md#1-trimming-by-time), retain the first bounded number of incident labels at each original center and then delete labels of small retained fraction. Take the limits there using uniform integrability, which holds by domination by the original total score. This gives the sufficient condition for [Plane Normals (3)](../plane-normals/levels.md#1-excluding-bounded-height-relative-to-n). It uses actual integer speeds of any height. Skip the small-prime approximation, as all marks are one. The trimming is a restriction on scores only.
* After [splitting by denominators](../plane-scores/plane.md#2-integer-rows), the product $`D`$ of the three denominators is subpower. For the integer rows $`D(x_v,y_v)`$ all speeds $`w_v=D(Ax_v+By_v)`$ are polynomial by (13). The change to $`s=(c/D)t`$ identifies both the errors and the distinct-center test, with numerators unchanged. If $`c/D=u/z`$ in lowest terms, average on $`[0,z]`$ in $`t`$ for these periodic upper bounds. This gives an integer number of periods in both variables. One does not have to transfer a selector from the original times to a function on the unit circle in $`s`$.
* All divisor bounds in [the cuts](../plane-scores/plane.md#3-cuts-and-the-central-level) are on $`w_v`$ and the integer rows. Take the common subpower parameter there large enough to sum the costs over the products. The remaining central contributions have a primitive relation of subpower height on the original speeds. After recombining, use [Reduction §1](reduction.md#1-one-reference), with the original cap and uniform integrability, to see that they cost $`o(1)`$.
* At nonzero levels, [the torus comparison](../plane-scores/plane.md#4-transfer-at-nonzero-levels) uses the integer rows and the polynomial speeds $`w_v`$, here with no residue tests. Its power errors sum over the products. Recombine the torus bounds before applying [Plane Normals, Corollary 3](../plane-normals/README.md#2-nonzero-levels-and-marks) to the common rational representation. That result uses only a real linear form giving distinct positive integers within each list, the retained hit condition and the energy hypothesis in one role, with no size cutoff on the values. This proves the desired comparison.

## 2. The decomposition

Follow [Plane Scores, Parts](../plane-scores/parts.md) on the original lists, using intersections with $`\mathcal U`$ throughout. Here are the details concerning height and applicability.

A list is ordinary if at some fixed $`\kappa>0`$ each grid $`d[1,N^{1+\kappa}]`$ contains fewer than $`N^{1-\kappa}`$ of its labels. Split each role into an ordinary part and a part covered by subpower many grids of length $`N^{1+o(1)}`$, up to $`\delta N`$ deletions at a fixed small tolerance $`\delta>0`$. This is [Parts §1](../plane-scores/parts.md#1-two-ordinary-roles), by maximizing limiting mass on such unions and applying greedy deletion on the remainder. On products with two covered positions use [the grid comparison (11)](grids.md). There remain cases with two ordinary lists $`X,Y`$ and an arbitrary third list $`Z`$ after permutation.

Use a centered integral box of steps $`u_1,u_2`$ and lengths $`I,J`$ with $`IJ=N^{1+o(1)}`$, enlarged to rational rows by subpower factors as in [Parts §2](../plane-scores/parts.md#2-matching-one-assigned-role). If it carries $`N^{1-o(1)}`$ labels in an ordinary role, there are two independent rows, since a single rational line gives short grids after fixing denominators. To justify the polynomial bound for the primitive steps here, divide the two corresponding labels by their gcd. The two values are now polynomial integers by the reference bound. Solving the two equations by Cramer's rule gives the ratio of the steps with polynomial numerator and denominator. This uses only the polynomial row bounds and subpower denominators.

The lower bound in (13) for the primitive steps follows as in Parts, since smaller steps put the values on short grids at each fixed denominator. Reflect signs as necessary. The matching argument there uses ordinariness, lattice indices and the row bounds. It applies unchanged to the original labels, since only step ratios enter the kernel and coordinate bounds. In particular, when one assigned list lies in a subpower enlargement and any other list lies outside an enlargement by a fixed power, the common progression exclusion holds for some fixed exponent.

Extract the bounded number of parts of $`Y`$ on individual boxes as in [Parts §3](../plane-scores/parts.md#3-large-parts-of-y). For each such part, split the other two roles into the subpower enlargement and the exterior of a power enlargement, except for intermediate labels charged only against that part. When both are inside, use §1 on the box, with lengths enlarged by subpower factors. If either is outside keep the products with both geometric exclusions. For the remaining $`Y_0`$, assign boxes to $`X`$ as in [Parts §4](../plane-scores/parts.md#4-the-remaining-products). The unassigned remainder has the common progression exclusion itself. For the assigned parts, omit pairs in which the $`Y_0`$ label belongs to the power enlargement. The total number of pair deletions here and for the intermediate labels is $`O(\delta N^2)`$ by (5) of Parts and disjointness of the assigned parts. Keep the remaining products, which have both exclusions.

Total score loss at all these omissions is $`O_{K,R}(\delta)+o(1)`$ by the pair cap $`K`$ and the distinct-center probability bound, with constants independent of the extraction parameters. All product upper bounds use disjoint label triples. Taking $`\delta`$ sufficiently small in (5), we thus have a union of subpower many disjoint products with both exclusions at a fixed common exponent and still a fixed positive excess over their full product charge.
