# Wave 67B — Farey shapes and the cost of forcing two hits

Step 1 [definitions]. For integers N,C≥2 put H=CN−1 and E(t)={1≤v≤H : ‖vt‖<1/N}, t real modulo one.
The clutter consists of inclusion-minimal rows E(t). Write τ for minimum transversal size and τ* for minimum nonnegative
mass meeting every row with mass ≥1. The shortest cyclic gap among 0,t,…,Nt gives a hit ≤N. In particular τ≤N.
At endpoints (k±1/N)/v the strict row is contained in either adjacent open-cell row. Thus all minimal rows occur
at endpoints and reflection permits just the plus sign. Steps 2–7 classify the entire clutter for C=3.

Step 2 [uses 1]. Order hits by increasing speed and use error vt minus its nearest integer.
At an endpoint let d be the first hit. If d=N the first N points are equally spaced
(all pair distances ≥1/N), giving the pair {N,2N}. Otherwise reflect so dt=a+x with 0≤x<1/N.
Here gcd(a,d)=1 by minimality. If x=0 the row is a ray R_m(d)=d[1,m]. When x>0, until the first hit
with negative signed error, all hits have positive error (a zero at v would give negative error at v−d).
Subtract d repeatedly from each such hit. The difference has error in (−1/N,1/N), so these hits form an initial
ray with errors jx. If there is no negative hit, this is the whole row.

Step 3 [uses 2]. For such a ray with d<N and (m+1)d<3N, 1/((m+1)N)≤x<1/(mN).
For m≤2 the interval ((1−d/N)/x,(1+d/N)/x) has length >2d and starts at most at 3N−3d.
It contains v<3N with av≡−1 mod d. This gives a hit with nearest integer j satisfying dj−av=1,
contrary to the lifted ray errors. For m≥3, vx<1 for all v<3N. Thus the last v<3N in that class
must satisfy v≤(m+1)(N−d). Conversely any such v in [3N−d,3N) coprime to d determines a by inversion.
Set x=1/((m+1)N). Only dj−aw=0,1 can hit at w<3N and 1 is excluded by maximality of v.
If md<3N≤(m+1)d use t=1/d. These tests generate R_m for 3≤m≤5. Longer rays contain R_5(d),
since d<N/2 passes its test. R_3 requires 3d≤N or 4d≥3N by the same inequalities.

Step 4 [uses 2]. Otherwise write et=b−y for the first negative hit e, y>0. Then x+y≥1/N
or e−d would be a hit below e with error −(x+y). In particular ex+dy=db−ea is a positive integer.
It equals one. Otherwise in the parallelogram of (d,a),(e,b) there is a nonzero integer point with coefficients
in [0,1) by the index formula. Both coefficients are positive by primitivity (a common factor of b,e
would give an earlier negative hit). Taking the complement if needed gives speed ≤(d+e)/2<e.
Its error lies strictly between −y and x, impossible by Step 2. Hence d,e are coprime.

Step 5 [uses 4]. Put D=d/N, E=e/N, X=Nx, Y=Ny. Then EX+DY=1, 0<X,Y<1, X+Y≥1 and d+e>N.
Conversely for coprime d<e, 0<D≤1, E<3, these phase conditions are sufficient. Solve db−ea=1
and use t=(a+X/N)/d. The unimodular basis represents every hit as ij meaning id+je with scaled error iX−jY.
Mixed signs are excluded by X+Y≥1. For u=iD+jE in (0,3) and |z|=|iX−jY|≤1,
i=Yu+Ez<6 and j=Xu−Dz<4. Hence test the 23 nonzero pairs 0≤i≤5, 0≤j≤3 for u<3, |z|<1.
The only additional possible endpoint pair is (−1,1), since opposite signs cost ≥1 with equality only at unit magnitudes.
For each endpoint (p,q), h=±1, put T=pD+qE. Require 0<T<3 and set X=(q+hD)/T, Y=(p−hE)/T.
This solves pX−qY=h. All domain and hit tests now compare affine forms in D,E.

Step 6 [uses 3,5]. Exact finite certificate in verify.py, functions split, cells and catalogue. Start with the relative
interior of the trapezoid 0≤D≤1, D≤E≤3 and separately the open edge D=1. Split by each test line, retaining
the equality piece separately. With both signs present, keep the vertices on each closed side and insert every
crossing point in cyclic order. Otherwise the sign is constant on the relative interior. This partitions even the
one- and zero-dimensional cases exactly. The integral homogeneous intersection formula weights each endpoint by
the absolute value of the line form at the other. There are 29 shapes, suppressing the obligatory 10 and 01.
For seven entries of DROP, on every corresponding piece repeat Step 5 with the listed new endpoint, using
(d,e) or (e,d+e) as indicated. The verifier checks the domain everywhere and strict containment of the resulting
coefficient set after substitution. The eighth contains R_5(d), which occurs since 5d<3N and either 6d≥3N or d<N/2.
Two boundary identities verified on every cell vertex are d+2e=3N for 02 11 and 2d+e=3N for 11 20.

Step 7 [uses 1–6]. The surviving codes grouped by size are
- 4 — 02 11 / 11 12 / 11 20 / 11 21 / 20 30
- 5 — 02 11 12 / 11 12 21 / 11 12 22 / 11 20 21 / 11 20 30 / 11 21 22 / 11 21 31 / 20 30 40
- 6 — 02 11 12 22 / 11 12 13 22 / 11 12 21 22 / 11 20 21 31 / 11 20 30 40 / 11 21 22 31 / 11 21 22 32
- 7 — 11 20 21 31 41

Generate the pair, the Step 3 rays and these 21 shapes passing Step 5, then discard proper supersets.
This is exact since all candidates occur and all minimal rows survive. Containment can be checked locally by
trying generators in the candidate itself. Independent endpoint comparison for N=2..17 witnesses all 25 types. The 25 Farey types form an exhaustive, potentially overlapping generator. At N=2, {1,2,3,5} admits both `20 30` at 1/8 and `11 12` at 3/8.

Step 8 [uses 1, any C]. For a nonempty family F of clutter rows put S=∪F and I=∩F.
Write x(A) for the sum on A. The inequality x(S)+x(I)≥2 holds for integral covers. If m=|F|≥2, add the rows with multiplier 1/(m−1),
round coefficients up using nonnegativity, then round the RHS up. This is a rank-one Chvátal–Gomory cut.
Singletons reduce to rows and pairs sum two rows. Discard members while preserving I to obtain a stronger cut.
In an irredundant family each row has a private witness absent there and present in every other row.

Step 9 [uses 8]. Define P₂ by nonnegativity, rows and Step 8 cuts. All its constraints on covers have pitch ≤2.
They imply every valid nonnegative covering inequality of pitch ≤2,
i.e. normalized RHS one and every pair of positive coefficients summing to ≥1. Cap coefficients at one.
For support A, some row lies inside A since its complement fails. Every v of weight <1 in A is omitted
by some such row, by testing the complement together with v. Thus their common intersection I has weight-one
coordinates only. If all coefficients on A are ≥1/2, use half the family cut. Otherwise let λ<1/2 be the least
positive coefficient at v. Use λ times the cut plus 1−2λ times a row in A avoiding v. This is dominated
coordinatewise. Thus P₂ implies all valid inequalities with nonnegative integer coefficients and RHS one or two.

Step 10 [uses 7–8, C=3]. For N≥5 any irredundant F of ≥3 rows avoiding the pair as a row, with
|S|+|I|≤6, has I empty and S=d{1,2,3,4,6,9}. For N≥13 the rows are R_m(d), R_3(2d), R_3(3d), m=3 or 4.
Here is the finite proof. Witnesses are distinct, so there are ≤6 rows, each of size 3..5, meeting pairwise.
For rays normalize the smallest generator to 60. Every other generator is integral and ≤300 by intersection
and divisibility of 60 by 1..5. Enumerating these rays gives just the two patterns (short_rays).
For 5≤N≤12 direct enumeration checks the asserted supports. The remaining exclusion follows next.

Step 11 [uses 5–8,10 setup]. For mixed families place the union in six increasing positive real slots below 3N,
padding if needed. Enumerate each Step 7 row of size 3..5 on every choice of slots. Its possible orders
come from splitting e/d>1 at all crossings of i+j(e/d). Ties cannot occur since two strict lifts at one
speed have the same nearest integer. Impose the homogeneous equations for every assigned slot.
Extend families in index order, requiring incomparable rows and a private witness for each at every prefix.
These tests lose no irredundant family. Integer elimination expresses slots as forms in free positive slots.
Reject nonpositive forms and adjacent differences with no positive coefficient. When a generator pair becomes
proportional, coprimality fixes its values to the reduced ratio. The largest sum at this pruning step is 13,
impossible by d+e>N for N≥13. The verifier checks this bound on all branches (short_mixed).

Step 12 [uses 6,11]. For each surviving mixed family meeting the size test, absent 11 must have speed ≥3N.
With 20 present, X<1/2 and Y>1/2, so absent 21 or 31 likewise has speed ≥3N. With 02 interchange roles.
Equate all forms known to equal 3N by Step 6. Require each forced high form to exceed the last slot
and enforce positivity and increasing order. Eliminate variables by combining every strict lower bound
with every strict upper bound and retaining independent tests. This is exact over the reals and ends
in a contradiction 0>0 on every branch (final_test). This proves Step 10.

Step 13 [uses 3,8–12]. A linear barrier for P₂. Start every speed at 2/7, add 1/7 at d<N with
3d≤N or 4d≥3N and set the masses at N,2N to one. All rows pass. Cuts involving the pair pass, as do those with
|S|+|I|≥7. In Step 10 the positions d,2d,3d receive increments by the triple test and 3d<N
(for 5≤N≤12 the only observed support has d=1 and N≥10). Thus cost is ≤(6+1/3+1/4)N/7+O(1)=79N/84+O(1).

Step 14 [uses 1,8–9 and BARRIER_W66B_FRACTIONAL for comparison]. At N=13,C=3 sort the 195 rows by size then lexicographically, indexed from zero.
The private witness recursion gives 70192 distinct (S,I) from irredundant families of size ≥3.
pitch_two checks a cover scaled by 99904 and a matching packing scaled by 49952 on nine rows and 28 triples
of rows. All loads saturate. Hence min P₂=532767/49952<11, strictly above the Wave 66B LP value 10469/1019.

Step 15 [uses 14]. A strict separation within rank one. On B={4,8,11,12,15,19,23,30,34,35,38}
the induced rows have indices 4,84,85,143,146,170. Pack them with (2,1,2,2,1,3)/5.
On speeds (4,8,12,19,23,30) a matching cover is (1,1,3,2,2,2)/5. Rounding gives x(B)≥3
in one step. Each row deletion allows two hits. Adding a hit for the deleted row gives τ(B)=3.
Every P₂ optimum saturates all 37 positive dual constraints by equality of objectives. Their coefficient
matrix has rank 37 before and after appending the indicator of B, checked by integer elimination.
Hence every optimum has x(B)=289584/99904<3 as in the displayed verifier point. Even this one
higher-pitch cut strictly raises the optimum, since bounded objective sublevels are compact.

Step 16 [uses 1]. At C=3,N=13 write τ(A) for the transversal number of rows contained in A.
support_test enumerates covers by splitting on the first chosen live vertex of a row, forbidding earlier choices.
Remove hit rows, reject empty residual rows and prune when greedily packed disjoint residual rows exceed budget.
The split exhausts all cases. There are eight optimal 13-covers and no 12-cover. A deletion retaining τ=13
must avoid every optimal cover, since deleting a used vertex saves one hit. Test subsets of the 17 unused speeds
by increasing size, requiring every immediate subset to retain 13. The counts for sizes 1..5 are 17,90,108,3,0.
Thus the smallest single integral support cut x(A)≥13 uses 34 speeds, with complements {15,30,32,35},
{15,30,35,38}, {15,32,33,35}. On the first, 72 specified rows of sizes 2..5 force 13. Deleting any one
allows a 12-cover, checked individually. This is edge minimality, with no claim of minimum row count.

Step 17 [uses 13–16]. Open. Does unrestricted rank one exceed 12 here? Can higher-pitch cuts force N
uniformly at C=3? Neither the general transversal bound nor stability under o(N²) missed occurrences follows.
