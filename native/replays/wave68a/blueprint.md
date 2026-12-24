# Wave 68A — The first closure at C=3

Step 1 [definitions]. For integer N≥2, on speeds 1≤v<3N take the minimal rows among
E(t)={v : ‖vt‖<1/N}, t real modulo one. Let P consist of x≥0 meeting each row with mass ≥1.
Write γ(N) for minimum total mass in its first Chvátal–Gomory closure. At any boundary the strict row
is contained in either adjacent cell row. Reflection thus permits just t=(hN+1)/(Nv), 0≤h<v
for enumeration in clutter. The shortest gap among 0,t,…,Nt shows that [1,N] hits all rows.

Step 2 [uses 1]. For any row system and nonnegative integral capacities c, pack nonnegative row masses λ
with loads Lᵢ=∑{λᵣ : i∈r}≤cᵢ. A point x≥0 survives rank one iff c·x≥ceil(∑λ) for every such pair.
Indeed the unused capacity is supplied by nonnegativity. Conversely these are all rounded aggregations,
also by LP duality for arbitrary integral normals (negative entries have unbounded infimum).

Step 3 [uses 1–2]. In small, scale the dual by 2,2,5,6,144,86 respectively at N=2,…,7. Each tuple gives
a positive weight, divisor and zero-based row indices in size-lexicographic order. Divide the row sum
(counting repetitions) by the divisor, rounding both coefficients and RHS up. All loads fit. The resulting bounds are
3/2, 5/2, 16/5, 25/6, 361/72, 517/86. For N=2,3,4 only base rows were used, so rounding their aggregate
with the all-ones normal gives γ(N)=N. For N=5,6,7 these certificates give γ(N)>N−1.

Step 4 [uses 1–2]. Now N=13. Set x=w/6 for the following weights in speed order.
    2 3 2 3 2 3 2 2 2 3 2 2 2 2 1 2 1 2 2 3 1 3 2 3 2 4 1 1 1 1 1 1 2 1 1 2 1 1
They sum to 72. Among 195 rows the pair {13,26} has weight six. Keep all other rows and add
the union minus the pair of any two rows meeting opposite ends. Discard added rows containing
a strictly smaller row. The verifier checks minimum weight seven in this new system.

Step 5 [uses 4]. It suffices to survive rank one for the new system. In any old packing name the pair
ends p,q so m=cₚ≤c_q. Write z for pair mass, u,v for remaining masses through p,q respectively.
No other row contains both. Put t=max(0,v−(c_q−m)). Both u,t≤m−z. Match min(u,t) between
the two sides, splitting masses freely, replacing matched portions by their added unions or smaller rows.
Drop z, all unmatched p mass and t−min(u,t) unmatched q mass. This respects c minus m copies of
the pair vector and loses z+max(u,t)≤m in total. The removed capacities cost exactly m at x,
so the new rounded bound implies the old one.

Step 6 [uses 2,4–5]. Assume a violation in the new system minimizing ∑cᵢ. Put k=ceil(∑λ).
Then cᵢ=ceil Lᵢ and each λᵣ<1, since subtracting a whole row costs at least one at x.
Writing W(r)=∑{wᵢ : i∈r}, we have w·c≤6k−1 and
    ∑wᵢ(cᵢ−Lᵢ)+∑(W(r)−7)λᵣ = w·c−7∑λ < 6−k = δ.
Thus k≤5 and k≥2 since a positive row requires weight seven. Every supported i belongs
to at least cᵢ induced rows, since Lᵢ>cᵢ−1 and all row masses are below one.

Step 7 [uses 6]. Call rows with W<7+δ cheap. Let U be the union of cheap rows inside supp c,
and T the rest of that support. Noncheap mass μ is below one. The left side in Step 6 is at least
δμ+W(T)(1−μ), hence W(T)<δ. At k=5 each i even belongs to at least cᵢ induced cheap rows,
since its unused capacity plus μ is below one. This reduces unrestricted normals to a search
over cheap unions, short tails and multiplicities.

Step 8 [uses 7]. In finite, visit builds every possible U within budget 6k−1. At each node add a cheap row
enlarging the union, requiring its index to be the first newly contained cheap row and larger than prior choices.
For any target union choose the first contained target row still adding a vertex. This produces exactly that path.
Three lookup tables on 13 bits give the induced rows and each cheap row's outside weight d.
In a five-bit field d≤10, the high bits of 16+min(b,14)−d and d+15 jointly test 1≤d≤b
for remaining budget b, without inter-field carries. Append each disjoint tail of weight <δ, including empty,
keeping the cheap induced rows unchanged and requiring each tail vertex to lie in an induced row.

Step 9 [uses 6–8]. Start capacities at one on this support. A transversal h of induced rows of current
cost ≤k−1 rules out the current vector by weak duality. Every violating extension must increment some i in h.
In lift branch on the first such i, forbidding earlier choices later, charging wᵢ and enforcing the degree
bounds of Steps 6–7 on the increased capacity. Initially b<k−|h| also suffices to prune.
hit minimizes cardinality by branching on a vertex of the first remaining row and deleting hit rows.
cover repeats this with capacities as prices, using cardinality as a lower bound. The only nodes without
an affordable transversal have b=0 and k=5. At each, RESIDUAL supplies a nonnegative fractional cover
of induced rows of capacity cost ≤4, checked by integer scaling. Thus no violation remains.

Step 10 [uses 9 and THM_W67B_FAREY_SUPPORTS for τ]. At k=2,3,4,5 the cheap row counts are
216,164,115,52, and union counts including empty are 718,57326,1843671,2098225.
The capacity node counts are 785, 77056, 3371442, 6256928 with 19 fractional leaves in the last search.
The first closure therefore has γ(13)≤12, whereas τ=13 by the audited support result and Step 1.
Even arbitrary rank-one cuts cannot force the integer target here.

Step 11 [uses 1–2]. For the asymptotic lower bound put B=N/16. Use integer Q in (B,B+√N] congruent
to 1 modulo 36 with ∑{1/p : prime p divides Q}=o(1). Likewise choose positive integer differences Δ in
((b−a)B,(b−a)B+√N] in prescribed classes modulo 72 with reciprocal sum o(1) over primes >3 dividing Δ.
Indeed for fixed K≥5 impose residue 1 at primes 5 through K by CRT. On that fixed progression of length
M≫_K √N the average contribution above K is at most ∑_{n>K}1/n² + O(log N)/M by counting multiples.
Take minima and then let K grow. Use integer t with N^(3/4)<t<Q−N^(3/4) throughout.

Step 12 [uses 11]. Each descriptor (a,b,tag) in verify.py denotes d=aQ+t and, when b>0,
e=d+Δ or e=bQ+t. The tag lists pairs ij representing id+je. For b=0 use the ray d[1,m],
m=3 or 4. We have md<3N and either (m+1)d≥3N (take time 1/d) or md<(m−2)N
with margin ≫N^(3/4). In the latter case choose v coprime to d in [3N−d,3N) with v≤(m+1)(N−d).
The interval has length ≫N^(3/4). Inclusion-exclusion counts coprimes with density ≥2^(−ω(d))
and error ≤2^ω(d), where ω counts distinct prime factors and ω(d)!≤d gives 2^ω(d)=N^o(1).
Choose A with Av≡−1 mod d and time (A+1/((m+1)N))/d. For a hit w with nearest integer j,
dj−Aw can only be 0 or 1. The latter requires w>(m+1)(N−d) in v's class, impossible.
The former gives the ray.

Step 13 [uses 11–12]. For mixed descriptors require gcd(d,e)=1. Write D=d/B,E=e/B and use
the tag's (p,q,h) to set T=pD+qE, X=(16q+hD)/T, Y=(16p−hE)/T. Check T>0, 0<X,Y<1,
X+Y≥1. Then EX+DY=16. Solve dJ−eA=1 and use time (A+X/N)/d so the errors at d,e are X/N,−Y/N.
Every hit and nearest integer are an integral combination of (d,A),(e,J). The coefficients i,j satisfy
0<u=iD+jE<48 and |z|=|iX−jY|<1, excluding mixed signs. Then i=(Yu+Ez)/16<6, j=(Xu−Dz)/16<4.
For each omitted pair in this grid shape checks u≥48 or one signed error ≥1 after clearing T.

Step 14 [uses 13]. All tests are affine. On (D,E)=(a+s,b+s), 0<s<1, both endpoint values must be
nonnegative. If either is positive the actual margin dominates O(N^(−1/2)) perturbations by trimming t.
If both vanish, use the E derivative since E−D>b−a in both constructions, requiring positive derivative
for strict tests. This certifies containment of an actual row in every listed template.

Step 15 [uses 11–14]. In SINGLES divide weights by 10^6. A ray uses this weight for each t. A mixed
template prescribes d,e residues r,s modulo 6 with gcd(r,s,6)=1. For each of twelve Δ classes
s−r+6k modulo 72 use half the weight per t with d≡r mod 6, deleting noncoprime pairs.
Only o(N) are lost since common primes >3 divide Δ. Each template contributes its weight times B+o(N).
For u=ia+jb, l=i+j the speed lies in (uQ,(u+l)Q) by trimming. A ray charges only multiples of i.
A mixed slot charges only ir+js modulo 6g for g=gcd(i,j), at most 6g/l times its weight there.
Indeed each Δ gives one residue modulo 6l and at most one t per speed. Exactly 12g/l classes
give each allowed residue, checked directly.

Step 16 [uses 11–15]. Each CYCLES entry takes t≡ρ modulo 6, gcd(t,Q)=1, and e=bQ+t in mixed rows.
All b−a there are 2,3-smooth and gcd(a+ρ,b−a,6)=1, ensuring coprimality. Slot (u,l) means uQ+lt.
The five sets of slots intersect in a five-cycle. Distinct slots give distinct speeds for large N since
Q divides (l−l')t at a collision. Half the five rows and upward rounding give pitch three on the union.
Use six times the scaled weight for each such t. Each union slot charges only residue u+lρ modulo 6l.
There are B/6+o(N) retained times per entry.

Step 17 [uses 15–16]. packing checks every unit bin (vQ,(v+1)Q) and residue modulo 36, including both
neighbors in the bounds at bin boundaries. The actual speed at a boundary is charged by either neighbor
since all enclosing slot intervals are open. Peak scaled load is 999999. Total scaled single and cycle
weights are 11768095 and 79992. Hence liminf γ(N)/N≥(11768095+3·79992)/(16·10^6)=12008071/16000000.
Replacing three by 5/2 in this packing falls below 3/4. This is a comparison for these multipliers only.

Step 18 [uses 16]. A linear separation on a common objective. In the last cycle retain t≡2 modulo 6
coprime to Q in (Q/100,Q/90). There are M=N/86400+o(N) copies. Let S be their combined union.
Project each speed uQ+lt to the label (u,l). Labels have 1≤l≤3, and even for sums of up to three
speeds the fractional intervals (l/100,l/90), 1≤l≤9, are disjoint within the unit interval.
Thus labels are ordered lexicographically, addition of up to three projects exactly, and different
copies are disjoint. S avoids N and 2N since N/Q→16 from below. Rank one forces x(S)≥3M.

Step 19 [uses 18 and THM_W67B_FAREY_SUPPORTS]. Mark the five labels (14,1),(28,2),(23,1),(30,2),(15,1)
in cyclic order. Every minimal row inside S contains either a triple ray, that ray plus a second generator,
or d,e,d+e and one of 2e,d+2e,2d,2d+e by the 25 shapes. In separation enumerate these subpatterns
on the 15 labels, allowing equal labels for different generators. Each contained pattern includes at least
three distinct marks or a neighboring pair. Thus every such row contains a neighboring pair of marks
(any three vertices of a five-cycle contain an edge).

Step 20 [uses 19 and BARRIER_W67B_PITCH_TWO]. Put one outside S, half at each marked speed and zero
elsewhere. Rows pass. For any family with union U and intersection I we need x(U)+x(I)≥2.
If some outside point occurs, it either lies in I or some row avoids it, enough in either case.
Inside S, four marked speeds suffice. With two, both are common. With three and none common,
each pair must occur without the third, forcing a triangle of neighboring labels. This is impossible.
Hence all pitch-two inequalities hold at x(S)=5M/2. The gap for this indicator objective is at least
N/172800−o(N). It need not equal the gap for the all-ones objective.

Step 21 [uses 10,17,20]. Open. Determine γ(13) exactly, whether rank two forces mass above 12, and the sharp
asymptotic first-closure ratio. No universal integral or stability conclusion follows.
