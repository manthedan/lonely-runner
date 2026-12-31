# Crossing half a progression by varying the denominator

Phase 10, 27 Dec 2026. Independent research draft. *Import note: the closing ledger (§§18–21) was removed. "Half", "Bands", "Prime", "Controls" and "the phase 9 decision" are other sprint drafts that are not in this package; nothing in §1 and §§3–17 depends on them.* **Ordinary partial result, no starting time and no smaller-case premise.** The key test runs a continuum of denominator scales, first above the unknown part of a progression, then below it. When the limiting list has exactly enough hits to cover the required positions at every large scale, almost every contributing speed must cover the *same index* throughout. To prove that, sum the squares of the positions, allowing velocities of either sign. This produces a rigidity theorem for a fixed majority even if the rest of the list has arbitrary height. A shorter prefix with unrestricted remainder is still open here. Half proves the endpoint alternative for a mixture of the two candidate progressions.

## The theorem

1. Let n tend to infinity and let V consist of at most n+o(n) distinct positive integers. Let G≥1 be an integer depending arbitrarily on n. Suppose for a fixed 1/2<λ<1 that

       |G[1,⌊λn⌋] ∖ V| = o(n).                                        (A)

   Then

       |K_n(V)|→0   ⇒   |G[1,n−1] ∖ V| = o(n).                       (B)

   Here K_n(V) is the closed set of t modulo one with ‖vt‖≥1/n for all v. Bars on this set mean Lebesgue length, otherwise cardinality. Equality and singleton components are included. No gcd assumption is made. In particular if at least εn indices of G[1,n−1] are missing for fixed ε>0, there is a **positive lower bound on safe length** for sufficiently large n under (A). Quantitatively in the hypotheses, for each λ,ε there are η,c>0 so that the same conclusion with length ≥c holds for |V|≤(1+η)n and ≤ηn omissions in (A). This follows by the usual diagonal contradiction taking η,c→0.

2. **Direct application.** For two odd speeds V=2W∪{i,j}, |W|=n−3, the same fixed majority in W at any integer step g gives (A) at G=2g. Thus the case of a fixed positive fraction of holes above the majority clears directly, even if i,j and all non-template speeds have unrestricted heights. In the setting of the phase 9 decision, §6 one may instead use (B) on W itself, since opposition would imply |K_n(W)|≤16/n². Our proof needs neither the opposition estimate nor resistance to replacements.

   There is also a direct endpoint case. Suppose W contains all but o(n) of 2g[1,⌊n/2⌋] and all but o(n) of W lie in g[1,n] ∪ 2g[1,n]. Apply Half §1 at h=2g to the whole list, including the two unrestricted odd speeds. This gives ordinary clearance for all sufficiently large n.

   For the remaining o(n) holes at exactly n−1 speeds in the majority result, use the elementary near-progression argument in §§15–17 below. Consequently for each λ>1/2 some η>0 suffices for **ordinary clearance** at all sufficiently large n whenever at most ηn indices from that prefix are missing, including when the safe length vanishes. If this uniform corollary failed, take η→0 and n→∞ in failures, use (B), then §§15–17. The ordinary statement for fewer distinct speeds follows by padding. The observer counts in n. No claim is made that such a prefix occurs at an arbitrary first failure.

## Sampling a continuum of orders

3. Write B=1−λ. Pass to any sequence satisfying (A) and the premise of (B). Keep the prefix speeds V∩G[1,⌊λn⌋] separate. Call every other speed a tail speed. Their number is at most (B+o(1))n. For v in the tail write v/G=u/b reduced with b|G, and T=max(b,u/n).

   Fix an open interval I with closure inside (0,1/2), first inside (B,1/2). Use [Cost §1](cost.md) with fixed K≥2, R≥K and 0<η<1/4. In detail, choose q uniformly with x=q/n∈I and q≡1 modulo K!. Take A modulo Gq uniformly with gcd(A,q)=1 and ℓ∤A for all primes ℓ≤R dividing G. Choose z independently and uniformly in (1,1+η). Sample

       t=(A+z/n)/(Gq).

   Weighting these trials by φ(q)/n gives bounded density in t at fixed I,K,R,η, uniformly in n,G. Indeed each q has ≫_R Gφ(q) admitted A, and the rational centers A/(Gq) are distinct by reduction modulo q. For distinct orders their circular spacing is at least 1/(Gqq′), by subtraction. The rightward displacements are <(1+η)/(nGq)<1/(Gqq′); the same-order spacing suffices as well. Each interval has length η/(nGq), and there are ≍_{I,K}n choices of q. Thus the weighted probability of safety is o(1) before any parameters are sent to infinity. This suffices for §5 since all charges there use the same factor φ(q)/n. Even unweighted safety is o(1) by Cauchy–Schwarz since the mean of n/φ(q) is bounded at fixed I,K by the elementary divisor sum in §16. There is no uniform positive lower bound assumed for φ(q)/q.

4. **Position.** Write d for the least nonnegative residue

       d ≡ n + A⁻¹    (mod q),                 D=d/n.

   The inverse is modulo q. For fixed q the position is uniform on the φ(q) possibilities with gcd(d−n,q)=1. The deficit q−φ(q) has average O_I(n/K)+o_{I,K}(n). Indeed q avoids primes through K, and the expected sum of 1/p over its larger prime divisors is ≤∑_{p>K} p^(−2)+O_{I,K}((log n)/n) by counting each progression. For a label the charge is φ(q) times its hit probability over A. It is the number of these positions lost, allowing fractional losses across lifts.

   A prefix index m≤λn can hit only if mA≡−1 mod q and m z>n−q. In fact the nearest integer to mz/n within x must be 0 or 1, and 0 requires q|m and mz<q, impossible. For 1 one gets d≡n−m modulo q. Since n−m≥Bn and n−m<q+ηn, no such hit is possible when

       η < D < min(B,x).                                                (2)

   This remains true with missing prefix terms. Thus almost every sampled time in this range needs at least one tail hit.

5. **Counting and a bound on escaping heights.** For any nonnegative continuous test F on [0,1]² the expected sum of F(x,D) over positions (2), divided by n, is bounded above by the expected total tail charge with the hit weighted by F(x,D), divided by n, plus o(1). Indeed the omitted safe event costs at most ‖F‖∞ times its probability. The left side is

       (1/|I|)∫_I ∫_{η<d<min(B,x)} F(x,d) dd dx + O_I(‖F‖∞/K) + o(1)

   by §4 and Riemann sums. We may charge *all* tail hits, even outside (2).

   A hit requires an integer r with

       uA ≡ −r (mod bq),               |(u/n)z−r| < bx.                 (3)

   For T≤K/4 the charge with r≠0 is ≤1. Indeed |r|<K, so r is a unit modulo q and gcd(u,q)=1 is necessary. Also b is coprime to q. For fixed A modulo b, there is at most one such r, by 2x<1, and it fixes A modulo q. The two residues of A are independently uniform over units in their respective rings because R≥K and b|G. Modulo 1 we use one residue.

   Put F=1 and let J be the number of tail labels with T>K/4. By [Cost §§1–7](cost.md), for fixed η and I⊂(B,1/2),

       B−η−O_I(1/K) ≤ B − (1−2 sup I−o_K(1))J/n + o_{R→∞;K}(1)+o_n(1).

   The last errors are taken in order n→∞ first, then R→∞, then K→∞. The coefficient has a fixed positive gap. Let η↓0 last. This proves

       lim_{H→∞} limsup_{n→∞} #{tail labels with T>H}/n = 0.             (4)

   No cutoff on the largest speed follows or is needed. The argument also forces total tail mass B. Consequently |V|/n→1 on this sequence.

## The moving position

6. Pass to a subsequence with a limiting tail distribution ν, counting mass 1/n per label. Its data are b, U=u/n, and the compatible residues of u modulo all fixed positive integers. We denote the residue system by w. One can extract the limits on each bounded box by diagonal selection on rational intervals and finite moduli, then exhaust by (4). Equivalently use weak convergence on the countable disjoint union over b of the product of the real half-line and the compact inverse limit of the finite residue rings. At fixed b the U marginal has density ≤1, since the same numerator cannot occur twice. Thus U>0 almost surely, all real cut points can be taken without atoms, and w is coprime to b. The total mass of ν is B.

7. The limiting form of §5 is as follows. Given a tail datum, first take C uniform among units modulo b. For x∈I let r be the unique integer, **if it exists**, satisfying

       r ≠ 0,        r ≡ −w C mod b,           |U−r| < b x.             (5)

   If it does not exist give the datum zero contribution. Otherwise let m be the unique integer for which

       m ≡ w mod |r|,        D(x)=1−U/r + (m/r)x ∈ [0,x).              (6)

   The arithmetic sign in (6) follows by multiplying the congruence in (3) modulo q by A⁻¹. It gives r d≡rn−u and hence d=n−u/r+mq/r, where integrality and q≡1 mod |r| give the stated residue for m. The representative is unique because successive allowed m change D by ±x. The index m can be **negative** for rational speeds or nontrivial lifts.

   Writing 1_r for existence in (5) we have for every such F

       ∫_I ∫_0^{min(B,x)} F(x,d) dd dx
          ≤ ∫_I ∫ E_C [1_r F(x,D(x))] dν dx.                           (7)

   Here and below a zero contribution requires no value for D.

8. **Justification of (7).** Keep T≤H first and take K>4H and R≥K. A nonzero r has |r|<K and is coprime to q. Dropping the necessity gcd(u,q)=1 gives an upper bound by a charge of exactly one whenever the candidate at C exists, using (6) even in the dropped case. For fixed C the correct finite test in (5) is |Uz−r|<bx, with U=u/n. No other occurrence of U in (6) changes. For bounded H these are functions of finitely many residues. Integrate against the independent laws of x, z and the empirical tail data. At n→∞, x becomes uniform on I. Boundaries of the inequalities and of the representative in (6) are null, since x is continuous and U has no atoms at fixed b, even after a finite residue restriction. Only bounded m are needed on a compact interval I away from zero. This proves passage to the weak limit.

   At fixed η the other noncentral labels have uniformly bounded expected charges in the iterated limit by §5 and Cost §1. First let n→∞, R→∞ and K→∞ with H fixed. This removes central hits as well. Let H→∞ using (4), then η↓0. Bounded convergence in (5) gives (7). This order of limits never assumes uniform sampling density as the sieve changes. Countably many intervals and tests suffice, or take each separately on the same extracted subsequence. 

9. **Vanishing motion.** Use (7) on (B,1/2), by exhaustion. Both sides have the same total mass because the right side is bounded by B per unit x and the left is B. Thus there is equality of measures, (5) exists almost everywhere, and D(x) is uniformly distributed with unnormalized density one on [0,B] at almost every x. For ν-almost every datum and every unit C, r is constant throughout this interval up to null points: the admissibility intervals in (5) are nested and there is at most one candidate. Moreover m in (6) must be constant there up to null points. Indeed D(x)/x is the fractional part of

       (1−U/r)/x + w₀/r,

   with any integer w₀ representing w mod |r|. This continuous expression is strictly monotone unless constant. Crossing an integer in the interior would put D(x)>B on one side over a nonempty interval since x>B. A constant expression already gives constant m. It follows that the positions are affine on the whole interval.

   Take three equally spaced interior x-values at which the second moment is B³/3 and the affine representation holds almost surely. Such triples exist by Fubini, or extend the moment identity by continuity on the affine representatives. For common spacing h>0 the centered second difference of the square of each position is 2h²(m/r)². Integrating gives zero, so m=0 almost surely. In particular for every unit C,

       r>0,        r|w,        D=1−U/r ∈ [0,B],        rD≤bB.          (8)

   Here r|w means w≡0 mod r. Positivity follows from U>0 and D<1. The last inequality follows from (5) down to x=B. Averaged over ν and C the position D has Lebesgue law on [0,B]. Only the squared displacement argument uses the **width** of (B,1/2).

## Removing the unit restriction

10. The unit-lift test does not by itself exclude nonintegral labels. But (8) makes their central terms negligible in a second test. More precisely, for ν-almost every datum no integer 1≤j<b can satisfy U=jx for any B<x<1/2. Otherwise U<b/2 and each r in (8) would satisfy

       0<r≤U/(1−B)<b.

   As C ranges over units, the residues of r include 1 and b−1 since w is a unit modulo b. For b≥3 this would require U≤1 and U≥(b−1)(1−B)>1. For b=2 one needs U≥1−B>1/2 but U=x. For b=1 the assertion is empty.

11. Repeat §§3–8 on each interval with closure inside (B,1/2), now with R=1, so A modulo b in the bounded part is uniform over **all** residues. Central charges vanish in the limit already at fixed K. Indeed they require u=j q with 1≤j<b. For bounded b,U the preceding exclusion applies even on the closure of the chosen I. This gives o(n) eligible labels on each fixed bounded box by weak convergence, using the closed supersets U∈j closure(I). Each has bounded expected charge depending on K,I by Cost §6. Outside the box use the same bound and (4), sending the box to infinity at fixed K. The raw noncentral bound of Cost §2 is uniform at fixed η. Thus (7) holds again with all C. The same second difference in §9 gives (8) for all C. Choosing C=0 gives b|r and r|w, contradicting gcd(w,b)=1 at every b>1. Therefore b=1 almost surely.

12. **Smaller orders.** Take any open I with closure inside (0,B). We may use (7) from the first, sieved tests. Now b=1 and (8) holds with rD≤B. No other integer is within x of U, since 1−B>1/2. Thus a candidate in (5) exists exactly when rD<x, and then the position is D because r|w and D<x. With F=1, (7) gives

       ∫_I x dx ≤ ∫_I ν{rD<x} dx ≤ ∫_I ν{D<x} dx = ∫_I x dx.

   Integrate over (0,B). The nonnegative difference has integral ∫(r−1)D dν=0 since rD≤B. The law of D has no atom at zero, so r=1 almost surely. The entire tail has b=1 and U=1−D∈[λ,1] in the limit. By (4), distinctness and the null boundary this means all but o(n) of the tail are in G[⌊λn⌋+1,n−1], and there are Bn+o(n) such labels. This proves (B) on every subsequence.

13. **What makes the second pass necessary.** With G=2 the speed u odd, b=2, U near one, has r=1 on the odd lifts in (5) and can be stationary in (6) exactly like an ordinary label with index u. This conflicts with no datum in (8). The other lifts are needed. Also a genuine replacement k(n−d) for n−d, k≥2, kd/n<B, can give the very same position at every x>B. The smaller-order experiment detects this replacement even though its second difference is zero. Controls gives exact finite tests including these distinctions.

14. **Scope.** The proof has not inferred a prescribed point, or any measure bound, from smaller ordinary success. For (B) the only premise beyond the size, majority and positivity assumptions is vanishing safe length. The direct first-failure application is the contrapositive and the zero-length case. The approach also shows exactly where the majority is used: the interval above the deficit B but below one half has to be nonempty, so that the budget is saturated at every scale there and each residue can pay at most once.

## Closing the ordinary case

15. Here is the exact argument at o(n) holes, included to make the dependency explicit. It is the ordinary part of the pinned replacement proof, §§1–7 (repository file archive/legacy/bounded-height/replacement.md), also compare the stronger shifted version. This part is **not** proposed as new. Let |V|=n−1 and let k=o(n) be both the number of missing template indices q in [1,n−1] and the number of inserted labels. Suppose there is no closed safe point. For each hole write d=n−q. Pair it to the least integer multiple lq=v/G present with l≥2, ld<n/2, if possible. This matching is injective since lq∈(ln−n/2,ln) identifies l. Set Y=ld on a paired hole and Y=max(n/2,2d) otherwise. Test

       d≤F<n,   F≤3Y/4,   gcd(F,q)=1,   AF≡−1 mod q,
       t=(A+z/n)/(Gq),    D/2<z<2D/3,    D=2d/Y≤1,

   with all G lifts of A modulo Gq. Distinct F give distinct residues. If 1≤m<n, m≠q and q∤m, write mA≡−e mod q with 1≤e<q. Then m≡eF and m≤eF since eF≥d and m<n=q+d. Hence e−mz/n>eq/n and q−e+mz/n≥1. At q|m one has m≥2q and z>1/2, so m z/(nq) is strictly between 1/n and 1−1/n. This includes the possible q=1.

   For a single insertion u/b=v/G the sum over F and lifts divided by G of the z-length in (0,D) lost to nonzero r in (3) is ≤6qD/n. Indeed g=gcd(u,q) divides r, so there are ≤2(bq+uD)/(ng) choices, each costing ≤g/b normalized lifts and length ≤min(D,2bq/u). At r=0 one needs u=jq, b|A and jz<b. Integral b=1 is excluded by j d≥Y. For b>1 retain in H(q) the sum of 1/b over insertions with u=jq and jd<bY. These include every remaining central hit. Summing H(q) over holes costs ≤2s if s insertions are nonintegral, since 0<jn−u<2bn allows ≤2b choices. At each F a fraction ≥exp(−2H(q)) of lifts avoids every such b|A. Indeed on primes not dividing q the relevant valuations of A truncated at the exponents in G are independent, and avoidance is decreasing in each. The intersection probability is at least the product by conditioning one coordinate at a time, using nonnegative covariance of two decreasing functions of one variable by taking two independent copies and multiplying the differences. Primes dividing q are already avoided. Use 1−1/b≥exp(−2/b). Thus if M counts admissible F,

       M exp(−2H(q)) ≤ 36k q/n.                                       (9)

16. Write f(q)=q/φ(q). Inclusion-exclusion on intervals of length T gives T/f(q)+O(n^(1/4)) units, by Cost §3. At unpaired holes M≫q/f(q): for q≤n/3 the entire interval [d,n) qualifies and otherwise at least length n/8 qualifies. At paired holes M≥ld/(4f(q))−O(n^(1/4)). If k≤n^(2/3), in (9) instead avoid all primes ≤n dividing G and then all remaining active b, losing at most k/n in fraction to the latter. This leaves ≫1/log n by Cost §3, impossible for an unpaired hole since f(q)≪log n. Thus all insertions are matched, and 1/(Gn) is safe, including at k=0.

   For k>n^(2/3), use ∑_{q∈J} f(q)^2≪|J|+√n on each interval in [1,n]. Expand f² as a divisor sum with multiplicative coefficients c supported on squarefree integers, c(p)=(1−1/p)^(−2)−1=O(1/p). Counting multiples proves the claim since ∑ c(m)/√m converges by the product. For fixed L>1 at most 2k/L holes have H>L, and among the others unpaired ones require f(q)≫_L n/k by (9). There are O_L(k²/n)=o_L(k) of those. Letting L increase leaves o(k) unpaired holes, hence s=o(k). Thus all but o(k) holes are paired with H≤1. For those holes (9) gives ld≪k f(q). The number with f(q)>J or l>J, for fixed J≥2, is O(k/J)+o(k) with absolute constant. For the first, group f in (2^a J,2^(a+1)J], apply the second moment on d≪k 2^a J and divide by (2^a J)^2. For the second use f in [2^a,2^(a+1)), d≪k 2^a/J and divide by 2^(2a). Sum over a≥0 in each.

17. Choose one such paired hole with H≤1, d≥k/2 and f(q) bounded absolutely, by first choosing a large fixed cutoff. Then d≪k. For a fresh large fixed J use d<F<5d/4 with gcd(F,qJ!)=1 and 2/3<z<3/4. All template tests still pass, and z>d/Y so the same central avoidance works. Inclusion-exclusion and Cost §3 give ≫k/log J choices of F for n large at fixed J, with absolute implied constant. All but O(k/J)+o(k) insertions are integral l′(n−d′) with 2≤l′≤J and l′d′≪Jk by §16. A hit would require 1≤r≤J+1 in (3), since v z/G>n at large n, and

       rF ≡ l′(d−d′) mod q.

   Both sides are O_J(k)=o(n), so this is equality. It gives 0<r<l′ and l′|r by coprimality, impossible. Only the exceptional insertions remain, and their nonzero charges from §15 with D=1 cost O(k/J)+o(k) in total, less than the available ≫k/log J after central avoidance for sufficiently large fixed J. This proves ordinary clearance and closes §2.
