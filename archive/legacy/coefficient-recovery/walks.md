# A path with a divisor recorded at one vertex

[Main results and proof index](README.md)

## 1. Setting and assertion

Let $`\mu>2`$ and $`0<2g<\mu`$. Take three positive integer labels $`x,z,u`$, each from a list of size at most $`N`$ and bounded by a fixed power of $`N`$. Allow parallel edges with nonnegative weights. On each edge let $`G`$ divide all three labels and put

```math
X=x/G,\qquad Z=z/G,\qquad U=u/G.
```

Use $`[b]=\lim\log_N |b|`$ for uniform limiting exponents, and call a bound $`N^{o(1)}`$ a subpower bound. Assume

```math
\begin{aligned}
  &[Z]=\mu,\qquad X,U\le N^{\mu+o(1)},\\
  &kX+hZ=sU,\qquad [k]=[s]=g,\qquad 0<|h|\le N^{O(1)}.
\end{aligned}\tag{1}
```

All coefficients are integers. Suppose $`h`$ is specified by $`x,z,G`$, meaning that these data give a list of subpower size containing $`h`$. Assume the gcds

```math
(h,x),\quad(k,s),\quad (X U k s,Z),\quad (s,X)
```

are subpower. Here and below parentheses on integers denote gcds in such conditions. At fixed $`x,z`$ suppose that each nonzero value of $`k`$, and each nonzero value of $`s`$, has total weight at most $`N^{-g+o(1)}`$. This is a separate bound for each of the two coefficients. It implies the upper bound $`N^{o(1)}/n`$ for the weight with $`n\mid k`$, and likewise for $`n\mid s`$, by counting multiples in the allowed range.

**Path lemma.** Suppose the total weight is $`N^{2-o(1)}`$. Give each edge any divisor $`D`$ of $`|k|`$ with $`[D]=\tau<g`$. Then for every integer $`j\ge2`$,

```math
jg-\tau\notin (1,\mu-1). \tag{2}
```

Only one vertex in the interior of the path will carry $`D`$. We use the full path length in the label count and cancel this one divisor in the slope calculation.

## 2. Two sets of vertices

Call a family large if it has weight $`N^{2-o(1)}`$. Work along subsequences and pass to further large restrictions. Fix $`h`$ as a function of $`x,z,G`$ on such a restriction, retaining a most productive value at each setting. We may also take $`G`$ as a function of $`x,z`$ since $`G\mid z`$.

Use components indexed by $`z,G`$. Left vertices are labeled by $`x`$. There are two ways of viewing the right vertices, indexed by $`u`$ in the ordinary graph and by $`u,D`$ in the second graph. Both graphs use exactly the same edges. For each graph choose

```math
T\mid |k|,\qquad F\mid |s|,\qquad R=k/T,\qquad B=s/F,
```

where $`T,F`$ are specified by the right vertex, including its component. In the second graph require $`D\mid T`$. Maximize $`[T F]`$ separately for the two graphs on any further large restriction. We can do this successively by the [maximal-divisor convention](../prime-threshold/paths.md#2-two-inequalities-from-the-paths). For the first supremum take one sufficiently late index at each successive accuracy, with vanishing exponent losses in all bounds. Each attained maximum persists on further large restrictions. Fix $`T,F`$ as functions of each right vertex at subpower cost and take limiting exponents of the factors.

Write $`d(v)`$ for the incident weight at a vertex in the resulting graph. At any fixed $`x,z,u,G`$ the weight is at most $`N^{-g+o(1)}`$ since $`2g<\mu`$. Indeed (1) gives $`kX\equiv sU\pmod Z`$. Two choices have cross determinant divisible by $`Z`$ up to a subpower factor, so the ratios $`k/s`$ coincide. There are subpower many representatives by $`(k,s)=N^{o(1)}`$. The individual bound on $`s`$ gives the claim.

In the ordinary graph,

```math
[T F]\le g. \tag{3}
```

Indeed given the right vertex and $`R,B`$, the congruence $`TR X\equiv FB U\bmod Z`$ leaves subpower choices of $`X`$ since $`(k,Z)`$ is subpower and $`X\le Z N^{o(1)}`$. There are $`N^{2+o(1)}`$ right vertices since $`G\mid z`$. There are at most $`N^{2g-[TF]+o(1)}`$ residual pairs per vertex. Using the aggregate bound at fixed labels proves (3).

Conversely, given the **left** vertex and $`R,B`$ in the ordinary graph, we can recover the right vertex up to subpower choices. Indeed

```math
R T X+hZ\equiv0\pmod{|B|}.
```

The coefficient $`RX`$ has subpower gcd with $`B`$ by the assumptions on $`k,s,X`$. By (3), $`[T]\le g-[F]=[B]`$, so the congruence gives only subpower choices of $`T`$. The left vertex specifies $`h`$. Now $`kX+hZ`$ is nonzero and polynomially bounded. Factoring this integer gives subpower choices of $`U`$.

## 3. Sampling and cancellation

Normalize by the total weight $`W`$. Sample the first edge with law $`w/W`$ and traverse it from left to right in the second graph. At its right vertex, which includes $`D`$, take another incident edge with conditional law $`w/d(v)`$, traversing it back to the left. Use the ordinary graph for every subsequent step, each time choosing with law $`w/d(v)`$ at the current vertex, independently of the previous history given that vertex. Stop after $`j`$ steps. Each edge has marginal law $`w/W`$, by induction since a vertex has probability $`d(v)/W`$. The change of graph after step two is made on the common left side.

We can restrict to paths with probability $`1-o(1)`$ on which every visited degree is at least $`N^{-o(1)}`$ in the ordinary graph or on the common left side, and at least $`N^{-\tau-o(1)}`$ at the right vertex of the second graph. Indeed the respective numbers of vertices are at most $`N^{2+o(1)}`$ and $`N^{2+\tau+o(1)}`$. First exclude degrees below the bounds with any fixed exponent loss, then let the loss tend to zero slowly.

Write $`R_i,B_i`$ for the residuals at step $`i`$, using the graph of that step. With probability $`1-o(1)`$ any two residuals in different steps have subpower gcd. To verify this fix $`\epsilon>0`$ and consider all divisors of the product of the earlier residuals larger than $`N^\epsilon`$. There are subpower many. At a left vertex each listed divisor costs at most $`N^{-\epsilon+o(1)}`$ conditional probability by the multiple bounds of §1 and the degree estimate. At a right vertex use maximality. If with probability bounded below on a subsequence one listed divisor divides $`R_i`$ or $`B_i`$, choose at each such vertex a history list maximizing the conditional probability of a hit. This replacement still gives positive probability, since the step is independent of the earlier history given that vertex. By the marginal edge law this specifies on a further large restriction an extra divisor of the corresponding residual, increasing $`[TF]`$ by at least $`\epsilon`$ after taking exponents. This is impossible in either graph. Let $`\epsilon`$ decrease slowly. Within a step $`(R_i,B_i)`$ is subpower by hypothesis.

We also discard a possible degeneracy at the first two steps. Denote the two left labels by $`x_0,x_2`$ with corresponding coefficients $`h_0,h_2`$. Then except for probability $`o(1)`$,

```math
R_2 x_2 h_0\ne R_1 x_0 h_2. \tag{4}
```

Indeed both edges use the same $`T`$, so equality implies $`x_2\mid k_1 x_0 h_2`$. As $`(x_2,h_2)`$ is subpower, the first edge gives only subpower choices of $`x_2`$ by the divisor bound. At the right vertex of the second graph each such choice costs conditional probability at most $`N^{-g+\tau+o(1)}`$ by the aggregate and degree estimates. This tends to zero with a power saving.

## 4. Counting paths

At the left vertex use coordinate $`X`$. At a right vertex use the rational coordinate $`F U/T`$, interpreted by clearing the denominator. The congruence on each edge is

```math
R X\equiv B\,(F U/T)\pmod Z.
```

Let $`P`$ be the product of departing residuals and $`Q`$ the product of arriving residuals, using $`R`$ on the left side and $`B`$ on the right. The product of their absolute sizes is at most

```math
N^{2jg-2\tau+o(1)} \tag{5}
```

since the first two edges have $`D\mid T`$. Multiplying the congruences cancels the interior coordinates, with at most subpower loss in the modulus. Indeed every such numerator and denominator has subpower gcd with $`Z`$. Each interior right vertex uses the same graph on its two steps.

Fix $`z,G`$ and the endpoint labels, which include no $`D`$ since $`j\ge2`$. For two choices of residuals the cross determinant of their products is divisible by $`Z`$ up to a subpower factor. To see this clear the endpoint denominators and eliminate one endpoint coordinate in the two congruences just obtained. Each endpoint numerator and denominator has subpower gcd with $`Z`$ too. Use the product of the two modulus losses if necessary.

For dyadic size bounds $`P_*,Q_*`$ on the magnitudes of the two products their ratios lie in a range of length $`O(P_*/Q_*)`$ and have separation at least $`Z N^{-o(1)}/O(Q_*^2)`$. Each ratio determines the products up to subpower choices by the gcd estimate of §3. Factoring the products determines the entire ordered residual lists up to subpower choices. By (5) there are at most

```math
N^{(2jg-2\tau-\mu)_++o(1)} \tag{6}
```

such lists at the fixed endpoints, including all dyadic ranges and signs.

Recover the vertex at step two by working backwards from the terminal vertex over all ordinary edges using §2 in the appropriate direction. This costs subpowers, since $`j`$ is fixed. At the first two steps we now know both left vertices and the ratio $`k_1/k_2=R_1/R_2`$. Eliminating the common $`T`$ from (1), in the original integer labels, gives

```math
u\mid z(R_2 x_2 h_0-R_1 x_0 h_2).
```

The right side is nonzero by (4). This recovers $`u`$ up to subpower choices regardless of the size of $`TF`$ in the second graph. The original congruence at fixed labels gives subpower possibilities for $`k_1`$ by §2. Its divisors supply the missing $`D`$ at the same cost. Thus (6) bounds the number of full vertex sequences at the fixed endpoints up to another subpower factor.

The probability of each retained vertex sequence is at most

```math
N^{-2-jg+\tau+o(1)}.
```

At step one use the aggregate weight divided by $`W`$. At step two divide the aggregate bound by the degree at the right vertex including $`D`$. The other transitions use the ordinary degree bound. This counts any parallel edge choices together. There are at most $`N^{3+o(1)}`$ settings of $`z,G`$ and the two endpoints since $`G\mid z`$. Comparing to probability $`1-o(1)`$ gives

```math
jg-\tau\le 1+(2jg-2\tau-\mu)_+.
```

This is exactly (2).
