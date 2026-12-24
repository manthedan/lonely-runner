# Wave 74A — Two auxiliary covers and two independent profile obstructions

Step 1 [definitions]. For integers N≥2 and C=3,4 use V={1,…,CN−1} and inclusion-minimal rows
E(t)={v∈V : ‖vt‖<1/N} for real t modulo one, with distance to the nearest integer. P₀ requires
x≥0 and x(E)≥1. Pᵣ₊₁ is the next Chvátal–Gomory closure of Pᵣ. Write
γᵣ for the minimum of M=x(V) on Pᵣ. Strict boundary rows lie in both adjacent cell rows. Reflection thus permits
enumeration at (Nh+1)/(Nv), 0≤h<v, v∈V. The least gap among 0,t,…,Nt gives a hit ≤N.
At rank one it suffices to test integral capacities c≥0 against row packings λ≥0 with loads L≤c,
requiring c·x≥⌈∑λ⌉. This follows by LP duality since negative normals have unbounded infimum.

Step 2 [uses 1]. At (3,13) put w=23232322232222121223132324111111211211 in digit order 1 to 38,
y=w−e₁₉ and z=w−e₂₀+e₃₀ for standard unit vectors. We prove the exact P₁ minimum 215/18
on 6x=(1−t)y+tz+d with t real and d≥0. Indeed thirteen prices two cuts of RHS 3 and 5
on the listed speeds (15 repeated in the second), dividing row masses by 5 and 10. They cost
17,29 at y and 19,30 at z. Thus D=∑d≥1−2t and 2D≥1−t. Adding gives 3(D+t)≥2.
Equality holds at X=(2y+z+e₁₅)/18 of mass 215/18 once we prove membership.

Step 3 [uses 1–2]. Project away the row {13,26}, keeping other rows and adjoining unions of two
rows through opposite ends minus both ends, discarding added rows containing smaller ones.
On the face x₁₃+x₂₆=1 containing X, this joined-row P₁ test is sufficient. Given a packing name
the ends p,q so m=cₚ≤c_q. Write b for pair mass, u,v for other masses through p,q.
Put t=max(0,v−c_q+m), so u,t≤m−b. Match min(u,t) mass between the two sides, splitting freely,
replacing matched portions by the joined rows or smaller ones. Drop b, unmatched p mass and
t−min(u,t) unmatched q mass. This fits c minus m pair copies and loses b+max(u,t)≤m.

Step 4 [uses 3]. On projected rows both y,z have weight ≥7. Suppose X violates a projected cut
minimizing ∑cᵢ, and put k=⌈S⌉, S=∑λ. Thus cᵢ=⌈Lᵢ⌉ and each λᵣ<1 by subtracting a whole
row. Some auxiliary price a=y or z satisfies a·c≤6k−1. If y fails this test and z passes
then c₂₀>0 since z−y=e₁₉−e₂₀+e₃₀. With W(r)=a(r) we have
    ∑aᵢ(cᵢ−Lᵢ)+∑(W(r)−7)λᵣ = a·c−7S < 6−k = δ.
Thus 2≤k≤5 since any used row costs ≥7. At least k+1 rows are used. Otherwise k are
needed and ∑(1−λᵣ)<1 over these, so integral capacities pay for all k rows in full.

Step 5 [uses 4]. Induce rows on supp c. Let U be the union of induced cheap rows W<7+δ,
T the remaining support, μ the packed noncheap mass. Step 4 gives μ<1 and
δμ+a(T)(1−μ)<δ, so a(T)<δ. Each cᵢ is bounded by its induced degree since Lᵢ>cᵢ−1.
At δ=1 the cheap degree suffices since cᵢ−Lᵢ+μ<1.

Step 6 [uses 5]. In finite, visit builds U by adding cheap rows in order, each first among newly
induced rows. For any target take the first contained cheap row still enlarging the union at each
step. Append all incident tails of weight <δ preserving the cheap induced rows. In the z search
cheap rows through 20 come first, so when z₂₀≥δ the first choice must contain 20. Three tables
intersect induced masks and sum outside weights p in five-bit fields. The high bits of
16+min(b,14)−p and p+15 test 1≤p≤budget b without carries. Jobs partition depth-two branches
by their first two indices, repeating shallower tests.

Step 7 [uses 4–6]. Start capacities at one on the support and zero elsewhere. hit minimizes
transversal size by branching on an unhit row. cover uses this lower bound with current capacities.
It must reject a negative budget before accepting an empty row set.
A cover of induced rows of cost ≤k−1 excludes the current vector. If binary tests fail, either
no budget remains and X meets the bound directly, or residual finds a fractional cover. It pivots
on the packing tableau with Bland's rule and checks the dual prices explicitly. Every violating
extension must increase some positively priced coordinate. lift branches on the first such
increase, banning earlier options, enforcing Step 5 and the budget. At unit capacities the initial
transversal price can rise by at most b. All searches close. Thus γ₁(13)≤215/18<12 for C=3.

Step 8 [uses 1]. For each (C,N,I,depth,seq) in CUTS prove x(V minus I)≥N−2 in P₂ on the
specified outer zero face. Under cost ≤N−3 in P₁ force successive additional zeros.
Each (v,data) prices base rows by index:mass in size then lexicographic order from zero.
Divide by the larger of one and the maximum load off all current zeros. No load falls on I or v.
Total divided mass exceeds N−4, so rounding forces cost ≥N−3 even excluding v, hence xᵥ=0.
A final v=0 instead prices the original normal above N−3, or a row vanishes. These P₁ cuts can
carry arbitrary rounded-up loads on earlier zeros. The finite subsystem thus has minimum >N−3
on the face by LP attainment. To extend over outer zeros, take the LP dual combination on the face,
restore loads on outer zeros and round them upward. Rounding gives the claimed P₂ inequality.

Step 9 [uses 8]. At depth zero join i,j whenever a certified omitted set contains both.
If the neighbors of i contain a row of size m, summing its m inequalities with that row yields
M−xᵢ≥N−2+1/m. At (4,11) with M≤10 we get 1/4≤x₂₂≤5/6 and every other xᵢ≤3/4,
using THM_W73A_JOINT_PRICING for the lower endpoint.
For M≤N−1 we also get x₁≤3/4 at (4,12),(3,14) and x₄₀≤4/5 at (3,15).
At (3,15) assume M−x₁≤13. The nine cuts omitting 1 and another speed force the latter zero
in succession at increasing depths. TERMINAL prices base rows above 13 off speed 1 on that face.
Thus M−x₁>13. In all four cases x₁≥1 forces M>N−1.

Step 10 [uses 1]. Now take C=3. For (g,m) use bins ⌊gv/N⌋ and labels uv modulo m. At odd N
choose uN≡1 mod 8, u≡1 mod 3, n=1. At even N use u=1, n=N mod 4 and m=12.
Then 3N has label 3n. DATA lists n,m,g,den,prices,terms. Price grid speeds gv/N integral at one
and otherwise use prices divided by den in bin order then orbit order under units fixing 3n,
ordered by least member. Each bin-label class has N/(gm)+O(1) members.

Step 11 [uses 10]. At a boundary without grid hits take least hit d<N, reflecting to dt=A+x
with 0≤x<1/N. Minimality implies gcd(d,A)=1. If x=0 all hits are multiples of d. Otherwise
until the first negative error, all hits are successive multiples by repeated subtraction of d
(a zero error gives an earlier negative). If only this ray occurs with length l and (l+1)d<3N,
then 1/((l+1)N)≤x<1/(lN). For l≤2 the interval ((1−d/N)/x,(1+d/N)/x) starts at most
at 3N−3d and has length >2d. Some v<3N there has Av≡−1 mod d, giving a hit with
nearest J and dJ−Av=1, impossible on this ray. For l≥3 the last such residue v<3N has
vx<1, so 3N−d≤v≤(l+1)(N−d) or it hits negatively. Including truncation, 3,4,5,4,3
slots suffice between successive d/N endpoints 0,1/3,1/2,3/5,3/4,1. At 3/5 use the
four slots just to the right. Other internal endpoints give grid hits. profiles tests all
generator labels at midpoints of the open pieces cut by each slot's bin boundaries.

Step 12 [uses 11]. Otherwise write et=J−y for the first negative hit. Then x+y≥1/N by e−d,
and dJ−eA=ex+dy=1. Indeed both vectors are primitive by minimality. At index above one
a nonzero lattice point in their half-open parallelogram has both coefficients positive.
Taking its complement if needed gives speed ≤(d+e)/2<e and error strictly between −y and x,
impossible by Step 11. Thus gcd(d,e)=1. Put D=d/N,E=e/N,X=Nx,Y=Ny, so EX+DY=1.
Hits have s=iD+jE in (0,3), |z|=|iX−jY|<1. Opposite signs cost ≥1, hence
0≤i=Ys+Ez<6, 0≤j=Xs−Dz<4. For boundary error h=±1 allow also (−1,1).

Step 13 [uses 12]. For boundary pair (p,q) set T=pD+qE, X=(q+hD)/T, Y=(p−hE)/T.
cells clears T and tests 0<D≤1, D<E<3, 0<T<3, 0<X,Y<1, X+Y≥1 and all hits.
Start with the open trapezoid and its D=1 edge. split partitions relative interiors along
a line taking both signs, keeping the equality face and weighting intersections by opposite
absolute line values. Otherwise sign is constant inside. priced_cells cuts at slot grid lines,
discarding grid hits. When precisely d,e,d+e and 2d or 2e occur, it checks 2d+e=3N or d+2e=3N
respectively. profiles tests all labels r,s with gcd(r,s,m)=1 respecting these identities.
Every payment is ≥1. The odd costs for (6,24),(12,12),(12,24) are respectively
4457/5616,50909/64152,746741/940992 times N up to O(1). Both even costs at (6,12) are
257/324 times N up to O(1). Thus limsup γ₀/N≤746741/940992<50909/64152<4457/5616.

Step 14 [uses 10–13]. For odd N tending to infinity with φ(N)/N bounded below positively, define Δ(g,m) as the
maximum absolute interval sum of min(xᵥ,1) minus its clipped bin-label mean, within one bin and
residue mod 12m, optionally requiring gcd(v,H)=1 for H the product of primes >3 dividing N.
If Δ=o(N), averages on progressions of length Ω(N) within a bin of step divisible by m and
dividing 12m equal the class mean up to o(1), also with this restriction if Ω(N) terms remain.
This follows by summing residues. Deleting o(N) terms is harmless. Clipping preserves P₀.

Step 15 [uses 14]. Each dual term (a,b,tag,r,s,u,v) uses generators near (aN/121,bN/121)
of labels r,s and SHAPES slots coded 10i+j. For ray tags 0,1 vary d in a small interval by m.
For l slots use time 1/d when (l+1)d>3N. Otherwise template gives ld<(l−2)N with linear margin.
Choose v coprime to d in [3N−d,3N) with v≤(l+1)(N−d), possible by inclusion-exclusion
with density ≥2^−ω(d) and error O(2^ω(d)), since ω(d)!≤d for distinct prime count ω.
Solve Av≡−1 mod d, take time (A+1/((l+1)N))/d. A hit w requires dJ−Aw zero or one.
One requires w>(l+1)(N−d) in v's class, impossible. Zero gives only the charged ray.

Step 16 [uses 12,14–15]. For mixed terms choose coprime d,e, solve dJ−eA=1 and take
time (A+X/N)/d with Step 13 phases from SHAPES, giving et=J−Y/N. Here T>0 suffices.
template checks that all omitted slots fail the hit tests. For tags 2–17 margins persist
on a small rectangle except identities X+Y=1 or pX−qY=h. Take e=d+L with L near
(b−a)N/121 within √N in the required residue and ∑_{prime p>3 dividing L}1/p=o(1).
Indeed for fixed K prescribe one modulo primes 5 through K by CRT. On the resulting progression
of length B≫_K√N the mean tail is ≤∑_{j>K}1/j²+O(log N)/B by counting multiples.
Minimize then let K grow. Vary d by m. Labels exclude common factors 2,3 and only o(N)
pairs are lost to other primes. Slot steps m(i+j) divide 12m.

Step 17 [uses 16]. Tags 18,19 impose the respective Step 13 lines with phases (1/3,2/3)
or reversed, so equality exclusions persist. Vary the doubled generator before doubling by m
and exclude primes of H. Inclusion-exclusion leaves Ω(N) terms by the totient hypothesis.
Each slot is a multiple of 3N plus ±1 or ±2 times this generator, so the restriction agrees.
Average each test also over units fixing 3n to replace means by orbit means. profiles checks
that prices u/v load each orbit by its size. Thus for (6,24),(12,12) under corresponding
Δ=o(N), dividing total price by gm gives exactly the respective first two Step 13 costs
as lower limits, attained by their profiles. Hence near-optimal P₀ sequences of mass γ₀+o(N)
must have both discrepancies Ω(N), by subsequence contradiction.

Step 18 [uses 7,9,17]. The four unrestricted second crossings, exact γ₁(13) and a positive
global liminf of (γ₁−γ₀)/N remain open.
