# Arc relations and primitive even speeds

[THM_ARC_WINDING](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_ARC_WINDING].** Fix $`k\ge2`$ and $`B\subset\mathbb T`$ of positive measure, represented by finitely many closed intervals $`I_i=[a_i,b_i]\subset[0,1]`$ including possible singletons, with $`0\in I_0`$. Write $`kB`$ for the Minkowski sum. Form a rational homogeneous system in $`g_i`$ and slope $`e`$. Set $`g_0=0`$. For every two multisets $`I,J`$ of $`k`$ indices and integer $`h`$ impose

```math
\sum_{i\in I}g_i-\sum_{j\in J}g_j=he
  \qquad\text{if}\quad
\sum_{i\in I}I_i\ \cap\ \big(h+\sum_{j\in J} I_j\big)\ne\varnothing.
```

Here the intersection is in $`\mathbb R`$. Write $`d`$ for the rational dimension of the kernel.

**Step 2 [uses 1].** If the row span contains the pure slope row, then
$`\max_{x\in B}\|E x\|\ge 1/(2k)`$ simultaneously for every positive integer $`E`$. Indeed if the maximum is smaller, rounding $`E t`$ on $`I_i`$ gives a constant integer $`g_i`$. Every displayed equation holds with $`e=E`$, because its error is integral with absolute value strictly below one.

**Step 3 [uses 1].** Conversely, in the absence of the pure slope row the kernel contains an integral solution of positive slope. Every solution defines a continuous real function on $`kB`$, by

```math
F\big(\textstyle\sum t_i\bmod1\big)=\textstyle\sum(e t_i-g_i),\qquad t_i\in I_i,
```

using $`k`$ terms with repetition. The relations make this well-defined. Continuity follows by gluing finitely many closed pieces. For $`e\ne0`$ this excludes $`kB=\mathbb T`$, since the function is piecewise affine of one common nonzero slope. Also, one component of $`kB`$ cannot contain two distinct zeros of $`F`$ in this case.

**Step 4 [uses 3].** Assume a nonzero slope is possible. Take a basis of the zero-slope subspace, of size $`d-1`$. Their vectors of labels assign constant colors in $`\mathbb Q^{d-1}`$ to the intervals of $`B`$. Padding with zeros makes colors agree at overlaps modulo one. They affinely span since one is zero and the basis is independent. Write $`B_v`$ for the pieces of color $`v`$ taken together. Distinct sums of $`k`$ colors give disjoint subsets of $`kB`$ by Step 1.

**Step 5 [uses 4].** A sum of $`k`$ nonempty color pieces has measure at least the sum of their measures. For completeness, in $`\mathbb F_p`$ one has $`|X+Y|\ge\min(p,|X|+|Y|-1)`$ for nonempty sets. Use intersection when $`|X|+|Y|>p`$. Otherwise a failure would give $`|X|+|Y|-2`$ roots $`z`$ covering $`X+Y`$. Reduce $`\prod_z(x+y-z)`$ modulo the two monic root polynomials of $`X,Y`$. The remainder vanishes on their product, hence identically, but the coefficient at $`x^{|X|-1}y^{|Y|-1}`$ stays a nonzero binomial. Apply the iterated inequality on prime grids, using the grid points in each piece, with singletons rounded to the nearest grid point. The sum lies within $`k/p`$ of the true sum. Take limits using finite unions of intervals. Saturation is excluded by Step 3.

**Step 6 [uses 4,5].** In fact

```math
|kB|\ \ge\ \binom{k+d-1}{d}|B|.
```

Triangulate the color set using all points as vertices. One construction takes lower faces after lifting by squared norm plus small generic perturbations. Each point stays exposed by its old tangent functional, and no affinely dependent projected set cohabits a lower face by genericity. For each vertex choose one incident top simplex. Within a simplex of $`d`$ vertices the coefficient vectors $`(n_v)`$ of nonnegative integers of sum $`k`$ give distinct sums of colors. Equal sums across simplices use their common face with identical coefficients there. Charge $`n_v |B_v|`$ to that sum for every vertex assigned to this simplex. Step 5 pays all charges even on faces. The total coefficient per vertex is $`k\binom{k+d-1}{d-1}/d`$, as required. For $`d=1`$ use a point simplex.

**Step 7 [uses 6].** Sharp for general $`B`$. Use $`d`$ equal sufficiently short intervals with left endpoints zero and $`\epsilon(k+1)^j`$, $`0\le j\le d-2`$, for small positive $`\epsilon`$. Distinct $`k`$-multisets give disjoint sums strictly below one by base expansion. Only $`g_0=0`$ constrains the system. Each sum has length $`k`$ times the common length.

**Step 8 [uses 2,6].** If $`\max_B\|Ex\|<\delta\le1/(2k)`$ then $`|kB|<2k\delta`$ by the triangle inequality and preservation of Haar measure under $`E`$. Thus

```math
\binom{k+d-1}{d}|B|<2k\delta.
```

In particular $`|B|\ge4\delta/(k+1)`$ forces $`d=1`$ in any failure. This test is independent of the size of $`E`$.

**Step 9 [uses 1,3].** Let $`N\ge5`$, let $`U`$ consist of $`N-2`$ distinct pairwise coprime positive odd integers, and put

```math
r=1/2-1/N,\qquad B=\{x:\|ux\|\le r\ \forall u\in U\},\qquad k=\lfloor N/2\rfloor.
```

The only possible extra speed in a failure at $`1/N`$ is even by time $`1/2`$. For even $`E`$ the failure is exactly $`\max_B\|E x\|<1/N`$ by time $`1/2+x`$. Every integral solution has $`4\mid e`$ since $`\pm1/4\in B`$ and their doubles agree modulo one. More generally $`2q\mid e`$ whenever $`2\le q\le N/2`$ is coprime to all $`u`$. Indeed all points of the $`2q`$-grid except $`1/2`$ belong to $`B`$. On these points $`F`$ of Step 3 padded by zeros is odd and additive when the sum also belongs, by two-term relations. Thus $`F(j/(2q))=jF(1/(2q))`$ for $`|j|<q`$. The two representations of $`1/2`$ by $`(q-1,1)`$ and their negatives force $`F(1/(2q))=0`$.

**Step 10 [uses 8,9].** If $`|B|\ge4/[N(k+1)]`$, one integer suffices to decide whether **any** coprime extension fails. Unless $`d=1`$ with nonzero slope, none fails. Otherwise choose the primitive integral solution $`(g^*,E_*)`$ of positive slope. Any failing solution is its positive integer multiple. Thus $`E_*`$ itself fails and is coprime to $`U`$ if any admissible extension fails. In full, compute

```math
C=\max_{i,\ x=a_i,b_i}|E_*x-g_i^*|.
```

Exactly the multiples $`m E_*`$ coprime to $`U`$ with $`m C<1/N`$ fail. Necessity follows from Step 2 and sufficiency from Step 9. The same rule applies without a measure assumption whenever $`d=1`$ with nonzero slope. For any rank, dividing a failing solution by its integer content again gives a failure.

**Step 11 [uses 6,9].** Even without a measured lower bound, any failure requires
$`d\le N/2+O(\log N)`$ independently of all speeds. Indeed some translate of the cube $`[0,r]^{N-2}`$ receives mass at least $`r^{N-2}`$ under $`t\mapsto tU`$, by averaging. Subtract any preimage point to see $`|B|\ge r^{N-2}\ge 2^{2-N}\exp(-2)`$. At $`d=k`$, the binomial in Step 6 is at least $`4^k/(4k+2)`$ by the central coefficient. Each increment in $`d`$ through $`2k`$ raises it by a factor at least $`4/3`$ for $`k\ge3`$. This proves the assertion. The endpoint inequalities of Step 10 applied to arbitrary integral kernel vectors give an exact integer feasibility test in this dimension, with the coprimality condition on the slope. The central arc gives $`E<2\max(U)/(N-2)`$.

**Step 12 [uses 2,3,9].** The pure slope test at order two can work even when $`2B`$ has open gaps. Take

```math
N=13,\qquad U_0=(1,7,13,17,19,23,31,41,53,59),
```

and append any odd $`H\ge13000`$ coprime to the displayed entries. For $`B_0`$ defined by $`U_0`$ alone, $`2B_0`$ misses $`(4526/15847,197/689)`$ by the exact check below, hence $`2B`$ also misses it. Trim $`1/13000`$ off each end of every interval of $`B_0`$ cut at zero, dropping negative lengths. The double sum of the trimmed set contains $`[1/3,2/3]`$. Given $`x+y`$ there with $`x,y`$ trimmed, perturb by $`(t,-t)`$ with $`|t|\le 1/(2H)`$ to make $`H(x+t),H(y-t)`$ both congruent to half the centered representative of $`H(x+y)`$. Both distances are at most $`1/4`$, so $`[1/3,2/3]\subset2B`$. Both endpoints are zeros of $`F`$ since $`B`$ contains the order-three subgroup. Step 3 excludes nonzero slope. Thus for **every** integer $`E>0`$ the maximum of $`\|Ex\|`$ on $`B`$ is at least $`1/4`$. This family separates the order-two tests and does not assert that all odd lists pass either one.

**Step 13 [uses 1].** To form the relation space, clip each real sum of $`k`$ intervals to every intersecting integer cell $`h+[0,1]`$ and translate back by $`h`$. Attach its tuple label sum minus $`he`$. Impose equality on overlapping pieces. Sorting by left endpoint and comparing to a current piece reaching furthest right generates the same row span by transitivity. This keeps isolated points and both sides of the integer cut. The exact checker uses these rows, rational elimination, Step 7 equality families, and the two sums of Step 12.
