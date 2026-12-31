# Where the missing doubles of odd speeds must occur

Sprint 5, written against commit fd415a45. Both results are self-contained. All cardinalities in inequalities below are divided by n unless explicitly raw. Rounding changes limiting counts by zero.

**Step 1 [statements].** Take n→∞, V⊆[1,H] integral, H=⌊9n/4⌋ and |V|≤n+o(n). Write p for the measure of times with every ‖vt‖>1/n. For reduced 0≤b<q use either family

- Ordinary b/q with q<3n except n,2n. Hits require ‖vt‖≤1/n.
- Indexed P at b/q with q≤2n and Sⱼ at (b+1/(jn))/q with q≤n and j=1,3. Hits require ‖vt‖<1/n.

Assume o(n²) missed indices of one family, or p=o(1). A hole is an absent even h≤2n. Mark it free if h≤n or 2h is absent. Let m₀,m₂ count free holes of residues 0,2 modulo 4 respectively. Let w count selected odd labels together with selected labels ≡2 mod 4 above 2n. Then

    m₀ ≤ 39w/40 + o(1),     m₂ ≥ w/40 − o(1).                         (A)

Thus m₂=o(1) forces |V Δ 2[1,n]|=o(n). There is an upper-half strengthening

    If #{x≤n : x,2x both absent}=o(n) and
       #{n/2<x≤n : x odd, 2x absent}=o(n),
    then |V Δ 2[1,n]|=o(n).                                          (B)

For (B) it suffices to use P with n<q<2n together with S₁, or ordinary with n<q<3n excluding 2n. Hence under approximate complete doubling, at positive fractional distance from the doubled grid, linearly many upper odd labels must be present with their doubles absent. Sprint 4's sparse upper odd result concerns absent odd labels themselves. Neither statement here resolves the branch with both populations large.

**Step 2 [elementary preliminaries].** If p=o(1), discard ordinary orders within δn of n,2n,3n at cost O(δn²+n). A missed center of any other order has slack at least δ/(3n) by integer residues. Arcs of radius δ/(30n²) stay clear and are disjoint by reduced fraction spacing. Let δ↓0.

Use λ(h)=∏_{odd prime l|h}(1−1/l). For even h, coprime inputs in length L have count Lλ(h)/2+O(√n) by squarefree inclusion-exclusion. For arbitrary h the factor is φ(h)/h≥λ(h)/2. On any fixed scaled interval and fixed binary valuation, 1/λ has limiting law X=∏(l/(l−1))^{B_l} with independent Bernoulli variables of means 1/l over odd primes. Indeed finite patterns have the CRT proportions, while the empirical tail sum of reciprocal prime factors beyond P, divided by n, is ≤2∑_{l>P}l⁻² for h≤2n. This proves joint convergence with scaled position, independent of X. Arbitrary high valuations can be discarded at geometric cost. A positive density of labels has a positive subdensity with λ bounded below and h/n bounded below.

By independence, E X^i has factors 1+((l/(l−1))^i−1)/l. For i=1,2 the increments are at most 1/(l(l−1)),3/(l(l−1)) respectively. Multiply through 8192, bounding the remaining product by 1/(1−sum of increments). The verifier obtains E X<162/125<13/10, E(X−1)²<1/5.

**Step 3 [pair exclusions for A].** Apart from o(n) exceptions, x≤3n/8 or 3n/4<x≤n implies x or 2x present. Above 3n/4 use P or ordinary at q=x<n, where only multiples hit and a failure loses φ(x) indices. Below (3/8−δ)n use ordinary orders H+2x<q<3n coprime to x with inverse x. Only x,2x hit by residues 0,±x,±2x. For indexed tests S₃ at order x allows only x,2x and v>3n−3x with bv≡−1 mod x, since |v/3−in|<x and bv≡−i mod x require i=0,1. Every unit in the last min(x,δn) positions through 3n−3x gives a separate residue for which that alternative is impossible. In both versions a positive fractional population of offending x supplies Ω(n²) misses by Step 2. Let δ↓0.

**Step 4 [odd blockers at a missing even label].** For any hole a≤n, invert a at every odd order q coprime to it with max(2n−a,n+a/2)<q<2n. After a only q−a,q,q+a,2q−a occur, clipped at H. Indeed these are the lifts of residues 0,±a. The three odd ranges are disjoint since the q interval has length ≤a. They are above n/2. The even image exceeds 2n and is ≡2 mod 4 if 4|a. If a≤n/2 every image is odd and above n. Thus the selected alternatives cost at least

    λ(a) min(a/(2n),1/2−a/(4n)) − o(1)                              (1)

after normalizing. Each such P or ordinary index determines a by inversion. Here and below prices apply uniformly after deleting o(n) exceptional pivots, by averaging the o(n²) failures. We never add prices across pivots. For n/2<a≤n one may insist on odd images only by taking also q>(H+a)/2. The resulting price is at least 3λ(a)/16−o(1), since both a/n and 2−(9/4+a/n)/2 are ≥3/8.

**Step 5 [the two lifts at a missing even order].** The evens hit t iff the halved even list hits s=2t. If they miss, the two lifts s/2,(s+1)/2 have separate odd requirements since an odd speed changes by a half. For free h≡0 mod 4 with n<h<2n, write t=h/n hereafter as a position. If t>4/3, take all coprime x<h/2 and invert x at order h. These include the two lifts up to sign, pairing x with h/2−x. The only remaining residues ±x are odd and disjoint across x. This costs λ(h)t/4−o(1).

If 1<t≤4/3, use all coprime x in (0,2n−h], omitting 2h+x=3n. In the following table delete h,2h throughout, and clip above H.

    x≤h−n                 invert x at h                  x, h−x, h+x, 2h−x, 2h+x
    x>h−n and 2h+x>3n     invert x at h+x                x, h+x, h+2x
    x>h−n and 2h+x<3n     invert h at 2h+x (ordinary)    x, h+x, 2h+x, 2h+2x
                          S₁ at h−x, bx≡−1 (indexed)     x, h+x, 2h+x

Ordinary lists use residues through ±1 below 2n and through ±2 above. In S₁ put d=h−x. Require |v−in|<d, v≡ix mod d. Only i=1,2,3 can contribute since no positive multiple fits band zero. The first two bands allow x,h then h+x,2h, using h+x<2n. In the third, h+2x<3n−d and 3h>H, leaving at most 2h+x. The reduced index recovers (h,x) within each line, since x∈(n−d,n] for S₁. For ordinary order 2h+x the inverse is h.

For fixed h, the odd x are below n, h−x in [n,h), h+x in (h,2n], 2h−x above 2n through 2h and 2h+x above 2h. Both extra even images are ≡2 mod 4 and above 2n, since h+2x>6n−3h≥2n in its line. After clipping, h+2x occurs only for h>5n/4, when 2h>H. Thus the even image ranges cannot collide. Thus all alternatives are disjoint. The full price in w is

    λ(h)R(t)−o(1),   R(t)=max(t/4,1−t/2).                             (2)

The threshold 4/3 comes from permitting the extra even label above 2n in the second line. For the predecessor h/2, (1) has price λ(h)(1−R(t))/2. On (1,2) the function R has uniform density 6 on (1/3,1/2).

**Step 6 [proof of A].** Pass to limits. At a fixed mark X put u=wX. Measure available positions of free multiples of four in units of their own density 1/4. For u<1/4 only a/n≤2u is eligible by (1),(2). For u≥1/4, positions through 3/4 contribute at most 1/2. Indeed within the multiples of four, each doubling chain through 3/4 can lose at most alternate positions starting with its root by Step 3. The even valuations 2,4,… have total relative frequency 2/3. Positions in (3/4,1] together with their doubles contribute at most 1/4 by Step 3. These doubles are precisely the high positions above 3/2 of valuation ≥3. The remaining high range is charged by (2), taking half density above 3/2. Thus total length is at most

    3/4 + min(1/3,(2u−2/3)₊) + min(1/6,(4u−4/3)₊) + min(1/4,(2u−3/4)₊) ≤ 3u.

Check at 1/4,1/3,3/8,1/2 and then the constant tail. These counts apply mark-by-mark by Step 2, since doubling preserves λ. More formally use chains with fixed top valuation and top position, truncate valuations, and count allowed positions by their necessary price inequalities relaxed by ε. Removing exceptional missing labels only reduces counts by o(n), with one endpoint per forbidden pair also removable. Let ε↓0. All moving boundary equalities are null under position times mark by nonzero slopes. The division at u=1/4 can use the larger estimate there. Applying E X<13/10 gives m₀≤39w/40. Also w≤m₀+m₂+o(1), since each nonfree high hole has a separate selected double divisible by four above 2n. This proves (A).

If m₂=o(1), then w=o(1). Any nonfree high hole h satisfies n<h≤H/2. Invert h at all coprime q in ((H+h)/2,2n). Apart from h only q,q±h survive, all odd and disjoint across q. Hence these holes too are o(n) by Step 2 and averaging. The size bound now forces the doubled grid.

**Step 7 [two budgets for B].** Assume the two additional hypotheses in (B). Count all holes in the even grid, including high ones irrespective of their doubles. They have no adjacent pair on any doubling chain after deleting o(n) exceptions. High holes of class 2 mod 4 can be discarded. Define W as the count of all odd speeds and all even speeds above 2n. Let Z omit from W the odds ≤n/2. Then W is at most the total hole count up to o(1). Z is at most the count of holes divisible by four up to o(1), because each missing a≡2 mod 4 through n forces the distinct selected odd a/2 off o(n) exceptions.

Let r count high holes h divisible by four with 2h selected. Thus 0≤r≤1/32+o(1). Write W'=W−r, Z'=Z−r. The corresponding budgets count only free holes. They still pay (2), since the r removed speeds are divisible by eight. The gross Z pays (1) for every low hole. The net Z' pays (1) for low holes divisible by four and for all a≤n/2. It pays at least the odd-only price in Step 4 for every other low hole. Work with subsequential limits throughout.

**Step 8 [chain calculation].** Index chains by their unique top h∈(n,2n], of valuation j≥2, with members h,h/2,… down to valuation 1. Chains with j=1 have no retained holes. The absolute density at top valuation j is 2^(−j−1). At each mark X put v=W'X, u=ZX and L=min(4u,1). Free high eligibility requires R≤v, predecessor eligibility R≥1−2u. Their respective first-set and union lengths in t=h/n are

    H₀=min(1,(6v−2)₊),    U₀=min(1,H₀+(12u−3)₊).

For gross counts also allow any top t≤9/8, the only range with a possible selected double. The corresponding upper lengths are

    H₁=1/8+min(5/24,(2v−2/3)₊)+min(2/3,(4v−4/3)₊),
    U₁=min(1,H₀+(12u−3)₊+min(1/8,(9/8−4u)₊)).

Indeed a new top not already predecessor-eligible must satisfy t>4u on that first eighth. The symbol Uᵢ here is only a length.

For W count a chain of length d=j, and for Z one of length d=j−1, omitting its bottom. Below the first two positions the maximum with no adjacency is max(0,⌊(d−1)/2⌋). When u<1/4 the predecessor is ineligible, and the lower count comes only from positions ≤2u by (1). Over all chains it is at most 2u/3 for W and u/3 for Z by taking alternate valuations starting at 1 and 2 respectively. For u≥1/4 use the full lower count through 1/2, namely 1/6 and 1/12. Together these give L/6 and L/12.

An eligible top adds at most one. If just the predecessor is eligible it adds at most one for d even and zero for d odd by the chain maximum on d−1 positions. In this case u≥1/4, so the comparison with the full lower maximum applies. Total top density is 1/4, with even j of density 1/6 and odd j of density 1/12. As in Step 6 the counts are valid after integration with the mark. Thus, writing

    Fᵢ=E(2L+Hᵢ+2Uᵢ)/12,      Gᵢ=E(L+2Hᵢ+Uᵢ)/12,

we get W≤min(F₀+r,F₁), Z≤min(G₀+r,G₁). In particular W≤5/12, Z≤1/3.

**Step 9 [exact iteration].** Suppose W≤a,Z≤b. For 0≤j<32 take j/1024≤r≤(j+1)/1024. In the formulas use v=max(0,a−j/1024)X and u=bX. All functions are nondecreasing, including U₁ since the lost term beyond u=1/4 has slope −4 compensated by +12. Condition X on primes through 19 with finite product c and E[X|c]≤kc, k=(162/125)/E c. Evaluate at X=c. Use min(1,4uk) for the conditional L bound, and add respectively

    6v(k−1) for Hᵢ,    (6v+12u)(k−1) for Uᵢ,

capping at one. This follows by summing the maximum slopes for increasing X and using X≥c. Sum against the 128 CRT probabilities, then apply Step 8 with the upper endpoint for the additive r. Maximize each bound over all j and round up to multiples of 1/10240000. Starting just above (5/12,1/3), verify.py gives after 27 iterations

    (W,Z) ≤ (915202,624461)/10240000 ≤ (9/100,1/16).

**Step 10 [net conclusion].** The same bounds hold for W',Z'. Free top holes require X≥1/(3W'), at total density ≤1/4 before this condition. In (1/2,1] all even holes require X≥3/(16Z'), and multiples of four require X≥1/(4Z'), by Step 7. The respective initial densities are 1/4 and 1/8. For a threshold X≥1/(cY) with Y≤b and cb<1 the fraction is ≤c²bY/(5(1−cb)²) by Step 2 (zero when Y=0). Through 1/2 the Step 8 alternate counts with Z' give upper bounds 13Z'/15 and 13Z'/30. Adding, with the verifier's rational coefficients,

    W' ≤ (405/5329)W' + (16/15)Z',     Z' ≤ (405/5329)W' + (43/90)Z'.

Consequently Z'≤W'/6 and W'=0. This forces w=0. Low holes of class 2 mod 4 are negligible by Step 7 since each costs a different odd speed, and high ones are negligible by hypothesis. Now apply Step 6, proving (B).

**Step 11 [scope and checks].** Compare native/replays/sprint2_even Step 3 and Sprint 4 profile Step 3 for the short-order sweeps. The new feature is the pairing of prices on a chain, paying the even tail in the lift calculation and using two budgets for the same mark. No binary profile hypothesis as in THM_BINARY_CONTACT, chart estimates of THM_W80A_UNIT_CELL_SURPLUS or independent odd-place selection are assumed. No result outside this proof is a logical input. The verifier checks finite blocker lists, controls, analytic coefficients and the iteration, not the limiting argument. Halving evens and simply retaining odds fails as an auxiliary cover already on [1,12], giving p=101/1485 at n=12. No claim of priority or closure of the general open bridges.
