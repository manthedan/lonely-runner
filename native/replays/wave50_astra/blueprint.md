# First lonely laps

Set $`D=k+1`$, $`d=1/D`$ and normalize by the minimum speed so time is in laps. We seek the first positive time with every distance to the integers at least $`d`$. Write $`S_k`$ for the supremum over distinct positive integer speeds, allowing infinity for empty feasibility. The results below are $`S_4=31/45`$ (unattained), $`S_6<\infty`$, and an unconditional finite test for infinite supremum at each fixed size. They leave growth in $`k`$ open.

## FOUR · Bounding the search

Write the normalized speeds as $`1<a<b<c`$. Suppose the first time exceeds $`2/3`$. Then $`[1/5,2/3]`$ is covered by open bad intervals of the last three speeds. Use units of $`1/a`$ laps and put $`r=b/a=1+h`$ and $`s=c/a`$. Each full gap $`[m+1/5,m+4/5]`$ of the first of these three inside the window must be covered by the other two.

A connected component of their bad union contains at most one $`r`$-interval because no $`s`$-interval can bridge a gap of length $`3/(5r)`$. Only two flanking $`s`$-intervals can extend it, and extension on both sides requires $`2/(5r)>3/(5s)`$. Thus a full gap requires $`3<2/r+4/s`$, strengthened to $`3<2/r+2/s`$ when $`s\le3r/2`$. Hence $`r<14/9`$ and $`s<4`$. A single $`s`$-interval cannot suffice.

We prove $`a<8`$. Otherwise the full gaps have consecutive indices from $`M=\lceil(a-1)/5\rceil`$ through $`P=\lfloor 2a/3-4/5\rfloor\ge2M`$ (check $`M=2`$ directly and use $`a>5M-4`$ for $`M\ge3`$). Write the required $`r`$-center as $`m+y=n/r`$. The flank lengths give

```math
4/5-2/(5s)-1/(5r)<y<1/5+2/(5s)+1/(5r).
```

In particular $`0<ry<1`$ (use $`r<14/9`$), so $`z_m=\{mh\}=1-ry`$ satisfies $`1/5-h/5<z_m<4/5-4h/5`$. No step of size $`h`$ wraps. For $`s>3r/2`$ the bounds sharpen to $`1/3-h/5<z_m<2/3-4h/5`$. Otherwise the $`r`$-interval must cover at least one endpoint, giving either $`z_m<2/5-4h/5`$ or $`z_m>3/5-h/5`$. These alternatives cannot switch because their gap $`1/5+3h/5`$ exceeds $`h`$ when $`r<4/3`$. In every case $`z_P<2z_M`$, impossible since $`z_P=z_M+(P-M)h\ge2z_M`$.

For $`a\ge27/10`$ a full gap exists (for $`a\le6`$ take $`m=1`$ and otherwise $`m=2`$). Hence $`b<13,c<32`$. For smaller $`a`$ only the first positive $`a`$-interval can meet the window. The longest remaining segment has length at least $`\min(7/15,\max(4/(5a)-1/5,2/3-6/(5a)))\ge11/75`$. By the same two-speed component estimate its length is at most $`14/(15b)`$, giving $`b<7`$.

For this smaller case scale lap time by five. On $`[1,10/3]`$ enclose each speed $`a,b`$ in a cell $`[i/30,(i+1)/30]`$ with lower indices $`30\le i_a\le80`$ and $`i_a\le i_b\le209`$. Enlarge bad intervals to

```math
(30(5m-1)/(i+1),30(5m+1)/i),\qquad 1\le m\le5.
```

No other indices matter. Sorting and merging leaves a longest gap of length at least $`2/13`$ in each of 7905 cells (grid). One $`c`$-interval must cover it, so again $`c<32`$.

## FOUR · Exact chain bound and sharpness

Keep the factor five. Starting at $`1`$, whenever covered, jump to the right endpoint of a covering interval. To pass $`31/9`$ only positive indices $`n\le23`$ need be tried since $`5n-1<32\cdot31/9`$. Speed one cannot cover in this range. Store strict upper bounds $`A_{ij}`$ on ratios $`v_i/v_j`$, with diagonal ones for identities and index zero for speed one. Initially entries above the diagonal are one and those below are the row bounds $`8,13,32`$.

From $`u/v_i`$ to $`w/v_j`$ with $`w=5n+1`$ and $`j\ne i`$ require $`v_i/v_j<u/(w-2)`$ and $`v_j/v_i<w/u`$. For each new bound $`v_i/v_j<q`$ reject if $`q A_{ji}\le1`$, else tighten every entry by taking the minimum with $`A_{li}q A_{jm}`$ for entry $`(l,m)`$. These are necessary conditions by multiplication. The exhaustive recursion in the verifier visits 759 nodes including the root and finds $`\max u A_{0i}=31/9`$. All nonroot endpoints are strictly below their bound. Jumps increase strictly through a finite list, so feasibility occurs strictly before $`31/45`$ laps.

For integers $`n\ge2`$ take speeds $`(11n,24n+1,36n+1,99n+1)`$, denoted $`(p,x,y,z)`$. In five times original time the successive right endpoints

```math
1/p,\quad 11/z,\quad 6/y,\quad 6/x,\quad 26/z,\quad 11/y,\quad 31/z
```

increase and each next left endpoint (subtract two from the numerator) is strictly below its predecessor. At the end $`31(p,x,y)/z`$ lies componentwise in $`(1,4),(6,9),(11,14)`$. All cross-product differences are affine, positive at two and nondecreasing as checked at three. Thus the first lap time is $`341n/(5(99n+1))\to31/45`$. The replay also merges the actual open intervals and checks attainment for five family members.

## FIVE · Sharp within a ratio range

Suppose $`k=5`$ and $`v_5/v_1<16`$ in increasing one-based notation. Repeat the chain search in six times lap time, taking all initial lower-triangular bounds equal to 16. Include jumps by the minimum speed too. Use $`w=6n+1`$ for $`1\le n\le29`$, sufficient up to $`95/11`$ since $`6n-1<16\cdot95/11`$ is necessary. The 3333 nodes give maximum endpoint bound $`95/11`$. Endpoints contributed by speed one are integers in this scale and cannot equal that maximum. Thus the first time is strictly below $`95/66`$ laps.

For each integer $`n\ge1`$ take

```math
(p,a,b,c,e)=(9139n,20995n+1,26455n+1,34595n+2,45695n+1).
```

In six times original time the covering chain of right endpoints is

```math
1/p,\ 7/e,\ 7/c,\ 7/b,\ 7/a,\ 13/c,\ 19/e,\ 13/b,\ 19/c,\ 7/p,\ 37/e,\ 19/a,\ 25/b.
```

Again all successive overlaps and increases are strict. The final $`25(p,a,c,e)/b`$ lies componentwise in $`(7,11),(19,23),(31,35),(43,47)`$. The replay checks the affine differences at one and two for positivity and nonnegative slope, plus direct open-union and attainment checks for four members. Thus $`\tau=25p/(6b)\to95/66`$. This proves $`S_5\ge95/66`$ without a ratio restriction.

## SIX · Every tight six-speed tuple has a simple peak

Use the classical six-speed theorem INPUT_SIX_SPEEDS from the pinned graph. Every list of at most five positive integers has strict clearance above $`1/7`$ somewhere. Otherwise feasibility at $`1/7`$ occurs only among finitely many rational contacts. Adjoining a common multiple of their denominators as a new speed destroys every such time, contradicting the theorem.

Let six distinct primitive speeds have maximum clearance $`1/7`$. Every feasible time is a peak with contacts of both slopes, since otherwise a small move improves all contacts. Assume every peak has at least three contacts. Call speeds prime to seven units. If all are units, at times $`j/7`$ for $`j=1,2,3`$ the three contact counts sum to six, impossible. With at most three units take a strict time for the nonunits and shift by $`j/7`$. Each unit forbids at most two of seven shifts even for strict clearance unless both boundary points occur, in which case it forbids three. Choose the starting time generically in its open interval to avoid boundaries. Hence there are four or five units.

Write one peak in lowest terms as $`l/(7g)`$, possible by contact. Contacts are multiples of $`g`$, so $`7\nmid g`$ since there are at most two nonunits. Nonunits stay feasible under shifts by sevenths and cannot contact. All multiples of $`g`$ are units and block only the same one shift (where they vanish). Each remaining unit blocks two shifts and never contacts. Away from that one shift, any unblocked shift needs at least three contacts, all from a single absolute residue class of the multiples of $`g`$ modulo seven. There is at most one such class, giving at most two feasible shifts. Therefore at least four further shifts must be blocked, forcing exactly five units, exactly three multiples of $`g`$, and two outside units.

Denote the nonunit by $`W`$. Scale residue labels so the three multiples have class $`\pm1`$. At every $`m/g`$ with $`\|Wm/g\|>1/7`$ (one exists by taking $`7m\equiv l\pmod g`$ and shifting the peak by sevenths), index the seven shifts by the phase numerator of a positive-class multiple modulo seven, choosing sign freely. Shifts $`2,3,4,5`$ require strict blocking by the outsiders since only they could contact there. Each blocks a pair whose difference up to sign is its inverse class. The inverse differences for the available pairs have absolute classes one, three and two for differences one, two and three respectively. The three partitions into pairs thus give outsider classes $`(1,1),(1,2),(3,3)`$ up to order and signs.

For $`(3,3)`$ the pairs are $`\{2,4\},\{3,5\}`$. Multiplication by three shows each outsider $`v`$ must have $`1/7<\|vm/g\|<2/7`$. Among uniform residues of order $`N\ge2`$ the proportion above $`1/7`$ in norm is at least half with equality only at two, while the proportion strictly between $`1/7,2/7`$ is at most half with equality only at four. Check $`N\le14`$ directly and otherwise use errors at most $`2/N`$ around $`5/7,2/7`$. Thus $`W`$ has order two and both outsiders order four modulo $`g`$. Primitivity gives $`g=4`$, so precisely the outsiders are odd.

Write $`7^s\parallel W`$. Modulo $`7^{s+1}`$ multiply all speeds by the inverse of the first speed divisible by $`g`$ and change signs to obtain unit residues $`(1,1,1,i,j)`$ modulo seven with the first speed one modulo the full power. This merely permutes times of unit numerator over that power. At all these times $`W`$ is feasible and the units cannot contact, so some unit must strictly block.

For $`s=1`$ enumerate the four remaining base-seven digits. Checking all unit numerators modulo 49 leaves respectively $`0,0,12`$ choices. In the last case repeat at each time plus a half, preserving $`W`$ and shifting only the outsiders by a half. The same permutation and signs are valid since half shifts ignore signs. No choice survives (mod49). Indeed the outsiders after shifting have odd numerators over 98, so cannot contact at sevenths.

For $`s\ge2`$ take numerators $`L+b7^s`$ for $`1\le L\le11`$ prime to seven and $`0\le b<7`$. A unit representative $`v`$ of class $`e`$ blocks precisely when

```math
\lfloor L X\rfloor+eb\equiv 0,-1\pmod 7,\qquad X=v/7^s.
```

Indeed $`LX`$ is nonintegral. For the first unit the floor is zero. Relax the four remaining $`X`$ independently to $`[0,7)`$. At each $`L`$ subdivide every surviving box by the four floors and retain only boxes covering all seven shifts. The box enumeration obtains zero boxes by $`L=11,6,10`$ respectively. This contradiction proves simplicity at some peak.

## WINDOW · A finite alternative with an explicit bound

Let $`k\ge2`$. Suppose every positive integer list of at most $`k-1`$ distinct speeds admits clearance $`d+\gamma`$, where $`0<\gamma\le1/2`$. Define

```math
b=\gamma/2,\quad B=\lceil 16k/b^{k+1}\rceil,\quad A=k!B^k,\quad
\epsilon=(100DA^4)^{-1},\quad U=4/(\epsilon b^k).
```

Only primitive distinct positive integer lists of size $`k`$ through height $`A`$ need testing. If any has maximum below $`d`$ then $`S_k=\infty`$. For each with maximum exactly $`d`$ test all strict orders of its coordinates. At each feasible point in $`(0,1)`$ denote by $`R,F`$ the indices with residues $`d,1-d`$. Call an order destructive if at every point some member of $`F`$ is higher than some member of $`R`$. If one exists then $`S_k=\infty`$. Otherwise $`S_k\le U`$. If all tests have maximum strictly above $`d`$ then every tuple attains at least $`d+\min(b,1/(4DA))`$ by $`U`$. Maxima and tests are finite rational computations since for integer speeds a maximum has opposite contacts at time with denominator at most twice the largest speed (at a half-integer cusp use that single speed twice).

For destructiveness, assign distinct integer ranks $`x_i`$ to a tested list $`a`$ and take speeds $`a_i(q+x_i)`$ for large integers $`q`$. In time $`s=qt`$ near each positive lifted peak $`u`$, feasibility requires $`s(1+x_i/q)\ge u`$ for risers and $`s(1+x_j/q)\le u`$ for fallers. A destructive comparison makes this impossible. On each fixed bounded window outside these neighborhoods the original minimum has a uniform deficit by compactness. Thus every fixed lap bound eventually fails. A simple peak (one contact of each slope) rules out destructiveness by reflection.

Conversely normalize the given speeds to a vector $`v`$ of minimum one. Take the real span of integer rows $`m`$ with $`\|m\|_\infty\le B`$ and $`|m\cdot v|<\epsilon`$. Its orthogonal complement $`H`$ contains a point $`w`$ with $`\|w-v\|_\infty\le A\epsilon`$: choose independent rows and correct pivot coordinates by solving their square subsystem. Cofactors are at most $`(k-1)!B^{k-1}`$ and the determinant has absolute value at least one. Thus $`H`$ contains a positive vector.

If $`\dim H\ge2`$ choose a rational plane inside it on which every coordinate form is nonzero (take a rational positive vector and an independent rational vector). On this plane some rational vector has all coordinates nonzero with two equal in absolute value. Indeed two forms identical up to sign already suffice. Otherwise take two adjacent distinct form directions in the projective line, choosing signs so their sum lies strictly in the empty intervening sector. Its kernel gives the vector, since no coordinate form is parallel to that sum. The directions span the dual plane. Clearing denominators, ignoring signs and removing repetitions gives a point $`x\in H`$ of clearance at least $`d+\gamma`$ by the hypothesis, after rescaling time.

Use the periodic tent $`f(y)=(1-\|y\|/b)_+`$. By convolution of two centered interval indicators divided by $`b`$ its coefficients are $`b\,\mathrm{sinc}^2(bn)`$ with $`\mathrm{sinc}(z)=\sin(\pi z)/(\pi z)`$ extended by one. They sum to one by absolute convergence. Average $`\prod_i f(v_i t-x_i)`$ on $`[-U,U]`$ against $`(1-|t|/U)/U`$. Each product coefficient acquires the factor

```math
e^{-2\pi i m\cdot x}\,\mathrm{sinc}^2(U m\cdot v).
```

The zero term is $`b^k`$. Outside the box the total absolute contribution is at most $`2k/(bB)`$ by summing inverse squares. Inside, rows in the span contribute nonnegatively and all remaining terms together cost at most $`(U\epsilon)^{-2}`$. The average is positive, so at some absolute time at most $`U`$ clearance exceeds $`d+b`$.

If $`\dim H=1`$ its primitive positive generator $`a`$ has entries at most $`A`$ by minors. Write $`w=\lambda a`$, so $`\lambda\ge1/(2A)`$. A strict maximum for $`a`$ exceeds $`d`$ by at least $`1/(2DA)`$ by the denominator bound. At the corresponding time divided by $`\lambda`$ the coordinate error is at most $`2A^2\epsilon`$, proving the claimed strict margin. Repeated entries give strictness by hypothesis.

Otherwise take $`x_i=(v_i-w_i)/w_i`$. Break ties arbitrarily and use failure of destructiveness to find a peak $`u`$ with $`\max_F x\le\min_R x`$. At time $`t=u/(\lambda(1+\min_R x))\le4A`$ all contacts move in the allowed direction. Indeed $`|x_i|\le2A\epsilon`$ and each coordinate moves by at most $`8A^2\epsilon<1/(DA)`$ from $`a_i u`$. This preserves noncontacts since $`u`$ has denominator dividing $`Da_j`$ for a contact $`j`$ and both boundaries are multiples of $`1/D`$. This proves the alternative.

## BOUND · Application

Use WINDOW at $`k=5`$ with target $`d=1/7,D=7,\gamma=1/5-1/7`$. FOUR supplies the input by padding shorter lists. The proof works verbatim for any integer $`D\ge3`$ with the indicated margin. All lists are strict at this target by the adjoining argument in SIX. Hence with these constants $`A_5,b_5`$ take $`\gamma_6=\min(b_5,1/(28A_5))`$ and apply WINDOW at $`k=6,D=7`$. INPUT_SIX_SPEEDS excludes deficits and SIX excludes destructive orders, proving $`S_6\le U_6`$. The replay bounds this explicit $`U_6`$ by $`2^{34695}`$. If one uses the five-speed result cited in the pinned Wave 44C LAPS section, the margin $`\gamma_6=1/6-1/7=1/42`$ is available directly, giving $`S_6<2^{1320}`$. The separate five-speed bound $`S_5\le 11/6`$ follows from the two-lap result cited in Wave 44C and the slowest coordinate.

## DECIDE · Unconditional fixed-size decision and growth alternative

For each $`k\ge2`$ keep $`D=k+1`$ fixed throughout. Initialize $`\gamma_2=1/2-1/D`$. At stage $`j=2,\ldots,k`$ compute $`b_j,B_j,A_j,\epsilon_j,U_j`$ by WINDOW with dimension $`j`$ and input $`\gamma_j`$. For $`j<k`$ test only whether all primitive distinct lists through height $`A_j`$ have maximum strictly greater than $`d`$. If any fails, a deficit survives padding to size $`k`$, and in the equality case one can first destroy every feasible time by adjoining a new common multiple of the contact denominators as in SIX. Either way $`S_k=\infty`$.

If all pass, set $`\gamma_{j+1}=\min(b_j,1/(4DA_j))`$. WINDOW supplies this margin for all $`j`$-lists, hence also shorter lists by padding. Thus the final stage can use the full WINDOW test, including the order test. This decides finiteness using only finite integer and rational operations, regardless of the truth of the lonely runner conjecture. Either $`S_k=\infty`$ or $`S_k\le U_k`$, where all constants can be generated without running the tests.

In particular the finite branch has $`S_k\le\exp(\exp(O(k\log k)))`$. Indeed for $`L_j=\log(2D/\gamma_j)`$ the ceiling gives $`\log B_j\le\log(32j)+(j+1)\log(2/\gamma_j)`$, hence $`\log A_j=O(j^2 L_j)`$. Both $`L_{j+1}`$ and $`\log U_j`$ are $`O(j^2 L_j)`$ with absolute constants. Iterating from $`L_2=O(\log D)`$ proves the bound. If the ordinary conjecture holds for $`k-1`$ speeds, use $`\gamma=1/(k(k+1))`$ directly in WINDOW. Then $`\log B=O(k\log k)`$ and hence on the finite branch $`S_k\le\exp(O(k^2\log k))`$. Neither estimate gives a diverging lower bound.

## GROWTH · Open question

Does $`S_k`$ tend to infinity? The fixed-size decision alone supplies no uniform answer.
