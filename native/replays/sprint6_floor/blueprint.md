# Finite tests imply the unit-class lower bound

External Sprint 6 draft. The quantitative estimate and its proof are due to the native THM_UNIT_MEAN Steps 1–8 (U), extended in Wave 80E Step 4. Here we verify their inputs without any hypothesis about clear-time measure or continuum frames. The new starting point is [the single-order criterion](../../blueprints/sprint6_missing.md) Steps 1–11. Use THM_UNIT_PRESSURE (P) for its left-hand counts, and only the integer-forms part of THM_ALL_RAYS (A), Steps 1–7. The proof below specifies the interfaces.

## 1. Statement

Fix 2<C<3, a=(3−C)/3 and H=⌊Cn⌋. Let V⊆[1,H] be an integer set of size ≤n+o(n), at distance bounded below by εn from **both** [1,n] and 2[1,n] for some ε>0. Require o(n²) missed reduced indices in either family below.

* Unshifted a'/q on 1≤q<n, n<q<2n and H<q<3n. Use a hit ‖a'v/q‖≤1/n.
* Unshifted a'/q on 1≤q<n and n<q<2n, and (a'+1/(3n))/q at q<an. Use a hit ‖tv‖<1/n.

On a subsequential limit f of the measures placing weight 1/n at (v/n,v) against length and profinite Haar probability, put B=ℤ₂×ℤ₃, G=∏_{p≥5}ℤ_p, F(y,r)=∫_G f(y,r,u)du, extending by zero outside the height. For almost every y∈(2−a,2) and r∈B a unit at 2 and 3, F(y,r)≥b(C)>0 with b(C) independent of ε. One may take **5/12 whenever C≤23/8**. In particular this gives the same bound for every subinterval and every fixed unit class mod 2^j 3^k for j,k≥1.

## 2. A starting strip

In both families all but o(n) integers h with 0<h<an have h or 2h selected. For the first invert h at orders H+2h<q<3n. Only h,2h can hit. The primitivity count is (3n−H−2h)φ(h)/h+O(√n), and indices recover h. For the shift of order h, a nonzero integer e=a'v−ℓh cannot satisfy |e+v/(3n)|<h/n since v/(3n)≤C/3=1−a. The strict e=0 hits are just h,2h. At unshifted Cn/3<x<n only x,2x fit as multiples as well. Discarding small h and small values of φ(h)/h costs arbitrarily small densities by the bounded second inverse moment in missing §2.

Use missing §2 with 0<b<(3−max(C,5/2))/100. Its proof requires unshifted orders only just below n and 2n plus the small pure pairs just proved (or its original tests near 3n or third shifts through 8bn). These bands are present since 3−b>C and 8b<a. Hence there exist λ,η>0 with 2λ<a/2 such that all but o(n) odd q with
```
0 < 2−q/n < 2λ,   φ(q)/q>1−η
```
belong to V. Otherwise choose shrinking tolerances and windows, each with a positive upper density of exceptions, then extract one omitted q per n on a subsequence with o(n) misses there by averaging. This contradicts the single-order criterion.

## 3. Propagating the strip

At odd omitted q with 0<D=2n−q<an, put z(h)=# {v∈±V : v≡h mod q}, and P_h=(z(h)−1)_+. Sum over 0<h<q/2 coprime to q. Denote the number with z=0 by J. The exact total of P_h is
```
#{v∈V : (v,q)=1} − φ(q)/2 + J.
```
All integer inequalities of P Steps 2–4 hold with aggregate o(n²) failures over q,h. Indeed the signed inverse trials at q have the stated lists for h,2h and, for odd h, (q−h)/2. At q±h with 0<h<D invert h. These orders are between n and 2n and 2(q±h)−h>H since 4−5a>C. Only h,q,q±h,q±2h can hit. For odd h both (q±h)/2 exceed Cn/3 and are below n. The remaining pure pairs are §2. All these indices have bounded reuse or are single-label exceptions times O(n). In particular J has sum o(n²).

For clarity, write U,V' for membership of h,2h, X,Y for (q−h)/2,(q+h)/2, and A',B',J',K' for q−h,q+h,q−2h,q+2h. Each coprime odd h<D pays at least one excess across h,2h,(q−h)/2. If U=0 then V'=1 and A'+J',B'+K'≥1. Otherwise use X+A',Y+B'≥1. These three slots are disjoint over h by parity and 2D<(1−a)n. Thus, after trimming o(n) pivots with too many errors, the sum on **all other slots** is ≤n(1−φ(q)/q)+o(n), by counting the odd coprime h and using 2^ω(q)≤2√q.

When 2λ≤D/n<a choose 4|h, D−2λn<h<D−λn with q+h,q+2h both coprime to q (equivalently h coprime to q). We can take ≫n such h with q+h in V if φ(q)/q is sufficiently close to one, uniformly in q. Indeed take h divisible by 4 and all primes through a fixed large P. Require φ(q)/q>1−η' with η'<1/P, so q+h avoids these primes. Their larger-prime reciprocal loss on this progression has mean ≤1/P+o(1). Choose P so 1/P<η/4, then η' small enough that h failing coprimality with q take at most a quarter of the progression, by inclusion-exclusion. Outside o(n) exceptions §2 applies to q+h. For these h, if U=1 then P_h≥1. If U=0 then V'=1 and A'+J'≥1, so P_h+P_{2h}≥1. Slots h and 2h are both multiples of four, unused in the odd payments, with multiplicity at most two here. A fixed positive excess results, contradicting the upper bound by further decreasing η'. This proves uniform near-unit fullness up to a. In every fixed unit progression at 2,3 the high-prime marks passing a slightly stronger threshold have a common positive probability. Finite truncation and the mean tail bound therefore give β=ess inf F>0 on the specified domain as in U Step 1.

## 4. Why the high-prime estimate applies to finite trials

We verify both primitive disjunctions of U, the only remaining point where its original input could matter. At a limiting order y and 0<v<y/2 the signed list is y,v,y−v,y+v clipped at C, since 3y/2>C. Its joint absence has o(n²) primitive instances by the upper unshifted tests. Apply A Steps 1–7 to the four complementary membership bits on these primitive, pairwise nonparallel integer forms. This gives exactly the four-row disjunction of U Step 3, including after any nonsingular substitutions used below.

For odd h<D in §3 the six bits consisting of membership of q and
```
U V',     X A',     Y B',     J',     K'
```
cannot all vanish except on o(n²) pairs. For q absent use the same inequalities as in §3 plus the signed hits at (q−h)/2 and 2h. The product bits have weak profiles equal to the sums of the two individual profiles minus one, by pure coverage. With x=(q−h)/2 the six bits are unary on 2x+h,h,x,x+h,2x−h,2x+3h, all primitive and pairwise nonparallel. Thus A applies directly on this open region with h odd, exactly as in U Steps 4–5. The image of normalized Haar on x,h with h odd is normalized Haar on odd q and odd h at 2, and the change is invertible at odd primes. Products here are actual Boolean intersections. There is no independence assumption.

## 5. Closing the estimate

These are precisely the inputs for U Steps 2–8. In particular the pivot price and heavy-gap arguments there use the disjunctions on G, the pure pair h,2h and β>0. Write d=2−y, L=max(d,a−d). For 0<h<L/2 go toward the farther endpoint of (2−a,2). Both displacements h and 2h then stay in that interval. The unused slots of U Step 6 are valid since L≤a<1/3 and the odd payments occupy only odd small arguments, valuation one, or positions above 1−a. The disjointness, additional gain Lβ/180 and losses are as in U Step 8. Consequently if β<5/12,
```
 β/180 ≤ (β/(486/1000))^40 /2 + (2/a) (β/(546/1000))^40.
```
After division by β this forces an explicit positive lower bound depending only on a. For a≥1/24 the right-to-left ratio even at 5/12 is below 876/1000 by the exact replay, a contradiction.

The two grids have no upper unit labels, so separation is essential. The proof makes no claim about unconditional stability. The verifier checks native price and slot controls and direct integer inversions in both families.

**Review clarification (§§3–4).** Fix progressions and subintervals before taking limits. Use P≥3 and tolerance below min(1/P,1/4,λ/(8M)) for modulus M, shrinking again for the excess bound. Average the total error over tested pairs.
