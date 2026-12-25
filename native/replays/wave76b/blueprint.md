# Wave 76B · Joint strip omissions and the cost of an empty middle interval

Step 1 [setting]. Set C=9/4, A=7/4, W=(A,2). Use length times profinite Haar, f in [0,1] extended by zero, M its integral.
For actual profiles take weak limits of positive integer sets through Cn of size ≤n+o(n) with probability of all distances
above 1/n tending to zero. Case 1 means that for no profinite unit s does the sum over integer k of
f(x+2k,r+ks)+f(−x−2k,−r−ks) equal one almost everywhere. All tests are almost everywhere.
Marks are primitive in pairs if no prime divides both. Write ρ(r) for the product of 1−1/p over primes dividing r.
For z in W, μ_j(z) integrates the mod-four class j mean of f from 2z−2 to 2.
The forced event B(z,r) means r odd in class j and 8(1−ρ(r))<μ_j(z). It implies 3,5 both avoid r since μ_j≤1/2.

Step 2 [THM_ALL_RAYS, THM_FOUR_RAYS, BARRIER_W58A_TRIPLES]. In a covolume-one lattice use hits with 0<X<C, |Y|<1,
ignoring boundaries, marked by a linear form with primitive input pair in a lattice basis. Cap each ray's sum at one.
A test requires one capped value one or their sum at least two. Actual fused probabilities are bounded by these caps.
For binary profiles this is exact pointwise coverage. It implies the four-ray mean inequalities wherever applicable after
fixing primitive inputs at 2,3 and any finite set of higher primes, with determinant primes fixed first.
Use O on x,y,x+y for 0<x≤y, x+y<2, 2x+y>C and M-triples for y>C/2, x+2y<3.
Use pure sums ≥1 on kx with corresponding marks kr, 1≤k≤2 below 3/8, through three on (3/8,3/4), through two on (3/4,1).
These pure lists are those of BARRIER_W58A_TRIPLES Steps 10–11, using zero shear up to C/4 and horizontal columns beyond.

Step 3 [2, THM_W36B_MARGINAL_SATURATION, OBJ_W76B_JOINT]. Put z=q+x, 1<q<2, 0<x<q/2, 2q−x>C, z<C.
At zero shear (X,Y)=(mx+nq,m/q) the exact four hits are x,q,q−x,z. Give x,z primitive marks r,s.
Write b,c,d,a for the four f values with marks r,s−r,s−2r,s. Put B false off W.
For any absolutely continuous primitive pair law, including further joint residue restrictions,

```math
\mathbb E a\ge\Pr(B)+\Pr(B^c,\ b+c+d\le1,\ \max(b,c,d)<1),\qquad
\mathbb E[1_{B^c}1_{a<1}(1-b)]\le\mathbb E[1_{B^c}(c+d)].
```

Indeed B forces a=1. Else if a<1, a certain partner or the sum rule gives both inequalities.
When c=d=0 this says precisely that the two omission sets admit no primitive pairing of positive measure.
Separate marginal saturation cannot test this incidence.

## THM_W76B_MIDDLE

Step 4 [2–3]. Write G for mass in (1,13/8), U for mass on W at marks prime to six. Then

```math
M+5G\ge 1-1/48+U.
```

Here and below we can integrate linear sum rows on strict affine lines with nonconstant images. Translate to nearby good
lines by Fubini, trim endpoints, use translation continuity in integrated absolute value and exhaust. All unary laws have bounded densities.
At an odd prime p with k≤p distinct kernel lines give each probability 1/p, spread the rest equally on unused lines,
choose a uniform nonzero point and independent Haar lifts. The k outputs are Haar by scaling.
Variation from independent input Haar is O(1/p²) for bounded k, so the infinite product is absolutely continuous
by total variation convergence of truncations. At two lift the specified primitive parities independently.

Step 5 [4]. Pay the deficits 1−f(x) below one. For x<1/2 take the M-triple with y=11/8−x/2.
Use Haar x mark and odd y mark at two, and k=3 above two. The two paying images have loads relative to length times Haar
4 on odd (9/8,11/8) and 2 on all (11/8,13/8). For 1/2<x<5/8 use Step 3 at z=21/16+3x/2.
Take opposite equiprobable parities on x,z. At three take independent Haar x and unit z. Above three use k=4.
Then x has Haar mark. The images q and q−x have loads 4 on odd (25/16,13/8) and 2 on all (1,17/16).
The last image z costs exactly one on 3-units in (33/16,9/4), since slope 3/2 cancels the unit density factor.
These loads use b+c+d+a≥1, retaining the same input pair throughout.

Step 6 [2,5, THM_UNIT_MEAN]. On (5/8,1) discard the even inputs in (5/8,2/3) at cost 1/48.
Use pure sums on the rest. The doubles cost at most one on evens in (5/4,2), triples at most one on odd multiples
of three in (15/8,2) and all multiples of three above two. Multiplication preserves length times Haar onto its image.
These costs and the right image of Step 5 are disjoint and avoid U and odd marks in G.
The middle loads of Step 5 are ≤6 on odds and ≤2 on evens. Reserve one mass copy for odd marks there.
Thus total deficits below one are ≤1/48 plus mass above one minus U plus 5G, proving Step 4.
In actual Case 1, U≥(1/4)(1/3)(5/12)=5/144. Hence G≥1/360. No support or conductor restriction enters.

## BARRIER_W76B_JOINT

Step 7 [1–3, OBJ_W76B_JOINT]. For sharp minima impose a support restriction only in this section.
Above one fill just W, with all even marks and odd value g(s) independent of position. Assume g=1 on B.
Set h=1−mean(g) under odd Haar, H={odd s:g(s)<1}. Define D as marks r with zero Haar measure of primitive
partners s in H, and d as its Haar probability. Membership depends only on odd prime divisors, hence is doubling invariant.
Below one allow arbitrary f. Compare two systems, each requiring the cylinder.
F tests every strict frame of exactly four distinct directions, with any multiplicities. S tests every strict frame
with any individual hit in W, plus every pure and O row of Step 2. Neither system includes the other.

Step 8 [3,7]. F forces fullness below 5/8. For x<3/8 choose z strictly between max(1+2x,(C+3x)/2) and A.
For 3/8<x<5/8 choose z between max(2,1+2x,(C+3x)/2) and min(C,A+x). Both open ranges have positive length.
All partners vanish. Almost every r admits positive measure of primitive partners since the expected sum of reciprocal
prime divisors is finite. For 5/8<x<3/4 take q=3/2, so q−x ranges over (3/4,7/8), and q,z vanish.
Integrate b+d≥1 with opposite parities on x,q−x and two kernel lines above two as in Step 4. Thus low mass ≥3/4.

Step 9 [8]. Four directions force a hit below 3/4. Otherwise two positive-horizontal hits with the same vertical sign
differ horizontally by at least 3/4, since the difference fits. Perturb the shear inside the strict cell to avoid vertical ties and zeros.
Thus there are at most two per sign and no multiple pair (four directions already use all four places).
Each sign has a lower hit below 3/2 and an upper hit above 3/2. Their difference oriented right lies below 3/2,
so equals the opposite sign's lower hit, since doubling the first is excluded. Both upper hits are then the same sum.
This contradiction proves that filling below 3/4 attains the F minimum 1−h/8.

Step 10 [2–3,7]. S forces fullness on (1/2,7/8). For x<3/4 there use O with max(1,C−2x)<y<A−x.
Above 3/4 use pure pairs. For 0<x<1/2 take max(A,1+2x,(C+3x)/2)<z<min(2,A+x) in Step 3.
Then q and q−x vanish, so r outside D forces b=1 by joint incidence. For 7/8<x<1 take O at z=x+y near two
with 1<y<A to get the same result. Pure pairs hold throughout below one, since the possible third image
for x in (3/8,1/2) is empty. Thus low omissions occur only in D on E=(0,1/2)∪(7/8,1).

Step 11 [10]. Root E at R=(1/4,7/16)∪(7/8,1). The bands R scaled by successive halves partition E.
Each root with binary valuation j has j+1 nodes by halving while even. Adjacent deficits sum to at most one.
Their total is at most ceil((j+1)/2), attained by removing the even depths including zero.
Each halving preserves measure on its domain. Remove precisely D on the union of R scaled by 4 to negative integer
powers including zero. The maximum saving is d·(5/16)·(4/3)=5d/12.

Step 12 [11]. This extremizer passes S. Every strict frame has a hit below one by Minkowski and discreteness away from ties.
For pure pairs a removed nonroot node doubles to its retained parent. The two root bands double into
the full middle band (1/2,7/8) and the full even part of W, respectively.
For a W hit which is a multiple, its first two ray points fit and the pure pair covers. For a primitive W hit and
an independent low hit their determinant has magnitude <2+1=3. Thus no odd prime divides both marks on primitive inputs.
When the W hit is omitted its mark is odd, giving a primitive pair, impossible almost everywhere for a low omission in D
by absolute continuity of the nonsingular mark map. O outside W has its smaller term in (1/2,7/8) by its inequalities.
Hence the S minimum is 5/4−h/8−5d/12. For S and F together only the upper low band remains removable by Step 8.
Removing D on (7/8,1) works by Steps 9–12, giving the exact minimum 5/4−h/8−d/8≥9/8.
Indeed couple Haar r with odd Haar s by Step 4 with two kernels at odd primes. Then r in D and s in H are disjoint
up to null sets by absolute continuity, giving d+h≤1.

Step 13 [4,7,10–11]. Even allowing position-dependent odd g, the sharp S minimum over masks is 5/6.
On the first root band pair x=1/4+3(z−A)/4 with z in W. Step 3 has c=d=0 there (here d denotes the partner value).
For any fixed binary valuation of r, take s odd and couple the two marks at odd primes by Step 4 with k=2.
Then the conditional mean of b dominates the odd mean of 1−a. Use the linear inequality by line restriction.
At even j the root occupancy is lost saving since the remaining j nodes pair off. The even j probability is 2/3.
Thus lost saving from the unrestricted 5/12 is at least (2/3)(3/4) times the integral of the odd deficit, exactly
the possible high saving. Equality holds with full W and D all marks.

Step 14 [7–12, THM_UNIT_PRESSURE, EX_W76B_STRIP]. Omit on odd W exactly the multiples of P, the product of odd primes through 19.
Then h=1/4849845 and D consists of marks sharing a prime with P, since the remaining primitive completion product is positive.
Thus d=1−110592/323323. S costs 12620633/12932920. Add odd P-units on (83/50,A) and (2,201/100) for mass 755401/760760.
This covers the near-unit collars for small constants. On an omitted odd W mark conditioning on coprimality gives
full low mass one and W mass 1/4. Thus conditional total mass minus one exceeds one eighth the conditional
occupancy integral on (2z−2,2) in the same mod-four class, bounded by 1/16 after the factor, as required by (5).
Every prime is needed in the omission condition with this low mask. At x=3/10,z=9/5 the two partners are
6/5 and 3/2 in the gap. Dropping p from P only in the high rule permits r divisible by p alone among the
listed primes and odd s divisible by exactly the others. This has positive primitive measure by CRT and the
positive product of 1−1/l² over remaining primes l. The new high omission still avoids B since 5 or 3 divides s.
Mass slack precludes tiling. F fails at x=3/10,q=7/5 with marks 6,1 (outer mark 7). M fails at x=3/10,y=6/5 there.

Step 15 [9, EX_W76B_FOUR]. For F take g the unit indicator modulo 15, cost 113/120, or 581/600 after the same
padding with odd units modulo 15. Both examples satisfy the cylinder since its marks avoid three and five.
O at 79/100,81/100 fails here. These are distinct barriers. Neither gives full Case 1 feasibility.

Step 16 [screens]. verify.py tests the frozen oracle controls and Step 3 on Wave 34B parity, 36B naive fill,
38D bits and bin means, 45C OLD, NEW and isolated addition, 54E bits, switch, full and repair, 58A window and both
repair vectors, 60A paths and 62E band. For binned vectors the test is on their step lifts only. The printed i,j,a,e
give x=(5i+1)/560, q=(5j+2)/560 and their parities. The Step 14 failure also hits 60A and 62E.
The unary mask evaluations at the stated failure tuples for 60A, 62E and the strip and four-direction examples
(including both padded versions) are analytic checks. The replay checks the corresponding geometric inequalities.
For 34B and the 36B fill avoiding odd primes through 53 use x=13/40,q=9/5 with marks 5,3. For 58A take
x=1/4,q=15/8 with marks 2,9 so q−x has mark 7. Each list has no full term and sum below two.
