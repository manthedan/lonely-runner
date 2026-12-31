# The exact sparse orbit problem and its first obstruction

27 December 2026. Chair draft. Fix any D≥1. The following reduction includes both directions on full stationary lists. It applies when k≤c_D n/log log n, where k counts all labels outside D·[1,n]. It gives a finite pattern for each upper example. There is no claimed bound for the size of the patterns needed to determine the optimum for general D.

## A divisibility problem with no runner count

1. Choose a finite nonempty set A of positive integers and fewer than |A| pairs (p,h), where 1<h|D, p≥1 and gcd(p,h)=1. A pair places order h on row d∈A when
   ~~~
   d|p,       1≤p/d<h.
   ~~~
   Let H_d be the distinct orders placed on this row, and put
   ~~~
   R_D(H) = #{0≤u<D : h∤u for every h∈H},
   B_D = min over patterns  max_{d∈A} R_D(H_d).
   ~~~
   Repeated pairs never help. The minimum exists, since its range consists of integers from 1 to D. This is a minimization over finite patterns of **unbounded** size.

2. **Claim.** For some c_D>0 and all sufficiently large n, if V has n−1 distinct positive integer speeds with k≤c_D n/log log n, then at some base x at least B_D of the times (x+j)/D for j modulo D clear all speeds at distance ≥1/n. Moreover the bound is attained for arbitrarily large n with even k bounded in terms of D alone. No assumption on the heights of the exceptions, primitive normalization or smaller cases is needed.

## Proof of the lower bound

3. Use the missing rows A of [Orbits §§3–4](orbits.md), after removing those charged by h=1. Thus |A|≥z+1 where z is the number of exceptional speeds with h>1. Choose 1/2<b<b'<1 with b>D/(D+1) and δ=1/(100(D+1)). Use the same lower window b<Y<b' for g≥δn. For 0<g<δn use
   ~~~
   2Dσ<Y<3Dσ,        n/(8D)<w≤n/(4D).
   ~~~
   Again use Y=0 on d=n. The estimates of [Packing §§5–8](packing.md) give no central h=1 hits and an average fraction O_D(k/(nβ(d))) of lifts with even one noncentral exceptional hit on this row. Since β(d)≫1/log log n, choose c_D small so that this bound is strictly below 1/D on **every** row. Some base on each row therefore has **no** such hit on any of its lifts. Atoms are included here.

4. An h>1 input, written v/D=p/h in lowest terms, can only hit centrally at d if m=p/d is integral and mY<h. In the lower window this forces m<h, since m<h/b<h+1 and m=h is impossible. In the top windows a value m>h requires mg<n, also at g=0, so it can occur on at most one such row. If it occurs then p≥(h+1)(1−δ)n>hn. Hence no other row at all can have m≤h. For that input replace its pair by (d,h) when gcd(d,h)=1. When gcd(d,h)>1 no central hit is possible at d, because it needs h|a+dj with gcd(a,d)=1; then the input has no central hit on any row and its pair is dropped. This places its order on at least the one needed row. For every other input with h>1 keep (p,h). The resulting pattern has at most z pairs.

5. Choose a row with R_D(H_d)≥B_D, and a base from §3. Every central hit requires h|a+dj for an order placed on that row. As all these h are coprime to d, exactly R_D(H_d) translates avoid those divisibilities. This gives the lower bound. No choice of lift was made before fixing the common base.

## Constructing a genuine race from the pattern

6. Take any pattern. Choose arbitrarily large integers L coprime to D, put n=L max A and start with
   ~~~
   D·([1,n] ∖ LA),      plus one speed D L p/h for each distinct pair.
   ~~~
   These are integers, and the added speeds are distinct and outside the grid since their reduced denominators relative to D are h>1. Pad to n−1 with fresh speeds if needed. At most |A|−1 are outside the grid. If any lift clears, the stationary list forces its base to have a representation
   ~~~
   x=(a+Y/n)/(Ld),     |Y|<1,   d∈A,   gcd(a,Ld)=1
   ~~~
   by [Sharp §2](sharp.md), with the n-anchor allowed. A placed pair p=md, m<h, gives
   ~~~
   (D L p/h) (x+j)/D = m(a+Ld j)/h + mY/(hn).
   ~~~
   Whenever h|a+Ld j this is a strict hit. Since gcd(Ld,h)=1 the number avoiding all such classes is exactly R_D(H_d). Thus no base has more than the pattern maximum of good translates. Padding can only remove good times. Taking a minimizing pattern and then n sufficiently large proves attainment in §2. This construction closes the domain issue. It controls **every** base of the genuine race.

## First obstruction to simply adding the costs

7. Each pair can place its order on at most φ(h) rows since m<h is coprime to h. Thus some row has ∑_{h∈H_d}1/φ(h)<1. This gives the simple lower bound
   ~~~
   b_D = min { R_D(H) : H⊆{h>1 : h|D},  ∑_{h∈H} 1/φ(h)<1 }.              (2)
   ~~~
   Also b_D>D/exp(1) by positive association and −log(1−1/h)≤1/φ(h). At D=2 this gives both lifts. At D=p^a or 2p^a with p odd prime, it gives ≥D(1−1/p) since 2 cannot occur on that row. A pattern A={1,2} with pair (2,p) attains it. At D=2^a with a≥2, A={1,3} and (3,4) attain 3D/4, again optimal since 2 cannot occur. The same single-pair construction works when the minimizer in (2) is a single h>2, using A={1,h−1} and (h−1,h).

8. At D divisible by 15 take
   ~~~
   A={1,2,4,8,16,32},        (2,3), (8,3), (32,3), (4,5), (32,5).
   ~~~
   Each row receives 3 and 5, leaving 8D/15 translates. For D=15 the unit classes already give this lower bound. For D=105, (2) alone gives only 48 out of 105 using 3,5,7. But to get **below 56** every row needs all three of those orders. Indeed if a prime order is absent, add the other two to H. All allowed composite orders are then redundant, leaving at least 56. Thus all d would be coprime to 105. For a pair (p,h) with h=3,5,7 on this restricted row family, write p=c·p₀ with c the full 3,5,7-part. Necessarily c|m and m/c is coprime to 105. For h=3 only 1,2 can occur as m/c, for 5 or 7 only 1,2,4. Hence at least (1/2+1/3+1/3)|A| pairs would be needed. This proves B₁₀₅=56.

9. **The first gap is already D=20.** Formula (2) gives 12, from 4 and 5. We get B₂₀=14. To leave fewer than 14 on every row, any row without 2 must have both 4 and 5. Otherwise even adding all available orders leaves at least 14 (orders 4 and 10 together leave 14). The rows with 2 require a separate pair each. All other rows are coprime to 10. On them either of orders 4 and 5 can be placed at most twice per pair, since after division by the full 2,5-part of p the possible m/c are only 1 and 3. Counting pairs gives at least |A|, impossible. Conversely take
   ~~~
   A={1,3,9,27,81,243},      (3,4), (27,4), (243,4), (9,10), (243,10).
   ~~~
   Every row gets both 4 and 10, leaving exactly 14. The exact replay (sprint file not copied here) enumerates (2) through D=20. For D<20 the empty set, a singleton or the pattern for 15 attains it. This corrects the initial impression that the first gap required three odd primes.

10. **At the larger edit scale even D=2 changes.** In Edge §§2–4 (sprint file not copied here), take the full list V=2W∪U∪{3} there with n=B² and B the primorial through y. Then k=O(n/log log n) outside the grid 2·[1,n]. There is a safe lift, but at every stationary base a widened odd test from U hits strictly. Thus no base admits both lifts. For D=2 the sparse range in §2 is sharp in order of magnitude along a sequence. In this example some bases have one lift only. The conclusion concerns the simultaneous fraction, not ordinary failure.

11. **Remaining problem.** The initial question was whether B_D/D can fall below 1/2. [The four-prime construction](below.md) answers yes at D=12765. The smallest such D is unknown here. The question is now purely about overlapping divisor sets. More broadly, the projection onto one common integer in (3) of Orbits would be useful outside a near grid, but then one needs a family of rows on which all noncentral hits are controlled together. The sparse theorem cannot be applied to an arbitrary first failure.
