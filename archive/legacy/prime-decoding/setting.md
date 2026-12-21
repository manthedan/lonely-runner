# The marked laws and their candidate lists

[Main results](README.md) · [Pulling back characters](characters.md)

Use the [all-prime process](README.md#1-setting). All components in this argument are for real translations. The following are the earlier inputs, with the notation we will use.

## 1. The component data

Every pair of distinct points at a recurring real gap belongs to a common real class of positive rate, by [the lag theorem](../prime-lags/README.md). These classes split into cosets of rational subspaces, by [the finite-dimensional direction theorem](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). Every occupied coset has positive rate. Here and below a coset as a point selection means just the observed members. Rates on all mark sets in the extra marks $`x`$ are preserved under every residue projection, which gives a bijection on the classes and on these cosets.

For each class write $`U\subset\mathbb R`$ for its rational direction space, $`r=\dim U`$, and $`L:U_\mathbb R\to\mathbb R`$ for physical evaluation on the real scalar extension. There is a drift $`u\in U_\mathbb R`$ with rationally independent coordinates, $`L(u)=1`$. These data are unchanged under projection in the physical rational space. Group classes into the [blocks linked by a change of scale](../prime-ratios/counts.md#1-directions-and-notation). Thus classes with data $`U,u`$ and $`U',u'`$ are in one block if for some nonzero real $`d`$ we have

```math
dU=U',\qquad M_d u=d u',
```

where $`M_d`$ is the real extension of the rational map given by multiplication by $`d`$ on $`U`$. This equivalence is preserved under the projections.

Mark a finite ordered list of distinct occupied cosets, one distinguished as $`C`$ and all others in blocks different from that of $`C`$. Write $`D`$ for the ordered tuple of the other point processes with all their marks. The members of this tuple need not be in different blocks from each other. Marking uses summation over all eligible choices with rates above fixed positive thresholds, then normalization if the total is positive. One can require a given dimension of $`C`$. These operations preserve the projection laws by the bijections. See [the tuple construction](../prime-ratios/coverage.md#1-the-classes-to-be-removed). An equivalent way to apply almost sure assertions obtained with such lists is to exhaust by decreasing thresholds. On forgetting some markings the resulting law is dominated by a bounded multiple of the law with those markings omitted, with invariant density. Almost every joint component therefore projects to a corresponding component of the smaller list, by ergodicity of each image and uniqueness of ergodic decomposition.


## 2. Lattice phases

Use the [hidden positions](../prime-hidden/coordinates.md) in an ergodic extension over the marked component, for each member of the list. Such extensions may be used jointly by conditional independent joining and ergodic decomposition. For each coset,

```math
H=(U_\mathbb R/\mathbb R u)\times(U\otimes_\mathbb Q\mathbb A_f),
  \qquad
\mathcal D=\{(v,\iota(v)):v\in U\},\qquad
\iota(v)=(v+\mathbb R u,v_f).
```

Here $`v_f`$ is the diagonal finite vector in rational coordinates. Haar volume $`dy`$ on $`H`$ gives covolume one to $`\mathcal D`$ in $`\mathbb R\times H`$, using Lebesgue measure in time. Division by $`p`$ in $`H`$ multiplies volume by $`p`$.

Every member has a hidden position $`y_i`$ and $`(s_i,y_i)`$ belongs to one random translate of $`\mathcal D`$. The phase $`\Phi`$ of this translate is Haar on

```math
(\mathbb R\times H)/\mathcal D
  \simeq(\mathbb R^r\times\mathbb A_f^r)/\mathbb Q^r
```

using a rational basis. The isomorphism uses the inverse of the real map $`v\mapsto(L(v),v+\mathbb R u)`$. Choose the representative in $`[0,1)^r\times K^r`$, $`K=\widehat{\mathbb Z}`$. These coordinates are independent uniform in this product. A character given by a rational row $`a`$ is

```math
\chi_a(w_\infty,w_f)=
  \exp\left(2\pi i\left(a w_\infty-
  \sum_\ell\{a w_\ell\}_\ell\right)\right), \tag{1}
```

with finite sum of local fractional parts. Its temporal frequency is $`a u`$ up to the choice of translation sign. All characters arise this way, as in [the rotation argument](../prime-peaks/rotations.md#1-the-spaces-of-frequencies).

Within each typical joint component **the phase of $`C`$ is independent of the tuple of the other phases** by [independence across blocks](../prime-peaks/rotations.md#3-relations-between-several-spaces). This input only controls phases. We will prove independence from the observed processes $`D`$, which also specify the occupancies and marks.


## 3. Lists of candidates

For a coset of rate $`c_0`$ write $`f(y)\,dy`$ for the probability of its hidden position at a typical point, and write $`e(y)=c_0 f(y)`$. We have

```math
0\le e\le1,\qquad\int e(y)\,dy=c_0.
```

The full translate gives a countable list of candidates. Its mean measure in $`(s,y)`$ is $`ds\,dy`$ by the covolume normalization. The mean measure of occupied positions is $`ds\,e(y)\,dy`$. The label at each occupied position is given by $`\lambda=F(y)`$ for a measurable function $`F`$ into $`K`$, Haar distributed under $`f(y)\,dy`$. All these inputs come from [the hidden residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues).

A projection to $`j\bmod p`$ conditions on $`F(y)\equiv j`$ and sends $`y\mapsto y/p`$. The phase becomes $`\Phi/p`$, since multiplication by $`1/p`$ preserves the rational lattice and the selected points are on that image translate. In these coordinates the new hidden density is

```math
f'(y/p)=1_{\{F(y)\equiv j\bmod p\}} f(y). \tag{2}
```

This is an ergodic extension of the projected law, since projection intertwines translations up to rescaling time. The law of the underlying marked component after projection is the original law.

Here and below the positions in an ergodic extension are unique up to a common translation separately in each hidden space. Indeed join two such extensions over the original component, and observe in almost every component of the joining that the marginals are unchanged and the differences of the positions on corresponding points are constant by invariance of their differences and ergodicity. Thus any intrinsic statistic of the extended component is valid with the original law in each projection. We allow measurable rational bases chosen from the underlying marked component. For example one may take successive linearly independent members in an enumeration of the countable list of observed gap atoms of the coset, which span $`U`$. All tests of a character correlation below take its absolute value, eliminating the change of phase due to translating hidden coordinates.
