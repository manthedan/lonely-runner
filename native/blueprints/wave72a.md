# Wave 72A — Residue averages and the limit of recursive exchanges

Step 1 [definitions]. For integers N≥2 and C=3,4, use speeds 1≤v<CN. Rows are the inclusion-minimal
E(t)={v : ‖vt‖<1/N} for real t modulo one. Let P₀ require x≥0 and row sums ≥1, Pᵣ₊₁ be its next
Chvátal–Gomory closure and γᵣ the minimum total mass on Pᵣ. Boundary rows lie inside both neighboring
cell rows by strictness. Reflection permits enumeration at (Nh+1)/(Nv), 0≤h<v. The least gap among
0,t,…,Nt gives a hit ≤N, so [1,N] is an integral cover. All integral covers survive every round.

Step 2 [uses 1]. Take C=3. Use bins b=⌊6v/N⌋ and residues r modulo 12. Each class has N/72+O(1)
members. Cases n=−1,1,0,2 denote respectively φ(N)/N→0, or φ(N)/N bounded below positively and
N odd, 0 mod 4, 2 mod 4. Here φ is Euler's totient. Every sequence tending to infinity has a subsequence
in one case. In the odd case use residue −v instead of v when N≡3 mod 4 so 3N has label 3.

Step 3 [uses 2]. PROFILES gives case, denominator, numerators and two price lists. In each bin use the
orbits under units modulo 12 fixing 3n, taking all units for case −1. Order orbits by least member.
At speeds on bin boundaries substitute one, also doing this at all speeds coprime to N in case −1.
We prove covers costing at most 253N/324+3φ(N)+O(1) in case −1, 743N/936+O(1) for odd N and
257N/324+O(1) for even N. These constructions need no totient hypothesis. Thus limsup γ₀/N≤743/936.

Step 4 [uses 1–3]. We detail the Wave 71A Farey test. At a boundary take least hit d<N after the grid
exception. Reflect to dt=A+x with 0≤x<1/N. Minimality implies gcd(A,d)=1. Before any negative error
the hits are successive multiples of d by repeated subtraction (if x>0 a zero gives a negative
at the difference). For x=0 all hits are multiples. Suppose there is only this ray of length m.
If (m+1)d<3N, then 1/((m+1)N)≤x<1/(mN). For m≤2 the interval ((1−d/N)/x,(1+d/N)/x)
starts at most at 3N−3d and has length >2d. Thus some v<3N in it satisfies Av≡−1 mod d,
giving a hit with dJ−Av=1 for nearest J, impossible on the ray. For m≥3 the last such residue v<3N
has vx<1, hence v≤(m+1)(N−d) or it hits negatively. Thus 3N−d≤(m+1)(N−d).

Step 5 [uses 4]. Including truncation at 3N, it suffices to price 3,4,5,4,3 slots on successive open
intervals for d/N with endpoints 0,1/3,1/2,3/5,3/4,1. At 3/5 use four slots as on the right, none
on grid. The other internal endpoints meet the grid in a hit. The verifier subdivides at all slot
grid crossings and checks each piece at its midpoint for every d residue.

Step 6 [uses 4]. Otherwise let et=J−y give the first negative hit. Considering e−d gives x+y≥1/N.
The positive integer dJ−eA=ex+dy equals one. Indeed (d,A),(e,J) are primitive by minimality.
If the index exceeded one, their half-open fundamental parallelogram would contain a nonzero
lattice point, both coefficients positive. Taking its complement if needed gives speed ≤(d+e)/2<e
and error strictly between −y and x, contrary to Step 4. In particular gcd(d,e)=1.

Step 7 [uses 6]. Put D=d/N,E=e/N,X=Nx,Y=Ny. Then EX+DY=1. In this basis every hit has speed
s=iD+jE in (0,3) and error z=iX−jY in (−1,1). Mixed signs cost ≥1 so 0≤i=Ys+Ez<6,
0≤j=Xs−Dz<4. The boundary speed with |z|=1 permits also (−1,1). For each candidate (p,q)
and error h=±1 put T=pD+qE, X=(q+hD)/T, Y=(p−hE)/T. After clearing T all tests are affine.

Step 8 [uses 3,7]. cells tests 0<D≤1, D<E<3, 0<T<3, 0<X,Y<1, X+Y≥1 and each hit.
split acts on relative interiors, starting with the trapezoid and its D=1 edge. Both signs give
two pieces and a separate equality face, with intersections weighted by opposite absolute line values.
Otherwise the sign is constant inside. priced_cells splits at slot grid lines, dropping grid hits.
Among 1297 patterns the four slots d,e,d+e and 2d or 2e always satisfy 2d+e=3N or d+2e=3N
respectively when exactly those slots occur. The doubled generator is coprime to N before doubling.
Case −1 can skip these lines, other cases use their residue identity. profile checks all payments
for gcd(r,s,12)=1 on generator labels r,s. Together with Step 5 this proves Step 3.

Step 9 [uses 2]. Define Δ(x) by clipping at two, fᵥ=min(xᵥ,2), and taking class means y of f in Step 2.
Use the maximum absolute sum of fᵥ−y over any interval within one bin, one residue modulo 144 and
optionally the restriction gcd(v,H)=1, where H is the product of primes >3 dividing N.
For Δ=o(N), a progression of length Ω(N) in a bin with step dividing 144 and divisible by 12
has average f equal to its class mean up to o(1), also after the restriction if Ω(N) terms remain.
This follows by summing over residues. Deleting o(N) terms is harmless. Clipping preserves all row
payments and all union payments with required sum two used below.

Step 10 [uses 7,9]. Each single (a,b,tag,r,s) uses generators near (aN/61,bN/61), labels r,s.
SHAPES supplies (p,q,h) and slots encoded 10i+j. For tags 0,1 use just d and a ray of m slots.
template checks md<3N and either (m+1)d>3N or md<(m−2)N with linear margins. Use time 1/d
in the first case. Otherwise choose v coprime to d in [3N−d,3N) with v≤(m+1)(N−d).
The length is Ω(N). Inclusion-exclusion gives density ≥2^−ω(d) and error ≤2^ω(d), with ω(d)!≤d
for the distinct prime count. Solve Av≡−1 mod d, use time (A+1/((m+1)N))/d. A hit w requires
dJ−Aw zero or one. One requires w>(m+1)(N−d) in v's class, impossible. Zero gives just the ray.
Vary d on a small fixed normalized interval with prescribed residue. Slot steps divide 144.

Step 11 [uses 7,9–10]. For mixed singles take coprime d,e. Solve dJ−eA=1, use time (A+X/N)/d
with phases from Step 7. In the upper-bound enumeration Step 8 requires 0<T<3 because the
boundary speed NT must be present. For this lower bound T>0 suffices for the phase formulas.
The identity EX+DY=1 gives et=J−Y/N. The phase tests in template therefore give the Step 7
hit bounds, and its omitted-slot tests put every hit in the charged list. Containment suffices
since the weights are nonnegative, even if NT is outside the speed range. For tags 2–17
the margins are strict except identities X+Y=1 or pX−qY=h, so a small rectangle works. Take e=d+L
with L=(b−a)N/61+O(√N) in the required residue and ∑_{prime p>3 dividing L}1/p=o(1).
Indeed for fixed K prescribe one modulo primes 5 through K by CRT. Over the remaining progression
of length M≫_K√N the average tail is ≤∑_{j>K}1/j²+O(log N)/M by counting multiples.
Minimize then let K grow. Vary d by 12. Residues exclude common factors 2,3 and only o(N) pairs
are lost to primes dividing L. Each slot has step 12(i+j) dividing 144 and stays off grid.

Step 12 [uses 7,9–11]. Tags 18,19 impose the respective Step 8 lines, with (X,Y)=(1/3,2/3)
or its reverse. Equality exclusions persist there. Vary the generator being doubled by 12 within
a small normalized interval, fixing the other by the line. Residues exclude common factors 2,3.
Exclude primes of H on the free generator. Inclusion-exclusion leaves Ω(N) terms by the totient
hypothesis, with error O(2^ω(N)). Every slot equals a multiple of 3N plus ±1 or ±2 times the
free generator. Thus on each slot the same restriction is exactly gcd(v,H)=1, as needed in Step 9.

Step 13 [uses 9–11]. Group (r,data,p,σ) uses three tuples (a,b,tag,u,v) with d=aQ+ut,e=bQ+vt.
Take Q=N/36+O(√N) of label σ with small reciprocal prime sum as in Step 11. Vary t of label σr
with t/Q near p/60, coprime to Q. Only o(N) terms are lost. triangle checks mixed determinants
|ub−va| are positive and 2,3-smooth, gcd(u,v)=1 and residues primitive. Any other common prime
would divide Q and t. The shape tests apply near the central ratios. Slot labels (w,l)=(ia+jb,iu+jv)
give speeds wQ+lt, with l nonzero dividing 12. Distinct labels cannot coincide since Q would divide
a bounded nonzero slope difference. No slot is in all three lists. Half aggregation rounds to a
rank-one payment of two on the union. Step 9 transfers this to y up to o(1), as for singles.

Step 14 [uses 9–13]. Multiply all labels in a test by any Step 3 unit, preserving the construction
(in groups multiply both Q and t labels). Average to replace y by orbit means. Each price is the ratio
of its last two entries. profile checks total loads equal orbit sizes. Divide weighted RHS by 72
since each class has size N/72+O(1). For Δ=o(N) the sharp rank-zero ratios in case order −1,1,0,2
are 253/324,743/936,257/324,257/324 by Step 3, whose exceptions are sublinear. Rank-one liminf
bounds are 1015/1296,5923/7452,8753/11016,515/648, all strictly larger. Thus over unrestricted N,
liminf inf over P₁ of (‖x‖₁−γ₀+Δ(x))/N is positive by subsequence contradiction.

Step 15 [uses 9,14]. For example, arbitrary bin profiles of period 12M, gcd(M,6N)=1, M≤N^(1−ε)
for fixed ε>0, have Δ=o(N). Each lift modulo M on each tested progression is counted with the same
main term and error O(2^ω(N)) by CRT and inclusion-exclusion. Summing clipped errors costs o(N).
For example on N coprime to five take f equal to one on residue zero modulo five and two elsewhere.
This has linear absolute deviations within every old class.

Step 16 [uses 1]. PACKINGS uses bit v−1 for speed v. Each column (a,q,m,h,data) prices a normal
m at a/q with RHS h. Two masks denote their incidence sum. A leaf gives index:mass on size then
lexicographically sorted rows starting at zero. Divide by the smallest positive integer fitting the
loads under the normal off previously forced zeros Z. Total divided mass exceeds RHS minus one,
so rounding gives that RHS. Loads on Z may be rounded upward freely for use on that face.

Step 17 [uses 16]. For a binary mask m prove its P₁ minimum exceeds h−1. Under the opposite
assumption each positive speed v in peel has a leaf for m minus v at RHS h−1, forcing another zero.
A terminal zero code proves h by a leaf, or Z contains a whole row. Hence P₂ imposes h by rounding
(the first closure is polyhedral, or use the finite subsystem just exhibited). At N=13 use single
leaves instead. Total loads ≤1 yield γ₁(13)≥40370/3587 at C=3. At (4,11),(4,12),(3,14),(3,15)
the γ₂ bounds are 10,3093/293,12428/969,1825/136. The first partitions the speeds into {11,22,33}
and its complement requiring one and nine respectively, hence equality on both at mass ten.

Step 18 [uses 16–17]. This same procedure cannot directly force a first outer zero at mass N−1
in any of the four cases. It would need Step 17 at h=N−1 on all speeds except i. WALLS gives
P₀ covers proving cost ≤N−3 after deleting i alone, blocking even the first inner deletion or
terminal leaf, except at (4,11) for i=37,43. There the only possible inner deletion is the other
exception j. Indeed for every other live v a cover with j zero costs ≤N−3 off i,v and ≤N−2 off i
since entries are ≤1. This blocks all other first deletions, all further deletions and termination.
This includes the first outer deletion in Wave 71A transfer trees. An inner path can be processed
backward since an arc into an already forced zero acts as a deletion on that face. The row at the
root then lies in Z. This obstruction leaves general aggregation open.

Step 19 [uses 14,17–18]. The unconditional asymptotic gap and the exact first minimum at 13 remain
open. In all four Step 17 cases decide whether the second minimum strictly exceeds N−1.
