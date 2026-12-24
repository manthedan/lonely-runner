# Wave 75A — Support at rank two, tight cuts at rank one and contact prices at rank zero

Step 1 [definitions]. For integers N≥2 and C=3,4 let V={1,…,CN−1}. Rows are inclusion-minimal
E(t)={v∈V : ‖vt‖<1/N} for real t modulo one, using distance to the nearest integer.
P₀ requires x≥0 and x(E)≥1. Pᵣ₊₁ is the Chvátal–Gomory closure of Pᵣ. Minimize
M=x(V) on Pᵣ to define γᵣ. Strict rows at boundaries lie inside both neighboring cell rows,
so reflection permits enumeration at (Nh+1)/(Nv), 0≤h<v, v∈V. The least circular gap among
0,t,…,Nt gives a hit d≤N. In P₁ it suffices to check c·x≥⌈S⌉ for integral c≥0 and row
packings λ≥0 of mass S with loads L≤c by LP duality. Negative normals are unbounded below.

Step 2 [uses 1]. At (4,11) assume x∈P₂ with M≤10. Each PATHS root starts an outer set Z of
zeros with that speed. For step j prove M−xⱼ≥10 on this face, forcing j into Z. On the P₁
face suppose M−xⱼ≤9. In seq each v has a leaf for M−xⱼ−xᵥ≥9, forcing another inner zero.
A leaf prices rows by zero-based index in size then lexicographic order with the listed integer
masses. Divide by the least positive integer fitting the given normal off current zeros.
The divided sum exceeds the stated bound minus one. Carry rounded loads on zeros to extend the P₁ cut.

Step 3 [uses 2]. Each final column (w,changes,h,data) prices a leaf of RHS h with weight w,
overwriting the coefficients of M−xⱼ as indicated. Divide by the larger of one and the maximum live load.
This gives >9, contradicting the assumption. Thus the finite subsystem of P₁ cuts on the outer
face alone has minimum >9 by LP attainment. Dualize on that face and restore outer loads rounded
upward to obtain Step 2 by another rounding. Equivalently an empty face is excluded by the same
finite system. Inner zeros are discarded before the next outer step. Four joint prices in order
are 523/58,45032/5003,3612/401,17957/1995, with 33,33,31,33 terms at (root,j)=(21,35),
(23,35),(23,37),(40,38). Each path erases a whole row or an earlier proved positive speed.
Thus xᵢ>0 for 27 speeds, namely 1 through 23 except 5,15,20 and also 26,27,29,30,31,33,40.

Step 4 [uses 2–3]. For each Z={21,41,43},{23,43},{40,35,37,41,43}, WALLS verifies P₀ covers
vanishing there, bounded by one, with some cover of cost ≤8 off each pair outside Z. Fix j at the
first outer deletion outside Z. Earlier outer zeros lie in Z and earlier inner zeros were discarded.
For this j a first inner deletion v outside Z is impossible since the cover costing ≤8 off j,v
respects all zeros so far. Thus inner zeros stay in Z and a cover costing ≤9 off j blocks a single
terminal leaf of RHS 10. No row vanishes on Z. Joint pricing escapes this test.

Step 5 [uses 1]. At (3,13) let w=23232322232222121223132324111111211211 in speed order,
y=w−e₁₉, z=w−e₂₀+e₃₀ and W=2y+z+e₁₅. We claim X=(4W−e₃₆)/72∈P₁.
On the face x₁₃+x₂₆=1 containing X, drop row {13,26} and adjoin unions of rows through opposite
ends with both ends removed. Keep other rows and discard redundant joins. The projected P₁ test
suffices. Indeed name the ends p,q with m=cₚ≤c_q. Write b for pair mass, u,v for other masses
through p,q. Put t=max(0,v−c_q+m), so u,t≤m−b. Match min(u,t) mass across the two sides using
joins or smaller rows. Drop b, unmatched p mass and t−min(u,t) additional q mass. This loses
b+max(u,t)≤m, fits c minus m pair copies, and each pair copy costs one.

Step 6 [uses 5]. All projected rows cost ≥7 at y,z. For a projected violation minimize ∑cᵢ.
Then cᵢ=⌈Lᵢ⌉, each λ<1 by removing a whole row (X pays ≥1), and cᵢ≤k=⌈S⌉.
Put r=c₃₆, t=W·c−18k<r/4. Exactly two rows through 36 cost 21 at W, others cost ≥24.
Thus 3(r−2)≤W·(c−L)+∑(W(E)−21)λ_E<3(7−k)+t. If t≥1 then k≥r≥5,
giving 3(r−2)<6+r/4, impossible. Hence t≤0, k≤6, and equality t=0 needs r>0.
At least k+1 rows are active. Otherwise exactly k are needed and their total deficit from
unit weights is <1, so integer capacities pay all k rows fully. One row costs >18 at W, so k≥2.

Step 7 [uses 6]. Search first y then z at budget 6k−1. If only z fits then c₂₀>0.
If neither strict budget fits then y·c=z·c=6k, c₁₅=0, r>0 and c₁₉+c₃₀=c₂₀. This last search uses z at
budget 6k, discarding rows through 15. At unit capacities the absolute mismatch in this identity
cannot exceed remaining budget for a feasible extension. For auxiliary weight a and budget B put
δ=B−7(k−1). Necessarily a·(c−L)+∑(a(E)−7)λ_E<δ, so δ>0.

Step 8 [uses 7]. Induce rows on supp c. Call a row cheap if a(E)<7+δ. Outside the cheap union
the support tail T satisfies δμ+a(T)(1−μ)<δ for noncheap mass μ<1, hence a(T)<δ.
Capacities are bounded by induced degrees, even cheap degrees if δ=1 since cᵢ−Lᵢ+μ<1.
visit builds the cheap union in increasing row order, each choice first among newly induced rows.
For a target take the first contained cheap row still enlarging the union. A mandatory speed
of price ≥δ must occur in a cheap row, so ordering these first forces its presence after step one.
Append every incident tail preserving the cheap rows. Three tables intersect induced masks and sum
outside prices p in five-bit fields. High bits of 16+min(b,14)−p and p+15 test 1≤p≤budget b
without carries. Jobs partition depth-two subtrees by their first two indices, repeating earlier tests.

Step 9 [uses 8]. lift starts at unit capacities. hit minimizes transversal size by branching on
an unhit row, cover uses this lower bound with current capacities, rejecting negative budgets first.
A transversal of cost ≤k−1 excludes the packing. At unit prices its cost can rise by at most b.
If this test fails, use Step 6 directly at exhausted budget when possible, otherwise residual
pivots on the packing tableau with Bland's rule and checks fractional covers exactly. A violating
extension must increase a positive coordinate of the cover. Branch on the first such increment,
banning earlier options and enforcing degrees and budget. All searches close, proving γ₁(13)≤859/72<215/18.

Step 10 [uses 1]. At C=3 use bins ⌊gv/N⌋ and labels uv modulo m. For odd N take m=24,
uN≡1 mod 8, u≡1 mod 3, n=1. For even N take m=12,u=1,n=N mod 4. Then 3N has label 3n.
PRICES lists n,m,g,den,p. Use prices divided by den in bin order then orbit order under units
fixing 3n, ordered by least member. At even N use g=6. At odd N repeat each listed bin twice
for g=24 to get the old cap B. Subtract 78,52,182 numerator units in bin 11 at representatives
0,6,18 and 121 in bins 66,67 at representative 5 to get F. At grid speeds gv/N integral
substitute one for upper bounds. Each bin-label class has N/(gm)+O(1) members.

Step 11 [uses 10]. At a boundary without grid hits take least hit d<N, reflecting to dt=A+x,
0≤x<1/N, gcd(A,d)=1 by minimality. For x=0 only multiples hit. Otherwise up to the first
negative error hits are consecutive multiples by subtraction of d (zero gives an earlier negative).
If only this ray occurs with length l and (l+1)d<3N then 1/((l+1)N)≤x<1/(lN).
For l≤2 the interval ((1−d/N)/x,(1+d/N)/x) starts at most at 3N−3d and has length >2d.
Some v<3N there has Av≡−1 mod d giving a hit with dJ−Av=1, impossible on this ray.
For l≥3 the last such residue v<3N has vx<1 so 3N−d≤v≤(l+1)(N−d) or it hits negatively.
Including truncation, 3,4,5,4,3 slots suffice between d/N endpoints 0,1/3,1/2,3/5,3/4,1.
At 3/5 use four as immediately to the right. Other internal endpoints give grid hits.
profiles tests every label at midpoints between successive slot grid crossings on these pieces.

Step 12 [uses 11]. Otherwise let et=J−y be first negative. Then x+y≥1/N by e−d and dJ−eA=1.
Indeed both vectors are primitive by minimality. At larger index a nonzero lattice point inside
their half-open parallelogram has both coefficients positive. Taking its complement if needed gives
speed ≤(d+e)/2<e and error strictly between −y and x, impossible. Thus gcd(d,e)=1.
Write D=d/N,E=e/N,X=Nx,Y=Ny so EX+DY=1. Hits have s=iD+jE in (0,3), |z|=|iX−jY|<1.
Opposite signs cost ≥1 so 0≤i=Ys+Ez<6, 0≤j=Xs−Dz<4. At boundary error h=±1 allow also (−1,1).
For boundary pair (p,q) put T=pD+qE, X=(q+hD)/T,Y=(p−hE)/T. cells clears T and tests
0<D≤1,D<E<3,0<T<3,0<X,Y<1,X+Y≥1 and every hit. Starting on the open trapezoid and D=1 edge,
split cuts relative interiors along lines taking both signs, retaining equality faces and weighting
intersections by opposite absolute line values. Otherwise sign is constant. priced_cells subdivides
at slot grid lines, discarding grid hits. With just d,e,d+e and 2d or 2e it checks 2d+e=3N or
d+2e=3N respectively. profiles tests all labels r,s with gcd(r,s,m)=1 respecting these identities.
All payments are ≥1. Even cost ratio 257/324 is below the odd 3360235/4234464 up to o(1).

Step 13 [uses 10–12]. At odd N with φ(N)/N bounded below positively take clipped P₀ entries
min(xᵥ,1) with individual bin-label means ≤B+o(1). Require Δ=o(N), the largest absolute interval sum
of clipped entries minus those means within one bin and residue modulo 288, optionally restricted to
speeds coprime to H, the product of primes >3 dividing N. Progressions within a class of step divisible
by 24 and dividing 288, with or without restriction, average to the class mean up to o(1)
by summing residues when Ω(N) terms remain. Deleting o(N) terms is harmless. Clipping preserves P₀.

Step 14 [uses 13]. It suffices for each slot list to contain the hits at a chosen time.
CONTACTS gives tag,a,b for generators near (aN/241,bN/241). SHAPES supplies
(p,q,h) and slots coded 10i+j. For rays vary d by 24 on a small interval and take time 1/d if
(l+1)d>3N. Otherwise template gives ld<(l−2)N with linear margin. Choose v coprime to d in
[3N−d,3N) with v≤(l+1)(N−d) by inclusion-exclusion with density ≥2^−ω(d) and error O(2^ω(d)),
since ω(d)!≤d for distinct prime count ω. Solve Av≡−1 mod d and take time (A+1/((l+1)N))/d.
A hit w requires dJ−Aw zero or one. One needs w>(l+1)(N−d) in v's class, impossible.

Step 15 [uses 12–14]. For mixed slots solve dJ−eA=1, use time (A+X/N)/d with Step 12 phases
(T>0 suffices). template checks all omitted slots fail. For tags 2–17 margins persist on a small
rectangle except identities X+Y=1 or pX−qY=h. Take e=d+L with L near (b−a)N/241 within √N in the
required residue and ∑_{prime p>3 dividing L}1/p=o(1). For fixed K prescribe one modulo primes
5 through K by CRT. On the remaining progression of length R≫_K√N the mean tail is at most
∑_{j>K}1/j²+O(log N)/R by counting multiples. Minimize then let K grow. Vary d by 24.
Labels exclude common factors 2,3 and only o(N) pairs are lost. Slot steps 24(i+j) divide 288, also on rays.
Tags 18,19 impose Step 12 lines with phases (1/3,2/3) or reversed, preserving equality exclusions.
Vary the doubled generator before doubling by 24 excluding H factors. Inclusion-exclusion leaves
Ω(N) choices by the totient hypothesis. Slots are multiples of 3N plus ±1 or ±2 times the free
generator so the same restriction applies. In every class profiles finds a test paying exactly one
with F on one occurrence and B elsewhere. Rotate labels by units fixing 3 to reach each member.
Averaging gives class means ≥F−o(1). At 12 bins per N impose Step 13 with 12-bin means and
12-bin discrepancy (modulus 24). Fine means then equal coarse means up to o(1), forcing the
adjacent maxima of F at each label. F attains the fine bound and these maxima dominate F and attain
1680137/2117232 at coarse resolution. Both set prices to one at 24v/N integral, affecting O(1) speeds.

Step 16 [uses 10,12,15]. For all N take Q=N/36+O(√N) of label one with small reciprocal prime
sum as in Step 15. Vary t of label zero with t/Q near 1/60 coprime to Q. Only o(N) are lost.
Put d=23Q+t,f=20Q+t,e=49Q+2t. triangle tests a ray at d and mixed slots at (f,e),(d,e).
Determinants 9,3 and e coprime to three ensure primitive pairs. Slot labels (w,l) mean wQ+lt,
distinct since Q would divide a bounded slope difference. No triple intersection occurs.
Half aggregation and rounding requires two on their nine-slot union, preserved by clipping at two.
Old prices (B or even) pay 38747/19604 or 17/9 respectively. Sum over t. Some slot progression
therefore has Ω(N) positive signed excess over old prices, restoring o(N) terms harmlessly.
Its step ml divides 288. Splitting residues gives this excess on an interval in one residue mod 288.
Thus P₁ forces this deviation unconditionally. The global mass gap and γ₂(4,11)>10 remain open.
