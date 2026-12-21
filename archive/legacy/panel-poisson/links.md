# Rich lines and independent triangles

[Main argument](README.md) · [Petals](petals.md) · [Contractions](growth.md) · [Marked lists](orders.md)

Let $`W`$ be the countable matroid of [Petals](petals.md), with a total preorder of levels and some levels designated frequent. Every tie is at a frequent level and every circuit has a tied minimum. Suppose the following rule holds for the measurable isomorphism-invariant assignments of finite lists used below. The assignments may depend on the order and the frequency flags.

**Finite-list rule.** To each ordered pair $`x,y`$ of different points assign any finite list of points $`z`$ independent with $`x,y`$. If the smaller level of $`x,y`$ is frequent, the list is empty. In all cases the list contains no $`z`$ strictly below both $`x,y`$.

All the rules we need can be specified in advance as a countable collection. Write **old** for points of $`W`$. A line is rich when it contains at least three points.

## 1. Producing a family

Suppose there is an old circuit of size $`k\ge4`$. Choose two points of minimum level in it. For this pair take all completions to old $`k`$-circuits. Each other point of a completion is independent with the pair.

There must be infinitely many pairwise disjoint completions, where disjointness refers to the $`k-2`$ other points. Otherwise a maximal finite disjoint family gives a finite transversal, that is a set meeting every completion. The union of all minimum-size transversals is finite. Indeed for any family of nonempty finite sets with finite transversal number $`h>0`$, choose one set $`F`$. Each minimal-size transversal contains some $`z\in F`$ and after removing $`z`$ gives a minimum-size transversal for the members avoiding $`z`$. Apply induction on $`h`$, taking the empty transversal at zero. This proves finiteness of the union. It is nonempty in our case and can be used as a finite list for the pair, contradicting the rule. The assignment, empty for pairs with no completions or no finite transversal, is measurable by the countable description.

The disjoint completions are independent sets of size $`k-2`$ and have rank $`k-3`$ over the pair. The [extraction](petals.md#1-extraction-from-disjoint-finite-sets) thus gives a family (P4). In particular some active set exists. Let $`b`$ be the minimum active size in the old matroid.

## 2. Two rounds of adding points when $`b\ge3`$

Call an active $`b`$-set good if its smallest level is frequent. There is at least one good set. Indeed by [minimality](petals.md#3-the-minimal-size) there is a family (P4) of size $`b`$. Given any two of its members, their union is a circuit, so at most one member can have infrequent minimum.

If an old pair of frequent smaller level occurs in a good set, it has infinitely many disjoint completions to good sets. The same transversal proof applies, since each good set is independent. Denote the pair by $`L=\{x,y\}`$ and write the good sets as $`L\cup P_i`$, where $`|P_i|=b-2`$. Their complements $`P_i`$ can be taken jointly independent over $`L`$ by minimality of $`b`$.

First adjoin points $`u_i`$ with supports $`L\cup P_i`$ as in [Petals §3](petals.md#3-the-minimal-size), doing this for all good sets simultaneously. Put $`H_i=P_i\cup\{u_i\}`$. Then $`H_i`$ is independent of size $`b-1`$ and $`L\cup H_i`$ is a circuit. Contracting all $`P_i`$, the points $`u_i`$ are nonloops in the closure of $`L`$. Indeed every $`P_j`$ for $`j\ne i`$ remains part of a jointly independent family over $`L\cup P_i`$, which already spans $`u_i`$. Pass to infinitely many parallel $`u_i`$ after contraction, using the closure bound. Exactly as in (P3), the $`H_i`$ then satisfy

```math
r\Big(\bigcup_{i\in J}H_i\Big)=(b-2)|J|+1
```

for every nonempty finite $`J`$. A second application of [the averaging formula](petals.md#2-adding-an-intersection-by-averaging) gives a point with support $`L`$, since each $`L\cup H_i`$ is a circuit. Thus every indicated old pair can be put on a rich line simultaneously in a common extension. This argument used measurability only for the old incidence conditions, not the intermediate choices.

## 3. Passing through a low vertex

Form a graph on old points. Start with the pairs already on rich lines of $`W`$. In the case $`b\ge3`$ include also all pairs considered in §2. At each round add every pair with infinitely many common neighbors in the current graph. Take the union over the successive finite rounds and call two adjacent points linked.

All linked pairs are on rich lines in a common extension with the event law (P1). Indeed suppose the current graph has this property and consider a pair $`x,z`$ whose line still has just two points. For each common neighbor $`y`$, the triple is independent in the old matroid. Choose interior points $`u,v`$ on the lines $`xy,yz`$ in the current extension. Their line lies in the plane of $`x,y,z`$ and contains neither $`x`$ nor $`z`$. As $`y`$ ranges over infinitely many choices the lines $`uv`$ are infinite in number, since any one of them with $`xz`$ specifies a finite plane. The [countable extension of lines](../panel-four/geometry.md#2-the-extension-procedure) therefore makes $`xz`$ rich. Apply the extension simultaneously and proceed, taking the union over rounds. The event law persists on every finite tuple.

If $`x,y,z`$ are different old points and $`xy,yz`$ are linked, then $`xz`$ is linked whenever

```math
\text{the lower of }x,z\text{ is frequent},\qquad\text{or}\qquad
y<x,\quad y<z. \tag{L}
```

To see this, if $`xz`$ were unlinked, at any finite round containing both indicated edges the full set of common neighbors would be finite and all of them would be independent with $`x,z`$ since their old line is short. Use this set as an assignment, taking the empty list in other cases. The finite-list rule excludes either alternative in (L). All of these graph tests concern the old marked matroid alone.

It follows that any finite set with a frequent minimum $`m`$ linked to all its other members consists of pairwise linked points. Indeed for the two ends of a path through $`m`$, either the lower end ties $`m`$ or $`m`$ is strictly below both. In particular every good set of §2 consists of pairwise linked points. Two such finite sets with a shared vertex again have this property on their union. Their minima are linked by (L) through that vertex if necessary, and the lower minimum is then linked to every point of the other set by (L) through its minimum. The same conclusion holds along any finite chain of such sets.

## 4. Disjoint good sets in one component

Assume $`b\ge3`$. Fix a good set and consider all good sets connected to it by finite chains of intersecting good sets. We can find infinitely many disjoint good sets among them. To prove this it suffices to find one avoiding an arbitrary fixed finite set $`D`$.

Start with a pair including a minimum of the fixed good set. By §2 there is a good completion having a point $`z`$ outside $`D`$. In the resulting good set take a pair containing $`z`$ and a minimum, using any other point if $`z`$ itself is a minimum. Again by §2, some good completion supplies another point $`w`$ outside $`D`$ different from $`z`$. Now $`z,w`$ are in a good set. If their smaller level is frequent then §2 supplies a good completion avoiding $`D`$ entirely. Otherwise every minimum of every good set containing $`z,w`$ is strictly below both $`z,w`$. The set of these possible minima must be infinite, since a finite such set could be used in the finite-list rule, the points being independent with $`z,w`$. Choose one outside $`D`$. This minimum and $`z`$ now form a pair to which §2 applies, giving a good set avoiding $`D`$. All the choices stayed in the prescribed component. This proves the claim.

By §3 all the old vertices of these disjoint sets are pairwise linked. By [Petals §3](petals.md#3-the-minimal-size) an infinite subsequence is jointly independent or satisfies (P4). In the first case contract the point of support $`F_i`$ already adjoined in §2 for each selected set $`F_i`$. Each set becomes a circuit of size $`b`$, and these circuits are independent of each other, meaning the rank of any finite union is the sum of their ranks. This follows since the original sets together with their respective added points have additive ranks across the sets. In the second case adjoin the common point from [the averaging formula](petals.md#2-adding-an-intersection-by-averaging) and contract it. It has support $`F_i`$ for every $`i`$, since any two petals form a circuit. The same conclusion now follows from (P4).

For either case restrict to as many of these circuits as desired and contract $`b-3`$ points of each, retaining arbitrarily many triangles of old points independent of one another. Every crossing pair from distinct triangles is still on a rich line. Indeed if an independent pair stays independent in a contraction, any original interior point on its line remains interior. Otherwise one endpoint would belong to the closure of the other. Simplify by identifying parallels and deleting loops.

## 5. When $`b=2`$

By [the quadrangle argument](../panel-four/geometry.md#1-incidence-hypotheses), if $`q=1/a`$ is not a prime power no two disjoint lines of $`W`$ are coplanar. To check the third hypothesis there, for any old pair assign the finite exceptional list of independent old points in the finitely many planes specified by still missing intersections, as in [the application](../panel-four/levels.md#2-averaging-the-order). The first alternative of our finite-list rule suffices. We use this observation only in the present case.

Take a family (P4) of old pairs. All but at most one pair have a frequent minimum since every two form a circuit. Choose one such minimum $`x_i`$ from each of the remaining pairs. These points are jointly independent. Indeed adjoining the other member of the first pair then spans all the pairs by the circuit condition, and (P4) gives the lower bound on the rank. For every two $`x_i,x_j`$ there is an old third point $`y_{ij}`$ on their line. The line joining the opposite points of the circuit is coplanar with it and therefore intersects it, away from the four endpoints.

For disjoint index pairs take the triangles $`x_i,x_j,y_{ij}`$. They have additive ranks by the independence just proved. The $`x_i`$ are already pairwise linked in §3. Each $`y_{ij}`$ has level at least the lower of $`x_i,x_j`$ by the tied-minimum rule for their triangle. Consequently all their vertices are pairwise linked as well, by the union assertion of §3. This gives the same independent triangles with rich crossing lines as in §4.
