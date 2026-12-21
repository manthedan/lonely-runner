# Centered tests and rational rows

[Main results and proof index](README.md)

Use the [planar data](README.md#1-planar-data) and notation there. We use the planar comparison with small congruence moduli and its proof for admissible tests in [Mixed moments](../planar-moments/torus.md#2-admissible-tests-and-cuts). We detail where a uniform power saving is needed, and where global sparsity or the score cap is used.

## 1. Splitting by denominators

In each plane split each list by row denominator, separating the third list further into shifted and long-axis rows. In a product of three such parts take $`D`$ equal to the product of their three denominators, optionally multiplied by any further specified integer of subpower size. Use integral rows and labels

```math
c_v=D b_v,\qquad u_v=n c_v=(D/g)v.
```

The half-lengths are $`DI,DJ`$ now, and the parameters of the planar comparison are $`K'=D^2K`$, $`H'=DH`$. Rounding half-lengths upwards where necessary changes them by bounded factors only. A fixed change of the reference size also permits errors in any given fixed bounded intervals. Neither operation affects the fixed power gap in $`H'`$.

For time in this product use $`s=gt/D`$, so $`u_vs=vt`$ and the numerators are unchanged. To average an upper bound given by tests on the $`u_v`$ and numerator residues, average the old time first on a multiple of $`D`$ and of all the required periods, which is legitimate by periodicity. We then have whole periods for the new tests. Pair and triple heights and all reduced ratios are unchanged. Two candidate centers under consideration are equal modulo one exactly when equal on the common real lift, since the errors are bounded. This equality is unchanged by the common rescaling.

Let $`R=N^{o(1)}\to\infty`$ simultaneously dominate the number of products, all the new $`K',1/K'`$, the values of $`D`$, and $`K_*=\lceil\exp((\log\log N)^3)\rceil`$. Use $`Q=R^{100}`$. At this step allow each pointwise pair load to be $`O(K_*)`$. The following cuts have total score loss $`o(1)`$, also over all the products.

1. Omit shifted rows of zero second coordinate or content $`\gcd(c_{v,1},c_{v,2})>Q^3`$. Omit also the long-axis rows in a product when the shorter side length exceeds $`N^{\sigma}`$ for some fixed $`\sigma>0`$. The first omission costs $`O(DI+N K'/Q^3)`$ labels per product by summing the elementary content bounds on rows of two nonzero coordinates. The second costs $`O(N^{1-\sigma}K')`$. These losses are negligible by the distinct-center probability $`O(N^{-2})`$ at each pair and the load bound.
2. Use normalized coordinates $`X_v=(c_{v,1}/(DI),c_{v,2}/(DJ))`$. Outside negligible pairs require

```math
|\det(X_v,X_w)|\ge Q^{-8},\qquad
\gcd(u_v,u_w)\le Q^{10},\qquad
u_v\ge NH' Q^{-8}\quad\text{at shifted positions}. \tag{7}
```

Indeed each pair contains a shifted label. The [determinant and gcd bounds](../no-kernel/geometry.md#2-common-factors-after-restriction-to-a-plane) and [velocity strip bound](../dense-boxes/transverse.md#2-divisors-and-exceptional-pairs) omit at most

```math
O((NK')^2(Q^{-4}+1/(DJ))+(NK')^2 Q^{-10})
```

pairs per product. Here $`DJ\ge N^{1/2-o(1)}`$. This still costs $`o(1)`$ after paying the number of products and the loads. In particular the remaining pairs have reduced height at least $`NH'Q^{-18}\ge N^{1+\epsilon/2}`$.
3. Require $`|u_v m_w-u_wm_v|\ge H'Q^{-20}`$. Counting nonzero multiples of $`\gcd(u_v,u_w)`$ and using the faster speed in (7) gives a cost $`O(Q^{-12}/N^2)`$ per pair before the load. For the possible extra multiplier gcd cuts in [the comparison](../planar-moments/residues.md#1-claim-and-notation), on a nonzero numerator level the common factor of the cross product of the primitive speed vector and the numerator vector divides an integer of size $`O(K')`$. Apply [the multiplier cuts](../dense-boxes/transverse.md#3-the-multiplier-cuts). The gcds in (7) and divisor counts of the $`u_v`$ are subpower, while the cutoff gives a power saving. This absorbs both the loads and all the products.

Use the axis omission in step 1 after passage to a subsequence for the side-length exponents, or uniformly as follows. Whenever the shorter side has exponent bounded away from zero, omitting all axis rows gives a fixed power saving. Otherwise the axis comparison holds on every sequence tending to exponent zero. To see uniformity over products, consider the worst comparison for the products with a nonempty axis list, with the option of omitting this list entirely at its size bound. On a subsequence realizing a vanishing saving exponent the shorter side would have exponent tending to zero. Then the axis comparison gives a fixed positive saving exponent on a further subsequence, a contradiction.

## 2. Nonzero levels

For the remaining triples let $`a=(a_1,a_2,a_3)`$ be the primitive integral relation among the three rational rows, unique up to sign and with all entries nonzero by (7). Put $`\ell=a\cdot m`$ with $`m`$ the numerator vector. On $`\ell\ne0`$ discard the score, retaining the hit conditions and comparison cuts. As in [the transfer proof](../planar-moments/torus.md#4-using-the-upper-bound), use all regular cells meeting the geometric cuts. The separations retain at least half their thresholds. Include the extra multiplier cuts from step 3 on the original side as needed.

The transferred measure, on the torus of two independent coordinates, assigns each level the error measure

```math
\frac{1}{N^2|a|}\,d\mathcal H^2(\xi)
  \quad\text{on}\quad a\cdot\xi=-N\ell. \tag{8}
```

Here $`|a|`$ is Euclidean length and $`\xi`$ is the vector of scaled errors. Nonzero levels have $`|\ell|\ll K'`$, since the components of $`a`$ are bounded by $`2NK'`$ up to fixed factors. We can use any fixed smooth nonnegative majorant of the intervals. On the torus drop the regular cell restriction. In any fixed bounded error box the total nonzero mass per triple is $`O(N^{-3})`$, since each section has bounded area and there are $`O(|a|/N)`$ nonzero levels. Thus shrinking the smooth majorants after taking limits is legitimate for the centered upper bound, using slightly enlarged centered boxes. More explicitly, the section areas of such a box are even and nonincreasing with absolute distance from the center. Summing (8) over $`\ell\ne0`$ is bounded by the volume times $`N^{-3}`$ by one-sided Riemann sums. This gives (3) for the nonzero levels.

For clarity the comparison errors used here, and later for [the compact majorants](transfer.md), sum to $`o(1)`$ over the products. The uniform $`O(N^{-c})`$ error of [the arithmetic comparison](../planar-moments/residues.md#1-claim-and-notation) holds after extraction. Given uniform subpower bounds it can be taken with a common fixed positive exponent by selecting a worst product and passing to further subsequences if necessary. The same argument applies to the option in step 1. In [passing to admissible tests](../planar-moments/torus.md#3-integer-and-real-fibers) the number of cells costs a fixed power as small as desired, and freezing a Lipschitz test in each cell costs a power saving by the mesh. All other splittings there are subpower. Thus for sufficiently small fixed positive exponents on the test complexity the sum of comparison errors tends to zero even over $`N^{o(1)}`$ products. In (3) the torus volumes are summed on the actual disjoint label products.

## 3. Zero levels

First require constant pair loads. At $`\ell=0`$ both the original speeds and their numerators satisfy $`a`$. We may assume

```math
\|a\|_\infty\le Q^{30}. \tag{9}
```

Indeed, as in [the primitive relation bound](../no-kernel/geometry.md#4-consequence-for-central-scores), at a distinguished pair $`i,j`$ the absolute opposite coefficient $`s`$ divides both the nonzero determinant of $`c_i,c_j`$ and the nonzero displacement $`u_i m_j-u_jm_i`$. The count of pairs with determinant divisible by $`s`$ is $`O((NK')^2 \tau(s)/s)`$ per product. For each pair satisfying (7) the displacement divisibility costs $`O(Q^{10}/(sN^2))`$ before applying the load. Thus $`s>Q^{20}`$ contributes $`o(1)`$ after summing, also with $`O(K_*)`$ loads at that pair. The determinant bound (7) gives (9).

Now **combine the products** on the original integer labels. At each triple normalize the integrated score by multiplying by a sufficiently small fixed constant times $`N^2`$. For $`h=\|a\|_\infty`$ these weights are bounded by $`1/h`$ by the [central section estimate](../dense-boxes/vector-recovery.md#4-section-estimate), scaling the common bounding interval if needed. All three constant pair bounds and normalized opposite divisor bounds follow as in [the planar score proof](../planar-moments/torus.md#4-using-the-upper-bound) from counting nonzero pair displacements. They are bounds for the combined scores.

For $`\log h\ge(\log N)^{1/2000}`$ use [exact vector recovery](../dense-boxes/vector-recovery.md#1-lemma). Its local hypothesis holds even with many planes. For an anchor in either of the first two roles, its plane is fixed and the required rational value at a neighbor is the determinant of the anchor and neighbor rows in this plane. For an anchor in the third role, a neighboring first or second label determines the plane. Use the determinant in that plane, with the anchor first. These values, assigned separately by neighbor role as permitted there, are consistent at each neighbor, nonzero by (7), and on every edge satisfy the required relation because both neighbors use the same plane. For smaller growing $`h`$ use [small relations](../rescaled-triples/README.md#1-statement) by (7). Both estimates give negligible score, splitting lists of size $`O(N)`$ into a bounded number of pieces where needed. For each bounded equation the number of solutions is $`o(N^2)`$ by Cauchy on the two scaled differences including a sparse list, then Cauchy against the third list. The individual weight bound suffices here. Diagonalizing the height cutoff proves the zero-level assertion and finishes (3).

## 4. Restoring hits

Use any sparse list $`W`$ of at most $`N`$ polynomially bounded labels as in §2 of the theorem. Let $`W_d`$ consist of labels winning at least a fixed fraction $`d>0`$ of their centers in $`W`$. Reelect in $`W_d`$. Write $`X_d,Y_d`$ for its counts of winners and discarded hits at radius $`1/N`$. We permit a restriction in which all three labels must be in the same member of a partition of a subset of $`W_d`$ among $`N^{o(1)}`$ planes as in (1), with shifted rows. Use the original scores of the enlarged election in $`W_d`$ throughout. For the deductions from the full counts below we require that $`W`$ itself be in a single such plane.

On ordered hits at three different centers with $`X_d\ge3`$, give three winners score $`\min(1,k/(X_d-2))`$ and one discarded hit and two winners score $`\min(1,2/(X_d-2))`$. Give all other triples score zero. For any of the allowed restrictions among products of parts the upper bound is the sum of $`8/N^3`$ over the ordered label products, plus $`o(1)`$. More precisely the product for a part of size $`a`$ costs $`8a^3/N^3`$, and one may also restrict to disjoint subproducts obtained by splitting each part into $`N^{o(1)}`$ classes before the regular cells.

Indeed use the [discarded numerator cut](../long-paths/reduction.md#1-a-score-with-small-pair-loads) at $`K_*`$. It costs $`o(1)`$ before any of the restrictions and leaves the pointwise pair loads $`O_k(K_*)`$. There are constant loads at a distinguished pair in each pattern. Thus §§1–2 apply unchanged and (9) holds. Recombine all products on the original labels for the zero levels. Apply the [vector recovery consequence for restoration scores](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores). Its retention hypothesis is true by definition of $`W_d`$, also after reelecting. Take a constant scaling of each score if needed for $`k>8`$, by $`8/k`$, for this vanishing step only. The local property holds by the determinants used in §3. Equation (7) supplies the required heights. Splitting or restricting the original scores preserves the hypotheses. A bounded equation on $`\gg N^2`$ triples is impossible by sparsity. This proves the upper bound.

With all labels in one plane we have therefore proved

```math
\mathbb E\left[(X_d)_2\min((X_d-2)_+,k)
  +3Y_d(X_d-1)\min((X_d-2)_+,2)\right]\le (2|W_d|/N)^3+o(1).
```

The mixed contribution is at least $`6Y_d(X_d-2)`$. The [restoration argument](../conditional-gap/README.md#2-winners-holes-and-a-cubic-upper-bound) gives (4). In detail put $`m_d=\lim\mathbb E X_d,\ w_d=\lim2|W_d|/N`$ on a subsequence. Then $`\mathbb E[Y_d(X_d-1)]\to m_d(w_d-m_d)`$ by the pair mean calculation using (7). Each discarded hit has precisely one winning hit at its own center. The pair calculation uses only different centers, with complementary masks allowed. For the exceptional pairs use the bound $`O(1/N^2)`$ and for the others the [residue estimate](../pair-sparse/residues.md#1-pair-means) with the subpower divisor loss. Hence the cubic with cap $`k`$ at $`X_d`$ has upper limit at most $`w_d^3-6(m_d-1)(w_d-m_d)`$. This increases as a function of $`w_d\ge m_d`$. Now $`X_d\le X`$ and $`\Pr(X_d\ne X)=O(d)`$ since only an original winner from the deleted labels can change the count. By [the uniform integrability of the squares](../cluster-pairs/README.md#1-the-theorems), $`m_d\to m`$ and the expected cost of returning to the capped expression at $`X`$ vanishes as $`d\downarrow0`$. This proves (4).
