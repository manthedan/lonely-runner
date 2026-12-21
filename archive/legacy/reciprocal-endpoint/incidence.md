# Counting selected incidences

[Main results and proof index](README.md)

We finish [Lemma 2](transition.md) using [the description (5)](chart.md#2-the-rational-description). In the following argument an edge means only one of the $`\gtrsim H^6`$ retained edges. Additional incidences of points with hyperplanes need not obey any multiplicity constraints.

## 1. The ambient space

There are $`\lesssim H^4`$ different points $`v_x`$ since the coordinates include $`x`$. Each block $`(d,U)`$ gives the equation

```math
P_d(v)-U Q_d(v)=0.
```

We count these equations with multiplicity, once per block, at most $`\lesssim H^4`$ in total. By [the two block bounds](transition.md#3-encoding-the-six-terms), each block has at most $`\lesssim H^2`$ selected edges and any two distinct points have at most $`\lesssim1`$ common blocks on selected edges.

Pass to a subsequence and choose the smallest dimension $`e`$ of a real affine subspace, varying with the data, containing points that carry $`\gtrsim H^6`$ edges. Use just these rows in this subspace, identified with $`\mathbb R^e`$. We have $`e>0`$ since any row has degree at most $`\lesssim H^2`$ by the modulus count. Every proper affine subspace now carries at most $`H^{6-\epsilon}`$ edges for some fixed $`\epsilon>0`$ and all sufficiently large $`N`$, by minimality and the subsequence criterion.

Use only blocks with a remaining edge. For each $`d`$ at most one corresponding equation can vanish identically on the subspace since $`Q_d`$ is nonzero at every incident row of $`d`$. Such blocks account for at most $`\lesssim H^2 H^2`$ edges. Deleting them leaves a list of $`M\lesssim H^4`$ proper affine hyperplanes containing the selected edges, allowing repetitions.

## 2. Cutting by a sample of the hyperplanes

Fix a sufficiently small $`\rho>0`$ and sample $`\lceil H^\rho\rceil`$ independent hyperplanes from the list uniformly. Enclose all points strictly inside a box fixed before sampling. Use simplices with vertices from intersections of $`e`$ independent hyperplanes of the sample or the box facets, allowing mixtures. There is a sample such that every full-dimensional such simplex having no sampled hyperplane meeting its interior has at most $`M H^{-\rho/2}`$ hyperplanes of the original list meeting its interior.

Indeed all candidate simplices, using the original list and the box facets, number only $`O_e((M+2e)^{e(e+1)})`$. For each that violates the bound the probability of missing every intersection in the interior is at most $`\exp(-H^{\rho/2})`$. Take a union bound.

Fix such a sample. The number of simplices from the sample is $`O_e(H^{\rho e(e+1)})`$. Apart from points in at most this order of proper affine subspaces, all the points lie in interiors of full-dimensional simplices as above. Remove points on sampled hyperplanes. Each cell of the arrangement inside the box has closure a bounded convex polytope with vertices from the specified intersections. Each point lies in a simplex of at most $`e+1`$ of these vertices by convexity and affine dependence. Remove lower dimensional simplices and boundaries, each covered by boundedly many proper affine subspaces. A full-dimensional simplex inside the closure of a cell has interior disjoint from every sampled hyperplane.

Choose $`\rho e(e+1)<\min(1,\epsilon/2)`$ so the removed points cost $`O_e(H^{6-\epsilon/2})`$ edges by §1.

## 3. The selected edges in one simplex

Assign each remaining point to one of the indicated simplex interiors containing it. For $`q`$ points assigned to one simplex, let $`b_i`$ count the selected edges from them to hyperplane $`i`$. At most $`M H^{-\rho/2}`$ of the counts are nonzero. Also

```math
\sum_i b_i(b_i-1)\lesssim q^2
```

by the bound for two points in §1. Thus by Cauchy, splitting off counts of one,

```math
\sum_i b_i\lesssim M H^{-\rho/2}
  + q\sqrt M H^{-\rho/4}.
```

Summing over simplices and using $`\sum q\lesssim H^4`$ gives at most

```math
\lesssim H^5+H^{6-\rho/4}
```

edges. This contradicts the retained $`\gtrsim H^6`$ edges and finishes Lemma 2 and Theorem 1.
