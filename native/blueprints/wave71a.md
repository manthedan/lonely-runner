# Wave 71A — Boundary arithmetic and recursive exchanges

Step 1 [definitions]. For integers N≥2 and C=3,4 use speeds 1≤v<CN. A row is a minimal E(t)={v : ‖vt‖<1/N}
over times modulo one. P₀ requires x≥0 and x(E)≥1 for each row. Pᵣ₊₁ is the CG closure of Pᵣ and γᵣ its minimum
total mass. Strict rows at cell boundaries are contained in both adjacent cell rows, so by reflection enumerate
t=(Nh+1)/(Nv), 0≤h<v. The least gap among 0,t,…,Nt gives a hit ≤N. Thus [1,N] is a surviving integral cover.

Step 2 [uses 1]. For C=3 partition speeds by t=⌊6v/N⌋ and r=v mod 6. A profile y assigns one nonnegative
value per class, index 6t+r. Put D(x)=min_y ‖x−y‖₁. Each class has N/36+O(1) speeds. We use three regimes
in order 0,1,2. Regime 0 means φ(N)/N→0 for Euler's totient. Regimes 1,2 have φ(N)/N bounded below
by a positive constant with N odd, even respectively. Every infinite sequence has a subsequence in one regime.

Step 3 [uses 2]. PROFILES lists denominators 9,24,81 and 108 numerators in each case. Replace the weights by one
at every grid speed 6v/N integral. In case 0 also do this at all v coprime to N. We prove these are covers.
Cases 1,2 actually work for every N of their parity. Their costs are 343N/432+O(1) and 773N/972+O(1).
Case 0 costs at most 253N/324+3φ(N)+O(1). In particular limsup γ₀/N≤773/972.

Step 4 [uses 1,3]. Here is the Farey reduction of Wave 67B. At a boundary let d be the least hit, d<N after
the grid exception. Reflect so dt=A+x with 0≤x<1/N. Minimality gives gcd(A,d)=1. If x=0 all hits are
multiples of d. Otherwise before the first negative error all hits are positive (a zero gives a negative error
at the difference with d). Repeated subtraction of d shows they are consecutive multiples with errors jx.
If there is no negative hit, write m for the ray length. When (m+1)d<3N, 1/((m+1)N)≤x<1/(mN).

Step 5 [uses 4]. In that last case m≤2 is impossible. The interval ((1−d/N)/x,(1+d/N)/x) starts at most
at 3N−3d and has length >2d. It contains v<3N with Av≡−1 mod d, a hit with nearest J satisfying dJ−Av=1,
contradicting the ray description. For m≥3 the last v<3N in that class has vx<1 so v≤(m+1)(N−d)
or it gives a negative hit. Thus 3N−d≤(m+1)(N−d). Including truncation by speed, it suffices to price
ray lengths 3,4,5,4,3 on consecutive intervals with endpoints 0,1/3,1/2,3/5,3/4,1 for d/N.
At d/N=3/5 the four charged slots have 6id/N=18i/5 for 1≤i≤4, all nonintegral, so their bins
match the checked open piece immediately to the right. Other internal endpoints already meet the grid. upper splits at all slot grid crossings.

Step 6 [uses 4]. Otherwise write et=J−y for the first negative hit. We have x+y≥1/N by considering e−d.
The positive integer dJ−eA=ex+dy is one. Otherwise the half-open fundamental parallelogram of (d,A),(e,J)
has a nonzero lattice point by its index. Both coefficients are positive by primitivity (a divisor of e,J
would give an earlier negative hit). Taking the complement if necessary gives speed ≤(d+e)/2<e and error
strictly between −y and x, impossible. Put D=d/N, E=e/N, X=Nx, Y=Ny. Thus EX+DY=1 and gcd(d,e)=1.

Step 7 [uses 6]. In this basis a hit has s=iD+jE in (0,3) and |z|=|iX−jY|<1. Mixed signs cost ≥1.
Hence 0≤i=Ys+Ez<6 and 0≤j=Xs−Dz<4. For the boundary speed equality |z|=1 allows also (−1,1).
For each such pair (p,q) and h=±1 put T=pD+qE, X=(q+hD)/T, Y=(p−hE)/T.
cells checks 0<D≤1, D<E<3, 0<T<3, 0<X,Y<1, X+Y≥1, then every hit, by affine tests after clearing T.

Step 8 [uses 3,5,7]. split works on relative interiors, starting with the trapezoid and its D=1 edge.
A line with both signs cuts out two sides and a separate equality face. Homogeneous intersection points
weight each endpoint by the absolute line value at the other. Otherwise the sign is constant inside.
priced_cells splits further at every slot grid crossing, excluding grid hits. Among 1297 patterns, if
the slots beyond d,e are 2e,d+e or 2d,d+e, the code verifies d+2e=3N or 2d+e=3N respectively.
Since gcd(d,e)=1, we have gcd(d,N)=1 on 2d+e=3N and gcd(e,N)=1 on d+2e=3N.
Pricing that one generator at one pays the row. Case 0 may skip these patterns and cases 1,2 use the identity mod 6.
upper checks all remaining residues with gcd(d,e,6)=1. This proves Step 3.

Step 9 [uses 2,6–7]. We now bound all covers of bounded normalized mass with D(x)=o(N). Their nearest
profiles are bounded, and any inequality on a bounded list of classes that occurs in Ω(N) copies of bounded
vertex multiplicity holds on the profile up to o(1), by averaging. The same holds with Ω(N²) copies of
multiplicity O(N). A slot list may contain a row, since the extra nonnegative weights only strengthen payment.

Step 10 [uses 9]. A single descriptor (a,b,tag,r,s) requests generators near (aN/M,bN/M) with residues r,s
mod 6. Take M=61 in PROFILES and 31 in GAPS. Code 10i+j denotes id+je. For tag 0 or 1 use just d and
the indicated m-term ray. template checks md<3N and either (m+1)d>3N or md<(m−2)N with linear margins.
Use time 1/d in the former case. Otherwise choose v coprime to d in [3N−d,3N) with v≤(m+1)(N−d).
The available length is Ω(N). Inclusion-exclusion gives density ≥2^−ω(d) and error ≤2^ω(d), with ω(d)!≤d
for the distinct prime count. Solve Av≡−1 mod d and use time (A+1/((m+1)N))/d. For a hit w with nearest J,
dJ−Aw is zero or one. One requires w>(m+1)(N−d) in v's class, impossible. Zero gives just the ray.

Step 11 [uses 7,9]. For mixed descriptors choose coprime d,e, solve dJ−eA=1 and take time (A+X/N)/d.
template checks the phases from SHAPES and excludes every omitted slot by Step 7. For tags below 18
all needed margins are strict except identities X+Y=1 or pX−qY=h. Hence a fixed open rectangle works
with all charged slots off grid. In the prescribed classes the fraction lost to common primes ≥5 is at most
∑_{j≥5}1/j²+o(1)<1 by counting multiples through 3N. This gives the second averaging test of Step 9.

Step 12 [uses 9,11]. Tags 18,19 use respectively 2d+e=3N and d+2e=3N, only in cases 1,2. Here (X,Y)
is (1/3,2/3) or its reversal. Equalities used in exclusions persist along the line. Vary d or e respectively
over a fixed small interval in normalized units. Its class fixes the other by the parity test. It avoids
common factors 2,3 by the checked residues. Avoiding primes above three dividing N gives Ω(N) choices
by the totient hypothesis and inclusion-exclusion with error O(2^ω(N)). All charged slots have nonzero
slope along this line (d,e,d+e and the doubled free generator). Thus the first averaging test applies.

Step 13 [uses 9–11]. A GAPS group (r,data,p,σ) uses three tuples (a,b,tag,u,v) and d=aQ+ut, e=bQ+vt.
Choose Q=N/36+O(√N), Q≡σ mod 6, with ∑_{prime l|Q}1/l=o(1). Indeed for fixed K prescribe residue one
at primes from 5 through K by CRT. On the resulting progression of length L≫_K√N the average remaining
sum is ≤∑_{j>K}1/j²+O(log N)/L by counting multiples. Minimize and let K grow. Use t≡σr mod 6 coprime
to Q with t/Q near p/60. A fixed sufficiently small interval retains Ω(N) choices and all strict margins.
In mixed tuples |ub−va| is 2,3-smooth and gcd(u,v)=1. A common prime above three must divide Q and t,
impossible. The residues exclude 2,3. triangle checks these tests and the shapes at the central ratios.

Step 14 [uses 13]. Slot labels (w,l)=(ia+jb,iu+jv) mean wQ+lt. Slopes are nonzero and distinct labels
cannot coincide since Q would divide a bounded nonzero slope difference. No label occurs in all three lists.
Half aggregation and rounding forces union mass ≥2 at rank one, with bounded vertex multiplicity over t.

Step 15 [uses 3,8–14]. prices divides the final two fields of each entry to get its multiplier. Double it
for GAPS singles. It checks class loads ≤1. Divide total weighted RHS by 36 to convert to normalized mass.
PROFILES gives exactly the three costs 253/324,343/432,773/972. Hence these are sharp for D(x)=o(N)
at rank zero in the respective regimes. GAPS gives rank-one liminf bounds 127/162,229/288,4090/5139,
each strictly higher. Consequently liminf inf_{x∈P₁}(‖x‖₁−γ₀+D(x))/N>0. Otherwise both nonnegative terms
are sublinear along a subsequence in one regime, contradicting the bounds. The unrestricted gap remains open.

Step 16 [uses 1]. A finite proof may ignore previously forced zeros Z. Every derived inequality has an
extension of the same rank with integral nonnegative coefficients on Z by carrying these loads and rounding
them upward. A leaf prices rows in size then lexicographic order from zero. Divide the index:mass entries
by the first integer. Loads on live vertices fit the stated integer normal and the sum exceeds RHS minus one.

Step 17 [uses 16]. At an internal node with normal c and target h each edge i→j proves (c−eᵢ+eⱼ)·x≥h−1
one round earlier, e₀=0. For each live member of a row choose a path to zero. Summing all edges along
the paths and adding the row gives Lc·x≥L(h−1)+1 on live vertices for total length L. Divide and round.
If no row member is live the row already contradicts the face. For mass ≤N−1, a proof for the ones normal
minus eᵢ at h=N−1 forces another zero. TREES ends with a leaf for total mass N. At (C,N)=(4,10),(4,11),
(4,12),(3,14),(3,15) the zero counts are 19,24,24,20,11 and the round bounds are 2,3,3,3,3.

Step 18 [uses 1]. For C=4 test POINTS x=w/6 of mass N−1. By LP duality a rank-one violation has integer
capacities c≥0 and row packing of mass >k−1 with w·c<6k. Negative normals are unbounded below.
Minimize the positive integer w·c−6(k−1). Unused capacity is <1 and each nontight multiplier <1 by deletion.
Tight rows are disjoint. On each subtract its minimum capacity from all its capacities, its multiplier and k.
Its signed multiplier is now −a≤0. With S=∑μ−∑a for remaining masses μ, signed loads L and row weights W,
    w·(c−L)+∑(W−7)μ+∑a = w·c−7S < 6−k = δ.
Thus 1≤k≤5. At least k+1 nontight rows are active. Otherwise exactly k are needed, ∑(1−μ)+∑a<1,
and integral capacities pay their full incidence degrees, contradicting the budget.

Step 19 [uses 18]. Outside the tight union F write B=supp(c) minus F. Induce nontight rows on B∪F.
Call W<7+δ cheap and take their outside union U. Noncheap mass z satisfies δz+W(B minus U)(1−z)<δ
by Step 18, so the tail weighs <δ. Capacities are at most induced degrees since Lᵢ>cᵢ−1. At δ=1
cheap degree suffices because unused capacity plus z is <1. visit adds cheap rows enlarging U in increasing
order, requiring the chosen row first among newly induced ones. For any target choose the first contained row
still enlarging at each step. Four tables intersect induced masks and sum outside costs p in five-bit fields.
The high bits of 16+min(b,14)−p and p+15 test 1≤p≤budget b since p≤14. Append all incident tails preserving
cheap rows within budget. Depth-two branches are partitioned by their indices, earlier nodes tested by part zero.

Step 20 [uses 18–19]. Start at unit prices on B and zero elsewhere. lift chooses one vertex per tight row
and covers remaining induced rows outside F within total price k−1. hit and cover branch on a remaining row,
first minimizing cardinality then using it as a price lower bound. Extend by ones outside B∪F. This excludes
c by signed aggregation. A violating extension must raise a selected price. Branch on its first such increase,
banning earlier options, enforcing degrees, budget and one zero per tight row. Outside cardinality plus all
increments so far plus remaining budget divided by minimum weight bounds final price. All searches close.

Step 21 [uses 17,20]. The first crossing of N−1 is round two at C=4,N=10. At C=4,N=11,12 and C=3,N=14,15
it is two or three, using the audited THM_W70A_C4_TRANSITION for the two C=3 survivors. Decide which.
