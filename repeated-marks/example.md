# A midpoint test

[Statements](README.md)

Even if the two labels determine the **third label exactly**, the conditional real ratio can have no atoms. The same is possible for the finite ratio, in the very same model.

## 1. A lattice and two observations

Take a single uniform translate of the rank-two adèlic lattice in [Four Cosets, Model §§1–2](../four-cosets/model.md#1-the-lattice). Use physical variables $`(x,z)\in G`$ and hidden variables $`(y,\beta)\in G`$. Keep points with $`|y|<1,\ \beta\in K`$, and use $`B=(y,\beta)`$ as the mark in $`A=G`$.

Observe positions in either of two ways, as for the lists $`C,D`$ in that construction.

* In the first law record $`(x,z)`$.
* In the second law record $`(J(x),J_f(z))`$, with the independent random changes in that construction.

Each is a stationary law invariant under the prescribed rational dilations, with mark intensity the restriction of Haar to $`(-1,1)\times K`$ and product pairs. Indeed the translate and lattice mean formulas in the cited proof use test functions of all four variables. Keeping the hidden coordinates as marks preserves those calculations, since both random changes preserve Haar, and the translation and dilation actions fix the hidden coordinates.

Every pair has repeated label difference. On the extension including the lattice, which is unchanged by the physical translations, every difference is on the countable list of hidden projections of lattice vectors. Any member of this invariant list that occurs is an atom in the calculation (1), by the same exhaustion argument as in [Origins §3](origins.md#3-from-a-table-entry-to-an-atom). This argument also passes the atoms to the original law.

## 2. What can be predicted

Look at triples $`i,j,k`$ with

```math
B_k=2B_j-B_i.
```

These exist with positive probability and in fact through every retained point almost surely. For a typical lattice, integer rows give lattice vectors with arbitrarily small nonzero real hidden coordinate by irrationality of the slope. The finite hidden coordinate is integral on every such vector. Thus starting from a retained point one can add the vector twice while staying in the hidden window.

In either law each ordered pair $`i,j`$ admits at most one such third point by distinctness of the marks. All these triples lie on the original lines by the finite equivariant selection argument of [Chart Rigidity, Assignments §1](../chart-rigidity/assignments.md#1-on-the-original-line).

In the first law the coordinate ratios are all two. Indeed the projection of rational rows onto the real hidden coordinate has trivial kernel almost surely by the same irrationality. In the second law, no real or finite gap recurs, by [Four Cosets, Lists §2](../four-cosets/lists.md#2-no-other-recurrences). The proof there uses distinctness of the actual displacements even on the enlarged sample. Thus by Corollary 2, given the two positions and marks there are no atoms in the real ratio or in the vector of finite ratios wherever the third point exists. One may also condition on its existence at pairs where this has positive conditional probability.
