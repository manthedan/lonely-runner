# Fibers over the shared label

[Main results and proof index](README.md)

Assume the contrary in Theorem 1. It is enough to exclude the small difference set at $`x`$. Indeed [Raw Normals, Theorem 3](../raw-normals/lists.md#1-transfer-theorem) transfers the prediction of $`c`$ to lists of values of $`a`$ at $`x,y`$, still of total size $`\lesssim N^2`$ on a large subfamily. In that theorem the bound on each individual weight follows from (2) with $`d=|c|`$, the pair-height condition from (1) and the fact that the largest two labels have the same exponent after division by $`G`$. Choose a sufficiently slowly adjusted subpower factor in the larger lists so the error is negligible against the original weight. Now interchange $`x,z`$, restricting to one sign and adjusting the lists for the choice of positive first coefficient.

## 1. Normalization and grids

Fix $`G`$ and divide all labels by it while retaining a large family. Indeed let $`n_G`$ be the largest count of multiples of $`G`$ in the three lists. We have $`\sum_G n_G\lesssim N`$ by divisors. Records with that triple gcd have weight $`\lesssim n_G^2`$ by (2) at $`d=1`$. Thus some $`G`$ with $`n_G\gtrsim N`$ gives weight $`\gtrsim N^2`$.

Write $`X,Y,Z`$ for the divided lists, $`|X-X|\lesssim N`$. Use the same letters $`x,y,z`$ for their labels. Bounds (2) and the predictions are unchanged. We have

```math
(x,y),(y,z),(z,x)\lesssim1,\qquad
\max(x,y),\max(y,z),\max(z,x)\asymp_*D=N^\mu.
```

Also require $`(a,y)\lesssim1`$ on the retained records. At fixed $`y,z`$ divisors $`d\mid y`$ above $`N^\epsilon`$ cost $`\lesssim N^{-\epsilon}`$ in (2) for $`a`$ by the divisor bound. Let $`\epsilon\to0`$ slowly. We can and do restrict to coefficients bounded by a single integer $`H_0\asymp_*H`$.

We record a grid exclusion for any further restriction. The $`y`$ labels on a grid $`g[1,L]`$ with $`g\in\mathbb N`$, $`L\lesssim N`$, cannot support a large family. To see this, fix contributing $`x,z`$ and consider

```math
g\mid ax+cz,\qquad 0<|a x+c z|\le H_0 g L.
```

The lattice in $`(a,c)`$ has index $`g`$ since $`(x,z,g)=1`$. Its points used here are in a square of side $`2 H_0`$ cut by the indicated strip including zero. Its area is $`\lesssim H^2 g N/D`$. If the points span the plane, there are $`\lesssim H^2 N/D`$ by triangulation of the convex hull with zero included, since all triangles have area at least $`g/2`$. Each point fixes $`by\ne0`$ and thus has subpower many possibilities by divisors. This costs weight $`\lesssim H N/D`$ by the individual bound.

If the points span a line through zero, write $`(a,c)=t(u,v)`$ with $`u,v`$ primitive. Then $`(b,t)=1`$ and hence $`b\mid ux+vz\ne0`$. This gives subpower many $`b`$, costing $`\lesssim1/H`$ by (2) at $`x,z`$. Either bound saves a power, proving the exclusion after summation.

## 2. Many classes

Use [the transfer](../raw-normals/lists.md#1-transfer-theorem) on this normalized family to prescribe values of $`a`$ at $`x,y`$ with total list size $`\lesssim N^2`$, retaining a large family. As before, the subpower enlargement in the transfer can be chosen to make its exception negligible. The pairs $`x,y`$ with more than $`N^\epsilon`$ entries cost $`\lesssim N^{2-\epsilon}`$ by (2) at $`d=1`$. Thus we may impose a subpower maximum on the list size by a diagonal choice. Also discard all $`y`$ with total remaining weight below half the current weight divided by $`N`$, so each participating $`y`$ carries weight $`\gtrsim N`$ in this family.

At each $`y`$ group the participating pairs $`(x,a)`$ by

```math
(a x\bmod y,\ \lfloor a x/(y H_0)\rfloor).
```

Write $`i`$ for such a class with its $`y`$ and let $`k_i`$ be its size. Let $`l_i`$ count the listed pairs $`(z,c)`$ used at $`y`$ for which $`-cz`$ is in the specified residue and $`-cz/(yH_0)`$ is within one of some point of the specified unit interval. Thus each $`(y,z,c)`$ can be counted at most three times. We have

```math
\sum_i k_i^2\lesssim N^2 H,\qquad
\sum_i l_i^2\lesssim N^2 H,\qquad
\sum_i l_i\lesssim N^2. \tag{4}
```

The first estimate is [Raw Normals (9)](../raw-normals/lists.md#1-transfer-theorem). For the second one can apply that estimate to the analogous classes of $`(-cz)`$, allowing both signs of $`-c`$. Each $`l_i`$ uses only its corresponding class and the two adjacent intervals at the same residue, and each such class enters at most three times. The third estimate uses the list bound.

Each pair chosen on both sides determines $`b`$. Hence class $`i`$ contributes weight $`\lesssim k_i l_i/H`$. In particular, by the third bound of (4) we may restrict to $`k_i\gtrsim H`$ retaining a large family. Also $`\sum_i l_i^2`$ and $`\sum_i k_i^2`$ above do not by themselves bound the largest $`k_i`$. For this we use that each individual $`y,z`$ has total weight $`\lesssim1`$ by (2). For classes $`k_i\ge H N^\epsilon`$ there are at most $`\lesssim N^{2-2\epsilon}/H`$ indices by (4). The total weight here is bounded by $`\lesssim\sum l_i\lesssim N^{2-\epsilon}`$ on those indices by Cauchy. Thus we may take $`k_i\asymp_*H`$. Again by Cauchy applied to the $`l_i`$, we need $`\gtrsim N^2/H`$ such classes.

Within each retained class we have $`\gtrsim H`$ different denominators $`a`$. In fact, at a fixed $`a`$, any two participating labels $`x,x'`$ satisfy

```math
a(x-x')=j y,\qquad |j|\le H_0,\qquad a/(a,y)\mid j.
```

As $`a\asymp_*H`$ and $`(a,y)\lesssim1`$, only subpower many $`j`$ are possible. The same class can therefore be represented by $`\gtrsim H`$ pairs $`(a,x)`$ with distinct $`a`$.

By the list bound at $`x,y`$ we have $`\sum_{i\text{ at }y} k_i\lesssim N`$ for each $`y`$. Consequently we have $`\gtrsim N`$ different $`y`$, each with $`\asymp_* W`$ retained classes, where

```math
W=N/H.
```

## 3. Passing to units

For each of these $`y`$ separately, keep $`\gtrsim W`$ classes and $`\gtrsim H`$ different denominators in each on which $`(a,y)=d_1`$ and $`(x,y)=d_2`$ are fixed at this $`y`$. Both values are subpower, so this is a pigeonhole selection first within each class and then over classes. Set

```math
m=y/d_1,\quad e=(m,d_2),\quad n=m/e,\quad
A=a/d_1,\quad u=x/e,\quad L=\max(1,D/n).
```

Thus $`A,u`$ are units modulo $`n`$. We use $`\mathcal X=\{x/e:x\in X,\ e\mid x\}`$ at this $`y`$, with $`|\mathcal X-\mathcal X|\lesssim N`$, and $`nL\asymp_*D`$.

Within each class choose a representative $`r=A u`$ from one pair. The other pairs give

```math
A u\equiv r\bmod n,\qquad |A u-r|\le H_0 n.
```

The representatives of different classes are distinct. At fixed $`A`$ the label $`u`$ thus specifies the original class. Call this set of representatives $`R`$. We have

```math
\begin{gathered}
|R|\asymp_*W,\qquad (r,n)=1,\qquad 0<r\lesssim H D,\\
\text{at each }r\in R\text{ there are }\gtrsim H
\text{ distinct integers }A\asymp_*H,\quad (A,n)=1,\\
u=u(r,A)\in\mathcal X,\qquad
u\equiv r/A\bmod n,\qquad |u-r/A|\lesssim n.
\end{gathered} \tag{5}
```

Congruences of rationals here and below always have denominators prime to the modulus.
