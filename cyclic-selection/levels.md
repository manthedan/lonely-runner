# Integer levels in the remaining plane

[Main results and proof index](README.md)

We continue [the proof of the finite count](finite.md). The parameters $`r,m,q,A,J,h,\chi,d,g,t_b`$ have the notation of that proof. All masses at a finite prime are measured in units of $`p`$ positions.

## 4. The remaining planar model

Thus $`r=3,k=2`$. The zero columns have mass at most one by the field line bound. For any primitive lattice direction $`u`$ write $`s=\operatorname{ord}\chi(u)`$ and let $`H\le C_q`$ be the preimage of $`\langle\chi(u)\rangle`$ under quotient by $`J`$. It has order $`hs`$. The line through zero in direction $`u`$, including the zero columns, has its marks in $`H`$ and its vectors in a field plane. Therefore

```math
\text{mass off this line}>t_{hs}+g/2 \tag{2}
```

eventually. For a primitive normal $`\phi`$ to $`u`$, integer levels correspond to consecutive cosets of $`H`$ within the preimage of $`\operatorname{im}\chi`$, in a generating step of the quotient of order $`d/s`$. Indeed the map to this quotient factors through the surjection $`\phi:\mathbb Z^2\to\mathbb Z`$ and is itself onto. Along any integer level, $`s`$ consecutive lattice sites give every $`J`$-coset in that $`H`$-coset.

We give the normalization from the [cofactor-two proof](../parity-limit/transfer.md#3-reducing-to-a-bounded-planar-model), with the index-dependent gaps in (2). Let $`Z=Z_0`$ have center $`z`$. Choose two vectors of $`Z-z`$ maximizing absolute determinant and send them to the standard basis by a linear map $`T`$. Convexity, symmetry and the determinant maximum give

```math
\{x:\|x\|_2\le1/\sqrt2\}\subseteq T(Z-z)\subseteq[-1,1]^2.
```

Choose $`\sigma>0`$ so $`(1-2\sigma)(j+g/2)>j`$ for $`1\le j\le q`$, and $`\delta<\sigma/2`$. Let $`u`$ be a shortest nonzero vector of the transformed lattice $`T\mathbb Z^2`$ and use (2) in those coordinates. The primitive normal on $`T Z_\sigma`$ has length above $`t_{hs}`$. If $`\|u\|_2<\sigma/q`$, every integer level there lifts in $`T Z_\delta`$ to sites of all $`s`$ labels along $`u`$. Indeed take any preimage on the level in $`T Z_\sigma`$ and adjust by at most $`s\|u\|_2/2`$ to the desired progression in that level. This is below the margin $`2(\sigma-\delta)/\sqrt2`$ supplied by the inscribed ball and concentric contraction. Thus $`A`$ contains the full $`H`$-cosets from those consecutive levels. Either they include the coset $`H`$ of zero or there are at least $`t_{hs}`$ distinct cosets, giving at least $`hs\,t_{hs}\ge m`$ elements by (1). Both are impossible.

Thus $`\|u\|_2\ge\sigma/q`$. Complete $`u`$ to a lattice basis, reducing the second vector along $`u`$ so that its component in that direction has absolute value at most $`\|u\|_2/2`$. The sine of the angle is at least $`\sqrt3/2`$ by shortestness. Thus the map to this basis's coordinates has norm $`O(q/\sigma)`$. Composing with $`T`$ gives a unimodular change on the original lattice, also applied to $`F,\chi`$, after which the two width bounds give

```math
\sum_i (N_i/p)\|a_i\|_1=O(q/\sigma).
```

Pass to a subsequence with fixed $`J`$ and $`\chi`$, possible since $`q`$ is fixed. Merge equal marked columns, preserving the combined interval in $`Z_\delta`$, and diagonalize limiting masses over $`\mathbb Z^2\times C_q`$. Their sum is $`L`$ by the width estimate, which bounds mass outside radius $`R`$ by $`O(q/(\sigma R))`$. Keep finitely many positive limiting types $`\lambda_i`$ of total greater than $`m+2`$. The upper bounds on zero and line masses persist. In particular these retained columns span and the off-line bound in (2) holds with $`g/2`$ omitted, still strictly.

The character and subgroup are those of the full normalized lists, even if the retained types have fewer relations. Every integer point of the retained open image $`\sum_i(0,\lambda_i)a_i`$ still has its entire $`\chi`$-coset in $`A`$. Indeed take such an open representation. At finite primes assign all omitted types their lower endpoints $`\delta N_i/p`$. Their total vector contribution is $`O(\delta q/\sigma)`$ by the width estimate, so cancel it by changing two independent retained counts by $`o(1)`$. All retained counts fit in the contracted intervals for large $`p`$. Thus this same integer point lies in the contracted box of Section 3, as required.

One further consequence uses the finite lists. For any nonnegative $`t_i<\lambda_i`$ with $`\sum_i t_i\le1`$, and any $`a\in A`$, there exist counts

```math
0\le b_i<\lambda_i-t_i,\qquad \sum_i b_i>1,\qquad
y=\sum_i b_i a_i\in\mathbb Z^2,\qquad \chi(y)=a+J. \tag{3}
```

Indeed take slightly smaller positive capacities than $`\lambda_i-t_i`$, still totaling above $`m+1`$. At sufficiently large primes use only the corresponding types up to $`p`$ times these reduced capacities, rounded down to integers. By induction at $`m-1`$ the normalized finite mark set is $`A`$. For a vector zero of normalized mark $`a`$, divide its counts by $`p`$ to obtain $`b_i`$. Its size gives the strict bound by Section 2. The common projected integer sum before division lies in $`p\mathbb Z^2`$ by the field projection. Applying $`\chi`$ before division and using $`p`$ invertible modulo $`q`$ gives (3).

## 5. A boundary direction

Write $`K\le1`$ for the retained zero-column mass. Let $`C`$ be the cone generated by the nonzero columns. The cone cannot be the whole plane since then zero has an open representation, forbidden. Every point of the retained half-open image interior to $`C`$ has an open representation. Indeed, subtract a small positive multiple of the sum of all columns while remaining in the cone, then add these counts back to a cone representation of the remainder. Mix a small proportion of the resulting positive counts into the initial representation to keep strict upper slack.

No interior lattice point of this half-open image has a representation of cost at most one. Otherwise write it as $`x=\sum_i t_i a_i`$ and use (3) for each $`a\in A`$. The point $`x+y`$ is interior to $`C`$ with upper slack. Thus

```math
a+\chi(x)\subseteq A
```

where a quotient color denotes its full $`J`$-coset. By aperiodicity every member of $`\chi(x)`$ is zero, impossible since $`x`$ has an open representation and zero is forbidden. In particular, on any line other than a boundary line the reach $`\sum_{a_i=m_i u}\lambda_i|m_i|`$ is at most one. Indeed its nonzero columns point the same way, and greater reach realizes a primitive step by proportional scaling at cost at most one.

Now take a boundary direction $`u`$ with available positive reach $`U>1`$, meaning the sum of $`\lambda_i m_i`$ on columns $`m_i u`$ with $`m_i>0`$. Write $`V\ge0`$ for the absolute reach in the opposite direction. The primitive step $`u`$ is attainable at cost at most one. Continue to write $`H,s`$ for this line, and put $`\beta=\chi(u)`$ in $`C_q/J`$.

For any $`a\in A`$ such that the coset $`a+\beta`$ is not contained in $`A`$, apply (3) to the counts for $`u`$. The corresponding $`y`$ must be on this boundary line, since otherwise $`u+y`$ has an open representation. In particular $`a\in H`$. It follows that

```math
A\setminus H\ \text{is a union of full }H\text{-cosets}. \tag{4}
```

Indeed on each other coset, addition of every lift of $`\beta`$ preserves membership in $`A`$, and these lifts generate $`H`$.

Choose unimodular coordinates with $`u`$ horizontal and with the primitive normal $`\phi`$ positive on the columns off the boundary line as second coordinate. Its open interval starts at zero and has length above $`t_{hs}`$. Every interior integer level lifts to an open site by the horizontal interval of length $`U+V>1`$. If the level $`d/s`$ does not occur, the first $`t_{hs}`$ levels all give distinct nonzero cosets modulo $`H`$. By (4) this gives at least $`hs\,t_{hs}\ge m`$ marks. Hence **the level $`d/s`$ occurs**, where all integer sites have color in $`H/J`$.

## 6. Pointed cones

If $`C`$ is pointed with no boundary ray of reach above one, the nonzero columns have line caps one and total above $`m+1`$. The [translated rank-two count](../cyclic-colors/README.md#1-the-count-in-any-translate) at order $`d`$ gives at least $`\min(d,m)`$ quotient colors on open sites, impossible since their full $`J`$-cosets belong to $`A`$.

In the remaining pointed case choose $`u`$ as in Section 5 and put $`n=\lceil U\rceil-1\ge1`$. Here $`V=0`$. At level $`d/s`$ the horizontal open length $`U`$ supplies $`n`$ consecutive colors in the step $`\beta`$ in $`H/J`$. Since $`A`$ avoids zero, $`n<s`$, and these colors can be written as

```math
k\beta,\ (k+1)\beta,\ldots,(k+n-1)\beta,
  \qquad 1\le k\le k+n-1\le s-1.
```

Choose the largest $`j\le s-1`$ for which the full $`J`$-coset $`j\beta`$ is in $`A`$. Then $`j\ge n`$ and $`(j+1)\beta`$ is not entirely in $`A`$. For $`a\in j\beta`$, use (3) for the counts realizing $`u`$. By Section 5 the resulting $`y`$ lies on the boundary ray, say $`y=l u`$ for an integer $`l\ge0`$. Since $`u+y`$ has strict upper slack we have $`l+1<U`$, hence $`l\le n-1`$. But $`l\beta=j\beta`$ with $`0\le l<j<s`$, impossible.

## 7. The half-plane

The remaining cone is a closed half-plane. Choose unimodular coordinates with the boundary horizontal and the cone above it. Let $`U,V>0`$ be its two horizontal reaches as in Section 5 and put $`D=\max(U,V)`$. Let $`B`$ be the off-line mass.

If $`D>1`$, orient $`u`$ to attain the larger reach. The level $`d/s`$ occurs by Section 5. Put $`n=\lceil U+V\rceil-1`$. This level alone gives $`n`$ consecutive colors in $`H/J`$ with every mark in those cosets attained, so $`n<s`$ and $`n\le m-1`$. Shorten the horizontal interval from $`(-V,U)`$ to $`(-V,U-n)`$. The latter, up to translation, is an open segment in the primitive direction of weight $`U+V-n\in(0,1]`$. All other lines have mass at most one by Section 5. The total of this new list exceeds $`m+1-n`$ since the nonzero mass was above $`m+1`$ and reach dominates mass.

The translated planar count gives a set $`T`$ of at least $`\min(d,m-n)`$ quotient colors in the shortened open image. All $`d`$ would include zero, so $`|T|\ge m-n`$. The original open colors include

```math
T+\{0,\beta,\ldots,n\beta\}.
```

If $`T`$ meets $`H/J`$, the part there grows by at least $`n`$ upon these shifts. At each step adding the translate by $`\beta`$ enlarges any nonempty proper subset of this cyclic subgroup, and filling it is impossible since zero is forbidden. If $`T`$ misses $`H/J`$, the original level $`d/s`$ supplies $`n`$ further colors disjoint from $`T`$. Both cases contradict $`|A|=m-1`$.

We may therefore assume $`D\le1`$. Keep the columns with positive second coordinate and replace the horizontal ones by a single primitive step in the larger direction, of capacity $`D`$. Write $`l=\min(d,\lceil m/h\rceil)`$. We claim $`B+D\le l+1`$. Otherwise rank-two supported selection at $`l`$ in the lattice generated by the modified columns gives a site of color zero in the quotient or at least $`l`$ different quotient colors in the half-open image. The modified cone is pointed. Every nonzero site so obtained has positive second coordinate since a horizontal site would require at least one primitive step. Realize its horizontal contribution by proportional scaling on the chosen side of the original list. The resulting site is interior to the original cone, with an open representation there. This is impossible since zero is forbidden, $`d`$ colors include zero and $`\lceil m/h\rceil`$ full cosets give at least $`m`$ marks.

Let $`A_+,A_-`$ be the masses on the two horizontal sides. Since $`A_\pm\le D`$ and $`K+A_++A_-+B>m+2`$,

```math
K+\frac{A_+A_-}{D}\ge K+A_++A_--D>m+1-l
  \ge\min(h,m)
```

by (1) with $`b=h`$. Since $`K,D\le1`$ and $`m\ge2`$, this forces $`h=1`$.

Return to the finite lists. Write the horizontal columns as $`(a_i,0)`$ on the positive side and $`(-b_j,0)`$ on the negative side with $`a_i,b_j>0`$. Thus $`U=\sum_i\lambda_i a_i`$ and $`V=\sum_j\lambda_j b_j`$. Choose slightly smaller positive capacities $`\mu_i<\lambda_i`$ on the horizontal and zero types, keeping $`D`$ unchanged and preserving the strict lower bound above one on the left of the last display. For large primes each type has at least $`p\mu_i`$ positions. Take $`\lfloor p\mu_i\rfloor`$ singleton packets of each zero type. For each positive-negative pair $`i,j`$ form

```math
\left\lfloor p\mu_i\mu_j/D\right\rfloor
```

packets using $`b_j`$ positions of type $`i`$ and $`a_i`$ of type $`j`$ in each packet. All packets can be disjoint since demand for type $`i`$ is at most $`p\mu_i V/D\le p\mu_i`$ and similarly on the other side.

Each packet has integer column sum zero, so its field vector sum belongs to $`\ker F`$ and its mark belongs to $`J=\{0\}`$. There are more than $`p`$ packets for large primes since only finitely many floors are taken. Their vector sums lie in a field line and therefore some nonempty subcollection sums to zero. Its union contradicts the failure.

This completes the induction.
