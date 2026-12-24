# Wave 70A — The earlier jump at C = 4 and oblique blocker packings

Step 1 [definitions]. For C=3,4 and integer N≥2 take speeds 1≤v<CN. A row is an inclusion-minimal
E(t)={v : ‖vt‖<1/N} over real t modulo one. P₀ requires x≥0 and x(E)≥1 for every row.
Let Pᵣ₊₁ be its next CG closure starting from Pᵣ and γᵣ the minimum total mass on Pᵣ.
Write τ*=γ₀. Strict boundary rows lie inside both adjacent cell rows. By reflection it suffices
to check times (Nh+1)/(Nv), 0≤h<v. The smallest cyclic gap among 0,t,…,Nt gives a hit ≤N.
Hence [1,N] is an integral cover and survives every round.

Step 2 [uses 1]. For nonnegative λ on rows, let L be the loads. The first closure imposes
c·x≥⌈∑λ⌉ whenever c≥L is integral. Conversely these cuts suffice by LP duality for each integer
normal, since negative entries give unbounded infimum. This also explains upward rounding of both
coefficients and RHS after nonnegative aggregation in later rounds.

Step 3 [uses 1]. clutter orders rows by cardinality then lexicographically, indexing from zero.
BASES stores C,N and a primal basis J, dual support I and dual basis U. In either basis i≥0
sets constraint i to equality one and −j−1 sets coordinate j to zero, counting coordinates from zero.
Use the incidence matrix for J and the transpose on I for U. reconstruct performs integer elimination
and rational back substitution. lp_checks independently checks nonnegativity, every covering and
packing inequality and equality of objectives. The exact values appear in summary.md.

Step 4 [uses 2–3]. In BLOCKS a section gives C,N,round. Each block has weight w, divisor q and h lines.
Each line has multiplier u, denominator r and row:mass entries. Divide the masses by r, aggregate and
round as in Step 2. Combine these cuts with multipliers u/q and round again. Round-one blocks have
h=q=u=1. Dividing the weighted sum of bounds by maximum weighted load yields the displayed lower
bounds. At C=4 the thresholds at N=4,…,7 already follow at round one. At N=8,9 the round-two
bounds are 43/6 and 80203070/9999993. At N=2,3 round zero suffices.
In order at C=4,N=4,…,7 the first-round lower certificates give 10/3, 35/8, 26/5, 60023887/9999994.
At C=3,N=13,…,15 the first-round lower bounds are 111304281/9999995, 12, 125901877/9999974.
The round-two lower bounds at 14 and 15 are 25133316/1999999 and 40/3 respectively.

Step 5 [uses 2]. A useful discovery rule at integer target h. If x has mass ≤h and vanishes on Z,
a first-round normal equal to one outside Z except zero at j outside Z, with rounded bound h,
forces xⱼ=0. Thus repeated coefficients on Z can unlock new forced zeros in the same round.
At C=4,N=7,h=6 the search increased prices on previously forced coordinates. Step 4 certifies
the resulting bound directly by aggregation, without needing to assume any zero.

Step 6 [uses 1–2]. We give the full signed-face argument from Wave 69A for the upper tests.
POINTS uses x=w/d of mass N−1 with strictly positive integer weights. Tight rows T of weight d
are disjoint. All others have weight ≥d+1. Suppose some cut violates x. With k=⌈∑λ⌉ minimize
the positive integer w·c−d(k−1) over violations. Unused capacity is <1 per coordinate by deletion.
Every nontight multiplier is <1 by subtracting one row and its capacities.

Step 7 [uses 6]. On each tight row subtract its minimum capacity from its multiplier, all its
capacities and k. The new tight multipliers are nonpositive, say −aᵣ. Write F for their vertex union,
μ for the other multipliers, W for row weights, S=∑μ−∑aᵣ, L for signed loads. Then k−1<S≤k,
w·c≤dk−1, and
    w·(c−L)+∑(W−d−1)μ+∑aᵣ = w·c−(d+1)S < d−k = δ.
Thus k≤d−1. Every nonnegative cover y tight on T has c·y≥S. The search includes k=1.

Step 8 [uses 7]. For B=supp(c) outside F, induce rows on B∪F. Let U be the outside union of induced
cheap nontight rows W<d+1+δ. Noncheap mass z<1 and Step 7 bounds δz+W(B minus U)(1−z)<δ.
Hence the tail has weight <δ. Every positive capacity is at most the induced nontight degree
since Lᵢ>cᵢ−1. At δ=1 use just cheap degree since unused capacity at i plus z is <1.

Step 9 [uses 7–8]. In work, visit generates each cheap union of cost ≤dk−1 by adding a row that
enlarges it and is first among newly induced rows. For any target, always choose its first contained
row still adding a vertex. This gives increasing indices and satisfies both tests. Append every
possible tail preserving the cheap rows, requiring incidence of its vertices. Lookup tables intersect
three masks to compute induced rows. Depth-two subtrees are partitioned by their first two indices.
Shallower nodes are tested by part zero.

Step 10 [uses 9]. Start with unit capacities on B and zero elsewhere. Choose one member per tight
row and cover remaining induced rows outside F. hit branches on a remaining row to minimize
cardinality and cover uses current prices with this lower bound. Extend by ones off B∪F.
If there is no such cover costing ≤k−1, use the checked rational covers in POINTS. Each line gives
k, denominator and numerators with dummy zero index. Costs are packed in separate binary fields.
The width gives each cost and comparison threshold less than the guard bit since ∑cᵢ<dk.
Subtracting from the guarded thresholds thus compares every price without inter-field borrowing.

Step 11 [uses 10]. A cover of price ≤k−1 excludes current c. Any violating extension must raise
a positive coordinate of that cover. lift branches on the first such allowed increase, forbidding
earlier ones and enforcing Step 8, the remaining budget and a zero on each tight row.
For a binary cover the outside cardinality plus all increments so far plus remaining budget
divided by minimum weight bounds the final price from above. All searches close. Thus at C=4
the first crossing of N−1 occurs in round two at N=8,9. At C=3 one has γ₁(14)≤13 and γ₁(15)≤14.

Step 12 [C=3]. Oblique transport. Put B=N/36. Descriptors (a,b,tag,u,v) prescribe generators
d=A+ut and e=H+vt, with A=aB+O(√N), H=bB+O(√N) integers. Use integer N^(3/4)<t<B−N^(3/4).
A code 10i+j in SHAPES denotes a slot id+je with label (w,l)=(ia+jb,iu+jv). A negative l
traverses the bins in reverse order. All used slots lie strictly between wB and (w+l)B by trimming.
The verifier checks both endpoints in [0,108] in B units and |l| dividing 12.

Step 13 [uses 12]. For b=0 use just d. For the designated m=3 or 4 we have md<3N and either
(m+1)d≥3N or md<(m−2)N by a margin ≫N^(3/4). The first case gives the ray at time 1/d.
Otherwise choose z coprime to d in [3N−d,3N) with z≤(m+1)(N−d). The available length is ≫N^(3/4)
when d≫N^(3/4), as here. Inclusion-exclusion gives density ≥2^(−ω(d)) and error ≤2^ω(d),
where the distinct prime count satisfies ω(d)!≤d. Take Rz≡−1 mod d and time (R+1/((m+1)N))/d.
For a hit h with nearest integer J, dJ−Rh can only be zero or one. One requires h>(m+1)(N−d)
in z's class, impossible. Zero gives just the ray.

Step 14 [uses 12]. For b>0 require gcd(d,e)=1. Write D=d/B,E=e/B. The tag gives p,q,h.
Set T=pD+qE, X=(36q+hD)/T, Y=(36p−hE)/T. shape checks 0<D<36, D<E<108, T>0,
0<X,Y<1, X+Y≥1. Then EX+DY=36. Solve dJ−eR=1 and use time (R+X/N)/d.
Every hit and nearest integer have integer coefficients i,j in the basis (d,R),(e,J). For
s=iD+jE and z=iX−jY one has 0<s<108 and |z|<1. Mixed signs are impossible. Consequently
0≤i=(Ys+Ez)/36<6, 0≤j=(Xs−Dz)/36<4. For each nonzero omitted pair, shape proves
s≥108 or |z|≥1. Thus each template contains a row.

Step 15 [uses 14]. After clearing T the tests are affine on (a+ut/B,b+vt/B).
Nonnegative endpoints with at least one positive give a margin dominating the perturbations.
When both vanish require an identity for weak tests and disallow strict tests, except for u=v=1.
There impose H−A>(b−a)B and check the E derivative, requiring positivity for strict tests.

Step 16 [uses 12–15]. Single columns in BEST give weight, a,b,tag, optional u,v (default 1,1),
then residues r,s. Take one unit of weight per trimmed ray d≡r mod 6. For mixed columns take
t≡0 mod 6. For every pair of lifts of r,s to classes modulo 72 choose A,H in those classes
with ∑1/p=o(1) over primes p>3 dividing uH−vA. This determinant is nonzero for large N.
Indeed choose A in aB+[0,√N] and H in bB+[2√N,3√N] to ensure Step 15. For fixed K impose determinant
one modulo primes from 5 to K by CRT since gcd(u,v)=1. For larger primes (K>|u|), varying H
along the resulting progression of length L≫_K√N bounds the average tail by
∑_{j>K}1/j²+O(log N)/L. Minimize then let K grow. Since gcd(r,s,6)=1, any common prime
divides the determinant and is >3. Each forbids one t class, losing o(N) choices altogether.

Step 17 [uses 16]. Take weight 1/144 per lift and t. Every column gives B/6+o(N) total weight.
A slot charges a speed at most once per lift, only in class iA+jH modulo 6|l|.
For g=gcd(i,j), uniform lifts fill each class over ir+js modulo 6g with frequency g/|l|,
since |l| divides 12 and g divides l. Rays give the same formula with j=0,u=1.

Step 18 [uses 12–15]. Group lines give weight, ρ and three descriptors. For k=0,…,11 choose Q
in (B,B+√N] congruent to 1+6k modulo 72 with ∑_{p|Q}1/p=o(1) over primes as in Step 16.
Use A=aQ,H=bQ and t≡ρ mod 6 coprime to Q. For mixed descriptors |ub−va| is 2,3-smooth,
gcd(u,v)=1 and gcd(a+uρ,b+vρ,6)=1. Common primes must divide Q and then t, impossible.
Distinct labels wQ+lt cannot coincide since Q would divide a bounded nonzero slope difference.
No slot occurs in all three rows. Half aggregation gives x(union)≥2 at rank one.
Use weight 1/12 per k,t. Each union slot charges only class w(1+6k)+lρ modulo 6|l|.

Step 19 [uses 17–18]. Use loads in twelfths over 108 bins and residues modulo 72. At boundaries
either neighbor bounds actual load by strict slot containment. With weights in units of 10^−8,
transport checks peak 1200000000 and single and group totals 15712649373 and 449147469.
Thus liminf γ₁/N≥1845660479/2400000000. Without rounding these multipliers give 10924247051/14400000000.

Step 20 [uses 17–19]. Split all 19 groups back into three individually priced templates each,
keeping their Step 18 charges. Retain the 716 singles and add the 717 RAY36 descriptors from Wave 69A.
For these 1490 columns maximize total weight divided by 216 with every load ≤12 in twelfths.
Here 216=36·6 from B/6 choices per unit. A constituent in a split group keeps the common
progressions, charges its own slots once each and gets RHS one. Repeated columns are allowed.
comparison checks AMPLITUDES scaled by 10^10 and PRICES at the same scale paying ≥1 on each column.
The optimum lies in [553452170987/720000000000,138363043157/180000000000]. The lower endpoint
bounds liminf γ₀/N from below. Even unrestricted reweighting in this dictionary falls short of
Step 19. This finite comparison gives no upper bound on γ₀ itself.

Step 21 [uses 4,11,20]. Open. Determine γ₁(13) at C=3 and the first crossing at N=14,15.
Does the total-mass separation extend beyond the specified dictionary?
