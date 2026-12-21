# The local inequality

[Main results and proof index](README.md)

We prove the local hypothesis of [Descent §1](descent.md#1-three-excesses) in each of its three problems. Use [Parts](parts.md) at arbitrarily small fixed $`\varepsilon>0`$ on any subsequence, passing to further subsequences as needed. Take limits for the finitely many means and excesses in use. All implicit constants in the final $`O(\varepsilon)`$ estimates depend only on the original fixed bounds.

The total cost of all products meeting a deleted label is $`O(\varepsilon)+o(1)`$ by the pair caps and the distinct-center probability bound on each pair involving that label. Reelect in W after these deletions. The means and the excess comparisons change at most $`O(\varepsilon)+o(1)`$ in the upper-bound direction, by the argument of [Descent §2](descent.md#2-splitting-off-a-small-outside-portion). Keep this election on the remaining products, with their original intervals. The rest of the proof compares scores on disjoint ordered label products to products of the three respective means using **winning** fractions at all winner positions.

Each fixed class $`A_i`$ has the child $`T_i`$ of [Classes (5)](classes.md#2-maximal-classes-and-common-divisors). These children are disjoint and have exactly the bounds (3) of Descent. Their number is finite. We may allow the positive part of each child's limiting excess in our total upper bound. We include a child in the mixed problem even if it lacks a tested role, in which case its score is zero.

## 1. Products with grid positions

In products with at least two positions in one $`A_i`$, use [Class moments](class-moments.md). Every such product except $`T_i^3`$ has the comparison with the winning means, after splitting off $`T_i`$ and the diffuse part within that class. The exceptions on $`T_i^3`$ will be handled in §4. Here and below powers of a part in a product mean that the indicated positions come from that part, respecting the respective role sublists.

In every other case all cross comparisons are separated in measure by Parts. For a prescribed tolerance $`\delta>0`$ impose the lower height bound $`NP^\lambda`$ for some sufficiently small fixed $`\lambda>0`$ by omitting at most $`\delta N^2`$ pairs per comparison. This is possible by diagonalization, and costs $`O(\delta)`$ per comparison by the cap. We allow a further $`o(1)`$ throughout. We send $`\delta\downarrow0`$ at the fixed finite decomposition, with further parameters chosen after $`\delta`$.

Take products involving at least one fixed class $`A_i`$ or the separated grid list B. Split into their grid pieces. On B use [the translate omissions](parts.md#1-a-separated-grid-list-and-ordinary-labels) against all ordinary partners, at the same tolerance. A product of grid pieces with two steps of height $`\le P^{\lambda/2}`$ carries no score after the pair cut, since the indices have size $`NP^{o(1)}`$ and the denominators are subpower. Omit these products. Against fixed classes split the ordinary positions according to alignment or the complementary translate exclusion as in Parts §1.

If all ordinary and grid pairings have the translate exclusions, apply [Exterior case 3](exterior.md#1-the-configurations). Otherwise one ordinary role is aligned with a fixed class in the product. The other role can be an unaligned ordinary list or a grid position with translate exclusion against the aligned list, by the mutual separation of the fixed steps and the omission on B. Apply the first two alternatives of Exterior case 4 in these cases. The only remaining products with a grid role have one $`A_i`$ and two ordinary roles from its aligned list $`L_i`$. On all product restrictions the mean products add to at most the original ones by disjointness. Sending $`\delta`$ to zero gives the desired comparison outside the cases left over.

## 2. Two aligned lists and their axis

Fix i. Partition the ordinary labels of $`L_i`$ into its retained $`W_{ij}`$ and the remainder $`R_{iJ_i}`$ of [Parts §2](parts.md#2-planes-at-each-fixed-step). Consider two ordinary positions in different such parts, or both in the remainder, with the third position from $`A_i`$. Use the height cut of §1. At a fixed tolerance $`\delta>0`$ take $`\sigma`$ from Parts (1), and split both positions by their translates at step $`b_i`$. Use the last alternative of Exterior case 4 with $`\rho<\sigma/5`$ on products where its forbidden equation has no solution.

If that equation has a solution, then for each numerator v on the first translate every numerator on the second belongs to $`C_v(P^{\sigma/2})`$, by substituting the two translate indices and solving for the second numerator. Take the earlier ordinary part first. If it is $`W_{ij}`$, a further substitution puts each partner in $`C_{u_{ij}}(P^\sigma)`$. Thus by Parts (1) the total cost of these partner pairs is $`O(\delta)`$ in upper limit. If both are in the remainder, use the second line of Parts (1) to bound their score by $`O(\beta_{iJ_i}+\delta)`$. The bound uses only the pair cap and distinct-center probability. Send $`\delta\downarrow0`$ at fixed truncations. The remainder errors have total $`O(\varepsilon)`$ over all i since $`\sum_i\beta_{iJ_i}\le\varepsilon`$. There are only three placements of the class and the constants depend only on the initial bounds. This leaves the products

```math
W_{ij},W_{ij},A_i \tag{1}
```

and their permutations.

## 3. Ordinary products

Use the ordered list of retained ordinary parts $`W_{ij},W_j'`$ and the final remainder R of [Parts §§2–3](parts.md#2-planes-at-each-fixed-step). Each retained part is assigned to a rational enlargement of a rank-two box of volume $`NP^{o(1)}`$ in numerator coordinates. Its box with any subpower enlargement meets the union of later ordinary parts in $`o(N)`$ labels.

For a product using at least two parts, prescribe the earliest retained box and a second position from a later part. This costs at most the winning product plus $`o(1)`$. To prove it, impose the height cut as in §1. At tolerance $`\delta>0`$ choose $`\rho>0`$ so the later list meets the prescribed box enlarged by $`P^{2\rho}`$ in at most $`\delta N`$ labels, by diagonalization. Choose a sufficiently small $`\epsilon>0`$ after $`\rho`$ for [Exterior case 2](exterior.md#1-the-configurations) with additional error $`\delta`$, requiring also $`\epsilon<\rho`$ and $`\epsilon`$ smaller than the ordinary grid gap. Greedily split the later list into pieces of size at least $`NP^{-\epsilon}`$ in centered boxes of volume $`\le NP^\epsilon`$, until no such piece remains. There are $`O(P^\epsilon)`$ of them. All have rank two by ordinary exclusion. Apply Exterior case 1 on the whole remainder and Exterior case 2 on all incompatible pieces in aggregate. Every piece compatible at distortion $`P^\rho`$ is contained in the prescribed enlargement, so costs at most $`O(\delta)`$ in total by the pair cap. Send $`\delta`$ to zero.

For the product entirely on R the comparison holds with extra $`O(\beta)`$ in the upper limit, with $`\beta\le\varepsilon`$ as in Parts. Indeed split both first positions in this manner, now using $`2\rho<\sigma`$ from Parts (2). Use Exterior case 1 first on the whole product with the first remainder and then with the second remainder on the portion left. Apply case 2 on incompatible pieces. For each first label every compatible partner lies in its assigned box enlarged by $`P^{2\rho}`$, so all such partners number at most $`(\beta+\delta)N`$. The cap on this pair gives the result. As before all designated restrictions are disjoint and mean products add. The remaining products are the cubes

```math
W_{ij}^3,\qquad (W_j')^3. \tag{2}
```

## 4. Completing the three bounds

For the mixed problem all products (1)–(2) have the winning product upper bound by [Planes (3)](planes.md#1-data-and-conclusions). On a cube both winning lists are shifted. In (1) if the raw observed list is on the axis, both winning lists are shifted again. Otherwise a winning list is on the axis and satisfies Descent (1), while the other winner and the observed selection are shifted. Every test uses the inherited containing election. The selected observed role on a fixed product can be assumed to have positive limiting size divided by N since otherwise the cap suffices. The affine lift in Planes then applies. On each exceptional child product $`T_i^3`$ use the child problem directly with internal election, since surviving scores are admissible under it. Its winning means differ from the corresponding global means by $`o(1)`$ by Class moments. Thus this product costs at most the global product plus the positive part of the child excess in the limit. Summing all the bounds proves

```math
\limsup E\le O(\varepsilon)+
  \sum_i\max(0,\limsup E_i). \tag{3}
```

For the first centered problem replace all winning means by raw means at the same radius. On (1)–(2) use [Planes (2)](planes.md#1-data-and-conclusions), with at least two shifted positions. For child products use the child excess with raw means. The sum of surviving original scores there is dominated by the internal capped expression by the monotonicity argument of Descent §2. This again gives (3).

Finally in the second centered problem first sum the winning products, giving $`m^3`$ with m the limiting winning mean of the current list. Use [Restoration §5](restoration.md#5-combining-the-corrections). Its axes are the entire fixed W classes $`A_i`$ with children $`T_i`$, and the corresponding shifted parts are $`W_{ij}`$. All the hypotheses hold by [Parts §§2–4](parts.md#2-planes-at-each-fixed-step), including the election comparisons. The cubes of $`W_j'`$ use [Restoration (1)](restoration.md#1-one-plane) with empty axis. B and R already have the winning product bounds with the stated errors. Each child cube is dominated by its internal capped expression as before. Thus above $`m^3`$ the total cost, apart from the positive child excesses and the stated errors, is at most $`F(m,w-m)`$ where w is the limiting raw mean. Since $`m^3+F(m,w-m)=B(m,w)`$ of Descent, this proves (3) also in this problem.

Taking $`\varepsilon`$ small enough proves the local hypothesis for any prescribed tolerance. The changes of common step gave (3) of Descent with the same original denominator bound, so the descent proposition applies to all three excesses.
