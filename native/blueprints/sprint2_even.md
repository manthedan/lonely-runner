# Even speeds missing below n, with no pairing assumption

Sprint 2 at 453570f1. The key new test fixes a missing even speed above n, and counts how many different odd speeds must cover for it. The first shift extends this count at the lower end of the interval. It leaves a case with very few selected even speeds above n, treated by three residue counts. No stationarity, complete doubling or previously unproved stability hypothesis is used.

**Step 1. Theorem.** Let n tend to infinity and V⊆[1,H] be sets of positive integers, H=⌊9n/4⌋, |V|≤n+o(n). At 0≤a<q, gcd(a,q)=1 use

    P₁: a/q, q≤n.   P₂: a/q, n<q≤2n.   Sⱼ: (a+1/(jn))/q, q≤n, j=1,3.

A hit requires some v∈V with ‖vt‖<1/n. Suppose the total number of missed indices is o(n²) and all but o(n) even integers through n are selected. Then

    min_{k=1,2}|V Δ k[1,n]| = o(n).

In particular, for all large n a list of size <n hitting every test must omit Ω(n) even speeds through n. In the first assertion it suffices to use S₃ at odd q in (n/2,3n/4] plus P₁ above 3n/4, together with P₂ and S₁.

**Step 2. Conventions.** Write λ(s)=∏_{p odd prime,p|s}(1−1/p). On an interval of length L in one class mod 2 or 4 compatible with s, counts coprime to s are Lλ(s)/2 or Lλ(s)/4 up to O(√n), by inclusion-exclusion. In uses below s≤2n and compatible means one uses odd inputs if s is even. The mean of λ⁻¹ on any fixed parity and fixed positive-length scaled interval tends to

    ∏_{p odd prime} (1+1/(p(p−1))) < 13/10.

This follows by nonnegative squarefree divisor expansion and dominated convergence, since relative multiple counts for d≤2n are O(1/d). Multiply through 401 with tail factor 401/400. The remaining increments sum to at most 1/401. Similarly the second moment is bounded, using product increments O(1/p²). In particular any positive proportion of labels through 2n contains a positive proportion with λ bounded below. All but o(n) of the tested P₁ orders have some multiple present, as a failure loses φ(q) indices.
In P₂ with numerator inverse to x the hits are the labels 0,±x modulo q. In Sⱼ they satisfy |v/j−in|<q and av≡−i mod q for some integer i. Every family used below maps trial pairs to test indices with bounded multiplicity. Thus for all but o(n) choices of the fixed parameter, each family has o(n) missed trials uniformly, by Markov. Endpoints cause at most O(1) exceptions per parameter.

**Step 3. Missing even orders.** Let G be the even h∈(n,2n] with h,2h absent. Pass to a subsequence on which g=lim 2|G|/n exists. For h outside G pay at least one distinct even speed above n. Together with even speeds through n this leaves at most (g+o(1))n/2 odd speeds in total.
Fix h∈G and put y=h/n−1. If y>1/4 use P₂ at h with inverse parameter 0<x<h/2 coprime to h. Besides h,2h only odd speeds can hit. Different x have disjoint residue pairs. If y≤1/4 use all coprime x through 2n−h and the table

    x≤h−n             P₂, order h, inverse x       x,h−x,h+x,2h−x,2h+x
    x>h−n, 2h+x≤3n    S₁, order h−x, inverse −x    x,h+x,2h+x
    x>h−n, 2h+x>3n    P₂, order h+x, inverse x     x,h+x.

Clip every list at H. In the last line h+2x>6n−3h≥H. In the middle line the first band has x,h, the second h+x,2h and the third at most 2h+x. This follows by inserting v≡ix mod h−x into |v−in|<h−x, using x+h≤2n. The boundary x+h=2n is impossible by parity. These remaining labels are odd and disjoint across x. The small labels are ≤2n−h<n, then come h−x≥n, h+x>h through 2n, then 2h−x≥n+h, then 2h+x. Each branch recovers (h,x) from the index because the ordinary inverse lies in (0,q) and the shifted one is the unique x∈(n−q,n] with ax≡−1.
Consequently almost every h∈G satisfies λ(h)R(y)≤g+o(1), with

    R(y)=1−y for y≤1/4,     R(y)=(1+y)/2 for y>1/4.

**Step 4. Dichotomy.** For an even label in this range the limiting law of 1/λ is X=∏_{p odd prime}(p/(p−1))^{B_p} for independent Bernoulli bits of parameter 1/p. The bits are independent of the scaled position, by CRT for each finite set of primes and the convergent mean tail in Step 2. The same holds for odd inputs. One can first truncate at primes through M, allow a fixed positive error and let M tend to infinity, then let the error tend to zero. Equalities R(y)=gX have probability zero by the slopes. Thus g≤E V(gX), where the function V here is the length of {0<y<1:R(y)≤u} at input u,

    V(u)=min(3/4,(2u−5/4)₊)+min(1/4,(u−3/4)₊).

Condition on primes 3,5,7. Let r be their product contribution, w its pattern probability. The tail has mean ≤k=(13/10)/(301/240)=312/301. Since V has Lipschitz constant 3,

    g ≤ Σ w min(1,V(gr)+3gr(k−1)).

For 0<g≤7/8 the right side is strictly smaller than g. Check the 22 positive endpoints from 7/8 and 5/(8r), 3/(4r), 1/(kr) in range, using that the cap starts at gr=1/k. The maximum endpoint difference is −31/12040. Both sides vanish at zero and are piecewise affine. Therefore g=0 or g>7/8.

**Step 5. The doubled grid.** For g=0 almost all speeds are even. For all but o(n) integers n/2<i≤n either 2i or 4i is present. A missing 2i requires i≤9n/16 apart from o(n) exceptions. For each such i invert 2i at odd q coprime to i in (7n/4,2n]. The only even candidate is 2i, since 2q−2i>H. A positive proportion of such omissions would require ≫n² pairs by Step 2, impossible as each odd speed accounts for O(n) pairs (for fixed i, q divides one of v,v±2i, of magnitude ≤4n and nonzero). The o(n²) missed P₂ indices each determine i up to bounded multiplicity. This gives 2[1,n] up to o(n) edits.

**Step 6. The other case.** Let g>7/8. The number of selected even speeds in (n,2n] divided by n has limit w≤1/16, after extraction. Let A be missing odd x≤n/2 and U missing odd x∈(n/2,n] with 2x absent. Up to o(n) exceptions U ends at 3n/4 by P₁. Pass to limits a=lim |A|/n, b=lim |U|/n, z=a+b≤3/8.
Let T be all selected speeds above n and Z the result of removing from T the class 2 mod 4 in (n,2n]. Every uncounted odd gap above n/2 requires a distinct removed double. Since even omissions through n are sparse, |Z|/n≤z+o(1), |T|/n≤z+w+o(1).

**Step 7. Two prices for A.** Use four/ Steps 2–3 with h≡0 mod 4. They give λ(x)≤4z+o(1) for almost every x∈A. Briefly, for coprime h in (n,2n] use the three tests of Step 3's table with roles fixed at x, using the first line only for h>n+x and the other two for h≤n+x. In addition to the listed labels allow h,2h, also h+2x in the last branch. After x, all hits above n lie in Z if selected. They are disjoint across h by size and residues as in four/ Step 3.
Now take odd h coprime to x in (9n/8,2n] using this same rule. The same band analysis applies. If h+x=2n in the shifted range, then x=n/2 and h=3n/2, violating coprimality. In the first line 2h−x>2n+x. Odd images are h and possibly 2h±x in the first two lines or h+2x>2n in the last. The two signs are distinct mod 4. The last branch requires x>n/3 and then 2h±x in the earlier lines cannot occur after clipping (the minus sign only occurs when h>n+x). Thus odd images never repeat. Even possibilities are h+x and h−x, since 2h>H. Only even speeds in (n,2n] can be used twice. Hence

    λ(x) ≤ min(4z, (16/7)(z+1/8)) + o(1)

by counting (7/16)nλ(x) trials against |T|+wn+o(n).

**Step 8. Two prices for U.** Use exterior/ Step 7, reproduced here for odd x, t=x/n∈(1/2,3/4]. For odd h coprime to x take

    h/n ∈ (max(1,3−3t),3−t] ∖ (3−2t,1+t].

For h≤5n/2−2x invert x at ordinary order h+x≤2n. The only alternatives to x are h,h+x,h+2x with 2h+x>H. Otherwise use S₃ at order x with ah≡−1 mod x. Besides the absent x,2x it requires v>3(n−x), v≡h mod x, leaving only h,h±x after clipping since h+2x>H and h−2x≤3(n−x). The excluded interval ensures any surviving h−x exceeds n.
The odd images h+2x in the first part exceed 3n−x, hence cannot coincide with h in the second. Even images h±x cannot repeat since the h range has length at most 2x and is left open. At any h at most one of these signs occurs since (3(n−x),H] has length at most 2x. Missed indices determine x and then h up to two choices. The scaled length is 2min(t,2−2t)≥1. Thus λ(x)/2≤z+w+o(1). Alternatively require h in the odd class mod 4 making any surviving even image divisible by 4. The sign is fixed on each of a bounded number of intervals cut out by affine inequalities, and if neither occurs choose either class. These trials cost only Z, giving

    λ(x) ≤ min(4z, 2(z+1/16)) + o(1).

**Step 9. Last scalar test.** Condition X on the primes 3 through 19, r,w' the finite products and weights as above, k=(13/10)/E r. For c≥0 set

    D(c)=Σ w' min(1,(k−1)cr/(1−cr)),    with the summand factor set to 1 when kcr≥1.

Markov on the tail factor of X minus one gives Pr(1/X≤c)≤D(c), including the threshold. The function is continuous, so one can first relax the thresholds by any positive error before passing to the limit. Steps 7–8 imply

    z ≤ D(min(4z,16(z+1/8)/7))/4 + D(min(4z,2(z+1/16)))/8.

The right side minus z is convex between consecutive breakpoints. These occur at 0,1/6,1/16,3/8 and at s/4,7s/16−1/8,s/2−1/16 for s=1/(kr). At all 381 distinct positive test points in range the difference is below −3/1000, while at zero it is zero. This forces z=0.

**Step 10. The ordinary grid.** Now |Z|=o(n). For any remaining missing odd y∈(n/2,n], use q∈(n+y,2n] coprime to y with q≡y mod 4 and invert y. All alternatives q,q±y,2q,2q±y that survive clipping would belong to Z, since q+y>2n and 4 divides q−y. Each member of Z covers O(1) trials per y by the displayed formulas. A positive proportion of missing y would supply ≫n² trials after avoiding a small endpoint strip and applying Step 2. So only o(n) such gaps remain. This proves the first grid.

**Step 11. Exact consequence.** For |V|<n and all P tests hit, the distance from each grid is Ω(n) by high/ Steps 6–7 and odd/ Step 11 respectively. Those elementary reservation arguments do not use the limiting odd-speed theorem. This proves Step 1. Run `sh native/replays/sprint2_even/reproduce.sh` from the project root for exact row checks and the two scalar endpoint certificates. No conclusion ruling out arbitrary mixed lists is claimed.
