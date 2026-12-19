# Triple estimates in one rational plane

[Main results and proof index](README.md)

## 1. Data and conclusions

Use $`P\to\infty`$, $`P\le N^{1/3+o(1)}`$, subpower meaning $`P^{o(1)}`$. Assume the labels of [Growing (1)](growing.md#1-statement) with the common normalization at G in [Lifts §1](lifts.md#1-normalization), using P in place of H. All labels have size at most $`N^{4/3+o(1)}`$. Use

```math
v/G=g (A,B)b_v,\qquad b_v=(x_v,y_v)^{\mathsf T}\in\mathbb Q^2,\qquad
|x_v|\le I,\quad |y_v|\le J,\quad \operatorname{den}(b_v)\le P^{o(1)},
```

where $`g,A,B`$ are positive integers, $`g\le P^{O(1)}`$, $`(A,B)=1`$, $`1\le I\le J`$, and

```math
IJ=NP^{o(1)},\qquad P^\lambda\le H_0=\max(AI,BJ)/N\le P^C \tag{1}
```

for fixed $`\lambda,C>0`$. A shifted row has $`x_v\ne0`$. Every role has $`O(N)`$ labels, distinct within the role.

Consider scores at three distinct centers on bounded hit windows as in [Lifts](lifts.md). At least two rows are shifted on every product considered. At least one list is sparse, $`E_+=o(N^3)`$. Scores have a fixed pair cap.

**Centered estimate.** For fixed radii $`r_i/N`$ on the three roles of sizes $`n_i`$, the expected total score is at most

```math
\prod_i (2r_i n_i/N)+o(1). \tag{2}
```

This estimate holds also on the combined scores of [Restoration](restoration.md). The additional hypotheses there permit the pair cap at one position to grow, as detailed below.

**Marked estimate.** Take two winner positions, sublists of a sparse list W using the same containing election, and a raw selection S from one observed box as in [Descent §1](descent.md#1-three-excesses). Use arbitrary label intervals as there. Suppose either

* both winning sublists have shifted rows and the third role is unrestricted, or
* one winning sublist has shifted rows, the other has $`x_v=0`$ throughout and satisfies Descent (1), and the raw selection has shifted rows.

In either case the expected total score is at most

```math
\mu_1\mu_2\mu_3+o(1),\qquad
\mu_i=N^{-1}\sum_{v\ \mathrm{in\ role}\ i}|I_{i,v}|\alpha_{i,v},
\tag{3}
```

where $`\alpha_{i,v}`$ is the actual winning fraction or one for the raw selection. The election may include labels outside the plane.

In the marked estimate we may assume $`|S|\gg N`$ by the pair cap and subsequences. Then the affine presentation has a rational lift $`C_0+C_1 j`$ to the plane with subpower denominators for the entire matrix and bounded rows on fixed enlargements, measured relative to I,J. This follows from [the lifting proof](../rational-planes/transfer.md#1-lifting-a-presentation) with kernel length now $`H_0 N/(IJ)`$. A fixed multiple of any index in a fixed horizontal enlargement is a bounded sum of differences of selected indices by the bounded sums lemma there. Clearing the boundedly many individual denominators costs a subpower. Any two rows so assigned agree by the kernel length. The same uniqueness verifies addition, giving the linear matrix over the full index box and the offset by subtraction. The given bounds on the physical affine form imply from [Classes (6)](classes.md#3-observed-selections) that a divisor $`J_0`$ of G divides all physical coefficients, with $`G/J_0`$ subpower. We keep both facts for the marked argument.

## 2. The cuts

Use the [splitting by row denominators](../rational-planes/centered.md#1-splitting-by-denominators). Split also by $`d_v`$ of Growing (1), and separate the third role into shifted and axis positions if necessary, putting the two shifted roles first here. Take D the product of the three row denominators times a common denominator of the lift matrices if used. Write

```math
c_v=D b_v,\qquad u_v=(A,B)c_v,\qquad H=DH_0,\qquad K'=D^2 IJ/N.
```

The row bounds become $`DI,DJ`$ and normalized rows are $`X_v=(x_v/I,y_v/J)`$. Fixed rescalings for bounded intervals are harmless. Changing scalar time to $`Gg t/D`$ preserves numerators and errors at the new integer labels $`u_v`$, with time averaged on suitable common periods for the tests used. The speed ratios and central equations are unchanged. All geometric and arithmetic cuts depend only on rows and on common-shift invariant quantities. They can be imposed on the original labels.

In the following allow pair loads $`K_*`$ with $`\log K_*=O((\log\log P)^3)`$. Take $`R=P^{o(1)}\to\infty`$ dominating the number of products, $`K_*`$, $`D`$, $`K',1/K'`$ and all other prescribed subpower losses in the preliminary cuts, with $`Q=R^{100}`$. Use the following requirements up to total score loss $`o(1)`$.

* Shifted rows have nonzero second coordinate and integral content after clearing denominators at most $`Q^3`$. Indeed the excluded count per product is $`O(DI+NK'/Q^3)`$ by summing over common divisors, using nonzero coordinates. If the third role is on the axis, omit it when I is at least a fixed power of P, since its size per product is $`O(DJ)`$. We work after subsequences where either such a fixed power holds or $`I=P^{o(1)}`$.
* Require $`\tau_H`$ subpower for the nonzero $`u_v`$ and the nonzero short coordinates of the integral rows, in the notation of Growing (4) with multiplier H. For $`u_v`$ this costs $`O(NP^{-2})`$ labels per product by [Regularity §1](regular.md#1-typical-labels-and-pairs) with a large fixed moment parameter since $`u_v\le 2NH`$. For a short coordinate use the same estimate on $`[-DI,DI]`$ and count $`O(DJ)`$ partners. Thus the extra divisor restrictions in [Plane kernels](plane-kernels.md) hold.
* Require at each pair

```math
|\det(X_v,X_w)|\ge Q^{-8},\qquad
(u_v,u_w)\le Q^{10},\qquad
u_v\ge NH Q^{-8}\ \text{at every shifted position}. \tag{4}
```

Use [the planar gcd and determinant bounds](../no-kernel/geometry.md#2-common-factors-after-restriction-to-a-plane) and [the velocity strip](../dense-boxes/transverse.md#2-divisors-and-exceptional-pairs). The excluded count per product is $`O((NK')^2(Q^{-4}+1/(DJ)))`$, using the shifted row in each pair. Since $`DJ\ge N^{1/2-o(1)}`$, the distinct-center probability $`O(N^{-2})`$ and load bound suffice. In particular every remaining pair has height at least $`NH Q^{-18}`$.
* Require $`|u_v m_w-u_w m_v|\ge H Q^{-20}`$ at every pair. Counting nonzero displacements gives a probability cost $`O(Q^{-12}/N^2)`$ per pair before the load by (4). Where [the multiplier cuts](../dense-boxes/transverse.md#3-the-multiplier-cuts) are used, impose them only on nonzero levels below. The common multiplier divisor divides a nonzero integer of magnitude $`O(K')`$ there. A prime-power factor in a pair of primitive multipliers divides the third speed. The subpower divisor restriction, the gcd cut in (4) and the displacement count of that proof show that any fixed positive power cutoff in H costs $`H^{-c+o(1)}`$ total per product for some fixed $`c>0`$.

## 3. Central terms

Let a be the primitive relation among the three rows, with all entries nonzero by (4), and write $`\ell=a\cdot m`$ on the numerator vector m. On $`\ell=0`$ require

```math
\|a\|_\infty\le Q^{30}. \tag{5}
```

Indeed use [the minor count](../no-kernel/geometry.md#3-two-coordinate-minors) exactly as in its §4. The opposite coefficient in absolute value s divides the nonzero integral minor and the nonzero displacement, hence for $`s>Q^{20}`$ the total cost per product is

```math
O\left(K_* (K')^2 Q^{10}
\sum_{s>Q^{20}}\tau(s)/s^2\right).
```

This is negligible after summing the products. Since the normalized minor is at least $`Q^{-8}`$, the other coefficients then obey (5) as well.

Recombine the products at the original labels. Apply [Growing §2](growing.md#2-application-to-central-scores) with the rational values at each anchor given by taking determinants against its row $`b_x`$. The divisor test follows from [Records §1](records.md#1-the-determinant-test). Each pair contains a shifted row of nonzero second coordinate by the cuts, and only subpower many denominator products occur. The pair heights exceed $`NP^{\lambda/2}`$. For the restoration scores split into the prescribed patterns, with a fixed pair cap at two pairs and the maximum-per-center and retention assumptions there. Thus the total central score is $`o(1)`$ in all cases.

## 4. Nonzero levels

For a given triple the measure in the two-coordinate torus with integral rows $`c_v`$ on any level is

```math
\frac{1}{N^2 |a|}\,d\mathcal H^2(\xi)
  \quad\text{on }a\cdot\xi=-N\ell. \tag{6}
```

Here $`\xi`$ is the vector of scaled errors and $`|a|`$ denotes Euclidean length. Numerator residues on that level are uniform subject to $`a\cdot m\equiv\ell`$ in the modulus used, as in [the two laws](../planar-moments/torus.md#1-the-two-laws). Each nonzero level sum over a fixed bounded error box has total mass $`O(N^{-3})`$ per triple since there are $`O(|a|/N)`$ levels.

For (2) discard all restrictions on the score except bounded intervals, nonzero levels and cuts. Use a smooth nonnegative majorant on slightly enlarged centered intervals. Apply [Plane kernels](plane-kernels.md) on cells meeting the cuts, retaining half the separation thresholds inside each such cell. Uniformly over all products its error sums to $`o(1)`$. Indeed all parameters are uniform at subpower size with $`\log H/\log P`$ in a fixed compact subinterval of $`(0,\infty)`$. If no common power worked, select worst products with loss exponents tending to zero and apply that result on a further subsequence. The ordinary cuts can be dropped in the torus upper bound. Summing (6) over nonzero levels is bounded by the volume of the enlarged error box times $`N^{-3}`$, since its parallel sections have even nonincreasing area in absolute distance from the center. Shrink the enlargements after summation. This proves (2).

For the restoration assertion require the sum of scores per **ordered label triple** to be at most one, and each separate pattern to satisfy the hypotheses in §3. Then the same single raw bound applies in this step, without a factor for the number of patterns. The specific scores and their cutoff are checked in [Restoration](restoration.md).

For (3) we need two winner tests, and possibly an extra test for the structural lattice. The passage to (6) with these tests and the evaluation of the upper bound are in [Marks](marks.md).
