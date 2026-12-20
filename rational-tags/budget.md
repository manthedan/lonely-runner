# Two alternating products

[Main results and proof index](README.md)

We use all the matched edges of [Branches §3](branches.md#3-the-assignments). Count a record for each $`(v,p,y)`$ there. These records involve both original edges witnessing $`(p,y)`$, one for each $`a_i`$.

## 1. A graph of rational values

A left vertex $`B=(b,f)`$ consists of an original bin and a rational assigned to it in (6). Its weight $`w(B)`$ is the number of original edges at $`b`$ with $`f\equiv-I\bmod p`$. We have

```math
P^\rho\lesssim w(B)\lesssim P,\qquad
\sum_{B:\,b\ \mathrm{fixed}} w(B)\lesssim P^{1+t},\qquad
\#\{B\}\lesssim R P^{1+t-\rho}. \tag{7}
```

Indeed at the right vertex giving $`f`$, each original edge determines $`y`$ up to subpower choices since $`r_i`$ is fixed. The class at $`f`$ has subpower many edges per prime, since $`I`$ is fixed modulo $`p`$ and $`x`$ then determined within $`\lesssim1/X`$ up to subpower choices. Any two classes at $`b`$ meet on subpower many edges by a nonzero cross determinant of polynomial size. If $`m_b`$ classes at $`b`$ have total weight $`S_b`$, Cauchy–Schwarz over the edges gives

```math
S_b^2\lesssim P^{1+t}(S_b+m_b^2),\qquad
S_b\gtrsim m_b P^\rho.
```

Since $`2\rho>1+t`$ we can absorb the second term, proving (7). The total membership of edges in more than one class at this bin is $`\lesssim m_b^2\lesssim P^{2+2t-2\rho}`$, saving a power against $`P^{1+t}`$.

Join both left vertices from a record to $`C=(z,g_v)`$, with edge labels $`r_i`$ respectively. Use each labeled edge just once in the graph, retaining its records for counting. At fixed $`B,r`$ there are subpower choices for $`C`$ by spacing and (6). At fixed $`C,r`$ there are subpower choices for $`B`$ by the cap at $`z,r`$ and (6). A graph edge is used in $`\lesssim w(B)P^c`$ records. Indeed after choosing the original edge at $`B`$, the neighbor $`(p,y)`$ is fixed up to subpowers, leaving $`\lesssim P^c`$ choices of the other vertex $`a_i`$ by (1) and the adjacency cap.

The number of records is

```math
\asymp_* R P^{2-D+\rho}= R P^{2+t+c}.
```

Delete all edges with $`r`$ dividing the denominator of $`f`$. By (7) and the bounded number of prime divisors at this scale per $`f`$, this loses a power against that count. Prune to degrees $`\gtrsim P`$ at $`B`$ and $`\gtrsim P^c`$ at $`C`$, keeping the exponent of the records. In detail, take a sufficiently small subpower factor $`\theta`$. A left vertex deleted at degree below $`\theta P`$ costs $`\lesssim\theta w(B)P^{1+c}`$ records. At a right vertex deleted at degree below $`\theta P^c`$, each incident edge can now cost at most $`\lesssim w(B)\theta P^c`$ surviving records. This uses the same choice of original edge followed by a choice of the other graph edge at this $`C`$. Each edge is charged at most once on the right, and there are $`\lesssim P`$ edges at each $`B`$. Both totals are therefore small by (7). Records are discarded as soon as one of their two edges is deleted.

On the surviving graph

```math
\sum_B w(B)\gtrsim R P^{1+t}\asymp_*K\ell \tag{8}
```

by the cost per edge and the left degree upper bound. Every graph edge preserves the reduced denominator by (6).

## 2. Four edges with one denominator

Use real displacements

```math
\lambda_B=Y(b-f),\qquad \lambda_C=Q(z-g_v).
```

Then $`\lambda_C=(r/P)\lambda_B+O(P^{o(1)})`$ along an edge. Thus $`\max(1,|\lambda|)`$ is comparable up to subpowers at bounded graph distance. Choose a dyadic band $`\max(1,|\lambda_B|)\asymp U`$ of starting vertices preserving (8). Use the entire pruned graph for all subsequent steps. Let $`\mathcal D`$ be the set of distinct denominators in the starting band.

From a starting vertex $`B`$ of denominator $`d`$, take $`\gtrsim P^{2+2c}`$ paths of four edges with distinct primes $`r_1,r_2,r_3,r_4`$ in that order. This follows from the degrees, $`c>0`$ and the fixed label bounds. At the endpoint $`B'=(b',f')`$ put $`A=r_1r_3`$, $`A'=r_2r_4`$. By (6) on the two successive pairs of edges and the displacement comparison,

```math
A f-A'f'\in\mathbb Z,\qquad
|A\lambda_B-A'\lambda_{B'}|\lesssim P^2,\qquad
(A,A')=1,\qquad A,A'\lesssim P^2. \tag{9}
```

For this endpoint the first condition is an index $`d`$ congruence in $`(A,A')`$ since $`f,f'`$ both have denominator $`d`$. The remaining size bounds cut out a region of area $`\lesssim P^4/U`$ using the coefficient $`\lambda_B`$ if $`U>1`$, or just the box otherwise. The number of product pairs is $`\lesssim1+P^4/(dU)`$. For two or more independent vectors, triangulate with the origin in the symmetric region, where each triangle has area at least $`d/2`$. In rank one use coprimality. There are subpower choices of path for each pair by factoring the two products, ordering their primes and applying the fixed label bounds.

Let $`M_d`$ count all left vertices of denominator $`d`$. We have

```math
M_d\lesssim P^{k+1-t-\rho}\le P^{2+2c-\epsilon}
```

for some fixed $`\epsilon>0`$ by (3), (7) and $`k\le3`$. Thus the additive one in the product count cannot account for the paths. It follows that $`dU\lesssim M_d P^{2-2c}`$. Sum once per denominator and use (7) to obtain

```math
\sum_{d\in\mathcal D} dU
  \lesssim P^{k+3-t-\rho-2c}
  \le P^{-\epsilon'}\sqrt{K X} \tag{10}
```

for some fixed $`\epsilon'>0`$, since $`\sqrt{K X}\asymp_*P^{k+5/6}`$ and $`t+\rho+2c>13/6`$.

## 3. One value at a row

Keep the original edges counted by the weights in the starting band. These number $`\gtrsim K\ell`$ even discarding edges belonging to multiple classes, by (7)–(8) and the multiple membership estimate. An edge at $`(b,f)`$ gives the real approximation

```math
f_x=(f+I)/p,\qquad |x-f_x|\lesssim U/X. \tag{11}
```

Its reduced denominator is exactly the denominator $`d`$ of $`f`$. Indeed $`p`$ is a unit modulo $`d`$ and divides the numerator of $`f+I`$ over $`d`$, which is coprime to $`d`$. Also $`U/X`$ saves a power by (10), so these fractions lie in $`[-1,2]`$.

If two different fractions at one row have denominators $`d,d'\in\mathcal D`$, their cross determinant is nonzero, divisible by $`(d,d')`$, and of size $`\lesssim dd'U/X`$. For each such determinant there are $`O((d,d'))`$ choices for the two fractions in $`[-1,2]`$, by solving the linear equation in their numerators. Thus there are $`\lesssim dd'U/X`$ pairs at these denominators, each accounting for $`\lesssim U`$ rows by spacing. The number of rows with two different fractions is

```math
\lesssim X^{-1}\left(\sum_{d\in\mathcal D}dU\right)^2,
```

saving a power against $`K`$. Delete all their edges, at most $`\lesssim\ell`$ per row. We retain $`\gtrsim K\ell`$ original edges on which (11) gives a single rational $`f_x`$ at each row for [a new choice of pairs](closure.md).
