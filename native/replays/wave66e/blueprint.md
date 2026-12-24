# Wave 66E — Half starts and rational subgroup collisions

Step 1 [definitions]. For distinct positive integer speeds V, k=|V|, q=k+1, put \(L(V;\alpha)=\max_{t\in\mathbb T}\min_v\|vt+\alpha_v\|\), with distance to integers. A time passes at ≥1/q.
Defect is k minus the largest simultaneous origin count over time. A prescribed half support of size h gives defect at most h.
Call the h rows with start 1/2 movers, all zero starts stationary. Divide all speeds by their gcd by surjectivity.

Step 2 [1, screen]. Test all singleton and pair supports on the frozen oracle sets and {1,3,4,7}, all k-subsets of
[1,min(15,k+5)] for 3≤k≤15 and nine indexed families per k=3,…,20. Use five consecutive length-k windows starting
at ranks 1,…,5 of the divisors of 2⁹3⁶5⁴ below 500, and replace 4,8 in 2[1,k] by d,3d for d=1,3,5,9 (use 2,d,3d at three).
Try denominators through 2q+4 first. If the good set is nonempty, some right endpoint of an open bad interval passes
by compactness and the finite union description on the circle. Check all such endpoints on a grid miss.
All 92660 singles and 398065 pairs pass (11 fallbacks). On {1,2,3,4,7,9} with movers 2,3,4 no endpoint passes.
Every origin occurrence lies on some grid of denominator 2v. The maximum simultaneous count is three in this control.

## THM_W66E_DYADIC_DEFECT

Step 3 [1]. We prove passage whenever no normalized stationary speed is divisible by D in these rows.

| k | h | D |
|---|---|---|
| 7 | 2 | 64 |
| 8 | 0 or 1 | 32 |
| 8 | 2 | 8 |
| 9 or 10 | 1 | 8 |

Step 4 [3, THM_W62C_TWO_SIX, THM_W58E_ONE_SEVEN]. Proceed by increasing k then h. There is an odd speed.
With one odd, clear the even speeds after division by two and rescale time. At seven use the six-speed theorem, at eight the seven-speed one-start theorem or Step 3 at seven for two movers. At nine and ten use the preceding size
for one mover or time 1/8 on the divided set with no movers. Further common division preserves nondivisibility.
The odd row passes at one of two half translates. With two or three odds and every even speed divisible by four,
clear the evens analogously after division by four. At seven and eight pad to six with stationary speeds and use the six-speed theorem.
At nine and ten the divided stationary speeds are odd. Use 1/2 if there is no odd mover among the divided rows, otherwise 1/4.
Each original odd spoils at most one of four quarter translates since the bad arc is open of length ≤1/4.
With two or three odds including both movers, a half translate leaves at most one mover. Use the seven-speed theorem
or Step 3 at eight for zero or one (new stationary rows are odd). In every remaining case some stationary speed is odd.

Step 5 [4]. Start at the smallest power of two m≥8 with no stationary multiple, hence m≤D, reserving a stationary m/2 if m>8.
With h=0 and m=8, time 1/8 passes. Otherwise enumerate stationary residues 1,…,m/2 and movers 0,…,m/2 as multisets,
centering up to independent signs since starts are self-negative. Multiply by a unit to fix a stationary odd entry at 1.
This permutes times i/m. Apply Step 4 filters. Intersect passing masks for i=1,…,m/2, sufficient by reflection since time zero fails.
Retain misses only and take the least sorted tuple over stationary odd normalizations. When doubling m restore the anchor to 1
by a unit reducing to 1 modulo m. Every other centered entry w lifts to w or m−w. Thus 'initial' and 'lift' exhaust possible failures.

Step 6 [5]. At 1024 project surviving tuples to B=512. Try keeping all rows or omitting one stationary row.
On retained rows take the centered sorted template c minimizing (largest entry, tuple) over odd multipliers modulo B
(sign pairs suffice). Record the omitted centered slope w with the same multiplier. Require positive c and an odd anchor.
With an omission require a repeated entry in c. Without repeats and without omission check passage of c by Step 2.
Here are counts by initial m in ascending order, each triple giving misses initially, at 1024 and distinct full projected patterns.

    k=7 h=2   (63,0,0) (598,68,18) (7941,165,69) (84325,78,27)
    k=8 h=0   (40,1,1) (1301,0,0)
    k=8 h=1   (33,4,2) (517,17,9) (12957,12,11)
    k=8 h=2   (116,34,12)
    k=9 h=1   (51,9,6)
    k=10 h=1  (74,2,1)

Step 7 [6, OBJ_W66E_SPLIT]. Fix the signs, ordering and first odd anchor of a certified template. At each power M≥B
scale the signed speeds by the unique unit taking the anchor to its c entry modulo M. These units are compatible.
Indefinite matching on retained entries forces exact proportionality by cross multiplication, impossible with a repeat
and otherwise settled in Step 6. Thus for a putative failure take the last matching M. For b=2 then 4 normalize modulo bM, writing the retained entries as c+M d with digits modulo b.
The anchor digit is zero, d mod 2 is nonzero as a vector. Test times j/B+1/(bM) on these residues, j=0,…,B−1.
This is legitimate since the denominator divides bM and the multiplier permutes its grid.

Step 8 [7]. For row r let X be the fractional part of \(c_r j/B+d_r/b+\alpha_r\).
Keep j if \(1/q\le X\le1-1/q-c_r/(bB)\) on every retained row. The actual correction is in [0,c_r/(bB)].
Any nonempty mask suffices without omission. Otherwise the omitted phases are a common translate of wj/B up to sign.
If their largest cyclic gap is ≤1−2/q, no open arc of length 2/q contains them. This proves passage irrespective of the offset.
'split' checks every nonzero first digit vector, extending each unsolved vector by every second bit off the anchor.
Early rejection only discards a candidate template. Each projected pattern admits a certificate, with 16,56,25 omissions
at seven for m=16,32,64 and none elsewhere. This proves Step 3, including unbounded heights.

Step 9 [3–8, THM_W39B_ONE_DEFECT_FOLD, THM_W58E_ONE_SEVEN]. On each coordinate circle through half starts
L is at least the minimum of 1/4 and the two corner values by the fold theorem. Hence one arbitrary start passes
at eight if all normalized speeds avoid multiples of 32, at nine and ten if all avoid multiples of 8.
One half and one arbitrary start pass at seven if the other five avoid multiples of 64, at eight if all avoid multiples of 8.
Two arbitrary starts at seven remain open.

## THM_W66E_ORBIT_TEST

Step 10 [definitions]. For sets V_n through Cn write p_n for the measure of times with all distances >1/n.
An almost-cover has p_n→0. A binary parity profile F here means the weak limit of n⁻¹ times counting measure on
(v/n,v mod 2) has density F against length times uniform parity. For piecewise constant bits with finitely many bins,
only o(n) labels differ from the prescribed membership, by counting each bin. This includes parity-only profinite limits.
The following exclusion does not need the Case 1 assumption or the mass cap, so in particular applies in Case 1.

Step 11 [10, OBJ_W66E_ORBIT]. Let Q be fixed, A,M coprime positive, jA−hM=1. Put x=A/n, z=M/n, and test
\(t_i=(j/M+\theta/(nM)+i)/Q\) for i modulo Q. For zero starts, a hit at digit i is exactly a row (m,l) with
\[
 v=mA+lM,\quad 0<X=mx+lz\le C,\quad |m+\theta X|\le Qz,\quad mh+lj+iv\equiv0\pmod Q,\quad v\in V_n .
\]
Indeed jv=m+M(mh+lj). Conversely a nearest integer at the hit determines m=jv+iMv−QM·nearest and then l by inversion.
Each row supplies zero or gcd(v,Q) digits in a single coset. The union of those cosets, counting collisions only once,
is the exact set of hit digits. Restrict to any suborbit by intersecting this union with its digits.

Step 12 [11]. Strictness is tested on the individual digit kernel (no nonzero point on the rectangle boundary). Give the row lattice real coordinates
\((X,(m+\theta X)/(Qz))\) and profinite mark ma+lb with (a,b) primitive at every prime, ja−hb=1 modulo Q.
Each digit kernel has index Q by the invertible change to (mark, mh+lj+i·mark) modulo Q. Its real covolume is one
and the restricted mark remains primitive, since locally at primes dividing Q the first coordinate is unrestricted,
and elsewhere the kernel is locally the whole lattice. Conversely start with any covolume-one lattice with primitive marks.
Choose a basis of determinant −1 whose second mark vanishes modulo Q and whose second horizontal coordinate Z is positive.
Indeed lift (−b,a) mod Q in any original basis to a primitive integer vector by choosing a nonzero first entry and adjusting
the second by multiples of Q to avoid primes dividing the first but not Q by CRT. Vary the second by multiples of Q times the first to avoid verticality. Adjust sign and complete by Bezout.
Divide the second column and its mark by Q, put z=Z/Q, and choose θ to give its vertical coordinate θ/Q.
The determinant fixes the first vertical coordinate. The first mark is a unit mod Q, so choose h=0 and j its inverse modulo Q.
Digit zero recovers the original lattice. Thus requiring every digit hit in every strict frame is equivalent to ordinary pointwise strict-frame coverage for binary membership. This algebraic statement alone makes no almost-everywhere inference.

Step 13 [11, EX_W66E_ORBIT]. At C=9/4 use Q=120, (A,M,h,j)≡(87,17,1,14) mod Q and
\((x,z,\theta)=(917589/1120000,1767404/1120000,-35/100)\) within 10⁻¹² per coordinate.
The inequalities give |m|≤200, |l|≤130. In units 1120000 for X and 112000000 for the vertical test, errors are <1.
'orbit' checks all strict margins against height, vertical cutoff and bin edges (ignore the origin). For both EX_W45C_BITS and EX_W54E_BITS the only eligible rows at digit 114 are
(−152,79),(−112,59),(40,−20) in width-1/224 bins 30 odd, 301 odd, 271 even, all absent.
On the suborbits through 114 of orders 2,3,4,5,6,8,12,120 the total hit incidences are respectively
(3,4,9,9,13,17,31,289) and (3,4,6,6,12,11,23,258). Both exceed every corresponding order despite the common hole.
At the fixed subgroup centers alone both profiles survive. Take their exact bit realizations. Speed 120 lies in the full even bin zero
for large n, covering all centers within 1/(120n). The exact multiplicity at reduced a/d for d|120 counts speeds divisible by d since n>120.

Step 14 [10–13]. There are ≫n² such primitive pairs in the box. Finite prime sieving gives the positive limiting product
of 1−1/p² away from Q times the progression density, with tail O(n²/P) by summing multiples for p>P.
The congruences on h,j can always be arranged by adding a multiple of (A,M) to (h,j), since M is a unit modulo Q.
Each exceptional label affects O(n) pairs per row. Thus ≫n² pairs still miss throughout the shear interval.
Multiplication of the time circle by Q sends the missed intervals onto intervals of length ≫1/n² at distance O(1/n²)
from distinct reduced j/M modulo one (0<A<M). Spacing ≫1/n² bounds overlap also before multiplication. Hence liminf p_n>0 for either profile. This gives a common collision test, without claiming a stronger full frame system.

## THM_W66E_PACKET_DEFECT

Step 15 [definitions, EX_W66E_PACKET]. Begin with speeds 2,4,…,2(n−1). For each c=3u, gcd(u,6)=1, 96c≤n−1,
delete c times 8,32,36,108,192. Install cv with phase (a+h/n)/4 for the following (a,h,V) groups,
replacing the old phase at even speeds. Leave the rest at zero. This is the threshold-96 packet of EX_W52B_LOCAL_PACKETS.
\[
 (0,4,\{16,64\}),\quad(1,-1,\{3,27\}),\quad(1,0,\{9,81\}),\quad(2,-2,\{12,24,48,96\}).
\]
Removing factors 2,3 recovers u, so supports are disjoint. Height is <2n and size is (863/864)n+O(1). The weak profinite limit exists since edits are finite unions of progressions cut at fixed normalized heights up to rounding.

Step 16 [15]. Every time has a smallest original hit by pigeonholing 0,2t,…,2(n−1)t. If changed or deleted it is cw,
4|w, with cwt=J+y/n, |y|≤1. J must be odd by halving. For J≡j mod 4 use installed v with w|4v and 4vj+aw≡0 mod 4w.
Then \(|vy/w+h/4|\le1\) suffices. 'packet' merges these closed intervals through [−1,1] for all 11 values of w and both j.
Thus the shifted family covers at radius 1/n, strictly below 1/(|V_n|+1) for large n.

Step 17 [14–15]. Now set all phases to zero. Take c=75s, gcd(s,6)=1, n/120<c<n/105. For R=192c the only possible
multiple R through height 2n was deleted. Every speed is even or divisible by three, so at each reduced J/R
the minimum distance is ≥2/R>35/(32n). Since every prime of 120 divides R/120, all 120 translates remain reduced.
Within 1/(40n²) of J/R every digit has distance >167/(160n) by height. Since n/(|V_n|+1)→864/863<167/160, this clears the LRC threshold too. Reduced-fraction spacing makes these intervals disjoint.
There are ≫n² centers. Indeed R=14400s and one can count 1≤J≤n coprime to 30 and to s by the same finite sieve
and tail estimate as Step 14 with the fixed primes 2,3,5 handled separately. Thus a positive measure of entire orbits clears.

Step 18 [10,16–17]. Translate time to a largest origin collision for any starts. If d runners remain displaced,
their bad sets at radius 1/(|V_n|+1) remove at most 2d/(|V_n|+1) of the positive measure from Step 17 at the base time.
Thus even L≤1/(|V_n|+1) requires defect Ω(n), as does any almost-cover at radius 1/n. Changing o(n) labels preserves the unshifted obstruction by the same bound.
This separates a concrete Poliakova-type shifted limit within height 2 from origin covers. General Case 1 remains open.
