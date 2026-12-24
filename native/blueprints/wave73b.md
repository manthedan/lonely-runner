# Wave 73B · Two successive lift tests and the odd prefix tree

## THM_W73B_SIX_SHELLS

Step 1 [setup]. Let V consist of k≥16 distinct positive integers, N=k+1. Write L(V)=max over real x of min over v of ‖vx‖,
where ‖·‖ denotes distance to the integers. Divide out the gcd, preserving L. Write R=max ν₂(V) and depth d=R−ν₂(v).
Suppose a strict majority have d≤2. Call the others outsiders. A hit means ‖vx‖≤1/N. A miss by every speed gives L(V)>1/N.

Step 2 [1, THM_W69B_FIRST_HITS, THM_W70B_BANDS, THM_W71B_FOUR, THM_W72B_DYADIC_LIFTS].
For even k except 20 the outsider count is at most N/2−3/2, so the first cited theorem gives strict clearance.
For k=19,20 there are at most nine outsiders. If the first two shells (odd numerators at denominators
2^(R+1), 2^(R+2)) are covered, there are exactly nine since eight never suffice (BARRIER_W69B_SHELL_THRESHOLD Step 10). The second theorem forces R=4.
In inverse odd-part exponents of three modulo sign, up to a common translation, their lists are
(0,1,3,5,7,10,12,14,8) modulo 16 or the first eight with a valuation-one speed of exponent 1 modulo 8.
Call these orbits e=0,1. All other outsiders are odd. Let b,c,u count valuations 2,3,4.
Coverage through 1024 forces b≥5+e and b+c≥8 by the last two theorems. Since u≥1 and b+c+u=N−10,
we need exactly the count tests 8≤b+c≤N−11, 5+e≤b≤b+c. Here 1≤u≤3.

Step 3 [2, masks]. At denominator 4m with m=32,64,128,256, index odd numerators up to sign by exponents modulo m.
Indeed three generates this group by ν₂(3^(2^i)−1)=i+2 for i≥1. For valuation r and inverse odd-part exponent z
the hit mask is periodic with period a=m/2^r. In that period take z plus the logs modulo sign of positive odd integers
≤4a/N. This follows by cancelling 2^r. No endpoint equality is possible. Every doubling replaces z by z or z+a.
We may fix the first exponent at zero throughout by translating all exponents together. The replay checks the masks
against direct modular multiplication. Repeated residues at any level are allowed.

Step 4 [3, four copies]. All protected speeds have period dividing D=m/4. An index modulo D left to the outsiders
requires coverage of all four copies. At m=32,64 enumerate all outsider exponents modulo their m=64 periods,
grouping them by the two masks of indices where at least one copy is missing. The first mask must lie in the support
of the b exponents modulo 8. Enumerate every such support, one copy per member and all multisets of remaining copies,
then both lifts of each to period 16. At m=64 these give dominoes z,z+1. Enumerate all c-multisets modulo 8,
each giving one class repeated twice. Require the second mask covered by their union with the dominoes.
The u speeds give no hits yet. Group protected choices having the same list of compatible outsider groups.

Step 5 [3–4, necessary test at a doubling]. Given outsider exponents at half the current denominator, mark each index
modulo 2D reached by at least two odd speeds after projecting the new masks to 2D. The projections are independent
of the next lift. An odd speed can cover at most one of the two copies over such an index, since the half turn adds
half the modulus to an odd residue and the signed hit interval is shorter. Thus to cover all four copies over i modulo D,
both i and i+D must be marked, except that the even outsider, if present, may replace one mark when its new mask
projects to i modulo D. This speed has period 2D and cannot fill both pairs, by the same half-turn argument.
Call the resulting necessary set H. It can overestimate what is jointly possible.

Step 6 [4–5, m=128]. Lift b,c to periods 32,16. Let G be the holes modulo 32 of these protected masks.
Every class modulo 8 meeting G outside H needs one top speed there. The replay tests this in parallel over the compatible
outsider choices of Step 4. For each of eight classes form the bitset T of choices having G inside H on that class.
Starting with all choices in Z_j for 0≤j≤u, update Z_j to (Z_j intersect T) union Z_(j−1) in descending order,
taking Z_(−1) empty. Inductively Z_j allows at most j failed classes so far. For each member of Z_u enumerate all
top multisets modulo 8 containing the required classes. A top speed gives exactly its class.

Step 7 [5–6, simultaneous constraints]. Index the 256 binary lifts of the eight unfixed outsiders to m=128 by bits.
Require actual coverage on all four copies of every remaining hole at m=128. On these same bits compute H for m=256.
For each index i modulo 32 the protected contribution at m=256 is needed on the pair i,i+32 except where H can help.
Credit a valuation-two speed one if either next lift can reach i (its two masks differ by 32, and a single lift
cannot hit both). Credit a valuation-three or top speed two if either lift can reach i, using periodicity.
If total credit is zero require both pair members in H, if one require at least one. Intersect these tests with
the m=128 requirements. This is a necessary joint filter even when different credits need incompatible lifts.

Step 8 [7, exact final test]. For each surviving assignment at m=128 take all binary lifts of the protected list.
Use one bit per assignment, with variable j alternating in runs of 2^j. For each index modulo 64 outside H
intersect with the bitset of protected assignments hitting it. For each remaining assignment collect its actual holes.
On a separate 256-bit table of new outsider lifts require coverage of every copy of every hole. Thus a surviving bit
would give coverage through 1024. The replay finds zero for each orbit and every count in Step 2.
For reproducibility, the counts surviving Step 7 in increasing b+c (summing over b, counting labelled binary lifts
above each sorted multiset) are (0,120) and (7,170) at N=20, then (573,28944,302846) and (1619,39346,291662)
at N=21, in orbit order. The zero in the first tuple concerns only the joint test. This proves
L(V)>1/N at both endpoints, and hence for every even k≥16. In particular there is no compatible high lift in
THM_W72B_DYADIC_LIFTS Step 12 since the finer grid would contain the 1024 grid.

Step 9 [2,8, sharpness]. In either endpoint problem the first two shells alone still admit covers. Even an arbitrary
finite set of rational sample times with dyadic parts of reduced denominators ≤512 cannot guarantee a miss.
Indeed in orbit 1 at b=7,c=0 the sharp top counts through 512 are two and three respectively by THM_W72B_DYADIC_LIFTS
Step 9. This gives k−1 speeds, including speed one, covering the 512 grid. Scale them all by a common odd multiple
of the odd denominator parts, chosen greater than four, and adjoin speed four. The resulting primitive list has the same
orbit up to translation, b=8 and a strict majority. Every test time after scaling lies on the 512 grid.
Thus the exception at 20 disappears for continuous clearance, while the original two-shell obstruction persists.

## THM_W73B_ODD_TREE

Step 10 [1,8, THM_W70B_DIGITS, THM_W71B_LINE, THM_W72B_DIGIT_PREDICTION]. For odd k let 2B<N≤4B with B dyadic,
M=N/2, α=B/M. Through k=32767 the first two cited theorems and Step 8 give strict clearance. Take B≥16384.
We may assume N<4B and (M−B)²≥M by the last theorem. Put P=B/2. Test odd numerators at denominator
2^(R+1)l for all dyadic 1≤l<P. No protected speed hits. For each outsider use t=2^d/(2B)≥4/B.
Write A_l=round(αlt)/t and A'_l=A_l−(l/2)·1{l>1,lt=1}. Coverage implies Σ A'_l≥Bl for every l,
and two ordinary sums Σ A_l cannot both equal Bl, by THM_W70B_DIGITS Steps 2–3 (entry charge and half turn).

Step 11 [10, uniform inequalities]. For each dyadic 2≤Q<P use columns A'_l−αl for l<Q and one tail column
({αQt}−1{Qt≤1}/2)/t−α²(1/2−Q/B), with braces denoting fractional part. Each column has nonnegative average.
Indeed there are m≤M−1 outsiders. Sum the excess for l≥Q using round(x)=floor(2x)−floor(x) and drop
−{αPt}/t. The required average excess is at least α(P−Q)/m≥α²(1/2−Q/B).

Step 12 [11, cells]. For h≥6 put D=2^h≤B and x=floor(Dα). For offsets f=3,4,5,6 with f<h through h=14,
and f=4,5 thereafter, take Q=D/2^f. As in THM_W72B_DIGIT_PREDICTION Step 4, upper bound the early columns
using the left limit at (x+1)/D for rounding and x/D for subtraction, capped at 1/(2t).
In the tail bound the numerator by min(1,(x+1)Qt/D−floor(xQt/D)−1{Qt≤1}/2), and subtract at least
(x/D)²(1/2−Q/D). Use all dyadic rows 1/Q≤t≤64. Smaller t are dominated by 1/Q by zero early hits
and the entry charge. For t≥128 use 1/256 early and 1/128 before tail subtraction. The replay rounds the
scaled subtraction down and rejects only via nonnegative weights giving a strictly negative sum on every upper row.

Step 13 [12, terminal certificates]. Start with all five-bit cells with leading one. At each depth test both children
of every survivor. Also at every 14≤h≤31 set B=D and check all M in each surviving cell, namely
B²/(x+1)<M≤B²/x subject to Step 10. For these integers use all individual shells. The replay exhibits
nonnegative integer weights y_l and positive C satisfying Σ y_l A'_l≤C on every row and B Σ l y_l≥(M−1)C.
It verifies t up to 64 directly and bounds t≥128 by A'_l≤αl+1/256. Strict budget inequality precludes coverage.
In equality every used row must be tight and every positively weighted shell exact. The replay checks at least two
positive shells where no tight row has an entry adjustment, contradicting Step 10. Both weight searches
use integer pivots only to propose certificates, then check the inequalities on the original rows.

Step 14 [10–13]. All 1193 terminal certificates pass, giving strict clearance through odd k=2^33−1. At B≥2^32 only
117 cells at depth 32 survive. Their ancestors at depth 14 are exactly the nine indices
9830,10532,10922,11468,11702,13653,15018,15213,16383 out of the former 72. Grouping the surviving x by x div 2^18 in that order gives counts
3,2,5,2,4,11,3,3,84. For the first eight groups, take ρ respectively equal to
3/5,9/14,2/3,7/10,5/7,5/6,11/12,13/14. Both endpoints x and x+1 lie within 20 of 2^32ρ.
In the ninth group the minimum x is 2^32−131072. Thus a failure requires either α>1−1/32768
or distance below 20/2^32 from one of these eight rationals. Equality at a dyadic boundary is impossible for B<M<2B.

Step 15 [OPEN_W73B_ODD_TAIL]. Decide strict clearance for the remaining odd blocks. The 117 cells are necessary
conditions from upper bounds. No claim of realization by actual covers is made.
