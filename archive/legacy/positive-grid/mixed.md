# Two sparse winners and a structural hit

[Main results and proof index](README.md)

We need the first mixed cubic of [return pairs](../return-pairs/barrier.md#1-variables) with the weaker hypotheses used here. The issue is that a typical pair of sparse labels need only have height large compared with $`N`$. The structural layer supplies a power gap at the later steps of the proof.

## 1. Statement

Let $`W`$ be the sparse list of at most $`N`$ polynomially bounded positive integer speeds, with $`E_+(W)=o(N^3)`$ and

```math
|\{(x,y)\in W^2:H(x,y)\le LN\}|=o_L(N^2)
  \quad\text{for each fixed }L.
\tag{1}
```

Use the [sparse pair uniform integrability](sparse.md) and the [conditional pair identity](inputs.md) of §2 of each chapter, including restrictions to arbitrary sublists with the same winner masks. Let $`S`$ be a finite structural selection in the [setting of level pairs](../level-pairs/README.md#1-statements), allowing a fixed common denominator. Assume the grid condition

```math
\sup_g |(W\cup S)\cap g[1,N^B]|=o(N)
\tag{2}
```

for the exponent $`B`$ of the [main proof](README.md), so $`B>3.1`$. The proof only uses the hypotheses explicitly given here and those of the two sparse inputs. In particular the structural selections may be arbitrary.

In all three positions test the scaled error $`N(vt-n)`$ in a label-dependent interval in $`[-K,K]`$, for fixed $`K`$, using uniform time. Keep the sparse elections fixed. Let $`Y_{I,J}`$ be the number of ordered pairs of **distinct** sparse winners in the two tests $`I,J`$. Let $`T`$ count structural hits in the third test, either raw or with the least-speed election in a structural class. A sublist may keep that same election. With converging single means $`m_I,m_J,t_0`$, every joint weak limit satisfies

```math
\mathbb E[Y_{I,J}T]=m_I m_J t_0. \tag{3}
```

We use addition over finitely many active layers or separate classes. The proof concerns products in the limiting law, with no assertion that uncapped finite cubic moments converge.

We prove (3) by giving the changes in [the one-selection proof](../level-pairs/application.md). First we extend the upper bound for its early classes. Then we check the remaining hypotheses of that proof, including the partition by short relations.

## 2. The early upper bound with weaker pair heights

Take the setting of [the fast and unequal-gcd cuts](../level-pairs/cuts.md), with three lists of $`O(N)`$ polynomially bounded speeds and the fixed raw-count cap. Replace its power height requirement by (1) on the union of the lists. The upper bound (1) of that chapter remains valid with the same nominal product and $`o(1)`$ aggregate error. There is no pair-height requirement on individual contributing triples. As there, only hits at three **different rational centers** may score.

Here are the pair estimates needed for this change. In the notation of the cited cuts let $`f_v`$ be a winner mask or the constant one, $`F_v`$ the nonnegative sieve square, $`\omega_v,\Omega_v`$ their respective means, and $`P_v`$ the raw hit indicator in its assigned interval times $`F_v`$. Write $`\ell_v`$ for the scaled interval length. In integrals below a star restricts to distinct rational centers. For each two of the lists,

```math
\sum_{x,y}\left|
\int^{*} P_xP_y
  -\frac{\ell_x\ell_y}{N^2}\Omega_x\Omega_y
\right|=o(1),\qquad
\int^{*}P_xP_y=O_K(N^{-2})\quad\text{uniformly}. \tag{4}
```

First use the exact masks $`f_v`$ and the means $`\omega_v`$. Apply [marked pair correlation, formula (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) separately on the two sides of displacement zero. The overlap of the real time intervals as a function of signed center difference has sup norm at most the shorter length and total variation at most twice that length. It is supported on differences of size $`O_K(\max(1/(Nx),1/(Ny)))`$. Thus the normalized functions of that formula have bounded sup norm, variation and support. Adding the two integrals gives the independent contribution, since the integral of overlap on the real line is the product of interval lengths. The theorem allows the two different gcd masks and a separate sign on each ordered pair, so take the signs of the errors to get the absolute sum in (4). An $`O(N)`$ union size is harmless by changing the size parameter by a fixed integer factor and scaling the intervals accordingly. The pointwise bound follows by enlarging both intervals to the centered ones at radius $`K/N`$.

To restore the squares put $`T_*=\exp((\log\log N)^3)`$. By [the sieve estimate](../level-pairs/cuts.md#1-setup-and-a-nonnegative-sieve),

```math
0\le F_v(n)-f_v(n)
  \le\sum_{\substack{d\mid v\\d>T_*}}\tau(d)^4 1_{d\mid n},
  \qquad \sup_{v\le N^C}
\sum_{\substack{d\mid v\\d>T_*}}\tau(d)^4/d=o(1)
```

for each fixed $`C`$, with $`\tau`$ the divisor function. For $`d\mid x,e\mid y`$, requiring $`d,e`$ to divide the respective numerators gives the subgrids at speeds $`x/d,y/e`$ and bounding radii $`K/(dN),K/(eN)`$ in phase. The [distinct-center bound](../progressions/coincidence.md) gives $`4K^2/(deN^2)`$ for the pair. Thus each single error and the product of the errors cost $`o(N^{-2})`$ uniformly. Also $`\Omega_v-\omega_v=o(1)`$ uniformly. This proves (4).

Use the following changes in the two upper estimates.

* In [the one-fast estimate](../level-pairs/cuts.md#2-one-fast-label), require the two slower hits in the cell majorant to have distinct centers in place of the height cutoff. This is fixed for the cell since the containing intervals have fixed numerators. The endpoint loss, the cap on containing hits and the estimate for the fast sum are unchanged. Bound the remaining core integral by the starred integral in (4).
* In [the unequal-gcd estimate](../level-pairs/cuts.md#3-different-pair-gcds), require the two core hits in $`Q_{xy}(gt)`$ to have distinct projected centers, for $`g=\gcd(x,y)`$. This equals distinctness of the original centers whenever they hit. Their difference modulo one has a representative of absolute value at most $`2K/(Ng)<1/g`$, so multiplication by $`g`$ cannot identify different such centers. This decision is still visible in $`gt`$, hence in $`g't`$ for the divisor $`g'`$ used there. The same expansion, projection and recombination therefore apply. After recombination the coefficients are nonnegative. Bound the core integral by the starred integral, using the pointwise estimate in (4) for the triples with an infrequent pair gcd. There are only $`N^{3-\rho+o(1)}`$ such triples with the fixed $`\rho>0`$ of that proof, and their coefficients are at most $`N^{o(1)}`$.

For the other triples the pair error in (4) is summed **after** recombination. For any given core positions and pair $`x,y`$ it is multiplied by at most the full remaining sum $`\sum_z\ell_z\Omega_z/N=O_K(1)`$, since the charged triples are disjoint and the recombined split is exact on frequent gcds. The same observation applies to the one-fast products. No growing number of dyadic classes multiplies the $`o(1)`$ in (4). Repeated labels can be omitted from the main term at cost $`O_K(1/N)`$. All other errors are the fixed-exponent ones of the cited estimates. This proves the early upper bound, also when the exponent tends to zero sufficiently slowly.

## 3. The active-layer calculation

First use a raw structural count $`T`$ on one active layer with integral indices. We may clear a fixed common denominator as in [crossing §2](crossing.md#2-use-in-lattice-presentations). Sparse energy, (1), (2), the masks after the common multiplication, and the single and joint laws are preserved in the required sense. Take all positive labels $`U`$ in a fixed bounded window of the same layer containing the selection, with a boundary of measure zero. Work with arbitrary third-label bits and initially with fixed error intervals on each list.

By [crossing §1](crossing.md#1-active-layers), the union of $`W`$ and the whole $`U`$ satisfies (1). Moreover outside $`o(N^2)`$ pairs in $`W\times U`$ we have

```math
H(w,u)\ge N^{3.05}. \tag{5}
```

This uses $`B>3.1`$ and applies even to indices of $`U`$ with the third bit zero.

We can now follow [the compact calculation](../level-pairs/application.md#1-the-compact-calculation-before-marking). The sparse pair count in any fixed error box is uniformly integrable by [the sparse bound](sparse.md#2-applications-to-sparse-lists). The full third count is bounded on compact lattice cutoffs. Without the third bits, exhaustion gives precisely the product of the means by [the conditional sparse pair identity](inputs.md), including arbitrary restrictions to sublists in the sparse roles. Thresholds on the structural speed and divisibility by a varying modulus are still observable in the sense of that compact calculation. Indeed a normalized affine threshold has a limiting null boundary, and a positive-density divisibility constraint must have bounded period in each index by the growing box lengths. The cutoff tails of all the restricted counts are dominated by the same full unmarked calculation.

At fixed compact cutoff, bounding all raw counts by a sufficiently large fixed cap costs arbitrarily little by their first moments and uniform integrability of the sparse pair. Coincidences of a sparse winner with a structural return disappear by [the progression coincidence estimate](../progressions/coincidence.md). The sparse winners are already distinct. The truncated triple masses thus have pair projections $`O(N^{-2})`$ per pair from distinct-center counting and the cap. We can remove the exceptions in (5) with arbitrarily small limiting loss, first on those truncations and then by exhaustion. The same removal is negligible in the nominal product. There is **no** deletion by the heights of the sparse pairs at this step.

Apply [the approximation by speed and gcd tests](../level-pairs/application.md#2-the-early-cuts-preserve-the-unmarked-identity). It uses the preceding pair projection bounds for the actual truncated law and the nominal product, treating the prime powers dividing few labels as an error, then sampling boundedly many of the remaining powers. Thus the product identity on unmarked error boxes holds separately on the two early classes together and on their complement for a sequence of continuity thresholds tending to zero. The upper bound of §2 applies to any third marking on the early classes, also to its complement in the same box. By the unmarked identity both upper bounds give equality in the limit. As in the cited approximation, the thresholds can go to zero sufficiently slowly, including all required fixed error boxes. Uniformity over the two sparse sublists follows by extraction of any offending choices at a fixed threshold, then diagonalization. All uses of the compact and raw-count tails are uniform by the full unmarked bounds.

## 4. Short relations and marks on the remaining triples

For the remaining triples write $`G=\gcd(x,y,u)`$ and $`D=\max(x,y,u)/G`$, where $`x,y`$ are sparse. By (5), $`D\ge N^{3.05}`$. The two early cuts have removed unique fast speeds and pairs whose gcd differs from $`G`$ by a fixed positive power. Consequently

```math
\frac{D}{H(v,w)}=N^{o(1)}
  \quad\text{for each pair in the triple},\qquad
H(x,y)\ge N^{3.05-o(1)}. \tag{6}
```

For the first assertion multiply $`\gcd(v,w)/G`$ by the ratio of the largest speed to the larger of $`v,w`$. We verify where the previous hypothesis on all sparse pairs was used.

1. **Zero levels.** Use [the zero-level deletion](../level-pairs/application.md#3-removing-the-zero-levels). At bounded relative shortest relation height its central estimate needs only high pairs on the scored triples, which have (6). The raw third position can be thinned to elect its designated hit with probability bounded below at any fixed raw cap. The cap also bounds the number of active centers at the full radius. Thus [the central argument](widths.md#3-the-other-triples) applies with a sparse first role. For larger relative heights the zero-level cost in the cited deletion tends to zero as the lower cutoff grows, by $`N^2/D=o(1)`$ uniformly. This leaves the same convention for omitting zero levels used by [the level transfer](../level-pairs/transfer.md#1-a-measure-for-one-triple).
2. **Rank-two representation.** Order $`x\ge y`$ for this argument. We have $`u\le xN^{o(1)}`$, $`x/G\ge N^{3.05-o(1)}`$ and $`\gcd(x,y),\gcd(x,u)\le G N^{o(1)}`$. The affine progression is integral on a full index box of volume comparable to $`N`$ with all lengths tending to infinity, by [crossing §2](crossing.md#2-use-in-lattice-presentations). Thus condition (2) of [the rank-two representation](../level-pairs/collapse.md#1-statement) holds, for instance with $`\mu=3`$, on every remaining family with shortest relations of height $`N^{1+o(1)}`$ or smaller. All coefficients are nonzero by (6). That result applies to an arbitrary **edge family**, with no height test outside it. In particular its deletion of $`o(N^3)`$ triples and its representation of the entire presentation box at surviving edges apply here.
3. **Separating the pairs.** In [the separation proof](../level-pairs/separation.md) form the graph using only these surviving edges. The case where the full presentation spans one dimension in a representing lattice is impossible. As shown in [§3 there](../level-pairs/separation.md#3-when-the-presentation-spans-one-dimension), the rows in that case are multiples of one generator of norm $`N^{-1+o(1)}`$, so all the presentation speeds in the box are multiples of a common integer with quotients of size at most $`N^{1+o(1)}`$. Activity contradicts (2). This rules out precisely the branch that deletes sparse vertices by comparing their heights with each other outside the edge family. If there is an edge, [the two-dimensional case](../level-pairs/separation.md#2-when-the-presentation-spans-two-dimensions) uses the height test only on edges, lifting small relations to row identities there. It gives one block of all vertices of positive degree, with the other vertices singletons. With no edge all blocks are singletons. Reapply the representation to the remaining within-block triples using (6), with the enlarged subpower loss in relation height, exactly as there. No lower bound on heights of unused pairs of vertices is needed.
4. **Compact exhaustion.** [Passing to masses](../level-pairs/separation.md#4-passing-to-masses) uses the unmarked identity on all sparse sublists from §3 and the negligible cost of exceptional noncentral triples from (6) and the level bounds. It gives the marked product outside the blocks and the unmarked identity inside. For every represented within-block triple, $`H(x,y)\ge N^{2.70}`$ as required in [the two cutoffs](../level-pairs/cutoff.md#2-two-cutoffs). The lattice supplied at the edge represents the entire structural layer. For the source loss in [the prime comparison](../level-pairs/cutoff.md#5-the-prime-comparison-on-compact-exhaustion), compact tails are controlled by the full unmarked calculation of §3. On a compact set the third count is bounded, and the enlarged sparse winner pairs are uniformly integrable. These are exactly the truncations needed for the numerator marginal. The proof acts on the specified family, without testing heights of other pairs of sparse labels.

Thus [the rigidity argument](../level-pairs/application.md#4-rigidity-on-the-remaining-triples) applies. For any marking of the structural labels and any two sparse sublists the full limiting measure has constant density in the three scaled errors. To identify the density, [broaden the third interval](../level-pairs/application.md#5-broadening-the-third-interval). The selected structural count divided by the interval length tends in $`L^1`$ to the selected label density. Its unmarked upper bound is observable, so the conditional sparse pair identity controls the tail of its product with $`Y_{I,J}`$. This gives (3) on constant error intervals. The finite mesh argument at the end of that proof gives arbitrary bounded label-dependent intervals by positivity.

## 5. Elections and displacements

For a finite merger first discard zero-density structural layers, which affect a bounded-window hit with probability $`o(1)`$. The effect on the weak limit of the elected count also vanishes. A smaller label blocking a structural hit at the same center is itself a raw hit in the centered bounding window. The same argument applies to sublists retaining the election.

For the remaining layers use [the election expansion](../level-pairs/two.md#7-structural-elections). On compact sets only finitely many chart columns occur. Independent columns with common center have zero limiting probability, by [the unmarked structural pair calculation](../level-pairs/two.md#3-independent-structural-pairs). Thus it suffices to check membership of smaller positive rational multiples on the same ray, first with bounded denominators. The error of truncating these checks tends to zero also in the product with $`Y_{I,J}`$, by domination in the limit by the unmarked full count times $`Y_{I,J}`$. This has finite expectation by the conditional sparse pair identity.

For each fixed denominator cutoff, inclusion-exclusion gives finitely many tests of a deterministic sublist of a structural layer and $`Q\mid n_v`$ at a structural label $`v`$ with $`Q\mid v`$. Each is a raw test at $`v/Q`$ with its error interval divided by $`Q`$. Clear the fixed denominator as in §3. A positive-density sublist gives an active transformed layer by [crossing §2](crossing.md#2-use-in-lattice-presentations), and sublists of size $`o(N)`$ can again be omitted in the weak law. Therefore the raw result applies to each term. This proves (3) for the stated elections.

For the [two-time application](basic.md#1-displacements-and-widths), use uniform time at the midpoint. A common hit is the single centered test with scaled radius $`(1-Nv\tau/2)_+`$, for displacement $`\tau`$. This lies in $`[0,1]`$ without any velocity truncation. Formula (3) gives

```math
\mathbb E[(H)_2D]=(\mathbb E H)^2\mathbb E D
```

for the common sparse and structural counts $`H,D`$ at every finite stage. We apply it before passing to the countable union.
