# Partitions and two-role exclusions

[Results](README.md) · [Blocks](blocks.md) · [Triangle obstruction](obstruction.md)

## 1. Partition statement

Keep the assumptions of [§2](README.md#2-scores-on-triples) on marks, scores and polynomially bounded lists, without any further restriction on $`D(\mathbf v)`$. Consider any union $`\mathcal U`$ of subpower many disjoint products. Suppose a product measure $`\pi`$ on label triples uses masses at least $`m_{i,v}`$, and

```math
\mathbb E_t\sum_{\mathbf v\in\mathcal U}\operatorname{score}(\mathbf v;t)
  >\pi(\mathcal U)+\epsilon_0
\tag{17}
```

for fixed $`\epsilon_0>0`$. Passing to a subsequence, we can retain such an excess with $`\epsilon_0/2`$ on a subfamily $`\mathcal U'\subseteq\mathcal U`$ consisting of subpower many disjoint products satisfying conditions O or G in [Blocks §1](blocks.md#1-the-estimate-for-exact-blocks).

Use the splitting proof of [Plane Scores](../plane-scores/parts.md). We give details because O uses the exclusion on **two** specified roles and G requires the grid role on each product. All deletions are on the original scores. Deleting $`O(\delta N)`$ labels or $`O(\delta N^2)`$ pairs costs $`O_R(\delta)`$ by the cap and the pair probability in [Blocks §2](blocks.md#2-displacements). The constants in these costs are independent of a sufficiently small fixed $`\delta`$.

## 2. Grids and matched boxes

On subsequences split each list into a part covered by $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$ and an ordinary part, up to $`\delta N`$ deletions. Use [the maximal limiting mass argument](../plane-scores/parts.md#1-two-ordinary-roles): maximize the limiting proportion relative to $`N`$ in such unions and remove additional large pieces greedily at small fixed exponent.

The greedy removals at exponent $`\kappa`$ use $`O(N^\kappa)`$ grids of length $`N^{1+\kappa}`$, and deleting more than $`\delta N`$ this way at arbitrarily small exponents would contradict maximality by diagonalization. All splits are intersected with the original products.

Assign covered labels individually to their grids. For products with at least two covered positions [Two Grids](../two-grids/README.md#1-the-estimate) bounds the total by the corresponding $`\pi`$-mass plus $`o(1)`$. This uses (3), polynomial height and the original caps and uniform integrability. In each remaining case there are two ordinary lists $`X,Y`$ and one list $`Z`$ which is ordinary or covered. We work on the whole $`Z`$ at once in either case. The number of cases is bounded independently of $`\delta`$.

For $`u=(u_1,u_2)\in\mathbb Z^2`$ and $`1\le M_1\le M_2`$ integral put

```math
\mathcal B[T]=\{u_1 x_1+u_2 x_2:\ x\in\mathbb Q^2,\
\operatorname{den}(x)\le T,\ |x_i|\le T M_i\},
```

where $`\operatorname{den}(x)`$ is the common denominator in lowest terms. Consider boxes of volume $`(2M_1+1)(2M_2+1)\le N^{1+o(1)}`$ and $`N^{1-o(1)}`$ ordinary labels assigned in $`\mathcal B[T_0]`$ with $`T_0=N^{o(1)}`$.

By [the matching implication (4)](../plane-scores/parts.md#2-matching-one-assigned-role), if a centered integral progression of volume $`\le N^{1+o(1)}`$ and rank at most two carries $`N^{1-o(1)}`$ of the assigned labels, its entire image lies in $`\mathcal B[N^{o(1)}]`$.

Thus if another role is outside $`\mathcal B[N^\gamma]`$ for some fixed $`\gamma>0`$, the assigned and outside roles have **pair** plane exclusion at some fixed exponent. It is uniform over a subpower family with uniform bounds, by contradiction taking a single offending configuration at exponents decreasing to zero.

For ordinary $`Z`$, take this pair in positions 2 and 3 to get O. For covered $`Z`$, take $`Z`$ in position 3 and subdivide by its assigned grids. We have two ordinary roles and the exclusion on the pair implies the common three-role exclusion, giving G even if the excluded pair consists of $`X,Y`$.

## 3. Applying the matching implication

Follow [Plane Scores, Parts §§3–4](../plane-scores/parts.md#3-large-parts-of-y). Extract successive large parts of $`Y`$ on single boxes with subpower enlargement, maximizing limiting mass as above until the remaining supremum is at most $`\delta`$. These are boundedly many assignments at fixed $`\delta`$. For the remainder $`Y_0`$, some fixed $`\gamma_0>0`$ gives

```math
\sup_{\operatorname{vol}\mathcal B\le N^{1+\gamma_0}}
|Y_0\cap\mathcal B[N^{\gamma_0}]|\le 2\delta N
```

eventually by diagonalization.

For each large part split $`X`$ and $`Z`$ into labels in a subpower enlargement of its box and labels outside a fixed power enlargement, up to $`\delta N`$ intermediate labels in each split. This uses the same maximality with the box fixed. Charge these intermediate labels only against the current part of $`Y`$, so that $`O(\delta N^2)`$ pairs in total are charged. With either partner outside, apply §2. When both are inside, [Plane Scores, Proposition 2](../plane-scores/README.md#1-result) bounds the expected score by the corresponding $`\pi`$-mass plus $`o(1)`$. Indeed one subpower enlargement contains all three lists, with polynomial step bounds and positive-power primitive scale as checked in [Parts §2](../plane-scores/parts.md#2-matching-one-assigned-role).

At least one list still has additive energy $`o(N^3)`$ by restriction, and all the intersections with the original products on this part are handled together. There are finitely many uses of this bound for fixed $`\delta`$.

For $`Y_0`$, split $`X`$ up to $`\delta N`$ deletions into subpower many disjoint assigned parts on centered integral progressions of volume $`N^{1+o(1)}`$ and a remainder with a fixed plane exclusion even on this one role. This is the maximal limiting mass on unions of progressions, keeping only assignments of size $`N^{1-o(1)}`$ (discard sizes below $`N/(m\log N)`$ for $`m`$ assigned parts). The remainder directly gives O or G. For each assigned part in its box $`\mathcal B`$ omit pairs with $`Y_0`$ inside $`\mathcal B[N^{\gamma_0}]`$, in total $`O(\delta N^2)`$ pairs by the displayed bound. On the rest apply §2 with $`Y_0`$ as outside role.

This proves the partition statement by choosing $`\delta`$ small compared with $`\epsilon_0`$. Only a subpower number of products has been used, and all fixed exponents may be decreased to a common positive one.

## 4. Proof of Theorem 2

If (4) in the [statement](README.md#2-scores-on-triples) fails, apply §1 with the product measure of the given marked masses. On $`\mathcal U'`$ the bound on $`D(\mathbf v)`$ persists. Use [Blocks §1](blocks.md#1-the-estimate-for-exact-blocks) including its preliminary cuts, followed by Proposition 3. The product upper bound summed over the disjoint blocks and removed products costs at most $`\pi(\mathcal U')+O_R(\Delta)+o(1)`$ by the summed single-mass estimate there. Taking $`\Delta`$ small contradicts the retained excess.
