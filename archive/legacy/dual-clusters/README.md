# Concentration of close frequencies from incident lattices

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Take a family of planar lattices of prime index, many of whose bounded vectors come from a common list. Call two members adjacent when they share a point of the list. The usual progression estimate at a critical exponent allows many close pairs of frequencies of adjacent members to accumulate in a few squares. We prove a power saving for this concentration and consequently for the nonconstant part of the progression estimate.

## 1. Setting

As $`P\to\infty`$ allow uniform factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Use the maximum norm. Let $`\Lambda`$ be a planar lattice, $`Y\subset\Lambda`$ a set of pairwise nonproportional primitive vectors, and $`\mathcal L`$ a set of distinct index-$`p`$ sublattices $`L\subset\Lambda`$ with $`p=p_L\asymp_*P`$ prime. Repeated indices are allowed. Assume

```math
\begin{gathered}
d=\det\Lambda\asymp_*P^{-5/3},\qquad
|Y|\lesssim P^{4/3},\qquad |\mathcal L|\lesssim P,\\
1/2\le \|y\|\le 1\quad(y\in Y),\qquad
|L\cap Y|\gtrsim P^{2/3}\quad(L\in\mathcal L).
\end{gathered} \tag{1}
```

Write $`L\sim M`$ if $`L,M\in\mathcal L`$ are distinct with a common point of $`Y`$. Write $`G=\mathbb R^2/\Lambda^*`$ with the quotient distance, where the star denotes the dual lattice for the dot product.

Use the set of nonzero frequencies

```math
\mathcal D=\bigcup_{L\in\mathcal L} ((L^*/\Lambda^*)\setminus\{0\}).
```

Each $`z\in\mathcal D`$ determines its member $`L_z`$ as the kernel of the character on $`\Lambda`$. Call $`(z,w)`$ close if

```math
L_z\sim L_w,\qquad \|z-w\|_G<1/100. \tag{2}
```

Throughout, pairs are ordered.

## 2. The estimates

**Theorem 1.** There is an absolute $`\epsilon>0`$ such that for any $`\mathcal Z\subset\mathcal D`$ with $`|\mathcal Z|\lesssim P^{5/3}`$ the number of close pairs in $`\mathcal Z^2`$ is

```math
O(P^{7/3-\epsilon}).
```

In the entire set $`\mathcal D`$ every two adjacent members supply $`\asymp_*P^{1/3}`$ close pairs. In particular the theorem prevents a list of $`\lesssim P^{5/3}`$ frequencies from capturing the full exponent of the count when there are $`\asymp_*P^2`$ adjacent pairs of members.

**Theorem 2.** Take distinct nonzero integers $`r,s`$ with $`|r|,|s|\lesssim1`$, and any complex coefficients $`(a_y)_{y\in Y}`$. Put

```math
F(\xi)=\sum_{y\in Y}a_y\exp(2\pi i\xi\cdot y).
```

Then for some absolute $`\epsilon>0`$

```math
\sum_{\substack{z,w\in\mathcal D,\ L_z\sim L_w\\
\|r z+s w\|_G<1/100}}
|F(z+w)|
  \ll P^{8/3-\epsilon}
  \left(\sum_{y\in Y}|a_y|^2\right)^{1/2}. \tag{3}
```

The [progression application](frequencies.md#2-a-progression-estimate) identifies the remaining constant term. These results concern the endpoint $`J=1`$, $`\omega=\tau=2/3`$ of [Parallel classes](../parallel-classes/README.md#1-incidences) and do not exclude (1) at the endpoint.

## 3. Proof

* [Multiplication by an interval](ratios.md) proves the finite-field estimate used to compress each frequency list.
* [Small squares](squares.md) bounds the number of squares of small radius that contain many members of $`\mathcal D`$.
* [Close pairs](pairs.md) proves Theorem 1 by passing from each pair of lattices to one canonical pair of frequencies.
* [Frequencies](frequencies.md) proves Theorem 2 and applies it to progressions.

## 4. Checks

Run [the finite diagnostics](check_clusters.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_clusters.py
```

The ratio test uses 2,006 residues and 35,328 paths. Of 16,124 endpoint tests, 3,970 have rank one and 5,770 have rank two. The rotation test checks 848,152 pairs in 139 rows, finding 474 close pairs and testing 1,896 changes of coefficients. The normal test uses 2,278 lifted systems with at least three shared directions. It checks 516 normals when the combined rank and the first projected rank are both three. Of these, 411 systems have more than three shared directions and 333 have both normal coefficients nonzero. It verifies the squared volume identity by Gram determinants. These checks illustrate finite steps and do not verify the asymptotic savings.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
