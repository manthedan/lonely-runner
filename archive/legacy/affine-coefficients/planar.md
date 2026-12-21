# Planar lists

[Main results and proof index](README.md)

## 1. A centered class in the plane

Take a primitive integral form $`n=(A,B)`$, positive integral half-lengths $`1\le I\le J`$, and

```math
IJ=NK,\qquad K=N^{o(1)},\qquad
H=\max(|A|I,|B|J)/N\ge N^\epsilon
```

for fixed $`\epsilon>0`$, with $`1/K=N^{o(1)}`$. Speeds are represented by integral columns $`z=(z_1,z_2)^T`$ with $`|z_1|\le I`$, $`|z_2|\le J`$, via $`v=n z`$. Suppose $`V`$ is an almost cover by at most $`N`$ distinct positive speeds, with only $`o(N)`$ of the columns having $`z_1=0`$.

**Theorem.** After subsequence extraction, [the full conclusion for polynomial tests](coefficients.md#1-the-statement) holds on a single class of dimension $`d\ge2`$. The horizontal form $`\Phi(j)=bj`$ of that class has a representation

```math
m\Phi(j)=n Cj
```

for a fixed integer $`m\ge1`$ and integral matrices $`C=C_N`$ with two rows, of rank two for all sufficiently large $`N`$. The columns $`Cj`$ stay in a fixed enlargement of the original planar box on each fixed bounded horizontal window. Whenever a multiplier $`a`$ in a fixed bounded range supplies an index in that window, its actual selected column is eventually $`a Cj/m`$. In particular $`I\to\infty`$.

The implication uses no upper bound on the generators. The assertions refer to the original almost cover after deleting the $`o(N)`$ unshifted labels. The class and its centered selection use the minimal prefix and progression decomposition of [Integer multiples](../affine-rays/README.md).

First remove the unshifted labels, preserving almost coverage. The [planar mass argument §1](../planar-moments/consequences.md#1-the-limits-of-the-two-winning-masses) already excludes $`H>N^{10}`$ on any further subsequence. Its short-relation proof uses the scaled kernel minimum $`H/K`$ and the bound $`O(I)=o(N)`$ on the number of shifted labels on a line through zero. We can therefore work with polynomial speed bounds. By [the planar pair cuts](../planar-moments/torus.md#4-using-the-upper-bound), outside $`o(N^2)`$ ordered pairs the two columns are independent and

```math
H(v,w)\ge NH Q^{-18},\qquad Q=\max(K,\log N).
\tag{1}
```

In particular no grid of length $`O(N)`$ contains a positive fraction of the labels.

Here are the required substitutions into the proof of polynomial tests.

1. The [choice of a speed scale](../central-layers/offsets.md#1-choosing-the-speed-scale) uses only the preceding grid and exceptional-pair exclusions. It gives the same tightness and $`\nu(\{0\})\le47/50`$, and rules out positive-density zero layers in dimension one. The [planar mass argument](../planar-moments/consequences.md#4-the-structural-lower-bound) applies to the prefix and gives $`m_{\mathrm{sparse}}<13/9`$.
2. All the required finite systems of presentations lift by [the planar embedding](../planar-moments/embedding.md#3-merging-and-transformations). Thus their conditional sparse first and second moments, including polynomial observations and numerator residues, hold by [the planar conditional proof](../pair-sparse/planar.md#2-conditional-moments-before-imposing-the-joint-mark). Scaling every speed and observation by a fixed modulus to allow unrestricted labels preserves the lifted hypotheses. Every fixed union of integer dilates has the same shifted property, lifted bounds and sparsity by the Fourier triangle inequality. This covers the dilation average as well.
3. The remaining arguments on progression observations, markers, prime selection and integrated coverage impose no other pair-height hypothesis. Prime decisions and changes of time can use the **original** labels in the proof. The fixed simultaneous scalings above are internal to the proofs of conditional identities at a single time. They leave those identities unchanged.

To verify the assertions about the planar columns, fix the resulting class and apply the embedding to its chosen base, giving $`m,C`$. For each fixed window and multiplier bound, a supplied speed has actual column $`z`$ satisfying $`n(mz-a Cj)=0`$. The latter column is in a fixed enlargement of the box. It is therefore zero for all sufficiently large $`N`$ by the scaled minimum. Use the conclusion with failure rate $`1/2`$ on any fixed positive-volume subball to get $`\gg N`$ supplied indices. Each speed arises at most $`2T`$ times, by injectivity for each multiplier. Thus $`\gg N`$ shifted labels lie in the image of $`C`$ over the reals. A proper subspace would contain only $`O(I)=o(N)`$ such labels, so $`C`$ has rank two. Finally choose any vector $`e_i`$ of the standard basis. The vectors $`r e_i`$ for integers $`1\le r\le\|P e_i\|^{-1}`$ all belong to the unit window. Thus the first entry of $`C e_i`$ is $`O(I\|P e_i\|)`$, zero eventually on any subsequence of bounded $`I`$. This would contradict rank two.

## 2. Partition-regular systems on the original columns

Fix $`\epsilon,\delta>0`$, an integer matrix $`D`$ with $`s\ge1`$ columns satisfying the [columns condition](../rado-speeds/README.md#1-the-alternative), and put $`r=s-\operatorname{rank}D`$. Fix positive integers $`q,h,L`$ and $`\zeta>0`$. There are constants $`c>0`$, $`C_0<\infty`$ and $`N_0`$ with the following property.

Take $`N\ge N_0`$, the same box and primitive row as above, now requiring $`IJ\le N^{1+c}`$ and $`H\ge N^\epsilon`$. Let $`V`$ be at most $`N`$ distinct positive speeds from the box with avoidance probability less than $`c`$. Then at least one of the following holds.

* At least $`cN`$ speeds lie in $`|B|[1,J]`$.
* In every $`q`$-coloring of $`V`$ there is one color and one integer $`1\le e\le C_0`$ giving at least $`c N^r`$ distinct ordered vectors of shifted speeds $`(v_1,\ldots,v_s)`$ satisfying all the following conditions.
  * Writing $`z_i`$ for the planar column of $`v_i`$, we have $`h\mid z_i`$ coordinatewise, $`D(v_i)_i=0`$ and $`\sum_i D_{ji}z_i=0`$ for every row $`j`$ of $`D`$.
  * For $`1\le l\le L`$, all $`l^e v_i`$ occur in that color, on the actual columns $`l^e z_i`$. Each wins at most the fraction $`\zeta`$ of its centers in the election inside that color alone.
  * At inequivalent positions $`i,j`$, the two planar columns are independent, and every pair of the indicated dilates at those positions has height at least $`NH/N^\delta`$. Equivalence means that the two coordinates agree identically on $`\ker_{\mathbb Q} D`$.

To prove this, take a contrary sequence with $`c\downarrow0`$, $`C_0\to\infty`$ and $`N\to\infty`$, retaining a violating coloring. The union bound gives $`|V|\ge(1-o(1))N/2`$. Hence $`IJ/N`$ is bounded below and subpower. Only $`o(N)`$ labels are unshifted, so §1 applies.

Use the [power-multiplier proof](../rado-speeds/multiples.md) with $`mh`$ replacing $`h`$. Its initial bound with $`\kappa=1/2`$ follows from §1 since the sum of labels supplied at one index dominates the indicator of any supply. Next [the finite coloring and counting argument](../rado-speeds/counting.md#1-the-structured-functions-cover-a-box) uses only this initial bound against polynomial tests, reduced bases and injectivity on fixed windows. It supplies a common color, a fixed exponent and $`\gg N^r`$ distinct vectors. In that proof every speed at one of the output positions has the form $`c_\tau\Phi(j)`$ for one fixed signed multiplier divisible by $`mh`$, on a fixed bounded window. Thus its planar column $`c_\tau Cj/m`$ is divisible by $`h`$, as claimed. Its dilates have the stated columns by §1. All fixed equations on speeds hold on their columns because each difference in question is in a fixed enlarged box and the scaled kernel minimum tends to infinity.

Finally for each inequivalent pair of positions and each pair of fixed dilates, exclude the $`o(N^2)`$ bad pairs of (1). This costs $`o(N^r)`$ vectors. Indeed the coordinate functionals of the two positions on the kernel are independent, by [the full-rank coloring construction](../rado-speeds/coloring.md#1-the-required-rank), so there are at most $`N^{r-2}`$ possible solution vectors with their two entries fixed. The remaining pairs have height at least $`NH/N^\delta`$ for large $`N`$. Returning any discarded labels of the same color can only lower winning fractions. This contradiction proves the finite assertion.
