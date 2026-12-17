# The induction from four colors

[Main results and proof index](README.md)

We complete [Theorem 1](README.md#1-the-count-in-any-translate) in rank three. We have proved the count through [four colors](four.md). Let $`m\ge5`$, assume the theorem for $`m-1`$ simultaneously at all cyclic orders and take $`q\ge m`$. Suppose a translate with $`L>m+2`$ under the subspace caps has fewer than $`m`$ colors. Shrink each column to its primitive step with the same weight and fixed box center. This preserves the caps and the failure of the count.

By [the shift argument](labels.md#4-removing-one-segment), every segment of cost at most one giving an integral step must have color zero. We will choose such a segment and project along it. First we restrict the possible obstructions in the projection.

## 1. At most one exceptional plane

Consider any choice of primitive step $`e`$ of cost at most one after [absorbing all original mass on its line](segments.md#5-inserting-a-primitive-segment). Project the residual list along $`e`$. The projected lattice has rank two and inherits the onto character to $`C_q`$. The projected mass exceeds $`m+1`$, every line has mass at most two and every projected site lifts to the original open image. Consequently the [planar criterion](planar.md#2-a-larger-line-cap) gives a line of mass above one with zero character on its lattice and transverse width at most $`m`$.

Let $`P`$ be its preimage, a plane through $`e`$, with primitive integral normal $`h`$. The character vanishes on $`P\cap\Gamma`$, so $`\chi`$ is a unit multiple of $`h`$ modulo $`q`$. For this plane write

```math
a_P=\lambda(P),\qquad X_P=\sum_{|h(v_i)|\ge2}\lambda_i,\qquad
U_P=\sum_{|h(v_i)|=1}\lambda_i
```

for the **original** weights before removing the segment. Necessarily

```math
a_P>1,\qquad X_P<a_P. \tag{1}
```

Indeed the residual off-plane mass exceeds $`m+1-a_P`$. The width is at least this mass plus $`X_P-1`$ since at most one unit of weight has been removed. The width bound $`m`$ gives (1).

There is at most one plane with zero character on its lattice satisfying (1). For any such plane

```math
U_P=L-a_P-X_P>L-2a_P>3.
```

Suppose two distinct planes $`P,P'`$ qualify, and take their primitive normals $`h,h'`$. These are proportional by a unit modulo $`q`$. Unless that unit is $`\pm1`$, all the mass $`U_P`$ is counted by $`X_{P'}<2`$. We may therefore orient the normals to agree modulo $`q`$.

The columns with $`|h|=1`$ and those with $`|h'|=1`$ all lie outside both planes, because the normals agree modulo $`q`$. Thus the overlap of these two sets has weight at least

```math
\begin{aligned}
  U_P+U_{P'}-\big(L-a_P-a_{P'}+\lambda(P\cap P')\big)
  &= L-X_P-X_{P'}-\lambda(P\cap P')\\
  &>2,
\end{aligned}
```

using $`L>m+2\ge7`$ and the line cap on the intersection. Yet this overlap lies on the plane $`h=h'`$ since $`q>2`$, contradicting the plane cap.

## 2. The mass at height one

For any plane satisfying the conditions of Section 1 we have $`U_P\le4`$. Suppose otherwise. Orient the columns of absolute height one to height one, calling the resulting columns $`w_i`$. In the affine plane $`h=1`$ consider the compact convex set

```math
B=\left\{\sum_i t_i w_i:\ 0\le t_i\le\lambda_i,\quad \sum_i t_i=1\right\}.
```

A lattice site of $`B`$ would have cost at most one and nonzero character. Thus $`B`$ misses the lattice.

Let $`W`$ be all lattice sites in the convex hull of the $`w_i`$. Separate $`B`$ from each of these finitely many points by an open half-plane. As in [the slab argument](segments.md#1-separating-slabs), discard redundant inequalities and enlarge the others so that each remaining boundary has a witness in $`W`$ strictly inside all the other half-planes. There are at most four witnesses. Otherwise two have the same parity in the affine plane lattice and their midpoint lies in $`W`$ strictly inside every half-plane.

Each half-plane excludes columns of total weight below one, since otherwise a convex combination using one unit of such weight belongs to $`B`$ and violates the inequality. As every $`w_i`$ lies in $`W`$, all are excluded. This contradicts $`U_P>4`$, as claimed.

## 3. Choosing the segment

If the unique plane of Section 1 exists, then

```math
X_P=L-a_P-U_P>m+2-2-4=m-4\ge1.
```

Temporarily reserve one unit of weight among columns of absolute height at least two for this plane. If there is no such plane, reserve nothing. The available total exceeds six. The caps persist, so the [segment lemma](segments.md#2-seven-witnesses-in-rank-three) supplies a nonzero integral step of cost at most one. Scale it down to a primitive step $`e`$, restore the reserved capacities and absorb all the original mass along the line of $`e`$ as before.

Failure in projection would give a plane satisfying (1) and containing $`e`$. This must be the unique plane for which we made the reservation. Absorption along $`e`$ did not increase any off-plane usage, so the reserved unit of high columns survives. The residual width in $`h`$ therefore exceeds

```math
m+1-a_P+1\ge m,
```

contrary to the planar obstruction. This completes the induction.
