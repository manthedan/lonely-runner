# An asymptotic gap for the forced affine plane

[Main results and proof index](README.md)

**Theorem I.** There exist $`\epsilon>0,p_0`$ such that if a tuple of $`4p-2`$ positions in $`\mathbb F_p^3\oplus C_2`$ is zero-sum-free for a prime $`p>p_0`$, every affine plane avoiding zero contains fewer than $`(3-\epsilon)p`$ odd positions. Equivalently the defect $`d`$ in [Theorem E](affine.md) is bounded below by a positive multiple of $`p`$ asymptotically.

We use ordinary flag stability from Gao, Geroldinger, Wang and Zeng, [v5, Theorem 5.9](https://arxiv.org/pdf/2611.24775v5#page=27), the [three-stock theorem](three.md), and [Theorem D](plane.md). The only geometric selection input beyond ordinary stability is the [rank-two open selection lemma](pointed.md). All limits and choices of phases below are along subsequences as in the [phase tools](phases.md).

## 1. Two full stocks and two diffuse rows

Suppose such planes contain $`3p+o(p)`$ odd terms. Their projections are zero-sum-free since their normal coordinate is one, and any nonempty projected zero would have length $`2p`$ by the length bounds, contradicting odd mark. Ordinary flag stability in rank three, choosing actual terms as triangular basis elements, gives stocks of $`p+o(p)`$ odd copies each at $`A,B`$ and a third row of $`p+o(p)`$ odd positions at

```math
C+t_i(A-B).
```

Here $`A,B,C`$ are independent. Indeed all three flag rows have normal coordinate one, so row two is constant and row three has the displayed form. The exterior consists of a fourth row of $`p+o(p)`$ terms at

```math
-a_i A-b_i B-h_i C,\qquad\text{with mark }c_i\in\{0,1\}.
```

We can discard $`o(p)`$ positions throughout these limiting arguments. In particular discard all remaining odd positions in the given plane. Their number is $`o(p)`$ by the ordinary rank-three bound on the odd plane positions.

The last two rows must be diffuse, meaning that each has maximum projected multiplicity at most $`(1-\delta)p`$ on the subsequence for some $`\delta>0`$, by Theorem H. Their supports also cannot combine to give a stock of size $`p-o(p)`$. More directly, outside the stocks $`A,B`$ no projection in the entire tuple can occur $`p-o(p)`$ times by the same theorem. A correction uses a fourth-row selection $`J`$ of size $`k'`$ and a third-row selection $`I`$ of size $`[h(J)]_p`$. The required $`A,B`$ counts are

```math
[a(J)-t(I)]_p,\qquad [b(J)+t(I)]_p.
```

Whenever these counts and the third count are available, a nonempty correction has normalized total length

```math
\frac{|I|+|J|+[a(J)-t(I)]_p+[b(J)+t(I)]_p}{p}
  =1+2s',\qquad
s'=\left\{\frac{[\sigma(J)]_p}{p}+\frac{e(J)}2\right\},
  \quad \sigma_i=\frac{1+a_i+b_i+h_i}{2},\quad e_i=1-c_i.
\tag{1}
```

Indeed its residue is $`2\sigma(J)`$ and its parity is $`1+e(J)`$, which specify its length in $`[p+1,3p-2]`$.

**Endpoint restriction.** No such available choices can have $`s'`$ tending to either endpoint of $`[0,1]`$ with both low counts divided by $`p`$ bounded away from zero and one. At the low endpoint the complement is an ordinary projected zero-sum-free list of length $`3p+o(p)`$, and at the high endpoint deleting one position from this minimal projected zero gives such a list. By ordinary flag stability some projected value must occur $`p-o(p)`$ times. Neither $`A`$ nor $`B`$ can do so in this list, and no other value can do so in the original tuple by Theorem H.

## 2. The case $`a_i+b_i=0`$

Whenever this relation holds on $`p-o(p)`$ fourth-row terms keep just these. The $`h_i`$ are nonzero on a positive fraction of the row by Theorem D applied to the plane of $`A,B`$. At any interior third count fraction $`r`$ the diffuse third row gives linearly many distinct $`t`$-sums by the prescribed-count bound in the phase tools. We can therefore keep both low corrections interior. They add to $`p`$. Consequently

```math
[h(J)]_p+c(J)\equiv0\pmod2
```

for every realized interior third count fraction. Apply the phase model including $`1,h_i,h_i/2,c_i`$. The parity of the $`h`$ count is precisely the carry in doubling the least residue of its half in the field. Hence an interior integral cut of $`h`$ would be unmatched. Its coefficients are rational of one sign or zero with weighted absolute mean at most one by the phase tools. The sign is positive, since small positive fractions and zero residues modulo twice all denominators would give an odd correction for a negative sign. All coefficients are integral. Otherwise choose a count residue giving a center at least $`1/2`$, then small positive fractions making the phase strictly above $`1/2`$ and below one. Doubling the fractions and residues now gives even fourth mark and odd $`h`$ count. The coefficient integrality gives $`c_i\equiv h_i\bmod 2`$ by taking count residue one on each type in turn.

Retain $`p-o(p)`$ fourth-row positions with $`\sum h_i\le p-1`$. This is possible by truncation to finitely many occupied types followed by a diagonal choice and deleting at most $`o(p)`$ positive terms if necessary. Truncate the third row to at most $`p-1`$ terms too. In its plane with $`C,A-B`$ as directions, a projected zero in the two retained rows would have the exact third count $`\sum_{i\in J}h_i`$ by the $`C`$ coordinate. Its mark would be even. Thus this is an ordinary zero-sum-free list of size $`2p+o(p)`$ in a plane. Ordinary flag stability forces a concentrated projected value, again contradicting Theorem H.

## 3. Phase model and the length cuts

We may now assume $`a_i+b_i`$ nonzero on a positive fraction. Use the phase model on $`(1,\sigma_i,a_i,b_i,h_i,c_i)`$ and include half-coordinates as needed, with a common even denominator. Write $`k,S,x,y,H`$ for the count fraction and real affine forms of the normalized phases of the length parameter, the first two raw coefficients, and the third count. In $`S`$ include the center shift $`\sum e_i n_i/2`$ for the prescribed count residues $`n_i`$. Put $`s=\{S\}`$ and $`r=\{H\}`$. For $`0<r<1`$ the limiting $`t`$-sum phase $`T`$ of a third-row selection gives

```math
\{x-T\}+\{y+T\}=1+2s-k-r
\tag{2}
```

whenever both low corrections are interior. At each such $`r`$ we can keep both uniformly interior by the prescribed-count bound before any third-row rational description is chosen.

The gradient of $`H`$ is nonzero by Theorem D. The gradient of $`S`$ is also nonzero. Otherwise $`\sigma_i=0`$ on every occupied type. With zero count residues and interior $`r`$ attainable, (1) would allow only the impossible endpoint $`s'=0`$. At any limiting parameter for which $`s`$ tends to either endpoint, $`r`$ must also tend to an endpoint. Indeed if $`r`$ stays interior the prescribed-count bound supplies both low counts uniformly interior, contradicting the endpoint restriction. As usual we may approach such parameters through ordinary interior ones, using diagonal choices of actual selections.

### A rational reference on the third row

There is some open parameter box with $`k,r,s`$ interior and $`F=1+2s-k-r\ne1`$, since its gradient away from cuts is the nonzero gradient of $`x+y`$. We have $`0<F<2`$ by the available interior choices. For those fourth-row selections the first correction phases must miss an arc of positive length. For $`F<1`$ use a fixed closed subinterval of $`(F,1)`$ with nonempty interior. A phase there would have the other phase interior as well and the wrong total by their fixed sum modulo one. For $`F>1`$ use $`(0,F-1)`$. The prescribed-count result in the phase tools now gives rational third labels after subtracting an occupied reference value $`t_0`$. Replace $`C`$ by $`C+t_0(A-B)`$, so the fourth coefficients change to $`a_i-h_i t_0,b_i+h_i t_0`$. Reapply the phase model to these new labels. The parameters $`\sigma_i,h_i,a_i+b_i`$ are unchanged, and we still have the positive-mass zero reference type on the third row. The new rational third labels have finite absolute first moment. Otherwise, at the just-used fixed count fraction the real range of their sums is unbounded even with prescribed zero residues off the reference type, by the phase tools. This contradicts the missing arc. Write $`\bar t`$ for their limiting mean.

At a prescribed $`r\in(0,1)`$ we may take any interior composition of the third row, using the zero type to round the required count. Its real sum is $`T=\sum_j t_j\psi_j`$ with $`\sum_j\psi_j=r`$, plus the centers of the nonreference counts. The proportional composition or selected complements of a few types can be reached as limits with the indicated means, by finite approximation as in the phase tools.

### No cut in the length parameter

At an interior cut of $`S`$, the endpoint restriction forces a simultaneous integral cut of $`H`$. Thus their gradients must be proportional. Approach from the side $`s\to0`$. Since $`k`$ stays interior, (2) requires $`r\to0`$, by nonnegativity and the prescribed-count availability. Take third selections with $`T\to0`$ by using only the zero type. If at a point on the cut both $`x,y`$ are nonintegral, both low fractions stay interior, impossible. Thus one of $`x,y`$ is integral on a relatively open part of that cut and has gradient proportional to $`H`$. These assertions hold on finite boxes with all relevant witnesses for nonproportionality included. If neither proportionality held on all occupied types, witnesses for each failure could be included before taking the cut. This also covers an identically zero gradient.

Consequently, up to $`o(p)`$ terms, we have $`\sigma_i=\alpha h_i`$ and, say, $`a_i=\beta h_i`$ for fixed rational coefficients. Then $`b_i=(2\alpha-\beta-1)h_i-1`$ and the fourth row is $`B+h_i V`$ for a fixed vector $`V`$ at each prime. There can be no $`h`$-zero subset of size between $`p-\#B`$ and $`p-1`$, where $`\#B`$ is the retained $`B`$ stock size. Such a set could be completed with $`B`$ terms to a projected zero of length $`p`$. Truncate the fourth row to length at most $`p-1`$. Remove disjoint nonempty $`h`$-zero subsets until none remain. Their total removed size is less than $`p-\#B=o(p)`$, since the union would itself be an $`h`$-zero subset. The remaining cyclic zero-sum-free list of length $`p-o(p)`$ is concentrated by the unequal-pairs argument in Theorem G. This makes the fourth row concentrated, impossible. If the other proportionality holds, exchange $`A,B`$.

### Rationality and unmatched low cuts

Thus $`S`$ has no interior cuts. It has no free part, and on each occupied fourth type $`\sigma_i`$ is rational. Its nonzero coefficients have one sign by taking zero count residues. If the subgroup of centers of $`S`$ has order $`m`$, then

```math
\sum_i\mu_i|\sigma_i|\le1/m
\tag{3}
```

by the same grid argument as in the phase tools. Here $`\mu_i`$ denotes fourth-type masses. These centers include the extra mark shifts, so $`m`$ need not be the ordinary denominator. With zero count residues and $`k\downarrow0`$ the endpoint restriction rules out a free part in $`H`$. Furthermore, any count residues with zero center of $`S`$ must have zero center of $`H`$. Both facts follow by approaching through choices with $`k,r,s`$ interior.

If $`x`$ had a free part then $`y`$ would have its opposite since $`x+y=2S-k-H`$ modulo one. Varying that free phase at the parameter with $`F\ne1`$ would fill the forbidden arc. Hence all labels are now rational on their occupied types. With fixed centers, on any open chamber $`0<r<1`$ of fixed integer part of $`H`$ the first two low forms have no interior integral cuts. Indeed $`x-T,y+T`$ vary oppositely in a third composition direction by diffuseness, while their sum has the nonzero fourth gradient of $`x+y`$. Thus their gradients are nonproportional. An isolated cut would violate (2), whose right side is continuous there.

From now on write $`a_i,b_i,h_i,\sigma_i`$ also for their rational values on each occupied type. Relations such as $`a_i+b_i+h_i=2\sigma_i-1`$ are exact over the rationals by clearing fixed denominators. We always work with finite lists of types large enough to witness the stated properties, then pass to limits when using all masses.

## 4. A negative third coefficient

Assume some $`h_i<0`$. Use zero residues throughout for the moment and small positive fourth fractions with $`H<0`$. Then $`k\to0`$, $`r\to1`$. If $`\sigma`$ has positive sign the right side of (2) tends to zero. If it has negative sign the right side tends to two. Here and below the sign refers to nonzero coefficients, and we include a type witnessing that sign. Taking proportional third choices shows that $`\bar t`$ is an integer, and then varying the third count residues shows that every third coefficient is integral. Translate the reference by the integer mean, so that in the new coordinates $`\bar t=0`$. This is valid even if the mean is not occupied. The third correction count has phase $`H`$, so subtracting $`\bar t`$ from the coefficients and adjusting $`a_i,b_i`$ by $`\mp\bar t h_i`$ preserves the correction phases. Exact prescribed-count constructions still use the old reference type for rounding.

Both signs among the new integer $`t_j`$ occur with positive mass. With small fourth fractions and $`H<0`$, omit the fraction $`-H`$ from a third type on either side of zero. The real $`T`$ values thus cover $`[-|H|,|H|]`$ in the limit. The two low fractions in (2) must stay near zero from above, or near one from below, according to the sign of $`\sigma`$. Therefore

```math
x,y\ge |H|\quad(\sigma\text{ positive}),\qquad
x,y\le-|H|\quad(\sigma\text{ negative}).
\tag{4}
```

Precisely, use a sufficiently short ray of fourth fractions in a fixed direction and the no-cut assertion, then divide the resulting homogeneous inequalities by the ray parameter. This allows passage to the boundary of the positive cone of fourth fractions.

### Positive sign of $`\sigma`$

If both signs of $`h`$ occur, consider likewise a short ray with $`H>0`$. Select a fraction $`H`$ on a third type on either side of zero. The right side of (2) tends to one. Thus the real $`x-T,y+T`$ must have opposite signs throughout the interior choices and, in one orientation, $`x\le-H,y\ge H`$. The orientation is common by connectedness of the open cone with $`H>0`$ and the no-cut assertion, enlarging finite type lists if needed. By (4) we also have $`x\ge-H`$ when $`H<0`$. At the section $`H=0`$ this forces $`x=0`$, so $`x`$ is proportional to $`H`$. This holds on every occupied type by including witnesses of the two signs. The opposite orientation exchanges $`A,B`$.

Take a fixed positive integer combination of two fourth types of opposite signs cancelling $`h`$. It cancels $`a`$ as well and therefore has projection $`\ell B`$ for a rational $`\ell`$. Clear denominators by a fixed repetition. If $`\ell\le0`$ we obtain a projected zero of bounded length, using copies of $`B`$ as needed. Suppose $`\ell`$ is now a positive integer. Choose a small fixed ray with $`H<0`$, retaining ample unused copies of both designated fourth types. Choose proportional third fractions. Then the two required stock counts divided by $`p`$ are positive and as small as desired, by (4) and the zero mean. They are strictly interior by taking generic directions or the limits of the proportional choices.

Append an even number of copies of the designated combination, disjoint from the selection. Take this number to be a small positive fraction of $`p`$, large enough for its total $`B`$ coefficient to exceed the old $`B`$ count by a fixed positive fraction of $`p`$, and small enough for the total coefficient to be below $`p`$. This is possible by first making the original ray sufficiently short. The new $`B`$ correction is the old one minus that total coefficient plus $`p`$, and is available. All other counts are unchanged. The appended terms have even total mark, and the $`B`$ correction changes parity, a contradiction.

It remains that all $`h_i\le0`$. By (4) we have $`a_i,b_i\ge -h_i`$ on every type, including the zero types by continuity. Therefore

```math
2\sigma_i=1+a_i+b_i+h_i\ge1+|h_i|.
```

The mean of the right side exceeds one. By (3), $`m=1`$. All centers of $`S`$ are zero, so all centers of $`H`$ are zero and each $`h_i`$ is integral. Taking any prescribed residues on a short fourth ray with $`H<0`$ and using the zero third mean in (2) forces both remaining centers to be zero as well. Hence all $`a_i,b_i`$ are integral. At $`h_i=0`$ both coefficients are nonzero by the line bound with $`A,B`$, so $`2\sigma_i\ge3`$ there. At every negative $`h_i`$ we have $`2\sigma_i\ge2`$. The mean bound is at most two, forcing $`h_i=-1,a_i=b_i=1`$ on every occupied type. That gives a concentrated fourth row, a contradiction.

### Negative sign of $`\sigma`$

There are no positive $`h_i`$, since a small fourth direction with $`H>0`$ gives a right side tending to three in (2). We have $`a_i,b_i\le h_i`$ at all types by (4). At any $`h_i=0`$ the other two coefficients are strictly negative by the line bound. Take a small positive fraction of that single fourth type with count divisible by twice the common denominator. The third correction is zero and the two stock counts are both $`p`$ minus small positive even integers. This gives an even projected zero. Thus all three coefficients are strictly negative on every type.

For any count residue vector let $`s_0,x_0,y_0,r_0`$ be the corresponding centers of $`S,x,y,H`$ in $`\mathbb T`$. Use $`\langle u\rangle`$ for the representative in $`(0,1]`$. Approach zero along a short positive ray on which the raw slope of $`S`$ is negative, using proportional third choices with mean zero. All three correction slopes are strictly negative as well. First use (2) at a fixed sufficiently small positive distance, then take the limit. This gives

```math
\langle x_0\rangle+\langle y_0\rangle+\langle r_0\rangle
  =1+2\langle s_0\rangle.
```

At $`s_0=0`$ it forces $`x_0=y_0=r_0=0`$. Thus each of those three center homomorphisms factors through the cyclic group of $`S`$ centers of order $`m`$. In particular the three coefficients on each type have denominators dividing $`m`$, by testing the residues of individual types.

If $`m>1`$, add the identities for a residue vector mapping to $`1/m`$ and its negative. The two right sides sum to four. Each nonzero center on the left contributes one across the two tests and each zero center contributes two. Thus exactly one of the three homomorphisms vanishes at this generator, hence identically. The corresponding coefficients are integral on every type. All three are strictly negative, so $`|a_i|+|b_i|+|h_i|\ge 1+2/m`$ on each type. The same bound holds if $`m=1`$, when all are integral. But $`2\sigma_i=1+a_i+b_i+h_i`$ and (3) bound the mean by $`1+2/m`$. Equality forces the integral magnitude to be one and the other two to be $`1/m`$ on every type. This gives a concentrated fourth row, impossible.

## 5. Nonnegative third coefficients

Now $`h_i\ge0`$, with a positive coefficient on some occupied type. The sign of $`\sigma`$ is positive, since a negative sign again gives a right side tending to three for small fourth selections. With zero residues and small positive directions the real forms $`x-T,y+T`$ have opposite signs by (2). The orientation is consistent on the whole open chamber $`0<H<1`$ with zero residues by the no-cut property and convexity, using the constraint $`\sum\psi_j=H`$ on the third composition. After interchanging $`A,B`$ and negating $`t`$ if needed, take the first form negative.

There is a least occupied third label. Indeed test any fixed fourth direction with $`H>0`$ on sufficiently small multiples, with the third selection from a single occupied type. The inequality $`x-Ht_j\le0`$ gives a common lower bound, and the labels are in a fixed rational grid. Choose this least label as zero. This leaves the orientation unchanged in the zero-residue chamber $`0<H<1`$ and all new $`t_j\ge0`$. Testing that type gives

```math
P_i=-a_i\ge0,\qquad Q_i=b_i\ge0.
```

In fact $`P_i>0`$ for every occupied type. Otherwise a bounded positive count clearing the denominators would have bounded nonnegative third correction, filled entirely at the zero reference. The two stock counts would be zero and a bounded nonnegative integer, giving a short projected zero.

Write $`P,Q`$ for the real sums of the new coefficients $`P_i,Q_i`$ against fourth fractions. The third mean is finite and strictly positive by diffuseness. We claim

```math
\sum_i \mu_i h_i\le1,\qquad
\sum_i \mu_i P_i\le1,\qquad
\sum_i \mu_i Q_i\le1.
\tag{5}
```

On the chamber $`0<H<1`$ we have $`0<P+T<1`$ and $`0<Q+T<1`$ for interior choices by the no-cut assertion, starting near zero. If the first mean exceeded one, a finite positive ray would meet $`H=1`$ at an interior count $`k`$. Before this crossing take proportional third choices, so $`T`$ tends to the positive mean. Immediately after the crossing the third sum starts at zero again. Both $`P+T,Q+T`$ are strictly between zero and one just after the crossing, since their limiting values dropped by that positive mean and $`P,Q\ge0`$. A limiting zero is handled by the positive proportional third sum immediately after it. Thus on both sides the left side of (2) is $`1-P+Q`$ while the right side jumps by one, impossible because $`S`$ has no interior cut. This proves the first inequality. Now the chamber approaches every finite choice of fractions below their capacities with positive $`H`$, and the other two bounds follow.

### A pointed quotient

Use the rational vectors

```math
(t_j,1)\quad\text{on the third types},\qquad
(P_i,-h_i)\quad\text{on the fourth types}.
```

They have respective total masses one and one. Their first moments are finite by (5) and the third-row bounds. No nonzero finite nonnegative combination vanishes. All first coordinates are nonnegative, and those vectors where they vanish have second coordinate one. If every line through zero has mass less than one, the rank-two open selection lemma gives finite interior choices with two-coordinate sum in the lattice generated by these vectors. Require the finite set to include the third zero reference, a distinct third type, and all needed witnesses for nonproportionality.

Such a choice is an interior cut of the first low correction. To see the lattice issue explicitly, write the lattice point as a finite integer combination $`\sum_j n_j(t_j,1)+\sum_i n_i(P_i,-h_i)`$, enlarging the finite list to include the representation if needed. Prescribe counts on all types congruent to $`p n_j,p n_i`$ modulo a sufficiently large common denominator. The phase centers then cancel the two real coordinate sums. The second component says exactly that the third count fraction is $`\{H\}`$, strictly interior since we use interior third fractions. The third reference count may be rounded to the required exact count since its first coefficient is zero. It makes no difference if this last rounding changes the reference residue. The first component now gives $`P+T`$ integral with the prescribed centers. This contradicts the no-cut rule of Section 3 on an interior chamber. The rule applies at the chosen fractions because a third-composition direction changes $`T`$ while the sum of the two low forms has a nonzero independent fourth gradient.

Consequently a line has mass at least one. No third vector can be collinear with any fourth vector, by their signs and $`P_i>0`$. The third row is diffuse, so all fourth vectors are collinear. In particular every $`h_i>0`$ and $`P_i=\gamma h_i`$ for a fixed rational $`\gamma>0`$.

### The forced collinearity gives a cut

In this case the first low correction has phase

```math
-\sum_{j\in I}(t_j+\gamma)
```

in the field for a corrected choice, since $`|I|\equiv h(J)\bmod p`$. The new third labels $`t_j+\gamma`$ are strictly positive, rational and not all equal. Let $`b`$ be their least common denominator. Their mean is strictly larger than $`1/b`$. Hence one can choose a center and finite interior fractions of third types for which this shifted first phase has an interior integer cut. The third count fraction can moreover be taken off any fixed finite set: on this cut it varies over an interval since the labels are not constant. As usual include witnesses and the zero reference for the original list.

To ensure compatibility with the fourth count, prescribe the total third count residue $`j_0`$ modulo $`b`$ from those chosen third residues. The fourth rational coefficients $`h_i/b`$ are positive. If their least common denominator is $`m_0`$, their mean is at least $`1/m_0`$. With centers filling that grid they attain every phase in the interior except possibly the finitely many grid points. Choose fourth fractions and residues, with $`k`$ interior, to achieve

```math
\left\{\frac{h(J)-j_0}{b}\right\}_{\mathrm{phase}}=\frac{r}{b},
```

where the expression on the left means the limiting normalized field phase of $`(h(J)-j_0)/b`$ and $`r`$ is the chosen third count fraction. In this formula one must account for the center of the fixed residue $`j_0/b`$; this merely changes the finite list of excluded fractions. Then the actual fourth selections have $`[h(J)]_p\equiv j_0\pmod b`$ eventually. Indeed the least representative of $`(h(J)-j_0)/b`$ is strictly between zero and $`p/b`$ with linear slack, so multiplication by $`b`$ and addition of $`j_0`$ is an equality of ordinary representatives. Thus the prescribed third fractions and residues can be filled, including the reference count. The first low correction has precisely the integer cut just obtained, inside a chamber with $`r`$ interior. Again this is impossible by Section 3.

This exhausts the signs of the third coefficients and proves Theorem I.
