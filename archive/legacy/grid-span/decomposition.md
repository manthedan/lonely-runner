# Extracting the linear grids

[Main results and proof index](README.md)

We use the notation of [the main theorem](README.md). Pass to subsequences as needed. All elections refer to the original list.

## 1. Two parts of the list

For each integer $`j\ge1`$ choose a union of $`j`$ grids $`g[jN]`$ maximizing the number of labels in $`V`$ that they contain. A maximum exists since there are only finitely many subsets of $`V`$. Write $`T_j`$ for the part of $`V`$ in the union of **all** the chosen families up to and including $`j`$. Pass diagonally so that the maximizing fractions and $`|T_j|/N`$ have limits $`r_j,s_j`$. The fractions are measured relative to $`N`$. Both sequences are nondecreasing and have the same limit $`r`$, since

```math
r_j\le s_j\le r_{j(j+1)/2}.
```

Take $`j_N\to\infty`$ slowly enough that

```math
S=T_{j_N},\qquad W=V\setminus S,\qquad |S|/N\to r.
```

For each fixed $`C>0`$,

```math
\sup_{g\ge1}|W\cap g[CN]|=o_C(N). \tag{1}
```

Indeed adding one such grid to the family for $`T_j`$ gives a union capturing at most $`(r+o(1))N`$ labels for each fixed $`j,C`$, by enlarging the fixed number of grids and their lengths to a common bound. The added labels from $`W`$ are thus at most $`(r-s_j+o(1))N`$. Let $`j`$ increase.

Write $`F`$ for the indicator of missing $`S`$ and $`F_j`$ for the indicator of missing $`T_j`$. The union bound gives

```math
\limsup_N\|F-F_j\|_2^2\le 2(r-s_j).
```

For each fixed $`j`$, $`F_j`$ is a product of avoidance indicators on finitely many pairwise separated grids of lengths $`O_j(N)`$, where the constants may also depend on the sequence. Indeed pass diagonally so each pair of the chosen steps has either fixed ratio or reduced height tending to infinity. Within each class of fixed ratios take the gcd of the steps. The multipliers are bounded, and steps for distinct classes remain separated. Partition the labels in overlapping grids in any deterministic way.

The [outside first moment](../grid-remainder/moment.md#1-setup) and its [shifted version](../grid-remainder/shifts.md) therefore apply to $`W`$ and each fixed approximation. In fact for any integer step $`g`$, labels $`v\le CNg`$ with $`g/\gcd(g,v)\le C`$ lie on the grid with step $`g/\gcd(g,\lceil C\rceil!)`$ and length at most $`C\lceil C\rceil!N`$. Hence (1) gives the required hypothesis. Passing to $`F`$ in integrals against counts with bounded second moments costs arbitrarily little by Cauchy–Schwarz.

## 2. The mass of the grid union

Extract further so that

```math
p_N(S)\to P,\qquad M_V(S)\to 2\sigma,\qquad M_V(W)\to m.
```

We claim that

```math
1-P\le 2\sigma. \tag{2}
```

For $`T_j`$ elect the least label at each center just among its own labels. Any interval in this election whose center is won by $`S`$ in the full list lies in the corresponding winning interval of $`S`$. At a center won by $`W`$ it lies in the winning interval of $`W`$. In the latter case its length is at most the common part of that winning interval and the widest interval of an approximating grid at the same center.

For each of the finitely many grids this same-center cost is $`o(1)`$ by [the coincidence estimate](../grid-remainder/moment.md#2-coincident-centers), applied at unit radius in scaled coordinates. More precisely it is the same-center part alone of that proof which tends to zero. The product bound there is for distinct centers. Thus the probability of hitting $`T_j`$ is at most $`M_V(S)+o_j(1)`$. Letting $`j`$ grow proves (2). No re-election in the hypothesis on mass is needed.

## 3. Preparing the remaining centers

By (1) we may use [the reduction to large reduced ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) on $`W`$, keeping the original election. After discarding a set of labels of original winning mass $`o(1)`$, the remaining list $`W'`$ satisfies

```math
\#\{v,w\in W':\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \quad\text{for every fixed }J.
```

The proof there applies to a sublist with the original masks, as each discarded mass is bounded above by the cost using the widest intervals at its own distinct centers. The remaining masks depend only on numerator gcds because winning depends only on the reduced denominator of the center.

The intervals retained on $`W'`$ still have total length tending to $`m`$. Together with the raw hits on $`S`$ they leave measure $`o(1)`$ uncovered when $`V`$ is an almost cover. The two subsequent estimates use $`W`$ to denote $`W'`$.

## 4. If the grid part already almost covers

Suppose $`P=0`$. Choose a fixed $`j`$ with $`r-s_j<1/4`$. Then $`S`$ is an almost cover and the complement of the given finite grids in $`S`$ has fewer than $`N/4`$ labels eventually. Apply [the finite grid alternative, Theorem B](../grid-remainder/README.md#2-a-finite-family-given-in-advance) to $`S`$ itself. The hypothesis there follows from the number of remaining labels. It yields an almost-covering sublist of $`S`$ of normalized height at most $`NT_N`$ for any prescribed $`T_N\to\infty`$. In detail take the size multiplier and the integer loss in that theorem with product at most $`T_N`$, for instance $`\sqrt{T_N}`$ and the largest factorial not exceeding $`\sqrt{T_N}`$ for large $`N`$.
