# Two outside hits given arbitrary colors on shifted grids

[THM_AFFINE_PAIRS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_AFFINE_DIRECTION].** Suppose $`|U| \le N`$ for distinct positive integer speeds, with

```math
\sup_{h\in\mathbb Z,\ g\in\mathbb N}|U\cap(h+g[CN])|=o_C(N)\qquad(0<C<\infty).
\tag{1}
```

Here $`[y]=\{1,\ldots,\lfloor y\rfloor\}`$. Observe any countable family of [colored presentations](../../archive/legacy/colored-factors/README.md#1-presentations) of horizontal dimension one, with any fixed numbers of offsets in each finite test, taken at time uniform modulo $`N!`$. Different steps have escaping reduced ratios. In each factor with step $`g`$ and offset vector $`h`$, the only relation $`gj+h^\top k=0`$ with $`|j|/N+|k|`$ bounded must eventually be zero. Include the ordinary frames, all principal levels and arbitrary horizontal marks on rational columns. Call this limiting observation $`\mathcal O`$.

At each center $`n/v`$ keep just the least speed giving it in $`U`$ or in a prescribed containing list. Put $`X_I`$ for the number of retained hits with $`v\in U`$ and $`N(vt-n)\in I_v`$, for arbitrary deterministic intervals $`I_v\subset[-K,K]`$ with fixed $`K`$. Pass to joint limits with $`\mu_I=\lim\mathbb E X_I`$. Then

```math
\mathbb E[X_I\mid\mathcal O]=\mu_I,\qquad
\mathbb E[X_I X_J-X_{I\cap J}\mid\mathcal O]=\mu_I\mu_J.
\tag{2}
```

Neither growth bounds on the integers nor small additive energy are needed. For example, square boxes of side $`\lfloor\sqrt N\rfloor`$ embedded with sufficiently large separation need not have small normalized energy.

**Step 2 [uses INPUT_AFFINE_COLORS].** The first assertion is [Colored Factors, Theorem 2](../../archive/legacy/colored-factors/README.md#3-outside-counts). Each fixed rational window of a one-dimensional presentation is covered by finitely many progressions as in (1). Indeed for each fixed layer and fixed denominator, integrality cuts the horizontal index down to a residue class or the empty set. This also checks the outside-count condition of [Relative Colors, Theorem 1](../../archive/legacy/relative-colors/README.md#1-ordinary-and-colored-observations).

**Step 3 [uses INPUT_AFFINE_WITNESS, INPUT_DISTINCT_UI].** We verify the transfer from the ordinary to the structured observations in [Slope Colors](../../archive/legacy/slope-colors/README.md#1-statement). First, with ordinary observations the pair formula is precisely [Grid Witness, Theorem 2](../../archive/legacy/grid-witness/README.md#2-conditional-second-moments). We need it also after restriction to any sublist, preserving the election. Condition (1) persists. For the ordinary observation $`Z`$ and enclosing count $`A_s`$ of distinct centers in $`U`$ at radius $`K/(sN)`$, it gives

```math
\limsup_N |\mathbb E (A_s)_2\, G(Z_N)|\le (2K/s)^2\|G\|_1\qquad(s>0)
\tag{3}
```

for bounded continuous tests, with limiting Haar norm. We use $`(x)_2=x(x-1)`$.

**Step 4 [uses 3].** In [Slope Colors, Separate Centers §1](../../archive/legacy/slope-colors/pairs.md#1-enclosing-count-and-reduction) take both lists equal to $`U`$. The enclosing count has uniformly integrable squares by [Cluster Pairs](../../archive/legacy/cluster-pairs/README.md#1-the-theorems). Its reduction to pairs of large reduced ratio needs only sparsity in centered grids, by [Scale Mass §2](../../archive/legacy/scale-mass/README.md#2-reduction-to-large-reduced-ratios), so it holds here. Keep all old retentions on the remaining labels. Every fixed radius loses negligible retained mass and the enclosing count on the remaining labels can use a fresh internal election. Apply (3) there. This replaces the use of additive energy in that section. The product means on restricted rectangles follow from the ordinary result with the old masks, including after a fixed scaling of the intervals.

**Step 5 [uses 3–4].** For clarity, the rest of [Separate Centers §§2–4](../../archive/legacy/slope-colors/pairs.md#2-shifts-and-a-common-restriction) has these inputs.

1. Common-divisibility exceptions use the [shift lemma](../../archive/legacy/marked-pairs/shifts.md#2-statement), the distinct-center bound, and uniform integrability. The restrictions to fewer offsets and factors preserve horizontal dimension one, (1) and the absence of bounded relations. The induction therefore applies.
2. The simultaneous lift uses monotonicity under multiplying a numerator, the same elementary pair bound, and the restricted product means. Its narrow tail uses the large-ratio reduction, unconditional pair statistics and uniform integrability, as in [Cusp Pairs §2](../../archive/legacy/cusp-pairs/lift.md#2-a-narrow-count-tail).
3. Centered errors use the independent coefficient lifts and the sixth-moment estimate there. For the prime mean the [ordinary majorant](../../archive/legacy/slope-colors/centers.md#2-observation-tests) has $`L^1`$ norm $`o(1)`$ as the prime $`p`$ grows. Equation (3) with $`s=p`$ therefore gives $`o(p^{-2})`$ after taking the upper limit in $`N`$. The majorant's null-boundary indicators are allowed by uniform integrability and Haar convergence at fixed $`p`$.

Thus the second identity in (2) holds on the ordinary and structured observation including the nilmanifold coefficients.

**Step 6 [uses 2,5].** Extend to the colors by [Relative Colors (1)](../../archive/legacy/relative-colors/README.md#1-ordinary-and-colored-observations). All restrictions in dimension one qualify. The three counts $`X_I,X_J,X_{I\cap J}`$ are among its outside data with the same retention, so the displayed integrable polynomial in them needs no reconstruction of coincident centers. Truncate, condition and pass to the limit by Step 4. Countably many observations follow by testing on finite subsystems. This proves (2).
