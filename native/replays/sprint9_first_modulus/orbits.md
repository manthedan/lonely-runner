# Many simultaneous safe translates at an unrestricted order

Chair draft, 27 December 2026. The two tools were originally losing for different reasons. A projected strip at double width forgets which lift it blocks. A test counting forbidden classes at every possible base can lose on bases which the stationary part already excludes. At a missing index, the center of every remaining obstruction is the **same integer**, tested for divisibility by different orders. Keeping this integer makes the two methods fit together.

## Result

1. Let n include the observer. Let V be n−1 distinct positive integers and D any positive integer. Write
   ~~~
   k = |V ∖ D·[1,n]|,
   X = {t in R/Z : ‖v t‖≥1/n for all v∈V},
   P_D(x) = D^(−1) #{j mod D : (x+j)/D ∈ X}.
   ~~~
   No height, induction or divisibility premise is imposed. For every ε>0 there exist ξ>0 and N such that for n≥N and k≤ξn,
   ~~~
   max_x P_D(x) ≥ exp(−1)−ε.                                                (1)
   ~~~
   This is a simultaneous statement about a full orbit. For example, when D itself grows the orbit contains a positive proportion of safe points, possibly isolated. The constant is a lower bound, without a claim of sharpness. For fixed D and k≤ξ_D n/log log n, [the discrete reduction](orders.md) gives the **sharp** fraction, including improvements to 1 at D=2, 1−1/p at D=p or 2p for odd primes p, and 8/15 at D=15 or 105. See there for the exact statements.

2. A useful extension is to an arbitrary common step progression of length (2−δ)n, conditional on the structural part of Progression (sprint file not copied here). If only ordinary **length** is bounded below there, a fixed positive fraction of translates follows by averaging. The stronger numerical lower bound (1) uses the near-initial-grid premise. See the scope discussion in the guide (sprint file not copied here).

## Proof

3. We may argue along any sequence with k=o(n). A contrary assertion for some fixed ε would supply such a sequence by taking ξ→0 and n→∞. Write the k exceptional speeds as
   ~~~
   v / D = p / h        in lowest terms,        h | D.
   ~~~
   Let z count the speeds with h>1. There are k+1 missing d∈[1,n]. Set g=n−d and σ=g/n as in [Packing §§5–7](packing.md). A missing d is removed whenever an h=1 exception has d|p and m g<n for m=p/d. Each such speed removes at most one d, by [Packing §8](packing.md). Let A be the set of remaining missing indices. Then |A|≥z+1, including a possible d=n.

4. Fix 0<η<1/20, put b=1−η, b'=1−η/2, δ=η/10. At a retained d<n choose a mod d coprime to d, and use
   ~~~
   x=(a+Y/n)/d,   t=(x+j)/D=(a+d j+Y/n)/(Dd),     j mod D.
   ~~~
   For g≥δn take b<Y<b' and w≤g/b' when d≥2, with w in (g,n] satisfying aw≡−1 mod d. For 0<g<δn take 2σ<Y<3σ and n/8<w≤n/4. At d=n use all units and Y=0. In each case the base choices number ≫_η φ(d) in a, with uniform Y in its indicated interval or at its atom. By [Packing §§5–8](packing.md) all grid indices except d clear, no h=1 exception can hit centrally, and for uniform j the probability of **any** noncentral exceptional hit is
   ~~~
   O_η(k/(n β(d))),        β(d)=φ(d)/d.                                    (2)
   ~~~
   Here and throughout this proof the hit is strict. Formula (2) is uniform in every height. It averages over the base and its D lifts, before any filtering.

5. For h>1 put the exception on the row d when d|p and mY<h is possible in the specified window, including Y=0. Call the set of such exceptions L_d. Every central hit from this speed requires
   ~~~
   h | a+d j.                                                               (3)
   ~~~
   In particular gcd(h,d)=1. The starting residue a in a given row can be arbitrary among those allowed. All the divisibility events (3) have their usual joint distribution for a uniform integer modulo the lcm of their h, since that lcm divides D and is prime to d. This simultaneous alignment would be lost by bounding each blocked class separately. By positive association of divisibility avoidance, proved by conditioning on independent prime valuations in [Packing §10](packing.md), the fraction of j avoiding all (3) is at least exp(−C_d), where
   ~~~
   C_d = ∑_{v∈L_d} −log(1−1/h).
   ~~~
   The sum may overcount repeated orders, which only helps the bound.

6. **Cost of one speed over all rows.** The m from a fixed p/h are distinct positive integers prime to h. For g≥δn we have m<h/b. For the other rows
   ~~~
   p/n ≤ m ≤ p/(n(1−δ)),       m−p/n = mg/n < h/2.
   ~~~
   The strict right inequality also holds at g=0. If there are only top rows, all their m lie in a half-open interval of length h/2 and give at most φ(h) choices. If there is a lower row too, then p/n<h/b and all m lie below h/(b(1−δ)). When h≤1/(4η) this last bound is <h+1, so at most φ(h) choices remain. Since
   ~~~
   −log(1−1/h) ≤ 1/(h−1),       φ(h) ≤ h−1,
   ~~~
   the total over rows is at most one in either of the φ(h) cases. For h>1/(4η), the crude bound h/(b(1−δ)) on the number of m costs at most 1+O(η), with absolute implied constant. We have proved
   ~~~
   ∑_{d∈A} C_d ≤ (1+O(η)) z.                                               (4)
   ~~~
   This is uniform over all moduli D, including those with arbitrarily many prime divisors.

7. When k<n/(log log n)² the error in (2) is o_η(1) on every row, by [Length §2](length.md). Otherwise first consider z=o(k²/n). The stationary sublist of multiples of D has k−z exceptions, still ≥√n eventually. By [Length §1](length.md) its safety has measure ≫(k/n)². Every stationary-safe base gives all D lifts for that sublist. On uniform bases, the average fraction of lifts lost to the remaining z speeds is ≤2z/n=o((k/n)²). Hence some stationary-safe base gives P_D(x)=1−o(1).

8. The remaining case after extraction has k≥n/(log log n)² and z≥c k²/n for some c>0. By exactly the expansion in [Length §2](length.md), with the third reciprocal power in place of the second,
   ~~~
   ∑_{d≤n} β(d)^(−3) ≪ n.
   ~~~
   The prime coefficient (1−1/p)^(−3)−1 is O(1/p), enough for the same bound. Discard rows with β(d)<(k/n)^(5/6). There are O(n(k/n)^(5/2))=o(z) of them. Now (2) is o_η(1) on all remaining rows. In both cases requiring a row, (4) supplies one of cost ≤1+O(η)+o(1) since there were ≥z+1 before any discards. This includes z=0. On that row (3) leaves a fraction ≥exp(−1−O(η)−o(1)) for every base, and (2) loses o_η(1) on average. Some base works. Let η decrease after n grows. This proves (1).

9. **Inputs and limits.** This proof uses no analytic result from the literature. The formulas in [Packing](packing.md) and [Length](length.md) are the only supporting calculations. No law on a subset of selected components was used. The result controls the maximum fraction in a single orbit. It gives no lower bound for the fraction of good bases when equality is the only clearance. A first ordinary failure is not known to have this near-grid form.
