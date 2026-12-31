# Sparse even omissions with ordinary rational tests alone

Sprint 5 proof, 26 December 2026. This argument adapts the proof of native THM_SPRINT2_EVEN_HOLES (sprint2_even Steps 2–10 and sprint2_four Steps 2–3). The native statement assumes indexed shifts. The new point here is preserving the two different disjoint counts with the extra ordinary blocker 2h+2x. Compare Sprint 3 centers Steps 5–6 and Sprint 4 profile Step 3 for the ordinary row itself. The calculation below gives all the needed arguments.

**1. Claim.** As n tends to infinity put H=⌊9n/4⌋, V⊆[1,H] a set of positive integers, |V|≤n+o(n). Suppose only o(n) even integers through n are missing. At reduced 0≤a<q, count a miss if every v∈V has ‖av/q‖>1/n. Assume o(n²) misses in total for the orders

    3n/4<q<n with q odd,     n<q<2n,     2n<q<3n.

Then min_{j=1,2}|V Δ j[1,n]|=o(n). Thus for a sequence satisfying the Sprint 5 Ordinary hypothesis at fixed positive fractional distance from both grids, Ω(n) even labels through n must be absent. If |B_e|=o(n) these are necessarily lower even omissions. No complete doubling or restriction on odd high speeds is used.

**2. Trial conventions.** An inverse r at order q means the numerator a with ar≡1 mod q. For n<q<2n the blockers have residues 0,±r and for 2n<q<3n add ±2r. Clip all lists to [1,H]. Every branch below recovers (x,h) from (q,r) by its indicated linear formulas. The only multiplicities are the bounded number of branches. Endpoints discarded in one summation cost O(1) per fixed pivot. If the total missed trials is eₙn², eₙ→0, remove pivots with more than n√eₙ missed trials. Then all but o(n) pivots have o(n) misses uniformly, including when eₙ=0.

Put λ(v)=∏_{odd primes p|v}(1−1/p). Counts of coprime integers in a compatible class mod d=2,4 over length L are Lλ(v)/d+O(√n) for v=O(n), by inclusion-exclusion over the odd primes of v and the divisor pairing bound. For even v the compatible class is odd. On each such fixed class in fixed scaled intervals, 1/λ has limiting law X=∏_{odd primes p}(p/(p−1))^{B_p}, the B_p independent Bernoulli(1/p). The limit is independent of position. Indeed use CRT up to P and then the tail sum ∑_{p>P,p|v}1/p, whose mean is O(1/P) by counting multiples among all v≤3n. The mean of X is ∏(1+1/(p(p−1)))<13/10, by multiplication through 500 and tail factor ≤500/499 (verify.py, first line of output). Thus a linear set of pivots includes a linear subset with λ bounded below. In particular for all but o(n) odd x in (3n/4,n) at least one of x,2x belongs to V, since otherwise all φ(x)=xλ(x) indices miss.

**3. Ordinary table.** For n<h<2n, 0<x<n, gcd(x,h)=1 use these rows. In the lower two lines require h+x<2n. Omit the separating equality 2h+x=3n.

    condition                      (q,r)        candidates including x
    h>n+x                          (h,x)        x,h,h±x,2h,2h±x
    h≤n+x, 2h+x<3n                (2h+x,h)     x,h,h+x,2h,2h+x,2h+2x
    h≤n+x, 2h+x>3n                (h+x,x)      x,h,h+x,h+2x

The first row also applies at h=n+x with its h−x=n candidate when invoked in Step 4. Its next lift 3h−x exceeds H. In the middle row q−2h=x, q−h=h+x, 2q−2h=2h+2x and q+h,2q−h exceed 3n. The last row has 2q−x>3n. The extra 2h+2x in the middle row can occur only at x<n/8.

**4. Missing even orders.** Let G be the even h in (n,2n) with h and 2h both absent. Pass to limits along subsequences, g=lim 2|G|/n. For every other such h one distinct even speed above n is required, since {h,2h} are disjoint. Together with the selected evens through n, this leaves at most (g+o(1))n/2 speeds in the combined set of all odds and evens ≡2 mod 4 above 2n. Indeed the reserved evens above 2n are divisible by four.

Fix h∈G, y=h/n−1. For y>1/4, invert each coprime x∈(0,h/2) at h. After h,2h only odds remain, disjoint across x by residue pairs. For y≤1/4 take all coprime 0<x<2n−h, necessarily odd, using Step 3 with the first row at x≤h−n. After h,2h the odd candidates are disjoint across x. The x themselves lie below n, h−x occurs in [n,h), h+x in (h,2n), 2h−x in [h+n,2h) and 2h+x above 2h. The last row has h+2x>6n−3h≥H. The only further candidates are **2h+2x** in the middle row. They are distinct across x and lie in the paid class 2 mod 4 above 2n. Thus for all retained h∈G,

    λ(h)R(y)≤g+o(1),     R(y)=1−y for y≤1/4 and (1+y)/2 otherwise.

**5. Dichotomy.** Write L(u)=min(3/4,(2u−5/4)₊)+min(1/4,(u−3/4)₊). This is the length where R≤u. By Step 2 the equality boundary R(y)=gX has measure zero, so g≤E L(gX). Condition on 3,5,7 and let r,w be the possible partial products and probabilities. The remaining product is ≥1 with mean ≤k=312/301. The slopes of L are bounded by 3, hence

    g≤Σ w min(1,L(gr)+3gr(k−1)).

Through g=7/8 the right side minus g is piecewise linear, zero at zero and negative at all positive breakpoints and the right endpoint. The only cuts needed are gr=5/8,3/4,1/k,1, since the cap first binds at 1/k. The exact maximum over the 29 positive test points is −31/12040 (ordinary_rows.py). Thus g=0 or g>7/8.

**6. If g=0**, there are only o(n) odd speeds. Almost every missing even m∈(n,2n) has 2m selected and m≤9n/8. For each such m invert it at all coprime odd orders in (7n/4,2n). The only even candidate is m since 2q−m>H. Each selected odd v serves O(1) orders for a fixed m, by v=q,q±m after clipping. Hence there can be only o(n) such m by Step 2. This gives the doubled grid by size.

**7. If g>7/8**, let w be the limiting number of selected evens in (n,2n] divided by n, so w≤(1−g)/2≤1/16. Let A consist of missing odd x≤n/2, U of missing odd x in (n/2,n] with 2x absent, and z=lim (|A|+|U|)/n≤3/8 by Step 2. Let T be all selected speeds above n, Z the result of removing from T speeds ≡2 mod 4 through 2n. Each upper odd hole outside U requires a distinct removed double. Thus |Z|/n≤z+o(1), |T|/n≤z+w+o(1).

**8. Prices for A.** For each x∈A use all coprime h≡0 mod 4 in (n,2n) in Step 3. All alternatives are above n and cost Z. Indeed h+2x in the last line exceeds 2n since x>n/3 and h>(3n−x)/2 there. They are disjoint across h. The odd h±x have distinct signs mod 4 and are ≤2n+x. The 2h±x likewise separate and are >2n+x since the minus sign requires h>n+x. The even h are ≤2n, the 2h are divisible by four above 2n, and the two remaining forms h+2x,2h+2x are 2 mod 4 above 2n. Those two cannot both occur for fixed x because the former needs x>n/3 and the latter x<n/8. This gives λ(x)≤4z+o(1).

Next take all odd coprime h in (9n/8,2n) in the same table. The extra 2h+2x and 2h are clipped. Odd h cannot collide with the odd 2h±x or h+2x above 2n. The signs in 2h±x are distinct mod 4 and these labels exceed 2n+x, so are clipped whenever the last line can arise. Even h±x can repeat at most twice and only through 2n. Thus (7/16)λ(x)≤z+2w+o(1), giving

    λ(x)≤min(4z,16(z+1/8)/7)+o(1).

**9. Prices for U.** Take n/2<x≤3n/4 in U. Use odd h coprime to x in (max(n,3n−3x),3n−x) with (3n−2x,n+x] removed when nonempty. Discard h=3n−2x. The length before rounding is 2min(x,2n−2x)≥n. Invert x as follows, deleting x,2x.

    condition                               q             alternatives
    h≤5n/2−2x                              h+x           h,h+x,h+2x
    h>5n/2−2x, h<3n−2x                    h+2x          h,h+x
    h>5n/2−2x, h>3n−2x                    h+x           h,h−x

In the first line n<q<2n and 2q−x>H. In the others H<q<3n and q−x,q−2x remain. The deletion ensures h−x>n in the last line. All h+2x in the first line exceed 3n−x, so odd images are distinct. An even image repeats only if two h differ by 2x, impossible since the full open h interval has length ≤2x. Thus λ(x)/2≤z+w+o(1). In each branch further restrict h to the single odd class mod 4 making the indicated h±x divisible by four. This costs only Z, so

    λ(x)≤min(4z,2(z+1/16))+o(1).

**10. Last scalar bound.** Condition X on primes 3 through 19, writing r,w′ for products and weights and k=(13/10)/E r. For c≥0 set

    D(c)=Σ w′ min(1,(k−1)cr/(1−cr)),

where a summand factor is one whenever kcr≥1. Markov on the remaining product minus one gives Pr(1/X≤c)≤D(c). This continuous bound handles vanishing price errors by first increasing c by a fixed positive amount, then sending the increase to zero. Steps 8–9 give

    z≤D(min(4z,16(z+1/8)/7))/4 + D(min(4z,2(z+1/16)))/8.

The right side minus z is convex on each interval cut by 0,1/6,1/16,3/8 and s/4,7s/16−1/8,s/2−1/16 for s=1/(kr) in range. It vanishes at zero. At all 381 positive endpoints it is below −3/1000 by ordinary_rows.py. Thus z=0.

**11. End.** Now |Z|=o(n). For every missing odd x in (n/2,n] take coprime h∈(n+x,2n) with h≡x mod 4. Every candidate besides x in the first row of Step 3 costs Z since 4 divides h−x and h+x>2n. Each selected label serves O(1) such trials per x. A positive proportion of missing x would give Ω(n²) trials after trimming a short strip near n and invoking Step 2, impossible. Thus only o(n) labels through n are absent. Size gives the first grid. The dichotomy holds on every subsequence after further extraction, proving Step 1.

**12. Limits.** This supplies the Ordinary analogue of the sparse-even implication. Exact covers at size below n need separate endpoint arguments. Both [1,n−1] and 2[1,n−1] hit every Ordinary test. No claim about arbitrary upper-even sparsity or a native open bridge follows. The alternatives and disjointness above are checked for all n=3,…,90 in ordinary_rows.py, including the extra-label cases, and the two scalar computations use integers and fractions.
