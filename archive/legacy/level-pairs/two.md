# Two arbitrary structural selections beside one sparse hit

[Main results and proof index](README.md)

This chapter uses [one arbitrary selection](application.md), [the conditional mixed identity](../sparse-pairs/mixed.md#the-mixed-identity) and [the plane extension](../polynomial-marks/plane.md). We work with limiting laws throughout.

## 1. Statement

Take a sparse set $`W`$ and a structural set $`S`$, with $`|W|\le N`$, $`|S|=O(N)`$ and polynomially bounded positive speeds. Assume

```math
\begin{aligned}
  E_+(W)&=o(N^3),\\
  \#\{(v,w)\in(W\cup S)^2:H(v,w)<N^{\mu-\eta_N}\}&=o(N^2)
\end{aligned} \tag{1}
```

for a fixed $`\mu>b_*`$ and $`\eta_N\to0`$. Use the [fourth-stage exponent](../fourth-stage/README.md#1-weighted-triples) $`b_*=2.709974204\ldots`$. Use the presentations of [Conditional second moments](../joint-moments/README.md#1-statement) with pairwise noncomparable bases. All speeds in each fixed enlarged window are polynomially bounded in absolute value and all nonzero indices there have nonzero speed, eventually.

Take $`S`$ selected arbitrarily in fixed bounded windows of finitely many fixed layers, allowing a fixed common denominator in the horizontal and layer indices. A label used twice is treated as one label of $`S`$ and may be assigned a single representation in advance. By (1) we may omit any layer zero over horizontal dimension one. Indeed after clearing denominators any two labels there have height $`O(N)`$. Write $`A`$ for one sparse winning count, with its masks and intervals as in the one-selection statement, and put $`m=\lim\mathbb E A`$. Let $`C,D`$ count raw structural hits in any two sublists of $`S`$. All the individual intervals of scaled errors are bounded by a fixed constant in absolute value. The sublists and intervals may vary arbitrarily with $`N`$. Pass to joint limits with convergent single means.

**Theorem.** In every such joint limiting law,

```math
\mathbb E[A C D]=m\mathbb E[C D]. \tag{2}
```

The identity separates into a part on proportional extended lattice columns and a part on all other pairs. The latter has $`\mathbb E[C D]`$ on that part equal to $`\lim\mathbb E C\lim\mathbb E D`$. Columns belonging to different factors are always included in the latter part. In §7 we allow winner elections in $`S`$ as well.

It suffices to treat a single layer in each position. Clear any fixed common denominator $`b`$ by multiplying **all** speeds by $`b`$, including $`W`$ and its election list. A structural speed with indices $`(j,k)`$ now has integral indices $`(bj,bk)`$ in the same presentation. The expanded layers of the presentation are used with arbitrary selections. Errors and masks have the same joint law by multiplication of time by $`b`$, and heights are unchanged. We therefore treat integral layers. Use time modulo an integer divisible by every fixed positive integer eventually for all auxiliary observations.

## 2. The mixed input in a translated layer

The conditional mixed identity for $`A C`$ from [Sparse pairs, Mixed](../sparse-pairs/mixed.md) applies also with translated observations at horizontal dimension one, including as the primary layer if that layer is nonzero. We specify the extension since the cited statement uses a narrower dimension range. Write $`Z`$ for all the ordinary observations with full levels. The result identifies the mixed incidence measure, retaining the position and old residue of the selected point. It gives

```math
\mathbb E[A C\mid Z]=m\mathbb E[C\mid Z]. \tag{3}
```

As there, it includes a fixed finite pattern of mark tests on rational multiples of one designated primitive point.

Here are the details of the dimension check, with section numbers referring to Mixed.

* In §1 use [the plane extension](../polynomial-marks/plane.md) for the first moment with affine observations. The argument there for arbitrary fixed intervals in Mixed §1 still works. The narrow prime tests are dominated by the enlarged centered tests, and for each numerator their membership cuts out an interval of primes. The first moment and distinct-center arithmetic replacement therefore give exactly the same uniform integrability and unmarked domination (2) of Mixed.

* The homogeneous primary incidence in §§2–5 is used only in horizontal dimension at least two. For a nonzero layer $`l e_1`$, the primary incidence and its mixing statement are [Incidence §§2–3](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit) for every linear dimension $`D_0=d+1\ge2`$. Indeed fixing the incidence forces the first offset and leaves the ordinary special linear group and free offsets, also when $`D_0=2`$. The ordinary correspondence on any additional active factors works in the same dimensions by [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step).
* The exceptional rows with $`j\equiv0\bmod p`$ in §2 cost only $`O(1/p)`$ in horizontal dimension one, still sufficient since the determinant test in §4 contributes another factor $`1/p`$. The primary higher-order shifts in §3 preserve its constrained data. A free phase uses a nonzero linear form on a uniform nonzero vector of dimension $`D_0`$, with atom at most $`2/p`$ also at $`D_0=2`$. A changing linear lattice necessarily occurs on another active factor, with the same two index-$`p`$ intersections for unequal shifts and the same $`O(1/p)`$ dual-frequency coincidence estimate. Neither the inverse maps nor the mask comparison in §4 uses a stronger dimension bound. In §5 the conditional variance of the centered terms still gives a summable bound $`O(Q^{-1/2})`$ per dyadic block, since the incidence intensity of the narrow window has the same $`O(1/Q)`$ bound.
* In §6 nonzero layers have only finitely many possible prime divisors of the column content. The ordinary marked marginal is provided by [Incidence §1](../progressions/incidence.md#1-conditional-counts), including these layers when $`d=1`$. The argument for multiples on one ray therefore applies unchanged.

Here progression sparsity follows from $`E_+(W)=o(N^3)`$ by Cauchy–Schwarz on the difference set of each bounded progression. Arbitrary intervals in the two positions of (3) follow from fixed intervals by the same mesh and sublist argument as in the one-selection chapter.

## 3. Independent structural pairs

At two prescribed layers take **all** integral points in bounded windows with zero-volume boundaries. On the zero layer omit the origin. Consider only independent pairs of extended columns, with the convention for different factors in §1. In the ordinary Haar model the position intensity of the pairs is the product of the two Lebesgue intensities. The coordinates for position are horizontal position and scaled error, without the fixed layer index.

For different factors this follows from the product Haar law. For two linearly independent layer indices, the two translations on the same torus are independent uniform given the linear lattice $`L`$, by surjectivity of the torus map. For one zero layer and one nonzero layer use uniform translation and Siegel's formula. For two nonzero dependent indices write them as $`a k_0,b k_0`$ with $`a,b`$ coprime signed integers. Write the two positions as $`u\in L+aY`$ and $`v\in L+bY`$ with $`Y`$ uniform modulo $`L`$. If $`\alpha a+\beta b=1`$, then

```math
(u,v)\longmapsto(bu-av,\alpha u+\beta v)
```

is a volume-preserving bijection from all independent pairs to $`(L\setminus\{0\})\times(L+Y)`$. Integrate first over $`Y`$, then apply Siegel's formula to the first coordinate.

When both layers are zero we have linear dimension $`D_0\ge3`$. Here is a proof using the primitive incidence law in [Incidence §2](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit). Fix the primitive column $`u`$ underlying the first vector, with the first vector a positive integral multiple of $`u`$. In its invariant fiber the projection of $`L`$ onto $`u^\perp`$ is Haar of covolume $`1/\|u\|`$, and the lifts of a projected basis are uniform independently modulo $`\mathbb Z u`$. This follows directly from the stabilizer, the special linear group on the quotient with the full shear group in the $`u`$ direction. For each nonzero projected vector, integrating its lifts gives line integration divided by $`\|u\|`$. Siegel's formula in dimension $`D_0-1\ge2`$ supplies the compensating intensity $`\|u\|`$.
 Thus the independent second vector has Lebesgue intensity at each primitive incidence. Summing over the first vectors recovers their ordinary Lebesgue intensity.

The corresponding finite raw pair counts at **different rational centers** are uniformly integrable. To see this, first use both full horizontal boxes and the common centered error window $`[-K,K]`$, including both signs of the speeds. Distinct rational centers in the same factor imply independent extended columns. Conversely on any compact frame set, two independent columns at the same center would have

```math
f_1(x_1) z_2=f_2(x_2) z_1,
```

where $`x_i,z_i`$ denote horizontal positions and errors, and $`f_i`$ are the affine speed forms on the two layers. For sufficiently large $`N`$ the two centers coincide also in the real lift because their distances from the same time are small. Divide both forms by a common maximum of their coefficient norms and take limits. At least one form is nonzero. The displayed equation is null by the product position intensity. The same proof excludes common centers between different factors. Thus the finite counts converge in law to the indicated independent-pair count by compact exhaustion. In each compact chart only boundedly many columns in the windows occur. The limiting mean equals the product of the volumes. The upper bound $`4K^2/N^2`$ per ordered label pair at distinct centers gives the same upper limit by the shrinking horizontal mesh. Convergence of means proves uniform integrability.

In particular the independent part of $`C D`$ has limiting expectation equal to the product of the single means. For integral labels with $`H\ge N^{1.2}`$ this follows from the raw shifted pair estimate [in the early cuts](cuts.md#1-setup-and-a-nonnegative-sieve) with constant masks. Omitting coincidences changes that estimate by $`O_K(1/(NH))`$ per pair. Exceptional pairs cost $`o(1)`$ in total by the distinct-center bound. In fact this conclusion holds even with the second list replaced by any sublist of a full enlarged layer. Each possible second label has $`o(N)`$ neighbors of height below $`N^{1.2}`$ in the first sublist, by (1) and the bound $`N^{2.4}`$ on every mutual pair height among these neighbors. This is uniform in the second label.

## 4. Unmarked third list and the cutoffs

Use the three roles $`W,C,U`$, where $`U`$ is the full positive third layer in a bounded horizontal box containing the labels of $`D`$. The letter $`C`$ also denotes its selected label list. Initially take constant error intervals and any sublists in the first two positions. Consider triples at three different centers. At a fixed ordinary compact cutoff in the third factor their integrals, followed by exhaustion, compute the limiting mixed expectation on the independent part of the two structural columns. We verify the necessary restrictions in turn.

* The product of the first two counts restricted to distinct centers is uniformly integrable by [Mixed §1](../sparse-pairs/mixed.md#domination-by-the-unmarked-count). The full third count is bounded on its compact cutoff. Thus we may impose other compact cutoffs and a fixed large cap on all raw active counts in the three lists with arbitrarily small cost. For the raw cap use their bounded first moments. Coincidences between a sparse and a structural hit disappear in probability by [the coincidence bound](../progressions/coincidence.md). Coincidences between independent structural hits disappear by §3. Proportional structural hits at bounded errors have the same center and are omitted.
* Testing (3) at the designated second point against the number of third columns independent of it computes this compact calculation with unmarked third list. The third count can also use a fixed Boolean combination of the tests $`u\le A_N`$ and $`q_N\mid u`$, by [the observability argument](application.md#1-the-compact-calculation-before-marking). With compact cutoffs the test is bounded, and the limit of the independent pair has the product mean from §3. Exhaustion thus gives exactly the product of the three single means. This also proves that the compact tails in the iterated sense (5) of [the cutoff chapter](cutoff.md#3-a-decision-on-each-level) vanish. Any further label restrictions are dominated by that full unmarked calculation.
* On the families used in the level argument all pair heights are at least $`N^{1.2}`$. When applying the arithmetic formulas on a **third-factor** compact cutoff, one may drop the distinct-center restrictions again. Indeed the integral of a coincident first and second pair among the allowed pairs is $`O_K(N^2/N^{2.2})`$, times a bounded third count.
 Any coincidence of another allowed pair has probability $`o(1)`$ by the same calculation, so its cost off first-pair coincidences tends to zero by uniform integrability. This argument needs no uniform integrability of the third count times the first pair outside compact sets.

The previous bullets remain valid for any further sublists in the first and second positions. At fixed compact and raw truncation each pair has label mass $`O(1/N^2)`$ since it hits at distinct centers with boundedly many completions. Thus the requirements that the first two labels have height at least $`N^{\mu-\eta_N}`$ and both third pairs have height at least $`N^{1.2}`$ cost $`o(1)`$ by (1) and the low-neighbor argument. We use the same deletions in the nominal product.

## 5. Applying the numerator levels

We now obtain the conclusion of [the rigidity step](application.md#4-rigidity-on-the-remaining-triples) for these three roles. We give the exact substitutions.

1. The preceding unmarked calculation, including both individual sublist choices and the threshold and divisibility tests on the third list, is the input to [the logarithmic approximation of gcds](application.md#2-the-early-cuts-preserve-the-unmarked-identity). It has the required pair mass bounds on fixed truncations and uniform tails. Thus the early fast and unequal-gcd classes have the product answer separately. Their [nonnegative upper bound](cuts.md) uses the sparse mask and two constant-one masks and applies to the third marking and its complement.
2. At bounded relative height the [central-score deletion](application.md#3-removing-the-zero-levels) uses only the sparsity of the first list, with all three pair heights at least $`N^{\mu-o(1)}`$ after the early cuts. Thin **both** structural lists independently to make each designated hit the sole active hit in its own sublist. At a fixed cap this still has probability bounded below by a positive constant. The separate-election result of [Joint moments, Triples §1](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers) with [the improved exponent](../fourth-stage/applications.md#2-conditional-moments) applies. The large-height zero levels have the identical single-triple estimate.
3. Apply [collapse](collapse.md) and [separation](separation.md) with vertices in $`W\cup C`$ and edges joining one vertex from each of $`W,C`$. They require the high pair condition on the union in (1). They do not use sparsity of the second list. All degree bounds and the deletion of vertices on a line allow $`O(N)`$ vertices. In the path estimate for such a graph replace $`3T+2`$ by $`3K_0T+2`$ for $`K_0 N`$ vertices, slowing $`T\to\infty`$ as necessary. The random signs on blocks can be applied to first and second sublists because §4 gives the unmarked answer for every such choice. If the two labels were sorted for collapse, put them back in their original positions and interchange representation coordinates accordingly, so that each position has a fixed mask for the prime comparison. Between blocks the arithmetic upper bound and complement already give the marked equality.
4. In the represented within-block family, [the cutoff argument](cutoff.md) concerns only the third lattice. Use the iterated compact tail from §4. For the source loss in its last section use the uniform integrability of the first two counts at distinct centers, as in §4. Their coincidences on this family cost $`o(1)`$ inside every fixed third-factor compact cutoff. This permits truncating the raw counts by bounded first moments there, giving the same bounded numerator marginal. Only the sparse mask can charge a change under primes. The compact-exhaustion prime comparison therefore applies, as do the small-ball argument and positivity removing bounded relative levels.

It follows that for any fixed selected third sublist the limiting expectation of $`A C D`$ on the independent structural pairs is a constant times the volume of the three error intervals, simultaneously on bounded boxes after extraction. This applies to arbitrary sublists in each position. The constant still needs identification.

## 6. Broadening the last interval

Write $`D_R`$ for $`D`$ with error interval $`[-R,R]`$ and $`\tau=\lim|\mathrm{labels}(D)|/N`$. Write $`C^*`$ for the full unmarked second count in a fixed bounding window and $`D_R^*`$ for its third analogue. We work in a joint weak limit for all positive integral $`R`$. Then

```math
D_R/(2R)\longrightarrow \tau \qquad \text{in }L^2. \tag{4}
```

Indeed its independent-pair contribution to the second moment is $`(2R\tau)^2`$ by §3. On a nonzero layer the proportional part consists only of the diagonal. On a zero layer the horizontal dimension $`d\ge2`$. Index both columns by nonzero integer multiples $`a,b`$ of a primitive point. By the intensity of primitive points, their contribution in absolute value is at most

```math
O(R)\sum_{a,b\ge1} \max(a,b)^{-d-1}=O(R).
```

The same calculation for the unmarked counts uses the product intensity in §3 directly and proves (4) for $`D_R^*`$ at its own density and $`C^*\in L^2`$.

Since $`\mathbb E[A\mid Z]=m`$, for any event $`E`$ measurable in $`Z`$,

```math
\mathbb E[A C D_R 1_E]\le m\,\mathbb E[C^* D_R^* 1_E].
```

Choose $`E`$ where $`D_R^*/(2R)`$ exceeds a constant larger than its limiting density. The right side divided by $`2R`$ tends to zero by (4) and Cauchy–Schwarz. On its complement truncate $`A C`$ by integrability and use (4). This proves

```math
\lim_{R\to\infty}\frac{\mathbb E[A C D_R]}{2R}
  =m\,\mathbb E[C]\,\tau.
```

The proportional contribution here is $`o(R)`$. It vanishes for different factors. When at least one layer is nonzero there is at most one possible partner for a given column, so the cost is bounded by a fixed first moment times $`m`$ after unmarked domination. For two zero layers the unmarked expected number of proportional pairs with the second window fixed is at most

```math
O(1)\sum_{a,b\ge1}\max(a,b)^{-d}a^{-1}=O(1)
```

by using just the fixed vertical bound on the first column of the pair. This series converges for $`d\ge2`$. Unmarked domination supplies the factor $`m`$ again.

By §5 the normalized independent contribution is constant in $`R`$ and gives every fixed third interval by multiplication by its length. This proves the independent assertion in §1 for constant intervals. Grouping the labels by endpoints on a common finite mesh of upper and lower approximations proves the same assertion with arbitrary individual intervals.

For proportional columns at the same factor, each pair of fixed rational multiples of a given primitive point uses just a joint mark on that point. The mixed identity in §2 gives (2) on this part too. Sum first over finitely many multiples in compact charts, then exhaust by positivity. The unmarked product $`C^*D^*`$ is integrable by the second moments just proved. This proves the theorem.

## 7. Structural elections

One may use, in either or both of the structural positions, the fixed winner election in the structural set $`S`$. Sublists then keep the original election. In particular for $`C`$ the number of all structural winners in one bounded window we have

```math
\mathbb E[A(C)_2]=m\,\mathbb E[(C)_2].
```

We justify the passage from raw counts.

In a compact frame set the active structural columns in any fixed bounding window lie in a fixed finite set of local coordinates, on finitely many charts. If a hit at $`v`$ is excluded by the election because a smaller $`u`$ has the same center, the hit at $`u`$ is also in the centered bounding window. Common centers across different factors or among independent columns vanish in probability by §3. Thus the election in the limiting law only requires testing positive rational multiples less than one on the same ray. The finite-dimensional bound in each compact chart means that one may first use just the ratios $`p/q<1`$ in lowest terms with $`q\le J`$, then let $`J`$ grow. The compact exhaustion error tends to zero for both expectations in (2) by domination by the unmarked product and the conditional sparse first moment. A finite sum over factors and layers poses no change.

For fixed $`J`$ expand the finite tests by inclusion-exclusion. Requiring the ratio $`p/q`$ means that $`(p/q)v`$ belongs to $`S`$, a deterministic condition on the label, and that $`q\mid n_v`$. An intersection of such requirements uses their least common multiple $`Q`$, which also divides $`v`$. It is exactly a raw hit of the label $`v/Q`$ in the original error interval divided by $`Q`$. Its presentation indices are $`(j/Q,k/Q)`$ if those of $`v`$ were $`(j,k)`$. Thus each term is covered by the theorem with fixed denominators. If two scaled structural labels coincide they can use the same representation, since the raw test depends only on the physical speed. The high pair hypothesis persists for the finitely many scaled sublists since reducing either label by a bounded factor changes a ratio height by at most a bounded factor and multiplicities from scaling remain bounded. This proves the claimed extension upon passing to the limit. The same argument for a single structural position gives its mixed first moment, and subtraction gives the displayed factorial identity.
