# Removing collisions at the height-three endpoint

Supplement to sprint5_upper, written against commit fd415a45. Independent of its 9/4 certificate.

**Step 1 [statement].** Let n→∞ and V⊆[1,3n] be integral with |V|≤n+o(n). Suppose V contains at most 2⁻⁴⁰ n odd speeds in total. At reduced b/q with

    n<q<2n even,    or    3n/2<q<2n odd,

suppose o(n²) indices have no v∈V with ‖vb/q‖<1/n. Then |V Δ 2[1,n]|=o(n). The same holds for p(V)→0, where p is the measure of times with all ‖vt‖>1/n. On these orders the strict and non-strict blocker rules coincide.
Consequently, under the same odd-count bound and |V|<n, for all sufficiently large n some listed fraction is strictly clear unless V=2[1,n−1], which attains maximum clearance 1/n. No doubling assumption on the original labels is needed. The small absolute fraction here is for simple arithmetic.

**Step 2 [the clipping obstruction].** At height Cn, let x∈(n,2n) be a missing even speed with 2x selected. If x<(4−C)n then odd coprime q near 2n with numerator inverse to x can have 2q−x above the height. This works away from endpoints for every x≤Cn/2 at C≤8/3. For 8/3<C≤3 and (4−C)n<x<Cn/2, every such q>x below 2n admits the extra even candidate 2q−x<Cn. This is a barrier to isolation by clipping, independent of whether this candidate is selected. We instead remove the potential payments successively by residue class. Compare native sprint2_even Step 5 at height 9n/4.

**Step 3 [arithmetic].** Put λ(x)=∏_{p odd prime dividing x}(1−1/p). In a fixed odd class modulo d=2 or 4 the count in an interval of length L coprime to x≤2n is Lλ(x)/d+O(√n) by inclusion-exclusion with error ≤2^ω(x)≤2√x. Also

    Σ_{x≤2n} λ(x)⁻² ≤ 2n ∏_{p odd prime}(1+(2p−1)/(p(p−1)²)) < 18n.

Expand over squarefree divisors, upper bounding each count by 2n divided by the divisor. The sum of product increments is at most Σ_{j≥3}3/(j(j−1))=3/2, so the product is below exp(2)<9. Hence a set of labels with λ≤s+o(1) uniformly, after removing o(n) exceptions, has limiting count divided by n at most 18s².

**Step 4 [partition].** Write M for the missing evens in [1,2n]. Split them into E through n, Z above n with 2x selected, and G above n with 2x absent. Let A be the odd speeds in V. Call R all speeds outside 2[1,n] after removing {2x:x∈Z}. On a subsequence use lower-case letters for limits of counts divided by n. The size bound gives

    a≤r≤e+g.

At n<q<2n only residues 0,±1 of vb modulo q can hit. For t∈G at order q=t there is no selected multiple since 3t>3n. Only odd speeds can hit, each at most two primitive numerators. Since φ(t)=tλ(t)/2, almost every t∈G has λ(t)≤4a+o(1), hence g≤18(4a)². Here and below “almost every” discards o(n) labels by Markov, leaving uniformly o(n) misses per label. For trials inverting x<q the index recovers x, justifying this use also.

**Step 5 [entry to the small regime, uses 3–4].** Take d=2⁻²⁰. For x∈E with x≤(1−d)n, invert x at every coprime odd q in ((2−d/2)n,2n). Only q,q±x remain because 2q−x>3n. Each selected odd can serve at most three trials for fixed x. Thus dλ(x)/4≤3a+o(1) for almost every such x. By Step 3,

    r ≤ d+18(12a/d)²+18(4a)² < 2d.

**Step 6 [two residue classes, uses 3–5].** For all x∈M with x≤3n/2, invert x at coprime odd q in (7n/4,2n). Besides x the only possible labels are

    q, q−x, q+x, 2q−x,

since 2q>3n, and 2q−x>2n. Write m₄,m₂ for limiting counts divided by n of all of M in classes 0,2 mod 4 respectively.
When 4|x, the last image is 2 mod 4 and cannot be in 2Z. All selected alternatives are in R. One speed serves at most four of these orders. Thus λ(x)/8≤4r+o(1). Above 3n/2 a missing even belongs to G and already has λ≤4a+o(1). So m₄≤18(32r)²≤r, the last inequality by Step 5.
When x≡2 mod 4 take only q≡x/2 mod 4. Now 2q−x≡0 mod 8. If this image is in 2Z it uses a missing multiple of four, with an injective map from q for fixed x. Therefore λ(x)/16≤4r+m₄+o(1), giving m₂≤18(80r)² including G as before. Hence

    r≤m₄+m₂≤133632r²,    r<2⁻¹⁹.

This forces r=0 and both m₄,m₂=0. The size bound completes the stability proof along every subsequence.

**Step 7 [measure and exact lists, uses 6].** Discard orders within ηn of n,2n, costing O(ηn²+n) indices. A miss on the remaining orders has margin ≥η/(2n) by integrality. Arcs of radius η/(20n²) around these reduced fractions remain strictly clear and are disjoint for small η. Send η down to zero.
For exact hits with |V|<n let k=|M|=o(n), so k>0 and fewer than k outsiders are available. For each missing 2i with 3n/4<i<n, order 2i has no multiple present. Thus k≥φ(2i)/2. For missing 2i, i≤3n/4, take odd coprime q in (max(3n/2,n+i),2n) inverting 2i. No retained 2j can hit, since q is odd and q>i+j. Each outsider v serves boundedly many orders by divisors of v,v±2i above n. All three integers are nonzero and of absolute value ≤5n. This gives k≫nλ(i)−O(√n), hence k≥c nλ(i) with some c>0 since λ(i)≥1/(1+log₂ n) by ordering prime factors. This applies also to the upper orders just considered. If any tested omission exists, at least k/2 do, and the reciprocal moment then forces k≫n. Only 2[1,n−1] remains. It reaches 1/n at 1/(2n) and never more by pigeonhole.

**Step 8 [scope].** The arithmetic and near-grid argument are adapted from native sprint2_even Steps 2,5 and sprint2_odd Step 11 and proved here. This statement is restricted to small total odd mass. It does not assert control by only upper odds at height 3n or unrestricted stability at that endpoint. The replay checks exact rows and constants.
