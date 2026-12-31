# A majority of odd integers must have a biased divisor

Sprint 5, written against commit fd415a45. “Target A” is the exclusion of Case 1 at height 9n/4.

**Step 1 [statement].** Take n→∞, distinct positive integer speeds V through ⌊9n/4⌋, |V|≤n+o(n), and measure o(1) of times on the unit circle with every ‖vt‖>1/n.
Use an actual weak limit f and Case 1 as in OBJ_ACTUAL_COVER. With Haar probability m on the profinite integers, set

    P_r={s : (s,r)=1},   ρ(r)=m(P_r),   M(s)=∫₀^(9/4) f(x,s)dx,
    Q(r)=E[M(s) | s∈P_r],    Q_n(d)=#{v∈V : (v,d)=1}/(nρ(d)).

Here ρ is the product of 1−1/p over prime divisors, positive almost surely by the finite mean of the reciprocal sum. On fixed integers d, Q_n(d)→Q(d).

**Claim.** In Case 1, the union of multiples of odd squarefree d with Q(d)>1 covers **strictly more than half** the odd integers, in Haar measure relative to the odds.
One finite subunion suffices. In fact some absolute D₀ and δ>0 work for every such limit with d≤D₀, Q(d)>1+δ. For an almost cover at distance Ω(n) from both grids this holds eventually with Q_n in place of Q.
Even without taking multiples, Pr[Q(r)>1, ρ(r)≥1/2 | r odd]>1/5.
Consequently the conclusion of THM_TOTAL_COPRIME holds at this height even when all its tests divisible by 3 **or** 5 are dropped. More exceptions are possible in Step 12.

**Step 2 [events].** Sample odd-prime divisibility indicators under Haar probability, with independent bits of probabilities 1/p. Let U be any measurable event of positive probability in these bits such that Q≤1 almost everywhere on odd marks in U. Write U₃=U∩{3∤r}.
For odd r with ρ(r)>0 take v Haar conditioned on P_r and define

    u_r=Pr[r−v∈U],    t_r=Pr[r−v∈U, r−2v∈U₃].

Parity of r−v is ignored in these events. Both marginal laws on odd-prime bits have density at most 1/ρ(r) relative to unconditioned Haar, since both unary maps preserve Haar on odd components. The two output bits at each odd p are both zero for p|r. Otherwise they are (1,0),(0,1),(0,0) with probabilities 1/p,1/p,1−2/p. These laws are independent across primes.
Let u,t be common nonnegative lower bounds respectively for u_r,t_r at a.e. odd r∈U and at r=1. We prove

    12u+t ≤ 6.                                                        (A)

This allows omissions in very sparse classes. No assumption ensures that they persist on near-units.

**Step 3 [left saturation, THM_UNIT_PRESSURE, THM_THIRD_PAYMENT].** At a.e. odd r∈U one has f(y,r)=1 a.e. on (7/4,2), and also on (5/3,7/4) if 3∤r.
For the first interval any omission f(y,r)<1 gives by THM_UNIT_PRESSURE Step 6

    Q(r)−1 ≥ (1/8) ∫_{2y−2}² E[f(z,s) | s∈P_r, s≡r mod 4] dz.

The right side is positive. The intersection with (7/4,2) has positive length and near-units there are full by THM_UNIT_PRESSURE Step 1 at C=9/4. Any fixed near-unit threshold has positive conditional probability, by excluding small primes then bounding the expected remaining reciprocal sum by ∑_{p>P}p⁻². Restricting to P_r forces more units and does not affect the binary class.

On the second interval use THM_THIRD_PAYMENT (2) at omitted (q,6)=1, d=2−q/n. Keep only q+h with 4|h, (h,q)=1, d/3<h/n<2d/5. The same passage gives
    Q(r)−1 ≥ (1/8) ∫_{d/3}^{2d/5} E[f(y+x,s) | s∈P_r, s≡r mod 4] dx,   d=2−y.
Indeed the finite lower bound has coefficient 1/2 and the conditional class has mass ρ(r)/4. Test against nonnegative continuous functions of the omitted q/n,q, divide counts by n², and use the product of the omitted and selected empirical measures in coordinates q,q+h. Interval boundaries are null. Coprimality truncated to primes through P costs O(∑_{p>P}p⁻²) by counting pairs of multiples, also for |V coprime to q| and ρ(q). The errors in (2) sum to o(n²). The inequality holds almost everywhere for the omitted measure, hence wherever f<1 up to null sets. Since 7/4<y+x<2 this again gives strict excess.

**Step 4 [first right departure, THM_TOTAL_COPRIME Step 2].** Let b∈[0,1/4] be maximal with f=1 a.e. on (2,2+b) on odd U.
If b<1/4 then each right neighborhood of 2+b has positive omitted mass there. We choose omitted odd q=2n+D with D/n→b from above and
    #V*(q)≤(1+o(1))nρ(q),    J_q=o(nρ(q)),                            (B)
where V*(q) denotes the coprime speeds. J_q counts coprime 0<h<q/2 admitting strict clearance somewhere at h⁻¹/q+s/(nq), |s|≤1. By THM_RIGHT_CONTACT Step 7 these sum to o(n²) over free q here, including just above 9n/4. The cited proof uses only compactness of the q/n range away from zero, bounded lifts, finitely many linear comparisons for the maximum strict margin over the shift interval and reduced-fraction spacing. Omitted q are free by height.
At each stage with tolerance ξ↓0, take a neighborhood of width at most ξ. Restrict its omitted mass on odd U to ρ(r)>2c for some stage-dependent c>0 retaining positive mass. By THM_TOTAL_COPRIME Step 2 the omitted empirical measure with the extra coordinates ρ(q), #V*(q)/n converges to the omitted measure with coordinates ρ(r),ρ(r)Q(r). Thus ρ(q)>c and #V*(q)<(1+ξ)nρ(q) leave positive density of choices, even restricting to any fixed union of residue classes containing this positive mass. Take n large last so J_q≤ξnρ(q) is possible. Take all global o(n) errors below to be o(nρ(q)) by the same diagonal choice.
At b=1/4 use q just above the height with ρ(q)>1−ξ and any fixed initial segment of primes avoided, possible by finite congruences and the mean tail bound. Here (B) follows from the size bound and shifted count. Take c=1/2.

**Step 5 [transfer at this departure].** In any real interval of v/n with fixed binary class, restrict to (q,v)=1. Then the proportions with q−v in U and with q−v in U, q−2v in U₃ can be used as lower bounds u−o(1), t−o(1), respectively, in the following precise sense.
Use finite-bit approximants A to U with symmetric difference <ξc. If b<1/4 also require q to occupy a class in which the two probabilities for A are at least u−2ξ,t−2ξ. This is a finite cylinder condition. It retains the mass in Step 4 since at ρ(r)>2c each of the two marginal laws has density ≤1/(2c) against Haar on odd-prime bits. For b=1/4 use the r=1 probabilities of A by avoiding its primes.
For the finite A the counts of v have the corresponding probabilities for the chosen integer q by CRT and inclusion-exclusion, with main scale nρ(q) times interval length times binary class density and error O_A(2^ω(q)) for fixed binary class, negligible since 2^ω(q)≤2√q. Here ω counts distinct prime divisors. Varying interval endpoints are allowed. Binary valuation sets follow by truncation, with tail density 2^(-k) on multiples of 2^k, even after coprimality.
Whenever the indicated reflection should be selected by Steps 3–4, using A instead costs O(ξcn)+o(n) missing labels by weak convergence on fixed position intervals and cylinders. Each map is injective. Real endpoints displaced by O(ξ) cost O(ξnρ(q))+o(nρ(q)) on coprime inputs by inclusion-exclusion. We do not evaluate arbitrary measurable U at integer marks.

**Step 6 [right budget, THM_RIGHT_CONTACT Steps 2–6, THM_W28B_NEXT_INTERVAL Phase 2 Step 3].** For 0<v<q/2 coprime to q set z(v)=#{w∈±V : w≡v mod q}, a(v)=1_{z(v)=0}, B(v)=(z(v)−1)₊, R(v)=B(v)−a(v/2), using modular division and even extension. Then ∑R=#V*(q)−φ(q)/2≤−Dρ(q)/2+o(nρ(q)).
Every negative is −1. Outside at most J_q exceptions its source h with v=±2h, 0<h<q/2, has a(h)=1 and either h≤D or v=q−2h≤D odd and selected, up to o(nρ(q)) exceptions.
Indeed at zero shift there is a unique signed lift w≡2h. The index zero is absent by freeness and indices ±1 by a(h)=1. If |w|>D, shift just past D/w. Another blocker must have opposite sign, index e∈{3,4,5} and (en−q)|w|≤D·9n/4. Thus |w|≤(3/4+o(1))n and w=2h or 2h−q. All alternatives with |w|≤D already fit one of the two paid cases. The lift w=2h with h>D and |w|>D requires e=3. A negative 3h−q requires h≤D and 3h−2q requires h≤2D, exceeding height in magnitude. For w=2h−q=−v with v>D, a positive eh−q requires v≤D by substitution. Hence eh itself must fit. For e≥4 the bound on |w| rules this out, and e=3 needs n−D≤h≤3n/4. This last strip costs O((D−n/4)₊ρ(q))+O(√n) by coprimality, negligible even approaching 1/4 from above.

**Step 7 [retained terms].** Write [v]=1_{v∈V}. All sums below require (v,q)=1. For any W⊆(2D,q/2) of integer indices,
    ∑_{2|v, v≤D}([v]+[q−v]−1) + ∑_{2|v, D<v≤2D} B(v) + ∑_{v∈W} R(v) ≤ o(nρ(q)).         (C)
Indeed on even v≤2D all subtractions a(v/2) with even source cancel with the additions when B=z−1+a on evens ≤D. Remaining odd sources use absent odd labels ≤D, while remaining negatives outside use selected odd labels ≤D. Together they cost at most Dρ(q)/2+O(√n). Apply Step 6 and z(v)≥[v]+[q−v]. In particular R is nonnegative beyond 2D apart from the stated errors.
Except on o(n) inputs h<3n/8 we have [h]+[2h]≥1. This is the pure test in THM_UNIT_PRESSURE Step 5, using coprime denominators between 9n/4+2h and 3n on compact inner intervals and exhausting the range.

**Step 8 [b>0, THM_TWO_SIDED_NEAR_UNIT_SAT].** If b=0 choose fixed small λ>0 with 8λ inside the left near-unit strip and 8λ<1/4. For ≫nρ(q) even h in (λn,2λn), (h,q)=1, all three q−h,q−2h,q−4h are selected. Indeed at odd primes p≤P not dividing q avoid at most three roots, at most two at 3, and at p|q coprimality suffices. CRT gives H≫_P nρ(q) survivors. Each further prime p∤q costs H/p+O_P(√n) per reflection, so total reciprocal losses cost ≤3H/P+O_P(√n log n). Take P sufficiently large and use Markov and injectivity for the o(n) near-unit exceptions.
Now a(h)=a(2h)=0 and R(2h)+R(4h)≥[2h]+[4h]≥1 except for negligible errors. These pairs are disjoint by the interval and lie above 2D. Use them for W in (C). The prefix can lose only O(Dρ(q)+√n)=o(nρ(q)), a contradiction.

**Step 9 [disjoint pairs, adapting THM_W33B_UNCLAMPED_R_CONTACT Steps 15–16].** Put w=min(b,(1/3−b)/2). In (C) the prefix reflections contribute at least bu/2 and the subtractions cost b/2 after normalization by nρ(q).
Pair each even h≤D with odd 2-adic valuation with 2h. Distinct pairs are disjoint. Those with h≤D/2 pay at least b/6 from prefix speed terms since the density of odd valuations is 1/3. For D/2<h≤D use [h]+B(2h)≥[q−2h] by pure doubling. Here v=2h runs over positive even valuations on (D,2D], of density 1/6. Its reflection is on the left strip so this pays at least bu/6.
Finally take v with odd valuation in (D,min(2D,(D+n/3)/2)), of density 1/3. Retain 2v in W. Both q−v and q−2v lie in (5n/3,2n), the first above 7n/4 up to endpoint errors. If both are present then a(v)=0 and B(v)+R(2v)≥[v]+[2v]≥1, since v/n≤7/24+o(1). These B terms are unused, the R terms are distinct, and Step 5 gives a further wt/3. No product of weak limits of membership bits was taken.
Hence b(4u−2)/6+wt/3≤0. Since w/b≥1/6, this proves (A).

**Step 10 [a decreasing family].** Let U consist of marks with no odd squarefree divisor d having Q(d)>1. It is decreasing in divisibility bits. On odd U the finite products of the prime divisors through P give Q≤1 in the limit by dominated convergence. Write r₀=Pr(U). Then u=r₀ works, since conditioning removes possible prime divisors.
For t one may use the joint probability at r=1, by the same monotonicity. This probability is positive whenever r₀>0. Indeed U₃ has mass at least 2r₀/3. For decreasing events E,F on finitely many bits the joint probability at r=1 is at least
    Pr(E) Pr(F) ∏_p (1−2/p)/(1−1/p)²,
over those odd primes. Replace independent pairs one prime at a time. Holding all other bits fixed, each event allows neither, only zero, or both values at that prime. The worst ratio occurs when both allow only zero. The product stays positive since the factors are 1−1/(p−1)². Use finite truncations of the forbidden divisors and continuity from above. Thus r₀≥1/2 contradicts (A), proving the strict majority.

**Step 11 [individual marks].** Put T={ρ≥1/2} on odd marks, α=Pr(T), β=Pr(T and Q>1), all probabilities conditional on odd. Use U=T∩{Q≤1}, an event on odd-prime bits. For r∈U the partner probability of T is at least α by monotonicity. The loss for Q>1 in T is at most 2β by the density bound. This holds also at r=1. Thus α−2β≤1/2 by (A), including null U. The exact estimate α>9/10 in verify.py gives β>1/5.
For that estimate keep primes 3 through 43 and let a be their totient product on a random odd mark. Charge 1 if a≤1/2 and otherwise at most min(1, (1/86)/(1−1/(2a))) for failure, by Markov and ∑_{p>43}p⁻²≤∑_{k≥1}(43+2k)⁻²≤1/86 by integration. The verifier sums these rational weights over every subset.

**Step 12 [consequences and scope].** If S is any odd prime set containing 3, R=∏_{p∈S}(1−1/p), Θ=∏_{p∈S}(1−2/p) and 12R+Θ>6, some odd squarefree d avoiding S has Q(d)>1. Otherwise use U avoiding S in (A), giving u=R,t=Θ. Examples are {3,5} and {3,5,13}. The threshold alone leaves {3,5,11} and {3,5,7} open, consistent with BARRIER_W33B_R_STAR_CEILING.
The majority in Step 10 already holds on finitely many divisors by continuity from below. The family of actual Case 1 profiles is compact by THM_HIDDEN_HOLES Step 2 (uniform grid separation from THM_QUADRATIC_ISOLATION, diagonal realization and THM_CASE2_ALL_HEIGHT). Fixed Q(d) are continuous there. A finite subcover gives D₀ and δ, allowing the margin 2δ for limits. Along any sequence separated from both grids, a violating subsequence would have a Case 1 limit by THM_CASE2_ALL_HEIGHT and convergence on fixed divisors gives the finite assertion. The same subsequence argument gives stability under the retained total-count tests of Step 1 or Step 12, since every violating subsequence has a further weak limit at positive distance from each grid.
THM_FINITE_CONDUCTOR_FULL_UNIT_SAT concerns unit fibers under factorization. Here there is no factorization and no rough persistence, but the low-Q event may be small. EX_F_KILL_TWO_SIDED has higher height and fails actual tests. Restricted band laws alone are insufficient. The unrestricted case of target A and the larger native bridges remain open.
