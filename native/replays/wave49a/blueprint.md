# Wave 49A — Independent audit of Wave 48A

Base `f0b26af777c6ecf874c8c5b620e8175220c8ca49`. References to lines below are to the Wave 48A blueprint.
All five target digests, optimized replay, AST check and math lint passed. This replay uses no target code.
In the target `failing_assignment`, the first `new` list is dead code. The live branch fixes one violated literal, removes contradicted terms and strips satisfied literals.
An empty term precludes failure, no remaining terms gives a failing assignment, and every failure must contradict some literal of the chosen term. The unused pass does not affect correctness.
Target endpoint tests suffice for existence because a nonempty proper closed good set has a boundary at a threshold equality. Its sample checks alone cannot certify continuous shifts.
The independent replay instead uses bit tables, full phase intervals and polygons. For exact peak controls, a rising and falling active branch meet at a maximum, allowing a single tent apex.

## Step 1 [uses OBJ_W39B_COLLISION_COUNT] — domain and gauge

Use distinct positive integer speeds, $`q=k+1`$, $`d=1/q`$, $`L=\max_t\min_v\|vt+\alpha_v\|`$. Good includes equality.
For any real phases let $`c=\max_s\#\{v:vs+\alpha_v=0\bmod 1\}`$. The maximum exists since counts take finitely many values.
At a maximizer $`s`$, put $`\beta_v=\alpha_v+vs`$. Then $`vt+\alpha_v=v(t-s)+\beta_v`$ and the least orbit support is exactly $`k-c`$.
A witness $`t'`$ in that gauge gives original time $`s+t'`$. Pad support below two with zero shifts. Grid claims concern the specified gauge only.
Replacing the plus convention by minus negates all phases, equivalently reversing time. No rationality or common gcd assumption enters.
For $`[k]`$ the zero start has value exactly $`d`$ by the shortest cyclic gap among $`0,t,\ldots,kt`$ (including multiplicities), with equality at $`1/q`$.

## Step 2 — THM_W48A_HALF_CONSECUTIVE — AUDITED

Write $`\beta_v=e_v/2`$. The list covers all assignments existentially. For example $`q=8,e_4=1`$ defeats $`1/8`$.
For $`q=2,3,4,5`$ respectively use $`\{0\},\{0,1/6\},\{1/12,1/4\},\{1/15,7/10\}`$ and their half translates. Direct substitution exhausts the bits.
For $`q\ge6`$ only $`\|vt\|<d`$ forces 1 and only $`\|vt-1/2\|<d`$ forces 0. Half translation toggles exactly the odd forced bits.
Assume all listed times fail. For even $`q`$, $`1/q`$ forces only $`e_{q/2}=0`$, hence this bit is 1. If $`q\equiv2\bmod4`$ translation already succeeds.
For odd $`1\le x\le q/6`$ use $`1/x+1/(3xq)`$. Off multiples the two centres are initially at least $`1/(2x)`$ away, losing less than $`1/(3x)`$.
At $`ax<q`$ the offset $`a/(3q)<1/3\le1/2-d`$ forces 1 just for $`a=1,2`$. Considering both translates gives $`e_{2x}=0`$.
For $`2\le y\le q/6`$ use $`1/(2y)+1/(3yq)`$. The same separation holds off multiples of $`y`$. At $`ay`$ the centre is $`a/2`$ and offset below $`1/6`$.
Only $`y,2y`$ are forced, respectively 0 and 1. Failure propagates $`e_y=0\Rightarrow e_{2y}=0`$. In both tests $`a=3`$ is free.
For odd $`q`$, $`\gcd(q-2,2q)=1`$ since the gcd divides 4. At $`r/(2q)`$, $`r=(q-2)^{-1}\bmod 2q`$, multiply $`0,\pm1,q,q\pm1`$ by $`q-2`$.
Only $`q-2`$ (forced 1) and 2 (forced 0) land in $`[q-1]`$. The latter bit is 0 by $`x=1`$, and the former toggles.
For $`q=4x\equiv4\bmod8`$, $`x\ge3`$, $`y=2x-1`$ is odd. At $`1/y`$ only $`y,2y`$ force 1 by $`3y\ge q`$ and $`1/(2y)>d`$. Hence $`e_{q-2}=0`$.
Take $`4r\equiv1\bmod x`$ and add $`4/(3q^2)`$ to $`r/x`$. Multiples $`x,2x,3x`$ have offsets $`d/3,2d/3,d`$.
Other points are initially at least $`4d`$ from integers. Only the point $`1/2-2d`$ can approach a half within $`d`$, since motion is positive below $`4d/3`$ and the next lower distance is $`6d`$.
This requires $`v\equiv4(x-1)/2\equiv-2\bmod x`$ and $`v>3x`$, hence exactly $`q-2`$. Its bit and that of $`2x`$ match. Toggle $`x`$.
For $`q=2^ax`$, $`a\ge3`$, $`x`$ odd, start at $`2x`$ with bit 0 and double through $`q/4`$ using $`y\le q/8`$. There are $`a-3`$ steps, none at 8.
At $`2/q+4/(3q^2)`$ the three quarter multiples have centres $`1/2,0,1/2`$ and offsets $`d/3,2d/3,d`$, so the first two bits match.
Every other point starts on the $`2d`$ lattice. A tie requires being one step below a centre and $`v>3q/4`$, hence $`v\equiv-1\bmod(q/4)`$, giving only $`q-1`$.
This also works when the two nearest centres are equidistant at $`q=8`$. Toggle that odd bit. This gives at most $`2a`$ times in this branch, at most six elsewhere.
The replay forms independent bit truth tables on all coordinates through $`k=20`$ and all constrained bits on larger tested moduli, including powers through $`2^{16}`$ and mixed multiples of 12, 24 and 48.

## Step 3 [uses Step 2, THM_W39B_ONE_DEFECT_FOLD] — THM_W48A_HALF_PLUS_ONE — AUDITED

Choose the nearer half point for coordinate $`j`$, leaving residual error $`a\in[-1/4,1/4]`$. Use Step 2 there and reflect time if needed.
Both times keep the remaining half phases good since negation fixes half starts modulo one. The signed displacement can increase the absolute representative from $`x\in[d,1/2]`$ to $`x+|a|\le3/4`$.
Thus the new distance is at least $`d`$, also for $`k=3`$. This is precisely the fold with both half corners and cap $`1/4`$. Apply Step 1 in every gauge.
For $`3\le k\le11`$ the replay also bounds the largest gap of the free coordinate's witness images by $`1-2d`$, so no open bad arc can swallow them.

## Step 4 — THM_W48A_EVEN_RESIDUE_TWO — AUDITED-WITH-REPAIR

Use a complete nonzero residue system, two designated residues, all other starts zero. The following also proves the object invariant at $`q=4`$.
For even $`q\ge4`$ a displaced residue of order $`m`$ visits primitive fractions of denominator $`m`$ uniformly on units by prime-power lifting and CRT.
Their spacing is at least $`2d`$ for proper divisors and also for $`m=q`$ by odd numerators. Open arcs of length $`2d`$ capture at most one.
By the prime-power formula $`\varphi(m)=1`$ only at 2 and $`\varphi(m)=2`$ only at 3, 4, 6 for $`m>1`$. Otherwise $`\varphi(m)\ge4`$ by pairing units with their negatives, giving cost at most a quarter.
If order 2 blocks, its shift is within $`d`$ of a half. Twice units modulo $`q/2`$ leave only that residue at unshifted zero, now safe since $`1/2-d\ge d`$.
The other residue is nonzero modulo $`q/2`$. Blocking all these times forces order 2 there by spacing, giving $`w=\pm q/4`$ with shift near a half, exactly E1.
Otherwise both must block complementary halves. Orders 4 and 3 or 4 and 6 allow simultaneous avoidance by CRT on 4 and 3, then unit lifting.
Two order-three residues are rescued by $`r=3`$, since both shifts have distance above $`1/3-d\ge d`$ and no other residue vanishes.
For opposite residues of order $`m=4,6`$, complementary forbidden signs require the same shift centre $`\sigma/m`$, giving E2 and E3.
For $`u=\eta q/3,w=\eta' q/6`$, E4 has centres $`\rho\eta/3,-\rho\eta'/6`$. They block $`r=-\rho,\rho`$ respectively modulo 6 on units. Reversing just one centre misses a unit.
Conversely E1 kills odd $`r`$ at $`u`$, twice odd at $`w`$, multiples of four at stationary $`-w`$. In E2–E4 even $`r`$ hits stationary $`q/2`$.
Repair line 86 by restricting its final sentence to E3 and E4. There $`r\equiv3\bmod6`$ hits at least one stationary third. In E2 all odds are already units modulo 4, even when no third exists.
Thus no fifth family occurs. For even $`q`$ the list is empty exactly at $`q\equiv2,10\bmod12`$ (also vacuous at 2), proving the stated classes by Step 1.
The replay compares the full failure set to the four families. Every grid predicate is constant at each $`j/q`$ singleton and on each open intervening interval, so these cells exhaust real phases.

## Step 5 [uses Step 4] — BARRIER_W48A_GRID_TIMES — AUDITED-WITH-REPAIR

The converse includes $`q=4`$ although the original Theorem 3 starts at 6. Grid values are unchanged by lifts. On $`[7]`$ E1 with shifts $`1/2`$ at 4 and 2 hits zero for every grid time, while $`25/48`$ gives minimum $`1/8`$.
The lifted witness family is infinite, so its object kind is `family`. Restrict the obstruction to grid witnesses. The stronger reading of line 130 that every off-grid rescue must depend on lifts is false.
For $`q=6`$, E3 with $`a=b=1/4`$ at 1 and 5, $`t=1/12`$ gives phases $`(4,2,3,4,8)/12`$. Each lift adds multiples of a half, still leaving distance at least $`1/6`$.
This includes $`V=\{7,8,9,10,11\}`$, outside both consecutive and bounded-spread theorems. Thus even a single off-grid time can serve all lifts for fixed exceptional data. The grid obstruction alone makes no claim about other residue-based proofs.

## Step 6 [uses Steps 1, 4, THM_W44D_BOX, THM_W44D_RESIDUE] — THM_W48A_CONSECUTIVE_TWO — AUDITED-WITH-REPAIR

The box covers all real pairs on $`[5]`$ since $`5\le16`$. Even $`k\ge6`$ gives odd $`q`$ and complete nonzero residues, exactly the two-shift residue theorem. Step 1 gives sharpness.
For even $`q\ge8`$ only the four exceptions remain. Repair line 95 to bound **unshifted** $`\|vr/s\|`$ for $`v\ne s`$ since $`2s\ge q`$ and $`\gcd(r,s)=1`$ exclude divisibility.
The shifted reading fails at $`q=8,u=4,w=s=6,a=2/5,b=1/2,r=1`$, giving $`1/15`$. Check both movers separately as follows.
E1 with $`w=3q/4`$ uses $`r/w`$, $`r=\pm1`$ chosen so $`r(a-1/2)\ge0`$. The distances are $`1/6+|a-1/2|`$ and $`\|b\|`$.
E1 with $`w=q/4`$ uses $`4d+4d^2/3`$. The third quarter reaches $`d`$, both movers exceed $`1/2-5d/3`$ and the rest exceed $`4d-4d/3`$.
E2 and E3 use $`\sigma/w`$, leaving $`b`$ and centres $`7\sigma/12,11\sigma/30`$ respectively for $`u`$. Subtracting $`d`$ is safe since $`q\ge8,12`$ respectively.
E4 has $`q\ge12`$. For $`w=5q/6`$ use $`\rho/w`$, leaving $`b`$ and centre $`11\rho/15`$ or $`7\rho/15`$ for $`u`$. For $`w=q/6,u=2q/3`$ use $`-\rho/u`$, leaving $`a`$ and centre $`-5\rho/12`$ for $`w`$.
For $`w=q/6,u=q/3`$ use $`6d-2\rho d^2`$. Stationary sixth multiples move by $`d,4d/3,5d/3`$, others retain above $`4d`$.
The movers exceed $`1/6-2d/3,1/3-5d/3`$ respectively. All these estimates allow equality at the good threshold. The replay checks entire closed rectangles, split at the E1 sign change. Each shifted phase interval must stay inside one translate of $`[d,1-d]`$.

## Step 7 [uses Steps 1, 4] — THM_W48A_SPREAD_TWO — AUDITED

For odd $`k\ge13`$ require $`\max V\le3v`$ only for speeds whose additive order divides 4 or 6. In E1–E2 take $`n=4,q\ge16`$, in E3–E4 take $`n=6,q\ge18`$.
Of the $`n-1`$ nonzero residues killed by $`n`$, exactly two have displaced starts. The least remaining actual speed there is $`z`$, so $`\max V\le3z`$.
At $`n/q+\tau/(qz)`$ stationary zeros gain between $`d`$ and $`3d`$, others retain at least $`(n-3)d`$. Equality at spread three is harmless.
Either sign works for E1 by $`1/2-4d\ge d`$. For E2–E3 sign $`\sigma`$ puts both signed phases in $`[1/6-d,1/4+4d]\subset[d,1-d]`$.
E4 takes the sign of the sixth centre, leaving the third at least $`1/3-4d\ge d`$ away. The sign is existential.
For example at $`q=18`$ replace 21 and 24 in $`\{19,\ldots,35\}`$ by 57 and 42. In E3 with both starts $`1/6`$, $`z=27`$ and the minus sign leaves 57 at distance $`4/81<1/18`$.

## Step 8 [uses THM_W31A_FOURIER_ISOLATION] — THM_W48A_HALF_CLASSES — AUDITED

(a) For $`q\equiv2\bmod4`$, all nonzero residues except the half clear both starts at $`1/q,1/q+1/2`$. The unique possible half residue is odd and toggles, including $`q=2`$.
(b) At $`1/3,5/6`$, nonmultiples of 3 give distances $`1/6`$ or $`1/3`$. The possible lone multiple is odd so one time gives $`1/2`$.
(c) The distinct triple divisible by $`p`$ clears $`1/6`$ strictly by Fourier isolation at three speeds. Adding $`j/p`$ keeps the triple fixed.
Each other speed individually permutes a translated regular $`p`$-gon, even for equal outside residues and irrational starts. An open third contains at most $`\lceil p/3\rceil`$ points by spacing.
Two costs total at most 2 at 3, 4 at 5 and $`2(p+2)/3<p`$ thereafter. Closing the arc at 3 would be unjustified. No independence assumption enters.
Prior art covers (c). Divide out the overall gcd, coprime to $`p`$, preserving the odd factor of the triple and the time image.
Apply [Malikiosis, Santos and Schymura, Theorem F and Corollary 6.6](https://arxiv.org/pdf/2411.06903v2#page=28) with [Alcántara, Criado and Santos, Corollary 1.4](https://arxiv.org/pdf/2506.13379#page=2) at four moving speeds.
`THM_W31A_HALF_SURVIVAL` already covers consecutive $`k\equiv1\bmod4`$ and finite tests, the fold supplies Step 3, and Wave 44D covers the Step 6 subcases above. No priority claim for other extensions.

## Step 9 [uses Steps 4–7] — OPEN_W48A_EXCEPTIONAL_LIFTS — OPEN

The floating search is not a proof. Independently certify every exceptional rectangle for complete lifts at $`(q,\max V\text{ cap})=(6,53),(8,31)`$.
Reflect both shifts together to keep the first centre positive. There are $`5\cdot9^5=295245`$ and $`3\cdot4^7=49152`$ rectangles respectively.
Subdivide each closed side into $`h=1,2,4,8`$ equal parts as needed. For each product cell intersect witness masks at times $`i/(120q)`$.
Require the full phase interval for each runner to fit in one translate of $`[d,1-d]`$. Every cell has a common time except three original rectangles treated separately.
Their speed sets are $`m[5]`$ for $`m=1,5,7`$ with displaced pair $`m,5m`$. They reduce by dilation and exchange to E3 on $`[5]`$ with $`0\le a,b\le1/3`$ on 1 and 5. If $`a\ge1/12`$ take $`1/12`$. If $`b\ge1/12`$ take $`5/12`$.
In the remaining square take $`1/6-a`$ for $`b\le5a`$ and $`-1/6-a`$ for $`b\ge5a`$. Every phase is affine on each polygon, so the vertex extrema certify the entire polygon in `adaptive_five`.
These finite results do not settle unbounded lifts. The exact $`15/94`$ control at $`(0,46,38,47,72)/94`$ on $`[5]`$ agrees with the earlier failure and lies outside defect two.
