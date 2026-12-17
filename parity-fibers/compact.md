# Exact threshold when at least one field coordinate drops out

[Main results and proof index](README.md)

We use the [projection method](../parity-limit/transfer.md), the [supported selection theorem](../parity-limit/selection.md), and the [published parity-plane bounds](../parity-planes/README.md).

**Reduction.** Suppose there are zero-sum-free lists of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ along primes tending to infinity. In the normalized projection argument the limiting rank must be three. In particular on a subsequence there are invertible changes of the field basis and integer representatives of the resulting coordinates on all but $`o(p)`$ positions with uniformly bounded first absolute moment. Any finite nonempty nonnegative dependence among occupied vectors is impossible. The marks on occupied columns are induced by a lattice character. No supported even selection exists on any finite set of occupied columns with their limiting capacities.

## 1. Compactness at equality

Take a fixed $`\epsilon>0`$ small enough that in the lists under consideration

* every plane through zero contains at most $`(3-\epsilon)p`$ projections,
* the number of even terms lies between $`\epsilon p`$ and $`(2-\epsilon)p`$.

We use the [mixed flag and cyclic concentration arguments](../parity-planes/tools.md) repeatedly. A row flag with successive cyclic orders $`p,2p,p`$ and capped row counts of total greater than $`3p`$ gives a zero sum, since the deficit from $`4p-3`$ is below $`p`$. In applications we use a strict limiting gap and may ignore $`O(1)`$ differences between the caps and the orders.

Apply Section 2 of [the transfer](../parity-limit/transfer.md) with just $`0<\delta<1/8`$ in place of the additional bound involving $`L-4`$, at each small fixed tolerance $`\delta>0`$. The proof only needs that the working lists retain more than $`3p`$ positions. At $`k=3`$ run the contracted test as well. A hit there rounds directly by (1) of that proof, since $`F`$ is invertible. Thus all terminal projections have a contracted body missing the lattice $`\Lambda`$ of even representations, with $`2\mathbb Z^k\subseteq\Lambda\subseteq\mathbb Z^k`$.

Take $`\delta\to0`$ along sufficiently large primes at each tolerance, with $`k`$ constant after extraction. Normalize the centered body by a maximal determinant basis as in Section 3 of the transfer. In dimension $`k`$ this puts it between the ball of radius $`1/\sqrt k`$ and the unit cube. Write $`T`$ for the normalizing map and $`\Gamma=T\mathbb Z^k`$.

Here is the basis reduction in all dimensions needed, following [Gao, Geroldinger, Wang and Zeng, v5, Lemma 4.9](https://arxiv.org/pdf/2611.24775v5#page=15). Choose a shortest vector in $`\Gamma`$, then successively a shortest vector of the orthogonal quotient lattice, lifting and reducing its components along earlier Gram–Schmidt vectors in reverse order. Primitivity at every step gives a lattice basis $`b_1,\dots,b_k`$. Its Gram–Schmidt lengths $`d_i`$ satisfy $`d_{i+1}\ge\sqrt3\,d_i/2`$, since the lift in the preceding quotient has squared norm at least $`d_i^2`$ and at most $`d_{i+1}^2+d_i^2/4`$. These lengths are bounded above. Indeed the sum of the coordinate widths of the normalized body gives $`\sum (N_i/p)\|T a_i\|_1\le2k`$ in the notation of the transfer. The vectors of bounded norm already span, since otherwise an integral normal primitive in the original lattice would annihilate more than $`3p`$ positions. Such a normal remains nonzero modulo $`p`$.

On a subsequence the lengths tending to zero form an initial segment. Its basis vectors tend to zero by reduction. Project off their span and take the coordinates in the remaining projected basis. This map on the normalized space has bounded norm, by the Gram–Schmidt bounds. In the original coordinates the composition is an integral surjection $`\pi:\mathbb Z^k\to\mathbb Z^q`$ given by a unimodular change followed by coordinate projection. Replace $`F`$ by $`\pi F`$, still surjective in the field, and $`\Lambda`$ by $`\pi\Lambda`$. If the latter has index two then the original character descends, since the preimage of the image lattice already has index two. Thus every retained mark is the new character of its projected integer column.

The projected contracted body with tolerance $`\delta'`$ misses $`\pi\Lambda`$ for some $`\delta'\to0`$. Indeed choose $`\delta'>\delta`$ so that $`2(\delta'-\delta)/\sqrt k`$ exceeds the sum of the norms of the discarded basis vectors. A real lift in this smaller body of a projected hit differs from any lattice lift in $`T\Lambda`$ by a vector in the discarded span. Rounding there in twice the short basis yields a point of $`T\Lambda`$ within the displayed margin, contrary to the original test. This also excludes $`q=0`$.

The new columns have uniformly bounded first absolute moment since the map after normalization has bounded norm. Pass to a fixed image lattice and limiting masses of the integer columns with their marks, as in Section 3 of the transfer. They total four. Every finite spanning set of occupied types has open sum missing the image lattice, since the omitted types contribute $`O(\delta')`$ at their lower endpoints and one can compensate on a basis. The occupied columns span, again by the plane bound. In rank one the zero-column mass is at most $`3-\epsilon`$, or at most $`2-\epsilon`$ if the lattice has index two. This yields an open hit.

At rank three no finite nontrivial nonnegative relation on the occupied columns can hold, since a rational one would then exist and an even integral multiple gives a bounded nonempty zero sum. This also excludes a zero column. The line, plane and total bounds give strict covering in the integer lattice, by [Gao et al., Lemma 4.3](https://arxiv.org/pdf/2611.24775v5#page=8) on a sufficiently large finite set. Thus the image lattice has index two. A finite supported even selection would round directly on its active support as in the transfer. These are the asserted rank-three conclusions.

## 2. The planar setting

We must rule out $`q=2`$. Write $`F`$ for the resulting map, $`K`$ for the mass of the zero column and $`v_i,\lambda_i`$ for nonzero occupied columns and their positive masses. We have

```math
K\le1,\qquad K+\sum_i\lambda_i=4.
```

Every line through zero including the zero column has mass at most $`3-\epsilon`$, and at most $`2-\epsilon`$ if all its marks vanish. Ordinary strict covering rules out the full image lattice as before. Thus the marks are given by a nonzero character $`\chi:\mathbb Z^2\to C_2`$. In particular all kernel positions on the retained types are even.

All subsequent statements about an open or half-open representation refer to finitely many columns. Any open representation on two independent directions together with upper slack on all used columns contradicts the open test if the point is even. The reach of any rational line, meaning the sum of capacities weighted by absolute primitive multiples, is at most one for an even primitive step and at most two for an odd step. This follows exactly as in Section 4 of the transfer, using finite truncations in the strict inequalities off the line. Consequently no nonempty half-open even hit using a single ray is possible. Any such hit using two independent directions is already forbidden by the open test.

If no finite nontrivial nonnegative dependence exists, call this the pointed case. Then every finite subcone is pointed. Otherwise a dependence using independent directions gives the forbidden open zero. The only remaining possibility is a line with both signs and all other columns in a common open half-plane. Indeed, points on both sides would combine to give a vector on the line, which can be canceled on the line itself.

## 3. The pointed case and compression

The supported selection theorem on sufficiently many columns gives $`K=1`$, since otherwise the mass of nonzero columns exceeds three. The retained kernel positions, all of mark zero, form an ordinarily zero-sum-free list of $`p-o(p)`$ positions in a cyclic group. Hence some even term $`(B,0)`$ occurs on $`p-o(p)`$ positions. Its projection spans $`\ker F`$. Each nonzero type has mass strictly below two by the plane gap applied together with the kernel stock.

Here is the useful flag consequence. Two independent odd planar columns cannot have masses summing to more than two if the larger exceeds one. Take the even $`B`$ stock first, the heavier odd coset second and the other coset last. Each coset is modulo $`\langle B\rangle`$. The second capacity is $`2p-1`$ and the last is $`p-1`$, since the odd generator already supplies the mark. If the heavier mass is $`b<2`$ and the other $`a`$, then $`1+b+\min(1,a)>3`$, giving a zero sum.

**Compression.** Every occupied column is primitive. Moreover for any independent pair $`u,v`$ of occupied columns there is no nonzero integer point

```math
w=\alpha u+\beta v,\qquad \alpha,\beta\ge0,\qquad \alpha+\beta<1.
```

Indeed replace capacities $`\eta\alpha,\eta\beta`$ on $`u,v`$ by capacity $`\eta`$ on $`w`$, giving $`w`$ its character mark. For sufficiently small fixed $`\eta>0`$ the total grows strictly, and the new half-open sum lies inside the original one. A finite truncation with modified total above three then gives a nonempty even half-open hit by the supported selection theorem, which remains a nonempty hit on substitution. The same argument on one column proves primitivity.

For each independent pair, Pick's theorem on $`0,u,v`$ now gives

```math
|\det(u,v)|=\gcd\big((v-u)_1,(v-u)_2\big).
\tag{1}
```

Thus the two lie at height one for a primitive integral row. In fact after a unimodular change all the occupied nonzero columns lie in

```math
\{(1,0)\}\ \cup\ \{(j,1):j\in\mathbb Z\}. \tag{2}
```

For a finite spanning set take its extreme columns as $`(0,1),(d,1)`$ in suitable coordinates, by (1). Every other $`(x,y)`$ satisfies $`0<x<dy`$. If $`y>1`$, applying (1) at the two extremes shows both $`x`$ and $`dy-x`$ divide $`y-1`$. Hence $`d=1`$. In the basis of the two extremes the remaining columns then have positive coordinates $`(a,b)`$ with $`a\mid b-1`$, $`b\mid a-1`$. Thus $`a=1`$ or $`b=1`$. Columns $`(a,1),(1,b)`$ with $`a,b>1`$ cannot both occur by (1). This proves (2) in the finite case. For an infinite set on one affine line the conclusion follows already from (1). Otherwise fix a noncollinear triple and exhaust by finite sets containing it. The layer line in (2) passes through two of the triple, and the exception is the third. One choice persists along a subsequence, giving (2) on the full set.

## 4. A line with both signs

Now let the line be horizontal, with the other columns at positive integral height $`y`$. Use the notation of Sections 4–5 of the transfer, except write $`P`$ for the off-line mass. The boundary masses are $`A_+,A_-`$, of weighted reaches $`U,V`$. Orient the line so $`U=D=\max(U,V)`$. The same proof gives

```math
D\le1,\qquad P+D\le3.
```

For clarity, if $`U>1`$ the horizontal primitive step is odd. Each other direction has nonzero-column mass at most one, since a primitive hit there can be corrected by zero or one horizontal step. Replace the horizontal columns by unit steps of capacities $`U-1,V`$. The modified total is at least $`3-1=2`$ and is strictly greater than two if $`K<1`$. In fact $`K=1`$ here is impossible. With $`p-o(p)`$ even copies of a kernel generator, an integral positive relation on the horizontal columns, doubled for parity, can be repeated disjointly a positive fraction of $`p`$ times. Its packet sums in the kernel either give a nonempty zero sum or yield linearly many distinct nonempty subset sums by Cauchy–Davenport. The kernel stock corrects all but $`o(p)`$ residues, a contradiction. Hence the modified sum admits ordinary strict covering, since the mass off the horizontal is strictly above one by the plane gap. Correct the resulting integral hit by zero or one horizontal step. This gives an open even hit. The bound $`P+D\le3`$ follows by keeping just the positive primitive step of capacity $`D`$ and the off-line columns, as in the transfer. A nonempty even hit there would have positive height and so be interior to the original cone. All arguments using strict inequalities can be carried out on finite truncations, with the two horizontal reaches approximated from below.

The packet calculation of Section 5 of the transfer now gives

```math
1\ge K+\frac{A_+A_-}{D}\ge K+A_++A_--D
  =4-P-D\ge1.
```

All are equalities. In particular $`K=1`$ is impossible here, since positive masses on both sides give strictly positive extra packet mass in the first inequality. Since $`(D-A_+)(D-A_-)=0`$, we can orient so $`U=A_+=D`$, in particular all positive columns are $`(1,0)`$. Then

```math
A_-=1-K>0,\qquad P=3-D. \tag{3}
```

Every off-line column has $`y=1`$. Indeed if $`(x,y)`$ occurs with $`y>1`$, take the pointed list of total three comprising the off-line columns and the positive horizontal step of capacity $`D`$. Replace capacity $`\eta/y`$ of this column by capacity $`\eta`$ on $`(\lfloor x/y\rfloor,1)`$ with its character mark. The new segment can be simulated using the original off-line column and less than $`\eta`$ length on the discarded negative horizontal side. Choose $`\eta`$ positive and smaller than $`V`$ and small enough for the replacement. The total now exceeds three, so a finite sublist gives a nonempty half-open even site by the supported selection theorem. Its height must be positive, making it interior to the original cone after substitution. This contradiction proves the assertion.

**Concentration on the boundary.** In the original field list the positive type consists, up to $`o(p)`$ exceptions, of copies of one projection $`A`$. There is a nonzero $`B\in\ker F`$ such that almost all retained kernel positions are $`B`$, and for each fixed negative type $`(-b,0)`$ almost all positions are $`B-bA`$. Here and below an assertion on every fixed occupied type allows $`o(p)`$ exceptional positions on that type.

Indeed take one packet per negative position, using $`b`$ positive positions with it, and take kernel positions as singletons. We can make $`p-o(p)`$ such packets since $`V\le D`$ and $`K+A_-=1`$. With countably many types, first work with finitely many and counts slightly below their limiting masses, then let the finite sets increase and the losses decrease sufficiently slowly. The packets have even mark and projection in $`\ker F`$, so by cyclic concentration all but $`o(p)`$ have one common nonzero projection $`B`$.

If there were linearly many disjoint pairs of unequal positive projections, choose a small linear number of these pairs. In the packet construction place the two members of each pair in two distinct packets of one fixed occupied negative type, using different packets across the designated pairs. This is possible by taking the number of pairs small relative to the mass of that type and to $`D`$, and reserving them among the positive positions used. Swapping the members of each such pair changes the sums of both packets. Retaining a positive fraction of unchanged packets, we contradict cyclic concentration before and after the switches. Thus a maximal matching of unequal positive projections has size $`o(p)`$ and the unmatched positions give $`A`$. Returning to the packets gives the claims on the negative types and singletons. In particular $`A,B`$ are independent.

Every off-line type has mass strictly below two. The reach bound rules out a larger mass and forces a type of mass two to be odd. If there were another off-line type, take slightly less than two units of the first and the complementary small amount of the other to achieve height two. Correct the small horizontal displacement from twice the first column using either sign of the horizontal line. This gives an even hit at positive height. Otherwise $`P=2`$ and $`D=1`$. The horizontal step is odd, since an even step would give even mass $`K+A_++A_-=2`$ by (3). If $`K>0`$, use a flag with even $`B`$ first, the odd off-line coset modulo $`B`$ second, and the direction of $`A`$ last. Their capped masses total $`K+2+1>3`$, a contradiction. Thus $`K=0`$ and $`A_-=1`$, which forces every negative column to be $`(-1,0)`$ since $`V\le1`$. Then the entire limiting mass is odd, also impossible.

## 5. Widths for a single layer

We analyze both (2) and the half-plane case of Section 4. In the pointed case write $`\alpha`$ for the capacity at $`(1,0)`$, possibly zero, and set $`V=0`$. In the half-plane case put $`\alpha=D`$ and keep the negative reach $`V>0`$. The layer $`(j,1)`$ has masses $`\nu_j`$ of total $`W=3-\alpha`$, with every $`\nu_j<2`$. Every even layer type has mass at most one since a larger mass gives a nonempty half-open even hit. In the pointed case its mass is strictly below one by $`K=1`$ and the even mass gap. We have $`\alpha<2`$. In the half-plane case $`\alpha\le1`$.

At layer count $`0<q<W`$, the possible horizontal layer sums form an interval up to endpoints. Its width is

```math
\sum_{j\in\mathbb Z}\min(s_j,W-s_j,q,W-q),\qquad
s_j=\sum_{i\le j}\nu_i. \tag{4}
```

Indeed take the bottom and top $`q`$ units of the ordered masses. Across the cut after $`j`$, the difference in chosen mass above the cut is the indicated minimum. Sum these differences. The first moment is finite, and the formula also follows by finite truncation. Every strictly intermediate value is realized on a finite sublist with upper slack, since the two extremes can be approximated with that exact count and slack, then mixed. In detail, when truncating an extreme selection one can replenish any discarded tail at a fixed atom with unused capacity, with vanishing change of the sum by the finite first moment. On the finite list mix slightly with a proportional choice of the same count for slack. Adding the horizontal contribution gives an interval extended by $`V`$ on the left and $`\alpha`$ on the right. In particular its interior misses the required parity of integral targets. All these claims use $`y>0`$ in the half-plane case.

Here are two bounds for (4).

* If $`W=h+r`$ with $`0<r\le h`$, $`q=r`$ or $`h`$, and every atom is strictly below $`h`$, the width is at least $`r`$. Equality forces just two adjacent labels. Indeed a cumulative cut in $`[r,h]`$ already contributes $`r`$. If none exists, two consecutive cuts $`s<r`$, $`s'>h`$ bracketing this interval contribute $`s+W-s'>W-h=r`$. A cut here means one between the extreme labels, repeated once for each unit of a gap. The bracketing cuts exist since the first and last atoms are below $`h`$, with the same conclusion on unbounded support.
* If $`2\le W\le3`$, $`q=1`$ and every atom is at most one, the width is at least $`W-1`$, strictly if every atom is below one. For two or more cuts in $`[1,W-1]`$ the sum is at least two, and there are further positive terms in the strict case. For one such cut take its two neighbors, counting endpoints $`0,W`$ if necessary. Their difference is at most two, so the three contributions total at least $`1+W-2`$. For no such cut the two bracketing cuts differ by at most one, giving $`W-1`$ as before. In the last two cases strict atom bounds make the inequalities strict.

**Even horizontal step.** Here $`\chi(x,y)=y\bmod2`$ and $`\alpha<1`$, by the even mass gap in the pointed case and by $`K+A_++A_-=1+D`$ in the half-plane case. At $`q=2`$ the width is at least $`1-\alpha`$ by the first bound with $`h=2`$. Thus adding the horizontal interval gives a lattice hit if $`V>0`$ or the inequality is strict. Equality in the pointed case leaves two adjacent odd labels totaling $`W>2`$, impossible by the flag consequence in Section 3.

**Odd horizontal step.** Shear the coordinates by a multiple of $`y`$ so $`\chi(x,y)=x\bmod2`$. At $`q=1`$ the total horizontal width cannot exceed two.

First suppose the case is pointed with $`\alpha\ge1`$. If $`\alpha>1`$, all layer masses are strictly below one by the flag consequence and the strict even bound. The first width bound with $`h=1`$ gives at least $`W-1=2-\alpha`$, so equality is required. The two adjacent labels then have masses strictly below one. The lower endpoint at layer count one is nonintegral, so the interval after adding the horizontal contribution has length two with nonintegral endpoints. It contains an even integer in its interior, impossible.

If $`\alpha=1`$ in the pointed case, the flag consequence gives $`\nu_j\le1`$. At $`W=2`$ equality is required in the second width bound. A cut at $`1`$ forces two consecutive atoms of mass one, one even, impossible. Without such a cut there must be precisely two positive-contribution cuts, with their difference one. Thus there are three consecutive labels, with middle mass one and side masses positive summing to one. Again the lower endpoint at count one is nonintegral, impossible.

In all remaining cases $`0\le\alpha\le1`$. In the pointed case every atom below one would give width strictly above $`2-\alpha`$. In the half-plane case every atom at most one would give width at least $`2-\alpha`$ to which we add $`\alpha+V> \alpha`$. Thus some odd label $`a`$ has mass $`\beta\ge1`$, strictly greater than one in the half-plane case. Let $`M_-,M_+`$ be the masses strictly to the left and right of $`a`$, and $`L,R`$ their horizontal distances from $`a`$ summed with these masses.

At layer count one the closed interval contains $`a`$. Its extension by the horizontal contributions cannot contain either adjacent even integer in its interior. Consequently

```math
M_-<1,\qquad M_+<1,\qquad L\le1-V,\qquad R\le1-\alpha. \tag{5}
```

Indeed if the left mass were at least one, the furthest one unit would have displacement at least one. Equality requires all the mass on that side at $`a-1`$ and $`V=0`$, impossible by the strict even bound in the pointed case. The right-hand argument uses $`\alpha`$ in place of $`V`$, and $`\alpha=0`$ can occur only in the pointed case. With each side below one we can take its whole mass and fill at $`a`$, yielding the last two bounds.

Suppose $`\alpha<1`$. Then $`\beta>1`$, since $`M_-+M_+=3-\alpha-\beta<2-\alpha`$. We have $`M_-\ge2-\beta>0`$ by (5), and $`R+\alpha>0`$ since if $`\alpha=0`$ the two side masses sum to more than one. At layer count two we will hit the even integer $`2a`$. Take proportions $`u,v`$ of the left and right masses, respectively, and use $`v\alpha`$ of the positive horizontal contribution. Choose

```math
uL=v(R+\alpha),\qquad 0<u,v\le1,\qquad\max(u,v)=1.
```

The chosen layer mass $`n=uM_-+vM_+`$ is strictly above $`2-\beta`$. If $`u=1`$ this follows from $`M_-\ge2-\beta`$, since equality there requires $`M_+=1-\alpha>0`$. If $`v=1`$, use $`u\ge\alpha`$ to get

```math
n\ge\alpha M_-+M_+>M_-+M_++\alpha-1=2-\beta,
```

using $`(1-\alpha)(1-M_-)>0`$. We also have $`n<2`$. Reduce both proportions slightly to give upper slack, then fill to two at $`a`$. This construction is valid for infinite support by first truncating while preserving the strict inequality on $`n`$, choosing the balanced proportions for the truncated sums. It gives the forbidden hit.

## 6. The remaining half-plane case

We are left with $`D=\alpha=1`$ in Section 4. Here $`W=2`$, $`1<\beta<2`$, and (5) gives $`R=0`$. Put $`t=2-\beta\in(0,1)`$. Since $`A_-=1-K`$,

```math
t=M_-\le L\le1-V\le K.
```

Use the flag given by $`B`$ of even mark, the odd layer coset at $`a`$ modulo $`B`$, and the direction of $`A`$ last. By the boundary concentration of Section 4 the first and last rows have limiting masses at least $`K`$ and one, and the second has mass at least $`\beta<2`$. This forces $`K+\beta+1\le3`$, so $`K=t`$. Hence $`L=t`$, $`V=1-t`$. Every negative boundary column is $`(-1,0)`$ and every other layer label is $`a-1`$.

Shear horizontally by $`1-a`$, an even number. Take field coordinates with $`A=(1,0,0)`$, $`B=(0,0,1)`$ and the first two coordinates given by the sheared map $`F`$. On all but $`o(p)`$ positions we now have the following exact forms, with marks equal to the displayed first integer coordinate modulo two.

| Type | Projection | Limiting mass |
| --- | --- | --- |
| $`A`$ | $`(1,0,0)`$ | $`1`$ |
| $`B`$ | $`(0,0,1)`$ | $`t`$ |
| $`D`$ | $`(-1,0,1)`$ | $`1-t`$ |
| $`C_z`$ | $`(1,1,z)`$ | $`2-t`$ |
| $`E_z`$ | $`(0,1,z)`$ | $`t`$ |

The $`z`$ labels are arbitrary field elements. We reuse $`D`$ as a type name only in the rest of the argument. Each projected value among the $`C_z`$ occurs at most $`p-1`$ times by the line bound.

**Controlling arbitrary exceptional subsets.** For a subset $`T`$ of the exceptional positions, take $`X(T)\in C_{2p}`$ given by its first field coordinate modulo $`p`$ and its mark modulo two. We claim

```math
\sup_T |X(T)|_{2p}=o(p), \tag{6}
```

where the norm denotes distance to zero. Otherwise pass to violating subsets with

```math
[-X(T)]_{2p}/p\to r\in(0,2),\qquad [-y(T)]_p/p\to s\in[0,1],
```

where brackets denote least nonnegative representatives, and $`y`$ is the second coordinate.

We seek limiting counts in units of $`p`$, writing $`a',b,d,c,e`$ for the five rows in order. To correct the first two coordinates and mark, choose $`u=s`$ or $`s+1`$ and require

```math
c+e=u,\qquad a'-d+c=r.
```

We choose $`c,e`$ with strict slack and use all feasible integer choices for the other counts. Given $`0<c<2-t`$, $`0<u-c<t`$, the interval for $`d`$ is

```math
0<d<1-t,\qquad 0<r-c+d<1.
```

Its length when positive is $`1-t-\operatorname{dist}(r,[c,c+t])`$. Put

```math
w(c)=\min(c,2-t-c,1-t).
```

We claim we may arrange

```math
c-w(c)<r<c+t+w(c). \tag{7}
```

For fixed $`u\in(0,2)`$ the allowed $`c`$ form the open interval
$`(\max(0,u-t),\min(u,2-t))`$. The two endpoints in (7) are nondecreasing continuous functions of $`c`$, and the union of these open intervals is an interval by continuity and positive width. For $`u=1`$ it is $`(0,2)`$, covering $`s=0`$ and $`s=1`$. For $`0<s<1`$, the branch $`u=s`$ starts at zero and ends at $`\min(2s+t,s+1)`$, whereas $`u=1+s`$ starts at $`\max(s,2s-t)`$ and ends at two. These intervals overlap, proving the claim.

Fix such a $`c,u`$. Take a nearest integer to $`pc`$ for the $`C`$ count. The $`E`$ count is determined by taking the exact target $`[-y(T)]_p`$ or $`p+[-y(T)]_p`$ for their combined count. Fix any $`E`$ subset of that size. For each integer $`D`$ count in the exact interval giving a valid $`A`$ count, set the latter equal to $`[-X(T)]_{2p}`$ minus the $`C`$ count plus the $`D`$ count. Thus first coordinate, second coordinate and mark are corrected exactly. The number of available $`D`$ counts divided by $`p`$ tends to

```math
1-t-\operatorname{dist}(r,[c,c+t])>0.
```

The $`B`$ counts independently supply an interval of length $`(t+o(1))p`$ in the last field coordinate.

For the $`C`$ subset of the prescribed size we can also switch disjoint pairs of unequal $`z`$ labels. A multiset of size $`n`$ with maximum multiplicity $`m`$ permits $`\min(\lfloor n/2\rfloor,n-m)`$ disjoint unequal pairs. When a majority value exists, pair every other entry with it. Otherwise order equal values consecutively and pair the first $`\lfloor n/2\rfloor`$ entries with those $`\lceil n/2\rceil`$ places later. To put one of each pair into the selected subset, also cap the pair count by the subset size and its complement size. Hence at least $`(w(c)-o(1))p`$ switches are available, since $`n/p\to2-t`$ and $`m/p\le1`$.

By Cauchy–Davenport the $`B,D`$ count intervals and the independent two-element switch choices together cover the last field coordinate, since

```math
t+1-t-\operatorname{dist}(r,[c,c+t])+w(c)>1
```

by (7). The resulting nonempty marked zero proves (6) by contradiction.

**Finishing the exceptional terms.** Choose for each exceptional term the small integer lift of its first field coordinate with the prescribed parity, using (6). All exceptional subset sums of these lifts are $`o(p)`$ in ordinary integers, uniformly. Indeed the partial sums of the positive lifts cannot leave the $`o(p)`$ neighborhood of zero for another such neighborhood of $`2p\mathbb Z`$ by steps of size $`o(p)`$. Apply the same argument to the negative lifts.

Use the displayed first coordinates on the five main types. Their positive and negative totals divided by $`p`$ tend to $`3-t`$ and $`-(1-t)`$. Thus every subset has integer weight strictly between $`-p`$ and $`3p`$ for large $`p`$. Every nonempty projected zero has odd mark and weight divisible by $`p`$, so its weight must equal $`p`$.

Multiply the ordinary projected-zero indicator by $`1-\binom{W}{p}`$ over $`\mathbb F_p`$, where $`W`$ is this integer subset weight. The binomial has Boolean degree at most $`p`$ by extracting the coefficient of $`z^p`$ in

```math
\prod_i\big(1+X_i((1+z)^{W_i}-1)\big),
```

with individual lifts $`W_i`$ and Boolean variables $`X_i`$. Formal series also handle negative exponents. This gives the empty-set indicator in degree at most $`3(p-1)+p=4p-3`$, below the number $`4p-2`$ of variables. The contradiction proves the reduction. $`\square`$
