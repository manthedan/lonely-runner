# Two omissions competing for the same interval

Sprint 3, written against commit fd415a45. All results are for sufficiently large n. No threshold in n is claimed. The argument is elementary except for a small rational product check. We first count disjoint tests, then count the omissions that could afford them.

**Step 1. Setup.** Put H=⌊9n/4⌋, ε=10⁻⁶. All labels are integers in [1,H]. Given omissions S⊆[1,n], put A=S∩[1,n/2], B=S∖A, a=|A|/n, and Bₒ=B∖2ℤ. Write λ(d)=∏_{p odd prime dividing d}(1−1/p). Call y a candidate if

    y∈S,    y≡2 mod 4,    |y/n−1/2|≤ε,    λ(y)≥1−ε.

Let r count candidates. A test at time t is blocked by labels v with ‖vt‖<1/n. P₂ tests are reduced ordinary fractions a'/q for n<q≤2n, and S₁ tests use (a'+1/n)/q for 1≤q≤n, in each case 0≤a'<q and gcd(a',q)=1. The high part of a row consists of its blockers above n.

**Step 2. Conclusions.**
* For any double-free S (no pair x,2x) with r≥1, there is a packing of at least |A|+10⁻⁵n P₂ and S₁ rows with pairwise disjoint high parts in (n,H] avoiding 4ℤ in (n,2n]. Their only low blockers belong to S. Only one y and at most one additional x are needed. For residual packing after forcing 2B one loses at most |Bₒ| rows. One can instead use ordinary reduced denominators in (n,3n) with **non-strict** blockers ‖vt‖≤1/n.
* Let V⊆[1,H], S=[1,n]∖V. Suppose |V|≤n+o(n), |Bₒ|=o(n), o(n) even y∈B have 2y absent and o(n) pairs d,2d both belong to A. Then there are Ω(rn) P₂ or S₁ indices with every distance ≥1/n, Ω(rn) distinct ordinary reduced fractions of denominator in (n,3n) with every distance >1/n, and measure Ω(r/n) of strictly clear times, along any such sequence with r≥1. The constants can be absolute.
* Together with the adjacent eight-window result this excludes saturation of a second count of omissions. See Step 11.

**Step 3. Row rules.** Clip every display at H. For d∈S and v coprime to d use the following operations, with the low label d suppressed.

    P(d,q):  n+d<q<2n,  gcd(q,d)=1,  a'd≡1 mod q
              q−d,q,q+d,2q−d,2q,2q+d
    L(d,v):  n<v<n+d, v>2d, 2v+d<3n, 2v+d>H, v+d>H/2
              v,v+d,2v

For P take t=a'/q. Its residues 0,±d modulo q are exact even allowing equality in the blocking condition. For L use S₁ at q=v−d with a'd≡−1 mod q. The bands |w−in|<q, w≡id mod q, at i=1,2,3 give respectively d,v then v+d,2v then no labels, since 2d≤2n−q, v+2d<3n−q and 2v+d>H. There are no other bands. Alternatively use an ordinary order Q=2v+d, numerator inverse to v. For non-strict blockers the residues 0,±v,±2v give exactly d,v,v+d,2v, since 2Q−2v=2(v+d)>H. At 2v+d=3n discard the center. Here and below only centers with v+d<2n use L.

**Step 4. The reference rows.** Fix a candidate y. Let I consist of real u in (1+4ε,3/2−4ε) with |u−5/4|>4ε. Use odd v with v/n∈I and gcd(v,y)=1. Fix a sign class R equal to 1 or 3 modulo four. Use L(y,v) when v≡−R and v/n<5/4, and P(y,v+y) otherwise. The high labels are

    v, v+y, and possibly 2v in L or v+2y in P.

Indeed 2(v+y)−y=2v+y>H. The two principal images are odd and separated at n+y, with v+y<2n. All optional images exceed 2n. The L doubles have residue −2R mod 8. The P lifts v+2y occur only when v≡R and have residue R mod 4, as at v/n>5/4+4ε they exceed H. All high parts are disjoint and avoid the forbidden multiples of four. By inclusion-exclusion there are at least (1/4−9ε)n−O(√n) such rows. Counts in an odd class modulo four against any odd prime divisors cost O(2^ω(d))=O(√n) each, where ω counts the distinct prime factors.

**Step 5. Replacing one row by two.** Fix any odd x∈A with 1/4<t=x/n≤1/2, and take R=x mod 4. Reserve the v≡R positions in

    v/n∈I∩(3/2−t+4ε,1+t−4ε).

Remove their reference rows, if present. At each reserved v add both of the following rows independently, requiring the stated coprimality in Step 3 for each. Discard a first row with 2v+x=3n.

    first     L(x,v) if 2v+x<3n, otherwise P(x,v+x)
    second    P(x,v+y).

For the first P, v+2x>2n since 2v+x>3n and v<n+x imply x>n/3. Also 2v+x>H. The second P has v+y>n+x, 2(v+y)−x>H and v+y+x>2n. All conditions on L hold because v+x>3n/2, v>n≥2x and 2v+x>H. Thus the following is the complete list of high candidates.

    first     v, v+x, possibly 2v (L) or v+2x (P)
    second    v+y, v+y−x, possibly v+y+x.

The odd images below 2n are exactly the released positions v,v+y. The two even images below 2n are 2 mod 4, with v+y−x<3n/2<v+x. The overflow images 2v, v+2x, v+y+x are respectively 2R mod 8, −R mod 4, and 0 mod 4. These are disjoint from each other and from Step 4's overflow. Within each column the affine maps are injective. This proves disjointness, even when y itself is a low omission.

**Step 6. Gain.** The reserved interval union has length L≥2t−1/2−16ε, in normalized units. At most Ln/4+O(1) rows are removed, and each of the two additions gives λ(x)Ln/4−O(√n) rows, by counting v and v+y coprime to x separately. The better of Steps 4 and 5 therefore yields at least

    n[1/4+(t−1/4)(λ(x)−1/2)₊−13ε] − O(√n).                      (1)

The same construction works with x absent from the argument, omitting the gain term. No estimate of joint coprimality is used.

**Step 7. Counting the eligible roots.** Suppose A is double-free. If Step 4 and all Step 5 packings have size ≤(a+1/10000)n, then, up to a uniform O(n⁻¹ᐟ²) in (1), a≥1/4−113ε. Set u=4(a−1/4+1/5000)>0. Eventually each odd root in A with t>1/4 satisfies

    (t−1/4)(λ(x)−1/2)₊ ≤ u/4.

A chain of even labels 2w,4w,… through n/2 with w odd contributes at most every other level starting at 2w. Summing 2·4^j w≤n/2 gives n/6+O(log n). Adding the root can increase this by one only with an even number of even levels, including zero. Positive even lengths occur for w/n in ⋃_{j≥1}(1/(4·4^j),1/(2·4^j)], of total length 1/12, adding at most n/24+O(log n). The remaining roots are in (n/4,n/2]. Hence on a convergent subsequence (reusing a,u for limits)

    a ≤ 5/24 + (1/8) E f_u(λ),      f_u(l)=1 for l≤1/2, else min(1,u/(l−1/2)).   (2)

Here λ has independent odd prime factors 1−1/p with probabilities 1/p. For any fixed finite cutoff P this law up to P holds in each scaled odd interval by CRT. For the remaining factors the proportion with ∑_{p>P,p|w}1/p>η is O(1/(Pη)). Discard these and lower the truncated λ by a factor 1−η. Let P→∞ then η↓0. Bounded convergence applies since u has positive limit and f is continuous there. The sublevel length in this last interval is exactly f_u/4.

**Step 8. Two primes suffice.** Condition on 3 and 5, write λ=l/X with l their product contribution and X≥1 the independent remaining reciprocal. Its mean is ≤1+3/49 by dividing the bound 13/10 for E(1/λ) by (7/6)(21/20)=49/40. Multiply ∏(1+1/(p(p−1))) through 401, bounding the tail by 401/400 since its increments sum to at most 1/401.
For l>1/2 the uncapped function uX/(l−X/2) is convex up to X=l/(1/2+u). If that endpoint exceeds one take the chord from one to that endpoint, continuing with the bound 1. Otherwise use 1 throughout. Consequently

    E[f_u(l/X) | l] ≤ min(1,(u+(1/2+u)·3/49)/(l−1/2)).

Average this over l=1,2/3,4/5,8/15 with weights 8,4,2,1 divided by 15. Subtract 1/3+2u. The maximum for u≥0 is −8/1755, by checking zero and the positive breakpoints u=49l/52−1/2. Substitution into (2) gives a≤a+1/5000−1/1755, impossible. Thus for sufficiently large n some packing exceeds |A|+n/10000. This proves the first conclusion, since each member of 2B outside the forbidden multiples can destroy at most one row.

**Step 9. Approximate covers.** Under Step 2's second hypotheses remove one lower endpoint from each pair in A, obtaining A' with |A'|=|A|−o(n). All high labels in the packings that are selected have total number ≤|A|+o(n), since all but o(n) upper omissions require distinct excluded doubles. Apply Step 8 with A' and a candidate y (y need not be in A'). At least 10⁻⁵n indices in the packing are clear. This also works after deleting a fixed additional 10⁻⁵n exceptional x from A'. The gap 1/10000 leaves room for both deletions and o(n).

For either test convention each index recovers its pivot d=x or y. Ordinary P₂ inversion gives d. In S₁, d is the unique representative in (n−q,n] and at Q>2n inversion gives v then d=Q−2v. For each pivot, all possible rows in Steps 4–5 are taken together. Either every y accounts for ≥10⁻⁶n clear indices, or fix one y with fewer. In the latter case at least 10⁻⁵n distinct odd x must each account for ≥10⁻⁶n clear indices, by deleting such x if fewer and applying the preceding paragraph. This proves the two Ω(rn) counts.

**Step 10. Measure.** For each of k contributing pivots keep M≥10⁻⁶kn distinct ordinary successes in total. At order q use h=2n−q or 3n−q in its respective band. The margin is at least h/(3n²). Open arcs of radius h/(20n³) stay strictly clear by H≤9n/4 and are disjoint by fraction spacing. Each pivot contributes at most one fraction per order by Step 9, so each h occurs at most 2k times. The measure is ≥M²/(40kn³)≫k/n≫r/n.

**Step 11. Two selected members of a doubling pair.** Assume complete doubling, |V|≤n+o(n), |Bₒ|=o(n), and either o(n²) misses among P₂ and S₁ or vanishing strictly clear measure. Steps 2 and 9–10 give r=o(n). By eight/ Step 9, all but o(n) odd u with |u/n−1/4|≤ε/2 and λ(u)≥1−ε are also selected. Since λ(2u)=λ(u), both u and 2u are selected with o(n) exceptions. The eligible u have positive lower density by the CRT and tail argument of eight/ Step 9 with P>2/ε. For exact covers below size n there are no exceptions for large n. Thus there is a uniform positive deficit from n/3 for

    |A| + #{b∈B: ν₂(b) odd},

where ν₂ denotes the exponent of two. Indeed the terms counted lie in disjoint pairs {4^j w,2·4^j w} with w odd, 4^j w≤n/2. At most one omission per pair is possible. There are n/3+O(log n) pairs and the indicated linear number contribute zero. The same argument allows o(n) failed pairs with first member of even valuation (a failed pair is d,2d both in S with d≤n/2) and o(n) undoubled upper even omissions, provided also o(n) failures internal to A as required in Step 2.

For precision, in the relaxed case repeat eight/ Step 2 with the actual disjoint pairs just listed. The quantity |A|+#{b∈B:b≡2 mod 4} is bounded by their count plus o(n), since each of its labels belongs to such a pair and failures at the first members are o(n). The high labels selected outside the multiples of eight in (n,2n] cost no more than this quantity plus o(n), by subtracting the selected doubles of the upper multiples of four. This is the only bound needed in eight/ Steps 3–9. In particular no assumption on failures at odd valuations ≥3 between n/4 and n/2 is needed here, even though the broader error term in the statement of eight/ counts them.
