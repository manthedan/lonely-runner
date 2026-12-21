# One structural position

[Theorems](README.md) · [Sparse positions](sparse.md)

Use the limit lemma of the statement, with $`W=A\sqcup R`$. Our goal is the [mixed identity](../mixed-subcover/setup.md#2-counts-and-conditioning) (5) there. We use the proof for [a structural hit against a restricted pair](../medium-pairs/mixed.md), replacing the assumption on sparse pair heights by a height test against the **presentation**.

## 1. The box and the split

As in that proof take two sparse roles with the full $`W`$ election, allowing a common fixed integer dilation. The third role uses any selection from the positive labels of a fixed enlarged layer in a higher-dimensional presentation. On a box $`|j_i|\le C L_i`$ in fixed dimension these have the form

```math
z(j)=h+\sum_i b_i j_i,\qquad
\prod_i L_i\asymp N,\quad \min_i L_i\to\infty.
```

Use the polynomial heights, distinctness on fixed enlargements, observations and interval tests of [the mixed score](../grid-blocks/scores.md#1-lists-and-measures). We can clear any fixed common denominator. Set

```math
g=\gcd(h,b_1,\ldots,b_d),\quad M=\max(|h|,\max_i |b_i|L_i),
  \qquad Q(v)=\frac{\max(v,M)}{\gcd(v,g)}.
```

For any polynomially bounded positive integer $`v`$ we have

```math
H(v,z)\ll Q(v)\ \text{on the positive box},\qquad
H(v,z)\ge N^{-o(1)}Q(v)\ \text{outside }o(N)\text{ indices}.
\tag{4}
```

The second estimate is uniform in $`v`$. Indeed $`|z|\ge N^{-o(1)}M`$ off $`o(N)`$ indices by a strip count. Further

```math
\gcd(v,z)\le\gcd(v,g)\gcd(v,z/g),\qquad
\mathbb E_j \log_N\gcd(v,z(j)/g)=o(1)
```

by [the prime-power calculation](../positive-grid/crossing.md#1-active-layers). For each prime, either some coefficient after division is a unit or the constant term is a unit and all variable coefficients are nonunits. In the former case the cost for each power dividing $`v`$ is bounded by its reciprocal plus $`O(1/\min L_i)`$. Thus the calculation holds on the entire box and needs no density assumption on a selected part. Markov's inequality gives (4).

Write $`Y_{I,J}`$ for the ordered count of two distinct sparse winners in the specified intervals and $`T`$ for the raw selected count. We prove, on each sparse rectangle in our split, in the joint limiting law,

```math
\mathbb E[Y_{I,J} T]=m_I m_J\,\mathbb E T,
\tag{5}
```

with the corresponding single means under the retained masks. On $`A\times A`$ use [the two-grid case](../medium-pairs/mixed.md#1-splitting-the-sparse-roles), which needs no restriction on the third role beyond the box hypotheses. Else permute the sparse positions to have $`x`$ in the dilated $`R`$ and write $`y`$ for the other speed.

Fix $`b'<b_1<B`$ as in the statement. For $`Q(x)\le N^{b_1}`$, (4) gives an upper bound $`O(N^{b_1})`$ on **every** participating $`x,z`$ pair. Apply [the comparison on rectangles (14)](../shared-grids/scores.md#1-a-comparison-on-rectangles) with exponent $`b_1`$ and this cutoff. We explain why its test holds. Restrict the first sparse role to the indicated labels in advance, keeping its original masks and the full enclosing cutoffs on all counts. In the comparison for a mixed score only a single common grid of length $`N^{b_1+o(1)}`$ is tested. Every such grid has $`o(N)`$ labels in the first role, since after undoing the dilation it is contained on that role in a grid of no greater length, and $`b_1<B`$. Thus the test costs $`o(1)`$ by the pair projection bound. The two outside-rectangle comparisons used there hold by restriction. This gives the upper bound by the full product on this rectangle.

Here and in the two-grid case, take unit score at three distinct centers at the fixed cutoffs. Coincidences between the sparse and raw positions cost $`o(1)`$ there by [the coincidence bound](../progressions/coincidence.md). First pass to joint limits and then increase the cutoffs. For the full unselected box with a common error interval we have equality by [the conditional sparse pair law](../free-colors/README.md#1-substitution-lemma). Use the same upper bound on the complementary selection, and approximate varying error intervals from both sides. This gives (5) by [the raw-to-selected argument](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection).

## 2. The high range in the first position

Take $`Q(x)>N^{b_1}`$. We first work on each rectangle where also $`Q(y)>N^{1+\delta}`$ with $`\delta>0`$ fixed, as small as needed. Equation (4) implies, off $`o(N^2)`$ crossing pairs for each of the two positions,

```math
H(x,z)\ge N^{b_1-o(1)},\qquad H(y,z)\ge N^{1+\delta/2}.
\tag{6}
```

We give the precise substitutions in [the restricted pair proof, §§2–3](../medium-pairs/mixed.md#2-the-other-pairs-and-the-early-cuts).

* Its compact unmarked calculation uses the sparse conditional pair identity, its uniform integrability from the marked pair estimate, and the raw full box. These hold for our rectangles by the linear pair cutoff on $`W`$. The two exceptional crossing sets in (6) cost $`o(1)`$ at fixed compact and raw-count truncations after omitting coincidences. The successive tail bounds use the whole unmarked box as before.
* Use [the early upper bound for weaker pair heights](../positive-grid/mixed.md#2-the-early-upper-bound-with-weaker-pair-heights). For clarity, in that argument the linear pair hypothesis is used for the estimate (4) there on pairs between **different positions**. On the two sparse positions use the linear cutoff on $`W`$ itself, unchanged by common dilation. For a sparse and a raw position, the exceptional pairs of (6) contribute $`o(1)`$ by the pointwise distinct-center bound for the sieve in that estimate. On the other pairs, expansion of the sieve into subpower many divisor conditions with subpower coefficients gives discrepancy $`N^{o(1)}/(NH)`$ per pair by the [difference mesh calculation](../positive-grid/turnover.md#1-a-lower-bound-for-a-structural-miss). This sums to $`o(1)`$ by the power margin. There is only one raw role, so no pair within the raw box is used. The recombination of the early classes and the [unmarked identity on subrectangles](../level-pairs/application.md#2-the-early-cuts-preserve-the-unmarked-identity) apply without any further height requirement. Thus the early classes have the required product contribution. Send their cutoff exponents to zero sufficiently slowly.
* On the remaining triples $`D=\max(x,y,z)/\gcd(x,y,z)`$ is at most a subpower times **each** pair height. By (6), $`D\ge N^{b_1-o(1)}`$. Thus all three pair heights are at least $`N^{b_1-o(1)}`$. This time the lower bound comes from the first and third positions. From here on it holds on exactly the family needed for [the short-relation argument](../medium-pairs/mixed.md#3-short-relations-on-a-restricted-graph). Use two working exponents strictly between $`b'`$ and $`b_1`$. Zero-level deletion uses the same thinning at the fixed raw-count cap. For the representation order the two sparse speeds by size, independently of their role in (6). The raw speed is at most a subpower times the larger sparse speed by the fast cut, and the gcd comparisons and modular exponent check are unchanged.
* The graph is drawn only on the represented sparse pairs. In the two-dimensional case the transport to a common plane and subsequent representation are used only on triples remaining on this rectangle. For the [one-dimensional case](../level-pairs/separation.md#3-when-the-presentation-spans-one-dimension), the gcd of the full presentation is $`g`$ by the zero and unit indices. All the presentation speeds are then multiples of $`g`$ with index at most $`N^{1+o(1)}`$ in absolute value, giving $`M/g\le N^{1+o(1)}`$ by differencing along each direction. A vertex $`v`$ with a single nonzero term in the cyclic equation would satisfy $`a v=cg`$ with $`0<|a|\le N^{o(1)}`$, $`|c|\le N^{1+o(1)}`$. Hence $`g/\gcd(v,g)\le |a|`$ and $`v/\gcd(v,g)\le |c|`$, so $`Q(v)\le N^{1+o(1)}`$. Neither sparse position permits this. Thus the cyclic construction can proceed without the singleton deletion there.
* The sign tests separating inside and outside the blocks apply to the two sparse roles restricted to their own sides. All such subrectangles are allowed in the preceding unmarked calculation. The two compact cutoffs use only the $`N^{2.70}`$ height margin on represented triples. Hence [the level comparison and broadening](../level-pairs/application.md#4-rigidity-on-the-remaining-triples) identify the marked mass, using the same limiting sparse pair means.

This proves (5) for every fixed positive $`\delta`$ in the stated range, with no condition of large height on the sparse pair before the early cuts.

## 3. The second position at the boundary

Pass to a limiting exponent for $`M/g`$, at least one by distinctness on the full box of $`\asymp N`$ indices. If that exponent exceeds one, $`Q(y)\ge M/g`$ puts all second labels in §2 for some fixed $`\delta`$.

Otherwise $`M/g=N^{1+o(1)}`$. We can take $`\delta_N\downarrow0`$ sufficiently slowly that (5) still holds on $`Q(y)>N^{1+\delta_N}`$. For example, extract simultaneous joint limits for the cuts $`\delta=1/j`$ with $`j`$ sufficiently large, including the restricted counts and their means. In the resulting law the increasing counts converge by domination by the full counts. Their products with the third count pass by monotone convergence in (5). Choose a diagonal tending slowly to this last joint law, using bounded test functions and convergence of the means. The equality is in the limit law, so this requires no uniform convergence of finite cubic moments.

The remaining $`y`$ belong to a union of $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$. Indeed put $`d=g/\gcd(g,y)`$. Then

```math
d\mid g,\qquad y\in (g/d)[N^{1+\delta_N}].
```

The number of divisors is subpower by polynomial height. The entire raw box in positive speeds lies on $`g[O(M/g)]`$, giving a second such role. Apply the [two-grid estimate](../two-grids/README.md#1-the-estimate) and the same block and selection argument as in §1 to obtain (5) here as well.

This exhausts the rectangles. For each fixed denominator test on the structural numerator the change of time just dilates the sparse speeds by a fixed integer, already permitted. Apply [the passage to structural winners](../step-separation/moments.md#3-structural-winners) to obtain the mixed input in the [common interval criterion](../raw-common/README.md#1-criterion).
