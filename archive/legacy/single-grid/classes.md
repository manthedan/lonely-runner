# Splitting off rational grid classes and their translates

[Main results and proof index](README.md)

Call a sequence of lists free of a positive grid when, for every sequence of steps g,

```math
|V\cap g[1,N^{1+o(1)}]|=o(N).
```

We keep polynomial height and $`O(N)`$ distinct positive integer labels throughout. We always allow passage to subsequences.

## 1. Large rational classes

For a list V free of a positive grid take the maximal parts of [Close §3](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations). After extraction we can write

```math
V=D\sqcup A_1\sqcup A_2\sqcup\cdots,
```

using at most finitely many parts at each N and possibly stopping after a fixed number. Here the following hold.

1. Each fixed $`A_i`$ has positive limiting size divided by N and lies in [Exterior (1)](exterior.md#1-arrangements-involving-a-fixed-grid-class) at some $`G_i`$. It satisfies both denominator hypotheses of [the conditional Poisson law](../poisson-rows/README.md#1-the-law). The height $`H(G_i,G_j)`$ grows at least as a fixed positive power of N for different fixed i,j.
2. For each fixed i only $`o(N)`$ labels of $`V\setminus A_i`$ satisfy Exterior (1) at $`G_i`$ with any subpower allowances. Every comparison between $`A_i`$ and $`V\setminus A_i`$ has $`o(N^2)`$ pairs of height at most $`N^{1+o(1)}`$.
3. D is [separated in measure](../near-linear-pairs/aggregation.md), and

```math
\lim_{K\to\infty}\limsup_N N^{-1}\sum_{i>K}|A_i|=0.
```

Indeed the denominator hypotheses follow from the absence of a positive grid by clearing any common subpower denominator. By Close §3 the later parts satisfy item 2. The finitely many earlier ones have the same cross-pair bound, which implies the first property of item 2 since all pairs at one step and within the same subpower allowances have near-linear height. In the infinite construction choose the number of used parts tending to infinity sufficiently slowly that the sum of their masses agrees up to $`o(1)`$ with the sum of the corresponding limits. This gives the tail estimate. D lies in every fixed remainder eventually, and so is separated in measure by the last estimate of Close §3.

The following fact for a fixed presentation window P will be useful for the mixed application. Use one fixed bounded horizontal box at one layer, its positive labels after the chosen sign, and all the presentation and size conventions of [the earlier mixed assertion](../near-linear-pairs/aggregation.md#1-statement). If a positive fraction at this layer lies in Exterior (1) at G, then along that sequence **the entire window** is contained in a grid of length $`N^{1+o(1)}`$, with step $`G/L`$ for some $`L\mid G`$ of subpower size.

Indeed use a rectangular containing box in reduced coordinates, with signed value $`v_0+\sum b_i j_i`$ and lengths $`L_i`$ as in [Windows](../centered-rank-two/windows.md), all tending to infinity. For each i some fiber of the selected labels has $`\gg L_i`$ selected points. Two have index difference bounded by a constant, so $`b_i/G`$ has denominator of subpower size. Two extreme points give $`|b_i|L_i/G\le N^{1+o(1)}`$. Using one selected label gives the corresponding denominator and magnitude bound on $`v_0/G`$. The lcm L of the finitely many denominators is a subpower and divides G. This proves the assertion.

Consequently any selection $`S\subseteq P`$ free of a positive grid is separated in measure, by item 1 applied to S. Moreover either P is itself separated in measure or one may pass to a subsequence where all of P has the preceding common grid. This follows by applying Close §3 to P if separation fails. In the common-grid case any such S has size $`o(N)`$.

## 2. Ordinary labels and translated pieces

For an empty set of steps take $`T_0=O`$ with no removal. Otherwise take a fixed finite set of mutually separated steps $`G_i`$ as in §1, and an ordinary list O with a fixed grid exclusion. For any given $`\varepsilon>0`$ we can remove at most $`\varepsilon N`$ labels so that the rest partitions as

```math
T_1\sqcup\cdots\sqcup T_K\sqcup T_0.
```

Each $`T_i`$ with $`i>0`$ is aligned as in Exterior (2) at $`G_i`$. Its complement in the partition, including $`T_0`$, has the translate exclusion at $`G_i`$ with a fixed positive exponent.

Indeed successively for each i remove a maximal limiting mass lying in subpower many translates of length $`N^{1+o(1)}`$ at $`G_i`$. Maximality and diagonalization work just as in [the grid splitting](../near-linear-pairs/aggregation.md#2-separating-grid-pieces-from-other-labels), using all translates at this particular step as the structure family. The final residue therefore has the required translate exclusion after deleting at most $`\varepsilon N/K`$ for each step. On $`T_j`$ with $`0<j\ne i`$ the exclusion follows from the common spacing $`\operatorname{lcm}(G_i,G_j)`$ in any two translates and the fixed power separation between the steps. Take the smallest of the finitely many positive exponents.

## 3. The planes over a given step

Fix $`i>0`$ with step G and aligned list T in §2. One may also use a union of a fixed number of aligned lists with ordinary exclusion. For positive integer u and $`B\ge1`$ put

```math
C_u(B)=\left\{v\in\mathbb Z:
v=(p u+rG)/d,\quad |p|,d\le B,\quad |r|\le NB,\quad
p,r\in\mathbb Z,\ d\in\mathbb N\right\}.
```

This is a rational enlargement of the centered box of steps $`(u,G)`$ and lengths $`(1,N)`$. For subpower B it is contained in the union of subpower many translates of step G and length $`N^{1+o(1)}`$. Indeed split by $`p,d`$ and the residue of r modulo d. The labels with $`p=0`$ lie in subpower many ordinary grids of the same length, and their contribution is negligible by the grid exclusion.

From T extract parts $`T_1',T_2',\ldots`$ in succession, each in some $`C_{u_j}(N^{o(1)})`$, with positive limiting size divided by N, maximal at each stage over further subsequences and all choices. Require u to be a label from the list at the start of that stage. This does not limit the supremum. Given a positive mass in a plane one can take any label there represented with nonzero p, solve for u from that representation and substitute into all others. The new expression has the same subpower allowances. We may discard the negligible portion with $`p=0`$ when taking a part. Attainment of each positive supremum is by diagonalization. Use a final diagonal over fixed stages if there are infinitely many. Write $`R_j`$ for the remaining labels in T after j parts, and $`\beta_j`$ for the maximal limiting size still available in $`R_j`$ divided by N, allowing termination at zero.

For each fixed J and $`\varepsilon>0`$ some $`\sigma>0`$ gives eventually

```math
\begin{aligned}
  |R_j\cap C_{u_j}(N^\sigma)|&\le\varepsilon N\qquad(1\le j\le J),\\
  \sup_u|R_J\cap C_u(N^\sigma)|&\le(\beta_J+\varepsilon)N.
\end{aligned}\tag{3}
```

Otherwise pass to a subsequence with $`\sigma\to0`$. In the first inequality one could enlarge the earlier extracted part by a positive amount. In the second use the change of center just described. Also $`\beta_J\to0`$ since the extracted sizes are summable, or $`\beta_J=0`$ at termination. For any fixed part $`T_j'`$ the list outside T in the ordinary partition in §2 meets $`C_{u_j}(N^{o(1)})`$ in $`o(N)`$ labels, by the translate exclusion there. This is also true for unions when the complement is taken within a union of a fixed number of those ordinary partitions.

Taking $`g=(u_j,G)`$, the plane with steps $`(u_j,G)`$ satisfies [the plane hypotheses](../rational-planes/README.md#1-planar-data) at $`I=N^{o(1)}`$, $`J'=N^{1+o(1)}`$, after enlarging by subpowers to cover the rational representations. Here $`J'`$ denotes the long side. Indeed if

```math
\max(u_j,G N)/(N g)\le N^{\kappa/2}
```

for a fixed sufficiently small common grid exponent $`\kappa`$, then at each denominator d all labels of $`T_j'`$ lie on the positive grid of step $`g/(g,d)`$ and length $`N^{1+\kappa}`$ or less. This contradicts the ordinary exclusion by the subpower bound on d. The upper bound by a fixed polynomial holds since $`u_j`$ is a label and G is polynomial. The extracted labels are shifted by the nonzero p, and all labels satisfying (1) of Exterior lie on the axis in this plane.

## 4. Pairs of aligned pieces against one axis

Use the split of §3 through a fixed stage J and two ordinary positions from T, with a third position from Exterior (1) on the axis. Use the score hypotheses of [Exterior](exterior.md), including a sparse role and the pair height lower bound, or allow $`o(N^2)`$ pairs below any near-linear threshold in each cross comparison. The latter condition permits removing at most $`\delta N^2`$ pairs to get the stated height bound at a small fixed exponent $`\lambda>0`$ by diagonalization, for arbitrary fixed $`\delta>0`$. This costs $`O(\delta)`$ by the pair cap and the distinct-center estimate. If intervals or masks differ between the two ordinary positions, we retain the corresponding data for each role. When T combines several lists, take the relevant sublists for each role.

For any product with the two ordinary positions in different parts among $`T_1',\ldots,T_J',R_J`$, the upper bound by the product of the means holds with error $`o(1)`$. For a product with both positions from $`R_J`$ it holds with extra error $`O(\beta_J)`$ in the upper limit. The constant here depends on the original size, interval and cap bounds.

Indeed use (3) and take the parameter in [Exterior (3)](exterior.md#1-arrangements-involving-a-fixed-grid-class) below $`\sigma/4`$. Split the two ordinary lists by the original assigned translates (2) at step G, a subpower number of pieces. Use Exterior case 3 where (3) of Exterior has no solution. If a solution exists, for **each** label v from the first translate every label w from the other belongs to $`C_v(N^{\sigma/2})`$. This follows by substituting the two translate indices and solving for w. If v is in an earlier part $`T_j'`$, then $`w\in C_{u_j}(N^\sigma)`$ by another substitution. Hence the total omitted score is $`O(\varepsilon)`$ when the ordinary labels are in different parts, $`O(\beta_J+\varepsilon)`$ when both are in the tail, by the pair cap applied to these two positions. Send $`\delta,\varepsilon`$ to zero.
