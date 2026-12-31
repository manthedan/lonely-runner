# Nearby upper omissions in every small odd direction

Sprint 3, written against commit fd415a45. Uses Steps 2–11 of sprint3_stripes (“stripes”) and Steps 3–10 of sprint3_incidence (“incidence”). Those proofs avoided a fixed class for a whole family of tests. Here the choice can change along the interval. The conclusion concerns actual integer differences, including bounded ones.

**Step 1. Setup.** Let n→∞, H=⌊9n/4⌋, V⊆[1,H], |V|≤n+o(n), S=[1,n]∖V, A=S∩[1,n/2], B=S∖A, k=|A|≥εn for fixed ε>0. Suppose there are o(n) pairs x,2x in A, o(n) y∈B with 2y absent, and all but o(n) members of B have the same parity b, possibly depending on n.

Use reduced 0≤a<q. Test P2 at a/q for n<q≤2n and S1 at (a+1/n)/q through n. Hits are strict, ‖vt‖<1/n. Suppose V misses o(n²) indices in these two families, or the measure of strictly clear times tends to zero (which implies the first condition by sprint2_mixed Step 5). An exact P2 and S1 cover with |V|≤n−1 and complete doubling satisfies the size requirement on A by incidence Step 10, with absolute ε.

For x∈A, let N(x) contain those y∈B of parity b with 2y∈V and gcd(x,y)=1 for which some index has exactly x and 2y as hits in [1,n]∪V. Require in addition that throughout the open right interval (t,t+δ/n²) the two hits stay hits and all other labels of [1,n]∪V have distance strictly greater than 1/n. Require q≥δn.

**Step 2. Conclusion.** There exist c,δ>0 and C finite, depending only on ε, such that eventually at least cn odd x∈A have the following property simultaneously for every odd d with 1≤d≤cn:
     
    for some odd j∈[1,C],   #{y : y and y+2dj are in N(x)} ≥ cn.       (1)
     
In particular for each such d one j works for linearly many distinct y with linearly many common x per pair. The j may depend on d. These two ends have opposite classes modulo four in the fixed parity. Putting back either half in place of its selected double thus exposes many tests. Step 11 makes the simultaneous consequence precise.

**Step 3. Variable forbidden residues.** First consider just a double-free set A⊆[1,n/2] with k≥εn. For each x allow a separate a∈{0,2}, positive odd d=o(n) and function f:ℤ→{0,1} with #{v : f(v)≠f(v+d)}=o(n), uniformly over x. Forbid
     
    G(x) = {v∈(n,2n] : v≡a+4f(v) mod 8}.
     
For all sufficiently large n some x supplies ≥1000k/999 rows avoiding G(x), each with sole low hit x and with nonempty pairwise disjoint high parts coprime to x. This is an asymptotic assertion for every such sequence. Use exactly the centers in stripes Step 2. For even x that step needs no changes. For odd x the simple h≡2−a mod 4 construction in incidence Step 3 gives the uniform coefficient 1/4 for t=x/n≤1/4. It remains to get the same coefficients as incidence Step 3 on 0<t≤1/8 and 1/4≤t≤1/2.

**Step 4. Averaging eight phases.** Work first at t≥η for fixed η>0. Use the paths h=u+jx, n<u≤n+x, 0≤j<m=1+⌊(2n−u)/x⌋ from stripes Step 4. For each u consider its eight possible residues modulo eight while using a fixed deterministic ordering to resolve choices and keeping the length and the flags f(u+jx) fixed. For collisions include the path whose right extension equals 2u, i.e. u'=2u−m'x∈(n,n+x]. Keep its flags fixed too. Only collisions with 2n<2u≤min(H,2n+x) are relevant and in that range this partner exists and is unique (an extension u'+m'x in (2n,2n+x] determines the length). The sum of centers minus potential collisions over coprime u agrees with its average over these phases up to o_η(n), outside o(n) exceptional x.

Here are details of that assertion. Let L=d times the product of odd primes through P, with P=P(n)→∞ sufficiently slowly that L=o(n) and the number of changes for step d multiplied by L/d is o(n) uniformly. This is possible by the two uniform hypotheses. Count first using only coprimality to primes through P dividing x. Translating u by jL, 0≤j<8, preserves that condition and runs through all eight residues. The O_η(1) affine interval tests in u (lengths, clipping, star choices and partner lengths) change for O_η(L) starting points. The flags at arguments u+ix or 2u+ix, for bounded i, also change at only o_η(n) starting points by telescoping at step d and injectivity. Thus translating the sum and averaging gives the assertion with truncated coprimality. For all but O(n/√P) choices of x we have ∑_{p>P,p|x}1/p≤1/√P by counting multiples. Restoring coprimality changes o_η(n) terms by a union bound, since ω(x)=O(log n). This also justifies replacing interval counts by λ(x) times length for odd x, where λ(x)=∏_{p|x,p odd}(1−1/p). Each path length has at most two possibilities, and squarefree rounding for truncated coprimality costs at most the prime product through P, hence o(n). All center rules below depend only on these data. A potential partner of a coprime u is coprime as well since x is odd.

**Step 5. Long paths.** Let m≥8. For each k₀=(a−u)x⁻¹ mod 4 represented in [0,3], pair the two phases differing by four. Only positions
     
    k₀, k₀+4, …, k₀+4(N−1)=m−1−l,      0≤l≤3
     
can be forbidden, and each is forbidden in exactly one phase. Here N≥2. Centers must be spaced at least three apart and avoid distance ≤1 from a forbidden position in the path. Use the shifted row at the first position and ordinary rows elsewhere. In a phase with nonempty forbidden set let F and J count possible forbidden positions preceding the first and following the last actual forbidden position. For an empty set put F=J=N.

One can choose
     
    N−1 + I(k₀,F) + I(l,J),    I(k,F)=1_{k≥2 or (k=1 and F>0)}
     
centers. Use position zero only if k₀=2 and F=0, or k₀=1 and (F=1 or the forbidden set is empty). Impose the reflected restriction on the last position.

**Step 6. Count.** Between consecutive forbidden positions at distance 4s the available interior provides ⌈(4s−3)/3⌉≥s centers. Before the first forbidden position k₀+4F take F+I(k₀,F) centers: with the first position disallowed the capacity is at least ⌈(k₀+4F−2)/3⌉, and allowing it adds one to the numerator inside the ceiling. The four choices of k₀ give the stated entitlement. Use the reverse argument after the last forbidden position. This sums to Step 5. If there is no forbidden position, allow the first only at k₀=1 and the last only at l=1. Then ⌈(m−1_{k₀≠1}−1_{l≠1})/3⌉ suffices by m=4N−3+k₀+l and N≥2.

Summing over the two phases gives 2(N−1)+b(k₀)+b(l), with b(0),…,b(3)=0,1,2,2. Over k₀=0,…,3 this totals 2m+2 since the N sum to m and the l are permuted. At most one phase in a pair can use position zero, and only for k₀=1,2. Likewise a last center needs l=1,2. For a collision 2u=u'+m'x the partner has l'≡(2u−a)x⁻¹−1≡a x⁻¹−2k₀−1 mod 4. Only one of k₀=1,2 gives l'∈{1,2}. Thus at most one of eight phases can lose a center, only over length x/2. This gives the lower coefficient 1/4+3t/16 exactly as in stripes Step 5.

**Step 7. Short paths.** For m=2,3,4 at most one position is forbidden in a phase. Use this table of center positions (dash means none):
     
    m   none forbidden   forbid 0   forbid 1   forbid 2   forbid 3
    2          *             —          —
    3          1             2          —          0
    4         0,3            2          3          0          1
     
The star is zero if 2u>H and 2u+x≤3n, otherwise one. For each position exactly one of the eight phases forbids it. Thus the totals are 6,7,12 respectively. For m'=3 an ending collision requires position zero forbidden in the partner, impossible since u'=2u−3x is odd. For m'=4 at most three phases when m=4, and one when m=3, can cost a deletion. To check, normalize by x⁻¹ modulo eight (absorb any flip of the binary flags). For each of the two possible normalized a modulo four and both binary words of lengths m and m', count the residues z of u x⁻¹ whose start is used and whose partner residue 2z−m' uses its end. The exact loop in verify.py checks all 1152 cases for m,m'∈{3,4}. For t>1/3 only one m=3 phase starts, and the star rule gives the unchanged m'=2 bound of stripes Step 7.

**Step 8. Result of the averaging.** The table and collision costs give at least the large-t coefficient c₁ of stripes Step 7. All disjointness and clipping checks are those of stripes Steps 2–4. The actual deletion rule removes first centers on conflicts, never more than the number charged. Step 4 justifies the phase counts even if flags depend on the omission. Thus for every fixed η>0 the incidence Step 3 coefficients apply for t≥η off o(n) exceptions. The density argument of stripes Steps 8–10 with the exact combined ramp bound <9989/10000 from incidence Step 4 then proves Step 3 by contradiction, passing to limits for k/n and the largest constructed size divided by n. Indeed (9989/10000)(1000/999)<1. Only positive limiting density is needed.

**Step 9. Contradiction to failure of (1).** If no uniform constants work, diagonalize with c=δ=1/i, C=i, i→∞, and n→∞ so all normalized errors vanish. Fewer than n/i odd x have (1). Remove these, lower endpoints of defective pairs in A and all x with more than o(n) bad indices as follows. By incidence Step 8 the number of indices unsafe for δ (including q<δn) is o(n²), and the number of misses is o(n²). Every index used by Step 3 determines x within its family. Truncation discards o(n) more x so that the total number of unsafe indices or misses per remaining x is uniformly o(n). The remaining set A' has size k−o(n) and is double-free.

For every remaining odd x there is an odd d≤n/i such that for every odd j≤i fewer than n/i pairs in N(x) have difference 2dj. Here N(x) uses δ=1/i. Take a=2b and work on the sublattice of h≡a mod 4 in (n,2n]. Divide its progressions of step 4d into consecutive blocks of length ⌊√i⌋, the last possibly shorter. On each block choose f so the forbidden residue a+4f captures as many 2y with y∈N(x) as possible. The number left in that block is bounded by the product of the two counts, each cross pair having difference 4dj in h for some odd j≤√i. Thus o(n) are left in total, uniformly. Extend f to ℤ by setting the same value at h,h+d,h+2d,h+3d for each such h and zero outside these groups. The groups do not overlap by oddness of d, and the number of changes at step d is O(n/⌊√i⌋+d)=o(n). For even x choose the constant function and d=1.

**Step 10. Apply Step 3 to A'.** Take its large packing. As in incidence Step 7 the selected speeds above n outside 2B meet at most k+o(n) rows. Delete these rows, unsafe indices, misses and rows paid by the minority parity of B. Linearly many remain. The chosen x must be odd and each remaining row has a unique selected hit 2y with y∈N(x), by the opposite parities of the two possible halves. Such a hit lies outside G(x), and the hits are distinct. This contradicts the o(n) uncovered labels in Step 9. This proves (1).

**Step 11. Consequence.** Fix d. Count the triples (x,j,y) in (1) and pigeonhole j. There are Ω_ε(n²) pairs (x,y) at that j, hence Ω_ε(n) different y with Ω_ε(n) common x for the two ends. Retain a disjoint collection of Ω_ε(n) pairs of ends, since a vertex belongs to at most two such pairs. For any subset of their endpoints, replace each corresponding selected double with its half. Even after adding any subset of A of size at most a sufficiently small constant times n the strictly clear measure is at least a positive constant times the number replaced divided by n. Indeed the witnesses with other x survive and the intervals have bounded overlap by incidence Steps 8–9. All constants here can depend on ε.

This proof needs control of changes along the chosen odd direction. An arbitrary choice separately on every adjacent pair is outside Step 3, as a single-omission example in the review of sprint3_stripes showed.

**Step 12. Local indistinguishability.** Use c,δ,C of Step 2 and take C≥1. For each x one may choose a positive odd modulus m, partition (n/2,n] into K intervals, and use any rule based on x, the interval of y, and y mod m to predict which class modulo four y belongs to. Allow these choices to depend on the entire original list. Suppose mK≤cn/(4C) for each x. Then for at least cn odd x the rule is wrong for at least cn/4 elements of N(x).

Indeed take d=m in (1). At most 2CmK≤cn/2 of the pairs cross a partition boundary. In each remaining pair the input data agree but the answers differ. No y is in more than two such pairs, proving the assertion. The restriction to odd m is important. For example, m=4 gives the answer directly. Distinct (x,y) with y∈N(x) have disjoint open witness intervals, since within each interval the hit set in [1,n]∪V identifies the pair.

**Step 13. A limit formulation.** Pass to a subsequence where b is fixed. Give each x any mark in a fixed compact metric space. Record the mark, x/n, y/n, and y modulo every fixed odd integer, using the countable product topology on the finite residue spaces. For r=b,b+2 let μᵣ be any simultaneous weak limits of the measures putting mass 1/n² at these records for odd x∈A, y∈N(x) of residue r modulo four. Then μ_b and μ_{b+2} dominate the same positive measure of mass at least c²/3.

Choose odd d=o(n) tending to infinity through multiples of every fixed odd integer eventually, for example the product of the odd integers through a sufficiently slowly increasing cutoff. For each good x retain a matching of at least cn/3 of its pairs in (1) by greedy deletion, since each edge meets at most two others. Orient the edges from b to b+2. The source and target empirical measures are submeasures of the original two. They have the same weak subsequential limit after further extraction by compactness, since the two records on each edge are uniformly close (all fixed residue coordinates agree eventually, and the scaled distance is ≤2Cd/n). Their mass is at least c²/3. This gives the assertion. These last two steps are consequences of (1) and are not needed for the packing proof.

**Step 14. What can replace a double?** Keep the hypotheses of Step 1. For every odd d≤cn select the disjoint pairs of Step 11, with endpoints Y, shrinking c if needed. They can be chosen so that for every W⊆[1,H] with at most c'n additions, i.e. |W∖V|≤c'n, one has

    R = {y∈Y : 2y∉W and 4y∉W},
    #{P₂,S₁ indices clear on W} ≥ c'n|R|,     p(W) ≥ c'|R|/n.

Here p is normalized strictly clear measure. Deletions are unrestricted. The constants are positive and depend only on ε in Step 1. In particular each exact cover W this close must retain 2y or contain 4y for every endpoint. If y>9n/16 only 2y is possible. If W also satisfies complete doubling, any such 2y removed requires both y and 4y added. The latter lies above 2n, so it cannot pay this requirement for two different endpoints.

For the choice of pairs restrict N from the outset to indices constructed in stripes Step 2 at an odd x and safe for the full [1,H] in incidence Step 8. This retains (1), since Steps 9–10 prove it using only these indices, with the unsafe ones already deleted. Step 11 therefore provides a constant α>0 and for each y∈Y at least αn distinct odd x, with one such index per (x,y). Different (x,y) have disjoint open right intervals by Step 12. They also have distinct indices.

**Step 15. Multiplicity of a replacement.** Fix v=2y. In any such row the high hits lie among kh+r x with k=1,2 and r=−1,0,1, for a center h>n. Thus v=h+i x for i=−1,0,1, since 2h>2n and 2h±x are odd. A new label w≤n can only hit at x=w. For high w≠v,2v, its possible differences are

    w−v=(r−i)x     or     w−2v=(r−2i)x.

The first allows at most one odd x, by parity and |r−i|≤2. The second allows at most one when the difference is even, and at most two otherwise. In the latter case two choices require x=|w−2v| among them. If the first difference also gives a choice, then |w−v|≤n/2 by oddness, and |w−2v|≤n/2. This contradicts v>n. Thus each w can spoil at most two different x per v. The same holds throughout the right intervals by safety for the full label range. Take c'≤min(α/4,αδ/2). For each y∈R at least αn/2 witnesses remain. Summing over y gives Step 14. For y∈Y a row through v can contain 2v only when 2v is absent from V, so the assertion on *additions* follows.

The exception 2v is necessary in this row count. For n=2^j−1, j≥4, h=v=2^j and every odd x≤n/2 the shifted construction is legal and 2h≤H. All these rows include v and 2v. This is a statement about rows and does not assert existence of a cover.
