# Wave 52A — First deviation from a modular direction

Base `64ce7340b39e733541ac392256f9ee201a2206c7`. All new results await independent audit. Exact checks refer to `verify.py`.

Step 1 [definitions]. Let $`V`$ consist of $`k\ge5`$ distinct positive integers. Set $`q=k+1,\ d=1/q,\ L=\max_t\min_i\|V_i t+\alpha_i\|`$ on the unit circle.
A stationary runner has zero start. Good means distance at least $`d`$. Defect at most two allows a time translation leaving at most two nonzero starts, padded with zeros.
Permuting coordinates, negating a speed together with its phase, reversing all phases by time reversal, or scaling all speeds by the same nonzero rational preserving integrality preserves $`L`$ by substitution.
On the denominator-$`D`$ grid, multiplying all speeds by a unit modulo $`D`$ permutes times. This last operation concerns only that grid.

## Unbounded exceptional lifts

Step 2 [uses Step 1]. A state consists of a speed tuple modulo $`D`$ and closed phase cells $`[x,x+s]/D`$ per runner, with integer $`x`$ and $`s=0,1`$.
At time $`i/D`$, `phase_mask` accepts the entire cell iff $`B\le(iv+x)\bmod D\le D-B-s`$, $`B=\lceil D/q\rceil`$. Intersect masks and discard the state if any bit survives.
To pass from $`D`$ to $`pD`$ enumerate all $`v+jD`$, $`0\le j<p`$, independently. Split each nontrivial scaled cell into $`p`$ unit cells, and multiply point labels by $`p`$.
Hold one unit speed fixed at 1 by multiplying by its inverse at every level. Here all primes of the final modulus divide the first, so inversion works compatibly.
Thus every possible failure has a surviving descendant at each stage. Closed cells include equality even when two cells share an edge.

Step 3 [uses Steps 1–2, `OBJ_W52A_DIRECTION`]. At a terminal state take $`h=D`$ or $`D/2`$ (even, same prime support), multiply by a unit modulo $`h`$ and center residues to a small integer tuple $`C`$.
Allow stationary sign changes and permutations. For half phases also allow a sign change on that speed. Call the corresponding actual signed speeds $`W`$.
Pick an anchor $`a`$ with $`\gcd(C_a,h)=1`$. Then $`W_a`$ is a unit modulo every $`2^j h`$. Normalize at each such modulus to $`U=C_a W/W_a`$ by modular inversion. Thus $`U=C\bmod h`$.
Either $`C_aW_i=C_iW_a`$ as integers for every $`i`$, or there is a largest $`H=2^j h`$ with $`U=C\bmod H`$ since a fixed nonzero cross product cannot be divisible forever.
In the latter case modulo $`4H`$ write $`U=C+He`$, $`e\in\{0,1,2,3\}^k`$, $`e_a=0`$, at least one entry odd.

Step 4 [uses Step 3]. For each such $`e`$ and each surviving phase box, seek $`l\in\{1,2,3\}`$ and $`t=i/M`$, $`M=4D`$, satisfying throughout the box
$`\|C_jt+\alpha_j+l e_j/4\|\ge d+|C_j|/(2h)`$ for every $`j`$.
Choose the nearest $`r/(4H)`$ with $`r\equiv l\bmod4`$. The error is at most $`1/(2H)`$, and $`He_j r/(4H)\equiv le_j/4`$. Thus $`U`$ succeeds there, hence $`W`$ succeeds by the unit permutation.
`binary_tails` tests $`l=2`$ first on every nonzero parity vector off the anchor, then both odd classes for every second digit on boxes left over.
It applies Step 2 with labels $`4x+Mle_j/4`$, widths $`4s`$ and bounds $`\lceil M(d+|C_j|/(2h))\rceil`$. This finite test works uniformly for arbitrarily late deviations.

Step 5 [uses Step 1, `THM_W44D_CONTACT`]. For distinct positive absolute speeds in an exact direction, test the two movers with unrestricted phases by the audited contact test.
For stationary set $`A`$, movers $`u,v`$, $`R=\operatorname{lcm}(A,u,v)`$, use closed radius $`z=(1-1/(16R^2))/q`$. At each $`i/a+z/a+z/u`$ modulo $`1/u`$ for $`a\in A,0\le i<a`$, center the first moving comb.
Sort closed arcs over a period including adjacent translates. Map gap closures by $`v`$ without reducing endpoints. Empty gaps give a cover.
Otherwise a cover requires some image left endpoint $`b`$ with $`((l-b)\bmod1)+r-l\le2z`$ on all images $`[l,r]`$. Check both orders. No cover in either excludes strict failure.
The replay scales by $`16qR^3`$ and checks order sensitivity at radius $`1/6`$ on $`A=(2,3,4)`$, movers 1 and 5, separately from the subthreshold test.

Step 6 [uses Steps 1–5, `THM_W48A_EVEN_RESIDUE_TWO`]. Suppose speeds represent all nonzero residues once modulo $`q=6,8`$. Only E1–E4 of `OBJ_W48A_EXCEPTIONAL_PAIRS` need testing.
This grid reduction also works if signs are needed to obtain those residues, by using positive representatives for the grid alone.
In E1 negate the quarter mover and its opposite stationary runner if needed to make the mover 6 modulo 8. In E4 multiply the third and sixth by their signs $`\eta,\eta'`$, respectively, and likewise the corresponding opposite stationary speeds.
This makes the two centers $`\rho/3,-\rho/6`$. Reverse all phases to choose positive first center in E2–E4. E1 centers stay at halves.
Below each row gives $`(q,u,w,qa_0,qb_0)`$ with movers last, and both phases within $`d`$ of their centers. Start with four closed cells splitting at the centers.
`exceptional` lifts by factors $`2,3,2,2,2`$ for 6 and six doublings for 8. The following counts include every box left after each lift.

|Family and row|Survivors|Terminal groups|
|---|---|---|
|E3 (6,5,1,1,1)|6,100,64,96,192|2|
|E4 (6,2,1,2,-1)|36,224,376,868,3028|7|
|E1 (8,4,6,4,4)|256,12800,16896,2048,6144,12544|4|
|E2 (8,2,6,2,2)|320,4416,9728,8576,512,640|7|

Step 7 [uses Step 6 and Steps 3–5]. For $`D=288,512`$ respectively `direction` tries $`h=D,D/2`$ in order and units from 1 through 10, 21 respectively until all absolute entries are within the same cap.
Group by $`(C,h)`$ after sorting stationary absolute values. Step 4 passes on every box, including four E4 group/parity cases requiring the second digit.
In Step 3's exact case repeated absolute values are impossible. The only distinct absolute sets are $`[5]`$ in E3 and $`\{1,3,4,5,10\}`$ in E4. Both orders in Step 5 exclude covers for every surviving mover assignment.
Thus `THM_W52A_LIFTS_6_8` holds for arbitrary real starts of defect at most two, with no speed bound. This settles both moduli, leaving larger exceptional moduli open.

## Single half defect

Step 8 [uses Steps 1–4]. Let $`m=6,8`$, $`k=m-1,m`$. No stationary speed is divisible by $`m`$. Give the remaining speed $`j`$ phase $`1/2`$.
Failure at $`1/m`$ forces $`j\equiv m/2`$ as $`d\le1/m`$. Failure at $`2/m`$ forces a stationary half residue. At $`1/(2m)`$ the mover is a quarter away, so failure requires a stationary residue $`\pm1\bmod 2m`$.
Normalize that stationary speed to 1. Start with it, a stationary half residue, any multiset of $`k-3`$ residues from 1 through $`m/2`$, then the mover. Negation preserves each half phase.
`half_grid` doubles six times for 8 and takes factors $`2,3,2,2,2,2`$ for 6. Keep the anchor, center up to sign and sort other stationary entries after every lift, merging identical tuples. These symmetries commute with lifting as sets.

Step 9 [uses Step 8, Steps 3–4]. Counts for $`(m,k)=(6,5),(6,6),(8,7),(8,8)`$ respectively are
`1,3,10,0,0,0` / `5,136,553,17,8,8` / `7,36,36,8,0,0` / `28,450,4657,1798,122,16`.
At $`h=D/2`$ with unit and entry cap 13, the absolute directions with mover last are
$`(1,2,3,4,5,3),(1,3,4,5,9,3),(1,2,3,4,5,6,7,4),(1,2,4,5,6,7,13,4)`$.
All repeat a speed. Step 4 passes on all, with point labels $`0,D/2`$ for the final two coordinates. Hence $`L\ge d`$.

Step 10 [uses Step 9, `THM_W39B_ONE_DEFECT_FOLD`]. If $`m\nmid j`$ too, zero shift succeeds at $`1/m`$. The two half corners and $`1/4\ge d`$ give every real single shift. This proves `THM_W52A_HALF_GRID` without assuming ordinary LRC.

## Stationary sets with two unrestricted additional speeds

Step 11 [uses Step 1]. Given $`A`$ of size $`k-2`$, let $`T`$ be the closed stationary-good times and $`H`$ its longest interval length (zero for empty or finite).
`stationary` complements the open bad combs at scale $`D=q\operatorname{lcm}(A)`$, retaining singleton gaps. Every endpoint lies in $`D^{-1}\mathbb Z`$.
For $`u<v`$ each connected component of the two open moving combs has length at most $`4d/u`$. Indeed a $`v`$-arc has length $`2d/v`$ below the $`u`$-gap $`(1-2d)/u`$, so a component meets at most one $`u`$-arc.
Extension at just one end adds at most $`2d/v`$. Extension at both ends requires two distinct $`v`$-arcs, hence $`(1-2d)/v<2d/u`$ and $`v>2u`$. Then $`2d/u+4d/v<4d/u`$.
This ceiling in units of $`1/u`$ is sharp. For $`v=u+1`$ let two arcs overlap arbitrarily little and take $`u\to\infty`$. Thus $`uH\ge4d`$ always suffices for success, including equality by openness.

Step 12 [uses Steps 5,11]. For fixed $`A`$ it is decidable whether **all** distinct new positive speeds and shifts succeed.
If $`H=0`$, only residues modulo $`D`$ matter on $`T`$. Use distinct representatives above $`\max A`$. Otherwise only $`u<4d/H`$ need checking.
In a failure every component of $`T`$ minus the open $`u`$-comb (that is, of $`T\setminus B_u`$) touches an endpoint of its original interval. An interior component would be a whole $`u`$-gap, too long for a single $`v`$-arc.
Each remaining closed component is covered by one open $`v`$-arc. Replacing $`v`$ by any smaller admissible speed congruent modulo $`D`$ preserves its phase at the touching endpoint and contracts the phase path toward it, preserving coverage.
Hence it suffices to test $`u<v\le\max(u,\max A)+D`$ by Step 5. This reduction needs no strict clearance hypothesis on a smaller system.

Step 13 [uses Step 11]. Faster certificate for a fixed $`u`$ and all $`v'\ge v>u`$. Erode each component of $`T`$ by $`d/v`$ at both ends, discarding negative lengths.
If the image under multiplication by $`u`$ of this nonempty remainder fits in no open arc of width $`2d(1+u/v)`$, every first shift has a center with clearance at least $`d(1+u/v)`$ there.
Its radius-$`d/v`$ interval clears the first mover and cannot fit inside a second open bad arc. The width is below 1.
`window` scales by $`Dv`$. A nonempty union of lifted image intervals fits width $`w`$ iff some left endpoint $`b`$ has $`((l-b)\bmod1)+r-l<w`$ for every interval, by starting at the first captured point and using strict slack.

Step 14 [uses Steps 1,11,13]. Assume all two-speed additions to $`A`$ succeed. To check stationary dilates $`gA`$ it remains to exclude the following fibre obstructions. If both movers are multiples of $`g`$, divide by $`g`$.
If just one is, solve for that one on $`A`$ by padding with an unused speed at zero. Among $`(x+j)/g`$, $`0\le j<g`$, above the resulting good $`x`$, the other cannot spoil all lifts.
Indeed a nonmultiple of order $`m=g/\gcd(g,v)>1`$ visits a regular $`m`$-gon equally often, spoiling at most $`\lceil2dm\rceil/m\le1/2`$. Equality requires order 2 or 4, the latter only for $`q<8`$ (for $`m\ge5`$, $`\lceil m/3\rceil<m/2`$).
With two nonmultiples, failure requires equality and disjoint spoiled halves above **each** $`x\in T`$. Orders 2 and 4 cannot mix since two adjacent vertices of the square hit both parities.
For common order $`s=2,4`$, divide by $`g/s`$ to leave stationary $`sA`$ and odd movers $`u,v`$. Each frequency $`f=u,v`$ must send all $`T`$ into an open arc of width $`4d`$ for 2, or $`8d-1`$ for 4.
Indeed for 2 one vertex must hit the bad arc, and for 4 two adjacent vertices must, leaving width $`2d-1/4`$ for their first vertex. Multiply by $`s`$ to eliminate the vertex index.
For 2, $`f=(v\pm u)/2`$ must also fit width $`4d`$ by adding or subtracting the phases at opposite bad parities, whose half contributions sum or differ to a half modulo one.
Test these necessary conditions by Step 13's containment rule on unshrunk $`T`$. Only $`fH<4d`$ need consideration when $`H>0`$.

Step 15 [uses Steps 5,11,13–14]. `cores` takes every primitive (gcd 1) $`(k-2)`$-subset $`A\subset[1,N]`$. For each allowed $`u`$ test successive $`v>u`$ until Step 13 succeeds, skipping collisions for pair tests. No order-2 or order-4 pair passes Step 14's filters.
`sample` uses endpoints, midpoints and optionally twelfths of stationary intervals. Three points pairwise separated by at least $`2d`$ in both mover images preclude a cover.
Otherwise slide the first arc to start at a captured sample and include that point but exclude the far end. This retains all captures and one may always capture at least one point on nonempty input.
The rest fits the second open arc iff empty or its maximum circular gap exceeds $`1-2d`$. Empty input never certifies success. Unresolved pairs use Step 5, so zero and half shifts are included throughout.
For $`(k,N)=(5,18),(6,14),(7,13),(8,13)`$ counts (cores, tested pairs, pairs with $`v>16`$, maximum tested $`v`$, contact pairs) are
`712,21763,485,30,3` / `965,17043,584,39,1` / `1281,18008,1639,47,0` / `1715,19260,2041,47,0`.
Thus `THM_W52A_STATIONARY` gives all $`gA`$ with two arbitrary extra speeds, including non-complete residue sets. No two-defect counterexample emerged.

## Slow intervals and their limitation

Step 16 [uses Step 1, definitions of `OBJ_W48A_EXCEPTIONAL_PAIRS`]. For complete nonzero residues take $`n=4`$ in E1–E2 and 6 in E3–E4. Let $`z`$ be the least actual stationary speed with $`q\mid nz`$ (there are $`n-3`$ such runners).
Take $`t=n/q+\tau x/(qz)`$, $`1\le x\le3/2`$. Use either sign in E1, common center sign in E2–E3, and $`\tau=-\rho\eta'`$ in E4 (the sixth center).
Choose any outlier subset $`F`$, possibly including movers. Require $`v\le2z`$ off $`F`$. Stationary zeros there move between $`d`$ and $`3d`$ in magnitude, others retain at least $`(n-3)d`$.
For each slow mover let $`c`$ be its center multiplied by $`q\tau`$ modulo $`q`$ in $`[0,q)`$. Require $`c+v/z\ge2`$ and $`c+3v/(2z)\le q-2`$. Indeed signed positions in units of $`d`$ range within $`[c-1+v/z,c+1+3v/(2z)]`$.
Centers are $`q/2,q/4,q/6`$ respectively in E1–E3. In E4 they are $`(-\eta\eta'q/3\bmod q),q/6`$.
Beyond the basic cap the only restrictions are E1 at 8 (cap $`4z/3`$), sixth centers at 6 (floor $`z`$), and E4 thirds at 6 (cap $`4z/3`$ for center 2, necessarily fast for 4) or 12 (cap $`4z/3`$ for 8). E2 at 8 and E3 at 12 need nothing extra.

Step 17 [uses Step 16]. On the resulting interval of length $`h=1/(2qz)`$, the exact maximum fraction bad for a single arbitrary phase of speed $`v`$ is
$`(p\lfloor vh\rfloor+\min(p,\{vh\}))/(vh)`$, $`p=2/q`$, by complete periods and aligning the remainder with a bad arc.
This is at most $`p+p(1-p)/(vh)\le 2/q+4z/v`$. Thus $`2|F|/q+4z\sum_{v\in F}1/v<1`$ suffices by subadditivity, as does sum of exact maxima below 1.
Examples replacing the named residues of $`[q-1]`$ are E3 at 6 with both movers 61,65, E4 at 12 with third 100 and sixth 2, E2 at 8 with stationary 5 replaced by 37. Replaced speeds form $`F`$.
This proves `THM_W52A_WINDOWS`. Increasing those outliers in their residue classes preserves the coarse sufficient bound.

Step 18 [uses Steps 1,16]. `BARRIER_W52A_TWO_WINDOWS`. In E2 at 8 take $`V=(1,2,3,4,13,6,7)`$, shifts $`1/4`$ at 2 and 6. Here $`z=4`$.
At $`1/2\pm x/32`$ the speed 13 stays strictly within $`1/8`$ of 7 or 6 respectively on the entire interval by checking both endpoints. Yet $`1/5`$ succeeds by substitution.
Thus neither sign need rescue an unrestricted lift in these windows. General exceptional lifts for $`q\ge12`$, unrestricted single half and the global minimum failing defect remain open.
