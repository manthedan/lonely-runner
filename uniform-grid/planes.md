# Internal estimates within the two limits

[Main results and proof index](README.md)

We use [Planes](../rational-planes/README.md) with the two successive limits of [Exterior §1](exterior.md#1-the-rows-of-a-possible-failure). Write I and $`J_2`$ for the side lengths of a plane, reserving J for the row parameter. All the plane data below are available after taking subsequences in each row.

## 1. Assumptions and conclusions

Within each row assume (1)–(2) of Planes with fixed polynomial bound, $`H\ge N^{\kappa_J/2}`$, and subpower bounds $`N^{o_N(1)}`$ there. Write A for a sublist of W with shifted rows in this plane. For each fixed J the energy of A divided by $`N^3`$ is bounded by $`1/J`$. We will use the estimates of Planes on a diagonal choice, taking N sufficiently large within each row. This means that one can take subsequences in the rows, and then require finitely many numerical lower bounds on N in each such row, increasing as necessary with J. The claims below hold along all diagonals subject to the resulting lower bounds.

1. The centered estimate [Planes (3)](../rational-planes/README.md#2-centered-estimate) holds on A for three equal centered intervals of radius $`1/q`$ in scaled error, with the fixed bound on pair caps. Use arbitrary restrictions, in particular on the winning labels inherited from W. An allowed sequence of q's in $`[1/C,C]`$ is handled by taking a convergent subsequence and slight fixed enlargement.
2. For $`|A|\le N`$, $`k\ge8`$ and its internal election, write $`m_A`$ for the winner mean at radius $`1/N`$, $`w_A=2|A|/N`$, and $`X_A`$ for the count. We have

```math
\mathbb E F_k(X_A)\le U(m_A,w_A)+o(1)
```

with [the notation of the proposition](README.md#2-a-finite-version-of-the-triple-estimates).
3. Suppose further the enlarged window $`|j_i|\le3L_i`$ of [the proposition](README.md#2-a-finite-version-of-the-triple-estimates) has at least $`\alpha N`$ distinct nonzero labels, for fixed $`\alpha>0`$, with rational rows in the plane, using subpower norm and individual denominator in each row. We may ignore signs here. Then [Planes (5)](../rational-planes/README.md#3-mixed-estimate) holds in the mixed estimate with both winning roles from A using the original masks, and any selection of positive labels from the window. We need only the upper bound.

The notation $`o(1)`$ in these conclusions is for the diagonal. A finite number of parts A can be treated at once. We first describe choices made **within each fixed row**. In these choices we do not appeal to sparsity.

## 2. The lift and the arithmetic cuts

For assertion 3 we can make the lift of [Planes, transfer §1](../rational-planes/transfer.md#1-lifting-a-presentation) within the row, for all J sufficiently large in terms of $`\alpha,C`$. Indeed normalize the horizontal basis by

```math
B_0=\operatorname{diag}(s/L_i),\qquad
s=(\prod L_i/N)^{1/d},
```

so its determinant is $`1/N`$, the horizontal cells have diameter $`O_C(1/J)`$, and the enlarged window is bounded in physical coordinates. Use a single offset layer one if $`v_0\ne0`$, or the linear presentation otherwise. The absolute label hypothesis gives, by suitable signs, signed rows on at least $`\alpha N`$ indices. Enlarge I and $`J_2`$ by a common subpower factor first, absorbing the prescribed norm bounds.

In [the bounded-sums argument](../planar-moments/embedding.md#2-bounded-sums-of-dense-differences) the thin slab estimate only needs this mesh to be sufficiently small in terms of $`\alpha,C`$. Take the fixed thickness needed there and J large compared with its reciprocal. The d differences of selected indices then have physical images forming a basis of uniformly bounded norm and inverse norm. Their integer span has index comparable to N and every coset contains $`O_{\alpha,C}(1)`$ selected indices. Thus for one fixed positive integer m each $`mj`$ in any bounded physical window is a sum of boundedly many differences, with bounds depending only on $`\alpha,C`$ and the window. As in the cited proof, this follows first modulo the span by the diameter bound, and then exactly by the inverse norm bound.

Consequently the horizontal values have rational rows of uniformly bounded norm and subpower denominator within the row, using the same m. Relations of addition are exact on these representations by the kernel length lower bound $`N^{\kappa_J/2-o_N(1)}`$. Adding basis vectors gives a linear lift, and subtracting the horizontal row at one selected index gives an offset row if needed. The finitely many matrix entries have a common denominator $`N^{o_N(1)}`$ and the resulting rows in every fixed window have bounds of the required form. In particular the norm bounds in any such window can be taken uniform over J after the enlargement above. No unbounded-window nonrelation is needed in this step.

For all three assertions perform [the cuts of Planes](../rational-planes/centered.md#1-splitting-by-denominators). For assertion 2 use the retained sublist and its restoration scores from [Planes, centered §4](../rational-planes/centered.md#4-restoring-hits), at a fixed retention parameter $`d_*>0`$. Use the discarded numerator gcd cut there, which requires neither sparsity nor a uniform positive height exponent. These scores have the needed pointwise pair load bounds, including one absolute bound in each retention pattern. Every score in assertion 1 or 3 already has fixed pair caps.

Within a row the costs are $`o_N(1)`$ through the geometric cuts (7) of Planes. On zero numerator levels also impose (9) there, using only the indicated pair load and determinant divisibility. These preliminary estimates need no energy assumption. Thus the remaining zero levels are on central equations with

```math
h\le N^{o_N(1)},\qquad H(v_i,v_j)\ge N^{1+\kappa_J/4}
  \quad(i\ne j). \tag{1}
```

Keep their original restricted scores for later use.

## 3. Nonzero levels at fixed grid exponent

For assertion 1 and the restoration scores of assertion 2 use [Planes, centered §2](../rational-planes/centered.md#2-nonzero-levels) on the nonzero levels within each row. This yields the raw product upper bound up to $`o_N(1)`$. The constants in the arithmetic power saving may depend freely on the row as $`H\ge N^{\kappa_J/2}`$. The score restrictions are dropped after the cuts. The product masses are summed on disjoint label products without a multiplicity factor.

For assertion 3 take first fixed intervals per role, with sublists in all positions. Fix a positive compact cutoff $`r`$ small. Restrict the score to the event $`\lambda\ge r`$ on the ordinary linear observation lattice determined by $`B_0,b`$, postponing the cost of the complement. Apply [the comparison with masks](../rational-planes/transfer.md#2-transfer-with-the-winner-masks) on the nonzero levels. Here and below the comparison in that proof from $`V_r`$ on the torus to $`V_r`$ on the starred model is included. The output upper bound, apart from an error tending to zero within the row, is the integral in the common starred model with the following tests.

* Use the same sublists, original numerator masks and intervals enlarged by any fixed positive amount.
* Retain a subpower lower bound on the normalized determinant of the sparse pair, and the nonzero level of the primitive relation of the three rational rows.
* Require $`\lambda_C>r/2`$ at the starred sparse pair, in the notation of that proof. This is the upper majorant of the transferred weight.

For clarity on the finite-window conditions, the comparison uses [the arithmetic estimate](../planar-moments/residues.md#1-claim-and-notation) and the admissible test expansion of [the compact weight](../planar-moments/compact.md#2-a-weight-on-bases). In the former the only window information is in the row bounds and separated tests. In the latter we can use the finite hypotheses here for every sufficiently large J, as follows.

1. The index estimate (1) in the compact calculation uses $`\gg_C N`$ distinct rows on a fixed bounded box. Take the original index box. Its horizontal images are distinct since a zero difference of rows would give a forbidden relation among the $`b_i`$ through that box. Multiplication of the matrix by the subpower common denominator in the comparison does not affect this.
2. At [the basis test](../planar-moments/compact.md#3-testing-a-basis) every fixed scaled coordinate in the test has the required uniform bounds on the lifted rows, by §2. In more detail, testing the linear lift at $`\lfloor L_i\rfloor e_i`$ bounds the i-th column in the normalized box by $`O_C(1/L_i)`$ up to the fixed lift constants. Thus linearity gives the required subpower norm bounds even throughout the subpower basis region $`\|B_0j\|\le 2A_0`$ of that test. The number of local solutions for one prescribed value of the matrix is bounded by packing, since a relation of physical length at most one is forbidden. The Fourier first norm there uses the absence of a horizontal relation in $`|j_i|\le O_C(L_i)`$ for the support of its Fejér kernels. Both follow from the J-window condition. The reduced lengths used in the test are comparable to $`L_i`$ directly for our diagonal basis.
3. The number of cells and cost in the admissible approximation can therefore again have arbitrarily small fixed exponent at fixed J. The remaining errors in the sieve and level comparison of Planes involve only the label counts, subpower row parameters and the fixed positive power bound for H within this row. The common high model comparison uses its much larger reduced pair heights.

We use no limiting Haar or sparse identity at this stage. The joint stellar model can be chosen without reference to r: use $`\Omega`$ as in [Planes, high §1](../rational-planes/high.md#1-the-model), also divisible by all denominator multipliers of the splitting. All cuts on characters have the invariance properties stated in the comparison. In particular $`\lambda_C`$ for a given sparse pair is unaffected by the common rescalings in different products. Thus the upper bound just obtained can be used with one common model for every product in this assertion and every fixed r.

## 4. The diagonal and the zero levels

Take N sufficiently large in each row so the errors of §§2–3 tend to zero, all the indicated subpower bounds are subpower along the diagonal as well, and

```math
N^{\kappa_J/8}\ge \exp(\sqrt{\log N}),\qquad N\to\infty.
```

This includes the growth and reciprocal growth bounds on $`I J_2/N`$, the uniform row denominators in use, the maximal relation heights in (1), and the cutoffs on normalized determinants. A countable sequence of fixed test parameters can always be used by enforcing the estimates for a slowly growing finite prefix. We use this for fixed positive $`d_*,r`$, interval meshes and enlargements tending to zero. For example one may take each value to be the reciprocal of a positive integer. The row choices can be made for all these tests independently of any sparse limiting laws.

On this diagonal $`E_+(A)=o(N^3)`$. The remaining central score of (1) is negligible. Indeed the local rational property of [exact vector recovery](../dense-boxes/vector-recovery.md#1-lemma) holds by taking the determinant of the anchor row and each neighboring rational row. It is nonzero by the geometric cuts and is consistent since one plane and one choice of row at each label are used. The normalized opposite divisor bounds follow on the original labels exactly as in [Planes, centered §3](../rational-planes/centered.md#3-zero-levels).

For assertions 1 and 3 use the exact vector lemma for $`\log h\ge(\sqrt{\log N})^{1/2000}`$, with fixed exponent $`1/4000`$. For smaller growing h use the three-retained argument with the scale adjustment of [§3 there](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores). As in [the short central argument](exterior.md#1-the-rows-of-a-possible-failure), a fixed change of the size parameter and a bounded partition are harmless. One may use a slightly smaller adjusted threshold for this changed size, applying the vector lemma starting at $`(\log N)^{1/5000}`$ to have overlap. For assertion 2 use directly the consequence for the restoration scores of §3 there, at each fixed retention parameter. Its hypothesis on pair heights follows from (1) and our choice of N. The retained fraction of each participating label is at least $`d_*`$ after reelecting. In every case bounded equations contribute negligibly by the sparsity of A and the individual weight bound. This proves the required central assertion.

Combining with §3 gives assertion 1. To obtain assertion 2 apply [the restoration calculation](../rational-planes/centered.md#4-restoring-hits). The only additional estimates needed on the diagonal are the pair mean for the restoration term and uniform integrability. For the former we can enforce the estimate already within each row for every fixed $`d_*`$. It uses the geometric pair cuts, the polynomial label bound and the power gap in (1), all available without sparsity. For the latter use [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems). Thus along any convergent subsequence of means the corrected bound there holds, first truncating retention at $`d_*`$ then sending $`d_*`$ to zero. Taking the minimum with the raw estimate of assertion 1 at $`q=1`$ gives exactly U. This proves assertion 2.

## 5. Completing the mixed calculation

All limiting steps postponed for assertion 3 are now available along the diagonal.

* The original observation has shrinking columns and eventually no nonzero relation in each fixed window by $`J\to\infty`$. The [ordinary Haar law](../progressions/bases.md) and the uniform square theorem imply that the cost of the original cutoff $`\lambda<r`$ tends to zero as $`r\downarrow0`$ after taking the large-N limit. Indeed the count of sparse pairs is uniformly integrable and the scores have a fixed pair cap.
* The starred presentation has the same property. A bounded-row relation with the starred form, after clearing a bounded number of subpower denominators, is a zero row by the choice of the starred generators. It would give a relation with the original presentation. The starred masks, additive energy and independent pair bounds of [Planes, high §1](../rational-planes/high.md#1-the-model) hold with the same proofs. The only use there of the pair cuts for the original box is to show that dependent sparse pairs number $`o(N^2)`$, included in our diagonal cuts. For arbitrary bounded windows the required bounds on row sizes and denominators hold by §2. Thus [the high model calculation](../rational-planes/high.md) gives identity (10). It depends on no further lower height bound for the original form.
* The [return to the ordinary compact set](../rational-planes/transfer.md#3-removing-the-square-and-comparing-with-the-high-model) uses the subpower determinant cutoff for the first pair, shrinking horizontal mesh, the starred pair heights and ordinary lattice packing. Its cost tends to zero in the same order of limits. We may therefore majorize by the full mixed integral on the compact set in that model. As in the cited proof, on the remaining triples the sparse pair is independent so imposing the additional internal election costs $`o(1)`$, and the full bound follows by uniform integrability of the sparse pairs on ordinary compact sets and (10) of Planes.

Take joint subsequences with the required mean limits at all fixed meshes. Send r and the interval enlargements to zero, then use outer meshes for arbitrary label intervals, increasing the single means by a vanishing amount. If the mixed bound were violated along a subsequence of the diagonals, this argument on a further subsequence would contradict that violation. This proves assertion 3.
