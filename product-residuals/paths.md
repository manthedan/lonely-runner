# Reducing an equation at every step

[Statements](README.md) · [Transverse test](transverse.md)

This chapter works with a second scale $`D`$ which can be much smaller than any fixed power of $`N`$. It gives a graph lemma used on sequences of possible counterexamples.

## 1. A graph lemma

Take

```math
X=N^{7/4+o(1)},\quad K=N^{9/8+o(1)},\quad
D\to\infty,\quad D\le N^{.01}.
```

Suppose the number of divisors of any positive integer at most $`N^4`$ is $`D^{o(1)}`$ uniformly. Write $`\lesssim_D,\gtrsim_D,\asymp_D`$ for comparisons allowing only $`D^{o(1)}`$ losses. Unsubscripted $`\lesssim,\gtrsim,\asymp_*`$ still allow $`N^{o(1)}`$.

Use $`\asymp_D K`$ points $`t`$ of the circle at mutual distance $`\gtrsim_D1/X`$. Require an assignment bound for some fixed $`c>0`$. For every finite set of pairs $`(q,U)`$ with integer $`q\ge1`$ and real $`U\ge1`$, the number of points in

```math
\bigcup_{(q,U)}\bigcup_{a\bmod q}\{t:\|t-a/q\|\le U/X\}
```

is at most $`\lesssim N^{-c}(K+\sum qU)`$.

**Lemma 2.** Let $`\ell\ge1`$. Suppose each point has $`\gtrsim_D\ell`$ distinct positive integer labels $`m\asymp_D D`$ with $`mt`$ in a selected collection of $`\lesssim_D K\ell^2/D^2`$ bins of a common equal partition of mesh $`\asymp_D D/X`$. Then $`\ell\lesssim_D1`$.

Suppose instead $`\ell\ge D^\delta`$ for fixed $`\delta>0`$. Join points to bins by the edges just described. Thin each point to a common degree $`\asymp_D\ell`$ and then delete vertices of too small degree on either side. We can retain $`\gtrsim_D K\ell`$ edges with degrees $`\gtrsim_D\ell`$ at points and $`\gtrsim_D D^2/\ell`$ at bins. Indeed choose the two thresholds to charge at most a quarter of the initial edges on each side by the vertex counts. Use representatives in $`[0,1)`$, with $`y`$ denoting a bin midpoint. Each edge carries an integer $`J`$ with $`|m t-y-J|\lesssim_D D/X`$.

## 2. Adaptive steps

Start at $`t_0`$ with the primitive state $`(U,V,W)=(1,1,0)`$, recording an approximate equation

```math
U t_0 - V t - W \approx 0.
```

Here $`U,V`$ are positive and $`W`$ is integral. Traverse the edge of label $`m`$ to $`y`$, setting

```math
r=(m,V),\qquad
U'=U m/r,\qquad V'=V/r,\qquad W'=(m/r) W+V' J.
\tag{10}
```

This state is primitive since $`m/r`$ and $`V'`$ are coprime. From $`y`$ take a reverse edge of label $`n`$, with $`nt'-y-J'`$ small. Set

```math
f=(n,U',W'-V'J'),\qquad
U''=U'/f,\qquad V''=n V'/f,\qquad W''=(W'-V'J')/f.
\tag{11}
```

By primitivity $`f`$ is coprime to $`V'`$, and (11) again gives a primitive state.

Choose $`m`$ with $`r\lesssim_D D/\ell`$, then $`n`$ with $`f\lesssim_D\sqrt\ell`$. We retain at least half the degree at each choice with sufficiently large subpower factors in these two restrictions. Indeed $`r\mid V`$ and for given $`r`$ at most $`\lesssim_D D/r`$ edges at $`t`$ can use it. Also $`f\mid U'`$. Given $`f`$, the label $`n`$ is a multiple of $`f`$ and $`J'`$ is prescribed modulo $`f`$, giving at most $`\lesssim_D D^2/f^2`$ edges since the known bin, label and branch determine $`t'`$ to $`\lesssim_D1`$ choices by spacing. Sum by the divisor bound, using $`U',V\le N^4`$ as verified below. These rules may depend on the previous path.

At each double step $`U`$ grows by $`m/(r f)\gtrsim_D\sqrt\ell`$, hence eventually by at least $`D^{\delta/3}`$. Stop at the first point with $`U\ge N^{.01}\sqrt K`$. Within $`O_\delta(\log N/\log D)`$ double steps we stop with

```math
N^{.01}\sqrt K\le U\lesssim_D D N^{.01}\sqrt K,\qquad
V\asymp_* U,\qquad |U t_0-V t-W|\lesssim U/X.
\tag{12}
```

For the last two claims, $`V/U`$ changes by a factor $`n/m\asymp_D1`$ per double step, so remains $`\asymp_*1`$ throughout. The error divided by $`U`$ therefore grows additively by $`\lesssim1/X`$ per double step, by substituting the two edge equations. These bounds also justify inductively the polynomial cutoff above. Until stopping $`V\lesssim D N^{.01}\sqrt K`$ and $`U'\lesssim D N^{.01}\sqrt K`$ at the next step.

## 3. Counting records

Choose the starting point uniformly among remaining points and at each move choose uniformly among the allowed edges. After selecting a length $`k`$ and dyadic ranges $`r_i\asymp R_i,\ f_i\asymp F_i`$ for every double step, we can retain probability $`\gtrsim1`$. There are at most $`O(\log N)`$ lengths and $`(O(\log D))^{2k}=N^{o(1)}`$ choices per length. Each path has probability $`\lesssim 1/(K D^{2k})`$, as the starting count is $`\gtrsim_D K`$. Thus we obtain $`\gtrsim K D^{2k}`$ paths.

For given endpoint $`t'`$ and state (11) recover one step backwards. First $`n/f`$ divides $`V''`$, and $`f`$ has $`O(F_i)`$ choices. These give $`n`$, so $`y,J'`$ and the state $`(U',V',W')`$ are recovered. Then $`m/r`$ divides $`U'`$, and there are $`O(R_i)`$ choices for $`r`$. Equation (10) prescribes $`J`$ modulo $`m/r`$ since $`V'`$ is a unit there. There are $`\lesssim_D R_i`$ choices of $`J`$ and each gives $`\lesssim_D1`$ choices of $`t`$ by spacing. Now the original state is determined. The preimage bound for the step is $`\lesssim_D R_i^2 F_i`$.

Consequently we have

```math
\gtrsim K M^2,\qquad M=D^k\Big/\prod_i(R_i F_i)
```

distinct records of endpoints $`t_0,t`$ and primitive state as in (12), with $`U,V\asymp_*M`$. Indeed the preimage bound even leaves a factor $`\prod_i F_i`$.

## 4. Endpoint ranks

Use at each pair the symmetric region

```math
|U|,|V|\lesssim M,\qquad |U t_0-V t-W|\lesssim M/X
```

with common subpower factors sufficient for the records. If its integer points span at most a line there are at most two primitive records. If they span three dimensions there are $`\lesssim M^3/X`$ points by triangulating the hull with all points as vertices, since a lattice tetrahedron has volume at least $`1/6`$. The respective ratios to the lower bound are $`\lesssim K/M^2`$ and $`\lesssim K M/X`$. Both save fixed powers by (12).

Keep pairs of rank two with comparable counts $`g`$ of integer points, retaining $`\gtrsim K M^2`$ records. Put $`W_*=M^2/g`$. We have $`\gtrsim K W_*`$ endpoint pairs, so $`W_*\lesssim K`$. The projection of the plane onto the first two coordinates has rank two. Indeed proportionality of those coordinates in any two points of the region extends to the third coordinate by cross multiplication since $`M^2/X`$ saves a power, including the case with two zero coordinates in one point. Now use the planar section argument of [Threshold Cubics §4](../threshold-cubics/graph.md#4-exact-rational-centers-at-both-ends). The endpoints are within $`\lesssim W_*/(e X)`$ of reduced fractions with denominators $`q,r`$ of lcm $`e\lesssim W_*`$. To recall the argument, scale the first two coordinates by $`1/M`$ and the third-coordinate error by $`X/M`$. Triangulating the planar hull gives two integer edge vectors spanning scaled area $`\lesssim1/g`$. The first minor has nonzero absolute value $`\Delta\lesssim W_*`$. Solving their two exact equations gives the fractions with both denominators dividing $`\Delta`$, and the other two scaled minors give errors $`\lesssim W_*/(\Delta X)`$.

Select dyadic sizes of $`e,q,r`$, then for each $`e`$ take just one $`(q,r)`$ by the divisor bound, retaining $`\gtrsim K W_*`$ endpoint pairs. Write $`e\asymp E`$, and take a common upper bound $`L_*/X`$ on the approximation distances, where $`L_*\asymp_*W_*/E,\ L_*\ge1`$. Group also by comparable numbers $`m,n`$ of original points admitting the respective reduced denominators within that bound. Thus $`D_* m n\gtrsim K W_*`$ with $`D_*`$ the number of indices $`e`$. Take the larger of $`m,n`$, say $`m`$, corresponding to $`q\asymp Q`$. Distinct $`q`$ number $`D_1\gg D_*Q/E`$ since $`q\mid e`$. Hence

```math
D_1m^2\gtrsim K Q L_*,
  \qquad m\lesssim Q L_*,
  \qquad Q L_*\lesssim K.
```

The middle inequality is by spacing.

Let $`K'`$ count all original points admitting one of the $`D_1`$ indicated denominators with this width. The ratio $`D_1m/K'`$ grows by a fixed power. Indeed if $`D_1 Q L_*\ge K N^{c/2}`$ then $`D_1m\gtrsim(K D_1 Q L_*)^{1/2}`$ suffices. Otherwise $`K'\lesssim K N^{-c/2}`$ by assignment, and $`D_1m\gtrsim K`$. Apply [Threshold Cubics, Lemma 3](../threshold-cubics/mixed.md#1-statement) with both families these $`K'`$ points, indexing by the $`D_1`$ distinct denominators directly, and parameter $`Q L_*`$. Its scale conditions hold by $`K^3/X^2=N^{-1/8+o(1)}`$. The lemma gives a power saving in $`D_1 m^2/(K' Q L_*)`$, a contradiction. This proves Lemma 2.
