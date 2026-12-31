# Missing almost every upper odd label forces the doubled grid

Sprint 5, written against commit fd415a45. No priority claim.

**Step 1 [statement].** Let n→∞, C=9/4, V⊆[1,⌊Cn⌋] integral, |V|≤n+o(n). Suppose V contains o(n) odd integers in (n/2,n]. Use reduced 0≤b<q. Either of the following families may have o(n²) missed indices.

* Indexed. Test b/q with n<q<2n and (b+1/(jn))/q with q≤n, j=1,3. A hit requires ‖vt‖<1/n for some v∈V.
* Ordinary. Test b/q with n<q<3n, q≠2n. A hit requires ‖vt‖≤1/n.

Then |V Δ 2[1,n]|=o(n). The same holds if the measure p(V) of times with all distances >1/n tends to zero. No doubling hypothesis is imposed, even on odd labels.
For all sufficiently large n, lists of size <n selecting fewer than cn upper odds, for some absolute c>0, miss an indexed test **including order 2n** and miss an ordinary test unless V=2[1,n−1]. The exception has best clearance 1/n.

**Step 2 [counts and marks].** Use positions scaled by n, integer arithmetic for residues. Write λ(x)=∏_{odd primes p|x}(1−1/p). On any interval of length nℓ, inputs coprime to x=O(n) in a compatible class modulo d=2 or 4 number nℓλ(x)/d+O(√n), by inclusion-exclusion with error ≤2^ω(x)≤2√x. Compatibility requires odd inputs for even x.
Within each class, in any fixed scaled interval, λ has limiting law Λ=∏_{p odd prime}(1−1/p)^I_p for independent Bernoulli bits of means 1/p. Indeed finite patterns have the product law by CRT, and primes above P cost O(n/P) in total reciprocal prime sums. This also gives product measure dt times the law in joint position and mark, with normalization d/n. Step 11 gives D(z)=Pr(Λ≤z)≤min(z,2z²) for 0≤z≤1.

**Step 3 [elementary trials].** In displays scale all lengths including orders by n, so 1 means n and the cutoff is C. Each pair of integer parameters must be coprime. At an order q in (1,2) the blockers for numerator inverse to x are 0,±x modulo q, for either convention. All lists are clipped at C. With x∈(0,1) and h∈(1,2) the following include all blockers besides x.

    P   h>1+x                       h−x,h,h+x,2h−x,2h,2h+x
    L   h<1+x and h+x<2             h,h+x,2h,2h+x,2h+2x
                                    plus h+2x if 2h+x>3
    Q   1/2<h−x<1, 2h−x>2, 2h>C     h,h+x,2h−x      (x even, h odd)

P and Q invert x at order h. In Q also allow h−x, an odd label in the assumed sparse interval. Its limiting density is zero. In both, 3h−x>C. For L when 2h+x>3 invert x at h+x. When 2h+x<3 the ordinary test inverts h at order 2h+x, giving residues 0,±h,±2h. The indexed test uses the first shift at order q=h−x and bx≡−1 mod q. Then v≡ix mod q and |v−i|<q for i=1,2,3 (the zero band admits no positive multiple). The first band gives x,h since x≤1<h. The second gives h+x,2h since 2x<2−q and 2h+q>2. The third can only add 2h+x since h+2x<3−q and 3h>C.
The single switch 2h+x=3 may be ignored for integer counts. For Q the sparse label may equivalently be deleted from V in advance. Any o(n) deleted labels spoil only o(n²) coprime trials in a fixed family when they occur as nonconstant linear forms, by boundedly many preimages per label per one free coordinate.

**Step 4 [even orders and missing pairs, uses 2–3].** Let G be the even t in (1,2) with neither t nor 2t selected. At order t invert any odd h∈(0,t) prime to t. Besides t and 2t one gets

    G    h,t−h,t+h,2t−h,2t+h,3t−h.

For t>3/2 away from both endpoints 3/2,2, a whole neighborhood of t/2 has h,t−h upper odd, with the rest clipped. Hence only o(n) such t are absent. Indeed a positive proportion would include linearly many with λ bounded below by Step 2, yielding Ω(n²) misses after the sparse-label cost. Trim the endpoints and take limits. For t∈G we also use

    R    t<h<2, 2h−t>2              h,h−t,h+t,2h−t

by inverting t at order h. Here 2h>C, 3h−t>C. Finally L with x odd and h∈G allows only x,h+x,2h+x,2h+2x and the conditional h+2x after dropping h,2h.

Let U consist of x∈(0,1) missing together with 2x. Then U below 3/8 has size o(n). For the ordinary tests invert x at orders C+2x<q<3. Only x,2x can hit. For the indexed tests take the third shift at order x. Besides x,2x the only possibilities satisfy v>3−3x and bv≡−1 mod x by |v/3−i|<x, i=0,1. Take bh≡−1 for max(3−4x,C−x)<h≤3−3x. There is no lift. In each version the trial length is bounded below on compact subintervals of (0,3/8), so Step 2 applies. For x∈U in (3/8,3/4) use

    T    max(1,3−3x)<h<3−2x         h,h+x.

The third shift with bh≡−1 mod x has no lower lift, and h+2x>C. The ordinary test inverts x at order h+2x∈(C,3), giving the same alternatives to x,2x.

**Step 5 [index reuse and limiting profiles, uses 2–4].** Each family uses indices with bounded multiplicity. Inversion in (1,2) recovers the inverse, and likewise the inversions above 2. For the first shift x is unique in (1−q,1] in its congruence class. For the third, the h interval has length at most x. Thus for either coordinate as fixed pivot, remove o(n) exceptional pivot values so the remaining trials at each pivot have uniformly o(n) failures, by Markov. This also covers removal of the Q alternatives. These removals from pivot counts do not change limiting densities.

Take subsequential weak limits in position and mark for every indicated set. Use normalization 2/n within a parity and 4/n within a residue modulo four, hence densities in [0,1]. Write

    E(x)     missing evens on (0,1), with E4,E2 for classes 0,2 modulo four
    G(t)     density of G on (1,3/2)
    O(x)     selected odds on (0,C), zero on (1/2,1)
    W(t)     selected evens on (2,C), with W4,W2 as for E
    Z(t)     missing evens with selected double on (1,9/8)
    U,UO     even and odd densities of U on the ranges used below.

Use upper-case symbols also for bin means. For an omission type let its mark be the essential supremum of λ in the conditional limiting submeasure at that position, zero if empty. Use EM,GM for E,G, m4,m2 for the two subtypes of E and OM for absent odds. By domination by Step 2's product measure the density is ≤D(mark). EM=max(m4,m2) almost everywhere. In particular E4 and E2 are each ≤D(EM). For almost every position with nonempty submeasure the pair of position and mark is in the joint support, by a countable basis and closedness. Thus there are retained pivots approaching this pair along a subsequence.

**Step 6 [local inequalities, uses 5].** Fix such a pivot t and let the other input h vary in an open trial region, always odd for the tests below. For alternative forms ah+bt with a≠0 the mark at t is bounded by the sum of

    |a| F(ah+bt),

where F is the appropriate parity selection density, zero beyond C. This holds whenever all images are Lebesgue points. Count trials near h at the approaching pivots by Step 2. Each map is injective and we bound its successes by all selected speeds of the proper parity on the image interval, allowing vanishing drift of the endpoints. Shrink the interval after taking the limit. When a=2 and the output class modulo four is known we may replace 2F by the density in that class, by normalization. An even image in (1,3/2) may use 1−G as its upper bound.
For T at an odd pivot in (3/8,1/2), use instead inputs in each fixed even class modulo four with 2<h<3−2t. Then h+t>C. Thus UO(t)≤W4(h),W2(h) since the mark dominates UO. For T at even pivots use odd inputs and bound U by the mark. All assertions are trivial for empty submeasures.

**Step 7 [budget, uses 4–5].** Let N=24, H=9N/4=54. Bin i means (i/N,(i+1)/N). Ignore finitely many endpoints. In model.py variables are means for these bins except as in Step 10. The size inequality is

    Σ O + Σ W ≤ Σ E + Σ G + Σ Z.

Indeed the right side counts all missing evens through 2 up to o(n), while the left counts all speeds outside the doubled grid, with the same normalization. Also 2E=E4+E2, 2W=W4+W2. For t in (1,9/8), 2t is divisible by four and doubling bijects the even labels to this class. Write ⟨F⟩ᵢ=(F_{2i}+F_{2i+1})/2. Then Zᵢ≤⟨W4⟩ᵢ≤1−Gᵢ. The code also uses Zᵢ≤1−Gᵢ, Zᵢ≤2⟨W⟩ᵢ and Gᵢ+⟨W⟩ᵢ≤3/2.

**Step 8 [paired counts, uses 4–7].** For i<12, odd roots give ⟨E2⟩ᵢ≤Oᵢ+UOᵢ, and even roots give Eᵢ+⟨E4⟩ᵢ≤1+Uᵢ. Set UOᵢ,Uᵢ to zero for i<9. For 12≤i<18, Eᵢ−Uᵢ≤2−2⟨G⟩ᵢ since each such missing even has a selected double and we may count all even labels outside G in the doubled interval. Here U and UO use normalization 2/n within their parity. Step 6 gives UOᵢ≤W4ⱼ,W2ⱼ,Wⱼ for 9≤i<12, 2N≤j≤3N−2i−2. For every such pair take Nt=i+u and Nh=j+1−u with 0<u<1. Then h>2 and N(h+2t)≤3N−1+u<3. At almost every u the pivot is good and h is a Lebesgue point of both classes, as required by Step 6. Integration preserves the full bin means, including the last j. The W inequality follows by averaging the two classes.

**Step 9 [integrated tests, uses 3–6].** With Nt=i+u and Nh=j+s u, 0<u<1, take integer s from ±1 through ±4, subject to endpoint checks in build(). In the table the first coordinate is the pivot. A swap interchanges x and h in Step 3.

    code     pivot, variable       test
    mod      even x by class, h    P,L,Q with class-specific even images, |s|≤3
    e        even x, h             P,L,Q
    ol       absent low odd x, h   P,L with h+x<3/2
    ohl      absent odd h, x       swapped P,L with 9/8<h<3/2, h+x<3/2
    e3       even U, h             T
    g        G, h                  G
    gl       G, x                  swapped L dropping h,2h
    gp       G, h                  R

For each image interval in bin units with integer endpoints l,r in increasing order, use the sum of its bin means times |a|/(r−l), or 1/(r−l) for class-specific doubled images. Drop lines with constant images unless clipped. Apply Step 6 since nonconstant images are Lebesgue points almost everywhere. A line on a trial boundary uses the limit from inside at fixed pivot, by averaging on one-sided intervals at those points. A Q image h−x approaching an edge of the sparse interval uses its zero density from inside. In L a possible extra is included if the maximum of 2h+x exceeds 3. The line test discards unpriced even bands. Thus no values along an arbitrary null line are inferred from a two-variable almost-everywhere assertion.

**Step 10 [simultaneous suprema, uses 6].** In each bin i through 3/2 take Pᵢ to be the essential supremum of EM (i<N) or GM (i≥N). It dominates the respective mean. Choose good positions tending to this supremal mark and pass to a limit Nt=i+θ, 0≤θ≤1. The same θ works for all tests of that bin. Empty bins may take any θ. Apply e or g,gl,gp from Step 9 at those positions, integrating Nh over (j,j+1) with the full interval eligible throughout the bin. For each image ah+bt let l,r be the ordered endpoints at θ=0. The factor |a| cancels the Jacobian, giving its integral in bin units on (l+bθ,r+bθ). The code skips rows with possible unpriced images.
For b=±1 introduce, per bin and selection variable v, the integral A of that density on its first θ portion (b=1) or last θ portion (b=−1). Then max(0,v+θ−1)≤A≤min(v,θ). For b=1 subtract the first portion at l and add it at r. For b=−1 add the last portion at l−1 and subtract it at r−1. For other b bound above by the full integral over (l+min(0,b),r+max(0,b)). These integrals vary continuously with θ. The simultaneous use of all Pᵢ is valid because the underlying selection densities are shared.

**Step 11 [directed law bounds, uses 2].** The first two moments of 1/Λ are below 13/10 and 2. Multiply factors 1+1/(p(p−1)) and 1+(2p−1)/(p(p−1)²) through 4096 in sieve(), then bound the product tails by 1/(1−u) for u=1/4096 and 3/4096 by telescoping over integers. Thus D(z)≤2z² and, by Markov on 1/Λ−1, D(z)≤z for z≤3/5. Write t=1−z. For 1/5≤t<2/5 avoid 3 and bound the remaining mean sum of reciprocal prime factors by 1/8 using all odd integers ≥5. Then Pr(Λ>z)≥(2/3)(1−1/(8t))>t. For 0<t<1/5 choose odd P within one of 1/t. Avoiding all odd primes through P has probability ≥1/√P by telescoping (1−1/j)²≥(j−2)/j. The remaining mean is ≤1/(2(P+1)), so Pr(Λ>z)≥1/(2√P)>t.
For M=8192 start 10³⁰ mass units at M. At each odd prime through 4096 move a rounded-up 1/p fraction of each bucket k to ⌊k(p−1)/p⌋, in increasing order. Common uniforms couple this to a lower bound on the truncated product. For Y=Σ_{p>4096} I_p/p one has Σ_{p>4096}1/p²≤1/(3·4090) by blocks starting m=4097+6j, with at most two primes and bound 2/((m−1)(m−7)) telescoping. Convexity yields E[4^(4096Y)]≤exp(3·4096/(3·4090))<3. Hence Y>1/512 costs ≤3/65536. Otherwise Λ is at least 511/512 times its truncation.
Therefore c[k]/M bounds D(k/M) by the cumulative mass through ⌊512k/511⌋ with this error, also using k/M and 2(k/M)². For z in ((j−1)/M,j/M] divide the unrounded bound by (j−1)/M for j>1, also using 1 and 2j/M, then take running maxima and round upward to bound sup_{0<z≤k/M} D(z)/z by r[k]/M.

**Step 12 [integer verification, uses 7–11].** The 18,070 rows in 2,041 variables have the form Rx≤b, 0≤x≤u. For objective e and nonnegative integer weights w,

    10¹⁴ e·x ≤ w·b + Σ uⱼ(10¹⁴ eⱼ − (wR)ⱼ)₊.

Each intermediate entry [i,k,w] proves Pᵢ≤k/M. Add bounds on the corresponding mean mark by k/M, on each density E4,E2 or G by c[k]/M, and on each such density by r[k]/M times the mean mark. They hold pointwise before averaging. The verifier checks 23 such entries and a final bound on Σ O using 4,114 positive multipliers in all. Thus a=∫O=lim 2|V_odd|/n≤27944/(24·10¹⁴)<1/200.

**Step 13 [collapse, uses 2,4–7,12].** For a missing even x≤1 invert x at odd coprime orders 13/8<h<2. Only h,h±x remain since 2h−x>C. Each odd speed serves at most three such trials. Hence (3/8)EM≤3a. For t∈G use 0<h<t/2 in G. The odd alternatives are disjoint over h by their residues up to sign, giving GM/2≤a. Both estimates follow first at retained pivots and then in the limit. Consequently

    a ≤ ∫E + ∫G ≤ 2(8a)² + (1/2)·2(2a)² = 132a²,

using Z≤⟨W4⟩ and the W cost (summed Z≤summed W). Thus a=0 and E,G vanish. To exclude even replacements Z, invert each missing even t in (1,9/8) at odd coprime orders 7/4<h<2. The other labels are odd since 2h−t>C. Again each selected odd serves at most three trials per t. Step 2 excludes a positive density of such t. This proves Step 1 by subsequences.

**Step 14 [measure and exact cases, uses 13].** In the ordinary family discard orders within η of 1,2,3 in scaled units, costing O(ηn²+n). Any remaining miss has margin ≥η/(3n) by integral residues. Arcs of radius η/(20n²) remain strictly clear and are disjoint by separation of reduced fractions. Let η↓0 to obtain the measure implication.
For exact covers of size <n selecting o(n) upper odds let m be the number of missing 2i, 1≤i≤n. Then 0<m=o(n), with fewer than m outside speeds. If i>15n/16, at order 2i only odd speeds can hit and each covers at most two numerators, giving m≥φ(2i)/2 (omit i=n in the ordinary case). Otherwise take odd coprime q in (n+i,2n), inverting 2i. No retained 2j can hit since q>i+j. Each outside speed v serves O(1) such q by divisors above n of the nonzero integers v,v±2i. Thus for every tested missing index, m≥c₀ nλ(i)−O(√n) with absolute c₀>0. As λ(i)≥1/(1+log₂ n) by ordering prime factors, m≫nλ(i) uniformly. The bound Σ_{i≤n} λ(i)⁻²=O(n) follows by nonnegative squarefree expansion and Step 11's product. If any tested omission exists, at least m/2 do, giving m≫n, impossible. Only 2[1,n−1] remains in the ordinary case. It attains 1/n at 1/(2n) and never more by pigeonhole. A sequence with c→0 proves the asserted uniformity.

**Step 15 [scope and provenance].** The lower-half packing in native sprint2_packing Steps 17–22 requires complete doubling. A Sprint 2 balance proof, not in this repository, allows a net o(n) excess of uncovered odd pairs over double selections. Here G and Z are priced separately with no such restriction. The opposite boundary in Sprint 4 wide assumes o(n) omitted upper odds. We adapt the G tests from native sprint2_even Step 3, the size argument of sprint2_odd Step 11, and local tests, disintegration and directed sieve from Sprint 4 profile Steps 3,7–12 and unpaired Steps 3–4. All necessary arguments and the adapted sieve are reproduced here. No external theorem is assumed. The regime with linear counts of both selected and missing upper odds remains open.
