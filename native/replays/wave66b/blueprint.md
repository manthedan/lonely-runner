# Wave 66B — Sharp blocker rank and a sparse stability test

Step 1 [definitions]. Fix integers N,C ≥ 2, H=CN−1. On the unit circle put E(t)={1≤v≤H : ‖vt‖<1/N}.
A transversal V meets every E(t). Write τ for its minimum size, τ* for minimum nonnegative vertex mass giving every edge mass ≥1.
The clutter consists of the distinct inclusion-minimal edges. The cap-b family retains every edge of size ≤b, without cutting any edge down.
The N+1 points 0,t,…,Nt have a cyclic gap ≤1/(N+1), so [1,N] hits all edges.
Thus τ=N says every set of N−1 distinct speeds through H attains simultaneous clearance ≥1/N.
At fixed C this exact assertion alone does not supply the almost-cover stability of OPEN_CASE1_ALL_CN.

Step 2 [uses 1]. Count endpoint occurrences (v,k,σ), 1≤v≤H, 0≤k<v, σ=±1, at t=(k+σ/N)/v mod 1.
Between consecutive endpoints E is constant, and at either endpoint it is a subset of this constant edge by strictness.
Thus every minimal edge occurs at an endpoint, also for capped families. Reflection suffices to enumerate the plus signs only.
The advertised 2C−1 rank fails already at t=0. We next bound the clutter, retaining the strict boundary convention.

Step 3 [lattice count]. In a lattice of covolume 1/C let S be its points in (−1,1)², spanning the plane.
Then |S|=2s+1 with s≤3C−1. Work in lattice units for area and determinants, so the box has area 4C.
The hull has integral area A<4C by pairing opposite origin triangles. With B boundary lattice points, A=2s−B/2.
Indeed triangulate using every lattice point, giving 2|S|−B−2 triangles by Euler counting.
Each empty triangle has area 1/2 since an edge parallelogram of index >1 has a nonzero coset representative inside or on its boundary,
which by central reflection if needed gives a nonvertex point of the triangle.
If every primitive boundary segment has determinant in absolute value ≥2 between its endpoints, the origin triangles give A≥B.
Then 2s≤3A/2<6C, as needed.

Step 4 [uses 3]. Otherwise one side lies at lattice height one. Let u be its primitive direction.
The integer functional C det(u,·) in box coordinates takes only 0,±1 on S by symmetry and support.
Write the central row as −mu,…,mu and a side row as z,…,z+ru in steps u, so s=m+r+1.
The determinant of any two points has absolute value <2C in lattice units, hence r≤2C−1 and m≤2C−1.
If m<C we are done. Otherwise reflect coordinates to put u=(a,b) with 0≤a,b<1/C.
On the positive row ay−bx=1/C forces a,b>0. Its first x is >−1 and its last x is <(a−1/C)/b.
Thus r<(a+b−1/C)/(ab)<C by (1−Ca)(1−Cb)>0. Again s≤3C−1.

Step 5 [uses 2–4]. Apply the count to (v/(CN), N(vt−j)), v,j integers, with horizontal bound strict and vertical bound closed.
One can multiply the horizontal coordinate by 1+ε and divide the vertical by 1+ε for sufficiently small ε>0 so all these points are strictly inside.
At an endpoint at least one opposite pair is on the original vertical-coordinate boundary, in addition to the |E(t)| strict pairs.
Thus |E(t)|≤3C−2 unless all closed points are collinear. In that case write k/v=a/d reduced and v=md.
The endpoint vector is m times the primitive vector for (d,a), hence E(t)=d[1,m−1].
If |E(t)|>3C−2 then m≥3C and d<N/2. Replace v,k by 2Cd,2Ca at the same sign.
At this new endpoint t' any hit w with nearest integer j satisfies |aw−dj|<w/(2CN)+d/N<1.
Hence E(t')=d[1,2C−1] is a proper subset. This proves clutter rank ≤3C−2 for every N,C.
In particular the full family and the cap-(3C−2) endpoint family have identical transversal constraints after removing supersets.

Step 6 [uses 1]. Sharpness and packing. Assume N≥8C. For each integer (2C−1)(N+1)+2 < 2k ≤ 2(CN−1) put
W_k=[1,C−1] ∪ [k−2C+1,k−1]. Then E((N+1)/(Nk))=W_k.
Indeed the low hits satisfy v<k/(N+1), the next ones k(N−1)/(N+1)<v<k, and (2N−1)k/(N+1)>CN.
Suppose E(t)⊆W_k. Its least member d≤N lies below C. After reflection write dt=a+x with x=‖dt‖<1/N.
Here gcd(a,d)=1 by minimality. With h=ceil(C/d), hd is absent so x≥1/(hN).
If d≥2 then C≥3 and the interval ((1−d/N)/x,(1+d/N)/x) of length >2d
lies above C−1 and below k−2C, since h(N+d)≤(C+1)(N+C−1)/2<k−2C.
It contains v with av≡−1 mod d, giving an impossible hit. Thus d=1.

Step 7 [uses 6]. Put L=(1−1/N)/x and U=(1+1/N)/x. Then N−1<L≤CN−C and U−L>2.
The integers in (L,U) below CN must lie in the high window. There is at least one, so L≥k−2C and U≤k.
Since U/L=(N+1)/(N−1), the k inequalities imply L<k−2C+1 and U>k−1.
Also 1/(Nx)=L/(N−1)>C−1. Thus every member of W_k is forced, proving minimality and sharp rank 3C−2.
If J integers k are allowed, any transversal avoiding [1,C−1] needs at least ceil(J/(2C−1)) distinct high hits:
take every (2C−1)st window starting with the first. This bound is exact for this subfamily by taking right ends greedily.
In particular the cap-(2C−1) family loses genuine constraints: the complement of W_k hits all capped edges but misses W_k.

Step 8 [uses 1–5]. For fixed C and arbitrary V⊆[1,H], let D count missed endpoint occurrences of size ≤3C−2,
F count all missed occurrences, and p be the measure of times with clearance >1/N (empty V gives p=1).
Then D=0 iff V is a transversal. We prove also D=o(N²) iff p=o(1), with multiplicities retained.
For 0<η<1, occurrences whose center k/v has reduced denominator d<ηN number O_C(ηN²):
sum over d at most d centers times 2CN/d representations. For other centers each large missed occurrence maps
by Step 5 to a small missed one, recovering its center and sign there, with at most C/η preimages.
Hence F/N² ≪_C η+D/(ηN²). If D=o(N²), then F=o(N²) by sending η down to zero after N tends to infinity.

Step 9 [uses 8]. By Step 1 any time lies within 1/(Nq) of some a/q, q≤N. The union for q<ηN costs O(η).
Otherwise an ambient endpoint (a+1/N)/q is within 2/(ηN²). From any time of clearance >1/N,
the path there either reaches a missed endpoint or first meets the boundary of a selected bad interval,
also a missed endpoint by continuity. Hence p ≪ η+F/(ηN²), proving the forward implication.

Step 10 [uses 8]. Conversely fix 0<δ<1/C². All but O_C(δN²+N) occurrences are isolated from every other occurrence by >δ/N².
Indeed for a close pair lift the second center b/w by an integer if needed. Then
|Nℓ+σw−τv|≤δC²N, where ℓ=wk−vb and |ℓ|≤2C+1 (τ here is a sign).
For ℓ≠0 there are O_C(δN²+N) speed pairs by the displayed strip, and for each at most gcd(v,w)≤|ℓ| choices of k modulo v.
For ℓ=0 the common reduced denominator divides σw−τv, nonzero for distinct occurrences with that center,
so is ≤δC²N. The center count of Step 8 applies. Each isolated missed occurrence has a one-sided missed interval
of length δ/(3N²): go away from its own bad arc, with no other boundary nearby (take N>2).
These intervals are disjoint. Thus F/N² ≪_C δ+1/N+p/δ, proving the reverse implication.
This replaces vanishing miss by an unweighted count on bounded-size rows. It does not force a progression profile.

Step 11 [uses 1]. Classification at the small end. Move a half-open arc of length 1/N over the CN points jt, 0≤j<CN, with multiplicity.
If no arc contains C+1 points, counts are constantly C by averaging and right or left continuity.
Balancing jumps gives invariance under 1/N, so t has finite order Q divisible by N (0 and 1/N occur).
The first Q residues in orbit order have multiplicities floor(CN/Q) plus one on an initial segment.
A proper nonempty initial segment has no nontrivial cyclic translation symmetry, so Q divides CN.
Write Q=Nl with l dividing C. Counting residues 0,±1,…,±(l−1) modulo Q in numerator units gives |E|=2C−C/l−1.
This gives N[1,C−1] for l=1. For l>1 size ≤C occurs only for C=l=2, giving {r,2N−r} for any 1≤r<N coprime to 2N by inversion.

Step 12 [uses 11]. Otherwise C+1 indices in one arc give at least C distinct positive differences in E.
Equality forces these indices to be an arithmetic progression: subtract the least, then the resulting set is closed under positive differences,
so repeated subtraction of its smallest positive member gives exactly its multiples. Thus E=d[1,C], d<N.
The successive lifted phase increments agree since they are congruent in (−1/N,1/N), hence after reflection dt=a+x,
0≤x<1/(CN), gcd(a,d)=1. If (C+1)d≥CN this edge always occurs at 1/d.
Otherwise x≥1/((C+1)N). The last v<CN with av≡−1 mod d lies in [CN−d,CN−1] and satisfies v≤(C+1)(N−d):
otherwise |vx−1|<d/N forces a hit with nearest integer j satisfying dj−av=1, impossible even for d=1 since
the prescribed hits id have nearest integer ia. Conversely given any such v coprime to d in this interval, solve av≡−1 mod d
and set x=1/((C+1)N). Only dj−aw=0,1 can hit for 1≤w<CN, and 1 is excluded by maximality of v in its class.
Thus this test is exact and implies Cd≤N in the latter case. A listed size-C edge is minimal exactly when it does not contain N[1,C−1].

Step 13 [uses 11–12]. Uniform fractional obstruction. Give every vertex one unit, add two at N and one at each
d<N satisfying Cd≤N or (C+1)d≥CN, also including odd d<N for C=2 (union). Divide by C+1.
All edges have mass ≥1. For C≥3 cost is ≤(CN+1+N/C+N/(C+1))/(C+1).
For C=2 the extra set omits the even d strictly between N/2 and 2N/3, giving cost ≤(1−1/36)N+O(1).
Thus for every fixed C even rounding up the optimal fractional bound eventually falls short of N.

Step 14 [uses 2]. At N=13,C=3 the 195 minimal edges have counts 1,7,53,115,17,2 in sizes 2 through 7.
The verifier lists primal x and dual y scaled by 1019. It checks nonnegativity, all endpoint row sums ≥1019,
all vertex loads ≤1019, and both totals 10469. The packing uses only rows of size ≤5.
Summing the cover inequalities against y proves τ*=10469/1019<12 for both full and cap-five families.

Step 15 [uses 1–2]. Integral replay. For C=3, N=2..30 and C=4, N=2..17 retain minimal rows of size ≤2C−1.
Start with budget N−1. Delete rows hit by chosen vertices and erase excluded vertices in remaining rows.
An empty row or negative budget fails. Singleton rows force their vertex. Greedily pack disjoint residual rows in order of size,
discarding every row incident to each packed row's remaining vertices. More rows packed than budget proves failure.
Otherwise split on inclusion and exclusion of one vertex of the first packed row. Each split reduces the number of undecided vertices.
An empty family succeeds. Both branches exhaust the possibilities. Every instance fails, so τ=N even with that cap.

Step 16 [uses 5, 7–10, 13–15]. Open. Prove τ=N beyond the replay, and separately prove that for each fixed C,
N-element sets missing o(N²) sparse occurrences satisfy min_{1≤M≤C} |V Δ M[1,N]|=o(N) over integers M.
Increasing integer C absorbs any fixed real linear height. Only this latter stability target would feed the small-doubling reduction.
