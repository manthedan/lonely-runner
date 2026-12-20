# The linear graph

[Results](README.md) · [Rectangles](rectangles.md)

## 1. No kernel in the time projection

We give a general observation about a process in $`\mathbb R\times K`$ satisfying the all-prime assumptions of [the exact transfer theorem](../prime-atoms/transfer.md#1-exact-transfer-of-every-atom), with positive rate and without coverage.

**Lemma 4.** If every observed pair has a recurring exact displacement, the rational span of all observed displacements in $`\mathbb R\times F`$ projects injectively onto its time image almost surely.

**Proof.** In a real component take the frequencies $`a(h,v)`$ of exact displacements, normalized per root. Use the [frequency support construction](../prime-lattices/support.md#1-a-limiting-distribution-preserved-by-projection) and [the shape and subgroup identities](../prime-lattices/drift.md#2-the-shape-and-the-subgroup). These apply with a single color consisting of the whole process. More explicitly one can take unit weights and a threshold below the rate for the single class. The proofs through these identities use only the moment and projection hypotheses and recurrence. Almost surely we may take successively smaller $`\delta>0`$ tending to zero, on the exhausting projection-invariant events $`\nu([0,\delta])<1/2`$ from the construction.

Here are the data at any such threshold. The set $`\{(h,v):a(h,v)\ge\delta\}`$ generates a finitely generated free abelian group $`D`$, with rational span $`V`$. In the abstract real space $`V_\mathbb R`$ let $`L`$ denote the extension of time projection. There is a symmetric compact convex body $`B`$ with nonempty interior relative to $`\ker L`$ and center zero.

Writing $`\lambda`$ for the finite projection and primes on symbols for the image under projection to residue zero modulo $`d`$, one has

```math
V'=V,\qquad dB'=B,\qquad
dD'=D\cap\lambda^{-1}(dK). \tag{11}
```

Use the **rational** kernel $`W=\{v\in V:L(v)=0\}`$. On $`W_\mathbb R`$ take the ratio

```math
Z=\frac{\operatorname{covol}(D\cap W)}
{\operatorname{vol}(B\cap W_\mathbb R)}.
```

This is finite, positive and independent of the measure chosen, with value one in dimension zero. Both the rational kernel and the ratio are measurable using bases chosen from countable lists. By (11)

```math
Z'=[D\cap W:D\cap W\cap\lambda^{-1}(dK)] Z.
```

The index is at least one and the two ratios have the same distribution on the invariant event. Thus every index is one almost surely. Intersecting the subgroups $`dK`$ over $`d`$ gives zero, so every element of $`D\cap W`$ has vanishing finite coordinate. Its time coordinate already vanishes. This implies $`W=0`$ since $`D\cap W`$ spans $`W`$. Exhausting the thresholds proves the assertion, as every finite list of observed displacements has positive minimum frequency. $`\square`$

## 2. Identifying the two images

Apply Lemma 4 to the intersection $`A`$ in [Theorem 2](README.md#1-the-three-recurrence-tests), conditional on its positive rate. This is allowed by [Ordering §1](order.md#1-the-selections) and [exact recurrence within the intersection](rectangles.md#3-exact-recurrence). Every observed displacement within the selected process is an atom in its own component since this holds in the full ordered real component for the counts of that selection. The rational span of the displacements in the ordinary cell projects onto $`U_R`$ by [the span calculation](rectangles.md#1-the-roots-of-one-gap). It is therefore the graph of a rational linear map $`M:U_R\to U_C`$.

The same reasoning applies in each enlarged cell of the exhaustion. Indeed multiplication by $`n!`$ brings its law to the ordinary one and leaves the rational spaces and spans in physical units unchanged. Each larger graph contains the first one and they have the same time image $`U_R`$, so they are identical. In particular the graph is the span of **all** displacements in $`A`$. It is preserved by every translation and positive rational dilation.

To see that $`M`$ has zero kernel we apply [the real subspace restriction (14)](../prime-peaks/rotations.md#2-two-restrictions-from-scaling) to the annihilator of its kernel in the rational dual of $`U_R`$, identified with the real frequencies by evaluation at the drift. The kernel is available in real components. Indeed $`U_R`$ is fixed in such a component, and kernel membership of each of its countably many elements is invariant under time translations. The data are measurable by testing rational combinations of observed displacements.

The hypothesis of preservation under projections holds because each projection on the ordinary cell is induced by translation and dilation on the full space. The real subspace proof allows the full component and extra ordered data, as detailed in [the common frequencies argument](../prime-weyl/phases.md#3-the-common-frequencies). Thus the kernel is zero or all of $`U_R`$. The latter is impossible by distinctness of the finite coordinates.

Likewise the image of $`M`$ in $`U_C`$ is available in finite components. The ambient space there is countable and fixed, and we can test membership by the same rational combinations. Apply [the finite subspace restriction, Lemma 2](../finite-blocks/contraction.md#2-no-proper-preserved-subspace) to its annihilator. Again the image is nonzero, so it must be the whole space. This proves the existence of the isomorphism. Uniqueness holds because the observed gaps span the domain.

## 3. The joint translation component

For the final assertion of Theorem 2 it matters that a measurable basis can be chosen in the joint component. Use [the table of exact atoms](order.md#2-a-table-fixed-by-all-translations) for $`A`$ itself. Its rational span is the graph of $`M`$. Indeed every displacement in the cell belongs to the table, and in a real component every entry of positive weight is seen almost surely by ergodicity, simultaneously on this countable list. Thus we can read the graph from a standard Borel object invariant under all translations. Choose a basis from the table by measurable enumeration and rational dependence tests. Projections give bases of both spaces. In these fixed bases the drift coordinates are ordinary measurable variables invariant under all translations by the two coset constructions. They too are fixed in almost every joint component.
