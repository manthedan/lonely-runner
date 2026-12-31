# A single even omission near one half

Sprint 3, written against commit fd415a45. This extends the construction of sprint3_half to multiples of four by using both ends of the interval of reference rows. The case 2 mod 4 and the reference rows originate in sprint3_half. All arguments are given here. No finite threshold in n is claimed.

**Step 1. Labels and tests.** For integers n≥3 put H=⌊9n/4⌋, ε=10⁻⁶. Given S⊆[1,n], write A=S∩[1,n/2], B=S∖A, Bₒ=B∖2ℤ, λ(d)=∏_{p odd prime dividing d}(1−1/p). Let r count the candidates

    y∈S even,   |y/n−1/2|≤ε,   λ(y)≥1−ε.

Use reduced numerators 0≤b<q. In the indexed convention take P₂ at b/q for n<q<2n and S₁ at (b+1/n)/q for q≤n, with row {w∈[1,H] : ‖wt‖<1/n} at time t. In the ordinary convention use b/q for n<q<3n with row defined by ≤1/n. The high part is the part above n.

**Step 2. Claims.**
* For all sufficiently large n, every candidate y and every D⊆A with no pair d,2d admit ≥|D|+n/10000 rows in either convention with pairwise disjoint nonempty high parts avoiding multiples of four in (n,2n]. Each row has exactly one low label, either y or a common additional odd x∈D. After excluding 2B one loses at most |Bₒ| rows. In particular take D=A under complete doubling, meaning S has no pair d,2d.
* Suppose n→∞, V⊆[1,H], |V|≤n+o(n), S=[1,n]∖V. Assume |Bₒ|=o(n), o(n) even b∈B have 2b absent from V, and o(n) pairs d,2d lie in A. If r≥1 then Ω(rn) indexed tests clear at ≥1/n and Ω(rn) distinct ordinary fractions clear at >1/n. The measure of strictly clear times modulo one is Ω(r/n). In particular this applies to a single even omission with y/n→1/2 and λ(y)→1, with no restriction on its positive exponent of two.
* Consequently under those hypotheses a cover of the indexed tests has no candidate for all large n. Either o(n²) missed indices or o(1) strictly clear measure implies r=o(n).

**Step 3. Two rows.** For d∈S with d>n/4 suppress the low label d and clip at H. In each line assume gcd(d,h)=1.

    P(d,h)    n+d<h<2n                                      h−d, h, h+d
    L(d,h)    n<h<n+d, h>2d, h+d<2n, 2h+d<3n                h, h+d, 2h

For P take q=h with bd≡1 mod q. The residues 0,±d give the list since 2h−d>H. For L in the ordinary convention take q=2h+d>H with bh≡1 mod q. The residues 0,±h,±2h give exactly the list and d. In S₁ take q=h−d with bd≡−1 mod q. The conditions |w−in|<q and w≡id mod q allow i=1,2,3 (i=0 would require 0<w<q divisible by q). The first band gives d,h as 0<d<q and d>n−q. The second gives h+d,2h since 2d<2n−q and 2n<2h<2n+q. In the third, h+2d<3n−q and 2h+d>H. This proves equality of the two conventions' rows at the indicated indices.

**Step 4. Reference rows.** Fix y and R∈{1,3}. Let I=(1+4ε,3/2−4ε)∖[5/4−4ε,5/4+4ε]. For each odd v coprime to y with z=v/n∈I take L(y,v) if v≡−R mod 4 and z<5/4, otherwise P(y,v+y). Indeed v>2y, v<n+y, v+y<2n and in L, 2v+y<3n. Each row uses v<3n/2<v+y and possibly a label above 2n. These extra labels are

    2v ≡ −2R mod 8 in L,    v+2y ≡ R mod 4 in P.

The latter is clipped when z>5/4. Thus the high parts are disjoint and avoid multiples of four through 2n. Inclusion-exclusion on odd v gives at least (1/4−9ε)n−O(√n) rows since |I|=1/2−16ε and λ(y)≥1−ε.

**Step 5. Swapping.** Optionally fix any odd x∈D with 1/4<t=x/n≤1/2 and take R=x mod 4. At a reserved odd v with z∈I impose

    gcd(x,v(v+y))=1.

Delete the reference row at v if present and insert two rows with low label x. No coprimality to y is required for a swap. Both released odd labels v,v+y occur exactly once among the two new rows. All other images through 2n must be 2 mod 4. We verify this and separation of the images in the next two steps.

**Step 6. Multiples of four.** When 4 divides y reserve both lines, with the exception below. Congruences on v are modulo four.

    v≡ R,  z<3/2−t−4ε       L(x,v)       P(x,v+y+x)
    v≡−R,  z>1+t+4ε         L(x,v−x)     P(x,v+y)

In the second line skip v if v+y+x≤H and v+y+x≡4 mod 8. Without this rule both rows can use 36 at n=16, y=8, x=5, v=23.

Both L centers lie in (n,(3/2−t)n)⊆(n,n+x) and satisfy Step 3. Both P orders lie in (n+x,2n). In each line the extra labels through 2n are 2 mod 4. In increasing order of their ranges, normalized by n, these are

    (v−x)/n ∈ (1,3/2−t),  (v+x)/n ∈ (1+t,3/2),  (v+y−x)/n ∈ (3/2,2−t),  (v+y+x)/n ∈ (3/2+t,2).

Here v+y+x in the display belongs to the first line. These intervals are disjoint since t>1/4. Above 2n, the first line can use 2v≡2R mod 8 and v+y+2x≡−R mod 4. The second can use 2(v−x)≡4 mod 8 and v+y+x≡0 mod 8 by the exception. Both P upper images exceed 2n since 3/2+2t>2 and the margins absorb the error in y/n. These four residues separate all extra images from each other and from Step 4. Every column is injective.

**Step 7. Twice an odd number.** If y≡2 mod 4 reserve v≡R mod 4 with 3/2−t+4ε<z<1+t−4ε, omitting 2v+x=3n. Use

    L(x,v) if 2v+x<3n, else P(x,v+x),     together with P(x,v+y).

Here v<n+x, v>2x, v+x<2n and v+y>n+x. The even images through 2n are v+y−x<3n/2<v+x, both 2 mod 4. The only other images besides v,v+y exceed 2n. They are 2v≡2R mod 8 or v+2x≡−R mod 4, and v+y+x≡0 mod 4. Indeed the first P requires 2v+x>3n, forcing t>1/3 and v+2x>2n. These columns are again injective with separated residues above 2n.

**Step 8. Joint coprimality.** Put ρ(x)=∏_{p prime dividing x}(1−2/p) for odd x. The condition of Step 5 avoids at most two residues per prime. In a fixed odd class mod 4 or 8 on an interval of length T, the count is at least ρ(x)T divided by the modulus, minus O(3^ω(x)), by inclusion-exclusion and CRT. Here ω counts distinct prime factors and 3^ω(x)=O(√n) by separating primes below 9. This also bounds the error in Step 4.

Put s=1/2−t in Step 6 and s=t−1/4 in Step 7. In Step 6 both intervals have normalized length ≥s−16ε. The exception removes one class mod 8 on length ≤(2s−1/4)₊+ε. Apply the lower count separately on the retained intervals and classes. Their combined length weighted by reciprocal modulus is at least

    [2s−32ε−((2s−1/4)₊+ε)/2]/4 ≥ [s+min(s,1/8)−33ε]/4.

In Step 7 the interval union has length ≥2s−16ε before one deletion. Each successful swap gains at least one row. Thus in either case the packing size divided by n is at least

    1/4 + ρ(x)[s+min(s,1/8)]/4 − 18ε − O(n⁻¹ᐟ²).                    (1)

Without x use the reference bound alone.

**Step 9. Root count.** Suppose Step 2's packing fails along a sequence. Fix the residue of y modulo four and take a=|D|/n, u=4(a−1/4+1/5000). By Step 4, u stays bounded away from zero. By (1) every odd x∈D with n/4<x≤n/2 satisfies eventually

    4s ≤ f(u/ρ(x)),    f(z)=min(1,max(2z,4z−1/2)).

For each odd root w the even chain 2w,4w,… through n/2 contributes at most the number of levels 2·4^j w≤n/2, totaling n/6+O(log n). Adding w can increase capacity only when the number of even levels is even. The positive even lengths correspond to w/n in ⋃_{j≥1}(1/(4·4^j),1/(2·4^j)], contributing at most n/24+O(log n). For zero levels, w/n∈(1/4,1/2], use the displayed constraint. On a convergent subsequence, writing a,u for limits,

    a ≤ 5/24 + E f(u/ρ)/8,                                          (2)

where ρ has independent factors 1−2/p with probabilities 1/p over odd primes. Indeed truncate at P. Each pattern occurs among odd labels in any scaled interval with its CRT frequency. For the remaining factors ∑_{p>P,p|w}2/p>η holds for O(n/(Pη)) labels. Otherwise ρ(w)≥(1−η)ρ_P(w). For fixed pattern the allowed interval has length at most f((u+η)/((1−η)ρ_P))/4 eventually, in either direction of s. Send P→∞ then η↓0 by bounded convergence. The product is positive almost surely by the reciprocal mean estimate below.

**Step 10. Eight patterns.** Condition on p=3,5,7 with product l. Write X=l/ρ≥1. Then E(X−1)<2/25. Multiply 1+2/(p(p−2)) for primes 11 through 101 and bound the rest by 101/100, since summing increments over all odd integers ≥103 telescopes to 1/101. The function f is 4-Lipschitz, so

    E[f(u/ρ) | l] ≤ G(u/l),    G(z)=min(1,max(2z,4z−1/2)+8z/25).

The maximum of E G(u/l)−1/3−2u on u≥0 equals −47/10500 at u=5/24. The exact check uses zero and l/4,25l/72 for each pattern, since the function is piecewise linear and eventually decreasing. Equation (2) now gives a≤a+1/5000−47/84000, impossible. The loss for excluding 2B follows by disjointness.

**Step 11. Counting successes.** Under the sequence hypotheses remove a lower endpoint of each internal pair in A to get a double-free D₀ of size |A|−o(n). The selected high labels outside the forbidden multiples number at most |A|+o(n) since all but o(n) elements of B cost a distinct forbidden double. Even after removing up to n/50000 further labels from D₀, each candidate therefore gives a packing with ≥n/20000 clear rows for large n.

In either convention a test index determines its low label d. For P invert the numerator, for S₁ solve bd≡−1 in (n−q,n], and for ordinary L invert the numerator to recover h then d=q−2h. Count all clear tests of Step 3 with a given low label. Call that label rich if there are ≥n/100000 such tests. Either every candidate is rich or some candidate is not. In the latter case more than n/50000 odd labels in D₀ are rich, since otherwise removing them would contradict the preceding paragraph for that candidate. Thus in each convention k≫r rich labels give M≥kn/100000 distinct successes.

**Step 12. Strict measure.** For ordinary successes put j=2n−q below 2n and j=3n−q above 2n. The margin by integrality is ≥j/(3n²), so open arcs of radius j/(20n³) stay strictly clear. They are disjoint by spacing ≥1/(9n²). Each label gives at most one success per order, hence at most 2k fractions have each j. The total measure is ≥M²/(40kn³)≫r/n. This proves Step 2, without any assertion about sequences lacking candidates.
