# Triple bounds outside compatible planes

[Main results and proof index](README.md)

We give the changes to [Transfer](../centered-rank-two/transfer.md), whose notation and score hypotheses we retain. Thus labels are positive integers $`\le N^{4/3+o(1)}`$ with $`O(N)`$ distinct labels in each role, the first role is sparse (additive energy $`o(N^3)`$), and scores on ordered hits at three different centers have a fixed pointwise pair cap. Sublists retain their original winning masks when a role uses winners. Use the ordinary and smooth roles of that note with the following changes.

## 1. The exterior estimate

The first two roles are ordinary, with the **grid exclusion** of [geometry §1](geometry.md#1-boxes-grids-and-maps) with a common fixed exponent $`\kappa>0`$. Either the third is also ordinary, with this grid exclusion, or it is a raw observed role comprising all positive labels in any union of slices of a single fixed progression window as in [Windows](../centered-rank-two/windows.md). For the latter case the first two roles are sparse, the observed interval is common in that role, and all fixed window enlargements meet the speed bound. Slices fix the coordinates with subpower side length. There are only $`N^{o(1)}`$ such slices.

Use assigned centered rank-two boxes on pieces of the first two lists, with disjoint pieces within each list. The assignment to a box G may be by **rational representations** with a common bound $`D_N=N^{o(1)}`$ both for the individual denominator and the norm in G, as in geometry §1. The assignments need not apply to the third list. When the third role is ordinary one may permute the roles for the assignments independently of which role is sparse.

In the following cases, the sum of expected scores restricted to designated products is at most the sum of

```math
m_1 m_2 m_3+o(1) \tag{1}
```

with **one total** error $`o(1)`$, using the means of the respective parts of the roles as in Transfer §1. In the first case use just the full product. The restrictions designate whole Cartesian products of parts, with disjoint label products. For the observed role each slice may be used as a part.

1. In one ordinary role there is a fixed rank-two exclusion, with **any** exponent $`\epsilon>0`$. No assignments are needed.
2. The two assigned boxes on every designated product are incompatible at distortion $`N^\rho`$, for fixed $`\rho>0`$. If using an observed role, require the grid containment of case 3 on every slice being used. There is no failed-lift requirement in case 2.
3. In the observed case each designated slice lies in $`a_s[1,N^{1+\epsilon_*}]`$ for a positive integer $`a_s\le N^{1/3+o(1)}`$. Require this on one fixed enlarged box of indices containing the supports of the smooth cutoffs of Transfer §1. On each designated product the axis $`a_s[1,N]`$ fails the lift (6) of geometry §5 into at least one assigned box, with tolerance $`N^\rho`$ in place of subpowers.

For precision, in cases 2–3 prescribe an arbitrarily small fixed error $`\delta>0`$ and allow an additional $`\delta`$ in the total upper bound. For all sufficiently small fixed $`\epsilon_*>0`$ we may then use boxes of volume $`\le N^{1+\epsilon_*}`$ and at most $`N^{\epsilon_*}`$ assigned pieces per list. The case 1 conclusion has no such additional error. Its proof is used on at most a fixed number of whole products. Cases 2 and 3 may occur together, with the appropriate condition on each designated product.

The constants in cases 2–3 can be taken uniformly for sublists of given roles, including sublists preserving masks, and for a fixed presentation and layer of the observed role. One needs the estimate only along each sequence. In particular after a sequence of choices the small error tolerances in a final argument may be sent to zero by diagonal selection.

## 2. Score cuts and aggregate errors

As in Transfer §§1–2, take a finite mesh of outer intervals and split into sublists first. The resulting increase in the sum of products of means tends to zero with the mesh, by disjointness and uniform interval bounds. Split a list of size $`O(N)`$ when needed into a fixed number of parts. On observed roles use the smooth outer cutoff for the full slices and a smooth partition by bands as in Transfer. The costs of removing a shrinking band about zero and of the outer cutoff are bounded there using the whole enlarged window.

Use all pair omissions of Transfer §2, made on the full roles at once. They need only grid exclusion at ordinary positions. For an observed position require additionally that

```math
\mu_{3,s,g}=N^{-1}\#\{u\text{ in the enlarged slice }s:g\mid u\}\ge 1/Z
  \qquad(g=(v_1,v_2,v_3)).
\tag{2}
```

Here zero labels are omitted and one can count the entire fixed enlarged slice before sign restrictions. Take the subpower Z of Transfer large enough also to dominate the subpower number of slices times $`L^A`$ for every fixed A as there. To justify this cut, apply the same pair omission to the gcd e of the third and first label, imposing $`\mu_{3,s,e}\ge1/Z`$. The total number of excluded pairs, divided by $`N^2`$, is at most $`O(\#\{s\} L/Z)`$ by summing $`\mu_{1,e}\mu_{3,s,e}`$. The pair cap and distinct-center probability bound suffice, and $`g\mid e`$ implies (2). All these conditions on g and the bands are conditions on the original labels. Increasing Z does not affect any fixed power estimates or the property that the winner expansion uses subpower divisors.

Use the same cutoff $`\mathcal U`$ and prime weight $`\Omega`$ as in Transfer. The positive deficits on the original pair-capped scores can be made arbitrarily small in total, using the full lists to omit primes and taking the reciprocal masses sufficiently large. This needs only the first and second prime moment computations of Transfer §2. The ordinary prime upper exponents may be taken as small as required at fixed lower error tolerance, since the lower endpoints are then taken still smaller and $`P=N^{1/3+o(1)}`$.

The cost of $`\mathcal U=0`$ tends to zero as the fixed cutoff exponent $`\tau\downarrow0`$ after taking the large-N limit. This applies on the **full** roles, before using the assignments or restrictions. The proof is Transfer §5 with the following changes.

* With an observed progression use the slope theorem as there. It needs the high first pair, sparsity and the fixed bounded-rank progression of volume $`O(N)`$.
* Otherwise bounded equations have negligible score by the sparse list. For increasing heights use the same rescaling $`N_*`$, primitive congruences and small central estimate as there. Use [the growing theorem under grid exclusion](growing.md) for the remaining range. Grids at exponent $`\kappa/2`$ with reference $`N_*`$ are excluded since $`N_*\asymp N`$, and the heights have the needed pair lower bound. No partition by assigned boxes is used.

In detail, the reduction for this cost uses only the pair omissions and $`h\le 2K H_0^\tau`$ for the primitive relation from a hit with $`\mathcal U=0`$. Thus one can fix $`\tau`$ sufficiently small before choosing the ordinary prime exponents or $`\epsilon_*`$. There is no requirement of uniformity over a decomposition into many lists: the original scores of any designated products obey the same hypotheses on the full roles. If the stated choice failed, a diagonal sequence of such scores would contradict the same small-height argument. We may now take $`0<\tau<\kappa/10^4`$ fixed.

## 3. Tensor estimates after changing the labels

Use [Transfer §§3–4](../centered-rank-two/transfer.md#3-separating-the-third-weight) with the labels $`w_i=v_i/(a_i g')`$, the common multiplier scale $`H`$ and the changed filter $`B,C_i`$ there. The $`a_i`$ are subpower winner divisors, equal to one in raw positions. Split by the assigned pieces in the original roles for cases 2–3. Split each such piece further by the denominator $`d_i`$ of its assigned rational row, a subpower number of choices. All these are restrictions of the label weights. They have no effect on the bit identities, and every ordinary list on the modified labels has the grid exclusion by multiplication back.

The following terms of Filter (11) save a fixed power in the error of the tensor estimate Filter (9), uniformly when the volume exponents in cases 2 and 3 are small enough.

* For three ordinary roles and no center use [shorter §2](shorter.md#2-a-common-residual-argument) in the main range. For exactly one center use Filter §6, which requires only the grid exclusion.
* For an observed role, combine the all-residual term with the term having just the observed center. Their sum is $`\mathcal T(R_1,R_2,B_3)`$. Use [mixed-grid (2)](mixed-grid.md#1-the-mixed-assertion) after expansion of the two third-role divisor tests as in Transfer §3. For a single ordinary center use the earlier mixed estimate as specified in mixed-grid §1. Keep those divisor tests exact on terms with at least two centers.

We check the needed structural inputs. In case 1 the fixed rank-two exclusion passes to the divided role simply by multiplication back. For cases 2–3 suppose a saving failed for arbitrarily small volume exponents. Work on a diagonal sequence with $`\epsilon_*\to0`$ and relative contribution of exponent at least zero, at fixed ordinary parameters. A prescribed ordinary role with fewer than $`N^{1-c}`$ labels for some fixed $`c>0`$ on a subsequence already has a rank-two exclusion. Thus in using a no-saving alternative we may assume $`N^{1-o(1)}`$ labels in each prescribed role at the fixed data in question.

For the prescribed role the integer $`d_i v_i`$ lies in the assigned integral box with lengths multiplied by $`d_i D_N`$, which costs a subpower. These integers obey the same grid exclusion, since $`d_i v_i\in b[1,K]`$ implies $`v_i\in (b/(b,d_i))[1,K]`$. Apply [geometry §4](geometry.md#4-dividing-out-a-common-factor) to the occupied box with common divisor $`d_i a_i g'`$. This gives integral boxes for the modified labels $`w_i`$ of volume $`N^{1+o(1)}`$. On multiplying their steps by $`g'`$ they are compatible at subpower distortion with the originally assigned boxes: the length changes and complementary factors $`d_i,a_i`$ are all subpower. The dyadic band needed there is provided by the original band, and no dense dyadic band may have upper endpoint below N by grid exclusion.

Consequently compatibility of the divided boxes at distortion $`N^{\rho/2}`$ implies compatibility of the original ones at distortion $`N^\rho`$. In case 3 the divided third-role grid has step

```math
a=a_s/(a_s,g').
```

It has length at most $`N^{1+o(1)}`$ and the necessary upper bound on the step. The quotient $`g'a/a_s=g'/(g',a_s)`$ is subpower by (2), since $`g'\mid g`$ and every multiple of $`g'`$ in the original slice grid uses an index divisible by that quotient. Thus a lift of a into either divided box with tolerance $`N^{\rho/2}`$ gives a lift of $`a_s`$ into its original box with tolerance $`N^\rho`$. This verifies the hypotheses of mixed-grid in cases 2 and 3. Here its upper bound on prime exponents is taken for $`\rho/2`$ after $`\tau`$ is fixed. The use of a slice in (1) there is valid by the smooth weights with divisor restrictions of Transfer §§3–4. On any fixed enlarged slice box whose original grid involves signed labels use the absolute version of (2) and take the required positive sign on the support of the smooth weight.

## 4. Summing the tensor errors

The terms with at least two centers and the rest of the comparison apply exactly as in Transfer §4. In those arithmetic estimates each opposite pair contains an ordinary label and the exceptional pairs are counted using the grid exclusion on that label. All other requirements are the inherited prime omissions and exact primitivity before the expansion at (3) of Transfer. Thus for a fixed smooth tensor with the specified subpower allowances, each error in Filter (9) saves a fixed power. The same estimates apply to the absolute coefficient bound used to control the geometric tensor approximation. All constants in the power savings can be taken uniform at fixed ordinary parameters, using a fixed sufficiently small strip exponent for U once the estimates of §3 have been established. The tensor term with $`B_3`$ itself has no dependence on that exponent.

In cases 2–3 choose $`\epsilon_*`$ still smaller than one tenth of the resulting fixed exponent savings measured to base N. This absorbs the at most $`N^{2\epsilon_*}`$ products of assigned pieces as well as the subpower number of slices, denominators, dyadic data and tensors. In case 1 there are only subpower many pieces of fixed data and no assigned pieces. The approximation of the geometric kernel by smooth tensors has a separate uniform error of size $`O(L^{-1000})`$. As in Transfer §4 and Filter §8, bound it **after combining all products**. For the nonnegative majorant comparison the sum of the normalized absolute continuous masses is $`O(L^{12})`$ because the label products of the assigned pieces are disjoint, the denominator choices are fixed by the assignments, the band weights sum to one and the absolute divisor coefficients have the same bounds as there. The just-established power savings sum to $`o(1)`$ for this comparison too.

Finally average all bit choices and restore the signed winner expansions before dropping admissibility. All retained product restrictions were on original labels, as was (2). Thus the continuous term is bounded by the sum of products of the original hit means on the designated products, with the smooth majorants in use. The winner majorant error after the sum is still $`o(1)`$ by the same disjointness. Sending the fixed interval, geometric cutoff and score loss tolerances to zero in case 1, or sufficiently small given $`\delta`$ in cases 2–3, proves §1.
