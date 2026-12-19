# Aggregation when pairs of near-linear height are negligible

[Main results and proof index](README.md)

Call a sequence of lists W **separated in measure** if for every $`J_N=N^{1+o(1)}`$,

```math
\#\{(v,w)\in W^2:H(v,w)\le J_N\}=o(N^2),\qquad
H(v,w)=\max(v,w)/(v,w).
```

All lists have $`O(N)`$ distinct positive integers bounded by $`N^{4/3+o(1)}`$.

## 1. Statement

The three assertions of [Aggregation §1](../near-linear-grid/aggregation.md#1-statements) hold with its grid exclusion on W and on any selected structural labels S replaced by separation in measure. We retain sparsity of W, all other hypotheses and the original containing elections where applicable. The full structural window P in the third assertion has **no** separation requirement.

## 2. Separating grid pieces from other labels

First observe that separation in measure on W implies, against an arbitrary list P of polynomial height and size $`O(N)`$,

```math
\#\{(v,z)\in W\times P:H(v,z)\le J_N\}=o(N^2) \tag{1}
```

for every $`J_N`$ as above. Use [the maximal-part decomposition](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations) on $`W\cup P`$. In each fixed extracted part the W labels number $`o(N)`$, since all pairs there satisfy the bound with a suitable near-linear threshold. The cross terms to later parts are negligible and the remaining pairs can be made arbitrarily few as a fraction by extracting enough parts. This proves (1) along a further subsequence of every subsequence, as needed.

For any list, along a subsequence split off a set G partitioned into $`N^{o(1)}`$ grid pieces of lengths $`\le N^{1+o(1)}`$ so as to maximize its limiting size divided by N over all subsequences with such choices. This is possible by diagonalization, taking both subpower exponents to zero. For each $`\varepsilon>0`$ the remainder admits a fixed grid exclusion after deleting at most $`\varepsilon N`$ labels. Indeed for each fixed small $`\kappa>0`$ greedily remove disjoint sets of size at least $`N^{1-\kappa}`$ lying in grids of length $`N^{1+\kappa}`$. If for every such $`\kappa`$ a removal of more than $`\varepsilon N`$ labels succeeds infinitely often, let $`\kappa\to0`$ slowly on a subsequence. There are only $`O(N^\kappa)`$ new pieces and maximality fails. For a suitable $`\kappa`$ the greedy procedure therefore ends within the allowance. Denote the resulting ordinary set by O and the deletion by E.

Suppose G comes from a list separated in measure, with assigned steps a. For any fixed $`\varepsilon>0`$ one can choose $`0<\theta<.01`$ so that for **every** positive integer b the total number of assigned labels with $`H(a,b)\le N^\theta`$ is at most $`\varepsilon N`$ eventually. Otherwise along a subsequence take $`\theta\to0`$ retaining more than that number. Any two corresponding steps satisfy $`H(a,a')\le N^{2\theta}`$, hence the assigned labels there have mutual heights $`N^{1+o(1)}`$ or smaller, a contradiction.

Given an arbitrary partner list U, omit the following pairs of labels with the assigned pieces of such a G. Take a fixed $`0<\rho<\theta/10`$. For each step a, let $`D_a\subset U`$ be the union of all intersections of U with translates of $`a[-N^{1+\rho},N^{1+\rho}]`$ containing at least $`N^{1-\rho}`$ labels of U. Omit in the product with a all partners from $`D_a`$. The remaining partner labels obey the translate exclusion in [Exterior §1](exterior.md#1-exterior-estimate), even after taking their union over additional restrictions.

The number of omitted pairs is at most $`\varepsilon N |U|+o(N^2)`$. Indeed each $`D_a`$ lies in $`O(N^\rho)`$ translates with three times the radius by taking a maximal disjoint family of the qualifying progressions. Two enlarged translates for $`a,b`$ meet in $`O(1+N^{1+\rho}/H(a,b))`$ labels, by the spacing $`\operatorname{lcm}(a,b)`$. Therefore the intersections $`D_a\cap D_b`$ over steps with $`H(a,b)>N^\theta`$ contain at most $`O(N^{1+3\rho-\theta+o(1)})=o(N)`$ labels in total. For each remaining label its offending steps have pairwise heights at most $`N^\theta`$, so their assigned labels number at most $`\varepsilon N`$.

## 3. Applications of the exterior estimate

Use the split $`W=G\sqcup O\sqcup E`$ of §2. At the fixed $`\varepsilon`$ all products involving E cost $`O(\varepsilon)`$ in total expected score by the fixed pair cap and the distinct-center bound. The following conclusions apply to any fixed sublists with the masks, intervals and caps of Exterior. In every case the error at fixed $`\varepsilon`$ is $`O(\varepsilon)+o(1)`$ where the first constant depends only on the fixed size, interval and cap bounds.

* In triples from W with at least one position from G and the others from G or O the expected total score is bounded by the sum of the corresponding products of means, with the indicated error.
* The same holds with the third role from **any sublist** of one fixed progression window P when at least one W role is from G and the other from G or O.

To prove these claims, use (1) at every cross-pair, since each pair contains a W label. Choose a fixed $`\lambda>0`$ sufficiently small that at most $`\varepsilon N^2`$ pairs in each comparison violate Exterior (1) eventually, by diagonalization. Set their scores to zero. In the second case split the third role into its own grid and ordinary sets with deletion at most $`\varepsilon N`$ by §2, using only the original sublist in this split.

Separate each role by type. For each tuple of grid pieces omit the product when any two assigned steps have height below $`N^\rho`$, decreasing $`\rho`$ also below $`\lambda/2`$. No remaining positive score occurs in omitted products since the two labels would violate the preceding height cut. On ordinary partners apply the omission of §2 to every W grid role. This costs $`O(\varepsilon)+o(1)`$ in total by the pair cap as before. In the first case this fulfills all hypotheses of Exterior. In the second case it gives the required hypotheses of [the progression version](exterior.md#5-the-version-with-a-progression), choosing one W grid role and any one ordinary role when needed. For this application the original progression contains the entire third sublist, and all labels in the sublist retain their original masks. The resulting products of means add to at most the corresponding products before the pair omissions.

## 4. Observed labels and the ordinary positions

For the mixed assertion it remains to treat both W positions from O. Use the original [Aggregation (3)](../near-linear-grid/aggregation.md#1-statements) on O with inherited masks. For a full window P this already suffices. We show that any selected structural labels $`S\subseteq P`$ separated in measure admit an ordinary grid exclusion after deleting at most $`2\varepsilon N`$ of them.

Indeed split S by §2. Its G portion must have $`o(N)`$ labels. Otherwise keep, along a subsequence, a positive fraction in pieces each containing $`N^{1-o(1)}`$ labels, by the subpower count of pieces. Use one common containing box of indices for the presentation window, writing its layer as

```math
v_0+\sum_{i=1}^d b_i j_i,\qquad |j_i|\le C L_i.
```

As in [Windows](../centered-rank-two/windows.md) the product of lengths is $`O(N)`$ with fixed dimension. Pass to a further subsequence on which the exponents of the lengths converge. Let I comprise the positive limiting exponents. In particular all remaining lengths together cost a subpower.

Fix one retained step a. For each $`i\in I`$ there is a fiber in direction i with $`L_i N^{-o(1)}`$ selected points of that piece, by counting the other indices. Two selected indices there differ by some $`q_i=N^{o(1)}`$, $`q_i>0`$, hence $`q_i b_i`$ is a multiple of a. Using the two extreme selected indices gives $`|b_i| L_i\le a N^{1+o(1)}`$. Consequently the **same** set

```math
D=\left\{\sum_{i\in I} b_i j_i: |j_i|\le 2 C L_i\right\}
```

lies on multiples of $`a/(a,\prod_{i\in I}q_i)`$ with indices of magnitude at most $`N^{1+o(1)}`$. Its size is at least $`N^{1-o(1)}`$, by taking differences from a fixed point on a slice with the remaining indices fixed and that many distinct selected labels. These estimates are uniform over all retained steps.

For any two such steps apply the spacing bound of §2 to the two grids containing D. Their step ratio has subpower reduced height, hence so does the ratio of the original assigned steps. All the retained labels therefore have mutual heights at most $`N^{1+o(1)}`$, a contradiction. This argument permits a sign restriction, since it only needs the selected labels.

Apply the original Aggregation (3) with this grid-excluded subset in place of S. Changing at most $`2\varepsilon N`$ labels in the third role costs $`O(\varepsilon)`$ in scores and means by the same pair bound. For complements we keep the common interval of the full-window role. Adding the second estimate of §3 and sending $`\varepsilon`$ to zero proves the mixed assertion.

## 5. The centered bounds

For a count X of winners, denote the capped falling factorial by

```math
F_k(X)=(X)_2\min((X-2)_+,k).
```

This is the sum of pair-capped scores $`\min(1,k/(X-2))`$ at $`X\ge3`$ over ordered triples of distinct winners. Fix the split of §2 for W. The first estimate of §3 applies to products meeting G and avoiding E. For products inside O the score sum is at most $`F_k(X_O)`$, where $`X_O`$ counts the winners from O with the same masks. Thus for radius $`1/(qN)`$ use [Aggregation (1)](../near-linear-grid/aggregation.md#1-statements) on O, and bound every other product of means by the raw product. This gives the desired assertion (1) after taking $`\varepsilon`$ to zero.

For radius $`1/N`$ and the election inside W let $`m,w`$ have the meaning in Aggregation (2), with $`m\ge1`$. At fixed $`\varepsilon`$ pass to limits $`m_O,w_O`$ of the corresponding global winner and raw means from O. Let $`m'_O`$ be the limiting **internal** winner mean on O, passing to a further subsequence. Then

```math
0\le m'_O-m_O\le 2\varepsilon.
```

Indeed an internal winner lost to E at its rational center gives a hit in E. Distinct lost winners use distinct such hits, costing at most $`2\varepsilon`$ in expectation. For a loss to a smaller grid competitor write the competitor divided by the label v in lowest terms $`a/b`$. As in [Aggregation §2](../near-linear-grid/aggregation.md#2-taking-the-large-planar-parts), $`b\mid v`$ and $`b`$ divides the numerator at v. For $`b>D_N`$ sufficiently large subpower the cost is $`o(1)`$ by the divisor bound on v. Else $`a<b\le D_N`$. All possible such v lie in the union of subpower many grids of lengths $`N^{1+o(1)}`$, one for each assigned grid step and pair $`a,b`$. The ordinary exclusion makes their number $`o(N)`$.

The score sum from O alone is bounded by the same capped factorial on its internal count, by monotonicity. Thus by the original Aggregation (1)–(2) it costs at most

```math
w_O^3-6(m'_O-1)_+(w_O-m'_O)
  \le w_O^3-6(m_O-1)_+(w_O-m_O)+O(\varepsilon)
```

in the upper limit. Use §3 on every product meeting G and avoiding E, retaining its winner means. The upper bound after summation is consequently

```math
m^3+w_O^3-m_O^3-6(m_O-1)_+(w_O-m_O)+O(\varepsilon).
```

For $`x,r\ge0`$ the expression

```math
(x+r)^3-x^3-6(x-1)_+r
  =r(3x^2-6(x-1)_++3xr+r^2)
```

is nondecreasing in each variable. Apply this with $`x=m_O\le m`$, $`r=w_O-m_O\le w-m`$, then let $`\varepsilon`$ tend to zero. This proves Aggregation (2) and finishes all three assertions.
