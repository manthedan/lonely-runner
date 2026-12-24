# Wave 73A — Residue refinement and joint pricing on a zero face

Step 1 [definitions]. For integers N≥2 and C=3,4 take V={1,…,CN−1} and the inclusion-minimal
rows E(t)={v∈V : ‖vt‖<1/N} for real t modulo one, with distance to the nearest integer.
P₀ requires x≥0 and x(E)≥1 for every row. Pᵣ₊₁ is the next Chvátal–Gomory closure,
γᵣ the minimum mass M=x(V) on Pᵣ. A strict boundary row lies inside both adjacent cell
rows. Reflection therefore permits enumeration at (Nh+1)/(Nv), 0≤h<v, v∈V.

Step 2 [uses 1]. At C=3 take t at a boundary. The least circular gap among 0,t,…,Nt
gives a hit d≤N. Use the least hit and reflect so dt=A+x with 0≤x<1/N.
Minimality gives gcd(d,A)=1. We price all grid speeds 6v/N integral at one, so assume
no grid hit and d<N. For x=0 all hits are multiples of d. Otherwise up to the first
negative error all hits have positive error (a zero gives an earlier negative by subtracting d).
Repeated subtraction of d gives only consecutive multiples with errors ix.

Step 3 [uses 2]. Suppose there is no negative hit and m multiples occur. If (m+1)d<3N
then 1/((m+1)N)≤x<1/(mN). For m≤2, the interval ((1−d/N)/x,(1+d/N)/x)
starts at most at 3N−3d and has length >2d. Some v<3N in it has Av≡−1 mod d,
giving a hit with nearest J and dJ−Av=1, impossible for the multiples just described.
For m≥3 the last such residue v<3N has vx<1, hence v≤(m+1)(N−d) or it hits negatively.
Thus 3N−d≤(m+1)(N−d). Combining with truncation, the first 3,4,5,4,3 slots respectively
suffice between successive d/N endpoints 0,1/3,1/2,3/5,3/4,1. At 3/5 the four slots
are off grid and have the bins immediately to the right. The other internal endpoints give grid hits.

Step 4 [uses 2]. Otherwise let et=J−y be the first negative hit. Considering e−d gives
x+y≥1/N. The integer dJ−eA=ex+dy is one. Indeed both vectors (d,A),(e,J) are primitive
by minimality. At index above one their half-open fundamental parallelogram has a nonzero lattice
point, both coefficients positive. Taking its complement if needed gives speed ≤(d+e)/2<e
and error strictly between −y and x, impossible by Step 2. In particular gcd(d,e)=1.

Step 5 [uses 4]. Write D=d/N,E=e/N,X=Nx,Y=Ny, so EX+DY=1. A hit in this lattice basis
has s=iD+jE in (0,3) and |z|=|iX−jY|<1. Opposite signs cost ≥1, so 0≤i=Ys+Ez<6
and 0≤j=Xs−Dz<4. For the boundary speed |z|=1 also allow (−1,1).
For each boundary pair (p,q) and sign h put T=pD+qE, X=(q+hD)/T, Y=(p−hE)/T.
After clearing T, cells tests 0<D≤1, D<E<3, 0<T<3, 0<X,Y<1, X+Y≥1 and each hit by affine tests.

Step 6 [uses 5]. Start with the open trapezoid and its D=1 edge. On relative interiors split
keeps both sides and the equality face for a line taking both signs, weighting intersections
by opposite absolute line values. Otherwise its sign is constant inside. priced_cells splits at
each slot grid line, discarding grid hits. Among the 1297 patterns, when precisely d,e,d+e
and 2d or 2e occur, it checks respectively 2d+e=3N or d+2e=3N.

Step 7 [uses 3,6]. PROFILES gives (n,m,den,prices) with bins ⌊6v/N⌋ and labels modulo m.
For odd N take n=1,m=24 and label uv, choosing uN≡1 mod 8 and u≡1 mod 3.
For even N take n=N mod 4,m=12 and label v. In either case 3N has label 3n.
In each bin use orbits under units fixing 3n ordered by least representative, assigning the
listed numerator divided by den except on the grid. check_profiles tests mixed payments for all
generator labels r,s with gcd(r,s,m)=1 respecting Step 6 identities. For rays it tests every label
and every open piece cut by slot grid crossings, at its midpoint. All payments are ≥1.

Step 8 [uses 7]. Each bin and label has N/(6m)+O(1) speeds, with O(1) grid exceptions.
Hence γ₀≤4457N/5616+O(1) for odd N and γ₀≤257N/324+O(1) for even N.
Thus limsup γ₀/N≤4457/5616<743/936. By THM_W72A_RESIDUE_AVERAGES, along odd N
with φ(N)/N bounded away from zero, even P₀ covers of mass γ₀+o(N) must have Δ=Ω(N).
Otherwise pass to Δ=o(N), forcing ratio at least 743/936. Here Δ is the largest absolute
interval sum of min(xᵥ,2) minus its bin and mod-12 class mean, within one bin and one residue
modulo 144, optionally restricted to speeds coprime to the product of primes >3 dividing N.

Step 9 [uses 1]. In the finite tests bit v−1 denotes speed v, a list of masks their sum.
A leaf prices rows in size then lexicographic order from zero by index:mass. Divide by the
smallest positive integer fitting all loads under a given integral normal off a zero set Z.
The divided total exceeds RHS minus one. Hence rounding proves the RHS in P₁, allowing
arbitrary rounded-up coefficients on Z for use where x(Z)=0.

Step 10 [uses 9]. To prove a·x≥h in P₂ suppose a·x≤h−1 in P₁. Start with Z empty.
Each (v,leaf) proves the same lower bound h−1 for a minus one unit at v, forcing xᵥ=0.
Add v to Z. A terminal code zero proves h on a, or a row vanishes. Alternatively combine
several P₁ bounds on this face with joint loads ≤a off Z and total >h−1.
The finite subsystem thus has minimum >h−1 (an LP attains a finite minimum), so rounding
works. Increased coefficients in a allow transfers between speeds under a mass cap.

Step 11 [uses 10]. At (4,11) put S={13,23,26,29,38} and let a indicate V minus S.
MULTI forces ten zeros under a·x≤8. The 17 joint terms give 1098/137>8 on the face,
so P₂ requires x(V minus S)≥9. In particular M≤10 implies x(S)≤1. The vector in
multirow divided by 28 meets P₀ with M=10, x({11,22,33})=1 and the three comparisons
of Step 13 at (4,11), yet x(S)=29/28. This example makes no claim of P₁ membership.

Step 12 [uses 11]. The final MULTI covers lie in P₀ with all ten zeros and a-cost ≤8.
For each of the 28 remaining live members of a, one such cover costs ≤7 after its deletion.
Thus no single leaf can prove the next deletion or terminate, even with arbitrary loads on
the ten zeros. This blocks every order, since at the first exit from that set all earlier zeros
are among the ten. No row vanishes there. This is the single-mask deletion test of Step 10
without joint pricing. The obstruction concerns this particular normal and target.

Step 13 [uses 10]. For M≤N−1, each ANCHORS cut with RHS N−1 bounds the sum on omitted
speeds by the extra copies charged elsewhere. Start with speed 2N priced at one in units
of x(2N). Give each new omitted block the total price of those extra copies
using previous bounds. A row covered by blocks of total price B implies x(2N)≥1/B.
At (4,11) the blocks {3},{19},{25,41} each cost one and with {22} form a row.
At (4,12),(3,14),(3,15) the terminal rows are {1,23,24,25,47}, {9,19,28,37}, {4,8,37,41}
with B=47,8,16 respectively. Thus removing speed 2N forces γ₂>N−1 in all four cases,
since restricting the original inequalities to that coordinate face preserves their proofs.

Step 14 [uses 9]. At (3,13), FIRST prices 32 rank-one cuts in units of 1/2901 with total
loads at most one. Hence γ₁≥32650/2901>40370/3587. Now restrict to x=w/6 in P₁ with
integer w such that only {13,26} may be a tight base row. In w units base bounds are
six on row zero and seven elsewhere. Row 195 is the rank-one cut requiring 18 on
{4,8,11,12,15,19,23,30,34,35,38}, obtained by a leaf of RHS three in x units.

Step 15 [uses 14]. If w₁₅≥1 add that inequality as row 196. Otherwise ignore loads at 15.
In either case SIXTHS prices these rows by index:mass divided by the given denominator,
with loads ≤1 where needed and total >71. Integrality gives M≥12. The point of
BARRIER_W68A_RANK_ONE (Wave 68A Steps 4–10) has precisely this form and survives with
M=12, proving the restricted optimum. Any improvement on that grid needs another tight row.

Step 16 [uses 8,11–15]. The four unrestricted second crossings, exact unrestricted γ₁(13)
and positive global liminf of (γ₁−γ₀)/N remain open.
