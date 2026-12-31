# When replacing doubles by their halves gives many clearing times

Sprint 3, written against commit fd415a45. “Stripes” means the proof sprint3_stripes. The common choice of x in Step 2 builds on the observation of a reviewer of that proof that the worse of two costs can be used pointwise. We use all four classes, then count actual hits and intervals on the circle.

**Step 1. Notation.** Let n be a positive integer tending to infinity and H=⌊9n/4⌋. The P2 and S1 rows of stripes Step 1 use 0≤a<q, gcd(a,q)=1. They contain the integers v∈[1,H] with ‖vt‖<1/n at t=a/q for n<q≤2n, or t=(a+1/n)/q for q≤n respectively. We count indices (family,q,a). Write p(V) for the normalized measure on the circle of times with all ‖vt‖>1/n for v∈V.

For S⊆[1,n] let A=S∩[1,n/2], B=S∖A, k=|A|. Put G_r={h∈(n,2n] : h≡2r mod 8}, for r=0,1,2,3. A family at x consists of rows meeting [1,n] precisely at x, whose parts above n are nonempty, pairwise disjoint, and consist of integers coprime to x. Let M_r(x) be the largest size of such a family avoiding G_r.

**Step 2. Four simultaneous packings.** For every nonempty A containing no pair x,2x, all sufficiently large n satisfy

    max_{x∈A} min_{0≤r<4} M_r(x) ≥ 1000 k/999.                         (1)

In fact we use only the constructions below. The same x works for all four packings. The packings need not be mutually disjoint.

**Step 3. Row check.** Follow stripes Steps 2–7. For even x both constructions there have only odd high entries h,h±x with gcd(h,x)=1. For odd x all the high entries h,h±x,2h,2h±x that occur are coprime to x. On 0<t=x/n≤1/4, the simple construction with h≡2 mod 4 works with h≡0 mod 4 instead when r is odd. In both cases h avoids G_r, doubled centers are above 2n, and remaining images are odd with the two signs separated mod 4. The possible clipping at H only removes entries.

For the stronger coefficients at t≤1/8 or t≥1/4 put z=(u−2r)x⁻¹ mod 8 on each progression in stripes Step 4. The forbidden positions still have z+j≡0. Every potential collision of the two ends requires

    z'+m' ≡ 2z+w mod 8,     w=2r x⁻¹ mod 8 ∈ {0,2,4,6}.

At m≥8 at most one of z=3,6 has 2z+w in {3,6}, so the cost is at most the original g=0 deletion. With m,m' in {3,4}, a partner m'=3 is impossible by parity. For m'=4 and w=0,2,4,6 the numbers of starting residues are respectively 2,3,3,2 when m=4 and 0,1,1,0 when m=3, by the short-path table. For t>1/3 the m'=2 cost only used the partner inequalities and the sole starting residue 6. Thus a common lower coefficient is c₀(t) below 1/4 and c₁(t) on [1/4,1/2] in the notation of stripes. In particular these choices are valid even when r varies with x. The forbidden class remains fixed across a single packing.

**Step 4. Distribution.** Apply stripes Steps 8–11 to the common coefficient. In the ramp description take the initial even term and seven large intervals for g=1, then the small intervals and enlarged tail for g=0. The flat part (1/8,1/4) never contributes an odd-root gain. The maximum slope is 191/39<5. The exact 8192-bucket calculation on 4161 intervals bounds the ratio before the prime tail by 998351576/10⁹. Here monotonicity is used on the underlying expectation before rounding the reciprocal from above. The checker also verifies the product through 401 with a tail factor 401/400.

For m=4097+6j, j≥0, each [m,m+5] has at most two primes. Hence the sum of 1/(p(p−1)) for p>4096 is at most ∑ 2/((m−1)(m−7))=1/(3·4090). The remaining ratio costs ≤5·(13/10)/(3·4090)=13/24540. The result is below 9989/10000<999/1000. This proves (1) for positive limiting density by contradiction. For k=o(n) the λ(x)/12 bound and reciprocal second moment of stripes Step 11 are unchanged, with λ(x) the product of 1−1/p over odd prime divisors of x. For odd x>n/4 use the P2 rows at n+x<h≤2n, gcd(h,x)=1, with h≡2 mod 4 for even r and h≡0 mod 4 for odd r: only h−x,h,h+x survive, all coprime to x, the odd images collide only at center difference 2x≢0 mod 4, and there are ≥nλ(x)/8−O(√n) of them. This proves (1) uniformly by subsequences.

**Step 5. Consequence for disjoint residual rows.** At least k/4000 choices of x in (1) give all four constructed packings size ≥(1+1/2000)k. Otherwise remove the successful x and apply (1) again, since (1−1/4000)·1000/999>1+1/2000.

Suppose S itself contains no pair x,2x. Discard any rows touching 2B. A packing of k surviving high parts rules out a P2 and S1 cover containing ([1,n]∖S)∪2B with fewer than n speeds. If no such packing exists, every successful x is odd, since the even-x constructions never meet 2B. For each such x and each r there are at least k/2000 distinct y∈B coprime to x outside r mod 4. Each discarded row costs a different y. Taking r to be a largest neighbor class shows there are two classes with ≥k/8000 neighbors each.

**Step 6. A consequence for actual lists.** Take V⊆[1,H], |V|≤n+o(n), and put S=[1,n]∖V. Assume

* k≥εn for fixed ε>0, only o(n) pairs x,2x both in A, and only o(n) elements y∈B with 2y absent,
* o(n²) missed P2 and S1 indices.

Suppose either parity occurs only o(n) times in B. Then there is c=c(ε)>0 and, for all sufficiently large n, there are two sets Y₁,Y₂⊆B in the two mod 4 classes of the other parity, each of size ≥cn, all their doubles selected. For **every** Y⊆Y₁∪Y₂ and **every** A'⊆A with |A'|≤cn, the modified list

    W = (V∖2Y) ∪ Y ∪ A'

has at least cn|Y| clearing indices in P2 and S1 combined (weak inequality ≥1/n), and

    p(W) ≥ c |Y|/n.                                                    (2)

The constants can be chosen independent of the sequences. The same holds if p(V)→0 replaces the miss hypothesis, by sprint2_mixed Step 5. All limits here concern the original lists.

**Step 7. Rows paid for by a single double.** Remove lower endpoints of the o(n) pairs in A, then use Step 5. We have Ω_ε(n) successful x. Each index used determines x by stripes Step 2, so all but o(n) of them have o(n) misses, uniformly by truncation. There are at most k+o(n) selected speeds above n outside 2B by counting [1,n]∖S and the selected doubles. In each packing remove rows with any such speed, and remove misses. At least k/3000 rows remain for each x,r for large n. Each is met by V only through 2B. This forces x odd.

In (n,2n] the only possible two even high labels of one such row are h−x and h+x, whose halves differ by x and have opposite parity. Thus without a minority hypothesis the remaining rows give either Ω_ε(n²) distinct (x,y,y+x) with both indicated doubles the only selected hits, or Ω_ε(n²) rows with a unique selected hit. Indeed each pair of hits fixes h, with repetitions bounded by the four packings. With a minority parity discard every row meeting a double of that parity, costing o(n) rows per packing. Each remaining row now has a unique selected hit 2y. By forbidding each of the two majority classes in turn, each successful x has ≥k/4000 distinct y in **each** class. Retain one such index per (x,y). The only hits among [1,n]∪V are x and 2y.

**Step 8. Make strict intervals.** Fix small δ>0. Remove q<δn and any index with any label v∈[1,H] and integer b satisfying

    n(vt−b) ∈ [1−3δ,1) ∪ [−1−3δ,−1].

This costs O(δn²+n) indices in total. For P2 a nonzero |va−bq| can only be 1 or 2 and q lies within 6δn of its multiple of n. For S1 write i=bq−va. Then |v−in| is within 3δn of q. For δ<1/20 only i=0,1,2,3 need consideration, since v≤9n/4. For i=0, v is a multiple of q and positive equality at v=q was intentionally retained. For i>0 each (q,i) allows O(δn+1) labels in two strips and each gives ≤gcd(v,q)≤i choices of a if soluble. This proves the cost bound.

On (t,t+δ/n²) each signed distance before taking residues increases in scaled units by at most 9δ/4. The two hits stay hits and all other labels in [1,n]∪V are strictly clear, including any starting at positive equality. The open intervals have overlap O_δ(1) on the circle. The underlying reduced a/q are separated by ≥1/(4n²), and the shifts are at most 1/(δn²).

**Step 9. Uniformity over edits.** Make δ small in terms of ε. Each class still has Ω_ε(n²) distinct pairs. Each y has ≤n possible x, so in each class there are ≥c₀n distinct y with ≥2c₀n distinct x for some c₀>0 depending only on ε. Use these y for Y₁,Y₂. Adding ≤c₀n arbitrary low omissions leaves ≥c₀n of those witnesses per removed double. All restored y lie in [1,n] above n/2, so none can block the retained indices or their strict intervals. The overlap estimate gives (2) after decreasing c. Conversely p(W)≤p(V)+2|Y|/n by the union bound on removed labels. The scale is attained on V=2[1,n], for which p(V)=0 by pigeonholing multiples of 2t, and all hypotheses hold with k∼n/4 and every omission odd.

**Step 10. Exact covers below n.** For complete doubling (each y≤n has y or 2y selected) and exact P2 and S1 cover, |V|≤n−1, the lower bound k≥εn holds for an absolute ε eventually. Indeed P1 is automatic, so sprint2_high Steps 6–7 give linearly many exterior speeds. If k=o(n), there are o(n) extras outside 2B. Even y∈B with y≤(1−η)n have ≥ηnλ(y)/2−O(√n) disjoint odd high parts by stripes Step 13. Thus these y are o(n) by the reciprocal second moment. Let η↓0 to get o(n) even omissions in B. For odd y in the same range take h≡0 mod 4 in (n+y,2n], coprime to y, at P2 inverse y. The disjoint high parts h,h±y clipped at H avoid doubles of upper odd omissions. Discarding the o(n) rows meeting doubles of even upper omissions leaves ≥ηnλ(y)/4−o(n) trials, also forcing o(n) such y. Thus |B|=o(n), a contradiction. This last argument also yields k=Ω(n) for approximate covers under the Step 6 doubling assumptions if the exterior count is Ω(n), by discarding o(n) y with more than o(n) misses.
