# Simultaneous preimages

[Main result](README.md#2-graph-formulation) · [Previous chapter](classes.md#4-counting-tuples)

## 1. Fine scales

We continue the proof of [Lemma 3](classes.md#2-sharing-another-label) with the remaining tuples in [Classes (11)](classes.md#4-counting-tuples). Thus a tuple specifies $`y,q`$ and edges with

```math
p_i x_i-y=I_i+O(H^{o(1)}/Y),\qquad 1\le i\le k.
```

Let $`\mathbf p=(p_i)_{i=1}^k`$ and set

```math
\Sigma=\prod_i p_i,\qquad R_i=\Sigma/p_i,\qquad
\widetilde X=P^k Y.
```

By the prime exclusion in the tuple and [Prefix (7)](prefix.md#3-putting-a-small-divisor-last),

```math
\Sigma/\operatorname{lcm}(p_1,\ldots,p_k)
  \lesssim 1.
```

Choose $`0\le j<\Sigma`$ so that the classes modulo one

```math
w_i=(j-I_i)/p_i\bmod1
```

have subpower denominators. Indeed solve $`j\equiv I_i`$ at all prime powers dividing $`p_i`$ whose prime exceeds $`P^{.002}`$, using the Chinese remainder theorem. The omitted parts are subpower by (7). Fix one such choice per tuple. Write $`\mathbf w=(w_i)_i`$. Put

```math
u=(y+j)/\Sigma,\qquad
x_i\equiv R_i u-w_i+O(H^{o(1)}/X)\pmod1. \tag{12}
```

For each fixed $`(\mathbf p,\mathbf w)`$ use two equal partitions of the circle, left cells of width comparable to $`1/\widetilde X`$ and right cells of width comparable to $`P/\widetilde X`$. A tuple gives an edge with label $`q`$ from the cell of $`u`$ to the cell of $`q u`$. A left cell and label $`q`$ have subpower multiplicity in the tuples. Indeed the left cell determines $`y=\Sigma u\bmod1`$ and all $`x_i`$ by (12) up to subpower choices, by spacing. Conversely, each $`y`$ gives $`\lesssim\lambda^k`$ left cells. At this bin the $`p_i`$ have multiplicities $`\lesssim\lambda`$ individually. Having fixed $`I_i`$, the residues $`w_i`$ fix $`j`$ modulo each $`p_i`$, hence up to subpower choices modulo $`\Sigma`$. In particular the number of left cells in use is

```math
\lesssim K P^{120\sigma}.
```

## 2. Counting the right cells

Sum the number of occupied right cells over $`(\mathbf p,\mathbf w)`$. For each such cell use a contributing tuple with $`q y`$ in a coarse bin $`z`$ as in [Classes §3](classes.md#3-coarser-bins). Put $`v=q u\bmod1`$ and let $`b_i`$ be the bin of $`q x_i`$ in $`\mathcal Y`$. We have modulo one

```math
\Sigma v=q y,\qquad
R_i v=b_i+q w_i+O(H^{o(1)}/Y).
```

Each pair $`(p_i,b_i)`$ was counted in $`A_z`$ by construction. Thus there are at most $`A_z^k`$ choices for all such pairs, and $`\lesssim1`$ possibilities for $`(\mathbf w,q\mathbf w)`$ since each coordinate modulo one has subpower denominator.

For these data, writing $`z`$ for the center, we have modulo one

```math
v=(z+j')/\Sigma+O(P H^{o(1)}/\widetilde X)
```

for an integer $`j'`$ modulo $`\Sigma`$. Each $`R_i v`$ determines $`j'`$ modulo $`p_i`$ by substituting the displayed expression and using $`P/Y`$ saving a power. This leaves $`\lesssim1`$ choices for the right cell. By [Classes (10)](classes.md#3-coarser-bins) and its cutoff, the total number of occupied right cells in the sum is

```math
\lesssim\sum_{z:\,A_z\le P^{1+100\sigma}} A_z^k
  \lesssim K P^{k+100(k-1)\sigma},
```

where the last bound also follows from $`\sum_z A_z\lesssim KP`$.

Discard $`(\mathbf p,\mathbf w)`$ having more than $`K P^\delta`$ occupied right cells. Since each choice has $`\lesssim K P^{1+120\sigma}`$ tuples by the left cell bounds in §1, we lose at most

```math
\lesssim K P^{k+1-\delta+1220\sigma}
```

tuples. This is negligible in (11). There are $`\lesssim P^k`$ choices of $`(\mathbf p,\mathbf w)`$. Hence we can fix one with at least $`K P^{1-\delta}`$ edges **after** retaining only one tuple per left cell and label. Here $`1/\lambda^2\ge P^{-20\sigma}`$ and $`20\sigma<\delta`$. Both vertex sets have size at most $`K P^\delta`$. Use their cell centers $`s,t\in[0,1)`$ as vertices, so each edge satisfies

```math
\|q s-t\|\lesssim P/\widetilde X.
```

Keep its tuple on record.

## 3. Paths of length four

Apply [Prefix (6)](prefix.md#2-an-averaged-projection-bound) to the left vertices at $`J=KP^\delta`$, $`A=P`$, $`T=\widetilde X`$. The sum of squared edge multiplicities for fixed $`(q,t)`$ is $`\lesssim K P^{1+\delta}`$, since $`JP/\widetilde X`$ saves a power. Including subpower many neighboring cells in this bound is harmless by Cauchy. Discard all edges with this multiplicity exceeding $`P^{4\delta}`$, then iteratively discard vertices of degree below $`P^{1-4\delta}`$ on either side. The costs are $`\lesssim K P^{1-3\delta}`$ at both steps, so $`\gtrsim K P^{1-\delta}`$ edges remain.

Start at a left vertex and follow four edges alternately in either direction with labels $`q_1,\ldots,q_4`$, requiring

```math
\gcd(q_i,q_j)\le P^{12\delta}\quad(i\ne j).
```

At each stage only $`\lesssim P^{1-12\delta}`$ labels are lost by the divisor bound and counting multiples, each costing at most $`P^{4\delta}`$ choices. There are $`\gtrsim K P^{-2\delta}`$ starting vertices by the upper bound on available labels. Thus the number of paths is $`\gtrsim K P^{4-18\delta}`$.

For endpoints $`s,s'`$ record

```math
a=q_1 q_3,\quad b=q_2 q_4,\quad c\in\mathbb Z,\quad
|a s-b s'-c|\lesssim P^2/\widetilde X,\qquad
\gcd(a,b)\le P^{48\delta}. \tag{13}
```

These follow by eliminating the middle left vertex $`s_1`$ from

```math
\|q_1s-q_2s_1\|,\ \|q_3s_1-q_4s'\|
  \lesssim P/\widetilde X.
```

The record together with the endpoints costs $`\lesssim P^{12\delta}`$ paths. Indeed we can factor $`a,b`$ in $`\lesssim1`$ ways. For two choices of $`s_1`$, multiplying their difference by $`q_2,q_3`$ gives integers up to errors $`\lesssim P/\widetilde X`$. Cross multiplication makes the proportionality exact on these integers. Thus on fixing one $`s_1`$ all others lie within $`\lesssim1/\widetilde X`$ of its shifts by multiples of $`1/\gcd(q_2,q_3)`$. Use the spacing and uniqueness of a left edge at each label. Consequently there are

```math
\gtrsim K P^{4-30\delta}
```

distinct records including endpoints.

## 4. Many approximants of one denominator

For each endpoint pair consider all integer triples with

```math
|a|, |b|\lesssim P^2,\qquad
|a s-b s'-c|\lesssim P^2/\widetilde X
```

using fixed common subpower factors large enough to include all records. At rank at most one there are $`O(P^{48\delta})`$ records per pair by (13). At rank three there are $`\lesssim P^6/\widetilde X`$, by triangulating the convex hull with all the points as vertices. Each nondegenerate tetrahedron has volume at least $`1/6`$. Both contributions multiplied by the bound $`K^2 P^{2\delta}`$ on endpoint pairs are negligible compared with $`K P^{4-30\delta}`$ by $`K\le P^{3+4\sigma}`$ and $`\widetilde X=P^{12}Y`$.

At rank two take a common dyadic size $`g_*`$ for the number of triples in this region per retained pair, keeping $`\gtrsim K P^{4-30\delta}`$ records. Write $`W=P^4/g_*`$. There are at least

```math
\gtrsim K W P^{-30\delta}
```

different endpoint pairs, so $`W\lesssim KP^{32\delta}`$. At each pair the projection to $`(a,b)`$ of the span of triples is two-dimensional. Proportionality in these coordinates for two independent triples is impossible by cross multiplication using $`P^4/\widetilde X`$ saving a power.

Thus there are real rationals $`s^\circ,(s')^\circ`$ satisfying the exact equations $`a s^\circ-b(s')^\circ=c`$ for the triples. As in [Threshold Graph §4](../threshold-cubics/graph.md#4-exact-rational-centers-at-both-ends), there is a common integer $`m`$ satisfying

```math
1\le m\lesssim W,\qquad m s^\circ,\ m(s')^\circ\in\mathbb Z,\qquad
|s-s^\circ|,\ |s'-(s')^\circ|\lesssim W/(m\widetilde X).
```

Indeed scale the coordinates $`a,b,a s-b s'-c`$ by their respective bounds, and triangulate the planar hull using all lattice points. There is a triangle of scaled area $`\lesssim1/g_*`$. Take $`m`$ the absolute $`(a,b)`$ determinant of two edge vectors of this triangle. It is nonzero by the projection property. The three unscaled minors and Cramer's rule give the assertions.

Allow $`s`$ to run over the left vertices remaining after the pruning in §3. For $`e_0`$ and dyadic $`U_0\ge1`$ write $`n(e_0,U_0)`$ for the number of these vertices with reduced approximant $`s^\circ=n/e_0`$ satisfying

```math
U_0\le\max(1,\widetilde X|s-s^\circ|)<2 U_0,\qquad
e_0 U_0\lesssim W.
```

Use a common fixed subpower factor here and in the next count. The approximant, when present, is unique since $`W^2/\widetilde X`$ saves a power. In particular $`\sum n(e_0,U_0)\le KP^\delta`$.

To count endpoint pairs using all possible common denominators $`m`$, apply Cauchy over $`e_0\mid m`$ and dyadic bands for each $`m`$. The number of multiples of $`e_0`$ with $`m U_0\lesssim W`$ is $`\lesssim W/(e_0 U_0)`$. Hence

```math
\begin{aligned}
  K W P^{-30\delta}
  &\lesssim\sum_{m\lesssim W}
    \left(\sum_{e_0\mid m,\ m U_0\lesssim W}
    n(e_0,U_0)\right)^2\\
  &\lesssim\sum_{e_0,U_0}
    \frac{W}{e_0 U_0}\,n(e_0,U_0)^2.
\end{aligned}
```

In particular, for some pair

```math
n(e_0,U_0)\ge e_0 U_0 P^{-33\delta},
  \qquad e_0 U_0\lesssim KP^{32\delta}. \tag{14}
```

This count allows the two reduced denominators at the ends to be different.

## 5. Projection to the original bins

At each vertex counted in (14) take one of its surviving edges and the tuple kept there. By (12), with $`s^\circ=n/e_0`$, we have

```math
|u-s^\circ|\lesssim U_0/\widetilde X,\qquad
|y-f|\lesssim U_0/Y,\qquad
f=\Sigma n/e_0-j=a/e,\qquad e=e_0/G,\quad G=(e_0,\Sigma),
```

using real representatives for $`u`$ and the reduced form for $`f`$. The same $`y`$ gives $`\lesssim\lambda^k`$ left cells by §1. Thus at least $`e_0 U_0 P^{-35\delta}`$ different bins satisfy these conclusions.

By spacing there are $`\lesssim e U_0`$ such bins. This forces $`G\le P^{36\delta}`$, so in fact $`G\lesssim1`$ by [Prefix (7)](prefix.md#3-putting-a-small-divisor-last) since $`36\delta<.002`$. Take one common dyadic $`\overline U\asymp_* U_0`$ large enough for $`|y-f|\le\overline U/Y`$ throughout. By (14) we have $`e\overline U\le\Delta`$, so $`f`$ is a candidate. For each edge of this tuple, let $`h_i`$ be the denominator of $`w_i`$. Then

```math
p_i\mid G(a+e j),\qquad p_i\mid h_i(j-I_i)
  \quad\Longrightarrow\quad
p_i\mid G h_i(a+e I_i).
```

The first divisibility holds since $`G(a+e j)=\Sigma n`$. Since $`G h_i\lesssim1`$, all these edges are in $`C(y,f)`$ by [Classes (9)](classes.md#1-branches-and-classes).

Our deletion in [Classes §4](classes.md#4-counting-tuples) ensures $`|C(y,f)\cap\Omega_{yq}|\ge P^{1-\eta}`$ for the associated $`q`$. There are at least $`e\overline U P^{-50\delta}`$ different bins with this conclusion for the same $`e,\overline U`$. As $`\Omega`$ has no ambiguous edges, the pairs of the selected tuples are good. This contradicts the definition of $`\Omega`$, finishing [Lemma 3](classes.md#2-sharing-another-label).
