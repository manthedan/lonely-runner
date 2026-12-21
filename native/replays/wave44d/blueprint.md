# Wave 44D — Two moving starts and signed short relations

Base `5a10dce83fff97820237d5167186a5e2fdaee17f`. All new proofs await audit.
Write $`q=k+1`$, $`L=\max_t\min_i\|v_it+\alpha_i\|`$ for distinct positive integer speeds on the unit circle, with distance to the nearest integer.
Time translation preserves the objective. Defect is the smallest support of the start vector in that orbit.

## 1. Sharp infinite classes

For $`k\ge5`$, suppose the speeds reduce to a permutation of $`1,\ldots,q-1`$ modulo $`q`$.
One arbitrary displacement always keeps $`L\ge1/q`$. For even $`k`$, **two arbitrary displacements** do too.
For the consecutive speeds these floors are exact over starts of support at most one and at most two respectively.
Indeed the zero start has $`L\le1/q`$ by taking a shortest circular gap among $`0,t,\ldots,kt`$.
Common speed dilation is harmless by surjectivity.

At times $`r/q`$ for units $`r`$, every stationary start clears the floor.
A displaced speed $`u`$ of additive order $`m=q/\gcd(u,q)`$ visits the primitive fractions of denominator $`m`$ uniformly.
Reduction of units is onto by lifting prime powers and using CRT, with equal fibers by the group law.
An open bad arc of length $`2/q`$ catches at most two grid residues, at most one if $`m<q`$.
For odd $`q\ge7`$, each cost is at most one third except order three, which costs at most half.
Indeed $`\varphi(q)\ge6`$ and odd proper orders above three have totient at least four by the prime power formula.
Two costs sum to less than one unless both orders are three.
Then the displaced residues are $`q/3,2q/3`$. If all units fail, each shift kills one of the two primitive thirds.
Neither can kill zero as $`2/q<1/3`$. Use $`r=3`$, which sends just these two speeds to zero.
For even $`q`$ and a single displacement use $`r=\pm1`$. Distinct opposite residues are at least two grid steps apart.
For the self-opposite residue $`q/2`$, use $`r=1,2`$ instead. All other speeds remain nonzero and the two positions are antipodal.
The replay checks the odd two-strip test and even distinct-position condition through $`q=100`$.

More generally the same unit count works whenever no stationary residue vanishes and the total cost is below one.
For half starts, time $`1/(2g)`$ toggles exactly the odd entries of $`V/g`$, where $`g=\gcd(V)`$.
These and the identity exhaust half-to-half gauges since $`2gt\in\mathbb Z`$ by Bézout.
Thus a singleton can be removed precisely at a unique minimum 2-adic valuation. Toggling odd speeds sends a shift on all evens to **all** speeds.

## 2. Exact threshold decision for two moving starts

Let $`A`$ be the stationary speeds and $`u,v`$ the moving speeds.
At stationary-good times $`T`$, failure means covering $`(ut,vt)\bmod1`$ by one vertical and one horizontal open strip of width $`2/q`$.
For finite samples, slide the first arc to start at its first captured point, including that point and excluding the far endpoint.
This preserves every capture and can be perturbed back since the sample is finite.
The remainder fits the second iff empty or its circular maximum gap exceeds $`1-2/q`$.
Three points pairwise separated by at least the width in both coordinates already suffice to rule out a cover.
The replay tries subsets of times $`i/(qn)`$ for $`n\le N`$ before invoking the following complete fallback.

Put $`R=\operatorname{lcm}(V), M=16R^2, d=(1-1/M)/q`$.
Failure iff closed bad combs of radius $`d`$ cover for some two shifts.
Sufficiency is immediate. For necessity compactness gives closed covers at radii $`z<1/q`$ arbitrarily close to the threshold.
Translate both moving combs together until a moving left endpoint contacts a stationary right endpoint.
Indeed each open component outside the stationary union lies inside a closed component of the moving union.
Slide right until the first left slack vanishes. The moving union has measure at most $`4z<1`$.
If the stationary union already covers, any contact works.
After swapping names, a center of the first moving comb is now $`s=i/a+z/a+z/u`$ for $`a\in A,0\le i<a`$.

Sort stationary and first moving closed intervals, keeping their uncovered gaps in one period.
Without wrapping the center, use all integer translates. All endpoints have intercept in $`R^{-1}\mathbb Z`$ and slope of absolute value at most three.
The gaps can be closed up because the last comb is closed. Their images under multiplication by $`v`$ fit one closed arc of length $`2z`$ iff for some image left endpoint $`b`$ every lifted image interval $`[l,r]`$ satisfies
$`((l-b)\bmod1)+r-l\le2z`$ (empty list succeeds).
Indeed a containing arc may start at its first covered point. This test includes intervals crossing the seam.
Endpoint ordering, floors and final tests compare affine differences with intercept in $`R^{-1}\mathbb Z`$ and slope bounded by $`6v+2`$.
At $`1/q`$ any nonzero difference has magnitude at least $`1/(qR)`$, exceeding $`(6v+2)/(qM)`$.
Thus all signs are constant on $`[d,1/q)`$, including one-sided ties. This proves necessity.
At $`d`$ the code scales by $`RqM`$, reduces the first center modulo its period and includes one neighboring arc on either side.
No unresolved grid cases are counted as successes.

## 3. Exact replay results

For every $`k=5,\ldots,10`$ and every subset of $`[1,N]`$, all choices of two starts survive **all real shifts**.
Here $`N=16`$ through eight runners and $`N=14`$ thereafter. Pair counts in order are
$`43680,120120,240240,360360,72072,45045`$. Each box minimum is exactly $`1/q`$ by Section 1.
The same test passes 3900 indexed pairs on a prefix of length $`1\le i\le k-2`$ followed by the next $`k-i`$ multiples of $`2,3,4,6`$ respectively (sample denominator $`60q`$).
For one or two half starts the full boxes extend to $`N=20`$. Bit intersections use all possible right bad endpoints $`(qi+2)/(2qv)`$.
A surviving time exists iff such an endpoint survives, by taking a boundary of the open bad union.

This also covers one half and one arbitrary start in those larger boxes.
For fixed half starts elsewhere, both signs of a witness time clear the other coordinates.
Write $`x=\|v_jt\|,a=\|\alpha_j\|`$. If $`a\le1/4`$, use the zero-start witness with $`x\ge1/q`$ and choose the sign giving $`x+a\in[1/q,3/4]`$.
Otherwise subtract a half from the shift and apply the same argument around the half-start witness.

For the explicit Wave 31A failures, the replay checks maxima at $`(u+v)t+\alpha_u+\alpha_v\in\mathbb Z`$ including equal indices.
At a positive maximum rising and falling active slopes meet, or a single tent peaks.
Enumerating all individual zeros and counting simultaneous zeros gives the maximum collision count $`c`$.
In order of the two starts per set in `ledger`, the pairs $`(L,c)`$ are

- First five consecutive speeds, $`(15/94,1),(11/68,1)`$.
- First six consecutive speeds, $`(9/67,1),(23/165,1)`$.
- $`\{2,3,4,5,6,8\}`$, $`(2/15,2),(26/187,1)`$.
- Five half witnesses in Wave 31A phase-two table order, all $`3/22`$, with counts $`2,3,2,2,3`$.

No explicit seven-speed failure was listed there. No claim of exhaustive classification outside these boxes is intended.

## 4. A phase-sensitive necessary condition

Inspired by [Yi, Gill, Kim and Bu](https://arxiv.org/abs/2610.40694v3), here is a direct shifted calculation.
For ternary vectors $`e\cdot V=0`$ of support size $`s`$, sum $`(-1)^s\cos(2\pi e\cdot\alpha)`$ to obtain $`H_s`$, counting both orientations.
Write $`P=\sum_s H_s2^{-s}, J=\sum_s sH_s2^{-s}`$.
With $`x_i=v_it+\alpha_i`$, expand $`W=\prod_i(1-\cos(2\pi x_i))`$.
Integration over one period retains precisely the zero frequencies, giving $`\int W=P>0`$.
Summing integrals with one factor omitted counts each term $`k-s`$ times.
Since $`\cot^2(\pi x)=2/(1-\cos(2\pi x))-1`$, the weighted mean of the sum of squared cotangents is $`k-2J/P`$.
Products at poles extend continuously. Hence $`L\le1/q`$ forces

$`-2J\ge(\cot^2(\pi/q)-k)P.`$

For $`k\ge9`$ the right side is positive. Indeed $`\sqrt{q-1}\tan(\pi/q)\le\sqrt{q-1}(22/(7q))/(1-(22/(7q))^2/2)<1`$ by monotonic decrease from ten.
Thus some nonzero relation has negative signed weight. For a half support $`B`$ this means **odd support outside** $`B`$.
For a singleton it is an odd relation avoiding that index or an even one through it. At zero only odd relations qualify.
The weighted inequality is stronger than existence and respects time gauge.

On $`(1,2,3,4,6,9)`$, the only nonconstant bins are at sizes three through five.
At zero these are $`(-8,12,-6)`$, at the failing half support $`\{2,3,4,6\}`$ they are $`(-4,-4,-2)`$.
For example $`1+6=3+4`$ flips from positive to negative. The corrected means are $`28/3`$ and $`36`$ respectively.
The six singleton triples in speed order are $`(0,-8,2),(0,-4,6),(4,-4,2),(0,-4,6),(0,-4,6),(-4,0,2)`$.
This separates phases but does not force failure. The positivity argument starts at nine, so the six-speed failure does not refute it.

**Open.** Neither universal single-half survival nor universal two-displacement survival is settled. In particular the five-speed boxes do not prove a global five-speed theorem.
