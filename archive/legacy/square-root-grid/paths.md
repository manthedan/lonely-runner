# Paths at several multiplier scales

## 1. The obstruction

Use $`X,K`$ and the separated points of [the occupancy bound](occupancy.md#1-statement-and-reduction) with $`N=H^{\nu+o(1)}`$ and $`\nu>2`$. Assume (1) there on all the points, for some fixed $`c,c_0>0`$ through $`P\le K H^{c_0}`$, with bounded offsets included. We prove the following configurations impossible. The assumptions permit restricting to a subfamily of size $`\asymp_* K`$.

Choose

```math
0<\delta<\min(1,\nu-2)/10.
```

Take a fixed finite list of graphs indexed by $`i`$. Each uses the given points $`t`$ on its left, and on its right bins on the circle of length $`\asymp_*P_i/X`$, with $`P_i`$ at least a fixed power of $`H`$. Use adjacent bins of the same length up to absolute constants within one graph. For each graph there is a parameter $`\ell_i\gtrsim1`$ such that

* Each $`t`$ has $`\gtrsim\ell_i`$ distinct positive integers $`d\asymp_*P_i`$, and for each such $`d`$ an edge to the bin of $`dt`$. The number of bins in use is $`\lesssim K\ell_i^2/P_i^2`$.
* All these integers in one graph are coprime to all those in any other graph.
* In each graph either all the integers are prime or $`P_i\lesssim H^\delta`$.

Suppose the product $`D_*=\prod_i P_i`$ satisfies

```math
D_*\lesssim H^{1+\delta},\qquad K/D_*^2
\text{ saves a fixed power}. \tag{1}
```

We use each graph once unless one graph at a small scale supplies many choices. In that case we repeat just that graph.

## 2. The endpoint bound

Allow subpower many copies of each $`t`$, each with a positive integer $`R_t\asymp_* R`$ attached. Write $`\tau_t=R_t t`$ using representatives in $`\mathbb R`$. Consider records with two ordered endpoint copies $`t,t'`$ and integers $`A,B,C`$, with

```math
A,B\asymp_* D/R,\quad
|A\tau_t-B\tau_{t'}-C|\lesssim D/X,\quad (A,B,C)\lesssim1,
\tag{2}
```

where $`D\lesssim H^{1+2\delta}`$ and $`K/D^2`$ saves a fixed power. All copies need not be used. We claim there cannot be $`\gtrsim K D^2`$ distinct records.

At fixed endpoints take all integer triples satisfying the upper bounds in (2), including zero and allowing signs and nonprimitive triples, and let $`g`$ be their number. The rank of this set is at most three. In rank at most one there are $`\lesssim1`$ records by the gcd bound. In rank three,

```math
g\lesssim D^3/(R^2 X).
```

Indeed map the points by

```math
(A,B,C)\longmapsto
(A R/D,B R/D,(A\tau_t-B\tau_{t'}-C) X/D).
```

Use the fundamental parallelepiped of three independent images of subpower norm, counting translates in each coset of their generated lattice inside a subpower ball. The reciprocal covolume for the full lattice is the stated bound. Thus rank three costs $`\lesssim K^2 D^3/(R^2 X)`$, saving a fixed power over $`K D^2`$ since

```math
K D/X\lesssim H^{2+2\delta}/N.
```

Hence for some dyadic value of $`g`$ in rank two there must be $`\gtrsim K D^2/g`$ pairs of endpoints. Put

```math
P=D^2/(R g),\qquad R P\lesssim K.
```

The latter follows by the number of pairs. In rank two there is a positive integer $`\Delta`$ with

```math
\Delta\lesssim P/R,\qquad
\|\Delta \tau_t\|,\|\Delta\tau_{t'}\|\lesssim P/X.
\tag{3}
```

This is the [triangulation argument](../one-grid/rows.md#2-counting-alternatives). The projection onto the first two coordinates has rank two. Otherwise proportional pairs have proportional last entries by cross multiplication, since $`D^2/(R X)`$ saves a fixed power. In the displayed transformed plane triangulate the convex hull using all images. At least $`g-2`$ triangles of total area at most subpower give one of area $`\lesssim1/g`$. Take differences from one vertex to the other two. The original determinant in the first two coordinates has nonzero absolute value $`\Delta`$. All three transformed minors are $`\lesssim1/g`$, giving (3) by expansion.

For $`1\le e\lesssim P`$ write $`b_e=\#\{t:\|et\|\lesssim P/X\}`$ on the original points, fixing the slack large enough for (3) with $`e=\Delta R_t`$. We have

```math
\sum_e b_e^2\lesssim K P H^{-c}. \tag{4}
```

Indeed on $`e\asymp E`$ the approximation reduces to a fraction of denominator $`q\mid e`$ with offset $`\lesssim P/E`$ in units of $`1/X`$. Use the divisor bound, dyadically group $`q\asymp Q`$, and take $`U\ge1`$ large enough with $`U\lesssim P/E`$.

By Cauchy and (1) of [Occupancy](occupancy.md),

```math
\sum_{e\asymp E} b_e^2\lesssim
\sum_{Q\lesssim E} (E/Q) K Q U H^{-c}
  \lesssim K P H^{-c},
```

because $`Q U\lesssim P\lesssim K`$. This proves (4).

For each $`\Delta`$ in (3) bound the number of endpoint pairs by a subpower times $`(\sum_{s\asymp_*R} b_{\Delta s})^2`$. Use Cauchy, sum in $`\Delta`$ and bound the multiplicity of each $`e=\Delta s`$ by the divisor function. This gives $`\lesssim R K P H^{-c}`$ pairs in total, contradicting the required $`\gtrsim K D^2/g=K R P`$.

## 3. Path rules

We give the common counting argument. At a row copy take $`\tau_t`$ as above and at a bin copy take a real value $`\sigma`$. At step $`i`$ a chosen edge from the row to the bin gives

```math
a\tau_t-\sigma=J+O(H^{o(1)} S_i R/X),
  \qquad a\asymp_* S_i,\quad J\in\mathbb Z.
```

A reverse edge at the same bin gives $`b\tau_{t'}-\sigma=J'`$ up to the same error, with $`b\asymp_*S_i`$. Use a fixed number $`m`$ of such double steps. Define

```math
A_0=B_0=1,\quad C_0=0,\qquad
A_i=A_{i-1}a,\quad B_i=B_{i-1}b,\quad
C_i=a C_{i-1}+B_{i-1}(J-J')
```

using the labels of step $`i`$. We will ensure

```math
(a,B_{i-1})\lesssim1,\qquad
(A_i,B_i,C_i)\lesssim1. \tag{5}
```

With $`D=R\prod_i S_i`$, the final relation at $`t_0,t_m`$ satisfies (2), by induction with the partial products in place of the full product. For any fixed record fix also all labels $`a,b`$ along the path at subpower cost, by the divisor bound. Each intermediate row $`t_i`$ then satisfies

```math
\begin{split}
\|B_i\tau_{t_i}-A_i\tau_{t_0}\|&\lesssim B_i R/X,\\
\|(A_m/A_i)\tau_{t_i}-(B_m/B_i)\tau_{t_m}\|
&\lesssim (A_m/A_i) R/X.
\end{split}
```

Use the preceding induction also on the suffix. By (5), $`(B_i,A_m/A_i)\lesssim1`$. Hence $`\tau_{t_i}`$ modulo one lies in at most subpower many arcs of length $`\lesssim R/X`$. Indeed subtract any one solution and multiply the two resulting equations by the opposite coefficients. The resulting errors are $`\lesssim D/X=o(1)`$, so the nearest integers have the exact required proportion. This gives distance $`\lesssim R/X`$ from a multiple of the reciprocal gcd.

Consequently there are $`\lesssim R^2`$ choices of the row copy. For each possible $`R_{t_i}`$ there are at most $`R_{t_i}`$ branches on the circle, of length $`\lesssim1/X`$ by division, and the original points have the required spacing.

## 4. Using each graph once

First suppose that on every graph of possibly composite integers, $`\ell_i\lesssim1`$. We have no such condition on prime graphs. Use the original rows without copies and $`R=1`$. Each right bin has a representative $`\sigma`$ and the edge integer is used unchanged, so $`S_i=P_i`$. Relation (1) gives the size requirements in §2 with $`D=D_*`$.

We can start at $`\gtrsim K`$ points and have at each step $`\gtrsim\ell_i`$ forward choices, each allowing $`\gtrsim P_i^2/\ell_i`$ reverse choices. For precision keep $`\asymp_*\ell_i`$ edges per row in graph $`i`$, taking the same number at each row. Starting with all rows allowed at the last endpoint, work backwards. At a step take only the rows already allowed as endpoints of this step. The bins with fewer than $`P_i^2/\ell_i`$ incident edges from these rows divided by a sufficiently large subpower account for $`o(1)`$ of those edges, since there are $`\lesssim K\ell_i^2/P_i^2`$ bins. Retain as possible starting rows of the step those with at least half their edges outside these bins, losing $`o(K)`$ rows. Iterate a fixed number of times.

At a specified forward edge, exclude reverse edges where $`(a,b,J-J')`$ exceeds a sufficiently large subpower. For a composite graph, at each fixed divisor $`h\mid a`$ this congruence and divisibility by $`h`$ on the reverse edge restrict $`b`$ and $`J'`$ to $`\lesssim P_i/h`$ choices each, since the branch integer is $`O(H^{o(1)}P_i)`$. Given both, spacing allows subpower many rows. Summing over the large divisors costs a negligible fraction of the reverse choices since $`\ell_i`$ is subpower. On a prime graph it suffices to exclude $`b=a`$ and $`J'\equiv J\bmod a`$, costing only a subpower. Here $`P_i^2/\ell_i\gtrsim P_i`$ grows by a power.

The other graphs use disjoint prime factors. Thus (5) holds by induction, since for primes at this step the earlier products are units and only a common divisor of $`a,b,J-J'`$ can contribute a common factor to the three entries. For earlier primes, $`a,b`$ are units and the common gcd cannot increase.

This gives $`\gtrsim K D^2`$ paths. By §3 the interior rows cost subpower multiplicity, and each bin is determined by the row and forward label. Thus the number of distinct records is $`\gtrsim K D^2`$, contradicting §2.

## 5. A repeated small graph

Otherwise, after subsequence selection one graph with $`P=P_i\lesssim H^\delta`$ has $`\ell=\ell_i`$ at least a fixed power of $`H`$. Ignore the other graphs. We use the [frequent divisor method](../prime-pairs/short-slopes.md#1-frequent-factors), including branch information at the bins. Keep $`\asymp_*\ell`$ edges per row. Use a dyadic band of bin degrees carrying $`\gtrsim K\ell`$ edges. At these bins the degrees are of size $`\asymp_* L`$ with $`L\gtrsim P^2/\ell`$, by the bound on the number of bins. There are $`\lesssim K\ell/L`$ such bins.

For an edge from $`t`$ with integer $`d`$ to a bin of representative $`s`$ choose the branch $`j`$ satisfying

```math
|dt-s-j|\lesssim P/X,
```

using $`0\le t,s<1`$. The row features are positive divisors $`r\mid d`$ and the bin features are $`(f,j\bmod f)`$ with $`f\mid d`$. An edge has subpower many features on each side.

Take $`\epsilon\downarrow0`$ slowly. Use $`m_0+1`$ thresholds $`\sigma_j`$, $`m_0=\lceil10/\epsilon\rceil`$, $`\sigma_{j+1}=100\sigma_j`$, $`\sigma_{m_0+1}=\epsilon^2`$. Take $`\epsilon`$ slow enough that all losses so far, divisor bounds up to $`H^{10}`$ and logarithmic factors including $`m_0`$ are $`H^{o(\sigma_1)}`$. Let $`M`$ denote the scale $`\ell`$ or $`L`$ on the respective side. Measure all frequencies before subsequent discards, on the edges of the dyadic band. Ignore vertices with fewer than $`M H^{-\sigma_1}`$ edges, losing a negligible proportion. For each remaining edge at each endpoint choose at each threshold a feature with largest divisor among those of the edge occurring on at least $`M H^{-\sigma_j}`$ edges at that endpoint. A choice exists since the feature with divisor one is available.

On each edge there is a common $`j`$ at which the chosen divisor grows by at most $`H^\epsilon`$ to the next threshold on both sides, by monotonicity and the upper bound on $`P`$. Here $`j`$ indexes thresholds independently of the earlier branch notation. Fix such a threshold $`\sigma=\sigma_j`$ retaining at least $`1/m_0`$ of the edges. At a vertex there are at most $`H^{\sigma+o(\sigma_1)}`$ occurring choices on this threshold, by counting incidences with features.

Retain the selected bin feature $`(F_s,j_s)`$, using the least nonnegative representative. For each original row divisor $`r`$ use also $`R_t=r/(r,F_s)`$, so $`R_t F_s\mid d`$. Split rows into copies recording $`r,R_t`$ and bins into copies recording their feature, costing at most $`H^{\sigma+o(\sigma_1)}`$ copies per original vertex by the divisor bound. Every edge is retained on just one pair of copies. Fix dyadic sizes $`R_t\asymp R`$, $`F_s\asymp F`$ on a further subfamily, then prune any copy with remaining degree below $`M H^{-3\sigma}`$, repeating until this is impossible. The cost is $`\lesssim K\ell H^{-2\sigma+o(\sigma_1)}`$ with the implicit losses here taken $`H^{o(\sigma_1)}`$, by summing once over the copies. Thus $`\gtrsim K\ell`$ edges remain.

In the two original feature estimates, the row divisor $`r`$ has frequency at most $`\lesssim P/r`$. The bin divisor $`F_s`$ and branch have joint frequency at most $`\lesssim P^2/F_s^2`$, by counting $`d,j`$ and using spacing, just as in §4. Consequently

```math
R\lesssim P/\ell,\qquad F\lesssim\sqrt\ell,\qquad
S=P/(R F)\gtrsim\sqrt\ell.
```

Use the new edge labels and variables

```math
a=d/(R_t F_s),\quad J=(j-j_s)/F_s,\qquad
\tau_t=R_t t,\quad \sigma_s=(s+j_s)/F_s.
```

Then $`a\asymp_* S`$ and $`|a\tau_t-\sigma_s-J|\lesssim S R/X`$ as in §3.

Two useful properties hold on every surviving copy.

* At a row any fixed divisor $`h>H^\epsilon`$ of the new label occurs on fewer than $`\ell H^{-100\sigma}`$ edges. Otherwise $`r h`$ is a row divisor on all of them, since $`r\mid R_t F_s`$, contradicting the choice at the next threshold.
* At a bin the condition $`h\mid a`$, $`J`$ fixed modulo $`h`$, for any fixed $`h>H^\epsilon`$ occurs on fewer than $`L H^{-100\sigma}`$ edges. Otherwise $`F_s h`$ and the original branch fixed modulo $`F_s h`$ supply the same contradiction.

## 6. Repetition and recovery

Take limits of the logarithms of $`R,S`$ to base $`H`$, passing to a subsequence. The exponent of $`S`$ belongs to $`(0,\delta]`$. Choose a fixed positive integer $`m`$ so that $`D=R S^m`$ has limiting exponent in $`(1,1+\delta]`$. Use $`m`$ double steps in this graph. The size requirements of §2 hold since $`K\lesssim H^2`$.

At a row exclude edges with $`(a,B_{i-1})>H^\epsilon`$. By the first property in §5 this costs $`o(1)`$ of the choices, using the divisor bound on $`B_{i-1}`$. After choosing the forward edge write $`A_i=A_{i-1}a`$ and $`C'=a C_{i-1}+B_{i-1}J`$. For each divisor $`h`$ of $`A_i`$ with

```math
h_1=h/(h,B_{i-1})>H^\epsilon
```

exclude reverse edges satisfying $`h\mid b`$ and $`C'\equiv B_{i-1}J'\bmod h`$. The latter condition is either impossible or specifies $`J'\bmod h_1`$. Thus by the second property these exclusions also cost $`o(1)`$ of the choices.

These choices imply (5) by induction. Indeed $`g_0=(A_i,B_{i-1},C_i)`$ is at most

```math
(a,B_{i-1})(A_{i-1},B_{i-1},C_{i-1})
  \lesssim1.
```

The ratio $`h=(A_i,B_i,C_i)/g_0`$ divides $`b`$, so the reverse-edge exclusions give $`h/(h,B_{i-1})\le H^\epsilon`$. Also $`(h,B_{i-1})\mid g_0`$. Thus the ratio is subpower, as required for a fixed number of steps.

We have $`\gtrsim K`$ starting rows by the surviving edge count and the upper bound on original row degrees. Each double step has $`\gtrsim\ell L\gtrsim P^2`$ choices. In recovering a path from a record, the first and last row copies are prescribed, and §3 bounds all interior row choices by $`\lesssim R^{2(m-1)}`$. At a given step with row and label $`a`$ known, guess $`F_s`$ in $`\lesssim F`$ ways. This specifies $`d=R_t F_s a`$, hence the bin and edge and its assigned copy. The reverse edge is also determined by its row, label and this bin divisor. Therefore the number of records is at least

```math
\gtrsim\frac{K P^{2m}}{R^{2(m-1)} F^m}
  =K D^2 F^m.
```

This contradicts §2 and proves the obstruction.
