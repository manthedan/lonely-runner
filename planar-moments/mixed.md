# Mixed moments from the two planar laws

[Main results and proof index](README.md)

## 1. Hypotheses

Take a primitive integral form $`n=(A,B)`$ in the plane, a centered coefficient box of half-lengths $`1\le I\le J`$ and

```math
IJ=NK,\qquad K=N^{o(1)},\qquad
H=\max(|A|I,|B|J)/N\ge N^\epsilon
```

for a fixed $`\epsilon>0`$. Both $`K`$ and its reciprocal are subpower. A row is bounded if it lies in a fixed multiple of the box. A row with nonzero first coordinate is called shifted. We use bounded rows for all lists. They are unique in any fixed enlargement for large $`N`$ since the minimum scaled kernel length is $`H/K`$. Both generators are nonzero by primitivity and $`H>K`$, so reflect axes if necessary to make them positive.

In each list take $`O(N)`$ distinct positive integers represented by such rows. Require every row of the sparse list $`W`$ to be shifted and

```math
E_+(W)=o(N^3).
```

Consider lattice observations as in [conditional second moments](../joint-moments/README.md#1-statement) with all the same hypotheses except those on heights. We require the presentations to be lifted to the coefficient box. That is, on every fixed finite system after multiplication of the presentations by a common fixed positive integer, all values are given by $`n`$ on integral rows linear in the indices and bounded in every fixed bounded window. The [window lifting argument](embedding.md) provides this under the positive-density condition, including for arbitrary selections from progressions. We may assume integral rows throughout by simultaneously scaling the lists and observations.

Write $`X_I`$ for the winning count in $`W`$ with error intervals $`I_v`$ as in [mixed third moments](../level-pairs/README.md#1-statements), and $`Y_{I,J}`$ for ordered pairs of distinct winners with intervals $`I_v,J_v`$. Here subscripts on counts denote interval families, separate from the box half-lengths. The intervals have uniformly bounded scaled errors and may vary arbitrarily. Write $`m_I,m_J`$ for their limiting means along a subsequence. Use time modulo $`N!`$ to keep all fixed principal levels. Our statements concern arbitrary joint limits along which the single means converge.

1. The [conditional second moment theorem](../joint-moments/README.md#1-statement) holds under our assumptions. In particular $`Y_{I,J}`$ is uniformly integrable and for the ordinary joint observations $`Z`$,

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J.
```

Here the winner election may be in $`W`$ or in any prescribed containing list.
2. For elections in $`W`$ or in a containing list of $`O(N)`$ labels with bounded rows, both [mixed third moment identities](../level-pairs/README.md#1-statements) hold. For the first, take a raw count $`T`$ on any fixed selected layer with limiting mean $`\tau`$. For the second, take raw counts $`C,D`$ on sublists of a set $`S`$ selected on finitely many fixed layers of finitely many presentations with the stated hypotheses, assuming all labels of $`S`$ are shifted. Then

```math
\mathbb E[Y_{I,J}T]=m_I m_J\tau,\qquad
\mathbb E[X_I C D]=m_I\mathbb E[C D]. \tag{1}
```

The first identity needs no shift requirement on the selected third list. In the setting of the second identity a structural election in $`S`$ is also allowed in either or both structural positions of both identities.

These are assertions in the limiting probability law. We prove no convergence of untruncated third moments in general. The lists, masks and interval choices can be fixed separately along any subsequence before taking further limits.

## 2. Large generators

The [cubic upper bound](torus.md#4-using-the-upper-bound) with two shifted lists, a third arbitrary list and at least one sparse input holds without any upper height assumption. To see this, use that result for $`H\le N^{10}`$. For $`H>N^{10}`$ couple times for $`n`$ and [the starred form](torus.md#5-a-high-polynomial-model) via the two-dimensional torus. For either primitive form $`l`$ the point

```math
s=t l+w\,\frac{(l_2,-l_1)}{|l|^2}\pmod{\mathbb Z^2},
  \qquad t\text{ uniform mod }1,\quad
w\text{ uniform on }[-1/2,1/2]
```

is Haar if the parameters are independent. This follows by averaging over the one-dimensional subtorus and using the uniform quotient coordinate $`w`$. Couple the two laws through the same $`s`$. Then for all bounded rows the phases at the two times differ modulo one by $`o(1/N)`$ uniformly, since each generator norm is at least $`N^{10-o(1)}`$ and the sides are at most $`N^{1+o(1)}`$.

Use the absolute values of the starred labels and reflect the affected intervals. The labels remain distinct, and a sparse list remains sparse. In fact an additive equality in the absolute images gives one of sixteen signed vector equalities, hence a signed equality on the original labels. Each such count is bounded by their energy by Cauchy on the representation functions of sums or differences.

Parallel pairs between any two of these roles number $`o(N^2)`$, since one member is shifted and a line then contains at most $`O(I)=o(N)`$ rows in a fixed box. Drop them at negligible cost by the bound at distinct centers. For independent pairs, coincidences of starred centers at bounded windows have summed probability $`o(1)`$ by $`H(v_i^*,v_j^*)\ge N^{9-o(1)}`$ and the bound $`O(1/(NH(v_i^*,v_j^*)))`$ per pair. Thus their score is negligible by the completion cap. Transfer the remaining scores to the starred time by conditional expectation. They retain all pair caps and are supported in arbitrarily small fixed enlargements of the original centered windows. The cubic upper bound for this polynomial model, then shrinking the enlargement, gives the claim.

Still assuming $`H>N^{10}`$, a further consequence concerns the **joint count law** without lattice data. For elections in bounded-row containing lists of size $`O(N)`$ one may ignore competitors not on the same ray of the planar box, at cost $`o(1)`$ in probability. Indeed at independent pairs the expected number of coincident returns in a bounded window is negligible by the same calculation for either model, with the original height bound following from the kernel minimum $`H/K`$ and linear independence. A competing slower speed is necessarily in the same centered bounding window when tested at the winning label's center. Proportional positive labels in the original list are positive multiples on one ray. Ratios on each ray and their order persist under the starred map with absolute values. For a row $`b=t_b b^{\mathrm{prim}}`$ with positive content $`t_b`$, all its winner exclusions on the ray are divisibility tests on the numerator by divisors of $`t_b`$. They are unchanged in the coupling, since the two nearby lifted phases differ by the evaluation of an integral vector on $`b`$, up to the stated small error. Sign reversal does not affect divisibility. The probability of any label meeting the endpoint uncertainty tends to zero by the uniform error and summation. Thus the limiting joint laws of the indicated counts in the two models agree, for any finite collection of choices. Single means agree as well by the same deletion estimates.

## 3. Unmarked conditional second moments

We detail the substitution in the [proof by prime dilations](../joint-moments/prime.md). First, for shifted labels the number of pairs with $`H(v,w)<N^{1+\epsilon/2}`$ is $`o(N^2)`$. This follows by the determinant, velocity and gcd cuts [(4) of transfer](torus.md#4-using-the-upper-bound), whose strip and lattice counts do not use the polynomial upper bound. In particular the marked pair estimate on distinct centers applies, with arbitrary intervals and sublists keeping the elected masks, exactly as in [the final step of prime dilations](../joint-moments/prime.md#6-arbitrary-intervals-and-sublists). It needs only the vanishing proportion of heights below every fixed multiple of $`N`$.

For any fixed $`q>0`$ let $`A_q`$ count sparse winners at radius $`1/(qN)`$. Taking $`|W|\le N`$ for now, use the cubic upper bound at reference size $`qN`$ (or its integer part) for $`W,W,W`$. At $`A_q\ge3`$ give every ordered triple of distinct winners weight $`\min(1,k/(A_q-2))`$. It has pointwise completion bound $`k`$. The result is

```math
\limsup_N\mathbb E[(A_q)_2\,\mathbf1_{A_q>k+1}]
  \le 8/(k q^3).
```

In particular all required pair counts are uniformly integrable.

In a fixed presentation take a radius-$`R`$ window of horizontal positions and layers, $`R\ge1`$. The set $`\mathcal P_R`$ of absolute nonzero labels in that window has $`O_R(N)`$ elements and bounded rows after simultaneous scaling. In [the additional-window estimate](../joint-moments/triples.md#3-an-additional-lattice-window) use the cubic upper bound for $`W,W,\mathcal P_R`$ at reference size $`qN/R`$, $`q\ge R`$, with the same fixed truncation on active centers. The argument of that section gives

```math
\limsup_N\mathbb E\left[(A_q)_2
  \mathbf1_{\{\exists v\in\mathcal P_R:\|vt\|\le R/(qN)\}}\right]
  \ll_R q^{-3}.
```

Indeed coincidences with the chosen lattice witness have negligible probability by [the shared-center estimate](../progressions/coincidence.md), and the preceding uniform integrability permits sending the truncation to infinity. The cubic bound has no dependence on that fixed cutoff in its main term. The raw first moments, coincidence estimate and the presentation conditions on enlarged windows used here impose no upper bound on speeds.

These are all required inputs in [prime dilations](../joint-moments/prime.md). In particular its displacement averaging only needs $`H(v,w)/N\to\infty`$ apart from $`o(N^2)`$ pairs. The common-prime shifts allow arbitrarily large valuations, because after the division by the relevant common power only residues modulo the fixed prime squared enter. The other inputs are [the affine first moment](../polynomial-marks/plane.md), joint Haar convergence and the [prime-mean estimate](../joint-moments/escape.md), all at the stated presentation hypotheses with no speed bound. Each fixed offset replacement there still has bounded rows on fixed enlarged windows. This proves the unmarked identity and the first assertion of §1. For a fixed multiple of $`N`$ labels, partition into pieces of size at most $`N/2`$ and apply the identities to the pieces and their pairwise unions with the same containing masks. Cross terms in specified order follow by restricting the two interval families to the desired pieces.

## 4. A marked triple comparison

We prove (1). For $`H>N^{10}`$ this already follows by §2 and the [high-pair results](../level-pairs/README.md#1-statements) at the starred labels. To check their application, every pair with a shifted member is either independent, giving height at least $`N^{9-o(1)}`$, or belongs to the negligible parallel family. The first result requires the pair hypothesis on $`W`$ only, and the second on $`W\cup S`$. The [lifted presentations](embedding.md#3-merging-and-transformations) persist with their noncomparability.

For signs, a fixed original layer can be split into two sublists according to the sign of the new value, using the reflected layer for negative values and reversing the corresponding error tests. All selected positive speeds remain distinct. If a fixed starred label were repeated across nominal lists one simply uses the same label there, as allowed for the mixed identities. Any fixed multiplicative size constants on $`W`$ are dealt with as above by splitting. The corresponding winner elections are in lists of polynomial size at polynomial heights.

Suppose now $`H\le N^{10}`$. Consider either of the raw triple calculations

```math
Y_{I,J}T,\qquad X_I C D.
```

In the second case first restrict $`C,D`$ to one fixed layer each and keep only the independent-column part of this product. Independence means linear independence of the extended lattice columns in a factor, with points in different factors always counted as independent. We seek an upper bound by the product of the three individual limiting means. The same calculation handles selections, sublists and complements in fixed layers, subject to the shift restriction on the first two lists.

Here are the cutoffs used to compute these expectations in the limiting law.

* At the third factor impose the ordinary compact cutoff $`\lambda\ge\delta`$ on the linear lattice of the presentation. This bounds its third count by a fixed constant by packing at a fixed layer. The first two hits at distinct centers have uniformly integrable count. For two sparse winners this is §3. For a winner and a selected hit this follows from [the mixed first moment](../sparse-pairs/mixed.md#domination-by-the-unmarked-count) including [the translated-layer extension](../level-pairs/two.md#2-the-mixed-input-in-a-translated-layer). A horizontal dimension one zero layer of selected shifted labels has size $`o(N)`$ by the pair heights, since its labels have height $`O(N)`$ at every pair. Such a layer can simply be omitted for identities in the limiting law.

* In the second case independence is read on compact charts of the structural presentations. A coincidence between independent structural hits vanishes in probability by [the independent-column argument](../level-pairs/two.md#3-independent-structural-pairs), using the ordinary unmarked point intensities and normalized speed forms. Proportional columns give identical centers. A sparse-structural coincidence vanishes in probability by [shared centers](../progressions/coincidence.md). Thus all desired hits are computed using three distinct centers in the finite calculations, exactly as in [the unmarked calculation](../level-pairs/two.md#4-unmarked-third-list-and-the-cutoffs). In particular we can impose a fixed large cutoff on total raw active counts at a centered bounding radius, at arbitrarily small cost after taking limits, by the bounded first moments and the uniform integrability just noted. We can take limits of all compact cutoffs through continuity thresholds and then exhaust.
* At this fixed raw cutoff the scores have bounded completion loads at all pairs. Discard $`o(1)`$ integrated score using [the preliminary cuts](torus.md#4-using-the-upper-bound), in particular deleting shifted labels with content $`>Q^3`$ for $`Q=\max(K,\log N)`$. The same conclusion there removes the zero levels because $`W`$ is sparse. We keep only nonzero levels, on cells as specified there. To bound these scores we will subsequently drop the raw cutoff.

We now obtain an upper bound on the resulting sum. Start with fixed interval choices, one per position, allowing arbitrary sublists. Use smooth nonnegative majorants supported in slightly enlarged intervals, bounded by one, equal to one on the prescribed intervals. Scale the reference size to leave a fixed margin inside the unit cube for these tests. Everywhere a presentation cutoff is used, its own $`B_0`$ still has covolume $`1/N`$ at the original $`N`$, and its vertical errors are scaled accordingly. This changes the real formulas of [the compact calculation](compact.md) by the corresponding fixed factor in the error arguments only.

In each sparse position we may impose only the winner exclusions from the same ray, since this enlarges the sum. As in §2, these masks depend only on the numerator modulo the content. At content at most $`Q^3`$ they have a separated expansion of subpower cost by splitting on the content and the residue. Now replace the ordinary compact cutoff by its upper bound $`V_\delta`$ of [the basis argument (3)](compact.md#2-a-weight-on-bases), since $`\lambda_C\ge\lambda\ge\delta`$ on the desired events. Multiply this weight by the smooth error majorants and the indicated masks. Drop the raw score cutoff. This is a nonnegative test with the admissible expansion up to negligible error by [the basis argument §3](compact.md#3-testing-a-basis). It is invariant under adding evaluations of any integral two-vector to the numerators, both because the masks divide the contents and because this does not change $`\chi`$. Thus taking common enlarged time periods makes no change.

Apply [transfer](torus.md#2-admissible-tests-and-cuts) to go to the torus and drop all cell restrictions except a subpower lower bound on the normalized minors. On the torus omit pairs with starred gcd above $`Q^{10}`$ at negligible cost by [the high model comparison](torus.md#5-a-high-polynomial-model). Now use that comparison to go to the starred scalar labels, retaining $`V_\delta`$ and still only nonzero levels. The tests in both steps are the **same functions of rows, numerators and errors**, including the central character and its basis cutoff. The functions can be evaluated with signed speeds in the high model before switching to positive labels and reflecting the required columns and errors.

By [return to an ordinary compact set](compact.md#4-returning-to-an-ordinary-compact-set), on the starred side we may replace $`V_\delta`$ by the ordinary upper bound $`\mathbf1_{\lambda\ge\delta/2}`$ at cost tending to zero as $`\delta\downarrow0`$ after $`N\to\infty`$. Here the starred presentation uses the same $`C`$ and $`B_0`$ in the basis calculation and the same linear lattice when a layer is reflected. All starred hits in use have distinct rational centers by [the starred gcd cut](torus.md#5-a-high-polynomial-model). The full winner restrictions can be restored. Indeed a failure entails two independent labels with coincident centers at bounded radius, whose total probability is $`O(N^{-8+o(1)})`$ in this model. Even the trivial bound of $`O(N^3)`$ on triple counts suffices.

The single winner means agree in the two models up to $`o(1)`$ for the original intervals. To check this in the original model, omit $`o(N)`$ shifted labels of small velocity by the strip bound in (4) of the transfer calculation. Each independent pair involving such a remaining label and any bounded-row competitor has coincidence probability

```math
O\left(\frac{Q^8\gcd(v,w)}{N^2 H}\right).
```

The speed gcd divides the nonzero determinant and is $`O(NK)`$. Summing by the [plane gcd bound](../no-kernel/geometry.md#2-common-factors-after-restriction-to-a-plane) gives total loss $`O(Q^8 K^2\log N/H)=o(1)`$. This leaves precisely the same-ray masks in both laws. A fixed small enlargement of the intervals in either law changes single means by at most a constant times the enlargement.

At fixed ordinary compact cutoff the third count is bounded, and the starred first pair is uniformly integrable by the same inputs used on the original side. Therefore the remaining upper bound, after taking the limit and then exhausting, is at most the starred limiting expectation with full enlarged error intervals and the indicated sublists. In the second calculation it suffices to take only independent structural columns since proportional ones have identical centers. The [high-pair identities](../level-pairs/README.md#1-statements), including [the independent-column statement](../level-pairs/two.md#1-statement), give exactly the product of single means for this part. These applications were verified at the start of §4. This gives the desired upper bound in the original law, on shrinking the interval enlargement.

For the second calculation the upper bound applies also to any sublist in a fixed full window of the third layer, provided this layer contributes some shifted labels. In fact its unshifted part has $`o(N)`$ labels. In a reduced horizontal basis one of the integral index coefficients of the first row coordinate is nonzero, or that coordinate is constant on the layer. In the former case one index is fixed by the others on the unshifted part, giving $`o(N)`$ indices since all horizontal side lengths tend to infinity. In the latter case the constant is nonzero. Thus we may drop this negligible part in the limiting law. Layers containing no selected labels require no proof.

## 5. Identifying the limit

In both cases choose a full bounded third-layer window containing the selected labels, with a fixed common error interval. The full positive-speed count is measurable in the unmarked data in the limit. For the sign cut, normalize the affine speed form on that layer by its maximum coefficient size in physical coordinates and pass to a convergent subsequence. Its zero set is null for the limiting position intensity. Ordinary chart exhaustion therefore suffices.

For $`Y_{I,J}`$ the product answer on this unmarked window follows from §3 by monotone convergence. For $`X_I C`$ and the third count independent of the prescribed $`C`$ column, use [the one-point mixed identity](../level-pairs/two.md#2-the-mixed-input-in-a-translated-layer). It retains the marked position and old residue of that column, so the third count independent of it is an allowed observable on compact sets. Exhaustion gives the product of means on the independent part. To check the last assertion without any high-pair input, [the independent structural pair calculation](../level-pairs/two.md#3-independent-structural-pairs) gives uniform integrability of raw pairs at different centers from the full windows, hence also their selected sublists. In the zero-layer calculation both horizontal dimensions are at least two, because the zero layer in dimension one was dropped. For the individual product calculation all but $`o(N^2)`$ pairs have height $`\ge N^{1+\epsilon/2}`$ by the shifted first member and (4) of transfer. Thus the raw interval product estimate has summable error by the elementary mesh bound $`O(1/(NH(v,w)))`$ there, also paying this amount for identical centers. The exceptions at different centers cost $`o(1)`$.

Apply §4 to the selection and to its complement in that full window. Their upper bounds sum to the unmarked answer, proving equality. This proves the independent part of (1) for fixed intervals. Approximate varying endpoints from either side by a fixed mesh of endpoints, partitioning the labels by these choices. The errors after taking limits tend to zero by the product formula and positivity. For proportional structural columns use the same mixed identity retaining arbitrary tests on any finite pattern on one ray, then exhaust as in [the high-pair proof](../level-pairs/two.md#6-broadening-the-last-interval). Its proportional calculation needs only the mixed first identity and integrability of the full unmarked structural product in the limiting law. This proves (1).

Structural elections follow by [the same finite-ratio expansion](../level-pairs/two.md#7-structural-elections). On compact frame sets their decisions, up to events vanishing in probability, use only bounded rational multiples on the same ray. The remaining compact exhaustion error is controlled by domination by full unmarked counts times $`Y_{I,J}`$ or $`X_I`$, respectively, integrable by §3 and the conditional first moment. A finite denominator test amounts to taking a scaled sublist and scaled interval. Clearing common denominators in each finite expansion preserves the bounded-row and shift conditions. This proves all finite assertions of §1.

For the centered counts with separate internal elections in $`W`$ and $`S`$, [the growing-union identities](../level-pairs/README.md#2-the-centered-counts-and-growing-unions) now follow without change if $`S`$ is approximable by bounded progressions as there and all its rows are shifted. The finite presentations are available by [window lifting](embedding.md). The second factorial calculation for structural winners uses the marked pair estimate at heights above each fixed multiple of $`N`$, supplied by (4), with uniform integrability by the preceding independent structural pair calculation. The approximation step uses only positivity and the ordinary winning-count second moment bound.
