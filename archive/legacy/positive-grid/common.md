# Line probabilities at a midpoint

[Main results and proof index](README.md)

Use the two displacements in [the common interval argument](basic.md). For either one take uniform time at the midpoint and use the scaled radii

```math
a_v=(1-Nv\tau/2)_+.
```

Let $`H,D`$ be the elected sparse and structural counts, with limiting means $`h,t`$. Work along any subsequence on which the counts converge jointly in law and their means have limits. We write $`H,D`$ also for the limiting variables.

## 1. The identities

The means pass to this law. It admits a realization with indicators $`I_i`$ and a nonincreasing sequence $`Z=(p_i)_{i\ge1}`$ of probabilities such that

```math
D=\sum_i I_i,\qquad
\Pr(I_i=1\mid Z)=p_i,\qquad
\mathbb E\sum_i p_i=t.
```

Any three distinct indicators are independent given $`Z`$. Moreover

```math
\begin{aligned}
  \mathbb E[H\mid Z,I_i,I_j]&=h\quad(i\ne j),&
  \mathbb E[(H)_2\mid Z]&=h^2,\\
  \mathbb E[(H)_2 D]&=h^2 t.
\end{aligned} \tag{1}
```

For continuous $`\phi,\psi`$ on $`[0,1]`$, write $`\rho(\phi)=\mathbb E\sum_i p_i\phi(p_i)`$. Then

```math
\mathbb E\sum_{i\ne j}p_i p_j\phi(p_i)\psi(p_j)
  =\rho(\phi)\rho(\psi). \tag{2}
```

These identities imply $`\mathbb E(D)_2=t^2`$, $`\mathbb E HD=ht`$ and $`\mathbb E H(D)_2=ht^2`$ by summing over lines. Together with (1) they give all the factorial identities needed in [the common interval argument](basic.md). The last identity of (1) is unconditional.

## 2. The finite line calculation

Use [the finite line construction](../line-probabilities/finite.md#1-columns-and-occupied-lines), with the sparse hypotheses and observation estimates of [the present inputs](inputs.md#2-conditional-moments). Keep $`W`$ unchanged and first retain just a fixed finite collection of structural parts. Merge and elect afresh in each retained class. The original progression hypotheses hold, including exclusion of a positive proportion on a grid of length $`O(N)`$, by [the grid assumption](README.md). Use the same ordinary and polynomial observations, denoted by $`\mathcal Z`$, and time modulo $`N!`$ for these observations. The fixed error bound one suffices for all midpoint tests.

We check the only extra geometric point, reading the narrowed intervals in these observations. On a fixed layer of a fixed merger the potential speed $`v`$ is an affine function of the bounded real horizontal position $`x=Bj`$. Consider the coefficients, including the constant term, of $`N\tau v`$. Pass to a subsequence so they converge or their maximum absolute value tends to infinity. In the latter case divide by this maximum and take a nonzero limiting affine form. The labels with nonzero midpoint width approach its zero set. Thus only $`o(N)`$ labels on this layer have a nonzero test, by the shrinking horizontal mesh and covolume $`1/N`$. Indeed first count in any fixed closed neighborhood of the null set in the bounded box, then shrink the neighborhood. Omitting such a layer changes the count with probability $`o(1)`$, since any blocker of a midpoint hit is itself a midpoint hit.

In the bounded case the widths on selected labels converge uniformly to the continuous function $`(1-\ell(x)/2)_+`$ with $`\ell`$ the limiting affine form. Clip this function at one off the selection. The corresponding scaled error test has null boundary by the single-column intensity. Thus the occupancy of a given line is read from the observations and its horizontal selection bits alone. At a rational multiple $`r`$ of the candidate column, test the error $`rz`$ against the width on that layer at $`rx`$, with $`z`$ the scaled error of the candidate. The integrality and selection tests are unchanged. Distinct occupied lines in a class correspond to distinct centers as in the finite construction. At a common center the narrowed intervals remain nested, so an occupied line still supplies exactly one elected hit.

It follows from the same conditional line argument that any three indicators are independent given $`\mathcal Z`$. The [two-line first moment and conditional second moment](inputs.md#3-dilations-and-line-tests) apply to $`H`$, whose sparse intervals are deterministic bounded tests with the original winner masks. They give the first row of (1) with $`\mathcal Z`$ in place of $`Z`$. Apply the [mixed cubic identity](mixed.md#5-elections-and-displacements) at this finite stage for the second row. It uses the structural election and the new label-dependent intervals.

For (2) use the [single-column approximation](../line-probabilities/finite.md#2-applying-a-weight-to-a-winning-column). Each test at a fixed multiple still allows approximation by sums of terms

```math
g_N(j)\,1_{\{z\in J\}}\,1_{\{l\mid n\}},
```

with $`g_N`$ a deterministic horizontal weight, $`J`$ an interval and $`l`$ fixed. Indeed round the continuous width on the multiple's layer to a finite mesh. The bin test is horizontal, and the resulting error interval is fixed in that bin. Mesh boundaries may be chosen away from atoms, and the approximation converges almost surely on candidate columns by the null error boundaries.
 The remaining approximations of the conditional probabilities, bounded continuous weights and winning tests are unchanged. On a candidate hit it suffices to exclude smaller selected positive multiples at the same center, by nesting. The [first weighted pair calculation](../line-probabilities/finite.md#3-the-two-weighted-formulas) therefore gives (2), using the integrable unmarked independent-pair intensity for domination. This calculation uses no sparse factors.

## 3. Passing to all parts

Take a joint limiting law with the full counts and the counts $`D_j`$ with fresh elections on increasing finite collections exhausting the structural proportion. The Bernoulli indicators and probabilities at the finite stages are included. Work before dropping negligible layers to compare counts. The preceding omissions affect no finite-stage limiting count. At any center adding labels only enlarges the elected midpoint interval. Any change requires a hit of an added label, whose mean cost is at most $`2/N`$ per label. Thus $`D_j\uparrow D`$ almost surely with means $`t_j\uparrow t`$. At fixed finite stages the means pass by bounded second moments within the finitely many classes, from the distinct-center bound. The sparse mean passes by [sparse uniform integrability](sparse.md#2-applications-to-sparse-lists). Since $`\mathbb E(D_j)_2=t_j^2`$ and $`\mathbb E[(H)_2D_j]=h^2 t_j`$, monotone convergence gives integrability of $`D^2`$ and $`(H)_2D`$ and the second row of (1).

Sort the line probabilities at each stage by decreasing size, padding with zeros. The [candidate-line argument](../line-probabilities/limit.md#1-mergers-and-candidate-lines) applies unchanged. To capture all hits from an earlier fixed collection in a later merger, take the lines of the old bounding boxes meeting the full error window $`[-1,1]`$. Their expected number is bounded independently of the later merger. All hits outside this set come from parts beyond the earlier collection. Using $`\mathbb E(\sum_i p_{j,i})^2\le t_j^2+t_j`$ as there, the expected mass outside the first $`k`$ slots has vanishing upper limit as $`k`$ tends to infinity.

Now take a subsequential weak limit of the counts, probabilities and indicators as in [the sorting argument](../line-probabilities/limit.md#2-sorting-the-probabilities). The tail bound identifies the sum of the indicators with $`D`$. Conditional identities against continuous tests in finitely many probabilities and bits pass by the fixed integrable bound in law $`1+H^2`$, and determine the corresponding conditional laws given $`Z`$. For (2) first replace $`p_i p_j`$ by $`I_i I_j`$ in expectations, by conditional independence. Truncated sums pass to the limit, and their tails are bounded by a constant times $`D_j^2`$ on events of vanishing probability. These squares are uniformly integrable by the preceding monotone comparison. Passing back to the probabilities proves (2).
