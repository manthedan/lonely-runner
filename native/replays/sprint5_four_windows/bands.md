# Four forced intervals and a chain count for sparse upper evens
Sprint 5 proof of THM_S5_FUSION_BANDS, copied unchanged as the proof that section_b.md modifies. Its verifier is in the package of that card; chain.py here recomputes its scalar table independently.

**Step 1 [theorem].** As n→∞ take V⊆[1,H] integral, H=⌊9n/4⌋, |V|≤n+o(n). Assume o(n) missing evens in (n/2,n], o(n) selected multiples of four in (n,2n] and o(n) selected speeds above 2n. Then |V Δ [1,n]|=o(n) under any one condition below. Use reduced 0≤b<q.
- Ordinary b/q through q<3n except n and 2n, hits at distance ≤1/n, o(n²) misses.
- Indexed b/q through 2n and (b+1/(jn))/q through n with j=1,3, hits at distance <1/n, o(n²) misses.
- Measure o(1) of times with ‖vt‖>1/n for every v∈V.

There is no hypothesis on lower omissions or doubling. In particular in the sparse upper-even omission branch away from the first grid one must spend Ω(n) selections on the union of those two high regions.

**Step 2 [cleanup].** Measure implies ordinary. Remove orders within ηn of n,2n,3n at cost O(ηn²+n). At other misses integral residues give margin ≥η/(3n), so arcs of radius η/(20n²) are clear and disjoint by reduced fraction spacing. Send η↓0. Now delete the two sparse high sets. Each deleted speed v hits O(n) indices. In fact at q it needs bv≡−i mod q with |i|≤5 by the hit radius and shift. For i≠0 at most |i| solutions occur. The zero case sums to at most Σ_{q|v}φ(q)=v. Hence use height 2n and no high multiples of four.

Write λ(x)=∏_{odd prime p|x}(1−1/p). A compatible class modulo d=2 or 4 has Lλ(x)/d+O(√n) partners coprime to x in length L unless both classes are even, by inclusion-exclusion over odd primes and divisor pairing. On fixed scaled intervals in these classes λ converges in distribution to Λ=∏_{p odd prime}(1−1/p)^{I_p}, independent Bernoulli bits with Pr(I_p=1)=1/p. Finite products follow by CRT and the tail sum of reciprocal prime divisors beyond P has mean O(1/P) by counting multiples. Thus any linear set of labels has a linear subset with λ bounded below. Throughout, in any bounded-reuse family of trials, all but o(n) pivots have o(n) misses uniformly by averaging. Pass to subsequences as needed.

**Step 3 [pairing].** Discard the O(1) boundary labels n/4, n/2, 3n/4 and n throughout Steps 3–6, including the ordinary exclusion of order n. For all but o(n) integers x≤n one of x,2x is present. Below n/4 ordinary inversion of x at coprime orders 2n+2x<q<3n leaves just x,2x by residues 0,±x,±2x. In indexed S₃ at order x the condition |v/3−in|<x, bv≡−i mod x allows only i=0 and the same two speeds. A linear set of failures costs Ω(n²) misses by Step 2 after trimming small x. From n/4 to n/2 use the upper even assumption on 2x, and above n/2 only odd omissions matter. Above 3n/4 invert at order x in the sense of taking all φ(x) reduced numerators, since only multiples hit.

For odd n/2<x<3n/4 take 29n/10<q<3n, q≡2 mod 4 coprime to x. Set h=q−2x. Ordinary inversion of x at q leaves x,2x,h since h+x>2n. In indexed S₃ at x take bh≡−1 mod x. Only i=0,1 are possible and the i=1 label must exceed 3n−3x and be congruent to h modulo x. The preceding representative h−x is too small, leaving h only. But h>n is divisible by four. These trials recover x,q within each family since q ranges over less than x positions at fixed x. Step 2 excludes linear failures.

Write A for omissions through n/2 and let w be a subsequential limit of the number of selected odd speeds above n divided by n. Reserve one distinct high even for each paired omission in (n/2,n]. Then w≤liminf |A|/n by size.

**Step 4 [common rows].** For coprime 0<x≤n/2 and n<h<2n use the rows below, omitting h=n+x, 2h+x=3n, h+x=2n and clipping at 2n. Inverting r at q means br≡1 mod q.
    
    h>n+x                        invert x at h           x,h,h+x,h−x
    h<n+x and 2h+x>3n            invert x at h+x         x,h,h+x
    h<n+x and 2h+x<3n ordinary   invert h at 2h+x        x,h,h+x
                        indexed  S₁ at d=h−x, bx≡−1    x,h,h+x

In the second row h+x<2n and h+2x>2n since x>n/3 there. The ordinary third row uses residues 0,±h,±2h. In S₁, |v−in|<d, v≡ix mod d allows i=1,2 only. In band 1 only x,h can occur since 2h−x>n+d. In band 2 one has 2x<2n−d, leaving h+x since 2h>2n. Each index recovers the pair within each row. In S₁ use n−d<x≤n/2 and d>n/2. The first row also holds at n/2<x<n.

**Step 5 [even price].** For a retained omitted even x≤n/2, put t=x/n. With odd h all alternatives are odd above n. Any selected odd covers at most three h. Also h in (n,n+x) and (n+3x,min(n+4x,2n)) have disjoint lists across all such h because h can differ by x or 2x only in a collision. Thus

    λ(x) L(t) ≤ 2w+o(1),      L(t)=max(1/3,t,min(2t,1−2t)).

Indeed the two intervals have total scaled length t+min(t,(1−3t)₊).

**Step 6 [odd prices].** At a retained omitted odd x≤n/2 in class p mod 4 first take h≡0. The required odd alternatives h±x are distinct across h by their residues, giving λ(x)≤4w+o(1). Write g_p(u) for the limiting selection density of class p at scaled position 1+u, normalized within class, 0<u<1. These densities exist on further subsequences by weak compactness and domination by length. Hence 4w=∫(g₁+g₃).

For omissions in class p approaching position t and mark m, the following densities are ≥m almost everywhere on the indicated intervals.

    g_p         (t,2t), (1−t,1)
    g_{−p}      (0,t),  (1−2t,1−t)

In (n,n+x), h≡0 forces h+x and h≡−p forces h. In (2n−x,2n), h≡0 forces h−x and h≡p forces h. Count on any compact subinterval with Step 2, then differentiate. Each union has length min(2t,1−t). Therefore m≤2w/min(2t,1−t). For t>1/4, if both classes have limiting missing marks at t, the smaller is ≤2w because the two layouts together fill both unit intervals.

More formally take weak limits of retained omission counts divided by n in position and mark for the two classes. Every point of either support is approached by such pivots on this subsequence. At each t take the largest mark on each compact support fibre, or zero for an empty fibre. These functions are measurable by compact projection. The larger and smaller bounds thus hold pointwise on (1/4,1/2).

**Step 7 [packing].** In (1/4,1/2) each odd root has no further descendant through 1/2. For each t the two class omission measures are dominated by dt times the law of Λ divided by four by Step 2. By Step 6 the combined density is bounded by

    (D(2w/min(2t,1−t))+D(2w))/4,      D(y)=Pr(Λ≤y).

For remaining odd roots t form the chain t,2t,… through 1/2. Discard one endpoint of each exceptional adjacent omitted pair and all exceptional pivots, losing o(n) omissions. The shared mark must be ≤4w at an omitted root, ≤2w/L(s) at an omitted even descendant s, up to vanishing errors. These are upper bounds on eligibility only. For small w all cutoffs are ≤6w so |A|/n≤D(6w)/2+o(1) in the limit. The second moment below gives w≤36w², excluding 0<w≤1/64.

**Step 8 [directed distribution].** The second moment of 1/Λ has factors 1+(2p−1)/(p(p−1)²). Multiply through 4096 and bound the tail by 1/(1−3/4096) by summing 3/(p(p−1)) over integers. This gives <2. Use M=8192. Start 10³⁰ units of mass at M. For each odd prime p≤4096 move a rounded-up 1/p fraction from bucket k to ⌊k(p−1)/p⌋ in increasing k. Common uniforms give a lower bound on the truncated product, scaled by M. For Y=Σ_{p>4096}I_p/p, the sum of reciprocal prime squares in this range is ≤1/(3·4090), using blocks of six from m=4097 with at most two primes, bounded by 2/((m−1)(m−7)) and telescoping. Convexity gives E[4^(4096Y)]≤exp(3·4096/(3·4090))<3. Thus Y>1/512 costs ≤3/65536. Otherwise Λ is at least 511/512 times its truncation. The verifier uses cumulative mass through ⌊512k/511⌋ plus this error, capped at 1 and 2(k/M)² then rounded up to units 1/M for D(k/M).

**Step 9 [finite scalar check].** For j=1,…,11 use 64 equal bins per root interval (2^(−j−1),2^(−j)). The omitted smaller roots and all their descendants cost at most 13/8192 by summing 2^(−j−2)j over j≥12. On each bin round all prices (multipliers of w) upward by using the lower endpoints for increasing factors and upper endpoints for decreasing factors in the denominators. For j=1 use Step 7's two prices, otherwise the true chain length j. On each chain add eligible positions by decreasing price. With current indicators e_i the largest independent set has recurrence a_i=max(a_{i−1},a_{i−2}+e_i) starting at two zeros. Thus each increase at price r costs at most D(rw) times the bin length divided by four for that class. Indeed each increase counts only roots with mark ≤rw up to vanishing error, so the closed threshold bound follows by weak convergence. No independence of different omissions is used.

For (i−1)/1024<w≤i/1024, 17≤i≤512, use the upper endpoint in D, rounding arguments up to the next mesh point or capping at one. Over all 496 cases the largest total bound minus the lower endpoint is −3891/1048576 (verify.py). This contradicts Step 3 unless w=0.

**Step 10 [conclusion and provenance].** Now A is negligible by Step 7. For any missing odd x above n/2 take h≡x mod 4 in (n+x,2n) in the first row. Only h can remain since h−x is a high multiple of four and h+x>2n. By Step 2 and trimming near n, there are only o(n) such x. Size proves the conclusion on every subsequence. The common rows adapt Sprint 5 ordinary.md Steps 2–3 (THM_S5_ORDINARY_SPARSE_EVENS) and reflection Step 5. The sieve adapts Sprint 5 upper Step 11. The four forced intervals and chain packing are combined here. The argument leaves open linear selections above 2n or in the high class 0, and does not resolve a native bridge.
