# A linear comparison and exact sparse families

1. **Statement [THM_S8_FAREY_LINEAR].** Let H≥n≥2 be integers, ∅≠V⊂[1,H] integral. A time is clear if ‖vt‖>1/n for every v∈V. Let p be its Lebesgue probability, K the number of reduced clear fractions in [0,1) of order at most 2H, s=K/H². Then

       s²/24 ≤ p ≤ 12 K/(nH).

   The lower bound is THM_WITNESS_DENSITY_EQ. We prove the upper bound, including when H/n is unbounded. In particular at fixed height ratio the upper modulus is linear, even for the smallest positive counts. Steps 6–10 give sharp powers, without claiming optimal constants.

2. **Farey gaps.** Consecutive reduced a/u<b/v of order 2H have bu−av=1 and u+v>2H. For completeness start at 0/1,1/1. When the determinant is one, an interior numerator-denominator vector is a positive integral combination of the endpoint vectors. Thus increasing the order inserts the mediant exactly at the sum, retaining determinant one. In an open gap the distance function min over w∈V of ‖wt‖ is affine. Its constituent slopes ±w switch only at denominators ≤2H. Intersections of distinct affine pieces occur only at denominators ≤2H too. Thus positive clear length requires a clear endpoint, even when one endpoint attains equality.

3. **Ordinary gaps.** If both denominators are ≥n/4, their product is ≥nH/4. Charge the gap length to a clear endpoint when there is clear length. Each endpoint is used at most twice, giving total ≤8K/(nH).

4. **Small denominators.** Otherwise orient by reflection so that a/u is the small endpoint, u<n/4. Necessarily n>4 and v>2H−u. If the gap contributes, b/v is clear. Indeed if a/u is clear, no member is divisible by u. For any fraction c/q on this side with cu−aq=1, 3H/2<q≤2H, every w not divisible by u satisfies

       ‖wc/q‖ ≥ 1/u − H/(uq) > 1/(3u) > 1/n.

   This includes b/v. For all such q one has q≤v, since admissible denominators form one residue class mod u and v+u>2H. For every selected w=ku, clarity at b/v implies k/v>1/n. Hence k/q>1/n and 1−k/q≥1−H/q>1/n. Every such c/q is clear and reduced.

5. **Charging.** There are at least ⌊H/(2u)⌋≥H/(4u) such q. The fractions lie in [0,1] since 0≤a<u and q>1, with reflection undone when necessary. These lists are disjoint for distinct small-endpoint gaps. Opposite sides of a common endpoint are disjoint. For two distinct centers a/u,a′/u′ a shared point would imply 1≤2(u+u′)/(3H), impossible. The entire gap has length ≤1/(uH), hence ≤4/H² times its list size. Summing gives Step 1.

6. **Exact family [THM_S8_FAREY_HOLES].** Let n≥4 and E⊂[2,n−1] be nonempty integers with a common prime divisor. Require for each q∈E

       2H(n−q)<n(H−q).                                      (A)

   In particular q>n/2 and H>n. Delete every multiple of every member of E from [1,H] to form V. Set L_q(h)=h+q⌊(H−h)/q⌋ for 1≤h<q. Then

       K = ∑_{q∈E} φ(q),
       p = 2 ∑_{q∈E} (n−q)/(nq) ∑_{1≤h<q, (h,q)=1} 1/L_q(h).

7. **Root of a clear time.** By ordering 0,t,…,(n−1)t on the circle, every t has some q≤n−1 with ‖qt‖≤1/n. Take the least positive such q. Its associated nearest numerator is coprime to q by minimality. If t is clear, q∈E since no proper multiple of a member lies below n. Thus t=a/q+δ modulo one with |δ|≤1/(nq). At a/q all selected labels have nonzero residue, and all lifts of either unit residue ±1 are selected by the common prime.

8. **Ends of the interval.** Take δ>0 and h with ah≡−1 mod q. Once δ≥(n−q)/(nqL_q(h)), the first lift w=h+jq in [1,H] with wδ≥1/q−1/n exists. If w=h then wδ≤1/n. Otherwise the preceding lift gives wδ≤1/q since qδ≤1/n. Hence w hits. Conversely below that threshold, (A) gives δ<1/(2Hq), so every residue except −1 remains at distance >1/n by inspection of the nearest integer on the right. The −1 lifts remain clear by definition. The negative side uses the opposite residue. Different intervals are disjoint by reduced spacing (their radii sum to less than 1/(qq′)), and the only fraction of order ≤2H in each is its center. Summing over a permutes the inverse residues, giving Step 6.

9. **Upper scale.** Take n divisible by four, H≥2n and E={3n/4}. Condition (A) holds and p≥2K/(3nH) by L_q(h)≤H. Thus the factor H/n in the linear upper bound in terms of s is necessary. Even under |V|≤n and H=n the linear power is sharp. For n≥6 take V={2,…,n}. The interval (1/(2n),(1−1/n)/n) is clear. Any reduced clear fraction has q>n since every smaller denominator has a selected multiple, and its smaller positive inverse mod q is at most n and must equal one. Hence K≤2n. This gives s→0 with p≫s.

10. **Lower scale.** For any fixed ε>0 take H=n+⌊εn⌋, D=⌊√n⌋, and E all even q in [n−D,n). For large n, (A) holds, L_q(h)≥H−q≫_ε n and p≪_ε D²/n². Also K≫Dn. Indeed write q=2r and use φ(q)≥φ(r). On an interval of ≍D consecutive r near n/2, the mean of 1−φ(r)/r is at most ∑_{k≥2}1/k²+O(log n/D) by the union bound over prime divisors. The sum is strictly below one. Thus s→0, p≍_ε s², and |V|≤(1+ε)n. Here and below asymptotics use integer n→∞.

11. **Size one.** With H=n and V=[1,n−2] the same lower power is optimal up to subpower factors. Every reduced fraction at q=n−1 is clear, so s≥φ(n−1)/n². Along n−1 prime this is ≫1/n. In the Farey sequence of order n−2, a clear time in a gap with denominators u,v must leave endpoint distances >1/(nu),1/(nv). Therefore u+v=n−1, and its maximum possible clear length is 1/(nuv). Each ordered pair u,v occurs at most once by determinant one. Summing gives p=O(log n/n²), hence s→0 by Step 1. No inequality p≫s^α with 0<α<2 holds uniformly even with |V|≤n. This does not decide the necessity of the logarithm under that cap.
