# Rounding and the planar limit

[Main results and proof index](README.md)

We use the notation of [Sections 1–2](groups.md) and the alternatives proved in [Sections 3–5](projection.md). In particular $`b=(m-1)!`$, $`T=C_q[b]`$ and $`A`$ is the set of attained marks of the full list.

## 6. Full rank, including unbounded marks

For fixed $`\delta`$, suppose dimension three occurs infinitely often. Now $`|\ker F|`$ is bounded, so refine each class by the actual vector $`\pi g`$, with only boundedly many possibilities. Retain positive limiting masses after passing to a subsequence with fixed finite column list. Write $`Y=(y_i)`$ for the columns of these classes. A zero column would put a linear number of vectors in the bounded subgroup $`\ker F`$, contrary to the absence of short vector zeros.

In each class choose a most frequent lift modulo $`T=C_q[b]`$ of its vector. Pass to limits of the proportions outside this choice. If the limiting proportion is zero, discard those exceptions and refine further by the actual value $`g`$, again retaining positive limiting masses. There are at most $`b`$ possibilities in each such refinement. For a class with positive limiting outside proportion retain the whole class and choose a formal representative $`g_i`$ among its terms. In every other final class use its common value $`g_i`$. Reindex $`Y`$ accordingly and denote the positive limiting masses by $`\lambda_i`$. Their total still exceeds $`m+2`$.

Apply the [supported lattice theorem](../cyclic-selection/README.md#2-what-the-lattice-result-says) to $`y_i`$ in their generated lattice with marks $`n g_i\in C_q`$. For each index of the sequence it gives real counts $`0\le t_i<\lambda_i`$ with nonempty support $`S`$, and an integral representation $`z`$ on $`S`$, with

```math
Yt=Yz,\qquad \sum_i nz_i g_i\notin A. \tag{6}
```

Indeed zero is outside $`A`$ and $`|A|<m`$. Pass to a subsequence fixing $`S`$ and the site $`Yz`$, possible since the list is bounded. Then take one fixed admissible $`t`$ for this site and support. No bound on $`z`$ is needed.

Fix $`D=|\ker F|`$ along a subsequence and restrict all matrices to $`S`$. Choose integral counts

```math
u\in nz+bD\ker_{\mathbb Z}Y,\qquad \|u-nt\|_\infty=O(1)
```

by rounding in $`bD`$ times a fixed integral real basis of the kernel. All counts have linear upper and lower slack in their classes. Any selection with these counts is a vector zero. Indeed $`n`$ kills $`V`$ and every integral relation among $`y_i`$ gives a vector sum in $`\ker F`$.

No class in $`S`$ can have positive limiting proportion outside its most frequent lift modulo $`T`$. In such a class choose $`m`$ disjoint pairs of different lifts modulo $`T`$, possible by greedy deletion of pairs as long as the minority has linear size. Fill to the counts $`u`$ including one member of every pair and excluding the other. Switching the pairs gives $`m`$ independent differences of order at least $`m`$, contradicting $`|A|\le m-1`$ as in Section 3.

Thus the representatives on $`S`$ are actual common values. For each vector $`w`$ of a fixed integral lattice basis of $`\ker_{\mathbb Z}Y`$, the sum $`\sum_i D w_i g_i`$ lies in $`C_q`$. It must be killed by $`b`$. Otherwise its order is at least $`m`$, and the counts $`u+jD w`$ for $`0\le j<m`$ yield $`m`$ distinct marks by the same linear slack. Consequently $`bD\ker_{\mathbb Z}Y`$ maps to zero in $`G`$. The counts $`u`$ now realize the forbidden mark in (6), a contradiction.

## 7. Line estimates with a moving lattice

Take $`\delta\to0`$ and a diagonal sequence of $`n`$ large enough at every tolerance for (1)–(5), the exclusion of dimension three, and all $`o_C(n)`$ errors of (1) after division by $`n`$ to tend to zero, including the dependence on the stage constants. We are left with $`k=1,2`$ and $`m\ge2`$. The retained mass exceeds $`m+2+g`$ for $`g=(L-m-2)/2`$ eventually. Put

```math
d=|\operatorname{im}\chi|,\qquad
t_v=m+1-\min(m,v)\quad(v\ge1).
```

Then $`1\le t_v\le m`$ and $`v t_v\ge m`$.

In dimension one, all vector zeros using only zero columns have marks in $`J`$. Their vectors lie in $`\bar K`$ of size $`O_\delta(n^2)`$, so the mass of those columns is at most $`1+\min(m,h)+o(1)`$ by (1). Indeed $`\min(m,h)`$ disjoint vector zeros would give either too many marks or the entire subgroup including zero. Hence the contracted interval has length above $`t_h`$ in lattice units. Consecutive sites attain at least $`\min(t_h,d)`$ cosets in (5). All $`d`$ would include zero, and $`h t_h\ge m`$ is also impossible.

Thus $`k=2`$, and the zero-column mass is at most $`1+o(1)`$ as in Section 3. For a primitive direction $`u\in\Gamma`$ let $`s`$ be the order of $`\chi(u)`$, and $`H_u`$ the preimage in $`C_q`$ of its cyclic span, of order $`hs`$. All vector zeros using only columns on this line including zero have marks in $`H_u`$ by (3), since their normalized count images belong to $`\Gamma\cap\mathbb Ru=\mathbb Zu`$. As in Section 3 their vectors lie in a subgroup of size $`O_\delta(n^2)`$. Thus their total mass is at most $`1+\min(m,hs)+o(1)`$, giving

```math
\text{mass off the line}>t_{hs}+g/2. \tag{7}
```

On consecutive integer levels of a primitive normal to $`u`$, the cosets of $`H_u`$ advance in a generating step of a cyclic group of order $`d/s`$. This follows by factoring $`\chi`$ modulo the span of $`\chi(u)`$ through the normal. Within a level, $`s`$ consecutive sites attain every $`J`$-coset in the corresponding $`H_u`$-coset.

Choose $`\sigma>0`$ so $`(1-2\sigma)(j+g/2)>j`$ for $`1\le j\le m`$ and take $`\delta<\sigma/2`$. Write $`Z=Z_0`$ with center $`z`$. Send two vectors of $`Z-z`$ of maximal absolute determinant to the standard basis by a linear map $`T_0`$. Convexity, symmetry and the determinant maximum give

```math
\{x:\|x\|_2\le1/\sqrt2\}\subseteq T_0(Z-z)\subseteq[-1,1]^2.
```

In the transformed lattice $`T_0\Gamma`$ a shortest nonzero vector $`u`$ has length at least $`\sigma/(2m)`$. Otherwise (7) gives at least $`t_{hs}`$ consecutive integer levels on $`T_0 Z_\sigma`$ transverse to $`u`$. Around any point there, the margin inside $`T_0 Z_\delta`$ is at least $`2(\sigma-\delta)/\sqrt2`$. Thus each level lifts to at least $`\min(s,m)`$ consecutive lattice sites, using at most $`m\|u\|_2`$ of adjustment. If $`s\ge m`$ this already gives $`m`$ different marks. Otherwise each level gives the entire corresponding coset of $`H_u`$. Either zero is included or at least $`hs\,t_{hs}\ge m`$ marks occur. All contradict (5).

Complete the shortest vector to a basis, reducing the second along the first so its parallel component has length at most half the first length. The sine of their angle is at least $`\sqrt3/2`$. In these lattice coordinates the map from transformed Euclidean space has norm $`O(m/\sigma)`$. Thus, changing coordinates on $`\Gamma`$ to $`\mathbb Z^2`$ and using the two width bounds, we have

```math
\sum_i(N_i/n)\|a_i\|_1=O(m/\sigma). \tag{8}
```

The columns in this formula are integral in the new lattice, possibly generating only a sublattice. The incidence in (3) and the containment (5) continue to hold in these coordinates.

## 8. The finite planar limit

Merge equal columns, adding their intervals. The normalized sum of any selection is unchanged, so (3) still applies. Diagonalize the masses over $`\mathbb Z^2`$. Their limits have total $`L`$, since (8) bounds the mass outside radius $`R`$ by $`O(m/(\sigma R))`$ and the total discarded mass tends to zero. Keep a finite set of positive limiting types $`a_i`$ with capacities $`\lambda_i`$ of total above $`m+2`$. The zero-column mass $`K_0`$ is at most one. For all sufficiently large indices in the sequence and **all** primitive directions $`u`$, the limiting mass off the line exceeds $`t_{hs}`$ with $`h,s`$ taken at that index. Indeed the retained masses converge in total over this finite set. The line bounds of Section 7 therefore give limiting mass on the line at most $`1+\min(m,hs)+o(1)`$ uniformly, with the retained total fixed above $`m+2`$. In particular these retained columns span.

The following facts also hold simultaneously for all sufficiently large indices. No limit of the characters or the sets $`A`$ is required.

1. Every lattice site of $`\sum_i(0,\lambda_i)a_i`$ has its whole $`\chi`$-coset in $`A`$. For each such site choose an open representation. At finite indices give each omitted type its lower endpoint $`\delta N_i/n`$, with total vector contribution $`O(\delta m/\sigma)`$ by (8). Cancel this by changing two independent retained counts by $`o(1)`$. All remaining counts fit the contracted intervals for large indices, giving (5). There are finitely many sites, so these choices work simultaneously.
2. For every $`0\le t_i<\lambda_i`$ with $`\sum_i t_i\le1`$ and every $`a\in A`$ there exist counts

```math
0\le b_i<\lambda_i-t_i,\qquad \sum_i b_i>1,\qquad
y=\sum_i b_i a_i\in\mathbb Z^2,\qquad \chi(y)=a+J. \tag{9}
```

Indeed choose $`\rho>0`$ fixed so small that subtracting $`\rho`$ per type from the limiting total still leaves more than $`m+2`$. For each $`t`$ take $`\lfloor n\max(0,\lambda_i-t_i-\rho)\rfloor`$ terms of each type. These fit for large indices, and the list has length above $`(m+1+\rho')n`$ for a fixed $`\rho'>0`$, uniformly in $`t`$. By induction at $`m-1`$ all of $`A`$ must occur. Take a vector zero of mark $`a`$ and divide its counts by $`n`$. Now (3) and the absence of short vector zeros give (9).

For each sufficiently large index, apply the [boundary and planar proof, Sections 5–7](../cyclic-selection/levels.md#5-a-boundary-direction) with precisely these data. Its inputs are the fixed finite lattice columns with capacities of total above $`m+2`$, zero mass at most one, off-line masses above $`t_{hs}`$, aperiodic $`A`$ of size $`m-1`$ avoiding zero, the coset inclusion on open sites and (9). The character on $`\mathbb Z^2`$ and the subgroup $`J`$ come from the full finite list. The argument through the last inequality in Section 7 uses only these inputs. We recall its conclusions.

* Every interior site of cost at most one would shift all of $`A`$ into itself by (9), so the reach on each nonboundary line is at most one.
* For a boundary primitive step $`u`$ with reach above one, (9) makes $`A\setminus H_u`$ a union of full $`H_u`$-cosets. The normal level $`d/s`$ must therefore occur, since otherwise $`t_{hs}`$ consecutive levels lift to distinct such cosets. In a pointed cone the last attained multiple of $`\chi(u)`$ on $`H_u/J`$ contradicts (9). In a half-plane an interval of length above one on one side permits shortening by an integral number of units and applying the translated planar count.
* In the only remaining half-plane case the two opposite horizontal reaches $`U,V`$ have $`D=\max(U,V)\le1`$. With masses $`A_+,A_-`$ on the two sides the proof gives

```math
K_0+\frac{A_+ A_-}{D}>\min(h,m).
```

These deductions use no primality or bound on $`q`$. In the last case $`K_0,D\le1`$ forces $`h=1`$, since $`A_+ A_-/D\le D`$ and $`m\ge2`$.

We give the modified final packet step. Write the retained horizontal columns in primitive units as $`a_i'>0`$ and $`-b_j'<0`$. Choose smaller positive capacities $`\mu_i<\lambda_i`$ on the zero and horizontal types, preserving the last strict inequality with right side one and with $`D`$ unchanged. At large indices take $`\lfloor n\mu_i\rfloor`$ singleton packets of each zero type. For each positive-negative pair take $`\lfloor n\mu_i\mu_j/D\rfloor`$ packets using $`b_j'`$ positions of type $`i`$ and $`a_i'`$ positions of type $`j`$. These fit disjointly since demand for each positive type is at most $`n\mu_i V/D`$, and similarly on the negative side. Every packet has integer column sum zero, so its actual sum lies in $`K`$ by the factorization of Section 2. Their number exceeds $`(1+c)n`$ for some fixed $`c>0`$ and all large indices, using the fixed capacities and finitely many floors. Their vector sums lie in $`\bar K`$ of size $`O_\delta(n)`$, so (1) along the chosen diagonal gives a nonempty collection with vector sum zero. Its mark lies in $`J=\{0\}`$, a contradiction. Here the cone, its boundary, and the reaches and masses are fixed by the retained columns, so the capacities and $`c`$ do not depend on the index. This proves the theorem at every fixed $`m`$.

## 9. Uniformity also in the number of marks

Fix $`\epsilon>0`$ and take $`n`$ sufficiently large for the finitely many cases $`m\le A_0`$ at this $`\epsilon`$, uniformly in $`q\ge m`$. For this same $`n`$ induct on all larger $`m`$ at once, with the same surplus $`\epsilon n`$. Any failure again has exactly $`m-1`$ marks and no nonzero period by the two inductive applications of Section 1 with this same surplus. Since the length exceeds $`A_0 n`$, there is a vector zero of length $`n`$. Delete it. The remaining length still exceeds $`(m+1+\epsilon)n`$, so the remaining vector zeros attain all of $`A`$ by induction at $`m-1`$. Adding back the removed vector zero gives the forbidden nonzero period. This proves the full uniform result.
