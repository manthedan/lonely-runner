<!-- Sprint 9 (27 December 2026) source file round5/paircheck/one-hit.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# The one-hit input with no prescribed arcs

27 December 2026. Independent check of the precise case needed in the verdict and the rank deduction. I checked the local proof, Steps 1 and 4–8 specialized to r=0, and the ratio proof, Steps 1–6. Their provenance is recorded there. The arithmetic below is included to make the scope of this check explicit. I use no external estimate for large gcds. The more general localized statement is outside this review.

1. **Claim.** There is an absolute γ>0 such that for any sufficiently large n and any n−1 distinct positive integers, uniform t on the circle gives at most one hit ‖vt‖<1/n with probability ≥γ. Otherwise on a sequence tending to infinity the count N(t) has |{N<2}|=o(1). Since its mean is exactly 2−2/n, both positive and negative parts of N−2 have integral o(1). This removes the approximation and divisor exceptions of the general localized argument.

## Arithmetic needed at saturation

2. For each fixed A>0 only o(n²) ordered pairs have reduced height h(v,w)=max(v,w)/gcd(v,w)≤An. To see this first consider finite integer sets X,Y in [U,2U],[W,2W] with a proportion p>0 of marked edges of gcd ≥D. We check the dyadic estimate

       f = p^{5/2} |X||Y| D²/(U W) ≪ 1.

   If f≥c>0, we also need ≫_c |Y| members of Y lying in a set ξ·{a/b : 1≤a≤P, 1≤b≤Q}, ξ positive rational and PQ=O_c(|Y|).

3. Restrict to valuation slices i,j at a present prime l with an edge, dividing the two sets and lower endpoints by l^i,l^j respectively, and D by l^min(i,j). This eliminates that prime and introduces none. Among the finitely many states, including the original, maximize f z^{1/20} 1000^{-r}, where z is current divided by initial vertex-count product, and r counts present primes ≤L for a fixed absolute L to be chosen. Work in the maximizing state. Let α_i,β_j be proportions in the slices and μ_ij proportions of all marked edges. D²/(UW) gains l^{|i−j|} on restriction and p gains μ_ij/(α_i β_j). Thus, putting s=29/50 and λ=l^{-2/5},

       μ_ij ≤ C λ^{|i−j|} (α_i β_j)^s,

   with C=1000^{-2/5} for l≤L and C=1 otherwise. Empty cells incur zero. By Cauchy–Schwarz the sum without the factor C λ^{|i−j|} on each fixed diagonal is at most one. Since 1000^{-2/5}(1+2^{-2/5})/(1−2^{-2/5})<1 there is no present prime ≤L.

4. For each remaining prime choose m maximizing α_m β_m, and put x=1−√(α_m β_m). Off m each marginal has total mass ≤2x. The central diagonal contributes ≤(1−x)^{2s−1} by extracting the largest product to power s−1/2 and using Cauchy–Schwarz. Every off-diagonal sum before the geometric weight is O(x^s), by splitting according to which index differs from m and using the same inequality with that marginal restricted. Hence x≪λ x^s, so x≪l^{-20/21}. For both indices away from m the same estimate uses both small marginals, costing O(x^{2s}) after summing diagonals. For only one index away by ≥2 it costs O(λ² x^s). Thus the fraction with |i−m|+|j−m|≥2 is O(l^{-116/105}). The constants are absolute. Taking L large discards at most half the marked edges in total.

5. Write M for the product of l^m from these choices. At a retained vertex put v/M=a/b reduced, v*=ab. On any remaining edge at most one valuation per prime differs from that of M, so v* w* = v w/gcd(v,w)² ≤ 4UW/D². There are at most 2T vertices in X with v*≤T, since a²≤2UT/M and b²≤MT/U. At least p|X|/4 vertices have remaining degree ≥p|Y|/4. One has v*>p|X|/16. Its neighbors have w*≤64UW/(p|X|D²), giving the claimed box and p²|X||Y|D²/(UW)≤512. This bounds the maximum objective by 512 p^{1/2} z^{1/20}. Comparing to the initial objective proves Step 2's upper bound. When initial f≥c, both p and z are bounded below, and the current f is bounded below too. Hence the box area is O_c(|Y|) and the retained neighbor count ≫_c |Y|, also on undoing the divisions.

6. Apply this to dyadic bands of the original speeds with normalized sizes a_i=|X_i|/n. For bands i,j take D=max(2^i,2^j)/(An). The fraction of all n² pairs contributed is O_A(2^{-2|i−j|/5}(a_i a_j)^{3/5}). For a_i<ε sum by diagonal using (a_i a_j)^{3/5}≤ε^{1/10}√(a_i a_j) and ∑a_i≤1. The same holds for a_j<ε. Thus positive total density forces a single pair of bands contributing ≫n², with f bounded below. This gives ≫n labels in one rational box of area O(n).

7. Remove the prime-power parts of the two coordinates belonging to a fixed finite initial set of primes, and use the remaining ordered pair as key. The proportion coprime to the product can be made arbitrarily small, since the reciprocal Euler products dominate increasing initial harmonic sums. By periodic counting on the larger coordinate, which tends to infinity, the number of keys is less than a twelfth of the label count for a suitable set. Restrict both removed parts to ≤S for large fixed S. On each coordinate the loss is bounded by PQ times the tail over integers >S with prime factors in that finite set of the sum of their reciprocals, which tends to zero. Thus at least half the labels remain. Form triples inside the keys, discarding at most two per key. One obtains ≫n disjoint triples with all pairwise reduced numerators and denominators ≤S². Divide one reference speed by the lcm of its two denominators, which divides that speed. This represents each triple as integer multiples of a common integer with multipliers ≤S⁶. For each triple, that common integer times t of norm <1/(S⁶ n) forces three hits. Summing over the triples costs ≫1 in length. Pointwise the number of triggered disjoint triples is ≤(N−2)₊, contradicting Step 1. This proves Step 2's first assertion.

## Crossing an endpoint

8. For the largest ⌊αn⌋ speeds v use their terminal strips where vt modulo one belongs to ((1−ε)/n,1/n), taking 0<ε<1/2. Summed mass is αε−o(1). At each rational center keep the two widest full hit intervals, or all if fewer. At every t covered by a discarded interval the two at its center still cover t. Thus the total discarded strip cost is ≤∫(N−2)₊. Shift retained strips by ε/(nv) for each v. Their multiplicity has bounded second moment since the shifted intervals lie inside the kept full intervals doubled about their centers. Equal-center pairs cost at most twice the first moment. Distinct centers for v,w close enough to contribute differ by a nonzero multiple of gcd(v,w)/(vw), each with gcd(v,w) representations, giving O((v+w)/n) pairs of centers per pair of speeds, each costing O(1/(n max(v,w))). Summing costs O(1).

9. By Cauchy–Schwarz only o(1) shifted mass can land at N<2. Initially N>2 costs o(1) by N≤3(N−2) there. The owner v stops hitting. Hence on summed mass ≥αε−o(1) some new w enters. If z is distance after the old center and δ=ε/(nv), the new center measured from that old center lies in

       [z+max(1/(nw),δ−1/(nw)), z+δ+1/(nw)].

   The left endpoint of the entering interval must be at or after the starting point. The signed difference is positive and ≤2/(nv)+1/(nw). The range as z varies has length ≤l=δ+min(δ,2/(nw)), with each contributing pair of centers costing ≤m=min(δ,2/(nw)). Thus each speed pair costs at most (gcd(v,w)+vw l)m.

10. Nonzero differences force h(v,w)≥n/3, and the gcd term is at most 2/(n h(v,w)). Summing this term through An costs o(1) by Step 2, and above An costs ≤2/A. Take A arbitrarily large. The remaining term vw l m is ≤2ε²/n² for w≤v and ≤4ε/n² for w>v, using the two different bounds on m in the two products in the latter case. In the latter case both labels belong to the top group. Consequently αε≤2αε²+4α²ε. For instance α=ε=1/16 is impossible. This verifies the zero-prescription case.
