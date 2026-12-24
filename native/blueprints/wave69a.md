# Wave 69A — Two rounds at C = 3 and a seven-cycle obstruction

Step 1 [definitions]. For integer N≥2 let V=[1,3N−1]∩ℤ and take the minimal rows E(t)={v∈V : ‖vt‖<1/N}
over real t modulo one. Let P₀ consist of x≥0 with x(E)≥1 on every row, Pᵣ₊₁ its iterated CG closure
(one round from Pᵣ), γᵣ the minimum total mass on Pᵣ and τ the integer minimum. A strict row at a boundary
is contained in either adjacent cell row. Reflection permits just t=(Nh+1)/(Nv), 0≤h<v, for enumeration.
The least cyclic gap among 0,t,…,Nt gives a hit ≤N, so τ≤N. All integral covers survive every round.

Step 2 [uses 1]. A nonnegative combination of valid inequalities with normal L and bound z yields
⌈L⌉·x≥⌈z⌉ next round by nonnegativity. In particular x≥0 survives rank one iff c·x≥⌈∑λ⌉ for every
integral c≥0 and nonnegative row packing λ with loads ≤c. This includes all integer normals by LP duality.
Negative coordinates give unbounded infimum. A combination without rounding stays valid in the same round.

Step 3 [uses 2]. Exchange construction. For c integral nonnegative and a row R, seek a path from each i∈R
through vertices to a null symbol with e_null=0. On each step j→h require the rank-one inequality
(c−eⱼ+eₕ)·x≥k for the same integer k. For L total steps, summing with R yields Lc·x≥Lk+1.
Thus c·x≥k+1 in round two. In particular many capacity deletions can be certified by transferring their
deficits along paths even when a direct deletion fails. The verifier only needs the resulting aggregations.

Step 4 [uses 1–3]. In verify.py, clutter orders rows by size then lexicographically, numbered from zero.
Each PACKINGS block starts with a positive packing weight, optional base row (−1 means absent), and L.
Each of L lines gives q then row:mass pairs. Divide these masses by q and apply Step 2, rounding both
sides upward. Add the optional row. Divide by max(1,L) and round both sides upward again. For N=8,9
there is just one summand, so the last operation is exact. The weighted normals sum coordinatewise
to at most the scale in PACKINGS. Dividing the weighted bounds by that scale proves
γ₁(8)≥411/58, γ₁(9)≥6539/817 and γ₂(10..13)≥28/3,31/3,8620/781,913/76 respectively.
At N=10,11 add the row {1,2,3} to three cuts dropping one of these speeds each. At N=12,13
the outer cuts have binary normals and constant RHS 10,11 respectively. Their total weights are
862,166 and their respective scales are 781,152. In particular 166·11−152·12=2.

Step 5 [uses 2]. A reduction for arbitrary finite clutters. Test x=w/d with positive integer weights
and denominator d, row weights W≥d (some >d), tight rows T of weight d pairwise disjoint. Suppose a violation
exists. Write k=⌈∑λ⌉ and minimize the positive integer w·c−d(k−1) over violations. Each nontight multiplier
is <1, since removing a whole packed row and its capacities decreases this integer and preserves violation.
Unused capacity at any vertex is <1 by the same minimality, now dropping just one unit of capacity.

Step 6 [uses 5]. On each T subtract min_{i∈T} cᵢ copies of its incidence vector from c, subtracting the
same integer from its multiplier and from k. These disjoint reductions leave slack and violation unchanged.
Each T now has minimum capacity zero and signed multiplier −a_T≤0. With A=∑a_T, nontight masses μ,
signed loads L, S=∑μ−A and s=min(W−d) over nontight rows, we have k−1<S≤k, 0≤w·c≤dk−1 and
    ∑wᵢ(cᵢ−Lᵢ)+∑(W−d−s)μ+sA = w·c−(d+s)S < d−1−s(k−1) = δ.
Hence 1≤k≤⌈(d−1)/s⌉. Any nonnegative cover y meeting each T with equality satisfies S≤c·y, by signed aggregation.

Step 7 [uses 6]. Let F be the union of T. Write B=supp(c) minus F, and induce the nontight rows on B∪F.
Call such a row cheap when W<d+s+δ. Let U be their union outside F, P=B minus U. Noncheap mass z<1
by Step 6. The left side there is ≥δz+W(P)(1−z), giving W(P)<δ. Every positive cᵢ is at most
the induced nontight degree, since Lᵢ>cᵢ−1 and μ<1 per row. For δ=1 the cheap degree suffices
because the unused capacity at i plus z is then <1. These bounds include positive coordinates on F.

Step 8 [uses 7]. In work, visit enumerates U with weight ≤dk−1. In increasing cost order add a cheap row
enlarging U, requiring that no earlier row becomes induced and that selected indices increase. For a target
union choose the first target-contained row still adding a vertex at each stage, which meets both tests.
Append every disjoint tail P of weight <δ within budget preserving the cheap rows, requiring incidence
for each tail vertex. Intersection of three precomputed masks gives the rows induced on B∪F.
For parallel replay assign each depth-two subtree to one part by its two row indices. Only part zero
checks shallower nodes. All parts must finish.

Step 9 [uses 6–8]. Start c at one on B and zero elsewhere. For each choice of one vertex per T, cover
the remaining induced rows on B within total price k−1 including that choice. hit branches on one row
to minimize cardinality, cover repeats with current prices using cardinality as lower bound. Extend y by
ones outside B∪F at zero cost. If these trials fail, POINTS supplies scaled nonnegative covers of all rows
tight on T. Each line records k, denominator q, then numerators including unused index zero.
All are checked. Parallel integer fields compare c·numerators to (k−1)q by subtraction from that threshold
plus a high bit. Both costs fit below this bit by ∑cᵢ≤dk−1 and the field width, preventing borrows.

Step 10 [uses 9]. Such a cover excludes c. In lift any violating extension must increment a positive
coordinate of this cover in B∪F. Branch on the first such allowed coordinate, banning earlier ones,
charging its weight and enforcing Step 7 and minimum zero on each T. For a binary choice with h outside
vertices, h plus all increments so far plus ⌊remaining budget/min w⌋ <k also excludes every extension.
The replay counts unions, capacity nodes and fractional trials separately for each k. No unresolved node remains.
Thus the three POINTS vectors, with (d,s)=(12,2),(5,1),(5,1) respectively at N=10,11,12, survive rank one at mass N−1.

Step 11 [uses 4,10 and BARRIER_W68A_RANK_ONE]. HALVES gives base covers of mass ≤N−1 at N=8,9.
At N=13 use the audited rank-one survivor of mass 12. Thus the first r with γᵣ>N−1 is 1 at N=8,9
and 2 at N=10,…,13. In particular τ=N throughout. This threshold concerns the integer conclusion
from the objective. It does not assert that P₂ is integral or that γ₂=N.

Step 12 [asymptotic construction]. For M=24 or 36 put B=N/M. For k=0,…,11 choose Q in (B,B+√N]
congruent to 1+6k modulo 72 with ∑_{p|Q}1/p=o(1) over primes. For any used difference b−a>0
choose Δ in ((b−a)B,(b−a)B+√N] in each required class modulo 72 with the same estimate for primes >3.
Indeed for fixed K impose residue one at all primes from 5 to K by CRT. On this progression of length
L≫_K√N the average tail is ≤∑_{j>K}1/j²+O(log N)/L by counting multiples. Minimize and let K grow.
Use integer t in (N^(3/4),B−N^(3/4)). Trimming loses o(N) choices.

Step 13 [uses 12]. A descriptor (a,b,tag) uses d=aQ+t. For b=0 use the ray d[1,m] from SHAPES,
m=3 or 4. The check gives md<3N and either (m+1)d≥3N or md<(m−2)N with margin ≫N^(3/4).
In the first case take time 1/d. Otherwise choose v coprime to d in [3N−d,3N) with v≤(m+1)(N−d).
This interval has length ≫N^(3/4). Inclusion-exclusion gives density ≥2^(−ω(d)) and error ≤2^ω(d),
with 2^ω(d)=N^o(1) by ω(d)!≤d for the number of distinct prime factors. Choose Av≡−1 mod d.
At time (A+1/((m+1)N))/d a hit w with nearest integer j satisfies dj−Aw∈{0,1}. Value one
requires w>(m+1)(N−d) in v's class, impossible by maximality. Value zero gives exactly the ray.

Step 14 [uses 12]. For b>0 use e=d+Δ or e=bQ+t with gcd(d,e)=1. Set D=d/B, E=e/B.
For the tag's (p,q,h) take T=pD+qE, X=(Mq+hD)/T, Y=(Mp−hE)/T. Then EX+DY=M.
shape checks T>0, 0<X,Y<1, X+Y≥1. Solve dJ−eA=1 and use time (A+X/N)/d.
The signed errors at d,e are X/N,−Y/N. Every hit with nearest integer has integral coefficients
i,j in the basis (d,A),(e,J). With u=iD+jE and z=iX−jY, one has 0<u<3M and |z|<1,
excluding mixed signs. Thus 0≤i=(Yu+Ez)/M<6 and 0≤j=(Xu−Dz)/M<4.

Step 15 [uses 14]. Code 10i+j denotes speed id+je. For each omitted pair in this grid, shape proves
u≥3M or one signed error ≥1. Clearing T leaves affine tests. On (D,E)=(a+s,b+s), 0<s<1,
require nonnegative endpoint values. If either is positive, trimming dominates O(N^(−1/2)) perturbations.
If both vanish, use the E derivative since E−D>b−a, requiring positive derivative for strict tests.
Thus every template contains a row. Its slot (v,l)=(ia+jb,i+j) lies strictly in (vB,(v+l)B)
in speed units, again by trimming. All slot intervals are inside (0,3N).

Step 16 [uses 12–15]. Each transport line starts with weight w in units of 10^−7. A single continues
with a,b,tag,r,s. For a ray use six times the weight when d≡r mod 6. For a mixed row use half
the weight in each class Δ≡s−r+6k mod 72, again d≡r mod 6. Because gcd(r,s,6)=1 only primes
above three dividing Δ can spoil primitivity. They exclude o(N) choices by Step 12 and ω(Δ)=O(log N).
Each line thus contributes B times its weight plus o(N). For each k a mixed slot charges only
residue lr+j(s−r+6k) modulo 6l, at most once per speed. Ray slot i charges ir modulo 6i.

Step 17 [uses 2,12–15]. A group continues with ρ then seven descriptors. For each k take its own Q,
t≡ρ mod 6 coprime to Q and e=bQ+t. Only o(N) choices are lost. Each b−a in mixed rows is 2,3-smooth
and gcd(a+ρ,b−a,6)=1, so gcd(d,e)=1. At fixed Q,t different slots vQ+lt are distinct since
Q would divide the bounded difference of slopes. No slot occurs in more than two templates. Summing
at half weight and rounding gives x(union)≥4, of pitch four. Use half the line weight per t per k.
Slot (v,l) charges only residue v(1+6k)+lρ modulo 6l, once per speed. Group value is four times
B times its weight plus o(N). Varying Q jointly preserves all shared slots within each copy.

Step 18 [uses 16–17]. transport sums these charges on every unit bin in B units and residue modulo 72.
A boundary speed is bounded by either neighbor because all enclosing slot intervals are open. The peak
in each certificate is 119999988 in units of 1/120000000. At M=36, HEPT36 has single and group totals
251716245 and 5223792. It gives liminf γ₁/N≥30290157/40000000, with unrounded value 89999839/120000000
below 3/4 using the same multipliers. NEAR36 has totals 270590824 and 1168207, giving 68815913/90000000.
RAY36 uses only singles totaling 275832822. Hence even liminf γ₀/N≥45972137/60000000. None of these
comparisons proves a rounding gap for the all-ones objective.

Step 19 [uses 17]. For M=24, k=0, ρ=1 take the seven descriptors in separate over Q/10<t<Q/9.
Let S be the union of the J=N/12960+o(N) copies. Even for sums of up to three speeds, slopes total
at most nine and the normalized fractional intervals (l/10,l/9) are disjoint within (0,1).
Thus slot labels are ordered lexicographically, sums of up to three project exactly, and copies are disjoint.
Neither N nor 2N occurs since their ratios to Q approach integers from below. Rank one forces x(S)≥4J.

Step 20 [uses 19 and THM_W67B_FAREY_SUPPORTS]. Mark labels (22,1),(44,2),(54,3),(36,1),(40,2),(12,1),(36,2)
in cyclic order. Each minimal row inside S contains a triple ray or d,e,d+e with one of 2e,d+2e,2d,2d+e
by the 25 Farey types. Enumerating these projected patterns on the 24 labels, including equal generator
labels, separate checks that each contains two neighboring marks.

Step 21 [uses 20]. Put one outside S, half on marked speeds and zero elsewhere. Test any valid nonnegative
covering inequality normalized to RHS one of pitch ≤3, so any three positive coefficients sum to ≥1.
Six priced marked speeds already pay one. Otherwise the priced marks omit some label, and the induced
graph joining neighboring labels is bipartite. Take all outside speeds and all unpriced speeds, together
with either color class of priced marks. Both choices hit every row by Step 20. Their average cost equals
the test point's cost. Thus all such inequalities hold at cost 7J/2 on S. Rank one gains at least
N/25920−o(N) on this indicator objective.

Step 22 [uses 11,18,21]. Open. Determine γ₁(13) exactly and the sharp asymptotic ratio for total mass.
