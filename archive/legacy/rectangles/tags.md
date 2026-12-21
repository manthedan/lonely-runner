# Two tags on the same path

[Main results and proof index](README.md)

Use [Systems](systems.md). Make all selections and counts inside a sequence, retaining its fixed power hypotheses. Use (12) for comparisons on taking outer limits.

## 1. An endpoint carrying many tags

Take ordered pairs of distinct tags $`r,s`$ from one retained path class with the chosen paths and prime $`p`$. At each outer endpoint we can require $`\gtrsim P`$ labels incident to both lifted rows there in their respective regularized systems. Indeed write $`Q_{r,i}`$ for the labels at endpoint $`i=1,2`$ of the path of tag $`r`$. In each class count membership in $`Q_{r,1}\times Q_{r,2}`$ by Cauchy over the $`\lesssim P^2`$ label pairs. Thus

```math
\sum_{r,s}|Q_{r,1}\cap Q_{s,1}|\,|Q_{r,2}\cap Q_{s,2}|
\gtrsim P^{2+2d}
```

by the left degree and the fixed-label bound. The diagonal costs $`\lesssim P^{2+d}`$, negligible since $`d>0`$ for all sufficiently late sequences by (12). Thus we retain $`\gtrsim P^{2d}`$ ordered pairs per class. The resulting collection has size $`\asymp_*P^n`$, where

```math
n=2+k+2J+d.
```

Use three projections of this collection. One gives the triple $`(p,r,s)`$, the others give this triple together with the two lifted rows at endpoint $`i`$ for $`i=1,2`$. Call the latter data a tagged endpoint. Retain a dyadic band of multiplicities for each projection by simultaneous pigeonholing, preserving the count exponent. Write the numbers of distinct projected elements as

```math
P^{2+c},\qquad P^{2+k+A_1},\qquad P^{2+k+A_2} \tag{13}
```

up to subpowers. Each is also an upper exponent for the number of elements in its band before the final cut. Indeed dividing the full count by the common multiplicity gives an upper bound attained up to subpowers after the cut.

The following bounds hold for the retained projections.

* At fixed $`p,r`$ there are $`\lesssim P^c`$ choices of $`s`$. Indeed a single system contributes $`\lesssim P^{k+2J}`$ paths and each path $`\lesssim P^d`$ tag choices. Divide by the lower multiplicity $`\gtrsim P^{n-2-c}`$ of a triple. The same holds interchanging $`r,s`$.
* At fixed $`p,r`$ and fixed lifted row at endpoint $`i`$ of the path with tag $`r`$, there are $`\lesssim P^{A_i}`$ tagged endpoints. Use $`\lesssim P^{2J+d}`$ choices before the cut by the degrees, dividing by $`\gtrsim P^{n-2-k-A_i}`$.
* At a fixed triple there are $`\lesssim P^{k-e_i}`$ tagged endpoints in position $`i`$, with $`e_i=c-A_i`$. Divide the upper multiplicity of the triple by the lower multiplicity of a tagged endpoint. Also there are $`\lesssim K`$ possibilities at each triple. Indeed the row in the first system determines a location at scale $`1/T`$ for the row in the second by agreement of the first digits. Thus $`e_i\ge0`$ by the total counts.

At a fixed triple with both tagged endpoints fixed, the path count is $`\lesssim P^g`$ in the system $`(r,p)`$ by the record bound. Each such path prescribes the other tag's path, by equivalence and our single choice per class and tag. Consequently

```math
2+k+2J+d\le 2+c+2k-e_1-e_2+g.
```

Choose the larger $`A=A_i`$ and put $`e=c-A`$. Thus $`2A\ge c+d+G-g`$. In particular in the **outer limit**

```math
e\le A-d. \tag{14}
```

## 2. New edges

Work at the chosen endpoint, using a graph in each triple $`(p,r,s)`$. Use the tagged endpoints as left vertices and use their first system's representatives $`u`$ in (10). As right vertices use the original right representatives $`v`$ from that same system $`(r,p)`$. For a tagged endpoint use **all** labels incident to both rows of this tagged endpoint, choosing the edge from its first system. By §1 there are $`\asymp_*P`$ edges per tagged endpoint. Retain just one per such label. Thus the total edge count has exponent $`3+k+A`$, and a fixed original edge from any one first system accounts for at most $`\lesssim P^A`$ of the new edges by the second bound after (13). Within a fixed triple the multiplicity of that edge is subpower by the last bound's local argument.

The local counts at resolutions $`T,X`$, subpower multiplicity at fixed label on each side, and the original edge equations with their branches all hold within the triple. For each edge at $`v`$, at the other system's edge with the same label the right vertex differs by $`\lesssim1/X`$ on the circle by (10), the fixed digit and the common first row. It follows that throughout an interval of radius $`1/X`$ about $`v`$,

```math
p v',r v',s v'\in B.
```

The bound (11) applies there to both systems by the slack specified in [Systems §2](systems.md#2-bounds-on-the-fibers).

Keep common scales of the number of edges per triple and right degrees, retaining the full edge exponent. This is possible by logarithmic pigeonholing and pruning as in [Active Lifts, Dense §1](../active-lifts/dense.md#1-paired-edges-at-full-count). There are still $`\gtrsim P^{2+c}`$ triples, because the left count per triple is bounded by $`\lesssim P^{k-e}`$. The left count and degree exponents are $`k-e,1`$. Write the right degree and count exponents as

```math
\rho-b,\qquad k+1-\rho-e+b, \tag{15}
```

where $`b\ge0`$ by the original right degree bound.

## 3. Using the rectangles

Across the new graphs a right vertex from a fixed original system occurs at most $`\lesssim P^\beta`$ times by $`D(v)`$ in (11). Each original system has $`\lesssim P^{k+1-\rho}`$ right vertices. Comparing the totals with (15) gives $`A+b\le\beta`$.

Take a diagonal sequence. In the outer limit use $`z=\beta=1/3`$ and $`\rho=1-z`$. For each triple take as $`V`$ the union of the above right intervals. By (15) and the local bound these have measure

```math
|V|\gtrsim P^{k+z-e+b}/X\asymp_*\alpha^2 P^{-(e-b)}.
```

Now $`e-b\ge0`$ by the first bound on $`|V|`$ in [Rectangles §2](products.md#2-a-product-of-two-fibers). The triple multiplicities from (13) meet the hypotheses there. The fourth moment bound (3) holds on this diagonal sequence since $`\Delta\to0`$ and we take sufficiently late instances to preserve the subpower factors throughout. Thus [Lemma 4](products.md#2-a-product-of-two-fibers) gives, together with our other bounds,

```math
3(e-b)\ge z,\qquad e\le A-d,\qquad A+b\le z. \tag{16}
```

In particular $`e+ b\le z-d`$, so $`e-b\ge z/3`$ implies $`b\le z/3-d/2`$. Hence

```math
e>2 b,\qquad \rho-b> 1/2 \tag{17}
```

with fixed positive gaps in the outer limit. In the right inequality we used $`1-4z/3=5/9`$.
