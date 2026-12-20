# Splitting the lists

[Theorem 1](README.md#1-result) · [Proposition 2](plane.md)

The argument uses only one assigned position at each step. All extractions are along subsequences. To prove the upper bound we can start on a putative subsequence of positive excess. We can tolerate $`O(\delta N)`$ label deletions and $`O(\delta N^2)`$ pair deletions, with constants independent of $`\delta>0`$. Indeed each specified pair of labels contributes $`O_R(N^{-2})`$ by the pair cap and the distinct-center bound in [Exterior Scores](../exterior-scores/normals.md#1-a-pair). We always estimate the remaining part of the original scores. Because the products are disjoint the cost of each deletion is paid just once. Every new partition below is intersected with the original products.

## 1. Two ordinary roles

A grid is $`b[1,M]`$ for a positive integer step $`b`$ and integer indices. Call a list ordinary if for some fixed $`\kappa>0`$ every grid of length $`N^{1+\kappa}`$ meets the list in fewer than $`N^{1-\kappa}`$ labels.

Split each role into a part covered by $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$ and an ordinary part, up to $`\delta N`$ deletions. Here is the diagonal argument, also used below. Maximize the limiting proportion relative to $`N`$ on such unions over all further subsequences. A supremum is attained by taking successively smaller fixed exponents on the number and lengths of the grids, and selecting indices with proportions approaching the supremum. On the remainder at small fixed exponent $`\kappa`$, successively remove at least $`N^{1-\kappa}`$ labels on one grid of length $`N^{1+\kappa}`$ as long as possible. This uses $`O(N^\kappa)`$ grids. If for every sufficiently small $`\kappa`$ more than $`\delta N`$ labels were removed infinitely often, diagonalizing with $`\kappa\downarrow0`$ would contradict maximality.

Assign the covered labels individually to their grids. On all products with at least two such positions apply [Two Grids](../two-grids/README.md#1-the-estimate), retaining the original disjoint products as well. There are still only subpower many. The sum of scores on these products is dominated by the original uniformly integrable sum. It remains to treat a bounded number of cases with two ordinary lists $`X,Y`$ and an arbitrary third list $`Z`$, by relabeling. At least one of the three lists continues to satisfy the sparse energy hypothesis.

## 2. Matching one assigned role

For integer steps $`u=(u_1,u_2)`$ and integral lengths $`1\le M_1\le M_2`$, use

```math
\mathcal B[T]=\{u x:\ x\in\mathbb Q^2,\
\operatorname{den}(x)\le T,\ |x_i|\le T M_i\}.
```

We refer to $`\mathcal B`$ as the box and $`(2M_1+1)(2M_2+1)`$ as its volume. We consider boxes of volume at most $`N^{1+o(1)}`$ having at least $`N^{1-o(1)}`$ distinct ordinary labels in $`\mathcal B[T_0]`$ for some $`T_0=N^{o(1)}`$. In fact the volume must be $`N^{1+o(1)}`$ by counting rows. Neither step is zero, since otherwise for each row denominator the positive integer values lie on a grid of length $`N^{1+o(1)}`$. The primitive length bounds required in Proposition 2 hold on any subpower enlargement carrying these labels. Indeed the ordinary labels contain a pair of independent rows since a single line, after fixing the denominator, puts its values on one such grid. Cramer's rule gives polynomial bounds on the steps from two independent rows. If $`\max |u_i| M_i/(N\gcd(u_1,u_2))\le N^{\kappa/2}`$, then at each fixed row denominator all the labels would again lie on a forbidden grid.
For example on denominator $`d`$ the grid can use step $`g/(g,d)`$ with $`g=(u_1,u_2)`$, since clearing the denominator gives multiples of $`g`$. Thus (3) holds for some fixed $`\rho>0`$ on enlarging the lengths by subpower factors and reflecting the signs of the steps.

We need the following implication. Let $`U`$ be any subset of an ordinary list lying in $`\mathcal B[T_0]`$. Suppose a centered integral progression $`\mathcal C`$ of rank at most two, of volume $`\le N^{1+o(1)}`$, has $`N^{1-o(1)}`$ distinct values in $`U`$. Then

```math
\mathcal C\subset\mathcal B[T_1]
  \quad\text{for some }T_1=N^{o(1)}. \tag{4}
```

This is the single matching argument of [Taller Grid, Boxes §§1–2](../taller-grid/boxes.md#1-three-elementary-observations). Keep one denominator $`d`$ on the matched values, retaining $`N^{1-o(1)}`$ labels. Multiply the steps of $`\mathcal C`$ by $`d`$ and enlarge the integer lengths at $`\mathcal B`$ by $`\lceil T_0^2\rceil`$. Then the match is integral. These scaled labels still obey an ordinary grid exclusion with smaller exponent, since dividing a grid by $`d`$ takes its integer entries into a grid of no greater length. Thus both projections of the matching pairs span, and both boxes are injective after a fixed power enlargement.

For clarity, a kernel vector in the doubled enlarged bounds would force the two steps divided by their gcd to have sizes at most the reversed bounds. This places all positive values on one forbidden grid when the enlargement exponent is small. The same exclusion prevents a one-dimensional projection, whose indices would be integer multiples of a primitive vector with multiplier at most the larger length. The cited argument now gives an invertible rational map from indices in the scaled $`\mathcal C`$ to those in the enlarged $`\mathcal B`$.
Its denominator and its norm relative to the two length pairs are subpower. The equality of the step forms through this map holds everywhere by the span. Divide by $`d`$ to obtain (4).

It follows that products with one role in an assigned $`\mathcal B[T_0]`$ and any other role **outside** $`\mathcal B[N^\gamma]`$ for fixed $`\gamma>0`$ satisfy the common progression exclusion of [Exterior Scores](../exterior-scores/README.md#1-the-estimate) at some fixed exponent. This applies simultaneously to subpower many assignments with uniform subpower bounds. Otherwise one could take exponents decreasing to zero and a single offending product at each stage, contradicting (4). Both ordinary roles retain their grid exclusions.

## 3. Large parts of $`Y`$

Extract successive disjoint parts of $`Y`$ by maximizing the limiting size divided by $`N`$ on **one** box $`\mathcal B[T_0]`$ as in §2, allowing the entire class of boxes of volume $`\le N^{1+o(1)}`$ and $`T_0=N^{o(1)}`$. Use the same diagonal attainment as in §1. Continue whenever the remaining supremum exceeds $`\delta`$, so the number of parts is bounded at fixed $`\delta`$. On the remainder $`Y_0`$ we have for some fixed $`\gamma_0>0`$ eventually

```math
\sup_{\mathcal B\ :\ \operatorname{vol}\mathcal B\le N^{1+\gamma_0}}
|Y_0\cap\mathcal B[N^{\gamma_0}]|\le 2\delta N. \tag{5}
```

Indeed arbitrary failure as $`\gamma_0\downarrow0`$ would contradict the stopping condition.

Consider any one extracted part in its assigned box $`\mathcal B`$. Split each of $`X,Z`$ into a sublist in $`\mathcal B[N^{o(1)}]`$ and a sublist outside $`\mathcal B[N^\gamma]`$ for some fixed small $`\gamma>0`$, apart from at most $`\delta N`$ intermediate labels per split. Use maximal limiting size on subpower enlargements of this specific box and the same decreasing-exponent argument as in (5).

Charge each intermediate label only against the current part of $`Y`$. The number of charged pairs summed over these parts is $`O(\delta N^2)`$ since the parts are disjoint. At an outside label position apply Exterior Scores by (4). When both partners are in the subpower enlargement apply [Proposition 2](README.md#1-result) on the whole assigned part with those two partner lists, using all the intersections with the original products at once. Use the lengths enlarged by the largest of the three subpower factors. The checks of §2 give (3). Only finitely many applications occur at fixed $`\delta`$.

## 4. The remaining products

Now keep $`Y_0`$ and assign boxes to $`X`$. Up to $`\delta N`$ deletions one can split $`X`$ into

* subpower many disjoint parts, each in a centered integral progression of rank two of volume $`\le N^{1+o(1)}`$ with at least $`N^{1-o(1)}`$ assigned labels,
* a part with no progression of rank at most two of volume $`\le N^{1+\kappa'}`$ containing $`N^{1-\kappa'}`$ labels, for some fixed $`\kappa'>0`$.

To see this, maximize the limiting size on a union of subpower many such progressions of volume $`\le N^{1+o(1)}`$, just as in §1 with grids. In the maximizing union assign each label to a progression. If there are $`m`$ progressions, discard the parts with fewer than $`N/(m\log N)`$ labels, at a cost $`o(N)`$. A retained progression cannot have a zero length or step by ordinariness. The asserted exclusion on the remainder after the tolerance follows by the greedy and diagonal argument of §1.

Apply Exterior Scores directly to that remainder with $`Y_0,Z`$. For an assigned part in $`\mathcal B`$ omit the pairs in which the $`Y_0`$ label belongs to $`\mathcal B[N^{\gamma_0}]`$. By (5) the total number of omitted pairs is $`O(\delta N^2)`$ over **all** assigned parts of $`X`$.
On the remaining products the outside condition in §2 holds at $`\gamma_0`$, so apply Exterior Scores simultaneously to these subpower many products.

All product subdivisions are disjoint in label triples. Their bounds in (2) sum to at most the original right side without its error term. The expected loss from omissions is $`O_R(\delta)+o(1)`$ with constants independent of the selected boxes and the extraction exponents. Taking $`\delta`$ arbitrarily small proves the theorem.
