# Wave 58E — Seven speeds with one arbitrary start and exceptional lifts with grouped residues

Step 1 [definitions]. For distinct positive integer speeds V write L(V;α)=max_t min_i ||V_i t+α_i|| with ||·|| distance to the integers.
Good means ≥1/q including equality. Translate time to put all but the designated movers at the origin. Common division by a gcd preserves L.
At starts 0 or 1/2 one can independently sign speeds, permute rows with their starts and reverse time. Call a half-start row a mover.

## Both corners at seven, q=8

Step 2 [uses Step 1]. Induct on the number of rows up to seven, empty case trivial. Remove common powers of two.
With one odd row clear the others by induction and choose between that time and its half translate.
With two or three odd rows and all even speeds divisible by four, do likewise with four quarter translates, each odd spoiling at most one.
Otherwise there are ≥4 odds or ≥2 odds and a speed of 2-adic valuation one. Pad to seven by distinct odd stationary speeds. At least one odd is stationary.

Step 3 [uses Step 2]. First suppose no stationary multiple of 32. Take m=8,16,32 just above the highest stationary 2-part, with minimum m=8.
At m=8 failure at 1/8 forces the mover at residue 4, then failure at 1/4 requires a stationary 4. Thus always reserve a stationary m/2.
Normalize an odd stationary to 1 by multiplying residues by its modular inverse, permuting grid times. Center all residues up to sign.
'initial' takes all remaining stationary multisets in [1,m/2] and, if present, mover 0 through m/2, requiring at least two odds.
'points' intersects good bits for times i/m up to reflection. 'canonical' keeps the least tuple after all stationary odd normalizations and stationary sorting.
To double m, a normalizing unit lifts to a unit, and the new anchor may be reset to 1 by a unit ≡1 mod m.
Thus 'lift' tries w,m−w for each non-anchor independently, the two centered lifts. Counts after each test through extinction are
- m=8 with mover 23,3,8,8,2,0.
- m=16 without mover 14,27,2,0 and with mover 213,133,76,2,0.
- m=32 without mover 223,44,0 and with mover 2687,560,8,1,0.

Step 4 [uses Step 2]. Henceforth some stationary multiple of 32 exists. Heavy means divisible by 16. All other rows are light.
For an odd r sign the light speeds W individually so T=rW mod 16 lies in [1,8]. Sort and minimize lexicographically over r, obtaining T₀=1.
'keys' enumerates exactly these possible slope lists subject to Step 2 by testing r=3,5,7 against the sorted list. The remaining units differ by signs.
Use j=−1 for no light mover, otherwise the first index of its slope by permuting ties before fixing the anchor. Indices start at zero.
For three lights they must be two odds and a valuation-one speed. Clear the four heavies by induction. Each light spoils at most four of the sixteen translates by ir/16.

Step 5 [uses Step 4, OBJ_W58E_REFLECTION]. At base time y put X=W y+α on the light rows. At ny+ir/16 the phases are nX+(1−n)α+iT/16.
In units 1/16 a closed cell [b,b+1] passes throughout for digits i with 2≤(b+iT_k) mod 16<14 on row k. 'cells' records these bits.
'misses' fixes the first cell label 0 and enumerates the other labels mod 16 with no common bit. Index the last pair by 16e+f.
For each passing digit of the prefix remove all label pairs passing it. This leaves exactly the missed boxes.
For X in closed cells [z,z+1]/64, 'power' covers the transformed interval by cells with labels from floor(l/4) to floor((l+n−1)/4),
l=nz+32(1−n)1_{k=j}. 'passes' tests the intersection. At cell boundaries either incident closed cell may be used.

Step 6 [uses Steps 4–5]. Four lights. Put n=3 for T=(1,1,1,3), j=3, otherwise n=2. Choose y clearing all three heavies at y,ny as follows.
Let A be their maximum 2-adic valuation and take uniform odd numerators over 2^(A+3). Each raw phase is uniform on odd numerators over a power D≥8.
D=8 always passes both tests. For n=2 at D=16 the failure fraction is 1/4 for either start. At D≥32 it is ≤3/8 for stationary and ≤1/2 for mover.
Indeed each test loses 1/4 by counting odd points, and stationary losses overlap at ||x||<1/16. At most two rows have D>8 and at most one moves.
For n=3 all heavies are stationary. At D=16 half fail, and above 16 the two quarter-losses overlap at 1/D, giving strictly below half.
If two D=16 occur use denominator 2^(A+2) instead, giving quarters and odd eighths. Thus y exists.
Translate by ir/16 to put X₀ in [0,1/16]. 'four' subdivides every miss into 4⁴ boxes in sixty-fourths. All pass at n.

Step 7 [uses Step 5]. For five or six lights put X₀ in [0,2]/64 as specified below and write a=0 or 1 for its label in sixty-fourths.
'paths' keeps boxes that can miss at n=1,2,4. Drop the anchor from the notation. Write z=4x+2b+c with x in [0,15] and b,c bits per row.
Then x must be in 'misses'. Set H=0 without mover, 8e_j for non-anchor mover, or 8T on the remaining rows for anchor mover.
For n=2 the anchor label in sixteenths is 0 modulo a possible 8 from the mover. Subtracting that label times T simply translates digits.
Thus 2x+b+H mod 16 must be in 'misses'. Likewise at n=4 the anchor label is a modulo the same correction,
so 2(2x+b)+c+H must belong modulo 16 to 'misses' shifted by aT. This also holds for endpoints by the closed-cell convention.

Step 8 [uses Step 7]. For each shift 0,a the table indexes shifted labels by their upper three bits, returning all possible low bits.
Lookup for prefix u=x,2x+b uses (u XOR (H/2)) mod 8 since H has entries 0 or 8 modulo 16. Concatenating each returned bit completes that step.
One byte per coordinate suffices. Masks 7 or 15 repeated per byte remove cross-byte bits after shifts. All additions fit each byte.
Require sorted z (hence sorted x) among tied stationary non-anchor rows. In comparisons 'key' re-sorts reduced labels among these same ties.
For six rows 'bundle' additionally tests n=3,5,6,7,9,…,15 in separate 16-bit blocks, keeping only simultaneous misses.

Step 9 [uses Steps 5–8]. The reflection y'=r/32−y sends X to rW/32−X modulo one since starts double to integers.
It exchanges anchor labels 0 and 1 and sends each z to 2T−1−z mod 32, because actual labels are mod 64 and rW is known mod 16.
Always use the reflected cell, including at endpoints. 'companions' requires a matching reduced label tuple in the opposite layer.
The second reflection r/64−y preserves anchor label 0, sending z to T−1−z mod 16.

Step 10 [uses Step 4]. Two heavies. Seek y good on them at y,2y,4y,Ny and r/32−y, where N=3 with light mover and 5 otherwise.
Divide the pair by its gcd for choosing y and scale time back. Write reduced speeds a,b, mover last if heavy. The reflection adds either zero or half up to sign.
In units 1/960 raw phases in [120,150] stationary or [150,180] moving suffice by substitution (a moving heavy only occurs with N=5),
including either reflection shift. If the larger speed is ≥32 fix its desired phase. The other then ranges over a translated grid of that size by coprimality.
For smaller pairs 'heavy_pairs' checks i/960 with both shift options. For (3,1) only zero shift is needed as equal valuations force both original speeds divisible by 32.
Translate y by ir/16 and reverse if needed to put X₀ in [0,2]/64. All heavy tests persist since the reflection shift is self-negative on heavies.
At the reflected time the doubles and quadruples also pass on heavies. For 53 keys 'companions' finds 1591778 paths across both layers and all assignments.
Every path with a possible reflection passes at N on the original side, checking both choices of original layer.

Step 11 [uses Steps 4–9]. One heavy of valuation A≥5, necessarily stationary. For any odd numerator y over D=2^(A+3),
the heavy clears at all ny with 8∤n. Reflection by either shift in Step 9 preserves this property, as do the digit translations.
First take six lights with no slope 8. There are 11194 paths over both anchor layers of 209 keys. Use layer zero as the original layer.
Of the layer-zero paths 888 admit the first reflection. Only 66 of those have a second reflection in that same surviving set.
Choose y by odd modular inversion so X₀=1/D. Then 3y also has anchor label zero and must be among those 66.
Tripling sends each non-anchor label z to one of 3z,3z+1,3z+2 mod 64. No such pair survives.

Step 12 [uses Steps 4–9,11's denominator choice]. If a light has slope 8 remove one such row, preferentially the mover, and normalize the other five.
The removed row still has slope 8. Choose odd numerator over D making its raw phase 10/64 for A=5, 11/64 for A=6,
or in [23,24]/128 for A≥7. Its phases range over odd numerators over 2^A, which meet those targets.
Translate by ir/16 and reverse as in Step 10. Its phase is now up to sign and half translation in [10,12]/64.
Hence it clears for all digits at n=1,2,4 by substitution. Run five-row paths, append labels 10,11,20,21,42,43,52,53, and test the extra powers of Step 8.
'eighth' takes all 32 lifts of the five reflected non-anchor labels in Step 9 on 3964 misses, testing all powers 1 through 15 except 8. Only 32 pairs remain.

Step 13 [uses Step 12]. For D=256,512 enumerate actual phase numerators U in the closed boxes with U≡sT mod 16 for a common odd s,
since the numerator of y is odd and D/2 divisible by 16. 'finish_eighth' finds a passing multiple n of y with 8∤n in each case.
For A≥7 bisect all six cells, keeping last labels 23,40,87,104 in 128ths by Step 12. The reflected cells take complementary child bits.
Every child passes on one side for some 1≤n≤63 with 8∤n using Step 5 with 64 replaced by 128 and divisor 4 by 8.

Step 14 [uses Steps 2–13, THM_W39B_ONE_DEFECT_FOLD]. This completes both corners without a seven-speed input. The fold cap 1/4 gives L≥1/8 for any single real displacement.
The zero start on 1,…,7 gives equality by a shortest gap among 0,t,…,7t and t=1/8, also checked by oracle.exact_L. This proves THM_W58E_ONE_SEVEN.

## Continuous averaging and linear grid delay

Step 15 [uses Step 1, OBJ_W48A_EXCEPTIONAL_PAIRS]. Take E1–E4 at q=md≥2000, m=4 in E1–E2 and 6 otherwise.
Thus speeds represent each nonzero residue once, movers are multiples of d and centers have distance ≥1/6 from zero.
Let z be the least stationary multiple of d among the speeds. Ignore stationary rows d∤v with 2v≤(m−1)z.
Partition the remaining d∤v rows into groups of common residue mod d and diameter ≤z/8. Charge a group of additive order e modulo d the weight 1/φ(e).
Assume total weight ≤1. In particular for d prime it suffices that each nonzero class has diameter ≤z/8, with no restriction between classes.
There is also no height restriction on either mover or any upper bound on the other stationary multiples of d.

Step 16 [uses Step 15, OBJ_W58E_GROUPS]. Choose r uniform among units mod d and x uniform in [1,2] independently. Test t=r/d+x/(qz).
In units 1/q the initial stationary position is mrv modulo q. For d∤v it has distance ≥m from zero so the ignored rows pass.
In a group with minimum speed Bz a failure requires Bx in a band [mj−5/4,mj+1] for some positive j≡−rv mod d.
Indeed the added displacement is between Bx and Bx+1/4 and j=0 is impossible. The bands are disjoint.
At each x in a band the probability in r is at most 1/φ(e), since reduction of units onto units mod e is onto by prime powers and CRT.

Step 17 [uses Step 16]. In [B,2B] the fraction covered by a single band [l,h] is ≤2(h−l)/h≤9/10.
For B≥h/2 use length h−l, otherwise use max(0,2B−l). For k≥2 bands meeting the interval the covered length is ≤9k/4
and the internal gaps have length ≥7(k−1)/4, giving fraction ≤18/25. Thus the total probability cost of all groups is ≤9/10.

Step 18 [uses Steps 15–17]. For a multiple v of d put C=v/z. A periodic bad arc of length b in units 1/q costs ≤b/q+b/C by complete periods plus the remainder.
For stationary multiples C≥1 so a failure requires C≥(q−1)/2. Use b=2. For movers demand distance ≥2/q at the center,
working simultaneously for the whole exceptional phase box. Failure requires C≥(q/6−2)/2. Use b=4.
Total cost ≤9/10+3(2/q+4/(q−1))+2(4/q+48/(q−12))<1 by monotonicity and 'exceptional' at 2000.
Thus a positive measure of times works for the whole box. This proves the survival part of THM_W58E_GROUPS_DELAY.

Step 19 [uses Step 15 for notation]. For prime p≥5 put d=p, M=lcm(1,…,p−1), R=qM. Use rows (m,u,v,a,b)
(4,2,1,2,2),(4,1,3,1,1),(6,1,5,1,1),(6,2,1,2,−1) respectively, with movers up,vp at centers a/m,b/m.
For i not divisible by p choose the representative in [1,R] equal to i mod p and to j mod mM, 1≤j≤m, j≡i mod m.
In the slot i≡mM mod q use mM instead. Add an arbitrary common nonnegative multiple of R within each nonzero class mod p, keeping class 1 unchanged.
Keep movers at their residues. For stationary multiples of p use residues plus 8R, replacing the residue representative before addition
by 3q/4 in E1, 3q/2 in E2, and both 2q/3 and 5q/2 in E3–E4 in their respective slots. These slots are stationary and distinct.
The lift is primitive since speed 1 remains. Each class diameter is ≤R≤z/8. Step 18 applies whenever q≥2000.

Step 20 [uses Step 19, THM_W48A_EVEN_RESIDUE_TWO]. Every r/q fails by the cited theorem. For times r/(hq) with 2≤h<p reduce until gcd(r,h)=1.
If p divides r the mM slot vanishes. Otherwise put g=gcd(r,m). For g≥h the only (m,g,h) are (4,4,3),(6,3,2),(6,6,5).
The installed special speeds vanish there since h divides M. If g<h then r has order mh/g>m modulo mh.
The m distinct points 0,r,…,(m−1)r have average circular gap h. Equality of all gaps would force h∣r, impossible.
Thus jr≡c mod mh for some 1≤j<m and 0<|c|<h. Choose i≡c/r mod p, i≡j mod m.
Since p∤c the slot is stationary and since j<m it cannot be the mM slot.
The resulting speed times r equals c mod hq by CRT since p∤mh. This is a strict stationary failure.
This finishes THM_W58E_GROUPS_DELAY. The strict gap with just m points permits a prime cofactor and delay ≥q/m.

Step 21 [checks and scope]. 'delay_example' adds (q+(i mod p))R in nonzero classes other than class 1.
For p=5,7,11 it checks all reduced 2≤h<p. For these primes and 601 it certifies the whole box at x=3/2, r=4 for 5 and 1 otherwise.
The doubling and CRT strategies build on the Wave 56D draft. All needed arguments are given here.
Both theorems await independent review. Unrestricted exceptional lifts, two arbitrary starts at six speeds and single arbitrary starts beyond seven remain open here.
