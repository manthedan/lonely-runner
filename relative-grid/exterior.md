# Products outside common planes

[Main results and proof index](README.md)

Use the hypotheses of [Descent](descent.md#1-three-excesses) on a rational grid with parameter $`P=H\to\infty`$, $`P\le N^{1/3+o(1)}`$. Normalize G as in [Lifts §1](lifts.md#1-normalization), and write $`v=G a_v/d_v`$ in lowest terms relative to G. Every subpower bound here means $`P^{o(1)}`$. Use three lists of actual labels with at least two winner positions from W in the current containing election. Use the same intervals, masks and scores as in Lifts. The following comparisons bound the expected score by

```math
N^{-3}\sum_{(v_1,v_2,v_3)}
\prod_i |I_{i,v_i}|\alpha_{i,v_i}+o(1), \tag{1}
```

with $`\alpha`$ the original winning fraction or one at a raw position. The sum uses the designated disjoint Cartesian label products. Require all positive scores to have pair heights $`>NP^\lambda`$ at each pair for a fixed $`\lambda>0`$. These height restrictions are not imposed in (1).

## 1. The configurations

Use the box, norm and compatibility conventions of [the relative exterior estimates §1](../relative-exterior/README.md#1-allowed-configurations), applied to the integer **numerators** $`a_v`$. Count labels throughout, so repeated numerators in different denominator layers are counted separately. Grids and translates always have integer indices. Each position is either

* ordinary, with no grid $`a[1,NP^\kappa]`$ containing $`NP^{-\kappa}`$ labels for some fixed $`\kappa>0`$, or
* a grid position partitioned into subpower many pieces on $`a[1,NP^{o(1)}]`$ for individual steps a.

We use the following configurations with fixed positive gaps, allowing them to be decreased.

1. All roles ordinary, with a rank-two exclusion in one role. No centered box of rank at most two and volume $`\le NP^\epsilon`$ contains $`NP^{-\epsilon}`$ labels there for some fixed $`\epsilon>0`$. Use the full product.
2. All roles ordinary. Two roles have disjoint assigned pieces in the rational enlargements of centered rank-two boxes. The two assigned boxes are incompatible at distortion $`P^\rho`$ on every designated product, for fixed $`\rho>0`$. Use subpower many pieces per role, subpower denominators and norms in the assignments, and volume $`\le NP^{o(1)}`$. For any prescribed positive error in (1) one may take up to $`P^{\epsilon_*}`$ pieces per role and volumes $`\le NP^{\epsilon_*}`$ for sufficiently small fixed $`\epsilon_*>0`$.
3. Some role is a grid. Require reduced height at least $`P^\rho`$ between all grid steps on each designated product. For each tuple of assigned grid pieces take sublists of the ordinary positions, or omit the whole product. Require each ordinary position paired with each grid piece in any of the chosen products to have at most $`NP^{-\rho}`$ labels in any translate of $`a[-NP^\rho,NP^\rho]`$ for that piece's step a, including on the union of such sublists.
4. One grid position is a fixed class at step b as in [Classes (1)](classes.md). Thus its grid pieces can be taken at steps $`b/e`$ with $`e\mid b`$ subpower. An ordinary position is aligned at b, meaning partitioned into subpower many translates $`u+b[-NP^{o(1)},NP^{o(1)}]`$, u a numerator of that piece. The last position is one of the following.
   * An ordinary list with the translate exclusion of case 3 at b.
   * A grid position separated from the class pieces at height $`P^\rho`$, with translate exclusion on the paired ordinary sublists against its own steps as in case 3.
   * Another aligned ordinary list at b. On every designated product of translates require **no** equality

```math
r_1u_1+r_2u_2+r_3 b=0,\qquad
1\le |r_1|,|r_2|\le P^\rho,\qquad |r_3|\le NP^\rho \tag{2}
```

with integral coefficients.

We prove (1) in each case. A fixed class against an ordinary label with translate exclusion at b can always use the latter hypothesis at $`b/e`$ with a smaller fixed exponent, by splitting indices modulo e.

## 2. Changing coordinates

In the slow range $`\log P=o(\log N)`$ split every product by the three denominators $`d_i`$. After applying [Lifts §6](lifts.md#6-fixed-denominators-in-an-arithmetic-comparison), each position has integer labels $`c_i a_v`$ where the $`c_i=[d_1,d_2,d_3]/d_i`$ are subpower integers. This preserves pair heights, pair caps, the absence of short simultaneous equations on the speed and numerator vectors, and the single means. There is one total error $`o(1)`$ from the discarded event and a multiplicative $`1+o(1)`$ on the upper bound by the product of the new marks, which we divide out on all the scores. To check the equation condition, the hit numerators differ by an integral multiple of the divided speed vector on a common lift.

If instead $`P=N^{\omega+o(1)}`$ for some $`\omega>0`$, keep the actual labels, masks and scores. In a fixed denominator layer these labels have the same form $`c_i a_v`$ with $`c_i=G/d_i`$. In either case the changes to the geometric hypotheses are as follows.

* A grid exclusion passes at a smaller fixed exponent, since $`c_i a_v\in r[1,L]`$ implies $`a_v\in (r/(r,c_i))[1,L]`$. A grid piece has step $`c_i a`$ now, and relative heights of two steps change by at most a subpower since all $`c_i/c_j`$ have subpower reduced height. A translate at $`c_i a`$ pulls back in another layer to subpower many translates at a with subpower length increase, by clearing the ratio. These arguments allow all denominator layers together in an ordinary role when using the actual labels.
* The rank-two exclusion also passes at a fixed smaller exponent. If a box of volume $`\le NP^{\epsilon'}`$ with small $`\epsilon'>0`$ contained $`NP^{-\epsilon'}`$ transformed labels, fix one layer retaining $`NP^{-\epsilon'-o(1)}`$ of them. All are multiples of a common $`c_i`$. If their chosen indices do not span a plane, on division they lie on a grid of length $`O(NP^{\epsilon'})`$. Indeed they are multiples of a primitive direction and divisibility restricts its parameter to multiples of one integer. This contradicts the ordinary grid exclusion. Otherwise use the lattice of indices giving divisibility by $`c_i`$ as in [Records §4](records.md#4-applying-the-shorter-equation-estimates). Its basis in normalized coordinates has bounded lengths, giving an integral box after division of volume at most a constant times the original volume. This contradicts the rank-two exclusion for $`\epsilon'<\epsilon/2`$.
* Assigned rational boxes in case 2 can keep the original steps in the slow range, and multiply all steps by G in the other range. The powers in this common multiplication are immaterial for compatibility. Individual representations have only a subpower change of norms and denominators.
* In case 4 take a common reference step $`b_*=b`$ in the slow range and $`b_*=G b`$ at actual labels. The class lies on rational rows at $`b_*`$ of subpower denominator and relative length $`NP^{o(1)}`$. The aligned positions can be split into subpower many translates at $`b_*`$, or at any chosen class piece step, using the same ratio calculation. When (2) is required, an equality of that kind after changing steps and taking origins in the new translates would give one in the original data, with exponents increased by $`o(1)`$. Indeed substitute $`c_i(u_i+b j_i)`$ with $`|j_i|\le NP^{o(1)}`$ and clear the subpower ratios relative to $`b_*/b`$.

In the positive-power range use [the ordinary exterior estimate](../near-linear-grid/exterior.md#1-the-exterior-estimate) in cases 1–2, [the separate-grid estimate](../near-linear-pairs/exterior.md#1-exterior-estimate) in case 3, and [the shared-step estimate](../single-grid/exterior.md#1-arrangements-involving-a-fixed-grid-class) in case 4. In this application choose the ordinary gap, translate, separation and incompatibility parameters to base N below the corresponding gaps just verified. The original labels are $`\le N^{4/3+o(1)}`$. Sparsity is used on the original lists, including when the assigned roles are permuted. These estimates apply in aggregate on the original labels without summing a separate limiting error over the denominator layers. This proves (1) in this range.

## 3. The slow range

For any given tolerance, we first remove all scores on triples for which a primitive equation of height at most $`P^\delta`$ holds on both the labels and hit numerators, for some sufficiently small fixed $`\delta>0`$. This costs at most that tolerance for large N. Indeed failure supplies a subsequence with such heights $`P^{o(1)}`$ and positive expected score. The relation has all entries nonzero by pair heights, and is unique up to sign, since two independent relations would give a primitive speed vector of height $`P^{o(1)}`$ by the cross product.

In cases 1–3 apply [Growing §2](growing.md#2-application-to-central-scores) on the original labels with the ordinary and grid hypothesis. The translate exclusion in case 3 holds on unions as required, and all three ordinary roles need only the ordinary grid exclusion. This step is independent of the assignments and volume exponent in case 2.

In case 4 use the [direct short-coefficient argument](../single-grid/exterior.md#2-the-short-coefficients). For the first two alternatives, after fixing the denominator data, coefficients, class piece and aligned translate, every possible numerator in the last role belongs to subpower many translates at b of length $`NP^{o(1)}`$. Indeed differences are rational multiples of b with subpower common denominator and ratio of magnitude at most $`NP^{o(1)}`$. There are only subpower many sets of the fixed data. In the first alternative this costs $`o(N)`$ labels by the translate exclusion. In the second the intersection with a grid piece of separated step has $`O(1+NP^{-\rho+o(1)})`$ distinct values by lcm spacing, so this also costs $`o(N)`$ labels including their subpower multiplicities. Either removal costs $`o(1)`$ by the pair cap. The last alternative would give (2) after clearing denominators and substituting the two origins.

Now apply §2 and [the relative exterior theorem](../relative-exterior/README.md#2-exterior-score-estimate) with this fixed $`\delta`$. The first two configurations there apply to cases 1 and 2. In cases 3 and 4 with ordinary roles, the required one translate gap in configuration 3 is available except for the last alternative of case 4. There use configuration 4 after splitting translates at the class piece step as above. Every product has size in labels preserved by the division, so the sum of their sizes is $`O(N^3)`$. Thus the theorem gives (1) on sending the tolerance to zero. In case 2, choose $`\delta`$ first and then the allowed exponent $`\epsilon_*`$ small enough for the prescribed total additional error, as in that theorem. The fixed rank-two gap in case 1 may be chosen after this, since case 1 uses the full product independently. This proves the exterior assertions.
