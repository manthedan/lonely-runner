<!-- Sprint 9 (27 December 2026) source file round10/prime/orders.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Almost every order on one primitive normalized sublist

27 December 2026, phase 10. Proposed strengthening of Polynomial §§1–14. The unit numerator and the idea of real smoothing are from there. I use an elementary bound for the probability of a divisor in a moving multiplicative interval. It is proved below. The strongest form appears in §§16–25, with the witness height at most an arbitrarily slowly growing factor times the seed height. The test now reaches **all but o(n) orders** in the ordinary range and does not need polynomial height itself. No prime distribution theorem, kernel, induction hypothesis or initial time is used.

## Statement and one normalization

1. Let V have at most n distinct positive integer speeds. Fix ζ>0, A≥1. Suppose a sublist X has size >(1/2+ζ)n and with G₀=gcd X, M=max X satisfies log(M/G₀)≤(log n)^A. Put L=log n. There is a **single** G|G₀ with G₀/G=n^o(1), depending only on n,V,X, such that

       Y={v/G : v∈V, G|v, v≤M n⁶},      gcd Y=1.

   For each fixed 0<δ<1/2 there exists c=c(δ,ζ)>0 such that if no time has every ‖vt‖>(1+c)/n, then

       #{r∈[δ n,(1−δ)n]∩ℤ : ∀y∈Y, r∤y} = o(n).                         (A)

   In particular on a sequence with p_n(V)=0 (including hypothetical ordinary failures), all but o(n) integers r≤n divide members of that same Y, by sending δ down **after** taking the limit. This is a density statement, with no conclusion for one prescribed order or all primes. It does not require the members serving different r to be distinct.

2. Set F=⌊√L⌋. Start G=G₀. At each step write v/G=a_v/q_v reduced. If more than n/L^(1/4) labels through M n⁶ have 1<q_v≤F, divide G by the lcm of these denominators. They divide G, and all those rows become integral permanently. Thus there are ≤L^(1/4) steps, losing O(L^(1/4) F log F)=o(L) in log. Each new G is the gcd of the preceding G and the participating speeds by prime valuations. Since X is always retained, the final integral speeds through the cutoff have exactly this gcd. At the stop, for v≤M n⁶ and q_v≤n³,

       log a_v ≤ log(M/G₀)+o(L)+9L = O_A(L^A).                            (1)

   This is the only height restriction on the numerators that the counting argument will need.

## A narrow region of divisors

3. For q>F let J(q)=1+log log(3q). I claim, for each fixed C>0, that uniformly over the positive integers a with log a=O_A(L^A) and F<q≤n³,

       J(q) Pr_{1≤r≤n} [q exp(−C J(q)²) ≤ gcd(r,a) ≤ q] = o(1).            (2)

   The probability is for a uniform integer. If log q>(log L)³, the lower endpoint is ≥√q for large n, and

       E log gcd(r,a) ≤ ∑_{p|a prime} log p/(p−1) = O_A(1+log L).

   Indeed split at L^(A+1), using the dyadic prime bound of [Rough §1](rough.md) below it and log a above. Apply Markov and J(q)=O(1+log L). In the other range I bound even the event of **any** divisor in that interval, irrespective of a.

4. **Elementary normal-order bound.** Write J=J(q), Z=q^(1/100) and

       T(s)=∑_{p^j≤Z, p prime, j≥1} 1{p^j|s},       μ=∑_{p^j≤Z} 1/p^j.

   Here μ is between positive absolute multiples of J for q large. For the lower bound expand the Euler product through Z, which dominates the harmonic sum through Z, and take logs, as the terms beyond the first powers are bounded. For the upper bound sum 1/p in dyadic shells using the same elementary bound on the sum of log primes, and add the convergent higher powers.

   For s uniform in [1,N] with N≥q^(1/2) the twelfth moment E(T−μ)¹² is O(J⁶), uniformly. Compare with independent prime coordinates, the variable at p counting levels through Z with nested tail probability p^(−j) for level j. The exact joint probability of any ≤12 divisibilities differs from the model's reciprocal lcm by ≤1/N. In the expanded centered moment the comparison costs O((Z+μ)¹²/N)=o(1). In the independent sum, each prime contributes centered absolute moments of orders 2 through 12 of size O(1/p), by its geometric tail. A monomial with a singleton prime vanishes, so at most six distinct primes contribute. Summing their reciprocal products proves the bound. Thus

       Pr(|T(s)−μ|≥μ/4) ≪ J^(−6).

5. Except on O(Z^(−1/2)) probability in r, every prime p≤Z has its valuation in r within the levels counted in T. To see this, count multiples of the first power above Z at each prime. Up to √Z each costs <1/Z and above it each costs ≤1/p². Outside this exceptional event T(r)=T(d)+T(r/d) for every divisor d. For a typical r with T(r)≤5μ/4, each factorization r=dt must then have either T(d)<3μ/4 or T(t)<3μ/4.

   Partition [q exp(−C J²),q] into O_C(1+J²) dyadic ranges [B,2B] allowing overhang. Here B≥q^(3/4) for q large and n/B≥q^(1/2) since log q≤(log L)³. In each range count pairs d≤2B, t≤n/B, ignoring the product bound. Either exceptional count costs O(n J^(−6)) by §4, with floors absorbed. The resulting probability for a divisor in the entire interval is O_C(J^(−4)+Z^(−1/2)), proving (2). This is where a second moment alone would lose the desired saving.

## Unit grid estimates

6. For 1≤b integral write f(b)=b/φ(b). The elementary bounds used below are

       f(b) ≪ 1+log log(3b),       τ(b) f(b) ≪ b^(1/4),                    (3)

   where τ counts divisors. To see the first, take t=2+log b. The contribution to log f from prime divisors >t is O(1) by counting prime factors. For primes through t compare the Euler products at 1 and 1+1/log t. The log ratio is at most ∑_{p≤t} log p/((p−1)log t)=O(1) by the binomial bound on dyadic intervals. The second product is at most 1+log t by integration. The second estimate of (3) follows from f(b)≤τ(b) and τ(b)≪b^(1/8), as in Rough §4.

7. Fix small ε>0. Remove those r≤n with

       ∏_{p|r, p>K} (1−1/p)^(−1)>1+ε

   for a fixed sufficiently large K=K(ε), all products here over primes. This removes at most εn orders because the mean logarithm is ≤2∑_{j>K}1/j². For all remaining r we have f(r)≪_ε 1. Also if q>F and b|rq, then f(b)≪_ε J(q). With Z₀=max(K,(log q)²), the primes of b above Z₀ contribute a factor ≤(1+ε)(1+o(1)) to f(b), since the log contribution from q there is O((log q)/Z₀).

8. Let j be uniform over the units modulo b>1, ρ=(1+c)/n, c<1/10. For any x>0, let z be independent uniform on [−x,x]. At all b>1,

       Pr(‖j/b+z‖≤ρ) ≪ ρ f(b).                                         (4)

   If x≤1/n a hit requires the nonzero unit fraction to have distance ≤ρ+x, costing ≤2(ρ+x)f(b). For 1/n<x≤1 multiply the latter bound by the uniform upper bound 2ρ+ρ/x from one extra period per eligible center. For x>1 use the latter bound alone. Counting nonzero integers here avoids a spurious 1/b term.

9. For good r as in §7, q>F and b|rq, set J=J(q). There exists an absolute constant C₁ such that uniformly in the shift and x,

       Pr(‖j/b+z‖≤ρ) ≤ (1+ε+o(1))2ρ
               + exp(C₁ J²) min(1/b, ρ/(b x)).                            (5)

   Drop the restrictions at primes >Z₀ for an upper bound before dividing by the original unit density. For the remaining primes use inclusion-exclusion through the next even integer above 100J, an upper bound by the alternating binomial identity. The sum of their reciprocal primes is at most log Z₀≤3J eventually, so the omitted absolute reciprocal tail is ≤∑_{k>100J}(3J)^k/k!≤exp(−100J) for large J. The count of terms is ≤exp(O(J²)) since log Z₀=O(J). For each squarefree product d of those primes, start with unrestricted j mod b and require d|j. The resulting joint probability is 2ρ/d with error ≤1/b by counting a translated b/d-grid including endpoints. Alternatively the grid probability as a function of z has period d/b with mean 2ρ. The leftover portion after complete periods contributes error ≤ρ d/(b x) before weighting by 1/d, since the absolute error of integration on a partial period is at most the integral over an entire period. These estimates also allow a fixed extra translation. Multiply by f(b)≪_ε J. The main density factor after normalization is ≤(1+ε)(1+o(1)) by §7 and the omitted tail is negligible. Increasing the absolute C₁ absorbs the constant depending on ε since q>F→∞. For q=1 and b|r the same statement holds with a constant O_ε(1) replacing exp(C₁ J²), by the finite full expansion on primes through K.

10. For a fixed 1<b≤(1−δ)n, take c<δ/4. When x≤δ/(2b), the distance after displacement is ≥(1−δ/2)/b>ρ for all unit centers. For x=X₀ exp(−D) with arbitrary X₀>0 and D uniform on [2L,4L], (5) therefore gives average cost ≤(1+ε+o(1))2ρ for both q=1 and F<q≤n³, b|rq, b>1. Indeed the range δ/2< b x ≤exp(2C₁J²) has D-length O_δ(1+J²) and costs O_ε(ρ J) per D by (4). Since J=O(log L), the average contribution is o(ρ). Above this range the last term of (5) is o(ρ). For q=1 use the cutoff L for b x instead, giving length O_δ(1+log L) and error O_ε(ρ/L) above. Only this small-b estimate uses the silence from having no shift before z.

## Missing orders

11. Test any remaining r∈[δn,(1−δ)n] missing from Y, in the sense of (A). Sample

       t=N/(rG)+y,       N uniform over units mod rG,
       D uniform on [2L,4L],       y uniform on [−exp(−D)/M,exp(−D)/M],

   independently except for the indicated width. Every v∈X is strictly safe at ρ since an integral v/G here is not divisible by r, hence its center has distance ≥1/r and its displacement ≤n^(−2). For v>M n⁶, the displacement phase width on one side is ≥n², costing ≤2ρ+ρ/n². For the others put a=a_v, q=q_v, d=gcd(r,a), and b=rq/d. Then b>1, since b=1 would imply q=1 and r|a. The center of vt is a uniform unit fraction of denominator b by projecting the units modulo rG and multiplying by the reduced numerator. This includes p|G for any prime p|r with no coprimality assumption. The random displacement in this phase has the form in §10 with X₀=v/M.

12. The remaining costs outside X are as follows.
   * For q>n³, the discrepancy τ(b)/φ(b)≪b^(−3/4)=o(1/n) by full inclusion-exclusion, (3) and b≥q. For 1<q≤F, (4) costs O_ε((log L)/n) each, totalling o(1) by §2.
   * For q=1 or d≥q use §10, since b≤r. For F<q≤n³ and d<q exp(−C J(q)²), take C>C₁+1 fixed. Since b≥δn exp(C J(q)²), (5) gives ≤(1+ε+o(1))2ρ uniformly.
   * The remaining range is contained in (2), costing O_ε(J(q)/n) by (4) on each occurrence. Averaged over **all** integers 1≤r≤n, giving zero charge at excluded or nonmissing r, this costs o(1) after summing over v by (1)–(2). Nothing here conditions the probability in (2) on r being missing.

13. Choose c>0 and ε>0 small enough that (1/2−ζ)(1+c)(1+ε)2<1 and c<min(δ/4,1/10). With no strict clearance at ρ, the union of hits must have probability one at each good missing r. All charges except the final exceptional range of §12 sum to at most (1/2−ζ)(1+c)(1+ε)2+o(1). Hence only o(n) good r can be missing. Take c fixed with slack and send ε down to zero after the limit to account for the discarded εn orders. This proves (A).

14. **Composition.** Suppose the supplied scalar majority has log height ≤L^A relative to G₀. Use that G₀ as the reference in Common §§1–2, increasing D₀ if needed. For every sufficiently large fixed i, **all** V labels underlying Y here belong to that U. Indeed v≤M n⁶ and q_v relative to G₀ divides G₀/G, whose primes are ≤F and log size o(L). Thus the earlier individual log height is ≤L^A+O(L), and the denominator divides Q₀ of Common. In particular gcd U divides G, since the speeds underlying Y have gcd G. Every order found here therefore still divides some member of U/gcd U. Combined with Length §2, at an arbitrary ordinary failure the same common U has tiny strict-safe length, all-but-o(n) divisibility and the grouped marker obstruction. Only the supply of the initial majority is conditional in this deduction.

15. **Limit.** Separation §§1–4 passes even every divisibility test in (A) with an initial majority, yet has strict safety. In particular (A) does not identify a cover or establish a linear height bound. The next test is whether the order witnesses can be forced to have a small cofactor or to belong to distinct short neighborhoods of the ordered speeds, beyond the packing obstruction of Packing §§1–9. The exceptional density in (A) still allows individual exceptional primes. The older prime-count conclusion should be retained in regimes where it applies.

## Stronger conclusion at a much shorter height cutoff

16. **Arbitrarily slow enlargement.** Let f=f(n)→∞ be any prescribed positive function. In §1 one can replace the cutoff M n⁶ by

       M min(f(n),n⁶)

   throughout the **definition of Y and the normalization procedure**. Thus Y is primitive already below this cutoff. The constant c in (A) and G₀/G=n^o(1) are unchanged in scope. The new G may depend on f. The containment proved in §14 above is unchanged. In particular the conclusion concerns the physical speeds of the witnesses even if the normalized list is allowed much higher speeds. It applies to every sequence of supplied majorities with the given ζ and A. This uses an additional idea beyond the proof above. Very fast integral multiples of r need not have a negligible individual contact probability. The hits near zero are nested, and one can bound the union once per r.

17. **Two uniform estimates.** Use J(z)=1+log log(3z) for real z≥1. The proof of (2) works for any real z→∞ in place of q, with z≤n¹⁰ and log a=O_A(L^A). In particular for every fixed C>0,

       J(z) Pr_{r≤n}[ z exp(−C J(z)²) ≤ gcd(r,a) ≤ z ] = o(1).                (6)

   Uniformity here means the supremum with lower bound z≥z_min(n) tends to zero whenever z_min→∞. The large-z case still uses J(z)=O(log L) and Markov. In the other case all the dyadic lower endpoints are ≥z^(3/4) for sufficiently large z, and n≥z^2. Nothing required z integral. In (5), retaining b|rq, one may use J(z) in place of J(q) whenever z≥q and z→∞, including q=1. Indeed truncate the prime restrictions at max(K,(log z)²), with 100J(z) levels as before. The discarded q-primes have total reciprocal sum O(log q/(log z)²)=o(1), and f(b) of §6 is O_ε(J(z)). The error in (5) is uniform, for fixed ε, as z→∞. In what follows the enlargement function f(n) and the ratio b/φ(b) play separate roles.

18. Put f₀=min(f(n),n⁶), and perform §2 only through M f₀. The gcd proof and number of steps remain valid. In (1) the bound on log a_v still holds for **all** v≤M n⁶ with q_v≤n³ by the same height and ratio inequalities, irrespective of the cutoff in the procedure. There are at most n/L^(1/4) rows through M f₀ with 1<q≤F. Choose c as in §13 with room for all sufficiently small ε. Use good orders from §7 in [δn,(1−δ)n] missing from the new Y. Use the same trial as §11 except that

       D=L+t,       t uniform in [T,2T],       x=(v/M)exp(−t)/n,

   with T a sufficiently large **constant** depending only on δ, ε and the slack. Choose exp(−T)<δ/4. The original X is again strictly protected since 1/r−x>ρ. For v>M n⁶ the displacement alone still costs ≤2ρ+o(1/n). For v≤M n⁶ and q>n³ the full unit discrepancy suffices as before. Below consider v≤M n⁶ and q≤n³. The order is b=rq/d with d=gcd(r,a). The argument bounds the cost of a union for each r, in addition to costs summed and averaged over r. Uniform r estimates on exceptional sets are **never** normalized by the proportion of missing orders.

19. **Unit denominator b=1.** Such a hit requires q=1 and r|a. At any missing r it also requires v>M f₀. For fixed r and t, if x<1/2 the hit is exactly |y|≤ρ/v, where y is the single common displacement of §11. Over all these v the intervals are nested, so the cost of their entire union is at most (1+c)exp(2T)/f₀=o(1). For x≥1/2 charge each hit at ≤2ρ+ρ/x≤4ρ. At a fixed row the event r|a, r≥δn has frequency O_A((1+log L)/L) over r≤n by the mean-log-gcd bound of §3, since log d≥log(δn). The sum of these latter charges is o(1) on average. The two cases exhaust b=1 including displacement ties.

20. **An averaged transition bound.** At b>1 put Q=2n q x/δ, so that bx=(r/n) δ Q/(2d). Whenever Q≥q and Q→∞ uniformly in the range under consideration, and Q≤n¹⁰, the portion

       δ/2 < b x ≤ exp(2 C₁ J(Q)²)                                           (7)

   forces

       (δ²/2) Q exp(−2C₁ J(Q)²) ≤ d ≤ Q.

   Its cost at a single row for good r is O_ε(ρ J(Q)) by (4). Thus its cost on average over r≤n is o(ρ) by (6) with a larger fixed C. Here Q is fixed by the row and t before r. For bx above (7), (5) with z=Q gives ≤(1+ε+o(1))2ρ from the bound involving x. Below or at the lower end of (7) there is no contact if b≤r by §10. These observations permit two separate uses.

21. For **v>M f₀**, Q/q≥2 f₀ exp(−2T)/δ→∞. If b>r then bx≥δ f₀ exp(−2T)>δ/2 eventually. Thus §20 covers all b>1 on these labels, including bounded q. Throughout v≤M n⁶, q≤n³, we have Q≤n¹⁰ for large n.

   For **v≤M f₀ and q>F**, if d<q exp(−C J(q)²) use (5) as in §12. If q exp(−C J(q)²)≤d≤q, use (6) at z=q and the cost (4). If d>q, then b≤r and silence holds for bx≤δ/2. For any other bx, Q>d>q>F, so §20 applies. Thus all transitions in this case are controlled as well.

22. **The bounded denominators through the cutoff.** For v≤M f₀ with 1<q≤F use §12 with the new stopping rule, at total cost o(1). At q=1 all these labels satisfy 1<b≤r. The only issue is (5) for the fixed-prime truncation in §9. Set a fixed cutoff B₀ sufficiently large depending on ε that the error O_ε(ρ/(b x)) is ≤ερ when bx>B₀. When bx≤δ/2 the hit is impossible. The interval δ/2<bx≤B₀ has t-length ≤log(2B₀/δ). On this interval (4) costs O_ε(ρ), because b|r. Choose T large enough that its averaged contribution is ≤ερ. This choice precedes n and f₀→∞. Thus the total per such row outside X is ≤(1+2ε)2ρ. The quoted coefficient can be relaxed to 1+3ε to absorb any rounding or asymptotic errors.

23. Summing §§19–22, the per-order budget outside X is at most

       (1/2−ζ)2(1+c)(1+3ε)+o(1)

   plus nonnegative exceptional charges of average o(1) over the original n orders, extended by zero on the unused r. The bound is strictly below one apart from the exceptional charges. Argue exactly as in §13 and then let ε↓0. G and Y were chosen before ε, T and δ. This proves §16. The proof gives no rate uniform over all choices of f. It also shows, for every tolerance η>0 and δ, that one sufficiently large **fixed** enlargement depending on η,δ,ζ suffices for at most ηn missed orders in the same regime. To see the latter by contradiction, take increasing fixed enlargements and arbitrarily large violating n for each. Define a function taking these values at the selected n and diverging elsewhere. This contradicts §16.

24. **Sharp practical obstruction.** The density conclusion with the short cutoff can detect failures of the earlier necessary condition. For large n put u=⌊.6 n⌋ and take the initial segment [1,u] as X. Partition u+1 through n into consecutive groups of three, merging any shorter last group into its predecessor. Add the product from each group. These products exceed u n, and are at most n⁵. They are distinct by monotonicity and the larger final group's size when a merge is used. Fill the remaining slots up to n−1 with distinct integers exceeding n⁸. The gcd is one. Every r≤n divides an integral member through M n⁶ with M=u. Yet at the cutoff M log n the list misses a fixed positive proportion of the interior orders with δ=1/10, so §16 supplies strict improvement. This illustrative family has other direct proofs by separation of sizes. The genuine restriction of §16 is that packing **only much faster** products can no longer certify divisibility at a hypothetical failure. Packing at comparable or lower scales, as in Packing §§7–9, is still possible. Whether a universal fixed multiple of M suffices for the all-but-o(n) conclusion, in the presence of arbitrary other speeds, is open in this argument.

25. **Control of the normalized height itself.** In §§16–23 prescribe any second function g(n)→∞ and insist also on G₀/G≤g(n), without changing the cutoff M f₀. Replace F in §18 and §2 by

       F=⌊min(√L, (log g(n))^(1/4))⌋

   and trigger at more than n/√F labels. There are at most √F operations, each costing ≤F log F in log. Hence log(G₀/G)≤F^(3/2)log F, which is o(L) and o(log g(n)). The cost for 1<q≤F in §22 is now O_ε(J(F)/√F)=o(1), using (3),(4) and f(r)≪_ε 1 on good r in the notation of §6. The uniform estimates (6) and §17 only need F→∞. Every other estimate of §§18–23 is unchanged. Choose both enlargement functions to be the square root of any prescribed h(n)→∞. Then

       max Y ≤ h(n) M/G₀,        gcd Y=1,

   and **all but o(n) orders through n divide members of Y** at p_n(V)=0. Y contains the integral image of every label of X. Equivalently, for every tolerance η>0 a fixed height factor depending on η and the seed constants suffices for ≤ηn exceptions. This follows by the diagonal argument of §23 applied to the existence of such a primitive normalized sublist. The cutoff in §16 and the last normalization bound are separate strengthenings over §1.

26. **Where this stops.** For a polynomial seed one keeps the degree up to an arbitrarily small multiplicative enlargement of the height, with the latter factor still tending to infinity. This is a density assertion at the original horizon n. For the consecutive example it is entirely consistent with ordinary equality. An upper bound on the number of missed primes of a specified size does not follow from a density-zero exceptional set. Nor have I shown that every contributing label is needed for the original problem. Compare the individual unit concentration example of Polynomial §15 before attempting to bound (4) by an absolute constant times ρ throughout.
