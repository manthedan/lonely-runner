# Overlaps conditional on an initial gap

[Statement](README.md) · [Conditional moments](laws.md) · [Changeovers](mesh.md)

## 1. Conditional probabilities

Use the [limiting law on a mesh](laws.md#2-conditioning-on-a-path) and write $`\Pr_F,\mathbb E_F`$ for probability and expectation conditional on $`F=\{e_0=0\}`$. Put

```math
b_i=1_{\{X_i>0\}},\qquad q_i=\mathbb E_F b_i,\qquad
h_i=\mathbb E_F X_i=\mathbb E X_i\le H_i.
```

The conditional second factorial moment of $`X_i`$ is $`h_i^2`$ since only one winning interval per center is retained. With [the cubic costs](laws.md#3-unconditional-cubic-costs), Bonferroni gives

```math
h_i-h_i^2/2\le q_i\le h_i-h_i^2/2+H_i^3/(6p).
\tag{5}
```

At any site $`m`$ the probability given $`F`$ of an ordinary hit in family $`i`$ is at most

```math
Q_i^*=h_i+s_i-(h_i+s_i)^2/2+(H_i+s_i)^3/(6p).
\tag{6}
```

Indeed its winning count has conditional mean equal to the initial unconditional mean, at most $`h_i+s_i`$ by the loss of raw intervals. This is at most one, where the quadratic in the mean is increasing. Again use the conditional second factorial moment and the unconditional cubic divided by $`p`$. We do not assume stationarity under $`\Pr_F`$.

## 2. A shared part of two grids

Fix $`i<j`$. Write $`Y`$ for the common count from $`W_i\cap C_j`$ in the election of $`W_i`$, $`Z=X_i-Y`$ and $`\ell=\ell_{ij}`$. The [outside estimate (3)](projection.md#3-application-to-an-enlarged-grid) gives

```math
\mathbb E_F[b_i X_j]=q_i h_j,\qquad
\mathbb E_F[Z(X_j-b_j)]=\mathbb E Z\,(h_j-q_j).
\tag{7}
```

For the first use $`W_j`$ outside $`C_i`$, and for the second use the unshared part of $`W_i`$ outside $`C_j`$. Counts tested on the inside may first be truncated. Indeed any fixed threshold event involving winning intervals at a fixed number of sites is periodic with period the reciprocal of the step, since the whole election in that family is preserved. The number of boundary points is $`O(NB)`$ since each speed contributes $`O(v)`$ per site. Remove truncations by uniform integrability of the squares.

We also have the **unconditional** estimate

```math
\mathbb E[Y(X_j)_2]\le\ell H_j^2.
\tag{8}
```

For clarity, the [shared-speed proof](../overlap-grids/pairs.md#1-marginal-laws-and-shared-speeds) works on the present diagonal. Without conditioning, the full mixed moment $`\mathbb E[X_i X_j]=h_i h_j`$ follows by the outside estimate in the forward direction with no short tests and by truncation. This equals the expectation for pairs at distinct centers by the two-count law, so the finite probability of equal-center common hits in both families tends to zero. Away from such coincidences the contributing winners survive an internal election on $`(W_i\cap C_j)\cup W_j`$. A smaller competitor from the other family would give a common hit there at that same center. On restricting to $`X_i+X_j\le K`$ the ordered triples in (8) have a fixed cap on completions of any pair. Use the [centered score estimate](../residual-grid/widths.md) at the midpoint after division by the step of $`C_j`$, averaging any additional score data over lifts. At fixed cutoff, suppressing coincidences costs $`o(1)`$ in the truncated score. Take the limiting law and then $`K\to\infty`$.

## 3. The pair lower bound

Use $`X_j-b_j\le (X_j)_2/2`$. The bound on the unshared mean is $`\mathbb E Z\le H_i-\ell`$. Thus (7) and (8) give

```math
\begin{aligned}
  \mathbb E_F[b_i b_j]
  &\ge q_i h_j-\mathbb E_F[X_i(X_j-b_j)]\\
  &\ge q_i h_j-(H_i-\ell)(h_j-q_j)-\ell H_j^2/(2p)\\
  &\ge q_i h_j-H_j(h_j-q_j)-(H_i-H_j)H_j^2/(2p).
\end{aligned}
\tag{9}
```

For the last line use $`h_j-q_j\le H_j^2/2`$ and [the greedy bound (4)](README.md#3-the-loss-scale-and-the-order).
