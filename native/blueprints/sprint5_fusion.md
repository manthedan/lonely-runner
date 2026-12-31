# Odd contact at three halves and the cost of unpaired omissions
Sprint 5, written against commit fd415a45.

**Step 1 [setup].** Let n→∞, H=⌊9n/4⌋, V⊆[1,H] integral, |V|≤n+o(n). Use reduced 0≤b<q. Assume o(n²) misses in one of the following families, or o(1) measure of times with all ‖vt‖>1/n.
- Ordinary b/q at 3n/4<q<n, n<q<2n and H<q<3n, with a hit if some v∈V has ‖vt‖≤1/n.
- Indexed b/q at 3n/4<q<n and n<q<2n, plus (b+1/(3n))/q at q≤n, with a hit if some v∈V has ‖vt‖<1/n.
In particular the full Sprint 5 families suffice. No first shifts or doubling hypothesis are required.

Let A,B be omissions through n in the lower (≤n/2) and upper halves. Let U={x∈B:2x∉V}, D={y∈B even:y>3n/4}, and O the odd speeds in V above n. Subscripts o,e denote parity. Use **raw** cardinalities. Write λ(k)=∏_{odd prime p|k}(1−1/p).

**Step 2 [results].** With c=62149/63210<1,
    
    |A_e|+|U_e| ≤ c |O| + o(n),            2|U_o| ≤ |O| + o(n),
    (1−c)|O| ≤ |A_o| + min(|U_o|,|D|) + o(n).                        (1)

There is a stronger alternative to the last bound. For an odd k with e=3/2−k/n∈(0,1/16) take odd x coprime to k in
    1/2+e < x/n < 3/4−2e,     y=k−x.
Count C(k) of these x with x∈U_o, y∈D, 2y∈V, k∈V, k+x∉V. Let M(k) count misses over these trials (before imposing membership) of the two tests in Step 8, with multiplicities. Uniformly in k,
    
    (1−c)|O| ≤ |A_o| + C(k) + M(k) + n(3e/2+(1−λ(k))/8) + o(n),       (2)
    Σ_k M(k) = o(n²).

If |A_o|=o(n), **any** of the following suffices for |V Δ [1,n]|=o(n).
- |D|=o(n), in particular |B_e|=o(n), or |U_o|=o(n).
- Σ_k C(k)=o(n²).
- One k per n as above with e→0, λ(k)→1, C(k)+M(k)=o(n). In particular k can be absent if M(k)=o(n).
Conversely if |A_o|=o(n) but liminf |V Δ [1,n]|/n>0, some δ>0 forces C(k)≥δn for **every** such k with e<δ, λ(k)>1−δ, M(k)<δn. Hence all these k belong to V, with Ω(n) distinct collisions at each, and only o(n) k can be exceptional due to M. The full sparse |B_e| branch with linear |A_o| remains open.

**Step 3 [counting].** Vanishing clear measure implies the ordinary assumption. Discard orders within ηn of n,2n,3n at cost O(ηn²+n). Every remaining miss has margin ≥η/(3n) by integral residues, so arcs of radius η/(20n²) there are strictly clear. They are disjoint by reduced-fraction separation. Send η↓0.
For m=O(n), coprime inputs in length L in a fixed class mod 2 or 4 number Lλ(m)/d+O(√n), with d the modulus, unless both inputs are even. Use inclusion-exclusion on odd primes with error ≤2^ω(m)≤2√m. On fixed scaled intervals and binary classes the limiting reciprocal mark is
    X=∏_{p odd prime}(p/(p−1))^{I_p},
the I_p independent Bernoulli bits of means 1/p. Indeed finite patterns have the CRT law and the empirical mean reciprocal-prime sum beyond P costs O(1/P) by counting multiples. In particular any linear set of labels contains a linear subset with λ bounded below, and λ>1−η has positive limiting proportion for fixed η>0 (avoid small primes, then apply Markov independently to the tail). One has E X<13/10 by multiplication of 1+1/(p(p−1)) through 401 with remaining factor ≤401/400 since the remaining increments sum to ≤1/401.

**Step 4 [unpaired tests].** Off o(n) exceptions U lies below 3n/4. At x∈(3n/4,n) only multiples hit at order x, so a failure costs φ(x)≥xλ(x)/2 indices. Also only o(n) pairs x,2x both lie in A. For x≤n/4 the third shift at x has only x,2x as blockers, by |v/3−in|<x, bv≡−i mod x. Ordinarily invert x at all coprime H+2x<q<3n, where residues 0,±x,±2x leave only x,2x. The length is ≥n/4 and inversion recovers x. Apply Step 3, trimming small x.

For n/2<x<3n/4 and h coprime to x with max(n,3n−3x)<h<3n−2x use
    T(x,h)    x, 2x, h, h+x, clipped at H.
Ordinarily invert x at order q=h+2x∈(H,3n). In the third shift at x choose bh≡−1 mod x. The same band condition as above permits i=0,1 only. For i=1 one needs v≡h mod x and v>3n−3x. The previous representative is too small and h+2x>H. In each family the index recovers x,h, since the h interval has length ≤x. Thus o(n²) trials fail in total.

**Step 5 [two prices].** At any omitted x≤n invert x at orders max(n+x,2n−x)<q<2n coprime to x. Only q,q±x can hit besides x, since 2q−x>H. The three ranges are disjoint over q and above n. For even x these alternatives are odd. In T at x∈U_e, h is odd and both h,h+x are odd above n, again disjoint over h. Each trial recovers the pair. By discarding o(n) pivots we have o(n) misses per remaining pivot uniformly, by Markov. For t=x/n we get
    x even omitted through n       λ(x) min(t,1−t) ≤ 2|O|/n+o(1),
    x∈U_e, 1/2<t<3/4              λ(x) min(t,2−2t) ≤ 2|O|/n+o(1).
These prices need not be added for different pivots.

**Step 6 [chain contraction].** Take a subsequential limit w of |O|/n. For each mark put z=wX. Among even omissions in A only positions through min(2z,1/2) qualify. At each odd root the even chain 2r,4r,… through this cutoff can lose at most alternate members, by Step 4. Its maximum uses valuations 1,3,5,…, of total density 1/3. Among U_e the eligible length in (1/2,3/4) is min(1/4,(3z−3/4)₊), by Step 5. Hence
    limsup (|A_e|+|U_e|)/n ≤ E f(wX),
    f(z)=(2/3)min(z,1/4) + (3/2)min(1/12,(z−1/4)₊).
For precision, first fix divisibility patterns through P. Outside O(n/(Pη)) exceptions λ is at least 1−η times its finite product. Remove the exceptions and one endpoint per forbidden low pair. Use the truncated X divided by 1−η with w increased by a positive error. Doubling preserves that finite pattern, whose density at each valuation is given by CRT. Truncate valuations at geometric cost. Take n→∞, then the error to zero, then P→∞ and η↓0 using continuity.

Condition on primes 3,5,7 with partial products r and probabilities a_r. The remaining factor is ≥1 with mean ≤K=312/301 by Step 3. Since f is 3/2-Lipschitz and capped,
    E f(wX) ≤ Σ a_r min(7/24, f(wr)+(3/2)wr(K−1)).
The right side is continuous piecewise linear from zero, constant eventually. Its only positive cuts are 1/(4r) and 1/(3Kr). At the 16 listed tests its maximum ratio to w is 62149/63210 (verify.py). This proves the first inequality.

**Step 7 [terminal costs].** Fix j approaching 3n from below, j/n→3, λ(j)→1, in either odd class mod 4. We may ensure o(n) failed T(x,j−2x) trials by Steps 3–4 and diagonalization in fixed neighborhoods. For x∈U_o below 3n/4 with j−x>H, these trials apply at h=j−2x whenever gcd(x,j)=1. Only o(n) x are lost by position and coprimality. Thus j−2x must be selected, in (3n/2,2n) after negligible endpoint losses. One j of each odd class pays two disjoint odd sets since j−2x≡j−2 mod 4. This gives 2|U_o|≤|O|+o(n).

Reserve the distinct 2x for x∈B∖U. Let R be the unreserved selected evens above n. Then
    |O|+|R| ≤ |A_o|+|A_e|+|U_e|+|U_o|+o(n).
Repeat the j argument with j≡2 mod 4. Since x is odd the gcd loss still vanishes. Each selected j−2x is divisible by four and can be reserved only by a member of D. Hence |R|≥|U_o|−|D|−o(n). This proves (1).

**Step 8 [collision test].** For k,x,y in Step 2, use T(x,2y) and invert x at k. Indeed y>3n/4, y<n, k+x>2n, 2k−x>9n/4 and 2k<3n. The first list is x,2x,2y. The second is x,y,k,k+x, because 2k−x>H. Both lie in the specified families. Their indices recover the pair within each construction, giving the sum bound for M.
If x∈U_o and both tests hit, 2y is selected. If y is present, 2y belongs to R. If y is absent, either k+x is selected, hence in R since it is even above 2n, or the pair contributes to C(k). For fixed k both payments are injective and their ranges are disjoint. Of U_o at most n(3e/2+(1−λ(k))/8)+o(n) labels are outside the trial set, by Step 3 on the full upper quarter and Step 4. Thus |U_o|≤|R|+C(k)+M(k)+n(3e/2+(1−λ(k))/8)+o(n), proving (2) by Step 7.

**Step 9 [conclusion].** If |A_o|=o(n), any stated alternative gives |O|=o(n). In the small total collision case select k by diagonalization as in Step 7. Now |U_o|, |U_e|, |A_e| and |R| are o(n), as is |B_e| by Step 5 and trimming near n. For x∈B_o in Step 5 take q≡0 mod 4. Then q±x are odd above n and q itself must use R or a double of B_e. As q varies for fixed x the lists are disjoint. Step 3 and trimming near n give |B_o|=o(n), proving the first grid by size. Conversely positive fractional distance forces liminf |O|/n>0 in this regime by subsequences, so the stated δ follows from (2).

**Step 10 [scope].** Steps 3–6 adapt the terminal prices and doubling chains of native sprint2_high Steps 2–6 and exterior T of Sprint 4 unpaired Steps 3–6. The common mark threshold for two populations, the terminal payments and the pair of tests at k are used together. No external theorem is required. The finite replay checks the rows, controls and scalar arithmetic only. For exact indexed lists of size <n the audited THM_SPRINT2_FIRST_GRID_GAP, which assumes full P1 and P2 through 2n, separately excludes proximity to the first grid.
