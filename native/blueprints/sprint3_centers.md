# A forced interval for even speeds, from pairs of omissions

Sprint 3, written against commit fd415a45.
The missing centers are those congruent to 2 modulo 4. For one upper omission we can replace a group
of their trials by more trials. The two residue classes of the upper omission use different replacements.

**Step 1 [definitions].** Let n tend to infinity, H=⌊9n/4⌋, with integer labels throughout.
Take S⊆[1,n], A=S∩[1,n/2], B=S∖A, F=([1,n]∖S)∪2B. Let
    λ(b)=∏_{p|b, p odd prime}(1−1/p),   Y={even y∈B: 16/25≤y/n≤67/100, λ(y)≥99/100}.
Assume B has o(n) odd members and #{x∈A: 2x∈S}=o(n). Use either family:
* P₂ at a/q, n<q<2n, and S₁ at (a+1/n)/q through q≤n. Blockers v have ‖vt‖<1/n at time t.
* Ordinary a/q with n<q<3n, q≠2n. Blockers have ‖vt‖≤1/n.
Always 0≤a<q and gcd(a,q)=1. A row is the full set of blockers in [1,H]. Keep only rows avoiding F.
Packings require the parts above n to be nonempty and pairwise disjoint.

**Step 2 [results, uses 3–15].** There exists an absolute δ>0. Eventually for every y∈Y, even after
removing o(n) choices of x from A, there is a packing of ≥|A|+δn rows in either family, using only
y and at most one remaining x as labels through n, one such label per row.
Consequently for |V|≤n+o(n), V⊆[1,H], S=[1,n]∖V as above and all but o(n) members of B having
their doubles in V, each family has Ω(n|Y|) indices clear of V and the measure of times on the circle
with all ‖vt‖>1/n is Ω(|Y|/n). In particular complete doubling and a cover at size below n force Y empty.
All constants are existential. These conclusions concern the stated assumptions on the omissions.

**Step 3 [cost convention].** Suppose Step 2's packing fails. By choosing counterexamples with δ→0,
pass to a sequence with |A|/n→e, y/n→s, y mod 4 fixed, |Y|≥1 and no indicated packing larger than
(e+o(1))n. This diagonal argument also allows any exceptional counts divided by n to tend to zero.
For every available x put t=x/n. Counts coprime to b≤2n in one compatible class modulo 2,4 or 8
on intervals of length W are Wλ(b) divided by the modulus, up to O(√n), by inclusion-exclusion
over squarefree odd divisors (use odd inputs for even b). All normalized price bounds below allow
uniform o(1) errors. Drop finitely many interval endpoints per parameter freely.

**Step 4 [terminal trials].** For b=x or y, invert b at ordinary orders max(n+b,2n−b)<q<2n coprime to b.
Only residues 0,±b hit. After b the labels are q−b,q,q+b clipped at H, since 2q−b>H.
They exceed n and are disjoint across q by the interval length ≤b. For even b all are odd.
For y even the last label exceeds H since s≥16/25. Thus
    e≥(1−s)·99/200,       e≥tλ(x)/2 for even x.
For odd x the tλ(x)n+O(√n) trials can lose rows meeting 2B only in (2n−2x,2n] at labels coprime to x.
Write C for even b∈B of odd 2-adic valuation. Then |A|+|C|≤n/3+o(n):
delete offending lower endpoints in A, then pair 4ʲu,2·4ʲu for odd u and 4ʲu≤n/2, j≥0.
Every C is the second in a pair and at most one member per pair remains. The number of pairs is n/3+O(log n).
Other even b∈B have doubles of odd valuation ≥3. Their available density is at most
λ(x)·Σ_{k≥1}2^(−2k−2)=λ(x)/12 on this terminal interval by the same counts (O(log n) classes).
Odd b∈B cost o(n). Comparing the resulting packing with e gives e≤1/3 and
    tλ(x)≤2/5+o(1) for odd x.

**Step 5 [centers].** For odd x use h≡2 mod 4, n<h<2n, gcd(h,x)=1. Omit 2h+x=3n.
After x the rows have these lists clipped at H. Inverting means taking the indicated numerator inverse.
    h>n+x                invert x at h                 h,h±x,2h,2h±x
    h≤n+x, 2h+x<3n       S₁ at h−x, invert −x          h,h+x,2h,2h+x
    h≤n+x, 2h+x>3n       invert x at h+x               h,h+x,h+2x
Ordinary rows follow by residues. In S₁ write d=h−x. Blockers satisfy v≡ix mod d, |v−in|<d.
Only i=1,2,3 contribute, giving x,h then h+x,2h then 2h+x after clipping. Indeed h+x<2n,
2x≤2n−d, h+2x≤3n−d and 3h>H, excluding the adjacent lifts. For the second family replace S₁
by inverting h at Q=2h+x∈(2n,3n). Residues 0,±h,±2h give the same list plus 2h+2x.

**Step 6 [disjointness, uses 5].** All lists are high. In the last line h+2x>2n since 3x>n.
Only h can meet 2B and this costs o(n) rows since h/2 is odd. Odd images h±x separate by residues
and are ≤2n+x. Odd 2h±x exceed 2n+x and separate by residues too. Extra 2h+2x are 2 mod 4,
above 2n and injective. Even doubles 2h are 4 mod 8. Drop last-line trials with h+2x≤H and h+2x≡4 mod 8
to prevent the only remaining collision. Define
    σ(t)=max(0,min((3t−1)/2,3/4−3t/2)),    γ(t)=1−σ(t)/2.
The dropped h occupy one class mod 8 in length σ(t)n. Hence 4e≥γ(t)λ(x)−o(1).

**Step 7 [odd endpoints, uses 4–6].** Now t≥1/4. A y-trial at q has endpoints q−y,q.
Their only possible contacts with the center packing are h±x, as 2h±x>2n+x whenever listed.
Put R=2−x and L=2+x modulo four. An odd endpoint v≡R can touch only h=v+x, and v≡L only h=v−x.
Thus a right endpoint of class R above 2n−x and a left endpoint of class L below n+x are safe.

**Step 8 [y≡2 mod 4].** Restrict q/n to (max(1+s,2−t),min(2,1+s+t)) of length
    J=max(0,min(1−s,t)−max(0,1−t−s)).
Here and below use the actual y/n for s when constructing rows. For q≡R both endpoints are safe.
Adding only these gives 4e≥γ(t)λ(x)+.99J−o(1). To add both classes, for q≡L remove centers
q−x and q−y+x if present. They lie in two intervals of length Jn displaced by |s−2t|n.
Hence, with U(a,d)=a+min(a,|d|), inclusion-exclusion on their union gives
    4e≥(γ(t)−U(J,s−2t))λ(x)+1.98J−o(1).

**Step 9 [y≡0 mod 4].** Take q≡R with q>2n−x or q≡L with q<n+y+x, always n+y<q<2n.
In the first case only h=q−y+x can conflict and in the second only h=q−x. Each interval has length
Kn where K=min(t,1−s). The center intervals start at max(1+s,2−t)−s+t and 1+s−t in scaled units.
Thus for d=max(2t−s,1+t−2s),
    4e≥(γ(t)−U(K,d))λ(x)+1.98K−o(1).
The deletions in both cases charge only coprime h≡2 mod 4. Untrimmed addition is false:
at n=12, x=5, y=8, h=18 the center meets the y-trials q=21,23 at 13,23 respectively.
Nor can both even classes be counted separately without reuse. At n=21, V=([1,21]∖{1,9})∪{31},
x=9, absent centers 22,40 with absent doubles have Step 5 trials both hit solely by 31.
These are local tests, with no cover assertion.

**Step 10 [sieve, uses 3–9].** Delete the exceptional x of Step 2 and lower endpoints of defects from A.
At odd primes p≤P=16384 split by divisibility pattern, with product L₀ of factors 1−1/p and
weight w for independent bits of means 1/p. Odd roots of this pattern in any interval of length W number
wW/2+O_P(1) by CRT. All doubles share the pattern. Delete also x with Σ_{p|x,p>P}1/p>1/1000.
Their count through n/2 is ≤(n/2)·3·1000³/P³. Indeed expand the cube, counting multiples of the
distinct primes by n divided by twice their product. The sums for distinct triples, two equal and
all equal are bounded by P⁻³, 3/(2P³), 1/(3P³) respectively using Σ_{m>P}m^(−j)≤P^(1−j)/(j−1).
On survivors λ(x)≥l=.999L₀. All price coefficients are nonnegative (also checked in Step 13).

**Step 11 [root capacities].** For a fixed pattern the surviving count divided by wn has upper limit at most
    min(1/6,2e/(3l)) + (1/24)·1_{l≤4e} + (1/2)·length of the eligible t∈[1/4,1/2].
Eligibility means all odd x inequalities of Steps 4,6,8 or 9 at λ(x)=l, without errors.
Indeed for l>4e no odd root ≤n/4 survives by Step 6. Even positions are confined by Step 4 to a
prefix through (2e/l+o(1))n. Pair consecutive levels beginning at 2u for each odd u. Counting
2·4ʲu in this prefix gives the stated bound. For l≤4e use the whole low half. The even-only
capacity is 1/6 by the same calculation. Adding the root can increase it by one only for an even
number of even positions, including zero. Below n/4 such roots lie in
⋃_{j≥1}(n/(4·4ʲ),n/(2·4ʲ)] of total length n/12. Larger roots must be eligible.
Only O(log n) levels occur. All inequalities are piecewise affine in t, so shrinking error tolerances
give the closed sublevel lengths, or equivalently use the closed bins of Step 13.

**Step 12 [rounded distribution].** Average Step 11 and add 3·1000³/(2P³) to bound e.
For an upper bound use M=4096, start with 10³² units at k=M and process odd primes p≤P in order.
For ascending k=1,…,M move ⌈mass(k)/p⌉ to ⌊k(p−1)/p⌋. The destination has already been processed.
This rounds L₀ down in stochastic order: couple each prime by a common uniform draw, moving a bucket
with conditional probability at least 1/p. A move of the exact product always moves the rounded
product or finds it at zero. Step 11 is nonincreasing in l, so substitute l=.999k/M with rounded masses,
using the capped value at zero. The replay rounds each reciprocal mass mass(k)/l up before summing for l>4e.

**Step 13 [integer certificate].** In units 1/D with D=4000 cover s by closed bins of width 2 and t by
closed bins of width 1. For endpoints s₀,s₁,t₀,t₁ in real scaled units bound γ below by
1−max(0,min(3t₁−1,3/2−3t₀))/4. Bound t from below in Step 4. Use a lower bound a for J or K
by taking the smaller terms in each minimum and subtracting the largest lower endpoint in Step 8:
    J₋=max(0,min(1−s₁,t₀)−max(0,1−t₀−s₀)),   K₋=min(t₀,1−s₁).
For U instead use upper lengths min(1−s₀,t₁)−max(0,1−t₁−s₁) or min(t₁,1−s₀) respectively
and the maximum absolute displacement at (s₀,t₁),(s₁,t₀) by monotonicity.
At budget E/D, sum the mass of buckets passing these relaxed tests for each t bin, weighted by
1/(2D), and add the first two terms of Step 11 and the Step 12 tail. Start E=⌈D/3⌉.
If e≤E/D the resulting upper bound W also bounds e by monotonicity. Replace E by ⌊DW⌋+1.
The exact replay checks strict decrease to E/D<.99(1−s₁)/2 for all 60 s bins and both classes,
contradicting Step 4. This proves the packing assertion.

**Step 14 [many clear tests, uses 2–13].** In either family consider all trials described for each low x
and all terminal trials for each y∈Y. Each packing row avoids F. At most |V∖F|≤|A|+o(n) such rows
can be hit, since |F|=n−|A| and |F∖V|=o(n). If some y has fewer than δn/3 clear terminal trials,
then having only o(n) low labels with ≥δn/3 clear trials is impossible: discard precisely these
labels and apply Step 2 to y, obtaining a contradiction. More precisely on any subsequence with such a y
there must be Ω(n) low labels each with ≥δn/3 clear trials, by further extraction if necessary.
Trials count indices with bounded multiplicity. Ordinary inversion below 2n recovers the label and leaves
at most three constructions. Above 2n inversion recovers h, hence x. At S₁ order d the unique x∈(n−d,n]
with ax≡−1 recovers h. Thus either Ω(n²) or Ω(n|Y|) distinct clear indices occur as claimed.

**Step 15 [measure, uses 14].** For ordinary clear indices put j=2n−q or 3n−q according to the band.
Integrality gives margin ≥j/(3n²), so arcs of radius j/(20n³) stay strictly clear and are disjoint
by reduced fraction spacing >1/(9n²). For M clear fractions with ≤b per j we have Σ j≥M²/(2b)
by sorting. Take b=6n in the Ω(n²) branch and b=|Y| in the other branch counting only y terminals.
This proves the measure claim, trivially also for Y empty. The replay checks the integer certificate,
finite row and collision controls. It does not formalize the limiting proof or give a threshold n.
