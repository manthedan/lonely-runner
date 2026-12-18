# Which progressions can be observed

[Main results and proof index](README.md)

## 1. The lists

Use at most $`N`$ distinct positive speeds in $`V`$. We will ask that the winning intervals of $`E\subseteq V`$ cover a set of times of positive limiting measure, up to a set of measure tending to zero. Each interval wins in the original election on $`V`$. There may be labels outside $`E`$, even ones sharing many centers with $`E`$.

Write $`E=S\sqcup W`$. Here $`S`$ is tight in progressions, in the sense of [the main statement](README.md). Impose one of the following conditions.

* The number of elements of $`E`$ in every grid $`g[CN]`$ is $`o_C(N)`$, uniformly in the positive integer $`g`$.
* The number of elements of $`S`$ in every translated grid $`h+g[CN]`$ is $`o_C(N)`$, uniformly in $`h,g`$.

In the first case we use both one-dimensional and higher-dimensional horizontal lattices. In the second use only the higher-dimensional ones.

We allow a positive integer $`G=G_N`$ and a weight $`\Omega_N(Gt)`$ where $`\Omega_N`$ is the indicator of a measurable subset of the circle. In this case require

```math
\max_{r\bmod G}|S\cap(r+G\mathbb Z)|=o(N). \tag{1}
```

Without the weight this condition and all the conditions on $`G`$ below are omitted. Assume $`\int\Omega_N\to\lambda>0`$ in the weighted case, and write $`\lambda=1`$ in the unweighted case.

## 2. The partition

Use the [progression extraction](../progressions/README.md#1-separating-the-speeds) on $`E`$. To recall the construction, for each fixed $`j`$ choose a maximal capture by $`j`$ generalized arithmetic progressions of ranks at most $`j`$ and volumes at most $`jN`$. Assign speeds to the first such progression containing them, in one fixed enumeration of all the successive families. Extract limits of the fractions divided by $`N`$ for every fixed part. The limiting fraction covered by finite prefixes tends to the supremum of the limiting maximal captures, since each prefix is itself of bounded complexity. Use a slowly increasing prefix attaining this supremum asymptotically. The unassigned speeds are sparse, meaning that every progression of fixed rank and volume $`O(N)`$ has $`o(N)`$ of them, by the argument of adjoining one more progression to a fixed prefix. Consequently only $`o(N)`$ speeds of $`S`$ are unassigned, by its tightness. The assigned parts have a tight tail. We can discard all parts of limiting density zero at a total cost of $`o(N)`$ elements by this tightness.

Give each positive-density part a [presentation](../progressions/bases.md#1-presentations). Thus on each of a bounded number of layers the speed has the form

```math
a(b)+h\cdot k,\quad b\in B,\quad k\in\mathbb Z^r
```

in a bounded horizontal window, with the hypotheses in [the relative Haar law](mixing.md#1-the-relative-haar-law). Take all comparability classes on a diagonal subsequence. Let $`g>0`$ be the generator of the image $`a(B)`$. In the weighted case pass further so that for every class the orders $`G/\gcd(G,g)`$ either stay bounded or tend to infinity. This distinction is invariant under comparability. Indeed for two comparable bases each generator divides a fixed multiple of the other. Thus it holds for every finite merging of parts in that class, including the finite-index enlargements used below.

Use every class whose order tends to infinity, or every class when the weight is absent, subject to the dimension restriction in Section 1. Denote the union of the used parts of horizontal dimension at least two by $`H`$, and that of dimension one by $`A`$. Put $`R=E\setminus(H\cup A)`$. Then

```math
|R\setminus W|=o(N). \tag{2}
```

Indeed in a bounded-order class each fixed part belongs to a bounded number of residue classes modulo $`G`$ by its presentation. Use (1). When dimension one is excluded, a fixed part in that dimension belongs to a bounded number of translated grids of length $`O(N)`$ by its presentation. Use the second condition of Section 1. These assertions for fixed parts suffice by the tight tail. When dimension one is used, zero layers there have only $`o(N)`$ labels in each fixed presentation by the first condition of Section 1, also after clearing bounded denominators.

## 3. Overlap with unused classes

Fix a finite presentation in a used class, including any fixed enlargement by bounded denominators as in [the horizontal calculation](horizontal.md). The list $`R`$ has $`o(N)`$ labels in every fixed rational window of this presentation, meaning the set of positive integer values

```math
a(b)+h\cdot k,\qquad |b|+|k|\le C,\qquad
b\in l^{-1}B,\quad k\in l^{-1}\mathbb Z^r,\quad 1\le l\le C
\tag{3}
```

for any fixed $`C`$ and integral $`l`$. For the sparse remainder this follows by covering the window by a bounded number of progressions of volume $`O_C(N)`$ as in [the lattice window argument](../progressions/coincidence.md#4-the-two-possibilities-on-later-ranges). One may multiply by $`l`$ first and partition indices by residues modulo $`l`$ to keep integer speeds after division.

For every fixed unused part the two presentations are noncomparable. If a positive fraction of labels from this part belonged to (3), we could fix a common $`l`$ and the two layers on a positive fraction. The count of hits on the shared speeds has expectation bounded below and is uniformly integrable by [the full-window bound](../progressions/incidence.md#1-conditional-counts) on the unused part. Thus the probability of such a hit stays bounded below.

But a hit would give bounded lattice points on both sides with one vertical coordinate exactly $`l`$ times the other, after clearing the denominator. The probability tends to zero by the [ordinary product law](../progressions/bases.md#2-joint-haar-law). Indeed the product of the two point intensities is Lebesgue in the two vertical positions, with the zero points omitted in homogeneous layers. One can use closed bounded boxes and pass to the limit first. In converging local frame charts the possible integral columns are bounded and the nonzero column condition persists. The resulting equality has zero probability by the intensity formula. This contradiction proves the assertion for each unused part. Apply tightness to finish (3).

## 4. The conditional contribution from the remainder

Let $`X_R`$ count the intervals won by $`R`$ in $`V`$. Use uniform time modulo $`N!`$, which agrees with uniform time modulo one on the hits and weight. Write $`Z`$ for all the ordinary observations at every fixed level in the used classes, leaving out the offsets for the dimension-one classes. In a joint limit under the normalized weight, the conditional expectation of $`X_R`$ given $`Z`$ is a constant, namely the limit of

```math
m_{R,N}=\frac{\mathbb E[\Omega_N(Gt)X_R(t)]}
{\int\Omega_N}. \tag{4}
```

Take $`\Omega_N=1`$ when the weight is absent. The counts have bounded second moment by the distinct-center estimate.

Here are details of the extension of [the external first moment](../progressions/external.md). Its only use of progression sparsity is in the estimates for [coincident centers](../progressions/coincidence.md). For each fixed linear or affine window in the proof those estimates use only (3). Indeed the progression boxes covering a fixed window can be kept in a fixed enlargement, since the side of length $`O_d(C/\lambda_i)`$ lies along a vector of length $`\lambda_i`$ and the chosen coset representatives can be taken inside the window. In the coincidence proof only [the bounded ratios at the end of Section 3](../progressions/coincidence.md#3-splitting-by-denominator-size) use sparsity. These lie in fixed rational dilates of the boxes and so are covered by (3). This applies also to the auxiliary shifted windows in the Poisson summation step.

For a product of bounded observation tests $`B(t)`$ with a centered factor $`F`$ at an old level $`m_0`$, apply [the prime identity (8)](../progressions/external.md#1-reducing-to-a-conditional-prime-step) to $`\Omega_N(Gt)B(t)`$. At prime $`p\equiv1\bmod m_0`$ the factor $`\Omega_N(pGt)`$ is bounded by one. The estimate (2) there for the conditional prime mean is in absolute value, so applies unchanged, using the just verified window bounds. The offset calculation is needed only in horizontal dimensions at least two.

For the centered differences on a dyadic block $`Q\le p<2Q`$, condition in the limiting law on the whole vector $`(\Omega_N(pGt))_p`$ as well as the old observations. At each fixed block the vector is independent of all the ordinary observations at every fixed level, including the primes of the block, by [relative mixing](mixing.md#1-the-relative-haar-law). More precisely take a limit of the vector first and use that every test of it is a function of $`Gt`$ modulo one. Thus the differences with these extra multipliers are still bounded, independent and centered given the old data and the vector. Their maximal partial sum has fourth norm $`O(\sqrt Q)`$ by the conditional fourth moment and martingale maximal inequality. As in the original proof, the enclosing small-window count has $`L^{4/3}`$ norm $`O(Q^{-3/4})`$, so the block costs $`O(Q^{-1/4})`$ in the upper limit, summable over dyadic $`Q`$. Taking $`N\to\infty`$ before the prime cutoff tends to infinity proves the claim for the dense product tests used there. Uniform boundedness of the second moment and passage through finite cylinders give the asserted conditional mean.

If the maximal projected weight of the winners of $`W`$ is $`o(1)`$ as in [the main statement](README.md), then

```math
m_{R,N}=M_V(R)+o(1). \tag{5}
```

Apply [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) to the sublist $`R\cap W`$, whose weights at each projected center can only decrease. The additional labels in (2) cost $`o(1)`$ even under the normalized weight. Without the weight (5) is immediate.
