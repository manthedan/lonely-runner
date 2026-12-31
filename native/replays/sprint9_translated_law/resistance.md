<!-- Sprint 9 (27 December 2026) source file chair/synthesis/resistance.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# One probability law for every shifted forbidden arc

Chair draft of 27 December 2026. This is a proposed extension of the project’s quadratic isolation theorem on the same exceptional scale. Independent proof audit is needed. All lists here consist of distinct positive integers. Nonzero signed labels can be made positive and duplicates discarded before applying the hypotheses.

1. **Claim.** There are absolute C,A,α,ξ>0 such that the following holds for large n. Let D be any positive integer. Write

       r=|D·[1,n−1] ∖ V|,       s=r−log* n,
       r≤α n,        s≥A,       |V|≤n+ξ s.

   Here log* counts iterations of the natural logarithm down to at most one. On the circle there is one absolutely continuous probability μ giving full mass to times satisfying ‖vt‖>1/n for every v∈V. It satisfies

       sup_{u positive integer, θ real} μ{t : ‖ut−θ‖≤1/n} ≤ C/s.               (1)

   There is no upper height for the tests or original speeds. The same μ works for arbitrary widths L/n with bound C⌈L⌉/s by covering one closed arc by ⌈L⌉ arcs, for L>0. For instance, one can add any specified collection of fewer than s/C shifted tests of radius 1/n and still obtain strict clearance. More strongly any fractional covering of the safe set by these arcs costs at least s/C. The opposition application and the sharp obstruction are in Consequences.

2. **Which part is new?** Positive strict length of order (s/n)² is already a result of the pinned project. By itself it gives the upper bound O(n/s²) in (1), even for homogeneous tests. We keep the separate inverse residues in that proof and use the translated counting estimate in [Shift §§1–15](shift.md). The resulting probability is generally not normalized length. We give the selection details as the prefix of an ordered set of gaps, and the possibility of s much smaller than r, both matter. We may work by contradiction along a sequence r=o(n), s→∞, |V|≤n+o(s) on which every candidate law violates (1) with C→∞. Failure of the stated constants would give such a diagonal sequence.

## The test regions

3. A hole is q=n−d in [1,n−1] with Dq absent. Write each of the ≤r+o(s) insertions, in units of D, as p/h in lowest terms, h|D. On a hole sample

       t=(U+Y/n)/(Dq),        UF≡−1 mod q,       gcd(F,q)=1,
       d≤F<n,                 0<Y<1,              FY<d.

   F specifies one residue of U mod q and we use all D lifts. When q<n/2 require also Y>1/2. These trials strictly clear every grid speed except q in grid units. A higher multiple j q has jY>1 and jY<n−1 for the open ranges here. An index not divisible by q begins at a residue from 1 through q−1 in units of 1/q. It can approach only the upper endpoint, and only from residue −1. The largest such index below n is F. This includes q=2. At q=1 there are no nonmultiples.

4. For an insertion, a closed hit requires an integer e with

       pU≡−e mod hq,             |pY−ne|≤hq.                                  (2)

   For each q use as raw mass the sum over tested F of the probabilities on the D lifts and uniform Y in the selected interval. All our intervals have positive lower endpoint and length comparable to the upper endpoint J with absolute constants. Then nonzero e cost O(q/n) of raw mass per insertion. With c=gcd(p,q), at most O((pJ+hq)/(nc)) nonzero multiples of c are possible. Each allows at most Dc/h values of U among all residues mod Dq and costs O(min(1,hq/(pJ))) of the Y-probability. This is [Packing §7](orbits_packing.md) and the estimate is uniform over every subset of the F. Endpoints of Y intervals are immaterial for an absolutely continuous law.

5. Pair q to the least integral insertion kq with kd<n/2, whenever possible. Here k≥2, d<n/4, and no insertion occurs twice since kq lies strictly between kn−n/2 and kn. Write u for the number of unpaired holes. At most u+o(s) insertions remain unassigned, including all h>1. In every trial Y>d/(2n). Hence e=0 in (2) for a nonintegral insertion requires p=lq, ld<2hn and h|U. At fixed q sum 1/h over those potential tests without the condition h|U, writing H_q for the result. Across q,

       Σ H_q ≤ 2u+o(s)

   since 0<ln−p<2hn permits at most 2h values of l. For every F the fraction of lifts avoiding all these central hits is at least exp(−2H_q). Indeed h is prime to q on these tests, the prime valuations of U at primes of D away from q are independent with the usual truncated laws, and decreasing events are positively correlated. For one variable this follows by averaging the product of differences of two decreasing functions on independent copies. Condition on one variable and induct, then iterate over the events. Use 1−1/h≥exp(−2/h). The argument forbids entire congruences and does not condition the noncentral count.

6. **How rows are used.** Whenever at least c s different holes admit trials with at least a fixed positive fraction surviving all of V, we will use ⌈c' s⌉ of them with equal weights, conditioning each on survival. We do this only in the following two situations, with fixed constants. For full trials F is restricted from the full unit list to at least a fixed positive fraction of it. Y has scale λ_q=1 or d/n as in [Shift §1](shift.md). Then the sum of output probabilities before the two restrictions is O(1). For short trials on q>3n/4 there are at least c' s choices of F≤C' d, F<q, at least c' d β(q) if d>n^(1/10), with β(q)=φ(q)/q. Y lies on a fixed positive scale with bounded density. Now use [Shift §12](shift.md). In both cases the sum remains bounded after the fixed probability losses, contradicting failure of (1). In particular the selected rows and laws are fixed before u and θ in (1) are chosen. The use of u as a test frequency in (1) is separate from the count of unpaired holes.

## If there are many unpaired holes

7. Suppose u≥εs along a subsequence. At least a fixed fraction of them have H_q≤4. We may also assume β(q)≥C₀ r/n with C₀ arbitrarily large fixed. Indeed Σ_{q≤n} β(q)^(−2)≪ n by expanding the Euler product as in [Length §2](orbits_length.md). This loses O(C₀² r²/n)=o(s), since either r<√n or s∼r. Use the following full trials.

   * For q≤n/3 take all F and 1/2<Y<2/3. Any central integral insertion has multiplier at least two and misses.
   * For q>n/3 set R=max(2d,n/2). Take d≤F<3R/4 and d/R<Y<4d/(3R). This F interval has length at least n/8, and lies in d,n). It contains a positive fraction of the units, by inclusion-exclusion with error O(τ(q))=n^o(1). If q<n/2 then R=2d. Any integral insertion lq has ld≥R by nonpairing and l≥2, so no central hit is possible. The Y scale is comparable to d/n.

   The central exclusions leave at least exp(−8) of the trials. Step 4 loses O(r q/n) out of ≫qβ(q) choices, small enough at the stated cutoff. This contradicts Step 6. Hence u=o(s).

## An ordered prefix

8. Keep the paired holes with H_q≤1, in increasing order of gaps d_j. Their number m is r−o(s). Except for o(s) insertions there is one assigned insertion k_j q_j per retained hole. On trials with F<n/2 at a retained row j, no later assigned integer k'(n−d') with d'>d_j can hit. Indeed e≥0 in (2) and

       0<eF+k'(d'−d_j)<q_j(k'd'+F)/n<q_j,

   whereas the expression is divisible by q_j. The middle inequality uses FY<d_j. Thus for every i≥s/4 and j≤i the number of relevant insertions is at most i+o(s), independent of how large m is.

9. **Sieve used in the prefix.** We recall the elementary [prefix lemma. Put T_i=exp((log i)^4), Z=(log i)^8, b(q)=∏_{p|q,p≤Z}(1−1/p)^(−1). If d_i≤T_i, for fixed K≥2, all but o_K(i) of the first i denominators have the following property simultaneously on intervals J⊂[1,K T_i] of length U≥i/(8K) and supremum ≤6U. At least U/(2b(q)) integers in J are coprime to q. Requiring also coprimality to K! keeps at least this lower bound times β(K!).

   To check this, use odd Bonferroni truncation at order asymptotic to √log i for primes through Z. The rounding cost (1+Z)^(1+√log i+O(1)) is i^o(1). The product tail is o((log Z)^(−3)), by the factorial bound and Σ_{p≤Z}1/p=O(log log Z). The full product is ≫1/log Z by [Length §2](orbits_length.md). For primes in (Z,K T_i] dividing two q’s the reciprocal sum for that pair is ≤log(T_i)/(Z log 2). If ⌈log i⌉ rows lost more than 1/√log i in reciprocal sum each, their union would have sum ≫√log i after pair subtraction, impossible since the sum over all primes up to K T_i is O_K(log log i). The remaining loss is ≤6U/√log i. Finally on any interval of R consecutive integers the sum of b(q)² is O(R+(log Z)^6), by the Euler expansion in Step 7 with primes restricted to Z. These bounds also follow by the harmonic Euler product, without a prime-counting asymptotic.

10. **A short prefix would suffice.** Suppose some i≥s/4 has d_i≤T_i along a subsequence. Fix K≥2. For each j≤i with d_j≥i/K, put a=min(k_j,K) and take

       d_j<F<3a d_j/4,           1/a<Y<4/(3a).

   Then F<n/2 since a d_j<n/2. Also Y>d_j/(2n) and no integral center can block because any assigned or other integral multiplier at this q is ≥k_j. Use all eligible units. Step 9 gives ≥c a d_j/b(q_j) choices outside o_K(i) rows, with c independent of K. If at least a fixed positive fraction of i rows have a d_j/b(q_j)>C₁ i for a sufficiently large absolute C₁, Step 8 and the absolute nonzero estimate in Step 4 leave a fixed fraction of these trials. They meet Step 6 since 1/b(q_j)≥β(q_j). We conclude that

       min(k_j,K)d_j ≤ C₁ i b(q_j)

   outside o_K(i) exceptions among the indicated j. The constants in Shift may depend on K, which was fixed before passing to the subsequence.

11. The previous inequality implies that all but O(i/K)+o_K(i) rows of this prefix have k_j≤K and k_j d_j≤C₁ K i, with fixed implied constants. The gaps below i/K account for at most i/K. For b(q)>K sum the second moment of Step 9 in intervals ending at n of lengths O(i 2^l K) on 2^l K<b≤2^(l+1)K. This costs O(i/K)+o_K(i). For k_j>K use intervals of length O(i 2^l/K) on 2^l≤b<2^(l+1), with the same total.

12. First take K=B large and fixed to retain a positive fraction of j≤i with d_j≥i/2, b(q_j)≤B and d_j≪_B i. For a second, larger fixed K keep these rows except for the o_K(i) sieve exceptions. Use

       d_j<F<5d_j/4,      gcd(F,q_j K!)=1,       2/3<Y<3/4.

   This gives ≫_B i/√K choices by Step 9 and β(K!)≫1/log(2K). A regular prefix insertion k'(n−d') from Step 11 would have e>0 since k'≥2 and k'd'=O_K(i)=o(n), so e=0 is excluded in (2). Then e=O(K) and

       eF ≡ k'(d_j−d') mod q_j.

   Both sides are O_{B,K}(i)=o(n), so this is equality. It forces 0<e<k' and k'|e, impossible. Only O(i/K)+o_K(i) other insertions can interfere, by Steps 8 and 11. Fix K sufficiently large after B. Steps 4–5 leave a fixed fraction of the trials, so Step 6 applies to these many rows. We have proved d_i>T_i at every i≥s/4 for large members of the contrary sequence.

## Very long gaps

13. On each retained index i≥s/4 take the same last window without coprimality to K!. Call the index productive if more than C₂ i eligible integers F occur, for sufficiently large absolute C₂. A productive index has constant acceptance by Steps 4–5 and 8. When d_i>n^(1/10) there are ≫d_iβ(q_i) choices by inclusion-exclusion. Thus by Step 6 the number of productive indices is o(s). This use of short trials is why it is important that (5) of Shift is unnecessary at the smallest d.

14. On the other indices consecutive in this remaining subsequence, say i<i', we have i'≤i+1+o(s)≤2i for large n. Each of the intervals (d,5d/4) for d=d_i,d_{i'} has only O(i) integers coprime to n−d. The shell lemma applies since d_{i'}>d_i>exp((log i)^4). For completeness a proof with the precise asymptotic needed here follows.

   Write L=√log d_i. Partition [L,2L] into full cells of width η=1/8192. By the [prime number theorem, Zagier 1997, p. 705](https://www.ms.uky.edu/~sohum/ma330/files/manuscripts/newman_prime_no_thm.pdf#page=2) each cell contains logarithms of ≫_η exp(L)/L primes. This uses fixed relative intervals at arguments tending to infinity. If log d_{i'}≤exp(L/2), their two denominators have at most exp(L/2)/log 2 common prime divisors by taking their difference. Thus one denominator has ≫_η exp(L)/L available coprime primes on at least half the cells.

   Take one such available prime with logarithm J. Choose a prime P between J/(2η) and J/η. Reduce left endpoints of the good cells modulo J and take their indices in the partition into P bins. Each bin receives at most eight endpoints, so the set A of indices has size ≥P/40. Then 80A fills the prime cycle by the elementary sumset bound |A+B|≥min(P,|A|+|B|−1). For the bound, intersection handles |A|+|B|>P. Otherwise a polynomial in x+y vanishing on A×B, monic of degree |A|+|B|−2 from a putative small sumset, has a nonzero coefficient at x^(|A|−1)y^(|B|−1). Reducing by the monic polynomials of the two grids preserves that coefficient and would give zero by interpolation.

   For D' the gap corresponding to the chosen denominator, target log D'+1/10 modulo J. Choose 80 good cells giving its bin as a sum. A prime from each approximates the target in log within (80·3+2)η<1/16 modulo J. The same integer shift works throughout, by shifting the sum of the left endpoints first. The shift to reach the true log target is nonnegative since 160L<log D' eventually. Multiply by that power of the prime with log J. Varying just one factor gives ≫_η exp(L)/L≫i choices strictly in (D',5D'/4), all coprime to n−D'. This contradiction shows log d_{i'}>exp(L/2).

15. Hence √log d/10 grows by more than one exponential at each such step, so at most log* n+O(1) indices remain. On the other hand there are at least r−o(s)−s/4−O(1)=log* n+3s/4−o(s)−O(1). This is impossible and proves (1).

16. This proof does not reduce the height of an arbitrary list to the near-grid regime. The independent counting estimate concerns a family of genuine tests and is also useful without the iterated-logarithm endpoint. If r≥n^ε for fixed ε>0, then d_m≤n<exp((log m)^4) for m∼r and Steps 13–15 are unnecessary. In particular that version needs no prime asymptotic. All asymptotic cutoffs here are existential.
