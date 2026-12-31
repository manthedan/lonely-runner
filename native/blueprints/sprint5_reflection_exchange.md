# Trading failures on one doubling chain against a selected triple on another

Sprint 5, written against commit fd415a45. Depends on Reflection (sprint5_reflection) Steps 1–10 and Odd (sprint5_reflection_odd) Steps 1–7. We borrow their elementary tests and counting arguments and give the changes below.

**Step 1 [claim].** Use Reflection Step 1, height ⌊9n/4⌋, |V|≤n+o(n) and o(n²) misses of either full family or o(1) strict clearance measure. Suppose o(n) upper odd x in (n/2,n] lack 2x. Allow an arbitrary number of even y≤n missing together with 2y provided, apart from o(n) exceptions,

    n/2<y<2n/3,     4|y,     4y absent.

Then |V Δ 2[1,n]|=o(n). In particular 4y is automatically absent throughout (9n/16,2n/3). There is no additional assumption on odd pairs. This leaves, among others, possible linear populations of failures with y≡2 mod 4.

**Step 2 [distinct chains].** Keep the notation W,s,Z,r,d,M,M₀ of Odd Steps 2–5. Write w=W−s. All those definitions and the budget inequalities through Odd Step 4 hold unchanged because they require no exclusion of even pairs. Except for o(n) exceptions, each indicated y forces 3y selected. Indeed order y through n requires a multiple, since otherwise all φ(y) fractions miss, and 5y exceeds the height. Use Reflection Step 2 for the exceptional count.

In the even grid, y and 2y are consecutive holes at the top of the chain ending at h=2y, a free hole divisible by eight. The selected 3y is the top of a different chain, of valuation one less, in (3n/2,2n). For different y neither source chains nor destination chains repeat, and the two families are disjoint by position. No other consecutive omissions need be retained. Discard o(n) holes to remove exceptional pairs or failed prices and ignore o(n) pairs with missing required triple. We may truncate valuations as in Reflection Step 6, with loss tending to zero.

**Step 3 [complementary charges].** Revisit the four counts M,M−r,M₀,M₀−r in Reflection Step 8 and Odd Step 5. For M and M−r count all positions down to valuation 1. For M₀ and M₀−r stop at valuation 2. If this gives length l on a source chain it gives length l−1 on its destination. At either budget the source top is eligible and the predecessor is also eligible. In particular the full lower maximum is used since u≥1/4, with u as in Odd Step 5. The allowance including the top is 1+⌊(l−1)/2⌋. Adjacent holes in the top two positions, with no other adjacent holes, give at most 1+⌈(l−1)/2⌉, an excess only when l is even.

If l is even and the destination top passes the free price threshold, its chain saves one in the same count. Indeed its length l−1 is odd and the top is selected. When the predecessor is eligible, the other positions can contain at most (l−2)/2 holes against allowance 1+(l−2)/2. When the predecessor is ineligible the lower positions retain their usual bound and the entire one-unit top allowance is unused. In this latter case, for u<1/4 the position-dependent lower bound is obtained by first counting on the chain restricted to the prefix ≤2u, then integrating to obtain Reflection's L-term. Thus the saving does not depend on discarding unused lower slots. Count the source and destination separately within each budget, without adding the four excesses. These comparisons are finite before passage to the limit. As in Reflection Step 6 the threshold inequalities may first be relaxed, then the error sent to zero since nonconstant slopes give null boundary sets.

**Step 4 [price of the destination].** Write t=y/n. Its top price is λ(3y)R(3t)=λ(3y)3t/4. If 3∤y this is λ(y)t/2≤λ(y)(1−t), the free price of 2y already bounded by w+o(1). If 3|y it is at most 1/3. Thus for w≥1/3 every excess cancels, and Odd Steps 5–6 force w≤9/100, impossible. In particular the initial bounds used there hold in this case by Step 3.

For w<1/3 charge all excesses with 3|y. In M and M−r these have ν₂(y) odd and ≥3, of absolute density 1/12 before restricting divisibility by three and position. For M₀ and M₀−r the valuation is even and ≥2, of density 1/6. By CRT the interval length 1/6 and divisibility by three bound the two losses by 1/216 and 1/108 respectively.

**Step 5 [iteration].** Thus the bounds of Odd Step 5 become

    W ≤ min(F₀+s,F₁)+1/216,      Z ≤ min(G₀+s/2,G₁)+1/108.

For j/1024≤s≤(j+1)/1024 begin with W≤1/3+(j+1)/1024 and Z≤1/3+1/108. Use Odd Step 6 in each of the 64 separate cases, rounding each new additive constant and the previous bounds upwards separately to multiples of 1/10240000. The exact verifier gives w≤11/100, Z≤2/25 within 26 iterations, with 980 iterations overall.

**Step 6 [conclusion].** The net count at Reflection Step 10 uses no pairing above 1/2. Its low estimate through 1/2 only excludes pairs with smaller element through 1/4, available by hypothesis. Applying it at the new bounds and allowing d/2≤Z/6 as in Odd Step 7 gives

    w ≤ (495/4489)w + (33637/27735)Z < (1/8)w + (5/4)Z,
    Z ≤ (495/4489)w + (967/1445)Z < (1/8)w + (3/4)Z,

where the strict comparisons apply if w+Z>0. This would give Z<w/2 and w<(3/4)w, impossible. Thus w=0. Then d=0 and the low class 2 holes are negligible by the odd predecessor count. Together with the upper class 2 hypothesis this gives Reflection (A)'s doubled grid conclusion. The exact checks cover finite arithmetic, not the limiting proof. No unrestricted collapse is asserted.
