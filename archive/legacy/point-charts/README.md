# Recovering coordinates from differences on a random graph

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

One can change coordinates on the whole line or on the finite adèles by specifying just the differences along the edges of a graph on a random countable set. We give conditions that force the extension to be invertible and to preserve volume up to scale. In particular the recurrence tests in [Free Charts](../free-charts/README.md) admit an intrinsic version using just such graphs.

## 1. Differences on points

Let $`F=\mathbb A_f`$ denote the finite adèles with $`K=\widehat{\mathbb Z}`$ of volume one. Write $`G=U\times V`$ with $`\mathbb R,F`$ in either order. Use a point process $`X=\{(u_i,v_i)\}`$ on $`G`$, with marks in a standard Borel space of finite nonzero rate measure $`\alpha`$. Assume first intensity $`dg\,\alpha`$ and ordered factorial pair intensity its product with itself, where $`dg`$ is Haar measure with Lebesgue measure at infinity. The joint law including all data is invariant under translations of $`G`$ and simultaneous positive rational dilations. Ordinary marks stay fixed.

Assign $`c_{ij}\in U`$ to every ordered pair of points, invariant under translations and multiplied by $`q`$ under dilation by $`q`$. Take

```math
c_{ij}+c_{jk}=c_{ik}. \tag{1}
```

Auxiliary randomness is allowed. A changed configuration uses positions $`(w_i,v_i)`$ with $`w_j-w_i=c_{ij}`$. Local finiteness counts points with multiplicity. It is independent of the choice of additive constant.

**Theorem 1.** Almost surely the differences have a representation

```math
c_{ij}=J(u_j)-J(u_i) \tag{2}
```

by a random measurable map $`J:U\to U`$ with the following properties.

1. It is determined modulo Haar null sets by the configuration and differences, using the normalization at zero below. Translation in $`V`$ leaves it unchanged. Subtracting $`a`$ in $`U`$ replaces it by $`J(\cdot+a)-J(a)`$ for Haar almost every $`a`$. Dilation by $`q`$ replaces it by $`qJ(\cdot/q)`$. If $`U=F`$ each output coordinate depends only on the input at that prime, up to null sets.
2. Given the maps in any jointly invariant countable family of these constructions on $`X`$, using either coordinate, the original first and ordered factorial pair intensities are unchanged. In particular the evaluations in (2) are well defined.
3. If the changed configuration is locally finite almost surely, then $`J`$ is invertible modulo null sets and

```math
J_*du=C\,du,\qquad 0<C<\infty, \tag{3}
```

with $`C`$ invariant under translations and rational dilations. This also holds for both maps if both coordinates are changed by separate assignments and only the combined output is required to be locally finite.

In (1) we allow repeated indices, with $`c_{ii}=0`$. The normalization of $`J`$ is approximate value zero at zero, using centered intervals or the subgroups $`n!K`$ as $`n\to\infty`$. On the locally finite branch the inverse also has the corresponding symmetries in the changed coordinates.

## 2. Components and recurrence

More generally let a measurable undirected graph travel with the points. Assign differences only on edges, reversing sign on reversal, with sum zero on every finite cycle. Retain the joint symmetry assumptions. Sum along paths within a component to get $`c_{ij}`$. Require local finiteness of the changed configuration **within each component**, with $`v_i`$ unchanged.

**Theorem 2.** In a jointly invariant extension each component with at least two points has positive rate conditional on the affine-invariant data. Each admits a map as in Theorem 1, defined on all of $`U`$ and satisfying (2) throughout that component. In particular the map also gives a locally finite change on all the points.

Call an edge displacement recurrent when it is an atom in the following test. Work in the translation component for $`U`$, and count ordered edges between distinct points per unit $`U`$ volume of the first point. Restrict both $`V`$ positions and the **original** $`U`$ difference to compact windows and record $`c_{ij}`$. Use the union over an increasing compact exhaustion. We can also apply this definition to all connected pairs of distinct points. A point is recurrent in the test if it belongs to such a pair.

**Theorem 3.** There is a largest list up to null sets obtained by pooling these tests in either coordinate. The conclusions of [Joint Removal](../joint-removal/README.md#2-results) hold with this list. In particular, from a stationary interval cover with finite mean we can obtain a stationary interval cover with product factorial pairs and **no recurrence on any such graph**, of mean at most the original interval weight outside this list in the specified invariant component. That weight is strictly greater than $`1.504`$ almost surely.

Here the existence assertion is for almost every component, as in Joint Removal. It concerns a replacement law. The proof allows an arbitrary positive volume factor in a finite chart.

## 3. Proofs and a distortion test

* [Reconstruction](reconstruction.md) uses shrinking sets of inputs with growing numbers of observations in the other coordinate. [Volume and inverse](volume.md) proves automatic invertibility.
* [Components](components.md) treats graphs and identifies the atoms without choosing an output origin. [Removal](removal.md) verifies the change in the normalization of volume in the earlier argument.
* [Real distances](distances.md) gives a further test. For a symmetric pseudometric with the same scaling law, write $`R`$ for its ratio to real distance in the pair measure. If $`\liminf_{t\to\infty} t\Pr(R>t)=0`$, all distances are one random multiple of the original real distances. When the lower limit is finite, expected excess length along a subdivision is proportional to the entropy of its lengths after normalization. A nonlinear example has an exact reciprocal tail.
* [Finite checks](checks.md) test parts of the calculations.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
