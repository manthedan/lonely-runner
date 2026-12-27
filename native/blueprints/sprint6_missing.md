# One missing odd order below twice the scale

External Sprint 6 draft on fd415a457ea57c60f2c91c7027577ad0768629b2. The proof is self-contained. All intervals on labels are in units of n. Full and empty allow o(n) exceptions in the specified progression. Positive mass means at least αn labels for some fixed α>0 along the subsequence in question.

**Step 1 [claim].** Fix 0<C<3. Let n→∞, V⊆[1,⌊Cn⌋] integral, |V|≤n+o(n). Use reduced 0≤a<q and let t be the tested time. Assume one of
* Ordinary. Only o(n²) misses at a/q for q<3n except n,2n. A hit means some v∈V has ‖vt‖≤1/n.
* Indexed. Only o(n²) missed indices at a/q for q≤2n and (a+1/(jn))/q for q≤n, j=1,3. A hit means some v∈V has ‖vt‖<1/n. One may drop j=1.
* Actual. Circle measure of times with all ‖vt‖>1/n is o(1).

Suppose there is an odd k∉V with n<k<2n, k/n→2, λ(k)→1 and o(n) misses at a/k, where λ(u)=∏_{odd primes p|u}(1−1/p). At k both hit conventions agree. Then min_{g=1,2}|V Δ g[1,n]|=o(n).
Conversely, under the same test or measure premise this distance implies existence of such k. No assumption on densities in residue classes is needed.

**Step 2 [counting].** Enlarge C to at least 5/2 if necessary. Fix 0<b<(3−C)/100. Write H=⌊Cn⌋. In either finite version we will only use a/q on (1−b,1) and (2−9b,2), plus a/q on (3−b,3) for ordinary or the third shift on (0,8b) for indexed. The stated equivalence still holds if only these bands are tested. Actual implies ordinary. Away by δn from n,2n,3n, every ordinary miss has all distances ≥(1+δ/3)/n by the next integer residue. The intervals of radius δ/(9n²) there are strictly clear and disjoint by rational spacing for 0<δ<1/10. The discarded orders cost O(δn²+n). Let δ↓0.

For u≤5n the sum of (u/φ(u))² is O(n) by expanding in squarefree divisors, with Euler factors 1+((p/(p−1))²−1)/p. Thus at most O(τ²n) positive integers u≤5n have φ(u)/u<τ. In a fixed progression modulo R, an interval of length ℓn has
    (ℓn/R) ∏_{p|u, p∤R}(1−1/p) + O(2^ω(u))
labels coprime to u if the class avoids divisors shared with R. Here ω counts distinct prime factors and K^ω(u)=n^{o(1)} uniformly even for 1≤u≤O(n⁴) and fixed K, by the factorial bound.
In particular, linearly many labels give linearly many with φ(u)/u bounded below, each with linearly many compatible partners in a fixed interval. A set of o(n) exceptional labels in any nonconstant affine image of two variables costs o(n²) pairs. All progressions, intervals and tolerances are fixed before taking n→∞.

**Step 3 [two doublings].** For almost all integers y in (1−b,1), y or 2y is selected. Only multiples can hit, 3y>H, and failure costs φ(y) misses. Also x or 2x is selected for almost all 0<x<8bn.
For ordinary tests invert x at q in (3−b,3). The allowed labels are 0,±x,±2x mod q, and q−2x>H leaves only x,2x. Apply Step 2 for coprime pairs. For indexed tests at the third shift of order x a hit satisfies |ne+v/3|<x with e≡av mod x. Since v≤H<3(n−x), only e=0 works, giving x,2x. Discard x<δn before counting φ(x) failures and send δ↓0.

**Step 4 [lists].** Put A(x)=1_V(x), B(x)=1_V(k−x), D(x)=1_V(k+x), zero-extending membership. Inverting 0<h<q coprime to q means choosing ah≡1 mod q. For n<q<2n this tests 0,±h mod q. At q=k, the lists for 0<h<k/2 are disjoint and contain only h,k−h,k+h after clipping, since 3k/2>H eventually and k is missing. There are φ(k)/2=n−o(n) unit lists. Coverage and size give
    A(h)+B(h)+D(h)=1
except at o(n) labels in (0,1), including the o(n) nonunits and endpoint discrepancies. On J=(1−2b,1+2b) we have A(h)+B(h)=1 off o(n) exceptions by reflection.

For 0<t<8bn, q=k−t, 0<h<(1+2b)n we have (2−9b)n<q<2n, h<q and 2q−h>H. Hence for coprime (h,q), apart from o(n²) failed pairs,
    A(h)+B(t)+B(h+t)+1_V(k+h−t) ≥ 1.                         (1)
The last term is D(h−t) for h>t and B(t−h) for h<t. On J it vanishes. The order and numerator recover t,h. By Steps 3–4, the number of 0<s<4bn with B(s)=B(2s)=1 is o(n).

**Step 5 [two exact differences].** The key issue below J is that D can interrupt a half jump. We first show that any positive B mass contains a nearly full interval in some fixed finer progression.
Take a closed I⊂(0,1) of positive length. Fix a large integer P≥100000, M the product of primes through P, and ρ>0 sufficiently small in terms of b and the distance of I from 0,1. Use 0<s≤ρn divisible by M. Write B_i=B(x+is), and similarly A_i,D_i, for x/n∈I. For d=1,2,4,8 call d available if B(ds)=0. Apart from o(n) exceptional s at least two available d<e have e/d≤4, by applying Step 4 at s,2s,4s. Require ρ<b/2 and 100ρ<dist(I,{0,1}).

Except for a fraction O(ρ+1/P)+o(1) of pairs (x,s), **normalized by n⌊ρn/M⌋**, for all available d and −8≤i≤56 we have
    B_{i+d}−B_i+D_{i−d}−D_i=0.                            (2)
Indeed at q=k−ds, the term B(ds) vanishes and 0<x+is<q/2. For each such q, odd since M is even, the φ(q)/2 unit lists are disjoint, with 3q/2>H. At most m_q lists are empty where m_q counts misses there. At most |V|−φ(q)/2+m_q lists are multiple. Including nonunits, the number of exceptions to a unique hit among 0<h<q/2 is O((ρ+1−λ(q))n+m_q)+o(n), uniformly. Subtract Step 4 at h=x+is. All m_q in this sum are unshifted counts. Their sum over s is o(n²) for each d. Since k is eventually prime to M, the average of 1−λ(k−ds) is bounded by
    Σ_{P<p≤2n} (1/p)(1/p+O(1/⌊ρn/M⌋)) ≤ 1/P+o(1)
by counting multiples. The constants in O(ρ+1/P) are absolute. All o terms may depend on the fixed parameters.

**Step 6 [period 24].** For the pair d<e, set W_d(i)=B_{i+d}−D_i. Equation (2) gives W_d(i)=W_d(i−d), and likewise for e. Put l=e−d. Then
    B_{j+l}−B_j=W_e(j−d)−W_d(j−d)
is unchanged on shifting j by 24 for 0≤j≤24−l, since d,e divide 24. Also l∈{1,2,3,4,6} divides 24. Summation at j=0,l,…,24−l gives B_48−B_24=B_24−B_0. These are bits, so B(x+24s)=B(x). This uses no independence of membership.

Suppose B has ≥αn ones on I in a class mod 12 along a subsequence, α>0. Fix ε=1/100000. Partition I, ignoring endpoints, into equal intervals of length ρ=|I|/L and each into classes mod R=24M. Choose P sufficiently large, then L sufficiently large. Along a further subsequence some fixed cell in the stated class has density ≥1−ε of B. Otherwise each such cell of size N with m ones contributes m(N−m)≥mεN disagreeing pairs x<y, all counted with s=(y−x)/24 in Step 5. Their total is ≥αεn·ρn/(2R) for large n, contradicting Steps 5–6 since R/M=24. There are only finitely many cells.

**Step 7 [forward implication].** For z=h+2s, s positive even, 2s<8bn, require
    gcd(h,k−2s)=gcd(h,k−s)=gcd(h+s,k−s)=1.                  (3)
For h>2s and z<n, apart from o(n²) such pairs,
    B(h)=B(h−s)=B(h−2s)=1  ⇒  B(z)=1.                      (4)
If B(2s)=0, (1) at h and shift 2s gives B(z), since A(h)=D(h−2s)=0. Otherwise B(s)=0. Apply (1) at h and shift s to get B(h+s)=1 as D(h−s)=0. Apply it at h+s and the same shift, now with D(h)=0. Each of the three order and inverse pairs recovers h,s for that step, and other exceptional images cost o(n²) by Step 2. For h,z∈J, (3) alone suffices to propagate A(h)=0 to A(z)=0 off o(n²) pairs, since D is out of range and A+B=1 there.

**Step 8 [carrying density to J].** Split the Step 6 cell into eight strips of width w=ρ/8 in its fixed class mod R. Each has missing fraction ≤1/1000 for large n. Given the same bound on eight consecutive strips ending at T, extend to (T,T+w) if T+w<1. For each target z there in that class take s≡0 mod R in (w,2w). The three sources z−2s,z−3s,z−4s lie in the preceding eight strips. At most (24/1000+o(1))wn/R shifts fail a source.

For primes p≤P, (3) holds locally since k is eventually prime to M and s is a multiple of M. Larger bad primes divide (k−z)(2k−z) and forbid only s≡k or k/2 mod p by substituting h=z−2s. Over the target progression the mean sum of 1/p over such larger divisors is ≤2/P+o(1), by the progression count of Step 5. Outside a fraction ≤20/P+o(1), this sum is <1/10. For each remaining target at most (1/5)wn/R+O(log n) shifts fail (3). Thus each has ≫wn/R choices, and (4) forces B(z)=1 except at o(n) of them. This restores the bound 1/1000 on the new strip. Repeat a fixed finite number of times until T≥1−b/2, shrinking ρ initially to be <b/4. We have positive B mass in (1−b,1) in the original class mod 12.

**Step 9 [comparison within one class].** In J, positive mass of missing h cannot precede positive mass of selected z in the same class mod 12 in intervals separated by a fixed gap. Otherwise keep ≫n² pairs with φ(u)/u≥τ>0 for all u=h,h+k,k−z,2k−z by Step 2. Insert an intermediate y of that class in the gap. For both jumps h→y→z require (3), with s half each difference. At odd primes (3) for h→z excludes common divisors of the pairs
    (h,k−z), (h,2k−z), (h+k,k−z).
Thus forbidden y residues are k,2k if p|h, k if p|h+k, 0,−k if p|k−z, and 0 if p|2k−z. At 2 the orders are odd and at 3 the common class works since 3∤k. For p≥5 the remaining fraction is ≥1−4/p≥(1−1/p)^8 by concavity of 1−4u−(1−u)^8 on [0,1/5] and its endpoints. The product is ≥τ^32. Inclusion-exclusion costs ≤5^ω(h(h+k)(k−z)(2k−z))=n^{o(1)}. Thus ≫n choices per pair contradict Step 7 since exceptional jumps cost o(n³) triples.

**Step 10 [residues of omissions].** On an arbitrary subsequence extract one with k fixed mod 24 and converging counts divided by n of B on (0,1) in classes rk mod 12. Let L be the set of r with positive limits. For each such r choose an interior I retaining positive mass by trimming the endpoints. Apply Steps 5–8, refining successively for the finitely many r. Positive B mass just below 1 gives positive A omissions by Step 4, still positive after trimming a small interval up to 1. By Step 9, for some common 0<γ<b, A is empty on (1−γ,1+γ) in every class rk with r∈L.
Hence in ℤ/12 we have
* r∈L implies 1−r∉L by reflection at k.
* r∈L implies 1−2r∈L. Indeed for almost all y≡rk mod 12 in (1−γ,1), 2y is forced by Step 3. Thus B is full on (0,γ) in the class (1−2r)k mod **24**, taking y=(k−x)/2.
* r,u∈L and gcd(r,u,12)=1 imply 1−r−u∈L. For q≡(r+u)k mod 12 in (2−γ/2,2−γ/4), invert h≡rk mod 12 in (1−γ/8,1+γ/8). Both h,q−h are absent up to negligible errors, and the other nonmultiples exceed H. Coprimality at 2,3 is compatible, so Step 2 forces almost all q, giving B(k−q)=1.

If nonempty, L contains 3,7,11. Indeed iterating r↦1−2r reaches 3 mod 4 and then cycles through all classes mod 3. Reflection excludes every r≡2 mod 4. Any r≡0 mod 4 in L combined with u=7 in the third rule would produce a class ≡2 mod 4. Hence **no even class occurs**.

**Step 11 [finish].** Thus B is empty on evens in (0,1). If L is empty, B is empty there on both parities. In each parity where B is empty, A is full throughout (0,1). First use (1) with x=h in (0,b) and even t in (2b,3b). The competing terms are B(t),B(t+x),B(t−x), all negligible, so Step 2 forces x. To extend through any fixed 1−δ>b take 0<w<min(b,δ)/4. From fullness up to T≥b, take x in (T,min(T+w,1−δ)) and even t in (2w,3w). Then 0<(x−t)/n<T, so D(x−t) vanishes up to negligible errors by Step 4. Also x+t<n, so B(x+t) is negligible. Apply Step 2 again. Proceed finitely and let δ↓0. For empty L the size bound now gives the first grid.

Otherwise use r=3 in Step 10. On (0,γ) in the unit class −5k mod 24, B is full and A empty. For odd t in (δ,γ), invert x of that class in (δ/4,δ/2) at q=k−t. The images B(t±x) are negligible by even emptiness. Step 2 applies since x avoids 2,3. Thus B is full on odd t throughout (0,γ) after δ↓0.
From odd B fullness up to T≥γ extend through min(T+w,1) with 0<w<γ/8. For odd target z there, use even t in (2w,3w) and x=z−t in (1). Both x,x−t are in the full region. Hence A(x),D(x−t),B(t) vanish apart from negligible errors. Coprimality is gcd(x,k−z)=1, compatible since x is odd. Step 2 forces B(z). Finitely many steps give all odd B through 1. These reflected labels and the low evens fill 2[1,n] up to o(n) errors since k/n→2. Size finishes. Every subsequence has a further one giving a grid.

**Step 12 [converse and sharpness].** In each fixed interval immediately below 2 inside (2−9b,2), a positive fraction of odd k have λ(k)>1−η for every fixed η>0. Avoid small primes through P and average the remaining reciprocal sum as in Step 5. Both grids omit those odd labels. Discard o(n) edits, then average misses and diagonalize over shrinking intervals and η to obtain k.

No uniformity as C↑3 is possible. For primes k>3, n=(k+1)/2 take V=3[1,n−1]. It is far from both grids and omits k. The n points 0,3t,…,3(n−1)t give a hit ≤1/n by spacing, hence zero strictly clear measure. Failure of a strict hit requires equal spacing, so 3nt is integral. At k this never happens for reduced a/k. At q≤2n it requires q|3n, costing at most 3n indices in total by counting distinct times. For a shifted index it requires jq|3(jna+1), at most three numerators per order for j=1 and one for j=3. Hence even the indexed misses are O(n).

The orders between n and 2n together with small doubling alone do not suffice. For the same k let V select one of h,k−h at each 1≤h<n, taking k−h exactly for h≡2 mod 4. This gives all small doublings x or 2x for x<n/2, the required k, and every test n<q<2n. Indeed if the smaller signed inverse h is missing then h≡2 mod 4 and q is odd. Either q≡k−2 mod 4 is selected, or q−h≡k−2 mod 4 is selected. But y≡2 mod 4 just below n has neither y nor 2y selected. The set stays far from both grids. The replay also gives a literal obstruction to (4) with only its starting bit. The following example is outside the shift range. An in-range variant takes n=255, k=509, C=5/2, b=1/250, h=22, s=4 and replaces 8,18,22 in [1,254] by 501,527,487. At n=57, k=113, take [1,56] replacing 8,18,22 by k−8,k+18,k−22. For h=22,s=4 the direct order is selected and the half steps hit k+18 and 26, yet B(30)=0.

**Step 13 [unit tilings].** On a subsequence with weak convergence of n⁻¹Σ_{v∈V}δ_{(v/n,v)} to f(x,r)dx dr on ℝ×ℤ̂ (normalized Haar, equivalently interval counts in every fixed progression), Step 1 is also equivalent to existence of a profinite unit u with
    Σ_{j∈ℤ} F(x+2j,r+ju)=1  a.e.,   F(x,r)=f(x,r)+f(−x,−r).
Indeed a grid limit has this identity for every unit. For the first grid there is one real sheet on (−1,1) modulo 2, and for the doubled grid there are two on (−2,2) with opposite parities. If the distance tends to zero, take a further subsequence fixing the grid, still with the same f.

Conversely fix 0<h<b and M the product of primes through P≥3. On (0,h) and r≡0 mod M, integrate f(x,r)+f(2−x,u−r)≤1. The limiting counts divided by n of low selections in this class and selections on (2−h,2) in class u sum to at most h/M. For x≡0 mod M in (0,h/2), Step 3 supplies x or 2x outside o(n) exceptions, counting each low label at most twice. Thus at least hn/(4M)−o(n) labels in the upper class are omitted. This class avoids primes through P. For any fixed η>0 take P large, so Step 5's reciprocal estimate and averaging leave linearly many omissions with λ>1−η. Diagonalize as in Step 12. This argument applies to limits of the stated finite sequences, with no claim for arbitrary relaxed profiles.

**Step 14 [scope and overlap].** Steps 3–4 and 9 adapt Sprint 5 dyadic Steps 2–6, whose contact conclusion was for C=9/4. Steps 5–8 use two simultaneous near-exact list counts to control the intermediate D term outside the core. Step 10 needs no order between different mod-12 cutoffs. The argument uses neither the zero lower limit in Sprint 5 traces/lower Step 1 nor the descent supplement. Native THM_SPRINT_PARITY assumes divisibility limits and C=9/4. The actual-measure direction already follows from native Wave 9B §2 (pass the nearly exact k lists to a signed tiling at a subsequential unit limit of k) and THM_CASE2_ALL_HEIGHT. Its proof in §§4–6 uses extra shifted tests. Step 13 adapts the free-direction count of §2 to the finite bands, and Steps 5–11 give a finite-test route without the extra shifts. No saturated case or general bridge is resolved. The verifier checks finite identities, the graph and examples including the 1347 equality case, the n=22 indexed cover and the 3m first-shift decoys from Sprint 5 dyadic verify.py. The asymptotic proof awaits independent review.
