# Removing the odd pair hypothesis

Supplement to sprint5_reflection, written against commit fd415a45. Depends on the proof of THM_SPRINT5_UPPER_ODD_DOUBLES there, called Reflection below.

**Step 1 [statement].** Let n→∞, H=⌊9n/4⌋ and V⊆[1,H] integral with |V|≤n+o(n). Use reduced 0≤b<q. Suppose that one of the following holds.

- Ordinary. Miss o(n²) times b/q with n<q<3n, q≠2n, with hit ‖vt‖≤1/n.
- Indexed. Miss o(n²) indices at b/q with n<q<2n and (b+1/(jn))/q with q≤n, j=1,3, with hit ‖vt‖<1/n.
- The measure of times with all distances >1/n is o(1).

Suppose that o(n) even x≤n lack both x and 2x, and o(n) odd x in (n/2,n] lack 2x. Then |V Δ 2[1,n]|=o(n). No doubling condition on the low odd labels is needed. The branch with many even failures remains. All counts below are divided by n and we take subsequential limits.

**Step 2 [forces above 2n].** Reflection Steps 2–3 give the ordinary implication from measure and exclude failures of doubling below 3n/8 apart from o(n) exceptions. The latter argument only uses orders above 2n or third shifts. Let D be the odd x≤n/2 with x,2x absent and let d be its limiting count. For 3n/8<x<n/2 in D and 2n<h<3n−2x coprime to x, all but o(n²) such pairs require h selected. In fact at order q=h+2x invert x. The only possible labels are x,2x,h since q−x>H. In the indexed version use S₃ at x with bh≡−1 mod x. In the class of h the previous term h−x is below 3n−3x and h+x>H, so again only x,2x,h fit. Each test recovers the pair, since in the third shift the interval for h has length less than x.

**Step 3 [counts in every residue].** Each class modulo 8 in (2n,H] contains at least d/2 selected labels in the limit. To prove this, split (3/8,1/2) into m equal open intervals I numbered in increasing order. For each but the last use J=3−2I' for the next interval I'. Then every x∈nI and h∈nJ have h<3n−2x. The fraction of D among odd x in nI is at most the selected fraction of h in nJ in any prescribed class modulo 8, up to o(1).

Indeed start from independent uniform labels in those two progressions. At each odd prime p≤P change the probabilities of their two divisibility bits in order 00,01,10,11 to (1−2/p,1/p,1/p,0). Multiply the ratios to the independent probabilities to form a weight. By CRT the weight has limiting mean one, with each marginal mean 1+o(1) uniformly even on individual labels, for fixed P. Its second moment tends to ∏(1+1/(p−1)²), bounded independently of P. The weighted probability of x∈D and h absent is O(P^(−1/2))+o(1). Indeed pairs coprime cost o(1) by Step 2, and the independent probability of a common prime above P is O_m(1/P) by summing multiples, so apply Cauchy–Schwarz. Send P→∞ for each fixed m. Comparing marginals gives the stated fractions. Now |J|=2|I|, hence |J|/8=|I|/4, half the density of odd labels on I. Sum and let m→∞.

**Step 4 [budgets].** Write W for all selected odds plus the even tail above 2n, s for this tail's multiples of four, and Z for selected odds above n/2 plus the tail class ≡2 mod 4. Let r count absent h≡0 mod 4 in (n,2n] with 2h selected. Reflection's free holes omit precisely these h from the multiples of four. By Step 3

    d≤s≤1/16,      d/2≤s−r,      3d≤Z.

Indeed r uses multiples of eight, leaving the other class ≡4 mod 8. The other six classes count in Z. Let M count all even holes through 2n and M₀ those divisible by four, both including nonfree ones. As in Reflection Step 7, W≤M. Every class 2 hole through n requires a distinct selected low odd except for D. The high class 2 holes are negligible. Consequently

    Z ≤ M₀+d−s ≤ M₀,       Z ≤ (M₀−r)+d/2 ≤ (M₀−r)+s/2.

**Step 5 [chain bounds].** In Reflection Step 8 take v=(W−s)X for both budgets. This is allowed because the high price (2) is paid only in selected odds and the tail class 2. For the bounds on M,M−r use u=(Z+s)X, since the predecessor price (1) uses odds above n/2 and possibly any even tail. For M₀,M₀−r use u=ZX because a predecessor divisible by four can only use tail class 2. The hypothesis on even pairs excludes all adjacencies used in the chain calculation. Thus with Fᵢ evaluated using the first u and Gᵢ using the second,

    W ≤ min(F₀+s,F₁),       Z ≤ min(G₀+s/2,G₁).

Here the first inequality uses W≤M=(M−r)+r and r≤s. In particular W≤5/12 and Z≤1/3.

**Step 6 [finite contraction].** For each j=0,…,63 suppose j/1024≤s≤(j+1)/1024. Keep this interval fixed throughout the iteration. Given bounds W≤a, Z≤b, replace W−s by max(0,a−j/1024), use b+(j+1)/1024 in u for Fᵢ, and b in u for Gᵢ. Use the upper endpoint for s in the additive terms. Apply Reflection Step 9 verbatim for the 128 conditional mark bounds and the upwards rounding. Starting strictly above (5/12,1/3) by at most 1/10240000, all 64 cases give W−s≤9/100 and Z≤1/16 within 23 rounds, with 902 rounds in total. See verify.py and results.txt.

**Step 7 [conclusion].** Put w=W−s. The net hole counts in Reflection Step 10 give

    w ≤ M−r ≤ (405/5329)w + (16/15)Z,
    Z ≤ M₀−r+d/2 ≤ (405/5329)w + (43/90)Z + Z/6.

Indeed the odd-only price for class 2 below n and the full price for multiples of four below n both fit Z. The last term uses 3d≤Z. Thus Z≤w/4, forcing w=0. Now d=0 as well, so Reflection (B) applies. This completes the proof. The exact replay also tests every forced pair in Step 2 through n=124. No numerical check certifies the limiting passages.
