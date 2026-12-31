# A residue graph for omitted odd labels and a strict obstruction at equality

Sprint 3, written against commit fd415a45.
Self-contained proof with finite controls only. The prime-family question comes from sprint3_joint.

**Step 1 [setting].** Let n→∞, H=⌊9n/4⌋ and V⊆[1,H] integral. Write S=[1,n]∖V, A=S∩[1,n/2], B=S∖A.
Use P₂ at a/q for n<q≤2n and S₁ at (a+1/n)/q through n, always 0≤a<q, gcd(a,q)=1. A row lists all v∈[1,H]
with ‖vt‖<1/n. A miss avoids V. Write p for the measure of times with every distance strictly >1/n.
For w=1 let G_w=∅. For w=5/6 let G_w=G={v∈(n,2n] with odd 2-adic valuation ≥3}. Set Z_w=(V∩(n,H])∖G_w.
For a packing discard rows meeting [1,n]∖S or G_w, and keep their high parts in (n,H]. Denote maximum disjoint packing,
fractional and integral hitting costs by ν_w≤τ*_w≤τ_w. Thus labels treated as free cover rows at zero cost.
Upper omissions impose no separate forced labels in this packing definition. Step 10 charges doubles for actual lists.

**Step 2 [graph].** Fix an odd m≥3 and D=−D⊆ℤ/m. On two copies of ℤ/m put edges (a,b) if
    b−a∈D,    gcd(a,b,m)=1.
Let μ_w be minimum vertex cover cost with weights w on the even (left) copy and 1 on the odd (right) copy.
Call S rich for D if for every k≥1, every odd r mod 2ᵏm with r mod m∈D, and every fixed small η>0, there are Ω(n)
holes x≡r in ((1/2−η)n,n/2] with Σ_{primes l|x, l∤m}1/l<η. Richness is only a lower-support condition.
It holds if some fixed left neighborhood of n/2 contains, up to o(n) exceptions, all these odd classes.
Indeed exclude all additional primes ≤P by CRT. In the remaining progression union the limiting mean tail is
Σ_{l>P,l∤m}1/l²≤1/P by CRT and counting multiples for the summable tail. Use P>2/η and Markov.

**Step 3 [conclusions, uses 4–15].** For rich S, ν_w≥nμ_w/(2m)−o(n) by S₁ alone. If all holes are low odd
with residues in D then τ_w≤nμ_w/(2m)+o(n), even without richness. With both conditions these give the sharp
packing, fractional and integral limits for P₂+S₁. With arbitrary further holes, richness still implies
|Z_w|≥nμ_w/(2m)−o(n) for o(n²) S₁ misses or p=o(1). No size or doubling assumption is needed here.
For actual lists of size ≤n+o(n), Steps 10–15 give a uniform obstruction when μ_{5/6}/m is near or above 2/3,
and independently exclude a single-hole equality regime at φ(x)/x=4/5. The latter does not need richness.

**Step 4 [upper bound, uses 1–2].** Select high labels in (n,2n] of each parity in the corresponding cover residues,
skipping free labels. This costs nμ_w/(2m)+o(n), since G has density Σ_{j odd≥3}2^{−j−1}=1/12 in each odd-modulus
class relative to that class. Truncate the sum and bound the tail by multiples of the next power of two.
For P₂ use x=min(a⁻¹ mod q,−a⁻¹ mod q)≤n. If the row survives then x is a low odd hole. The blocker q−x is >n
since q>n and no upper holes exist. Thus q−x,q form an edge after orienting by parity, by symmetry and coprimality.
For S₁ take n−q<x≤n with ax≡−1 mod q. Then x hits, so it is a low odd hole. Put h=x+q. Both h and h+x hit,
as x<n and |h+x−2n|<q. They are opposite parities in (n,2n] and coprime, giving an edge. This proves the upper bound.

**Step 5 [lower-bound rows].** With a hole s≤n/2, n<h≤n+s, h+s<2n and gcd(h,s)=1, take S₁ at q=h−s, as≡−1.
In our uses 2h+s>H and either 2h+s<3n or h+2s>H. Then the entire row is s,h,h+s,2h clipped at H.
Indeed |v−in|<q and v≡is mod q require i=1,2,3. The first two bands give s,h then h+s,2h.
In band three 3s is out, h+2s requires 2h+s>3n and all larger representatives exceed H.
These rows are also the non-strict blockers at ordinary reduced fractions. When 2h+s<3n invert h at order 2h+s>H,
using residues 0,±h,±2h. Otherwise invert s at order h+s, using residues 0,±s. In this case 2h>H.
The ordinary index recovers (h,s) within each branch by inversion, and the S₁ index recovers s in (n−q,n].
Thus o(n²) missed S₁ indices cost o(n) failed trials per s outside o(n) exceptional s, uniformly by Markov.
The same holds for p=o(1). Indeed Ω(n²) missed ordinary tests here leave Ω(n²) away from the next multiple of n
by ≥cn in denominator, for some c>0. Each has margin ≥c/(3n) by integrality and yields a strictly clear arc of
radius cn⁻²/30. These arcs are disjoint by 1/(9n²) spacing, taking c small.

**Step 6 [matching].** For rational vertex capacities, maximum nonnegative edge mass under the incident caps equals
minimum weighted vertex cover. Clear denominators and replace each vertex by that many copies with complete adjacency
along each edge. By alternating paths a maximum matching gives a cover of equal size (from unmatched left copies,
take unreached left and reached right copies). A copy cover must include all copies of at least one endpoint per edge.
Scale back. For constant capacities w,1 the common value is
    μ_w=wm−max_I(w|I|−|N(I)|),
where I is a subset of left residues and N its right neighborhood. Take left vertices outside I and all of N(I).

**Step 7 [realizing the matching, uses 2,5–6].** Fix k large and R=2^{k−1}. Replace each even residue by one copy per
even class mod 2ᵏ, each odd residue by all R odd classes. In the free case discard even classes in G and class 0 mod 2ᵏ.
The remaining even count per residue divided by R tends to w. Match copies as in Step 6. For each matched pair use
both orientations, with h in (n,3n/2) in the first combined class and h+s in (3n/2,2n) in the second.
Choose s/n→1/2 in the difference class, an odd hole with the tail in Step 2 tending to zero and o(n) failed trials
when required. This is possible simultaneously by diagonalization for the fixed finite set of classes.
Trim o(n) near n,5n/4,3n/2 dominating deviations so Step 5 applies. Primes dividing m that divide s cannot divide h.
Other prime divisors of s lose o(n) inputs by the tail. Each orientation gives n/(4Rm)−o(n) trials. Distinct
pairs use disjoint classes on each half, and 2h above 2n is injective. Thus no high label repeats.
Send k→∞ using continuity of the finite cover minimum. This proves Step 3's lower bounds. The construction also
works with fewer copies at selected residues and a matching of the resulting graph, as used in Step 14.

**Step 8 [finite prime union].** Let m be the product of a nonempty finite set P of distinct odd primes.
Assume D contains every d with gcd(d,m) prime and only nonunits. Then μ_w=w(m−1). Zero is isolated, and we give
a permutation of nonzero residues along edges. In CRT coordinates no arrow has paired zeros at any coordinate
and exactly one coordinate agrees. Keep two arrows with both endpoints units. Start with identity at the smallest prime.
To add p≥5 split the nonzero new digits into two nonempty sets. For each distinguished old arrow a→b and its assigned
digits j insert (a,j)→(0,j)→(b,j). For each old arrow send its remaining digits cyclically onto the same remaining
digits at its target. At least two digits remain, so this changes the new coordinate. Insertions agree only at the new
coordinate. These rules give a permutation, with at least p−3≥2 unit-to-unit arrows from the two distinguished arrows.
With both support conditions of Step 3 the costs per n tend to (1−1/m)/2 or 5(1−1/m)/12 when G is free.

**Step 9 [limits of the formula].** Containment alone is insufficient. All low odd multiples of 15, D={0} mod 15,
give μ_1=8 by loops between unit copies, price 4/15 instead of 7/15, even with linearly many holes.
Counting nonisolated vertices can also fail. For m=1155 and D={d:m/gcd(d,m) prime}, active vertices per side
are 480 units and 488 residues zero in exactly one prime coordinate. Each of the latter can only reach units,
so no perfect matching exists. The replay checks μ_1=960. These are residue-price examples only.

**Step 10 [actual budget].** Now assume |V|≤n+o(n), either o(n²) S₁ misses or p=o(1). Write Z=Z_{5/6}.
Let b be the number of odd holes in B. Let d count pairs q,2q of holes with q≤n/2 and v₂(q) even,
and e count even holes y∈B of even valuation with 2y absent. Put J=b+d+e. If M counts q≤n/2 with v₂(q) even and q,2q both selected,
    |Z|+M ≤ n/3+J+o(n).
Indeed the disjoint pairs cover A and all upper holes of odd valuation. There are n/3+O(log n) pairs by summing
even valuations through n/2. The remaining upper even holes except e cost distinct doubles in G. Use |V|≤n+o(n).
No upper hole of odd valuation needs a double here. With Step 8 and richness, J/n≥(1−5/m)/12−o(1).

**Step 11 [uniform strict obstruction, uses 5–7,10].** Set P₀=2²⁰, δ=1/(100000 P₀), w=5/6, μ=μ_w.
If S is rich and μ/m≥2/3−δ, then liminf J/n≥δ. Suppose J≤δn along a subsequence. Then μ/m≤2/3+2δ and
M≤(3δ/2+o(1))n. We shall use a maximum edge mass leaving spare even and odd capacity.
Put t=29/30 and maximize w|I|−t|N(I)|. Then I∩N(I)=∅, identifying both sides. Otherwise removing the intersection
loses at most w per vertex and saves ≥t by symmetry. Thus w(m−|N(I)|)−t|N(I)|≥wm−μ, so |O|≥5m/8
for O the complement of N(I). One may reduce all right caps on O to t without changing μ. Indeed for any A'
the surplus w|A'|−|N(A')|+(1−t)|N(A')∩O| is ≤wm−μ. Subtract the maximality inequality at I from that at I∪A'
to bound w|A'∖I|≤t|N(A')∖N(I)|, then use the original surplus bound on A'∩I.
Take an optimum under these reduced caps. The even vertices E with ≥1/60 spare have |E|≥m/6 by total slack wm−μ.

**Step 12 [link the spare residues].** Among odd u/n∈(39/200,41/200) avoiding primes ≤P₀, the limiting law of u mod m
is uniform on residues avoiding those primes by CRT. Translation averaged over this law has absolute eigenvalues ≤1/2
on mean-zero functions. Indeed on each prime power the law is uniform or uniform on units, with nonconstant character
averages zero or −1/(p−1) by subtracting multiples of p. Multiply the averages, using m odd.
For α=|E|/m, β=|O|/m, the limiting mean of |E∩(O−u)|/m is therefore at least
    αβ−√(α(1−α)β(1−β))/2 ≥ αβ(1−√3/2)>1/80
by Cauchy–Schwarz on centered indicators. At least fraction 1/160 in the limit have this overlap ≥1/160.
Discard φ(u)/u<1−1/640, losing limiting fraction ≤640/P₀ as in Step 2. Over 1/200 remain. Initial density per n
is ≥1/(200 P₀) by telescoping over all integers through P₀. Hence more than 2δn choices survive.
Choose one outside the M pairs with s=u or 2u omitted, also avoiding Step 5's o(n) exceptional pivots for both.

**Step 13 [extra trials].** Take h/n∈(113/100,118/100). For s=u require h≡2 mod 256 and h mod m∈E∩(O−u).
For s=2u require h≡1 mod 256 and h mod m∈O∩(O−2u), of size ≥m/4. In either case keep gcd(h,u)=1.
This costs at most (n/20)(1/640)/256+o(n) by inclusion-exclusion on the whole mod-256 class.
Thus more than 2δn trials remain. Step 5 gives only h,h+s above n since 2h>H. They form disjoint pairs.
Their residue classes at each used vertex lie in one class mod 256 per role, avoiding G.

**Step 14 [combine].** Use Step 7 at fixed k≥10. Remove the classes used in Step 13 from each affected vertex,
reserving both halves even if just one is needed. At most 1/128 of R copies per role are removed.
The initial even fraction w_k is ≥426/512 (the k=10 fraction, nondecreasing by refining classes), and w_k→w.
Scale the Step 11 optimum by w_k/w. Its even loads outside E now fit, and on E the scaled slack (w_k/w)/60
exceeds 1/128. Odd vertices in O can lose two roles and still have ≥tR copies. Thus the matching gives
at least (w_k/w)μR pairs by Step 6.
There is no collision with Step 13 even for doubles 2h, which are above 2n when used. Sending k→∞ gives
|Z|≥nμ/(2m)+2δn−o(n), contradicting Step 10. The margin is independent of fixed m. Limit errors may depend on m.

**Step 15 [single-pivot boundary without richness].** Assume J=o(n). There is no odd hole x/n→1/2 with
λ=φ(x)/x→L≥4/5 and o(n) failed Step 5 trials. Take h in Step 7's trimmed lower half coprime to x.
Discard trials with h or h+x in G. This leaves (5λ/12−o(1))n disjoint rows by inclusion-exclusion at each fixed
2-adic valuation and truncation, since the two image intervals partition (n,2n] up to o(n) and only one label is even.
Hence L=4/5 and M=o(n). Choose u in Step 12's interval with u≡x mod 8, φ(u)/u→1 and s=u or 2u omitted,
with o(n) failed trials, by the same sieve. In Step 13's h interval require gcd(h,x)>1 and gcd(h,s)=1.
For s=u impose h+u+x≡8 mod 16, so h≡−2x mod 8 avoids G. For s=2u impose h+2u−x≡8 mod 16, so h is odd.
These give n/1600+o(n) trials by inclusion-exclusion. Here h cannot be an old lower label. The odd h+s lies
in the lower half for s=u and upper half for s=2u, and its only possible old partner h+s±x belongs to G by construction.
Thus Step 5 adds that many disjoint rows, impossible. By diagonalization some fixed left neighborhood and positive
gap below 4/5 work outside o(n) odd holes there, with no exceptions for exact S₁ covers.

**Step 16 [two opposed displacements, uses 5].** Let (a,b)=(265,91) or (3,77), m=ab. Suppose odd holes x,y approach
n/2 in scaled units, a|x, b|y, their totient ratios tend respectively to φ(a)/a,φ(b)/b, and each has o(n) failed trials.
Modulo m greedily match (i,i+a) then (i+a−b,i+a), starting i=0 and advancing by a−b for m steps. Take each edge
with unused endpoints and gcd(left,right,m)=1. The replay counts K=20100 or 186.
A common unit scales a,b to x,y by CRT since gcd(x,b)=gcd(y,a)=1 eventually. Use Step 7's trimmed h interval,
one directed row per h in a scaled left class, choosing x or y by displacement. Extra primes lose o(n), hence
|Z₁|≥Kn/(2m)−o(n), |Z_{5/6}|≥5Kn/(12m)−o(n) by deleting G on either image (density 1/12 each).
Both individual totient ratios are below 4/5. The first price before deletion exceeds 5/12 for (265,91), without
any doubling. After deletion both cases force J=Ω(n) under Step 10's size bound. No richness is needed.
