# The endpoint for prime-index lattices

Here $`\lesssim,\gtrsim,\asymp_*`$ allow uniform factors $`P^{o(1)}`$, with $`P\to\infty`$. For a vector $`v`$ and integer $`L\ge1`$ write $`v[-L,L]`$ for the multiples of $`v`$ with integer coefficients of absolute value at most $`L`$.

**Lemma.** Let $`\Lambda`$ be a planar lattice and $`B`$ a centered parallelogram with

```math
|B|/\det\Lambda\lesssim P^{3/2}. \tag{L1}
```

Take a set $`\mathcal L`$ of $`\lesssim P`$ different sublattices of $`\Lambda`$ of prime indices $`q\asymp_*P`$. The primes may repeat. Let $`Y\subset B`$ consist of $`\lesssim P`$ nonzero primitive vectors of $`\Lambda`$, no two proportional. Then one cannot have

```math
\sum_{L\in\mathcal L}|Y\cap L|
\gtrsim P^{3/2}. \tag{L2}
```

## 1. Choosing the two basis directions

Suppose (L2) holds. By an invertible change of coordinates take $`B=[-1,1]^2`$. Every two distinct $`L,L'\in\mathcal L`$ satisfy

```math
\det(L\cap L')\gtrsim P^{1/2}. \tag{L3}
```

Indeed if the indices are different then they are coprime, and at the same prime the sublattices pull back distinct lines in $`\Lambda/q\Lambda`$. Either way the intersection index is the product. Consequently two nonproportional vectors of $`B`$ cannot both lie in two of these lattices.

At any lattice supporting at least two points of $`Y`$, choose a shortest nonzero vector $`s`$ in Euclidean norm, extend it to a lattice basis $`s,t`$, and reduce the component of $`t`$ along $`s`$ to at most $`|s|/2`$ in absolute length. Their angle has sine at least $`\sqrt3/2`$ by minimality. Both lengths are bounded, since a vector of $`Y\cap L`$ outside the span of $`s`$ bounds the perpendicular component of $`t`$. Thus for lengths $`I\asymp1/|s|,\ J\asymp1/|t|`$ we have

```math
Y\cap L\subset Q_L=s[-I,I]+t[-J,J],\qquad
I\ge J\ge1,\qquad I J\ll1/\det L\lesssim P^{1/2}. \tag{L4}
```

In particular each lattice supports $`\lesssim P^{1/2}`$ points, including the cases of zero or one point.

Use dyadic choices and subsequences, retaining (L2), to take $`I,J`$ common with

```math
I\asymp_*P^\lambda,\qquad
J\asymp_*P^{1/2-\lambda},\qquad
1/4\le\lambda\le1/2.
```

Discard points of degree below a sufficiently small subpower fraction of $`P^{1/2}`$, and then lattices supporting fewer than a sufficiently small subpower fraction of $`P^{1/2}`$ remaining points. This leaves $`\gtrsim P`$ lattices. Keep the original lattice family at this scale available for later use, so every remaining point still belongs to $`\gtrsim P^{1/2}`$ of them.

## 2. A subset with few differences

Each retained lattice gives a subset $`A`$ of the coefficient box in (L4), with $`|A|\gtrsim I J`$. We show that $`\gtrsim(I J)^2`$ ordered pairs of different members occur in triples of different members in arithmetic positions with subpower coefficients. This argument permits arbitrary subpower losses in the density.

Take a common integer $`Z\lesssim1`$ tending to infinity with $`Z|A|/(I J)\to\infty`$ uniformly. Choose nonzero integer steps $`d=(d_1,d_2)`$ with $`|d_1|\le I/Z,\ |d_2|\le J/Z`$. There are $`\gtrsim I J`$ choices since $`I`$ grows by a power. For every step,

```math
\sum_{x\in[-2I,2I]\times[-2J,2J]}
\#\{i\in[1,Z]:x+i d\in A\}=Z|A|,
```

using integer starts and indices. Thus $`\gtrsim I J`$ starts give at least three such indices. For each successful choice use one ordered triple $`i<j<k`$. The first two points and $`i,j`$ recover the start and step.

Map back by the basis of the lattice. Any two distinct points identify at most one lattice by (L3). By pigeonholing $`i,j,k`$ there are $`\gtrsim P^2`$ pairs $`v,w\in Y`$ among the retained points with

```math
a v+b w\in cY
```

for fixed nonzero integers $`a,b,c`$, where $`cY`$ here means scalar multiplication. Indeed use $`(j-i)(x+k d)=(j-k)(x+i d)+(k-i)(x+j d)`$.

This gives a subset $`Y_0`$ of the retained points with $`|Y_0|\gtrsim P`$ and $`|Y_0-Y_0|\lesssim P`$. Here are details of the dense sum argument. Use the bipartite graph on the two copies specified by the pairs. Declare two left points poor if they have fewer than $`P/Q`$ common neighbors, where $`Q\lesssim1`$ can be taken sufficiently large. A uniform right neighborhood has expected size $`\gtrsim P`$ and expected number of ordered poor pairs at most $`P^2 P^{o(1)}/Q`$, with the losses independent of $`Q`$. Taking $`Q`$ large enough we can choose a neighborhood $`U`$ of size $`\gtrsim P`$ with fewer than $`|U|^2/16`$ poor pairs. Indeed the probability of size at least half its expectation is at least a subpower fraction by the upper bound on its size. Keep as $`Y_0`$ the members poor with at most $`|U|/4`$ others. Any two of them have $`\gtrsim P^3`$ paths of length four between them through this graph, by choosing a member of $`U`$ nonpoor with each endpoint. The alternating sum of the four edge values gives $`a`$ times the difference. At a fixed first point the values determine the path. Using one endpoint pair per difference proves the claim.

Return to the full lattice family at the chosen scale in §1. The degree lower bound shows we can keep $`\gtrsim P`$ lattices each with

```math
|Y_0\cap L|\gtrsim P^{1/2}.
```

After another cut, we have $`\gtrsim P`$ lattices each with this many points belonging to at least two kept lattices. Indeed the points of degree one account for only $`\lesssim P`$ incidences.

For any fixed number $`m`$ of the kept lattices,

```math
|Q_{L_1}+\cdots+Q_{L_m}|\lesssim P. \tag{L5}
```

To see this, $`S=Y_0\cap L`$ is contained in $`Q_L`$ with $`|S+Q_L|\lesssim |S|`$ by (L4). For finite $`U`$ we have $`|U+Q_L||S|\le |U-S|\,|S+Q_L|`$, by representing each sum once and inserting every member of $`S`$. Iterate, using the [Plünnecke–Ruzsa bound](../common-residues/tools.md#2-small-sumsets) on fixed sums and differences of $`Y_0`$.

## 3. Two lattices giving a large sum

Take two kept lattices $`L_1,L_2`$ sharing a point $`y\in Y_0`$ with $`|y|\gtrsim1`$. Indeed choose $`L_1`$ with $`\gtrsim P^{1/2}`$ points having a partner lattice, then take a largest such point in norm. The number of vectors in $`Q_{L_1}`$ of norm at most $`\delta`$ is $`O((1+\delta I)(1+\delta J))`$ by the angle bound. Thus that largest norm cannot be power small.

Write $`g=(s_1,t_1,s_2,t_2)`$ for the ordered basis vectors and $`M=(I,J,I,J)`$ for their side lengths. Use $`g\cdot v`$ for the corresponding vector sum at any four coefficients $`v`$. Write

```math
y=s_1 z_1+t_1 z_2=-s_2 z_3-t_2 z_4,\qquad
z\in\mathbb Z^4,\qquad |z_i|\le M_i.
```

The only integral relations $`g\cdot v=0`$ with $`|v_i|\lesssim M_i`$ are integer multiples of $`z`$. Indeed the common vector of the two basis representations is of subpower norm, hence proportional to $`y`$ by (L3). It is an integral multiple by primitivity, and each basis representation is unique. Also $`|z_i|\gtrsim M_i`$ for at least one $`i`$ by the norm of $`y`$. Consequently

```math
Q=Q_{L_1}+Q_{L_2},\qquad |Q|\asymp_*P,
```

since each element has only subpower many representations.

The coordinate $`z_2`$ is nonzero. Otherwise $`y=z_1 s_1`$ with $`|z_1|=1`$ by primitivity, whereas $`|s_1|\asymp1/I`$ saves a power.

## 4. All the long-side steps

For the first basis vector $`s`$ of any kept lattice, (L5) gives $`|Q+s[-I,I]|\lesssim P`$. Some point has $`\gtrsim I`$ representations as $`x+n s`$ with $`x\in Q`$. Subtract a fixed one. There is a set of $`\gtrsim I`$ integral tuples $`(n,v)`$ containing zero, with distinct $`n`$, such that

```math
n s=g\cdot v,\qquad |n|\le2I,\quad |v_i|\le2M_i.
```

In the quotient by the real line spanned by $`(0,z)`$ these tuples are collinear. Indeed, project by any linear map with that kernel. If the image spans dimension at least two, project further to the plane so that the finite set maps injectively and remains noncollinear. Triangulate its convex hull using every image point, giving at least the number of points minus two triangles. In each dilated triangle, positive integer combinations of its three vertices with coefficient sum $`m\ge4`$ give $`\binom{m-1}2`$ distinct interior sums, disjoint between triangles. For any integer $`m\lesssim1`$ the projected sums are determined by their first coordinate $`n`$ before projection. Indeed differences with that coordinate zero are multiples of $`(0,z)`$ by §3. Thus there are only $`O(m I)`$ such sums. Taking $`m`$ a sufficiently large subpower multiple of the ratio of $`I`$ to the number of tuples gives a contradiction.

Hence all projections are proportional to the first coordinate. Take a tuple with $`|n|\gtrsim I`$ and put $`w=v/n`$ from that tuple, so $`|w_i|\lesssim M_i/I`$. Using the difference of a nearest pair of first coordinates we get an integer $`1\le d\lesssim1`$, a vector $`a\in\mathbb Z^4`$ and a real $`r`$ with

```math
d s=g\cdot a,\qquad a=d w+r z,\qquad
|a_i|\le4M_i.
```

In particular $`|r|\lesssim1`$ by the large coordinate of $`z`$. As $`z_2\ne0`$, there are $`\lesssim |z_2|`$ choices for $`a_2`$. For each,

```math
|r-a_2/z_2|\lesssim J/(I|z_2|).
```

All the resulting $`r`$ lie in a union of $`\lesssim J`$ intervals of length $`1/I`$. Each such interval gives only subpower many choices for $`a`$ by $`|a_i-r z_i|\lesssim M_i/I`$ and $`M_i\le I`$. We conclude that the number of possible $`s`$ is

```math
\lesssim J\lesssim P^{1/4}. \tag{L6}
```

For fixed $`s`$ and a kept lattice $`L`$ with that first basis vector, all but at most one of the $`\gtrsim P^{1/2}`$ points of $`Y_0\cap L`$ are nonproportional to $`s`$. Each such point $`x`$ gives a nonzero integer

```math
\det(s,x)/\det\Lambda
```

of polynomial size by (L1), divisible by the prime index $`q`$ of $`L`$. For fixed $`x`$ there are subpower many such primes, and for each prime only one possible lattice containing $`x`$ since it is primitive in $`\Lambda`$. Thus a single $`s`$ accounts for $`\lesssim P^{1/2}`$ lattices. Together with (L6) this contradicts the $`\gtrsim P`$ kept lattices and proves the lemma.
