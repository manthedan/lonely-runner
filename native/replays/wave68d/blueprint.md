# Wave 68D · Two half starts at seven

Step 1 [THM_W58E_ONE_SEVEN, THM_W66E_DYADIC_DEFECT]. Let V be seven distinct positive integers. Write L for the maximum over times t modulo one
of the minimum distance of vt+α_v to an integer. Passage means all distances ≥1/8. Call α_v=1/2 moving and α_v=0 stationary.
The first input gives passage with at most one arbitrary start after time translation. We prove passage with two movers. Divide by the common gcd by surjectivity.
By the second input we need only consider a stationary multiple of 64. We treat all heights directly.

Step 2 [1, THM_W62C_TWO_SIX]. Some speed is odd. With one odd, clear the evens by the six-speed theorem and choose between two half translates.
With two or three odds and no twice-odd speed, likewise choose among four quarter translates. Pad smaller sets by fresh stationary speeds to six.
Each odd spoils at most one translate since bad arcs are open of length 1/4. With ≤3 odds including both movers, a half translate leaves ≤1 mover.
Thus ≥4 odds or ≥2 odds and a twice-odd speed remain. If only three speeds are nonzero mod 8, they are two odds and a twice-odd speed.
Clear the others as above and choose among eight translates by i/8, each of the three spoiling at most two.

Step 3 [2]. Heavy speeds are multiples of 16. All other speeds are light. There are four to six lights, at least four nonzero mod 8. Independently sign lights W, preserving distances since starts
are self-negative. Choose an odd r making the sorted residues T=rW mod 16 in [1,8] lexicographically least. The first is 1 by odd inversion.
‘keys’ tests units 3,5,7 besides identity up to sign, with Step 2 filters. ‘movers’ uses one assignment J per multiset of marked slopes,
permuting ties to put movers first. These choices precede selection of a base time. Indices start at zero. Lift r to satisfy rW₀≡1 mod 64. This preserves T.

## Finite box tests

Step 4 [3]. Write X=Wy+α modulo one at a base time y. At ny+ir/16 the phases are nX+(1−n)α+iT/16. Heavy phases ignore digit i.
On a closed cell [u,u+1]/16 a row passes throughout precisely for digits with 2≤(u+iT) mod 16<14. ‘misses’ fixes anchor cell 0
and keeps all other label lists with no common passing bit. For each passing prefix bit it removes every last pair passing that bit.
For closed cells [z,z+1]/64, ‘power’ intersects these masks for all labels from floor(l/4) through floor((l+n−1)/4), l=nz+64(1−n)α.
At boundaries choose either incident cell. A successful test suffices throughout. A global failure must survive every test.

Step 5 [4]. For five or six rows normalize X₀ to [0,2]/64 by translating y by ir/16 and reversing if necessary. Write a=0,1 for its label.
‘paths’ finds possible misses at n=1,2,4. Off the anchor write z=4x+2b+c for bit vectors b,c. Then x is in ‘misses’.
At n=2 the normalized labels are 2x+b+2h mod 16, where h=4(1_J−T·1_{0∈J}) mod 8 off the anchor. Subtracting the anchor label times T
just permutes digits. At n=4 require 2(2x+b)+c+2h in ‘misses’ shifted by aT modulo 16. These formulas use 8≡−8 mod 16.
Index each shifted list by its upper three bits and store its low bits. Hence the lookups use (x XOR h) mod 8 and ((2x+b) XOR h) mod 8.

Step 6 [5]. One byte per entry suffices throughout the joins. Sort z among non-anchor rows tied in slope and start, hence also sort x.
The high bit of 128+next−current tests order without borrowing. For six rows also intersect the digit masks for each n=1,…,15 with 8∤n
beyond 1,2,4, packed in separate 16-bit blocks. A single passing bit rejects the box.

Step 7 [3–6]. Reflection y'=r/32−y sends X to rW/32−X modulo one. Use reflected cells even at endpoints. It exchanges layers a and 1−a,
sending other labels to 2T−1−z mod 32. Reflection r/64−y preserves layer zero, sending other labels to T−1−z mod 16.
‘reflect’ tests membership in the corresponding reduced target set, sorting again within ties. We use each reflection only when heavies pass
the required multiples there too. On heavies the first offset is zero or half, so initial translations and reversal preserve its tests.

## Four lights

Step 8 [4]. Use n=2 except for T=(1,1,1,3) with just index 3 moving among lights, when use n=3. Obtain a heavy base passing at y and ny below.
Translate to put X₀ in [0,1]/16. ‘four’ subdivides every miss into 4⁴ cells in sixty-fourths. All 32768 resulting tests pass at n.

Step 9 [8]. Take uniform odd numerators over 2^(A+3) with A the maximum valuation among all three heavies. Each raw phase is uniform
on odd numerators of order Q a power of two ≥8. Q=8 always succeeds. At Q=16 losses for n=2,3 are respectively 1/4,1/2 for either start.
At Q≥32 each test loses 1/4. For n=3 losses overlap at raw phase α+1/Q for either start, for n=2 they overlap at 1/Q for stationary.
Thus the sum of losses is <1 except possibly two Q=16 at n=3 or two movers of orders ≥32 at n=2. In the former case halve the denominator,
giving quarters and odd eighths, all successful.

Step 10 [9]. In the latter case only complementary failure sets can obstruct. If orders differ, shifting the numerator by half the larger
order preserves the smaller test but changes the larger at raw phase 1/Q. For equal Q write raw phases x,λx with λ odd.
For odd 1≤u<Q/8, x=u/Q passes but x+1/2 fails. Complementarity forces λu/Q within 1/8 of 1/2, since the doubled test is unchanged.
Write λ=Q/2+e mod Q with |e|<Q/8. Then |ue|<Q/8 for all these u by successive steps of size 2|e|<Q/4, too small to skip the gap.
Taking u=Q/8−1 gives |e|=1. But at x=1/4+1/Q both doubled tests fail. This proves existence in Step 8.

## Five lights

Step 11 [5–7]. Require both heavies to pass at y,2y,3y,4y and r/32−y. The reflected doubles and quadruples then pass too.
‘five_check’ tests 3 on every path with a possible reflected path. All 812 remaining boxes have exactly two slope-one rows, the first moving,
the second stationary, and both movers light. They satisfy 31≤z₁−a≤33, hence ‖Δy‖≤1/32 with Δ=W₁−W₀≠0.
This distance is invariant under the initial normalizations since 16 divides Δ. For these patterns require ‖Δy‖>1/32.
There is always a stationary heavy divisible by 64. Hence at least one mover is light. A mixed heavy pair needs no extra condition.

Step 12 [11]. For a mixed heavy pair divide out its gcd g, obtaining coprime a,b with b moving. The stationary speed ga is divisible by 64,
so only b can have half reflection offset, requiring 4|a. ‘mixed_pair’ checks times i/(960g) for max(a,b)<32.
Otherwise target raw phases in [120,150]/960 and [300,330]/960 respectively, sufficient even with either offset on b. Fix the larger speed's
phase and vary its preimages. Coprimality gives a translated grid of that size on the other, meeting its closed interval.

Step 13 [11]. For two stationary heavies write speeds ga,gb with gcd(a,b)=1 and 64|gb. In units 1/96 use S₀ consisting of [12,21],[27,28],
[36,42] and their negatives. S₁ omits [36,42] and its negative. Target agy in S_f, bgy in S₀, with f=1 if 4|b and zero otherwise.
A half reflection offset on ga requires f=1. Substitution verifies the heavy tests.
For a pattern needing no separation one may impose the extra condition with any nonzero auxiliary integer Δ.

Step 14 [13]. For uniform y write gy mod one as (i+θ)/(ab) with i uniform mod ab and θ independently uniform on [0,1]. Conditional on θ, the two grids are independent by CRT,
of sizes b,a. Counts per interval fluctuate by at most one, so the standard deviations of the two conditional probabilities are bounded by
4/(2b),6/(2a) if f=1, or 6/(2b),6/(2a) otherwise. By Cauchy–Schwarz joint success is at least (20/96)(32/96)−6/(ab)
or (32/96)²−9/(ab) respectively. For ab>864 both exceed 1/16, the mass excluded by Δ. For ab≤864 ‘counts’ integrates the exact
product on 96 equal θ cells by ceiling differences. Indeed, in each open cell both endpoint ceilings are constant. Only 12 ordered pairs have mass ≤1/16.

Step 15 [14]. For each exception ‘stationary_pair’ checks whole successful cells [i,i+1]/(96ab) of gy. If g∤Δ vary y by multiples of 1/g,
giving at least two equally spaced choices on Δy. Otherwise put d=|Δ|/g. For d>6ab one good cell maps to length >1/16.
For smaller d the verifier finds a good left endpoint with ‖Δy‖>1/32. This completes Step 11.

## Six lights and one stationary heavy H divisible by 64

Step 16 [5–7]. Put R=8H. For every odd j take y=j/R. H passes at all multiples n with 8∤n, even after either reflection.
First assume no slope 8. Use translations by r/32 and reversal to normalize X₀ into layer zero. They preserve all heavy tests.
Require a reflected partner in layer one, then a second reflection partner among the first survivors in layer zero.
Exactly 28 marked slope patterns remain. In 23 there are exactly two slope-one rows, first moving and second stationary, and all surviving
labels have 31≤z₁≤33. We eliminate the other five next.

Step 17 [16, OBJ_W68D_PROJECTION]. Restrict to odd numerators over D=2^(ν₂(H)+3), a subset of Step 16. All light labels are interior
since D≥512 and light valuations ≤2. Undo tie sorting by five passes of optional adjacent swaps, sufficient by bubble sorting.
For each integral c with 1≤‖c‖₁≤4, first nonzero entry positive and c·T≡0 mod 16, project 64c·X modulo 32.
Starts vanish and normalizations preserve this up to sign. A box z gives the open interval from c·z+Σ min(c_i,0) of length ‖c‖₁.
Include negatives as well. The projection before normalization ranges over all odd multiples of one element of 2-power order.

Step 18 [17]. If the interval union misses an open unit cell, order ≥64 is impossible since its odd grid has spacing ≤1 and meets every
such cell (at order 64 the points are half-integers). Otherwise skip this direction. Keep zero if present and each grid of odd multiples
of r=1,2,4,8,16 mod 32 contained in the union. Delete boxes whose open interval meets none of the retained points.
Every actual normalized box for every odd numerator must persist at each step. ‘projection’ empties all five patterns.

Step 19 [16–18]. For the 23 patterns use all odd j over R. Step 16 forces ‖2Δj/R‖≤1/16, since translations by r/32 can add half on Δ.
Thus R divides 2Δ. Indeed an element of order m>1 has an odd multiple at distance ≥1/4. For odd m all multiples occur,
and for even m take the odd numerator nearest m/2 modulo m since units preserve odd residues.
Since R is divisible by 512, now 32|Δ so translations preserve Δy. The bound ‖Δj/R‖≤1/32 on the normalized side now gives R|Δ.

Step 20 [5–7,16]. If slope 8 occurs remove one such speed U, preferring a mover. Normalize the five others as in Step 3.
The removed slope stays 8 for every odd unit. Step 2 still holds since removal does not change any odd, twice-odd or nonzero mod 8 count.
Use all odd j with Uj/R modulo one in [10,12]/64. After sixteenth translations and reversal the removed phase, including its start,
has a label among 10,11,20,21,42,43,52,53. It passes every digit at 1,2,4. Append it to the five-row paths.
‘eighth’ checks remaining n through 15 with 8∤n, then all 32 lifts of reflected non-anchor labels at all required multiples.
The 10508 surviving pairs again have exactly two slope-one rows marked as before and 31≤z₁−a≤33. Hence ‖Δj/R‖<1/32,
strict since odd-speed phases are interior. The normalization preserves this distance.

Step 21 [20]. Write M=R/gcd(U,R)=64q since ν₂(U)=3. The admissible odd j give every odd h=10q+1,…,12q−1 as Uj/R=h/M mod one.
All lifts by M are allowed, so their Δ phases within a single arc of length 1/16 force gcd(U,R)|Δ.
Write Δ≡sU mod R by Bézout, with s even since 16|Δ and ν₂(U)=3. Thus ‖sh/M‖<1/32 for all these h. For q=1, |11s mod 64| centered is even and <2, hence s≡0 mod 64.
For q≥2 consecutive odd h give phases in the arc that differ by the same signed step, so ‖2s/M‖<1/(16(q−1)).
Hence s is within strictly less than 2q/(q−1)≤4 of a multiple of M/2. An error ±2 is impossible since 2h/M lies between 20/64 and 24/64.
Only s≡0 mod M remains. This gives R|Δ again.

Step 22 [19,21, OBJ_W68D_COLLISION]. Set y=1/R+1/(2|Δ|). Then Hy lies in [1/8,3/16], clearing 1,2,3,4 and their reflected tests.
As Δy≡1/2 mod one, X₀=X₁, preserved under sixteenth translations, reversal and the first reflection since 32|Δ. Normalize into layers 0,1.
‘collapse’ uses one copy at n=1, assigning both the same label a. At n=2,3,4 it tests both with their own starts.
The n=2 mask depends only on floor(z/2), so test before appending the last bit. Among misses no reflected pair survives, for every
pattern sent here. Thus all six-light cases pass.

Step 23 [1–22, THM_W39B_ONE_DEFECT_FOLD]. This proves THM_W68D_DEFECT1_SEVEN for up to two half starts. With one fixed half,
vary the other start arbitrarily. The fold lower bound is the minimum of 1/4 and the two corner values, hence at least 1/8.
