# Counting two multipliers at fixed outputs

[Main results and proof index](README.md)

We work on the circle, using polynomial scales in $`N`$ and uniform $`N^{o(1)}`$ losses in $`\lesssim,\gtrsim,\asymp_*`$. We use the [assignment bound](../dense-completion/assignments.md#1-an-assignment-ratio) for a set of $`\lesssim K`$ points at resolution $`1/X`$. For some fixed $`c>0`$, every family of pairs $`(q,U)`$ of positive integers $`q`$ and real $`U\ge1`$ covers at most

```math
\lesssim N^{-c}(K+\sum qU)
```

points by the arcs of radii $`U/X`$ about fractions at these denominators. Denominators may be unreduced.

## 1. The forward lemma

Take $`Y=DT,\ J B^2=W D^2`$ with $`1\le B\le D`$ up to subpowers, and assume for some fixed $`\epsilon>0`$

```math
B\ge N^\epsilon,\qquad W\le D^2 N^{-\epsilon},
  \qquad W D/T\le N^{-\epsilon}. \tag{1}
```

Take sets of $`\lesssim J`$ points $`y`$ at spacing $`\gtrsim1/Y`$ and $`\lesssim W`$ points $`w`$ at spacing $`\gtrsim1/T`$. Use any primes $`p\in[D,2D]`$. Edges $`(y,p,w)`$ satisfy

```math
\|p y-w\|\lesssim 1/T. \tag{2}
```

**Lemma.** If either set satisfies the assignment bound at its indicated size and resolution, there cannot be $`\gtrsim J B`$ different edges.

The argument handles the case of more primes than the square root of the number of outputs by counting pairs of edges out of one input. We first recall the projection estimate including its mean.

For any sublists of size $`J_1,W_1`$ the number of edges is

```math
\lesssim D\sqrt{J_1 W_1}+J_1 W_1 D/T
\ \lesssim\ D\sqrt{J_1 W_1}. \tag{3}
```

Indeed the first bound is [Dense Completion (3)](../dense-completion/completion.md#1-a-centered-estimate) applied at $`Y,D`$ with subpower slack. Using output points instead of bins costs at most subpowers by spacing. That bound requires $`D/Y`$ to save a power, which follows from (1) in any nonempty case. For the second inequality $`\sqrt{J W}/T= W D/(BT)`$ saves a power. Thus both vertex counts are saturated if $`\gtrsim J B`$ edges occur.

## 2. A plane at a pair of outputs

Suppose the edge lower bound holds. We can keep $`\gtrsim J`$ inputs with $`\asymp_*B`$ edges apiece. Indeed (3) bounds the sum of degrees on any $`J_1`$ of them by $`\lesssim B\sqrt{J J_1}`$. Use a dyadic band supplying $`\gtrsim J B`$ edges. Its count must be $`\gtrsim J`$, which gives the asserted degree. Two edges from one input with different primes account for

```math
\gtrsim J B^2=W D^2 \tag{4}
```

ordered paths since at given $`y,p`$ the multiplicity is subpower.

Use fixed real representatives. For a path $`p y=w+I+O(N^{o(1)}/T)`$, $`q y=w'+I'+O(N^{o(1)}/T)`$, record

```math
(p,q,C),\qquad C=p I'-q I,\qquad
|q w-p w'-C|\lesssim D/T.
```

With fixed outputs this record determines the input up to subpower choices. For the difference of two possible inputs, its multiples by $`p,q`$ are within $`\lesssim1/T`$ of integers. Those two integers are proportional to $`p,q`$ since $`D/T`$ saves a power. By coprimality the difference is within $`\lesssim1/Y`$ of an integer.

Count **all** integer records at the outputs with $`|p|,|q|\ll D`$ and the indicated error, using common slack including all actual records. The argument is as in [Double Angles, Paths §§1–2](../double-angles/paths.md#2-rank-two). At rank three there are $`\lesssim D^3/T`$ such records by triangulation of the convex hull using all points, since each lattice tetrahedron has volume at least $`1/6`$. This costs $`\lesssim W^2 D^3/T`$, negligible by (1). Two actual records proportional in their first two entries coincide since their primes are distinct and positive and $`C`$ is then unique. Pairs with no two independent actual records therefore cost $`\lesssim W^2`$, again negligible by (1).

Keep rank two with a dyadic count $`D^2/M`$ up to constant factors of all records, retaining (4). Thus $`1\lesssim M\lesssim W`$. There are unique rational $`w^\circ,w'^\circ`$ solving

```math
q w^\circ-p w'^\circ=C
```

on the plane. With $`m`$ the least common multiple of their reduced denominators,

```math
m\lesssim M,\qquad
|w-w^\circ|,\ |w'-w'^\circ|\lesssim M/(mT). \tag{5}
```

Indeed the projected integer points lie in the lattice defined by $`q w^\circ-p w'^\circ\in\mathbb Z`$, of index $`m`$. Projecting is injective on the plane by independence of the first two coordinates of the chosen actual records. Triangulating the projected convex hull gives area $`\gtrsim m D^2/M`$. Compare first with the square of side $`O(D)`$, then with the strip

```math
|q(w-w^\circ)-p(w'-w'^\circ)|\lesssim D/T
```

inside it. This proves (5).

On each path take $`y^\circ=(w^\circ+I)/p=(w'^\circ+I')/q`$. Its denominator divides $`m`$ by coprimality, and both endpoint denominators divide that of $`y^\circ`$, so the denominator is exactly $`m`$. Also $`|y-y^\circ|\lesssim M/(m Y)`$. This rational is unique at each participating input, since the cross determinant of two choices is bounded by

```math
\lesssim M^2/Y\lesssim (W/D^2)(W D/T)=o(1).
```

For each input we can now discard the boundedly many primes dividing its $`m`$, at negligible cost to (4) by the degree bounds. Both endpoint rationals of every remaining path have **the same reduced denominator** $`m`$.

## 3. Occupancy of the denominators

Choose a sufficiently large subpower $`C_0`$ and put $`U_m=C_0 M/m\ge1`$ for all denominators in use. Let $`X_m`$ count all our output points within $`U_m/T`$ of a reduced fraction of denominator $`m`$. Each path uses two such outputs. At given output pair the count of paths is $`\lesssim D^2/M`$ and the denominator is fixed. Therefore after selecting a dyadic band of $`A`$ denominators with $`X_m\asymp X_0`$, retaining (4), we have

```math
A X_0^2\gtrsim W M. \tag{6}
```

Also $`X_0\lesssim M`$ by spacing, and

```math
A X_0\lesssim W(1+M^2/T). \tag{7}
```

This last bound counts reduced fractions at distance $`\lesssim M/(mT)`$ from a fixed output. The vectors $`(m,n)`$ belong to a centered parallelogram of area $`\lesssim M^2/T`$. Triangulation suffices in rank two. In rank one there are at most two primitive vectors.

In fact $`A X_0\lesssim W`$. Suppose on a subsequence this fails by a fixed power. Choose $`W_1\lesssim W`$ of the outputs each meeting $`\asymp_*A X_0/W_1`$ denominators of the band, by dyadic selection. On their $`1/T`$ neighborhoods we have hits of labels $`m`$ at radii $`2C_0 M/T`$, with at least this many different centers, using the reduced fractions. The mean raw count is $`\lesssim A M/T`$. Our multiplicity beats this by a fixed power since by (6) and (7)

```math
X_0\gtrsim M/(1+M^2/T),\qquad
W/T+ W M^2/T^2 \lesssim W/T+(W/D^2)(W D/T)^2
```

saves a power. Thus the [tail after deleting one center](../raw-center-tail/tail.md#1-statement), allowing subpower losses and using spacing of the outputs, gives

```math
\frac{W_1}{T}\lesssim
(A M/T)^2\left(\frac{W_1}{A X_0}\right)^3.
```

Indeed the multiplicity grows by a power and deletion removes at most one of the indicated different centers. All quantities are polynomial, so the bound with subpower losses follows by applying that theorem at arbitrarily small fixed exponents. Consequently $`A X_0^3\lesssim W^2 M^2/T`$. By (6) this implies $`X_0\lesssim W M/T`$, contradicting the power gap just proved.

We now have $`X_0\gtrsim M`$ by (6), and hence $`A M\lesssim W`$. All paths retained in (6) have both outputs covered by the pairs $`(m,U_m)`$ at scale $`T`$, and their input covered by these same pairs at scale $`Y`$. This costs $`\lesssim W\lesssim J`$. The input count is $`\gtrsim J`$ by the upper bound $`\lesssim B^2`$ on paths per input. The retained paths also use $`\gtrsim J B`$ edges, so by (3) there are $`\gtrsim W`$ outputs. This contradicts either assignment bound and finishes the lemma.
