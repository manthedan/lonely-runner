# An occupancy bound at every omitted odd denominator above 2n

Sprint 5, written against commit fd415a45. Independent of the other Sprint 5 proofs.

**Step 1 [claim].** Use actual Case 1 of OBJ_ACTUAL_COVER at C=9/4. Thus V_n consists of distinct positive integer speeds through ⌊9n/4⌋, |V_n|≤n+o(n), and the measure on the unit circle where all ‖vt‖>1/n tends to zero. Let f be the profinite weak profile, μ Haar probability, ρ(r)=∏_{p|r}(1−1/p), O(y)=E_μ[f(y,s) | s odd], and

    A(d)=∫₂^{2+d} O(y) dy.

For almost every odd omission (2+d,r) with 0<d<1/4, in measure (1−f)dy dμ, we have

    A(d) ≤ (31/54)d + (3/4−2d/9)(1−ρ(r)).                            (1)

In particular wherever the average odd occupancy from 2 exceeds 31/54, omissions are bounded away from ρ=1 locally. This holds without a finite conductor, detection, or a hypothesis on the opposite side of 2.

**Step 2 [right budget, THM_RIGHT_CONTACT, THM_W28B_COPRIME_BUDGET].** For omitted odd q=2n+D through the height put d=D/n, u=ρ(q), V*={v∈V_n:(v,q)=1}. Write [v] for membership in V_n. The following sums use positive coprime slots below q/2. Let z(v) count signed representatives in ±V_n modulo q, a(v)=1_{z(v)=0}, B(v)=(z(v)−1)₊ and R(v)=B(v)−a(v/2), using modular division and even extension.
By THM_RIGHT_CONTACT Steps 2–7, used as in Wave 28B Steps 4 and 6, outside o(n) of these q all but o(n) negative terms R(v) have missing predecessor h, v=±2h mod q, with h≤D or with odd v≤D selected. Indeed q has no selected multiple, D≤n/4, and a possible ternary escape n−D≤h≤3n/4 contributes at most one input. The errors can be made uniform after removing o(n) orders by the o(n²) total. Equivalently one may first exhaust compact d-intervals.

Doubling permutes signed slots up to sign, so ∑R=|V*|−φ(q)/2. Expand B=z−1+a through D. The subtractions at even v through 2D cancel precisely the additions through D. The remaining odd v through D contribute z(v)−1−a((q−v)/2)≥−1 except for the counted errors. In fact if a((q−v)/2)=1 and z(v)=0 then the negative R(v) would have neither permitted form. The odd count is uD/2+O(√n) by inclusion-exclusion. Discard all other unused nonnegative terms, paying the same exceptional errors, to obtain

    ∑_{even v≤D} ([v]+[q−v]−1) + ∑_{even D<v≤2D} B(v)
         ≤ |V*|−nu+o(n).                                               (2)

**Step 3 [two disjoint sets of reflections, THM_W33B_UNCLAMPED_R_CONTACT].** Pair h≤D of odd 2-adic valuation with 2h. The pairs are disjoint. For h≤D/2 the two prefix bits contribute at least one per pair, apart from o(n) exceptions by pure doubling below 3n/8 (Wave 28B Step 3). There are uD/6+o(n) such pairs since odd valuations have density 1/3, independently of coprimality with odd q. For D/2<h≤D use [h]+B(2h)≥[q−2h] by the same pure test. The indices v=2h are precisely the integers of positive even valuation in (D,2D] subject to coprimality.

Now define sets of speed labels, without coprimality restrictions,

    P = {q−v : 0<v≤D, v even},
    L = {q−v : D<v≤2D, ν₂(v) positive and even}.

Both are odd, and they are disjoint. The prefix subtraction is uD/2+o(n). Equation (2) gives

    |V*∩(P∪L)| ≤ |V*|−nu+uD/3+o(n).                                  (3)

Counts used here and below are uniform for q of this size. At fixed 2-power modulus use inclusion-exclusion with error O(2^ω(q))=O(√n) on each progression, where ω counts prime divisors. Truncate valuations at k with error O(n/2ᵏ+1) and let k grow after n.

**Step 4 [noncoprime labels, adapting Wave 28B Step 5].** On inputs h sharing an odd prime with q use the following disjoint costs. Each output still shares a prime with q.

* For 0<h<3n/8 of nonnegative even 2-adic valuation, take h or 2h, giving (1−u)n/4+o(n) by density 2/3.
* For 3n/4<h<n take h or 2h, giving (1−u)n/4+o(n).
* For odd n/2<h<3n/4 take a multiple among h,2h,3h,4h, giving (1−u)n/8+o(n).

Each assertion allows o(n) exceptions by the pure and multiple tests of Wave 28B Step 3. The third family has disjoint images by position. Its singles are odd above n/2, its doubles above n, its triples odd above 3n/2 and its quadruples above 2n, so the other two families cannot intersect it.

Only the triples can meet P∪L. For 3h in P the preimage has length D/3 with odd density 1/2. For 3h in L the length is D/3 with binary density 1/6 since q−3h is invertible as an affine map at two. Restrict to noncoprime h in both counts. Hence at most (1−u)2D/9+o(n) prices are lost in excluding P∪L. Add the noncoprime selections in P∪L to (3) using this disjoint lower bound and |V_n|≤n+o(n). This yields

    |V_n∩(P∪L)| ≤ D/3 + (1−u)(3n/8−D/9) + o(n).                     (4)

**Step 5 [binary uniformity, THM_UNIT_MEAN].** The P count divided by n is A(d)/2+o(1). For each j≥1 the L inputs with ν₂(v)=2j map to a single odd class modulo 2^{2j+1} on (2−d,2), up to endpoints. THM_UNIT_MEAN gives mean at least 5/12 on each of its two unit classes modulo three. Nonnegativity on the remaining class gives 5/18. Thus the L count divided by n is at least (1/6)(5/18)d−o(1)=5d/108−o(1). These estimates hold uniformly over q by first fixing finitely many binary classes and using weak convergence on moving position intervals by a finite mesh and atomlessness. The tails of the valuation weights tend to zero. Substitute in (4) and double to get (1) for all but o(n) such q up to o(1) errors. Transfer to omitted mass by joint weak convergence with ρ as in THM_TOTAL_COPRIME Step 2. Truncating ρ at p≤P₀ costs O(∑_{p>P₀}p⁻²) in mean in both models, and A is continuous.

**Step 6 [only right detection, OPEN_W30B_BELOW_HALF_AFTER_THIRD].** Take a set S of odd primes with r₀=∏_{p∈S}(1−1/p)>31/54. On every open subinterval of (2,9/4) assume positive omitted mass on odd marks avoiding S implies positive omitted mass with ρ>1−ε for every ε>0. This includes arbitrary dependence on the binary and S-adic coordinates alone on odd labels there, by independence and the summable mean loss outside S.

In Case 1 let b be the maximal initial right width full on the odd marks avoiding S. Then b>0 by THM_TWO_SIDED_NEAR_UNIT_SAT and detection. If b<1/4 choose omitted marks with d→b from above and ρ→1 where (1) holds, possible by detection. Thus A(b)≤31b/54 while fullness gives A(b)≥r₀b, impossible. If b=1/4, use the unconditional exterior bound of THM_W62E_TRANSFER Step 9 with nonnegative exterior R, giving A(1/4)≤(6587/12000)/4, again impossible. Apply THM_CASE2_ALL_HEIGHT to obtain o(n) distance to one of the two grids on this limit, hence to the nearer grid before extraction if every limit has the detection property.

This removes the entire left-side detection hypothesis of THM_W30B_R_GT_HALF_CLOSURE for this range. Examples include {3,11} and {5,7,11,13}. The condition concerns only missing mass above 2. The remainder of the right-only branch, e.g. {3,7} and {3,5}, and general stability are open by this method. EX_F_KILL_TWO_SIDED has higher height and only models a weaker band condition.
