# Exactly two arbitrary replacements at any grid step

**Step 1 [THM_S8_OUTLIERS_TWO].** Let n≥9 and g≥1 be integers. From g[1,n−1] delete gq₁,gq₂ with q₁>q₂, then add two distinct positive integers outside that grid, without any height bound. Put dᵢ=n−qᵢ, V the resulting set and L=max_t min_{v∈V} ‖vt‖, with distance to the nearest integer. Then L≥1/n. Equality holds exactly when the insertions can be numbered gkᵢqᵢ with integer kᵢ≥2 and for both i

    2kᵢdᵢ < n,       [dᵢ,kᵢdᵢ) contains no integer coprime to qᵢ.                 (1)

In this case every t=a/(gn) with gcd(a,n)=1 is optimal. At g=1 this answers OPEN_W20A_R2_CLASSIFICATION affirmatively, including its condition (*). At n=8 the two holes 2,3 and insertions 11,13 at g=1 give equality outside (1).

**Step 2 [1, single-hole tests].** Assume L≤1/n. Write y=gt mod 1. For a hole q put d=n−q and c=1/2 if 2q<n, c=0 otherwise. For each integer F in [d,n) coprime to q let U be the residue in [0,q) with UF≡−1 mod q (U=0 at q=1). Test

    y=(U+x/n)/q,      c<x<d/F.

For an integral relative speed w the condition ‖wy‖≤1/n is equivalent to

    |wx−ne|≤q,       e≡−wU mod q  (equivalently eF≡w mod q).                    (2)

Every original index 1≤j<n other than q clears strictly. Indeed only e=0,1 are possible. A multiple of q other than q requires 2q<n and fails to hit since x>1/2. At e=1 one has j≤F by maximality of this representative and jx<d. Thus both insertions together must cover every such interval on every lift t=(y+i)/g, 0≤i<g integral.

**Step 3 [2, lifts].** If a relative speed v/g=a/b is reduced, b|g. Its phases over lifts are a translate of the b-grid. For b>1 the hitting proportion is at most (1+⌊2b/n⌋)/b, at most 1/2 and strictly less unless b=2 (for b=3 use n≥9 directly). With just one nonintegral insertion the integral one must cover all tests. Replace the nonintegral one by an unused integral relative speed greater than both n² and the other relative speed. All tests remain covered. This new one will be unable to partner any hole as defined below. With two nonintegral insertions both denominators must be 2. Their distinct odd numerators a,b must then satisfy ‖ay‖,‖by‖≤2/n, with opposite parities of the nearest integers throughout each test, to cover both lift parities.

**Step 4 [2–3, interval mass].** For A=d/Y, Y=max(2d,n/2), B=4A/3, let T count the F in Step 2 with F≤3Y/4. All these T tests include (A,B). For any positive integer w and h=1,2, sum over these tests the length in 0<x<B where |wx−ne|≤hq with e≡−wU mod q and e≠0. The sum is at most 2h q B/n.
Indeed f=gcd(w,q) divides e and each e admits at most f residues U. Fold opposite signs onto −B<x<B with positive e. The overlap length of [−wB,wB] with [nz−hq,nz+hq], divided by w, is nonincreasing for real z≥0. Its integral there is 2h q B/n by symmetry and integration in the other order. The right sum at multiples of f times f is bounded by this integral.

**Step 5 [4].** Call (n,q) regular if n≥19 and nT>16q. An integral insertion w≥n partners q if w=kq with 2kd<n. Partners cannot be shared as kn−n/2<w<kn determines k. Without a partner e=0 is excluded in (A,B), since every integral multiple w=kq has k≥2 and kd≥Y. Two integral insertions then cost at most 4qB/n by Step 4, less than TB/4. So every regular hole needs a partner.
For two half-integral insertions, if q does not divide one numerator, apply Step 4 with h=2 to that numerator alone. It cannot cover all T intervals at radius 2/n. Thus q divides both. Throughout one interval the nearest integer to ay is constant by continuity, so aB/4≤4q. In the corresponding inequality |ax−ne|≤2q one has |e|≤18q/n<q and q|e. Hence the nearest integer is (a/q)U, and likewise for b, giving the same parity. Thus one regular hole excludes the half-integral case.

**Step 6 [4–5].** Every n≥2048 is regular for all q. Write λ=φ(q)/q, m=2^ω(q) where ω counts distinct prime factors. Then nλ≥450 and nλ/m≥15. With ≤4 primes use λ≥8/35 and m≤16. Otherwise φ(q)≥φ(2310)=480 and φ(q)/m≥480/32 by ordering the prime factors. For q≤n/3 all φ(q) units occur, so nT/q=nλ>16. Otherwise the real F interval has length at least n/8 since min(n,3Y/4)−d≥n/8. Inclusion-exclusion gives T≥nλ/8−m≥450(1/8−1/15)>16.

**Step 7 [2–6, finite certificate in verify.py].** The exact count in exceptions() leaves 4,152 irregular (n,q), largest n=440. For each, write R=d/F₀−c using the smallest unit F₀ in [d,n). In the half case each odd numerator is at most 4q/R by continuity. On every closed test interval check the nearest integer at the left end also works at the right end with tolerance 2/n, and require opposite parities for the pair. Only (n,q,a,b)=(9,2,11,13),(9,6,1,5),(10,2,13,15),(14,6,63,69) remain. None has the same (n,a,b) for two holes.

**Step 8 [2,5–7, finite integral certificate].** For an unpartnered irregular hole enumerate n≤w<z integral relative speeds, neither a partner. In length R a speed w covers at most 2R/n+2q/w by separating complete periods nq/w and the remainder. Hence w≤4nq/((n−4)R). From each closed test remove w's intervals (2) and take the closures of all positive residual intervals. At least one remains in every enumeration, verified explicitly. On each of length J, z must cover by one interval, hence z≤2q/J. The first residual interval suffices for this bound, then we test them all. If 2q≥n and q∤w require q|z by x=0. These endpoint requirements follow from covering the open tests by a closed set.
The routine residual() scales x by 2Fw, making the removed endpoints 2F(ne±q). Routine covers() tests whether the last allowed interval starting by the left endpoint reaches the right endpoint. There are 103 surviving (n,q,w,z), and for each, testing these two speeds at every other possible hole gives no second covered hole. This exhausts an unbounded speed search. Thus every integral case has two distinct partners, ruling out the dummy speed in Step 3. The original insertions are both integral relative speeds kᵢqᵢ with 2kᵢdᵢ<n, so qᵢ>3n/4.

**Step 9 [8, first gap].** Write Δ=q₁−q₂=d₂−d₁. If a unit F occurs in [d₁,k₁d₁), use Step 2 at q₁ on 1/k₁<x<d₁/F. Its own partner clears strictly since 1<k₁x<k₁<n−1. A hit by the other needs (2) with e≥0, so eF+k₂Δ is a positive multiple of q₁. But

    eF+k₂Δ < (k₂q₂d₁+q₁F)/n + k₂Δ = q₁(k₂d₂+F)/n < q₁.

This proves the first gap. Hence d₁≥2 and every prime p≤k₁ divides q₁, by the least power of p at least d₁.

**Step 10 [8–9, shared divisor].** D=gcd(q₁,q₂)>1. Otherwise take q=q₂, UΔ≡−1 mod q and x just above 1/k₂. At e=1 the only original indices possible are Δ and q₁. The first has Δx<d₂ and the second is absent. At e=0 no retained index can hit. The second partner clears strictly. The first partner would require e≡k₁ mod q and 0≤e<k₁<q, since at x=1/k₂ the upper bound is (k₁q₁/k₂+q₂)/n<k₁/2+1≤k₁. This persists on a right neighborhood, a contradiction.

**Step 11 [8–10, OBJ_S8_OUTLIERS_ENDPOINT].** Suppose there is a unit F in [d₂,k₂d₂) modulo q₂. On the whole interval 1/k₂<x<d₂/F only the first partner can hit. In (2) the same integer e works throughout by continuity and separation of the allowed intervals. It works at both endpoints. We have eF=k₁Δ+m q₂ for some integer m. At x=d₂/F the inequality becomes

    |k₁d₁−nm| ≤ F.

Since k₁d₁,F<n/2, necessarily m=0, e>0 and F≥k₁d₁. At x=1/k₂ we have |k₁q₁/k₂−ne|≤q₂, so e<k₁/2+1 and D|e by the congruence. This interval for e has length <2. By D≥2 all such F require exactly the same e, hence F=k₁Δ/e is the **only** unit in the gap.

**Step 12 [9–11, creating a second unit].** Reduce k₁/e=P/E. Thus F=Ph, Δ=Eh with h integral. It divides F so is coprime to q₂, and divides Δ so is also coprime to q₁. Since F≥k₁d₁ we have h≥d₁, hence h≥k₁d₁ by the first gap. Also D|E since D|Δ and gcd(D,h)=1. Thus E≥2 and 2E−1≤k₁ by E≤e<k₁/2+1. Both

    (E+1)h,       (2E−1)h

lie in [d₂,2d₂) since d₂=Eh+d₁. Both are units modulo q₂. Indeed their coefficients have only primes ≤k₁, all dividing q₁, and are coprime to E, hence to D. Uniqueness forces E=2, D=2 and F=3h.

**Step 13 [12,14–15].** The odd prime powers in [d₁,3d₁) have successive ratios <2, including the ratio of three times the smallest to the largest. Since k₁≥2E−1=3, every underlying prime divides q₁ by the first gap, and 3|q₁. All are coprime to q₂ since D=2. List these powers, followed by their triples, then their ninefold multiples and so on. The list starts below d₂ and increases with successive ratios <2. Its first member ≥d₂ is another unit in [d₂,2d₂), different from 3h since h>1 is coprime to q₁. This contradiction proves the second gap.

**Step 14 [elementary prime-power bound].** Let ψ(t)=∑_{p^a≤t} log p over prime powers with a≥1, and H(t)=log(⌊t⌋!). Put J(t)=H(t)−H(t/2)−H(t/3)−H(t/5)+H(t/30). In this factorial expansion each power has weight j−⌊j/2⌋−⌊j/3⌋−⌊j/5⌋+⌊j/30⌋ at j=⌊t/p^a⌋. These weights are periodic modulo 30, zero or one and one at j=1,…,5. Thus ψ(t)−ψ(t/6)≤J(t)≤ψ(t).
For t≥1 integration of log gives |H(t)−t log t+t|≤1+log t (sum to the integer part then bound the final incomplete interval). For smaller positive t the error is ≤1. Hence |J(t)−ct|≤5(1+log t) for t≥1 with c=(log 2)/2+(log 3)/3+(log 5)/5−(log 30)/30>1/2. For example log 2>2/3, log 3>1 and log 30<4 give the strict inequality. Iterating at scales 6 gives ψ(t)≤6ct/5+5(1+log t)². Hence ψ(7t/5)−ψ(t)≥t/10−10(2+log t)²>1 for t≥2¹⁶, since log 2<1 gives the estimate at the left endpoint and the derivative is positive thereafter. At most one even power contributes, so there is an odd prime power in (t,7t/5].

**Step 15 [14, verify.py].** For d≥2¹⁶ the odd prime powers in [d,3d) have consecutive ratios ≤7/5. The smallest is ≤7d/5 and the largest exceeds 21d/10 by applying Step 14 there, giving the wrap ratio <2. For 2≤d<2¹⁶, prime_cover() checks all interior and wrap ratios by sieving odd prime powers below 3·2¹⁶. This proves the auxiliary assertion of Step 13.

**Step 16 [8–13, converse and (*)].** Under (1) both holes are even by the powers of two. For either q=qᵢ every unit residue has a representative F in [dᵢ,n), necessarily retained and ≥kᵢdᵢ. This is (*) since F is the least positive residue or that residue plus q. If a strict time existed, among 0,y,…,(n−1)y two have circular separation ≤1/n. Reducing the associated fraction and reflecting if necessary gives y=(U+x/n)/q with gcd(U,q)=1, 0≤x≤1 and q a hole. Its own partner forces x>1/kᵢ. The retained representative F of −1/U then has Fx>dᵢ and hits by (2), impossible. Finally at a/(gn) with gcd(a,n)=1 every relative speed is nonzero modulo n, since (kᵢ−1)n<kᵢqᵢ<kᵢn for each insertion, proving equality. This also rules out L<1/n in the necessity argument.

**Step 17 [scope and comparisons].** The proof is self-contained including the small cases. THM_REPLACEMENT_RIGIDITY and THM_QUADRATIC_ISOLATION already give eventual height-free clearance for sufficiently few linear edits together. The archived bounded-height/replacement.md also discusses asymptotic classification. Wave 20A supplied the finite search and acceleration questions, Wave 67E treats equal multipliers, Waves 74E and 75E use order and lift costs, and Wave 78C treats near-extremal tails. Sprint 5 strips bounds measure and Sprint 8 local treats bounded heights. Here a single remaining blocker at a failed gap must meet **both** endpoints with the same residue. At n=92 with q₁=90,q₂=76,k₁=3,k₂=2 it really covers F=21, but fails F=27. With three holes different blockers might split the interval. A next test is to classify when two permitted intervals can overlap inside one failed gap. The result concerns actual real times. An insertion divisible by the lcm of any prescribed finite list of orders can hit every trial at those orders, so arbitrary heights obstruct the direct finite-test extension of local.
