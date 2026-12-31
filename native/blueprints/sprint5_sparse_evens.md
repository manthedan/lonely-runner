# Sparse upper evens at height 9n/4: ordinary tests suffice, and a coprime midpoint descent

Sprint 5, 26 December 2026. Two results on V⊆[1,H], H=⌊9n/4⌋, n→∞ (n counts the stationary runner). The full proofs are ordinary.md (Steps 1–12) and midpoint.md (Steps 1–7) in this folder, unchanged except for file names. Each step below states the exact claim and where it is proved. An independent review rebuilt both; its additions are in Steps 2, 3 and 9.

**Conventions.** Fractions a/q are reduced with 0≤a<q. λ(v)=∏_{odd p|v}(1−1/p). o(·) is as n→∞. "Ordinary" hits are ‖av/q‖≤1/n, "strict" hits ‖av/q‖<1/n. They agree when n∤q.

## A. Ordinary sparse evens

**Step 1 [THM_S5_ORDINARY_SPARSE_EVENS]:** Let |V|≤n+o(n) and let only o(n) even integers in [1,n] be missing from V. Suppose only o(n²) reduced a/q are missed (all ‖av/q‖>1/n, v∈V) among the orders: q odd with 3n/4<q<n; n<q<2n; 2n<q<3n. Then min_{j=1,2}|V Δ j[1,n]|=o(n). THM_SPRINT2_EVEN_HOLES has the same conclusion from shifted tests; here no shifted test is used.

**Step 2 [ordinary.md Step 2; repaired on import]: counting tools.** (a) If e_n n² trials are missed, all but o(n) pivots have o(n) missed trials; each branch below recovers its pivot pair from (q, inverse) by a linear formula, so a missed fraction costs O(1) trials. (b) In a class modulo 2 or 4 compatible with v=O(n), an interval of length L holds Lλ(v)/d+O(√n) integers coprime to v. (c) On fixed classes and scaled intervals 1/λ has the limit law X=∏_{odd p}(p/(p−1))^{B_p}, B_p independent Bernoulli(1/p), independent of position. (d) **Bounded mean.** ordinary.md quotes E X<13/10 from a script. Proof: 1/λ(v)=Σ_{d|v, d odd squarefree}1/φ(d), so Σ_{v≤M}1/λ(v)≤M∏_{odd p}(1+1/(p(p−1))), and the product is at most its part through 500 times 500/499 ≤1297973/10⁶ (verify.py, exactly), because ∏_{p>500}(1+1/(p(p−1)))≤exp(Σ_{m>500}1/(m(m−1)))=exp(1/500)≤500/499. The limit law X has E X equal to this product, by independence of the B_p, so the tail means used in Steps 5 and 7 are E X divided by the mean of the conditioned part. This also gives the bounded mean used in Part B without weak convergence. (e) For all but o(n) odd x∈(3n/4,n), x or 2x is in V: only multiples hit at order x, 3x>H, and a miss costs φ(x)=xλ(x) fractions.

**Step 3 [ordinary.md Step 3]: the row table.** For n<h<2n, 0<x<n, gcd(x,h)=1 the candidates clipped to [1,H] are: h>n+x, (q,inverse)=(h,x): x,h,h±x,2h,2h±x; h≤n+x and 2h+x<3n, (2h+x,h): x,h,h+x,2h,2h+x,2h+2x; h≤n+x and 2h+x>3n, (h+x,x): x,h,h+x,h+2x. The extra label 2h+2x occurs only for x<n/8. The review's reverse enumeration of every numerator for n=3,…,90 confirms each list.

**Step 4 [2, 3; ordinary.md Step 4]: missing even orders.** Let G be the even h∈(n,2n) with h,2h∉V and g=lim 2|G|/n on a subsequence. All odds and all evens ≡2 mod 4 above 2n together number ≤(g+o(1))n/2. For retained h∈G with y=h/n−1: λ(h)R(y)≤g+o(1), R(y)=1−y for y≤1/4, (1+y)/2 otherwise. The 2h+2x candidates are distinct across x and lie in the paid class.

**Step 5 [4; ordinary.md Step 5]: dichotomy.** With L(u)=min(3/4,(2u−5/4)₊)+min(1/4,(u−3/4)₊): g≤E L(gX), and conditioning on 3,5,7 with tail mean ≤312/301 gives g=0 or g>7/8. The maximum of the piecewise linear gap over the 29 positive test points is −31/12040 (ordinary_rows.py).

**Step 6 [2, 5; ordinary.md Step 6]: g=0 gives 2[1,n].** Only o(n) odd speeds are selected; all but o(n) missing even m∈(n,2n) have 2m∈V and m≤9n/8; inverting m at coprime odd orders in (7n/4,2n) leaves only m, so there are o(n) such m, and the size bound finishes.

**Step 7 [2–5; ordinary.md Steps 7–10]: g>7/8 gives z=0.** Let w=lim #(V∩2ℤ∩(n,2n])/n≤1/16, A the missing odd x≤n/2, U the missing odd x∈(n/2,n] with 2x∉V, z=lim(|A|+|U|)/n≤3/8. Prices: for x∈A, λ(x)≤min(4z,16(z+1/8)/7)+o(1); for x∈U with n/2<x≤3n/4, λ(x)≤min(4z,2(z+1/16))+o(1). With D(c)≥Pr(1/X≤c) from conditioning on primes 3,…,19 and Markov: z≤D(min(4z,16(z+1/8)/7))/4+D(min(4z,2(z+1/16)))/8, and the right side minus z is <−3/1000 at all 381 positive endpoints of its convex pieces, 0 at 0. So z=0.

**Step 8 [7; ordinary.md Step 11]: end.** With o(n) selected speeds above n outside class 2 mod 4 in (n,2n], every missing odd x∈(n/2,n] tested at coprime h≡x mod 4 in (n+x,2n) gives Ω(n²) misses unless such x number o(n). So V misses o(n) of [1,n], and size gives [1,n].

## B. Coprime midpoint descent

**Step 9 [THM_S5_COPRIME_MIDPOINT_DESCENT]:** No size bound. Let K be the number of reduced b/q, n<q<2n, with no v∈V at ‖bv/q‖<1/n. Let D={odd y∈(3n/4,n], y∉V}, R={even v∈V∩(3n/2,2n], v∉2D}. If K=o(n²) and |R|=o(n), then D×D has o(n²) ordered coprime pairs, and with a=24|D∩3ℤ|/n, b=12|D∖3ℤ|/n:

    b≤1/5+o(1),    a+√b≤1+o(1),    |D|≤n/24+o(n).

If |D|=n/24+o(n), then D differs in o(n) places from the odd multiples of 3 in (3n/4,n], and all but o(n) odd s∈(5n/8,5n/4) with 3∤s lie in V. Sharpness (review Step 12): W=all odd speeds below 2n except D, D the odd multiples of 3 in (3n/4,n], has K=0, R=∅, |D|=n/24+O(1).

**Step 10 [midpoint.md Step 2]: charge.** For y∈D and odd s∉V with (H−y)/2<s<2n−y, gcd(y,s)=1, q=y+s: 3n/2<q<2n and the only candidates at the inverse of y are y,s,q. So either the fraction is missed, or q∈V. If (y+s)/2∉D then q∈R or a miss. At most B=K+|D||R| such pairs have midpoint outside D.

**Step 11 [10; midpoint.md Step 3]: descent.** Let T_k be the ordered coprime pairs of D² with ν₂(y−s)=k≥1 and B_k those with midpoint outside D. (y,s)↦(y,(y+s)/2) injects the rest into level k−1 and level 0 is empty, so for every integer L≥1, T≤LB+|D|⌊n/2^{L+3}⌋. Fix L, let n→∞, then L→∞: T=o(n²).

**Step 12 [2, 11; midpoint.md Steps 4–5]: densities.** For fixed P≥5 and disjoint divisibility patterns A,B on primes 5..P, the limiting conditional proportions f (labels divisible by 3), g (not divisible) of D satisfy f(A)g(B)≤1/P, g(A)g(B)≤1/P. The heavy families are cross-intersecting and G is intersecting, which gives μ(G)≤1/5 (five disjoint boxes) and μ(G)≤(1−μ(F))² (two independent complements). P→∞ gives the three inequalities; equality forces b=0, a=1.

**Step 13 [2, 10–12; midpoint.md Step 6]: propagation.** The tested pairs of Step 10 number ≤B+T=o(n²). At equality, an absent odd s with 3∤s, 5/8+δ<s/n<5/4−δ meets λ(s)/6 of an interval of length ≥c(δ)n of odd multiples of 3, all but o(n) in D. A linear set of such s gives Ω(n²) pairs by Step 2(d).

**Scope.** For the two grids R is empty at [1,n] and linear at 2[1,n]. Neither result settles the unrestricted case of sparse upper even omissions or two-grid stability. The first-grid replacement examples in midpoint.md Step 7 are not evidence of sharpness among full covers.

**Checks.** verify.py: the moment bound; G, A, U packings for n=3..90; both scalar inequalities; the midpoint encoding on 49,648 sets and all assignments at n=17,22,25,32. The correct coverage sentence for ordinary.md Step 12 is "the verifier tests all G, A and U packings for n=3,…,90 and evaluates both scalar bounds exactly" (review). Small odd orders, the g=0 orders and the final upper odd rows are not enumerated here.
