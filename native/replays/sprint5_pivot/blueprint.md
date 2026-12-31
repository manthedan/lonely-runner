# A sharp strict rational alternative near the doubled grid

Sprint 5, written against commit fd415a45. Steps 1–7 give the alternative and finder. Steps 8–9 independently classify single deletions and certify sharpness. All intervals of labels are integral. No priority claim.

**Step 1 [definitions and statement].** Let n≥3 be an integer counting the stationary runner, H=⌊9n/4⌋, V⊆[1,H], G=2[1,n], D={j∈[1,n] : 2j∉V}, m=|D|, R=D∖{n}, r=|R| and W=V∖G. Write ‖x‖ for distance to the nearest integer. Strict clearance means ‖vt‖>1/n for every v∈V. Ordinary tests are reduced 0≤b<q, 1≤q<3n, q∉{n,2n}, with a hit at ‖vb/q‖≤1/n.

Assume |V|≤n−1 and 2²²m≤n. Then exactly one alternative holds.

* V=2[1,n−1]. The maximum over all real t of min_{v∈V} ‖vt‖ equals 1/n. No strict time exists.
* A reduced strict witness b/q exists with **n<q≤2n−2**. The deterministic finder uses O(n) word operations and O(n) words. Any maximizer y of φ(y)/y over R works, with at most 3|W|+1≤3m−2 eligible candidates in the ordering below.

The distance condition 2²²|V Δ G|≤n suffices since |V Δ G|=m+|W|. Size ≤n−2 rules out the exception. Step 9 shows that even allowing every order below 3n cannot lower the universal upper endpoint.

**Step 2 [uses 1, endpoint and row rule].** Since |V|=n−m+|W|, we have m≥1, n≥2²² and |W|≤m−1≤r. When R is empty this forces D={n}, W=∅. Two of the n points 0,2t,…,2(n−1)t have circular distance ≤1/n by consecutive gaps (including coincidences). Their index difference supplies a hit. At t=1/(2n) the minimum is 1/n.
For Steps 3–7 suppose r≥1. At any reduced b/q with n<q<2n a hit is exactly vb≡0,±1 modulo q, since 1<q/n<2. Equality at 1/n would require n|q and is impossible here.

**Step 3 [uses 1–2, choosing a pivot].** Write a(j)=φ(j)/j, including φ(1)=1. Expanding a(j)⁻² over squarefree divisors with weight ∏_{p|d}(2p−1)/(p−1)² and bounding ⌊n/d⌋≤n/d gives

    Σ_{j≤n} a(j)⁻² ≤ n ∏_{p≤n} (1+(2p−1)/(p(p−1)²)) < 12n.

Indeed the factors at 2 and 3 give (5/2)(17/12). For p≥5 the increments are less than 2/((p−1)(p−2)), whose sum over all integers ≥5 telescopes to 2/3. For nonnegative increments of sum S<1 the product is ≤1/(1−S) by expanding the geometric series. Thus (5/2)(17/12)·3<12 suffices.
For any maximizer y∈R put a=a(y). Then r/a²<12n and
**na>√(nr/12)>512r≥512|W|**, since 12·512²<2²² and 1≤r≤m.

**Step 4 [uses 1–2, lower pivot 16y≤15n].** Take q in increasing order with n+y<q<127n/64 and gcd(q,2y)=1. Take b=(2y)⁻¹ mod q in [1,q−1]. These odd q satisfy q≤2n−2 since n≥2²². A hit requires v≡0,±2y mod q. On G this gives exactly 2y, because j≡0,±y mod q and q−y>n.
An outsider w∈W blocks if and only if q divides one of w, |w−2y|, w+2y. Each A in this list is positive and ≤9n/4+2y<3(n+y). Hence A/q, if integral, is 1 or 2 and has the parity of A. Mark just A when odd and A/2 when even, restricted to the interval. This blocks at most three eligible q per w. Even outsiders can block here, e.g. w=2(n+3), y=1 and q=n+3 for n=3·2²².

**Step 5 [uses 3–4, supply of orders].** Let t be the odd part of y and ω(t) its number of distinct prime divisors. Odd multiples of each d|t in the open interval of length L=63n/64−y≥3n/64 differ in count from L/(2d) by at most one, by counting integers in a rescaled open interval. Inclusion-exclusion gives at least (L/2)a(t)−2^ω(t) eligible q.
For odd t we have 2^ω(t)≤2√t a(t). In the ratio 2^ω(t)/(√t a(t)) each prime power pᵉ contributes 2√p/((p−1)p^((e−1)/2)). Only 3 and 5 can exceed one, with combined maximum √15/2<2. Thus the count is at least

    (3n/128−2√n) a(t) ≥ (5n/256) a(y) > 3|W|,

using n≥2¹⁸, a(t)≥a(y) and Step 3. One of the first 3|W|+1 eligible q works.

**Step 6 [uses 1–3, upper pivot 16y>15n].** Set q=2y∈(n,2n−2]. Scan z=1,…,y−1 coprime to q in increasing order and use b=z⁻¹ mod q. These are one per sign pair of units, giving φ(2y)/2≥φ(y)/2>15na/32>|W| candidates. Hits require v≡0,±z mod q. An even hit must be a multiple of 2y since z is odd. The only positive multiple through H is the absent 2y, as 4y>H. An odd w blocks at most one z, its residue up to sign. The first |W|+1 eligible z therefore suffice. Both signs would give at most two blocked reduced numerators per outsider.

**Step 7 [uses 2–6, algorithm].** `finder.py` accepts integer sequences. Use direct-address flags through H for membership and validation. Extract D and W, return the exception exactly when R is empty, and compute least prime factors ℓ and φ through max R with Euler's sieve. At each x≥2 an unmarked x is prime. Generate xp in increasing prime order through p=ℓ(x), stopping at the table limit. Each composite u is generated once because p must be ℓ(u) and u/ℓ(u)≥ℓ(u) has no smaller factor. Use φ(xp)=pφ(x) when p|x and (p−1)φ(x) otherwise. Each x costs at most one extra stopping test. Compare ratios by cross products, choosing the largest tied y.

Build flags for units modulo 2y on [0,y]. Set U(0)=false, U(1)=true and U(x)=U(x/ℓ(x)) AND ℓ(x)∤2y for x≥2. For arbitrary x look up min(s,2y−s) with s=x mod 2y. Mark Step 4 orders or Step 6 folded residues in a byte table. Discard nonunits during the scan. Rank counts only eligible indices, including the winner. Invert once at the winner by extended Euclid in O(log n) divisions (remainders at least halve every two steps). Thus the complete scan and preprocessing cost O(n) time and space on a word RAM with constant-time indexed access, integer arithmetic including multiplication and quotient/remainder, and words wide enough for O(n²) intermediates, i.e. O(log n) bits. This bound concerns numeric input, excluding text I/O. It is not a bit complexity bound.

**Step 7a [uses 4, 6–7, exact rank examples].** Both bounds are attained in these scan orders with the stated tie rule, for every k=|W|≥1. In each example m=k+1, |V|=n−1.

* Set n=2²²(k+1), D=[1,k]∪{n}, W={n+5+6i : 0≤i<k}. Then y=1 uniquely maximizes. The outsiders are odd and below H. Their triples block exactly the first 3k eligible orders n+3,n+5,…,n+6k+1. The next, n+6k+3, is below 127n/64 and wins.
* Take a power of two Y≥2²²(k+1), n=Y+1, D={2i : 1≤i<k}∪{Y,n} and W={2i+1 : 0≤i<k}. All interior holes are even, so Y attains the maximum 1/2 and wins ties. Here z runs over odd integers below Y. Exactly the first k are blocked.

**Step 8 [independent single-deletion spectrum].** Let n≥3, 1≤y<n and V=2([1,n]∖{y}), without any proximity assumption. For any reduced 0≤b<q<3n, q≥1, reduce 2b/q to a/h, so h=q/gcd(2,q). The following conditions are necessary and sufficient for strict clearance in their respective ranges. Congruences are modulo h and ± allows either sign.

* For h≤n require h=y>n/2.
* For n<h<2n require h>n+y and ay≡±1.
* For 2n<h<3n require either 2y>n, h>n+2y and ay≡±1, or y is odd, h>2n+y and ay≡±2.

Indeed h=2n would require q=4n, impossible. At h=n the retained index j=n hits. For h<n the hitting indices j∈[1,n] are precisely multiples of h. All must be removed, giving the first test.
For h>n write u=min(±a⁻¹ mod h) with nonnegative residues, so 1≤u<h/2. At n<h<2n the hitting indices are ±u modulo h. Since u<n one needs u=y and h−u>n, exactly the second test.
For h>2n, h=q is odd and the hitting indices are ±u,±2u. If u≤n then u=y and h−y>n. Both 2y and h−2y must exceed n, since 2y≠y and h=3y contradicts coprimality (it would give y=1, h=3). Conversely these conditions suffice with ay≡±1. If u>n then 1≤h−2u<n is odd and must equal y, so h>2n+y and ay≡±2. Conversely those conditions for odd y give u=(h−y)/2>n by invertibility of 2, leaving only the deleted index. This proves both directions, including all lifts of a/h.

**Step 9 [uses 8, sharpness and obstructions].** Take even y with n/2<y<n. Every q≤n fails. Among even q<3n only 2y works, with every reduced b, since q/2<3n/2<n+y. Odd q work exactly when coprime to y in (n+y,2n) or (n+2y,3n), with b=±(2y)⁻¹ mod q.

* For every odd n≥3 take y=n−1. Neither interval contains an odd integer. Thus **2n−2 is the only denominator below 3n**, with distance one from G and |V|=n−1. This meets Step 1 for all such n≥2²².
* For even n≥6 take y=n−2. The only odd candidates before checking coprimality are 2n−1=2y+3, 3n−3=3y+3 and 3n−1=3y+5. No odd q<2n works exactly when n≡2 mod 6. No odd q<3n works exactly when n≡2 mod 30. In either case b=1, q=2n−4 works.

**Step 10 [scope and provenance, no proof dependencies].** The audited THM_SPRINT2_SECOND_GRID_GAP in `native/replays/sprint2_odd/blueprint.md` Step 11 states a gap for covers using hits <1/n at all reduced q≤2n. Its contrapositive near G gives a weak witness. The **proof already implies the asymptotic strict alternative**. Drop the possible hole n. For m=o(n), r>0, one has r≥m/2. On these holes all its tested orders are strictly between n and 2n, with no equality contact. If all were blocked, its counts yield a(j)≪m/n+1/√n for every j∈R. Summing a(j)⁻² and using the O(n) second moment there (also `native/replays/sprint2_high/blueprint.md` Steps 6–7) forces m≪m²/n+1, hence m=O(1). The pointwise bound a(j)≥1/(1+log₂n), by ordering prime factors pᵢ≥i+1, then contradicts the counts. Discarding q=2n−1 costs at most one per hole and leaves this argument intact.

The real asymptotic classification also follows by combining THM_QUADRATIC_ISOLATION for r−log* n→∞ and THM_REPLACEMENT_RIGIDITY for n≥10⁸ and 0<101(1+log₂n)r≤n. These ranges cover all sequences with r=o(n), r>0 by splitting at that threshold. In the latter range pad V to size n−1 with unused odds. The padded list has maximum at least 1/n. Equality requires an insertion 2kj with k≥2 and 2k(n−j)<n, hence 2kj>(2k−1)n≥3n>H. See `native/blueprints/THM_QUADRATIC_ISOLATION.md` and `native/formalizations/replacement-rigidity/README.md` Results. Neither comparison is needed above.

This version draws on an earlier Sprint 5 proof (“strict”) and its review, neither of them in this repository, especially the endpoint example and the linear sieve repair in the review. Folding inverse residues replaces the review's batch inversion. For context, sprint4_equality Steps 1–3 cover simultaneous doublings. For y>n/2 satisfying its gap condition one has y>2n/3 (else y−1 is coprime in [n−y,2(n−y))). Thus a further dilation by two of a nonempty gap list exceeds H. When a gap **fails**, Sprint 4 Step 2 gives a strict b₁/q₁ for the undilated list. Its half has reduced denominator dividing 2q₁<4n for the doubled list, which can fit H, e.g. n=16, y=9. Compare THM_W67E_SIMULTANEOUS_EQUALITY in `native/replays/wave67e/blueprint.md` Steps 10–13.

Proximity is assumed. No general stability, measure estimate or resolution of OPEN_CASE1_3N, OPEN_CASE1_ALL_CN or OPEN_W66B_STABILITY is claimed.

**Step 11 [replay].** Run `sh native/replays/sprint5_pivot/reproduce.sh` with Python 3.9+. The standalone finder needs only Python. Use `python3 -OB finder.py 12582912 --holes 1 12582912 --outsiders 12582917` from this directory, or omit both options and supply whitespace-separated speeds on stdin. Output is `b q pivot rank` or `EXCEPTION`. In Python call `find(n,speeds)` or `find_sparse(n,holes,outsiders)`, returning a Witness or None. Invalid inputs raise ValueError. The finite checks in `verify.py` include full-size cases. No other package is needed to replay.
