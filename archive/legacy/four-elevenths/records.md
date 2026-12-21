# Four projected steps with an auxiliary label

[Coarse bins](bad.md#3-coarse-bins) · [Graph lemma](README.md#2-notation-and-proof-guide)

## 1. Two graphs

Write a pair in $`\Omega`$ in the order

```math
x,\ p,\ q,\ y,\ y',\ v,
```

where $`p x,q x,p q x`$ belong to bins $`y,y',v`$ respectively, modulo one. Take representatives of points and bin centers in $`[0,1)`$. Thus

```math
p x-y=I+O(1/Y),\qquad q x-y'=I'+O(1/Y)
```

for integer branches $`I,I'`$. Use $`p`$ as the auxiliary label. Keep only one $`p`$ per prime $`p^\sharp`$, chosen globally to retain the most pairs, at a subpower cost by (3).

Before further deletions consider the projected graph with left vertices $`y`$, right vertices $`v`$ and one edge labeled $`q`$ per triple $`(v,q,y)`$ used in $`\Omega`$. By [the coarse bin counts](bad.md#3-coarse-bins), the degrees are at most $`\lesssim P^{1-\tau}`$ on the left and $`\lesssim P^{1+\tau}`$ on the right. At fixed $`q`$ the corresponding bounds are $`\lesssim1`$ and $`\lesssim P^\tau`$, by $`\|q y-v\|\lesssim P/Y`$ and (11).

Each auxiliary label $`p`$ gives a second graph, with left vertices $`(x,y)`$ and the same right vertices $`v`$. The edges are the pairs of $`\Omega`$ using $`p`$, labeled $`q`$. There are $`\lesssim R\lambda`$ left vertices by the original bin and multiplicity bounds at a first label $`p`$. There are $`\lesssim R P^{-2\tau}`$ right vertices by (10). At each left vertex there is at most one edge per label.

## 2. One choice per auxiliary label and bin

At each $`p,v`$ keep at most one of the possible original bins $`y'`$ of $`q x`$. We can do this with the following properties.

* The total remaining edge count across all auxiliary graphs is $`\gtrsim R P^{2-\tau}`$.
* Left degrees are $`\lesssim \ell P^{-\tau}`$.

Indeed use one common $`L\asymp_*P^\tau`$ bounding the possible counts by (11). Independently at each $`p,v`$, choose each possible $`y'`$ with probability $`1/L`$, using the remaining probability for no choice. Keep only edges with the chosen bin. The expected number retained is $`\gtrsim RP^2/L`$. At a fixed left vertex $`(x,y)`$ of the graph of $`p`$, the retained degree $`D`$ is a sum of independent indicators indexed by $`v`$. This is because the labels $`q`$ at that row take $`q x`$ to distinct original bins $`y'`$ by [Scales §4](scales.md#4-new-exponents-and-distinct-images), so at most one edge to a given $`v`$ can survive. The mean is $`\lesssim \ell/L`$. Since $`\mathbb E 2^D\le\exp(\mathbb E D)`$ by independence, a sufficiently large common subpower multiple of $`\ell/L`$ is exceeded with probability smaller than any inverse polynomial. Here $`\ell/L`$ grows by a fixed power since $`\tau\le T<1/4`$. All counts are polynomial, so outcomes violating any degree bound cost a negligible part of the expected retained count. Fix a choice satisfying both properties.

Retain the same projected graph for counting purposes. Define

```math
j_{p,v}=p y'-v+O(P^{1+o(1)}/Y),\qquad
J_q=q y-v+O(P^{1+o(1)}/Y)
```

to be the nearest integers. The first is fixed at each $`p,v`$, the second at each $`(v,q,y)`$. Since $`P/Y`$ saves a power, the integers satisfy exactly

```math
q I+J_q=p I'+j_{p,v}. \tag{12}
```

In particular with the digit $`c_p(v)=-j_{p,v}`$,

```math
c_p(v)+J_q\equiv-q I\pmod{p^\sharp}.
\tag{13}
```

Define unused digits arbitrarily.

At fixed auxiliary label $`p`$ and projected edge $`(v,q,y)`$ we have $`\lesssim1`$ lifts to an edge of that auxiliary graph. Indeed $`p,q,y,y'`$ are all fixed and we use [the bound on choices of the row](bad.md#3-coarse-bins). Thus at a right vertex the auxiliary graph degrees are $`\lesssim P^{1+\tau}`$, and $`\lesssim P^\tau`$ at fixed label $`q`$.

## 3. Paths with a common auxiliary label

The degree upper bounds give $`\lesssim R P^{1-\tau}`$ edges in each auxiliary graph. Hence $`\gtrsim P`$ graphs have at least $`\gtrsim R P^{1-\tau}`$ edges. In each of these, iteratively delete vertices of degree below thresholds $`\gtrsim\ell P^{-\tau}`$ on the left and $`\gtrsim P^{1+\tau}`$ on the right, with thresholds small enough that the vertex bounds guarantee retention of at least half the edges. This leaves $`\gtrsim R P^{-2\tau}`$ right vertices of positive degree in each graph.

Take paths of length four between right vertices in each such graph, requiring distinct primes for all four labels' rough parts. For a given prime only $`\lesssim1`$ labels have that rough part, so these restrictions cost negligibly by the multiplicity bounds and growth of both degrees. Write the projected path as

```math
v_0\xrightarrow{\ r\ } y_1\xrightarrow{\ q\ }
v_1\xrightarrow{\ u\ } y_2\xrightarrow{\ w\ } v_2.
```

The total number of paths with auxiliary label is

```math
\asymp_* P R P^{-2\tau}(P\ell)^2. \tag{14}
```

Removing the auxiliary labels and projecting gives at most $`\lesssim R P^{4-2\tau}`$ different projected paths, by alternating degree bounds $`P^{1+\tau},P^{1-\tau}`$ up to subpowers. For fixed $`p`$, a projected path has $`\lesssim1`$ lifts to the graph of that $`p`$ by the fixed projected edge bound of §2.

Assign the integer record

```math
A=q w,\qquad B=r u,\qquad
C=w(q J_r-r J_q)+r(w J_u-u J_w) \tag{15}
```

to each projected path. Every auxiliary label giving this path satisfies

```math
A c_p(v_0)-B c_p(v_2)+C\equiv0\pmod{p^\sharp}. \tag{16}
```

Indeed by (13) the first two edges give

```math
r(c_p(v_1)+J_q)\equiv q(c_p(v_0)+J_r)\pmod{p^\sharp},
```

since their branch $`I`$ is shared at the intervening left vertex. The second two give the same identity with $`u,w,v_1,v_2`$ in place of $`r,q,v_0,v_1`$. Eliminate $`c_p(v_1)`$.

## 4. Projective triples

For fixed endpoints $`v_0,v_2`$ take the projective point

```math
(A:-B:C)
```

of a projected path. Its primitive height is at most $`P^4`$ for large $`P`$. We have $`(A,B)\lesssim1`$ by (3) and the distinct large primes. Thus there are subpower choices for the record given the point, and primitive reduction preserves (16) since $`p^\sharp`$ is prime and different from the four primes used on the path. Each record then leaves subpower choices of path. Indeed factor the two products. Modulo $`r^\sharp`$ the integer $`C`$ fixes $`J_r`$ since its coefficient $`w q`$ is a unit and all other terms vanish. Modulo $`w^\sharp`$ it likewise fixes $`J_w`$. Thus the two branches have subpower choices by (3) and the size bounds $`|J_r|,|J_w|\lesssim P`$. At the specified endpoint bins this fixes $`y_1,y_2`$ up to subpower choices, using the spacing of original bins and the defining accuracy $`\lesssim P/Y`$ of the branches. The middle bin then has subpower choices as well.

At each endpoint pair and point choose just one projected path with the most auxiliary labels, losing a subpower in (14). Use as incidences of the selected path only its actual auxiliary labels, choosing one lifted path per such label. Keep a common dyadic scale $`P^{\eta+o(1)}`$ for the number of incidences per selected path, then a common dyadic scale $`P^{m+o(1)}`$ for the number of selected paths at an endpoint pair, still retaining

```math
\gtrsim P R P^{-2\tau}(P\ell)^2
```

incidences. As throughout, the exponents denote limits on subsequences. We have

```math
1-2T\le\eta\le1,\qquad m+\eta\ge3-a+2\tau. \tag{17}
```

Indeed the ratio in (14) to $`R P^{4-2\tau}`$ has exponent $`1-2T`$ by (5). The ratio to $`(R P^{-2\tau})^2`$ is $`P^{3+2\tau}\ell^2/R=P^{5+2\tau}/K`$, of exponent $`3-a+2\tau`$. These use the bounds on all projected paths and on all ordered endpoint pairs, respectively. In particular by (6),

```math
\eta>1/2,\qquad m-3(1-\eta)\ge2\eta-a+2\tau>0. \tag{18}
```

We next [deduce ordinary lines](lines.md) from the congruences at the auxiliary primes.
