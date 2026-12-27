# Sharp ordinary cutoff without a speed count

**Step 1 [THM_S8_ORDERS_SHARP].** Fix integer d≥4 and

    d(d−1)/(2d−1) < C ≤ d/2,    0 < B < 2C.

This includes 9/4 and every integer C≥2. For all sufficiently large integers n there are sets of distinct positive integers through H=⌊Cn⌋ with gcd one hitting every reduced a/q, 1≤q≤Bn, **strictly** (some ‖av/q‖<1/n), yet liminf of strict-clear measure pₙ>0 (all ‖vt‖>1/n). Their size divided by n can be arbitrarily close to C. No size budget of n is imposed. In contrast for any nonempty sets at this height, o(n²) misses through 2Cn with hits ≤1/n imply pₙ→0 by THM_WITNESS_DENSITY_EQ with ambient H. Thus 2C is sharp for this implication, including for strict tests. No assertion about the cutoff with |V|≤n+o(n).

**Step 2 [OBJ_S8_ORDERS_SHEAR].** Let L=d−1 when d is even, d−2 when d is odd. It is a unit mod 2d. For −d<s<d let A_s be the unique representative in (−d,d) of Ls modulo 2d, so A_{−s}=−A_s. Take a small fixed positive rational e and

    D=(C−e)/d,      W_s=sD+A_s e².

Select all integers through H except in the holes |v/n−W_s|<e³ for 1≤s<d. They are disjoint and strictly inside (0,C) in rescaled coordinates for sufficiently small e, and speed one is selected eventually. The limiting size ratio is C−2(d−1)e³. In particular the holes omit no speed with ratio tending to zero as e→0. Formal matching below uses that if a bounded integer combination of D,e² is O_d(e³) as e→0, its two integer coefficients must vanish eventually.

**Step 3 [2, large orders].** Take the positive representative p<d of the inverse of L mod 2d up to sign. Use a sign σ with Lp≡σ mod 2d. For trial denominator ratio Q=2dD and inverse ratio T=pD+σ e² we have 0<T<Q/2, d−1<Q<d and Q>B for e sufficiently small. Each nonzero signed residue iT mod Q with 1≤|i|≤d−1 has a representative W_s, where s≡ip mod 2d, |s|<d, and A_s=iσ. For positive s this is the unique positive lift through C, and for negative s the next lift Q+W_s exceeds C. No multiple of Q fits. All statements persist on a small open rectangle of (Q,T), allowing error <e³ from the hole centers.

For integer q,h in this rectangle after scaling by n, gcd(q,h)=1, invert h to obtain a mod q. The only possible hits through H would be v≡ih mod q with |i|≤d−1. Every such label is absent. A smaller rectangle gives Ω(n²) distinct reduced misses by counting coprime pairs (sieve a finite prime set then bound the remaining common divisors by the reciprocal-square tail and O(n log n) rounding). All distances are at least d/q with uniform positive margin over 1/n in units 1/n. Reduced spacing ≥1/(4C²n²) and the height bound give disjoint clear arcs of radius c/n² for a fixed c>0, proving the asserted measure bound.

**Step 4 [2, short orders].** Suppose the strict coverage assertion fails for arbitrarily small e and arbitrarily large n for each such e. Pass to e→0, n→∞, taking n>e⁻⁴, with a missed order q and ratio Q=q/n≤B. Any positive v/n≤C with v≡ih mod q, |i|<Q, must lie in a hole, where h is a signed inverse of the numerator chosen positive through q/2 for q≥2. The i=0 rule always applies. We may assume Q stays away from zero since otherwise q itself is selected.

If Q≤1, then Q=W_m+O(e³) with m=1 or 2 since 3C/d>1. For m|d the multiple (d/m)Q=dD+O_d(e²) is below C and outside all holes. If m=2 and d odd, all the multiples iQ for 1≤i≤(d−1)/2 must be in the respective holes 2i. Thus A_{2i}=iA₂. But A₂=−4 and the final magnitude exceeds d. From now on take Q>1, T=h/n, J=⌈Q⌉−1. Then T=W_r+O(e³), 1≤r<d, since T≤Q/2<C.

**Step 5 [4, recovering the order].** We have Q=mD+A e²+O_d(e³) with bounded integers m,A. This is immediate for Q≤C. For Q>C it follows if any Q−jT is in (0,C] for 1≤j≤J. If none is, then Q−JT>C because the step T<C cannot jump that interval, and JT<Q−C≤C. All iT through i=J must be in holes, hence Jr≤d−1 and A_{ir}=iA_r for 1≤i≤J by formal matching.
For d even, Q>C+T≥C+C/d−o(1)>d/2−o(1), with fixed strict slack since C>d(d−1)/(2d−1) and d>2. Thus J≥d/2. For d odd J≥(d−1)/2 since C>(d−1)/2. So r=1 or, only for odd d, r=2 with J=(d−1)/2. The latter was excluded in Step 4. In the former J≥2 and 2L>d, impossible. This proves the representation.

**Step 6 [5, residues].** Now 3≤m≤2d−1 since Q>1, Q≤B<2C and D<C/d≤1/2 with a deficit at least e/d from 1/2. Also

    J=⌊(m−1)/2⌋,

since mC/d>⌊(m−1)/2⌋ by Step 1, and mD+O_d(e²)<m/2. For |j|≤J and integer l with s=jr+lm, |s|≤d, (j,l)≠(0,0), the speed |jh+lq| is nonzero by coprimality and J<q. Its ratio is |sD+(jA_r+lA)e²+O_d(e³)|≤C since dD=C−e. Hence s=0 or |s|=d is impossible, and otherwise

    A_s = jA_r + lA.                                             (1)

**Step 7 [6, common factors].** If g=gcd(r,m)≥3, take j=m/g, l=−r/g to obtain zero. For g=2 every nonzero even s in [−d,d] is represented with |j|≤J, so d must be odd. Both j=1 and 1−m/2 represent r, forcing mA_r=rA by (1). Hence A_s=sA_r/r on all nonzero even s, contrary to Step 4.

**Step 8 [6–7, units].** For g=1 and odd m every s occurs, impossible at d. For even m=2t only the class t modulo m can be missed since r is odd. Hence d=(2b+1)t with b≥1. In particular d≥6 (t≥2). Apply (1) at s=m and bm via j=0. Then A≡Lm mod 2d, so A is a nonzero multiple of m, and b|A|<d. This gives A=±m since d/(bm)=(2b+1)/(2b)<2.
The indices −d+1 and −d+1+2bm=d−m+1 are represented by the same j as neither is congruent to t. Thus their A-values differ by ±(2d−m), which would require |A_{−d+1}|>d−m. But A_{−d+1}=L−d has magnitude at most 2, while d−m≥t≥2. This contradiction proves short-order coverage for sufficiently small fixed e and all sufficiently large n. The finite checks below illustrate the proof, which does not use a numerical search as a premise.
