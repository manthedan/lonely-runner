# A pair with only one direction of projection

[Ordered grids](README.md) · [Balancing the bounds](balance.md)

## 1. Marginal laws and shared speeds

Use [§4 of the statement](README.md#4-ordering-the-three-families). At uniform initial time $`t`$ let $`X_i(u)`$ be the number of winning intervals of $`V_i`$ containing both $`t,t+u`$. Set

```math
X_i=X_i(\tau),\quad b_i=1_{\{X_i>0\}},\quad
h_i=\mathbb E X_i,\quad q_i=\mathbb E b_i,\quad
Q_i=\Pr(X_i(0)>0).
```

These denote limiting laws and parameters. By [the marginal calculation (4)](../three-masks/README.md#2-single-counts-and-marginal-laws), using (1) of the statement within each family, the finite common counts have uniformly integrable squares and

```math
h_i\le H_i,\qquad
\mathbb E(X_i)_2=h_i^2,\qquad
\mathbb E(X_i)_3\le H_i^3. \tag{5}
```

The same holds for initial counts with raw means $`H_i+s_i`$. In particular

```math
h_i-h_i^2/2\le q_i\le h_i-h_i^2/2+H_i^3/6,\qquad
Q_i\le h_i+s_i-(h_i+s_i)^2/2+(H_i+s_i)^3/6. \tag{6}
```

Indeed the initial winning mean is at most $`h_i+s_i\le1`$, since the mean loss is bounded by the raw loss.

Fix $`i<j`$. Let $`Y`$ count the common winners from $`Y_{ij}`$ in the election of $`V_i`$. Put $`Z=X_i-Y`$ and $`\ell=\ell_{ij}`$. By [the single-count estimate (3)](README.md#3-conditioning-in-one-direction),

```math
\mathbb E[b_iX_j]=q_i h_j,\qquad
\mathbb E[X_iX_j]=h_i h_j,\qquad
\mathbb E[Z(X_j-b_j)]=\mathbb E Z\,(h_j-q_j). \tag{7}
```

For the middle identity truncate $`X_i`$, and for the last truncate $`X_j`$ with the restricted masks of $`Z`$ as outside marks. Fixed thresholds of inside counts are allowed events. Remove truncations by uniform integrability of the squares. Thus the middle identity also gives convergence of the finite mixed moment.

We claim

```math
\mathbb E[Y(X_j)_2]\le \ell H_j^2. \tag{8}
```

First, the probability that the two families have common hits at the same center tends to zero. Their finite expected number of pairs at **distinct** centers tends to $`h_i h_j`$ by [the marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), using the global (1) and the respective internal masks. Use the overlap kernel of the shortened intervals as in the marginal calculation. By (7) this exhausts the finite mixed moment.

On the complement of this coincidence event, every contributing hit in $`Y`$ or $`X_j`$ survives an election within $`Y_{ij}\cup V_j`$. Indeed a smaller speed suppressing it from the other family would force an elected common hit there at the same center, by nesting. Work at the uniform midpoint and impose a cutoff $`X_i+X_j\le K`$ on the finite counts, suppressing scores on the coincidence event. The ordered triples in $`Y(X_j)_2`$ now have a fixed completion cap in every pair of positions. All three positions lie on the enlarged grid $`C_j`$. Divide by its step and average scores over lifts of divided time as in [the centered score estimate](../residual-grid/widths.md). The bound is the product of the three raw means up to $`o(1)`$. At fixed cutoff the discarded coincidences have cost $`o(1)`$ in the original truncated count. Pass to the joint limiting law and then send $`K`$ to infinity. This proves (8).

## 2. Paying for the overlap

Since $`0\le X_j-b_j\le (X_j)_2/2`$,

```math
\begin{aligned}
  \mathbb E[b_i b_j]
  &\ge q_i h_j-\mathbb E[X_i(X_j-b_j)]\\
  &\ge q_i h_j-(H_i-\ell)(h_j-q_j)-\ell H_j^2/2.
\end{aligned}
```

We used (7), (8), and the raw upper bound $`\mathbb E Z\le H_i-\ell`$. The expression decreases with $`\ell`$ since $`h_j-q_j\le H_j^2/2`$. Thus the greedy comparison (4) gives

```math
\mathbb E[b_i b_j]\ge
  q_i h_j-H_j(h_j-q_j)-(H_i-H_j)H_j^2/2. \tag{9}
```

The asymmetry in (9) will allow us to use one direction of conditioning for a whole family and the other only for its unshared labels.

## 3. The directed mesh

Write $`R_i=\sum_{j>i}s_j`$. We claim the limiting bound

```math
\Pr\left(\sum X_i=0\right)\le
  \frac12\sum_i s_i^2+\sum_i R_i(Q_i-q_i)-P. \tag{10}
```

One can use $`P=0`$ or, choosing any one ordered pair $`r\ne k`$,

```math
P=\left(H_{\max(r,k)}-H_k+h_k\right)s_r^2/6-H_k^3/72. \tag{11}
```

Use the mesh of [the last-change proof](../three-masks/mesh.md). In its notation $`F_i(u)`$ is the probability of an initial hit in family $`i`$ but no common hit there at $`u`$. It also equals the probability of a later hit but no common hit. The mean loss $`r_i(u)`$ equals the mean arrival count.

For $`i<j`$ use the first bound of [the two-family calculation](../three-masks/mesh.md#2-charging-two-different-families) if the last departure is in $`i`$ and the arrival in $`j`$. For the reverse transition use its second bound. Thus both applications of (3) count a single winner in the **later** family $`j`$ against an event from $`i`$. Together the two directions at step $`m`$ cost at most

```math
\Delta F_i(u_m) r_j(u_m)+\Delta r_j(u_m)F_i(u_m)+o(1).
```

By the same discrete product rule and vanishing maximum increment, the sum costs at most $`(Q_i-q_i)s_j`$ in the limit. Summing over $`i<j`$ gives the middle term in (10).

Use the [one-family calculation](../three-masks/mesh.md#3-charging-one-family) for the self transitions. In particular the event $`A_r`$ of a raw departure and arrival in the same step has limiting probability at most $`s_r^2/2`$ after mesh refinement. On the event being bounded we also require $`X_k=0`$. For (11), count just those common winners of family $`k`$ outside $`C_r`$, writing that count as $`Z_k`$. Its limiting mean is at least

```math
h_k-\max(H_k-H_r,0)=H_{\max(r,k)}-H_k+h_k
```

by (4) if $`k<r`$, and by disjointness from $`C_r`$ if $`k>r`$. Pair it with $`A_r`$ by (3) before mesh refinement. The event at fixed mesh is read entirely inside $`C_r`$ and has the required boundary bound. Use $`1_{\{Z_k>0\}}\ge Z_k/3-(Z_k)_3/72`$ in the joint limiting law, with $`\mathbb E(Z_k)_3\le H_k^3`$. This gives (11), since the factor multiplying the probability of $`A_r`$ in the upper bound is nonnegative. The argument is still valid for a negative lower bound on the mean.
