# Three near-full odd stocks suffice

[Main results and proof index](README.md)

**Theorem G.** There exist absolute $`\epsilon>0,p_0`$ such that for all primes $`p>p_0`$ a tuple of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ has a nonempty zero sum whenever three distinct terms each occur at least $`(1-\epsilon)p`$ times and all three have odd mark. The other marks are arbitrary.

We use the [four-stock theorem](four.md), its Fourier argument on three dependent stocks, the [phase tools](phases.md) and the [mixed-order flag lemma](tools.md#2-cancellation-along-mixed-rows). We also use [Theorem D](plane.md), which depends on ordinary flag stability.

## 1. The correction forms and parity

Suppose there are counterexamples along primes tending to infinity with three odd stocks of size $`p-o(p)`$ each, with projections $`A,B,D`$. Every nonempty projected zero has odd mark and length between $`p+1`$ and $`3p-2`$. Every line through zero has at most $`p-1`$ positions by cyclic partial sums and this lower length bound. Thus the three projections are independent. Indeed in case of dependence their relation has full support, and opposite multiples with all counts available give two projected zeros whose marks add to three modulo two, impossible.

The exterior is a list of $`p+o(p)`$ terms. If a projected value there occurs $`p-o(p)`$ times, the four-stock theorem applies. Assume therefore that no such concentration holds even on a subsequence. Write an exterior projection as

```math
-a_i A-b_i B-h_i D
```

and let $`c_i`$ be its mark. The correction counts for an exterior selection $`T`$ in the three stocks are

```math
[a(T)]_p,\qquad [b(T)]_p,\qquad [h(T)]_p.
```

Use the phase model on $`(1,a_i,b_i,h_i,c_i)`$, taking the denominator to be even. Call the count fraction $`k`$ and the three correction forms $`x,y,z`$. The mark is fixed on each occupied type. Counts of each type can have prescribed parity and any prescribed residue modulo a fixed multiple of the common denominator, with the auxiliary counts on each type divisible by this multiple. All arguments on finite type lists can first include finitely many witnesses for variability and independence. Statements exact on every fixed occupied type pass to $`p-o(p)`$ positions by truncation. None of $`x,y,z`$ has zero gradient. Otherwise $`p-o(p)`$ exterior terms and two stocks would lie in a plane through zero, contradicting Theorem D.

**Cut rule.** Any interior integral cut of a correction form must coincide with another cut. To justify this rule one must keep track of parities of the counts even when their underlying coefficients are unrestricted field elements. Use the phase model also on the three half-coefficients $`a_i/2,b_i/2,h_i/2`$ in the field. A count with phase $`\{X\}`$ obtained by doubling a half-phase $`\{X/2\}`$ has parity exactly the carry in that doubling, since $`p`$ is odd. Thus, in a neighborhood avoiding other cuts and fixing the count residues, a single crossing changes the limiting parity, whereas the corrected mark must be odd on both sides. The gradient relations are unchanged by adding the half-coefficients. All free phases can be varied locally in real coordinates. For rational coefficients the same rule follows by using counts differing by multiples of twice a common denominator.

Group the nonzero forms into classes of proportional gradients. Proportionality yields an exact relation in the field on $`p-o(p)`$ positions. A class may be written as $`n_j f`$ with relatively prime fixed nonzero integer multipliers $`n_j`$ and a common form $`f`$, by clearing rational denominators and using an integral combination. A singleton class has no interior cuts. Such a form cannot have a free part. Its rational coefficients are all of one sign or zero, and their weighted mean in absolute value is at most $`1/m`$, for their least common denominator $`m`$, by Section 2 of the phase tools. If constant, they are $`1/m`$ or $`-1/m`$. If variable, they include zero.

A variable singleton form must be nonnegative. Suppose instead that it is nonpositive, with a negative type. On an occupied type where it vanishes the other two coefficients are both nonzero outside $`o(p)`$ positions, by the line bound with the individual stocks. We can choose a nonempty subset of this zero type with both other counts uniformly interior. Indeed split off two disjoint sublists of linear size. The first has at least linearly many distinct subset sums on one coordinate, since each nonzero summand increases the set of subset sums by at least one until it is full. The second has the same property on the other coordinate. Choose a subset from each with its designated phase a fixed positive distance from zero on the circle. If neither subset alone works for both coordinates at half this distance, their union does.

Now append a subset of the negative type with both other **half**-phases sufficiently near zero and with an even, strictly negative raw value on the singleton coordinate, of magnitude between two small positive multiples of $`p`$. To do so take a large fixed number of disjoint blocks of this type, each of the same sufficiently small positive count fraction and with count divisible by twice the common denominator. Partition the two-dimensional torus of the other half-phases into finitely many boxes of suitably small diameter. Two prefix sums of the blocks belong to one box. The intervening blocks work, since their total count is still small and positive. The two other correction counts retain their parity and availability. The singleton coordinate changes from count zero to an available odd count near $`p`$, while the exterior mark is unchanged. This contradiction proves the claim.

## 2. Proportional forms with cuts

Suppose some form has an interior cut. Its class has at least two members. Its common form $`f`$ has no zero coefficient on any positive mass of positions, by the line bound in the case of two members and by absence of zero projections for three.

First suppose $`f`$ has a free part. The integer cut at zero of $`f`$ can be crossed inside the parameter domain, varying a free phase. Three class members would violate parity by simultaneous odd multiplicity. With two members, every cut of either must match a cut of the other. Their multipliers therefore have equal absolute value, by testing $`1/\max |n_j|`$.

Now take $`f`$ rational. If it has coefficients of both signs, a bounded positive integer choice on two types cancels $`f`$ exactly. For three members this is a short projected zero. For two members the remaining singleton must be a negative constant $`-1/d`$ with $`d\ge1`$, since otherwise after scaling the bounded choice to clear denominators it would again give a short zero. Take small positive fractions of the two types in that same ratio and counts in fixed integer multiples of the cancelling choice, divisible by twice all denominators. The two class counts are zero and the singleton correction is interior. Perturb the ratio on either side, still with counts divisible by twice all denominators. Opposite signs of the two multipliers are impossible, since one count would wrap and one would not, changing parity from the exact cancellation. With equal signs, approach the ratio on the side where both raw counts are negative. At a fixed small limiting total fraction $`k>0`$, the length divided by $`p`$ tends to

```math
3+(1-1/d)k.
```

The upper length bound forces $`d=1`$. But now the exact cancelling ratio gives length $`p`$, impossible.

Thus take $`f`$ positive on its occupied types. With $`m`$ its least common denominator, the weighted mean is at least $`1/m`$. It exceeds $`1/m`$ unless every coefficient is $`1/m`$. In the strict case every desired phase of $`f`$ occurs on an interior section of a finite box by using the centers in the grid of denominator $`m`$. In particular an integral cut simultaneously on three members is impossible. In the case of two members comparison at $`1/\max|n_j|`$ again gives equal absolute multipliers. In the equality case all three members would be constant, contrary to diffuseness. For two members the phases attained in the interior are exactly the points off the grid of denominator $`m`$. If a member has an interior cut, $`1/|n_j|`$ is off that grid, as otherwise all its cuts lie on it. Each such point must be a cut of the other member. Applying this in both directions again gives equal absolute multipliers.

We are left with a pair $`x=y`$ or $`x=-y`$ of coefficient forms on $`p-o(p)`$ terms. We next treat these relations independently of whether they have cuts.

## 3. Equal or opposite corrections

Suppose $`x=y`$ or $`x=-y`$, with the third form not proportional to the pair. Its rational coefficients $`h_i`$ are as in Section 1. At interior counts the first pair contributes even parity in the equal case and odd parity in the opposite case. With all count residues zero, small positive count fractions and generic phases, the exterior mark is even. Hence in the equal case the third form is a negative constant $`-1/d`$, and in the opposite case it is nonnegative.

In both cases every $`h_i`$ is integral. In the equal case, if $`d>1`$, choose a count residue giving a nonzero third center at most $`1/2`$. At sufficiently small generic positive fractions the third phase is then strictly between $`0`$ and $`1/2`$, since the raw slope is negative. Double the count fractions and residues. This gives an even exterior mark and an even third correction, a contradiction. For the opposite pair, if a coefficient is nonintegral, choose instead a center at least $`1/2`$. With small generic positive fractions and positive third raw slope its phase is strictly between $`1/2`$ and one, so doubling gives an odd third correction, again impossible. In these tests the doubled pair is kept interior by generic choice. Equivalently use actual selections with doubled residues. The doubled third count is the reduction of twice an integer count with the original third phase, since the rational raw contribution changes by an even integer under count adjustments divisible by twice the denominator. No repeated use of a position is necessary.

In the equal case $`h_i=-1`$, and all exterior marks on the occupied types are odd. In the opposite case $`h_i\ge0`$ and $`c_i\equiv h_i\bmod 2`$. To check these statements test a count residue one on the given type and zero elsewhere, with small generic positive fractions. The equal-pair third correction is $`p-|T|`$, and the opposite-pair third correction is the unwrapped sum of the nonnegative integer coefficients.

In the equal case first truncate the occupied types to a list of $`p-o(p)`$ positions numbering at most $`p-1`$. This can be done along a diagonal choice of increasing finite sets of types. Let $`s_D`$ be the number of copies of $`D`$. Take a maximal family of disjoint nonempty zeros of the $`a_i`$ on this list. If their union has size $`n\ge p-s_D`$, then its $`a`$ and $`b`$ sums are both zero. It uses no $`A,B`$ corrections, and $`p-n`$ copies of $`D`$ give a projected zero of length $`p`$, impossible. Thus deleting that union leaves $`p-o(p)`$ entries with no nonempty $`a`$-zero.

In the opposite case keep $`p-o(p)`$ terms with sum of the $`h_i`$ at most $`s_D`$. This is possible by the weighted mean bound of one, first truncating to finitely many types and then passing diagonally. An excess of $`o(p)`$ in the sum is removed by deleting at most $`o(p)`$ terms with positive coefficient. The retained $`a_i`$ are zero-sum-free, since a nonempty zero on $`T`$ uses no $`A,B`$ corrections and $`\sum_{i\in T} h_i`$ copies of $`D`$ would give an even-marked projected zero.

A cyclic zero-sum-free list of length $`p-o(p)`$ has one value on $`p-o(p)`$ terms. Indeed omit one position so the subset sums miss its negative. Take disjoint unequal pairs maximally on the remainder. Each gives four subset sums since opposite elements cannot occur. Cauchy–Davenport on these pairs and remaining singletons bounds the number of pairs by $`o(p)`$, proving the claim. Thus $`a_i`$ is concentrated. In the equal case the whole exterior projection is concentrated. So too in the opposite case if $`h_i`$ is constant, a contradiction.

Otherwise a positive fraction in the opposite case has $`h_i=0`$, hence gives copies of a single even projection $`X=-a(A-B)`$ where $`a\ne0`$ is the common value. Use the mixed flag with generators $`(X,0),(A,1),(D,0)`$ of orders $`p,2p,p`$. Both odd stocks $`A,B`$ are in its second row. Both marks above $`D`$ are in its last row. The first row has a positive fraction of $`p`$ positions, the others have capped deficits $`o(p)`$. Their total deficit is below $`p`$, contradicting the mixed-order flag lemma.

## 4. No interior cuts

We may now assume no individual correction has an interior cut. Each has rational coefficients of one sign, and each variable form has a zero on some occupied type. A variable form is therefore a singleton in its proportionality class, since two zero coefficients on one occupied type are impossible. Consequently the conclusions of Section 1 apply to all three forms. At least one form is variable. For small positive fractions and zero count residues, the number of negative coefficients among the three forms, counting a nonpositive form with some nonzero coefficient as negative, must be odd by parity. Variable forms are nonnegative, so exactly one is negative. After relabeling write it as $`h_i=-1/d`$. Write the remaining coefficients as $`a_i,b_i\ge0`$.

We record the constraint on denominators carefully. Use the three **positive orientations** of the rational forms, with coefficients $`a_i,b_i,1/d`$. For small positive generic count fractions and any prescribed count residues, let $`A',B',H'`$ denote their least residues in integers from $`0`$ to $`p-1`$. All three are interior, and the actual third correction is $`p-H'`$. Consequently

```math
A'+B'-H'+c(T)\equiv0\pmod2.
```

The three centers from varying count residues form a finite subgroup of the three-torus. For any two of its elements $`u,v`$, the number of coordinates with $`[u_j]_1+[v_j]_1\ge1`$ is even, using representatives in $`[0,1)`$. Here is a residue proof. Prescribe residues modulo twice a common denominator, including the marks among the type data. In each positive orientation write $`d(r)`$ for the limiting center of the half-coefficient on residue vector $`r`$, so the center for the original coefficient is $`c(r)=\{2d(r)\}`$. These are additive modulo one. At sufficiently small positive generic fractions the parity of the least residue is $`\pi(r)=\lfloor 2\{d(r)\}\rfloor`$, since the perturbation from the center is positive even at the cuts. In particular

```math
\pi(r)+\pi(r')-\pi(r+r')\equiv\lfloor c(r)+c(r')\rfloor\pmod2.
```

This follows by adding the doubled half-centers, with the representatives of $`c`$ in $`[0,1)`$. Apply the parity equations separately to $`r,r'`$ and $`r+r'`$. The exterior mark is additive, giving the assertion, including the equality case.

Taking $`v=-u`$ shows that every nonzero element has exactly two nonzero coordinates. These pairs of coordinates must be fixed. Otherwise two different pairs intersect in one coordinate, and the sum and difference of the two elements must vanish in that coordinate. Its value is then $`1/2`$ on each element. Adding the two elements gives exactly one carry, impossible. On the fixed pair, the coordinates must agree. Indeed all the carries in adding $`u`$ successively to itself coincide on the two coordinates, so the integer parts of every positive multiple of their representatives coincide. This forces the two representatives equal. By the formula for centers in the phase tools these are congruences of the rational coefficients modulo integers.

If $`d>1`$, one of the positive coefficients, say $`b_i`$, is $`1/d`$ modulo one on every type. Its least common denominator is $`d`$. The upper bound $`1/d`$ on its mean forces $`b_i=1/d`$ identically. This is an opposite pair with $`h_i`$, excluded in Section 3. Thus $`d=1`$. The positive coefficients agree modulo one on every type. If one is constant $`1/m`$ with $`m>1`$, the same mean argument makes the other constant too. A constant one gives an opposite pair with $`h_i`$. So both $`a_i,b_i`$ are variable. Each has a positive-mass zero type at which the other coefficient is strictly positive. In particular their gradients and the count gradient are pairwise nonproportional.

## 5. A weight of one for every proper projected zero, in units of $`p`$

Adjoin minus the total including its mark, giving a tuple of length $`4p-1`$ and total zero. Every proper nonempty projected zero still has odd mark and length between $`p+1`$ and $`3p-2`$ by complementing. Retain $`p-o(p)`$ of the exterior positions having the form

```math
D-a_i A-b_i B,\qquad a_i,b_i\ge0
```

just obtained, with a common fixed denominator. Call them the variable row. All remaining terms outside the three stocks, including the adjoined one, are exceptional, of total number $`o(p)`$.

The $`D`$ coordinate of the sum of any subset of the exceptional terms has signed representative $`o(p)`$ uniformly. Otherwise take a nonzero limiting phase and fix that subset. The three low correction forms, varying the fractions on the variable row with zero count residues, are translated versions of $`x,y,-k`$. Select finitely many occupied types including the two zero types, with total mass larger than the count fraction of the interior cut in the translated $`-k`$. Such a cut can be isolated from both other cuts by nonproportionality. Fractions on either side give available corrections, with an unchanged exceptional mark and counts differing by multiples of twice all denominators on each type. Only the $`D`$ correction changes parity, a contradiction. This proves uniform smallness. The signed $`D`$ coordinates of exceptional terms therefore add as integers on all subsets, since at each step the difference from the small representative is $`o(p)`$ and divisible by $`p`$.

Give weight one to $`D`$ and every variable-row term, zero to $`A,B`$, and the signed $`D`$ coordinate to each exceptional term. The full tuple has weight $`2p`$ by its size distribution, divisibility by $`p`$ and total projection zero. Every projected zero has weight $`0,p`$ or $`2p`$. By complement it suffices to exclude weight zero for nonempty proper ones.

Suppose a projected zero has weight zero. It uses $`o(p)`$ variable-row terms and $`o(p)`$ copies of $`D`$. Pass to limiting fractions of the two $`A,B`$ counts. We append a small fixed positive fraction of variable-row terms, in counts on each type divisible by twice the common denominator. The new correction on $`D`$ is the old one minus the appended count plus $`p`$, available since the appended count is a small fixed fraction. It changes parity. On $`A,B`$ add the corresponding raw increases from the appended terms, reducing modulo $`p`$. These increases are nonnegative even integers. We can choose the appendage so that the total number of wraps on $`A,B`$ is even.

* If neither fraction is one, take a sufficiently small fraction from a fixed type, so neither count wraps and both stay available.
* If just one fraction is one, use the type with zero coefficient there and positive other coefficient. The first count stays available and the other does not wrap.
* If both are one, use small fractions on both zero types. Each count wraps and its new value is available.

The appended positions have even total mark. Thus the new corrected selection has even mark, and is proper and nonempty since its variable-row fraction is interior. This proves the required impossibility.

On the original tuple multiply the degree-$`3(p-1)`$ indicator of projected zero by

```math
1-\binom{w(I)}p
```

in the field, with $`w`$ the additive integer weight. This binomial has Boolean degree at most $`p`$ by extracting degree $`p`$ in $`(1+z)^{w(I)}`$, also for negative weights. Since every nonempty projected zero has weight $`p`$, the product represents the empty-set indicator in degree $`4p-3`$, below the number of variables. This contradiction proves Theorem G.

## 6. Arbitrary marks on three projected stocks

**Theorem H.** The conclusion of Theorem G holds if three distinct **projected vectors** each occur at least $`(1-\epsilon)p`$ times. Their marks can be arbitrary, even among copies of one projection.

Assume a contrary family. The three projections are independent by Theorem D. Apply the same phase model to the $`p+o(p)`$ exterior terms, using the three correction forms in the projected basis. No gradient vanishes, by Theorem D. The phase model therefore supplies a projected zero using strictly interior counts on all three stocks, by avoiding the finite union of cuts on a suitable open box. Exchanging selected and unselected copies forces each stock to be homogeneous in its mark. At least two stocks are odd, by the [sparse-marks theorem](../fixed-cofactor/sparse-marks.md) since the exterior has only $`p+o(p)`$ terms. If all three are odd use Theorem G.

Write $`A,B`$ for the odd stocks and $`D`$ for the even one. The exterior contains at least $`\delta p`$ odd terms for some $`\delta>0`$ by the same sparse-marks theorem. Only the first two corrections occur in the parity condition

```math
[a(T)]_p+[b(T)]_p+c(T)\equiv1\pmod 2.
```

The cut rule now applies to these two forms, and the third need only be interior on the two sides of a cut. If a third cut coincides with the first or second this still holds on both sides after choosing generic parameters.

If either of the first two forms has an interior cut, it must be paired with the other. Write them as $`n_1 f,n_2 f`$ as in Section 2. If $`f`$ has a free part or is rational with one sign, the same comparison of cut locations forces $`|n_1|=|n_2|`$. If its rational coefficients have both signs, use the following argument.

For the mixed-sign case take two occupied types of opposite $`f`$-sign. Clear denominators to choose a fixed positive integer combination of these types cancelling $`f`$. A block with those counts, doubled to ensure even exterior mark, has zero $`A,B`$ corrections. Take at least $`\epsilon' p`$ disjoint such blocks for a fixed $`\epsilon'>0`$. A block with zero $`D`$ correction would be a forbidden nonempty zero sum. Otherwise the subset sums of their $`D`$ corrections have at least $`\min(p,1+\lfloor\epsilon' p\rfloor)`$ distinct values, since adding a nonzero residue grows a proper nonempty set in the prime cyclic group. This holds even if the third corrections vary within either type. One nonzero value avoids all $`o(p)`$ unavailable residues. Correct that union with copies of $`D`$, whose mark is even. This again produces a forbidden zero sum.

An equal pair gives a contradiction immediately by taking generic interior counts with all count residues even. An opposite pair gives first two correction counts summing to $`p`$. Hence every occupied type is even, by prescribing count residue one on that type and zero on the others with generic phases. This contradicts the positive mass of odd exterior terms. This deals with interior cuts.

In the absence of interior cuts, each of the first two coefficients is either a nonzero constant $`\pm1/m`$, or variable with zero on an occupied type and all nonzero values positive. Indeed the proof of Section 1 for the sign uses only preservation of the other two correction parities and their availability. At small positive fractions with zero count residues only one of the first two terms wraps. Thus one coefficient, say $`a_i`$, is a constant $`-1/d`$ and the other, $`b_i`$, is nonnegative. Apply the center carry argument of Section 4 with just two coordinates $`1/d,b_i`$. The third correction can be kept interior by choosing generic fractions and free phases separately at the three residue vectors. It has no effect on the parity. The centers of $`1/d`$ and $`b_i`$ agree on every type.

For $`d>1`$ the mean bound gives $`b_i=1/d`$, an opposite pair as before. Thus $`d=1`$ and the $`b_i`$ are nonnegative integers of mean at most one. If constant they are one and we again have an opposite pair. Otherwise a positive mass has $`b_i=0`$. The parity congruence at small fractions with prescribed residues gives $`c_i\equiv1+b_i`$ on all occupied types. In particular the zero types have odd mark and are in the projected coset $`A+\langle D\rangle`$. Use the mixed flag with generators $`(D,0),(A,1),(B,0)`$. The first and last rows have capped deficits $`o(p)`$ and the middle row of order $`2p`$ contains the $`A`$ stock plus at least a fixed positive fraction of $`p`$ exterior positions. This is a total deficit below $`p`$, the final contradiction.
