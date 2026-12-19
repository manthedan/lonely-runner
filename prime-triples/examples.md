# Why every coordinate matters

[Statement and proof index](README.md)

We give two processes satisfying all hypotheses of the [rational triple theorem](README.md#1-statement). In each there are almost surely infinitely many triples in three distinct classes, with the exact equation

```math
z_3=2z_2-z_1 \tag{1}
```

at every place **except one**. The exceptional place can be a finite prime, or it can be the real place. These examples concern the process without the additional covering requirement.

## 1. A lattice and three translates

Put $`E=\mathbb R^2\times K`$, with coordinates $`(s,y,\lambda)`$, using Lebesgue measure and Haar probability on $`K`$. Take a Haar probability random row lattice $`\mathbb Z^2 g`$, $`g\in SL_2(\mathbb R)`$. Choose a measurable representative and independently choose a primitive column $`a\in K^2`$ by Haar probability conditioned on the two entries not both being divisible by $`p`$, at every prime $`p`$. This event has probability $`\prod_p(1-p^{-2})=1/\zeta(2)>0`$. Use the lattice

```math
\Lambda=\{(n g,n a): n\in\mathbb Z^2\}\ \le E.
```

It has covolume one. Changes of representative on the left by $`SL_2(\mathbb Z)`$ preserve the law, since the same change of basis on $`a`$ preserves primitive Haar probability.

Conditionally on $`\Lambda`$, let $`T_1,T_2`$ be independent uniform cosets in the compact group $`E/\Lambda`$, and put $`T_3=2T_2-T_1`$. The three cosets are pairwise independent uniform cosets. Indeed multiplication by two is onto on this group, since one can adjust any representative by a lattice vector to make its finite coordinate divisible by two.

For each color $`j=1,2,3`$ use a multiplier $`D_j=(d_j,e_j)`$ with $`d_j>0`$, $`e_j\in K^\times`$. Require

```math
D_3=1,\qquad 2D_2^{-1}-D_1^{-1}=1 \tag{2}
```

coordinate by coordinate. The points of color $`j`$ are

```math
z=(d_j s,e_j\lambda)
  \qquad\big((s,y,\lambda)\in T_j,\quad 0\le y<1\big). \tag{3}
```

One may retain the colors as extra marks. The process is locally finite by discreteness of the real lattice. A real translation by $`t`$ of the output uses translations by $`(t/d_j,0,0)`$ on the cosets. They preserve the joint law by (2).


## 2. Pair intensity

For a nonnegative Borel function $`f`$ on $`E`$, we have

```math
\mathbb E\sum_{n\in\mathbb Z^2\setminus\{0\}}
f(n g,n a)=\int_E f. \tag{4}
```

Here are details including the normalization. For primitive integer rows $`n`$, meaning coprime entries, the mean of their images $`n g`$ is Lebesgue measure on $`\mathbb R^2`$ divided by $`\zeta(2)`$. To see this write the two rows of $`g`$ as $`x`$ and $`u x+x^\perp/\|x\|_2^2`$, with $`x^\perp`$ the rotation by $`\pi/2`$. The measure $`dx\,du`$ is right invariant, since right multiplication preserves area in $`x`$ and translates $`u`$ by a function of $`x`$. It is also left invariant by unimodularity of $`SL_2(\mathbb R)`$.

Write $`Y=\|x\|_2^{-2}`$. A fundamental region up to null sets is given by the angle of $`x`$ in $`[0,\pi)`$, $`|u|\le1/2`$, $`u^2+Y^2\ge1`$. Indeed use a shortest nonzero vector as first row and reduce the projection of the second row modulo the first. Conversely these conditions make the first row shortest, uniquely up to sign away from boundaries. For second coefficient $`\pm1`$ use the projection condition and the last inequality, and for larger absolute coefficient use $`Y\ge\sqrt3/2`$. The volume of the region is

```math
\frac\pi2\int_{-1/2}^{1/2}\frac{du}{\sqrt{1-u^2}}
  =\frac{\pi^2}{6}=\zeta(2)
```

by polar coordinates. Primitive rows form the orbit of $`(1,0)`$ and its stabilizer acts by integer translation of $`u`$. Thus integrating their sum over the fundamental region amounts to integrating once over all $`x\ne0`$, $`0\le u<1`$ before division by the volume. This gives the stated primitive mean.

For any such primitive $`n`$, the law of $`n a`$ is the law of $`a_1`$. Decompose each nonzero integer row into a positive multiple $`k`$ of a primitive row and apply the mean formula. The resulting finite-coordinate law in (4) is the mixture of $`k a_1`$ with weights $`1/(\zeta(2)k^2)`$. This is Haar probability on $`K`$. Indeed the subsets $`k\{a:a\text{ primitive}\}`$ of $`K^2`$ are disjoint, have exactly those measures, and exhaust up to a null set by summation. Take the first coordinate. This proves (4).

Averaging one uniform coset gives intensity equal to volume on $`E`$ conditionally on the lattice. For the factorial pair measure on the coset, sum over the nonzero lattice displacement and average the first point over volume. Now (4) gives product intensity. Restriction and mapping in (3) give rate $`1/d_j`$ times $`ds\,d\lambda`$ and the corresponding product pair intensity in that color. Between colors use conditional pairwise independence of the cosets and their fixed intensities. This proves the two required formulas with $`c=\sum_j 1/d_j`$, and also distinctness of the real times almost surely.


## 3. Prime projections

Fix a prime $`p`$. First consider the lattice $`\Lambda'`$ obtained by restricting $`\Lambda`$ to $`\lambda\in pK`$ and sending

```math
(s,y,\lambda)\mapsto(s/p,y,\lambda/p).
```

It has the original lattice law. In fact choose a matrix $`B`$ whose rows are an oriented basis for the integer rows $`n`$ with $`n a\equiv0\bmod p`$. This group has index $`p`$. The lattice parameters become

```math
(g',a')=(B g\operatorname{diag}(1/p,1),B a/p).
```

The real determinant is one. The column $`a'`$ is primitive. At primes other than $`p`$ this follows by invertibility, and at $`p`$ some $`n a`$ has valuation exactly one, for instance by taking $`p`$ times a row with unit value.

For clarity, the original lattice law is the unique probability law on these lattices invariant under right multiplication of $`g`$ by $`SL_2(\mathbb R)`$. Reduce the column modulo any positive integer $`m`$. The resulting space of pairs $`(g,a\bmod m)`$ modulo simultaneous left basis change is a homogeneous space for this right action. Indeed $`SL_2(\mathbb Z)`$ acts transitively on primitive columns modulo $`m`$. Lift the first entry to a nonzero integer, and adjust the second by multiples of $`m`$ to avoid all prime divisors of the first not dividing $`m`$, making a coprime lift. Such columns can be completed to determinant one. The homogeneous space is therefore a finite cover of the lattice space, with unique invariant probability by Haar uniqueness. The stated law is invariant, and these finite projections determine it. Now the map to $`(g',a')`$ intertwines right multiplication with its conjugate by $`\operatorname{diag}(1/p,1)`$. It therefore preserves the law.

Passing to cosets by the same restriction and change of coordinates defines a group isomorphism $`E/\Lambda\to E/\Lambda'`$. Indeed every coset has representatives with $`\lambda\in pK`$, and they form a coset of the restricted lattice. This identifies the two compact quotients continuously. For projection of (3) to residue $`r`$, first translate $`T_j`$ by $`(0,0,-e_j^{-1}r)`$, then apply the isomorphism. The translations preserve the joint coset law by (2) and independence of the first two cosets. The output thus has the same law, with the prescribed division by $`p`$ of the physical time, the prescribed residue change and the same hidden interval.


## 4. Two choices of the multipliers

In the first example let every multiplier be one away from the prime 5. At 5 take

```math
(e_{1,5},e_{2,5},e_{3,5})=(1/2,2/3,1).
```

In the second example let all finite multipliers be one and put

```math
(d_1,d_2,d_3)=
  \left(\sqrt2,\frac{2\sqrt2}{\sqrt2+1},1\right).
```

Both satisfy (2).

In either case, for any two distinct colors $`i,j`$ every ordered cross displacement occurs at most once in that order of colors. To see this, denote by $`u,v\in\mathbb Z^2`$ the lattice increments between two representatives of a common displacement at the first and second endpoints. Equality of displacements implies

```math
((d_i u-d_j v)g)_1=0,\qquad e_i(u a)=e_j(v a).
```

In the first example almost surely the real equation gives $`u=v`$ by Haar absolute continuity and countability. The finite equation at 5 then gives $`u=0`$, since any fixed nonzero $`u`$ has $`u a\ne0`$ at 5 almost surely. In the second example $`d_i/d_j`$ is irrational, so for any nonzero pair $`(u,v)`$ the first equation is almost surely false.

Consequently every cross displacement is nonrecurring almost surely. In a real ergodic component consider any of the countably many atoms. If a given ordered color pair occurs at this displacement with positive rate, there must be infinitely many occurrences by ergodicity. If it has zero rate it is absent almost surely. This argument uses the color marks, which we retain throughout.

Finally take points of colors 1 and 2 from (3) using any lifts $`w_1,w_2`$ with hidden coordinates in $`[2/5,3/5]`$. There are infinitely many choices for each, since almost surely the second coordinate of $`\mathbb Z^2 g`$ is dense in $`\mathbb R`$ by irrationality of the ratio of the two generators. Then $`2w_2-w_1`$ belongs to $`T_3`$ with hidden coordinate in $`[1/5,4/5]`$. These three points satisfy (1) at every place where all the multipliers are one. At the exceptional place their relation is instead

```math
z_3-z_1=2D_2^{-1}(z_2-z_1)
```

by (2), with $`2D_2^{-1}\ne2`$ there. The displacement is nonzero there almost surely by the pair formula and countable exhaustion, proving the claimed failure of (1).

These processes have no almost sure covering by intervals of any fixed bounded radius. For instance take a lattice with a nonzero real vector of sup norm below $`\epsilon`$, an event of positive probability for every $`\epsilon>0`$. In any one of the three translates, a collection of points with original real coordinates in $`[0,T]`$, hidden coordinates in $`[0,1]`$, and pairwise real separation at least one, yields distinct real lattice-coset points on translating it by the first $`\lfloor 1/(2\epsilon)\rfloor`$ positive multiples of the vector. The translated points are in $`[-1,T+1]\times[-1,2]`$. For almost every lattice the number there is $`O(T)`$ with absolute leading constant. Indeed tile by a fundamental parallelogram of area one from any two lattice basis vectors, choosing their hidden coordinates bounded by one by the Euclidean algorithm on the two irrationally related hidden entries. Such a cell enlarges the real range by a lattice-dependent constant and the hidden range by at most four. Thus a maximal separated set has upper density $`O(\epsilon)`$, so the covered proportion for any fixed interval radius tends to zero with $`\epsilon`$, also after the fixed real multipliers and union over three colors.
