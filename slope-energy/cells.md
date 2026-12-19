# Planar cells and a change of anchor

[Main results and proof index](README.md)

Continue the proof of [Theorem 1](README.md#1-the-prescribed-coefficient-theorem) on a subsequence. Put $`H=N^h`$. All subpower losses are uniform. In particular, a discard which saves a fixed power of $`N`$ relative to a lower bound $`N^{d-o(1)}`$ still works with that power sent to zero sufficiently slowly by diagonal choice.

## 1. An integral representation

By [the degree lemma](degrees.md), after restriction to at least $`N^{2+h-o(1)}`$ records we can take $`C`$ fixed by $`x,y`$ and $`B`$ fixed by $`x,z`$. Also fix $`G`$ globally. Indeed if $`n_j`$ counts the elements of $`V_0,V_1`$ divisible by $`j`$, the divisor bound gives $`\sum_j n_j\le N^{1+o(1)}`$. For each $`x,y`$ the degree bound in that lemma is $`N^{h+o(1)}`$. Thus the count with $`n_G<N^{1-\epsilon}`$ is at most

```math
N^{h+o(1)}\sum_{j:n_j<N^{1-\epsilon}} n_j^2
  \le N^{2+h-\epsilon+o(1)}.
```

Keep $`\epsilon\to0`$ slowly and select one of the remaining subpower many choices.

Fix also

```math
b_0=(B,X),\qquad c_0=(C,X),\qquad L=\operatorname{lcm}(b_0,c_0)
```

at subpower cost. Write

```math
A=X/L,\quad V=b_0Y,\quad W=c_0 Z,\quad s=C/c_0,\quad t=B/b_0.
```

The three new labels are positive integers of exponent $`\mu`$. We have $`(s t,A)=1`$, $`(A,V),(A,W)`$ subpower, and

```math
t V-s W=a L A\ne0,\qquad [s]=[t]=h. \tag{4}
```

Use cells indexed by $`A`$ and a residue $`r`$ modulo $`A`$, represented by $`0\le r<A`$. For each record choose

```math
r\equiv V/s\equiv W/t\pmod A.
```

Since $`s`$ is fixed by $`A,V`$, this gives a single cell for that pair, and likewise for $`A,W`$. Each cell has at most $`N^{h+o(1)}`$ distinct left labels $`V`$ and as many right labels $`W`$. Indeed each possible $`s`$ determines $`V`$ modulo $`A`$ and there are at most subpower many lifts. The analogous bound holds per $`t`$.

Represent a left label by the integral point $`u=(s,q)`$ with $`V=r s+Aq`$. Right labels have the same representation with $`t,W`$. Both sets lie in

```math
\mathcal B=\{(i,j)\in\mathbb R^2:|i|\le N^{h+o(1)},\
|r i+A j|\le A N^{o(1)}\}, \tag{5}
```

where the common losses are chosen to cover all labels. This centered parallelogram has area $`N^{h+o(1)}`$. Any two points in it have determinant of magnitude at most $`N^{h+o(1)}`$, by using the linear map $`(i,j)\mapsto(i,ri/A+j)`$ of determinant one. By (4) the two points of every record are linearly independent.

## 2. One endpoint with small coordinate gcd

In each cell choose a shortest nonzero vector of $`\mathbb Z^2`$ in the norm with unit ball $`\mathcal B`$. Let $`\ell`$ be its line through the origin. At least one endpoint of every record lies off $`\ell`$. By interchanging sides take this to be the left endpoint for at least half the records. The number of different pairs $`A,V`$ retained is at least $`N^{2-o(1)}`$ by the cell size bound.

Drop all cells with fewer than $`N^{h-o(1)}`$ such left labels, retaining $`N^{2-o(1)}`$ pairs. To justify the choice of loss, cells with fewer than $`N^{h-\epsilon}`$ left labels account for at most $`N^{2+h-\epsilon}`$ records since the total number of right incidences $`A,W`$ is at most $`N^2`$. Thus the cutoff can be taken with $`\epsilon\to0`$ slowly.

We use the following elementary bound. For a planar lattice of covolume $`D`$, a centered convex body of area $`S`$ containing two independent lattice vectors has at most $`2+2S/D`$ lattice points. Indeed triangulate the convex hull using all the points. There are at least the number of points minus two triangles, each of area at least $`D/2`$. The triangle count follows by starting with a triangulation using the extreme points and inserting the remaining points.

Write $`\operatorname{cont}(u)=\gcd(s,q)`$ for the content of an integral point $`u=(s,q)`$. For every $`\epsilon>0`$, the number of points of $`\mathcal B`$ off $`\ell`$ with content at least $`N^\epsilon`$ is at most $`N^{h-\epsilon+o(1)}`$. Indeed if such a point has content $`d`$, then $`\mathcal B/d`$ contains an integral point off $`\ell`$ and also the shortest vector. These two independent points and their negatives give area at least two. Thus by the lattice bound the number of integral points in $`\mathcal B/d`$ is $`O(\operatorname{area}(\mathcal B)/d^2)`$. Sum over $`d\ge N^\epsilon`$.

Consequently we may retain in each cell a set of $`N^{h+o(1)}`$ left labels of subpower content by sending $`\epsilon`$ to zero sufficiently slowly. There are still $`N^{2-o(1)}`$ incidences $`A,V`$. In particular there are $`N^{2-h+o(1)}`$ cells. Points in a single cell on a given line through the origin now number only $`N^{o(1)}`$, by writing each as an integral multiple of a primitive vector. For every surviving incidence,

```math
\gcd(s,V)\le \gcd(s,A)\gcd(s,q)=N^{o(1)}. \tag{6}
```

## 3. Changing the anchor

Form all ordered pairs of surviving left labels $`U_1,U_2`$ in one cell. Write their points as $`u_i=(s_i,q_i)`$ and

```math
A d=s_2 U_1-s_1 U_2,\qquad d=s_2q_1-s_1q_2. \tag{7}
```

A record here means $`A,U_1,U_2`$. There are $`N^{2+h+o(1)}`$ records, with no duplication since $`A,U_1`$ determine the cell.

For each fixed $`\epsilon>0`$ there are at most $`N^{2+h-\epsilon+o(1)}`$ records with $`|d|<N^{h-\epsilon}`$, taking $`0<\epsilon<h`$. For fixed $`A,U_1`$, the possible $`u_2`$ lie in the intersection of (5) with the centered strip $`|\det(u_1,u_2)|<N^{h-\epsilon}`$. This intersection has area $`O(N^{h-\epsilon+o(1)})`$. Indeed the first coordinate ranges over $`[-N^{h+o(1)},N^{h+o(1)}]`$ and each vertical section has length at most $`2N^{h-\epsilon}/|s_1|`$. Apply the lattice bound from §2 or use the subpower bound on a line.

For the remaining records,

```math
(s_1,s_2),\ (U_1,U_2)\le N^{o(1)} \tag{8}
```

after discarding at most $`N^{2+h-\epsilon+o(1)}`$ records for each fixed exponent cutoff $`\epsilon>0`$ and then sending it to zero slowly. For the first gcd, list the divisors of $`s_1`$ above $`N^\epsilon`$. Each leaves at most $`N^{h-\epsilon+o(1)}`$ multiples for $`s_2`$ and subpower possible lifts at each multiple. For the second gcd, list the divisors $`e`$ of $`U_1`$ above $`N^\epsilon`$. If $`e\mid U_2`$, then $`e/(e,A)\mid d`$ by (7), with $`(e,A)`$ subpower. The point $`u_2`$ belongs to the lattice

```math
\{v\in\mathbb Z^2:\det(u_1,v)\equiv0\bmod e/(e,A)\}.
```

Its index is at least $`N^{\epsilon-o(1)}`$ since $`\operatorname{cont}(u_1)`$ is subpower. Apply again the lattice bound from §2 or the estimate on a line. All divisor lists here have subpower size by the polynomial bounds.

In the resulting records $`[d]=h`$. Taking $`U_1`$ as anchor, use

```math
d A+s_1 U_2=s_2 U_1.
```

The pair gcds with $`U_1`$ are subpower by §1 and (8). Also $`(s_1,U_1)`$ is subpower by (6), so $`(d,U_1)`$ is subpower by the equation and (8). Finally $`(d,s_1)`$ is subpower by (6), (7) and (8). Thus all hypotheses of (1) hold with $`G=1`$. The opposite coefficient $`-s_1`$ at $`U_1,A`$ is prescribed. By [the degree lemma §1](degrees.md#1-two-conclusions-from-the-short-slope-argument), for each fixed $`\epsilon>0`$, apart from $`N^{2+h-\delta}`$ records for some $`\delta>0`$, every pair $`U_1,U_2`$ has at most $`N^{h+\epsilon}`$ possible anchors $`A`$ in this family.

In particular, by a single diagonal choice we may designate a negligible collection of bad ordered pairs with their cells in the following sense. Relative to the total pair count the bad fraction tends to zero faster than any preassigned finite product of the subpower losses in the cell size and content bounds above. All remaining pairs have nonzero determinant and each ordered label pair occurs for at most $`N^{h+o(1)}`$ anchors among them. Indeed first choose the cutoffs for the small determinant and gcd discards slowly enough for the required relative savings against the already fixed losses. Then apply the degree lemma and make its cutoff tend to zero slowly enough for the same savings. The records of this last discard are counted by the degree lemma for fixed cutoffs before diagonalization.
