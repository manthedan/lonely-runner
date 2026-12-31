# When does the minimum stop depending on the arithmetic of n?

Sprint 5 proof. It uses the [per-n minimum](minimum.md) and [strip proof](strips.md), Steps 4–7. The statement is local near one prescribed grid.

## 1. Statement

Take r→∞, r=o(n). Let m₁ be the minimum p after deleting exactly r indices from [1,n−1], without additions. Let m₂ be the minimum p for |V|=n−1 through ⌊9n/4⌋ with exactly r holes in 2[1,n−1]. Use i=1,2 for these two problems. Write

    C₁=∏_p (1+1/(p(p−1))),      C₂=(4/3)C₁,
    T=log(en/r),   L=log(e+log n),   β_n=(log L)/r,
    X_i=C_i n² m_i/(r² T).

If β_n→β∈[0,∞], let a∈(0,1] be the unique solution of −log a−1+a=β when β<∞. Set a=0 at infinity. Then

    2a−a² ≤ liminf X_i ≤ limsup X_i ≤ 1.

Both endpoints are attained along sequences for each β and each i separately. In particular the minimum has a universal leading constant when log L=o(r). If the ratio tends to a positive constant, sequences having that same ratio have genuinely different leading constants. At β=∞ this normalized lower endpoint is zero. The strip draft gives more information at this smaller scale.

## 2. The rational prices

Over n>q>3n/4, put d=n−q, γ₁(q)=1 and γ₂(q)=1/2 on odd q and 1 on even q. Write R_q=(2n/q)Σ_{d≤F<n,(F,q)=1} d/F. In each case let M_i be the sum of the r smallest γ_i(q)R_q. Then

    n² m_i=(1+o(1)) M_i.

For i=2 this is [minimum §6](minimum.md). For i=1 the same comparison follows from §§1–5 there with g=1, u=r. The lower applies to pure deletions. For the upper, simply delete the r minimizing labels. They are in the upper quarter so E_q=R_q, and the quadratic error is o(M₁). This equivalent suffices even if X_i→0.

For fixed i let S be all primes for i=1 and just the odd primes for i=2. Then

    1/(γ_i(q)ℓ(q)) = h_d exp(t_d),
    h_d=i ∏_{p∈S, p≤d, p|q} p/(p−1),        t_d=Σ_{p∈S, p>d, p|q} log(p/(p−1)).

Define z_d=C_i γ_i(q) R_q exp(t_d)/(2rT). The scaled minimum C_i M_i/(r²T) is twice the mean of the r smallest z_d exp(−t_d).

## 3. Distribution before the large primes

For every fixed x>0,

    (1/r) #{d<n/4 : z_d≤x} → x.                                     (A)

All d are positive integers. To see the tail, draft (3) applied to a single deletion gives R_q≫dℓ(q) log(en/d). If d≥r, the draft's ratio comparison in Step 5 gives z_d≫√(d/r)/h_d. The shell estimate Σ_{B≤d<2B} h_d⁴≪B holds by the same positive divisor expansion there, allowing the factor i⁴≤16. Hence a shell starting at B≥Mr with M≥1 contributes O_x(r²/B) labels to (A). Doubling B sums to O_x(r/M).

Fix M and take d≤Mr. Draft Step 7 implies

    z_d=C_i d/(r h_d)+o_M(1)

uniformly, since d log(n/d)/(rT)=d/r+O_M(1/T), by boundedness of y log y on (0,M]. To count, first freeze a prime cutoff P≥2 and let Y_P(q)=i∏_{p∈S,p≤P,p|q} p/(p−1). Apart from d<P we have h_d≥Y_P. Over d≤Mr, d≥P, the sum of log(h_d/Y_P) is O(Mr/P), since each P<p≤Mr divides at most Mr/p+1≤2Mr/p values of n−d and log(p/(p−1))≤2/p.

The residues of q=n−d are periodic modulo the product of the relevant primes up to P. Consequently the count with C_i d/(rY_P(q))≤x over d≤Mr, divided by r, converges to E min(M,xY_P/C_i) for the uniform residues. Indeed each residue class restricts d to an initial interval, with at most one rounding error, uniformly over n. The mean of Y_P is i∏_{p∈S,p≤P}(1+1/(p(p−1)))→C_i and its second moment is bounded by the convergent product with factors 1+((p/(p−1))²−1)/p times i².

More explicitly, for any fixed η>0, the true count divided by r at x lies between the truncated counts at x−η and exp(η)(x+η), up to o(1)+O(M/(Pη)) error, taking 0<η<x. The lower expectation differs from (x−η)E Y_P/C_i by O_x(1/M) by the second moment. For the upper use min(M,y)≤y and add the tail. Let P, then M tend to infinity, and finally η to zero. This proves (A).

It follows that the r smallest z_d have empirical distribution tending to uniform on [0,1]. Their maximum tends to one by testing (A) just above and below one. In particular the average of each continuous function on [0,2] over these r entries tends to its integral on [0,1]. Since exp(−t_d)≤1 this proves the upper bound one for limsup.

## 4. Total logarithmic budget and sharp lower bound

For any r distinct d, no prime contributes to two t_d, by the large-prime observation in draft Step 5. Applying the reciprocal totient bound to the product of the corresponding q gives

    Σ t_d ≤ log(L+log r)+O(1).

For β_n→β finite, this is at most βr+o(r), since log(1+(log r)/L)=o(r). For z≥0 and t≥0,

    z exp(−t)+a t ≥ f_a(z),     f_a(z)=z for z≤a,    f_a(z)=a(1+log(z/a)) for z>a.

This follows by minimizing in t. The function f_a is increasing. Apply this to the r actual minimizing labels, then lower bound the f_a sum by its sum over the r smallest z. By Step 3 the limit inferior of the mean actual discounted price is at least

    ∫₀¹ f_a(y)dy − aβ = ∫₀¹ min(y,a)dy = a−a²/2,

since ∫_a¹ log(y/a)dy=−log a−1+a. Multiply by two. At β=∞ nonnegativity suffices.

## 5. Upper endpoint

Take n=∏_{p≤X}p with X→∞. Here log n=O(X), since every prime in (m,2m] divides the central binomial coefficient at m, bounded by 4^m. Summing consecutive dyadic intervals gives the estimate. A prime p≤X dividing n−d also divides d, so each t_d is ≤2 log n/(X log X)=o(1) uniformly. This and (A) give the upper endpoint. To obtain β∈(0,∞) take r asymptotic to (log L)/β. At β=0 take r asymptotic to (log L)² and at infinity take r asymptotic to √(log L).

## 6. Lower endpoint

At β=0 use Step 5. At β=∞ use the balanced construction of draft Step 6 with r→∞ and log log X growing faster than r, deleting the top r. At i=2 the optional odd insertions preserve the upper bound and give the required size. The normalized prices tend to zero since L^(1/r)→∞.

For 0<β<∞ choose r→∞ and integers X with log log X∼βr. Put Y=r². Before choosing n, form

    z'_d = C_i d /(r h'_d),    h'_d=i ∏_{p∈S,p|d} p/(p−1),     1≤d≤Y.

The r smallest z'_d again converge in empirical distribution to uniform on [0,1] with maximum tending to one. The proof of (A) applies directly. In each shell h'_d obeys the same fourth moment bound by counting d divisible by squarefree products. In the periodic argument use d instead of n−d. For every fixed M the range d≤Mr is present eventually. Choose these r indices.

Force n≡0 mod p for every p≤Y. The chosen h_d will then be exactly h'_d. Give each chosen index target b_d=max(0,log(z'_d/a)). Its mean tends to β, interpreting the function at zero as zero. Each prime Y<p≤X can be assigned to one selected d by requiring n≡d mod p. Its weight log(p/(p−1)) is O(1/Y). The total available weight is

    log log X − log log Y + O(1) = βr+o(r)

by the two-sided Euler product bound in draft Step 5. Process indices in order and assign successive primes until their accumulated weight reaches their target, or the supply ends. The sum of overshoots is O(r/Y), so total unmet target is o(r). For any unused primes through X impose n≡0 mod p.

Choose the CRT solution in [2^X,2^X+∏_{p≤X}p). Step 5 gives log n of order X and hence β_n→β. For the selected d≤r² we have z_d=(1+o(1)) z'_d uniformly by the harmonic estimate and log r=o(log n). Each t_d is at least its assigned weight. The function exp(−t) is 1-Lipschitz for t≥0 and the z'_d selected are bounded. Thus the mean of the actual discounted prices on these r labels is at most

    mean z'_d exp(−b_d)+o(1) = mean min(z'_d,a)+o(1) → a−a²/2.

Step 4 proves equality in the limit, as required.

The accompanying finite checks of the sprint (transition.py, not copied here) verify truncated periodic means, multiplicative-budget lower certificates by integer powers, selected lists against the native oracle, and small CRT assignments. These do not certify asymptotic passage to the limit.

## 7. Relative precision at the lower endpoint when β_n→∞

In this case a sharper statement is

    liminf X_i L^(1/r) ≥ 2/e,

with equality attainable. This uses r→∞. The matching Euler-product partition with equal weights on each label would lose the information about the distribution of basic prices.

For 0<x<1 one has #{d:z_d≤x}≪rx, and likewise for z' in Step 6. For d≥r sum the fourth-moment shell bound in Step 3, retaining the factor x⁴, to obtain O(rx⁴). For d≤r use z_d≫d/(r h_d), since log(en/d)≥T. Count d≤rx directly. From B=max(1,rx) upward, each doubled shell contributes O((rx)⁴/B³), giving O(rx) in all. This proves uniform integrability of negative logarithms on the r selected entries, since the probability of a value below exp(−t) is O(exp(−t)). With (A), the mean log z on the r smallest entries is therefore −1+o(1). The same holds for z'.

Apply AM–GM to the actual minimizing r labels. Their mean log z is at least the preceding minimum, while their mean t is at most β_n+o(1) by Step 4. Thus the mean discounted price is at least exp(−1−β_n+o(1)).

For attainment repeat Step 6 with log log X growing faster than r. Let S be the total available logarithmic weight from primes Y<p≤X. Then S/r=β_n+o(1) for every possible CRT solution in the final interval since log n is of order X and log log Y=o(r). Before constructing n, take a positive threshold b satisfying Σ log⁺(z'_d/b)=S−1 on the chosen r entries. This exists by continuity, and b→0 because the selected entries are bounded. Uniform integrability gives mean log⁺(b/z'_d)=o(1). Hence log b=−1−β_n+o(1) by the defining equation. Assign primes up to each target as before. Every target is reached because total overshoot is O(r/Y)<1 eventually. The uniform multiplicative approximation z_d=(1+o(1)) z'_d now bounds the actual mean by (1+o(1))b. This gives equality along the sequence.

## 8. Fixed r and repeated small primes

Now keep r≥1 fixed. The same minimum problems have a different exact lower envelope. Use the same i and S, and put

    P_i(n)=∏_{p∈S,p≤log n} p/(p−1).

For distinct positive distances D'={d₁,…,d_r}, write m_p for the largest number of these distances in a common residue class modulo p. Define

    B_i(r)= min_{D'} (∏ d_j) ∏_{p∈S}(1−1/p)^(m_p−1).

Only primes dividing a difference matter. This minimum is a finite computation. For each p pick a largest class and charge the m_p−1 factors to all members of that class except the smallest. Every charged d is greater than p. Since ∏_{p≤d} p/(p−1)≤2√d, the objective is at least √(∏ d_j)/2^r. The elementary bound follows by including 2 and every odd integer 3 through d, using (2j−1)((2j+1)/(2j))²≤2j+1. The test distances 1 through r give at most r!, hence it suffices to use d_j≤(2^r r!)².

The exact statement is

    liminf_{n→∞} [i n² m_i P_i(n)^(1/r)/(2r log n)] = B_i(r)^(1/r).

In particular B₁(2)=3/2 at {1,3}, whereas B₂(2)=2 at {1,2}. For the two-distance calculation, write the distances as b,b+h. The objective is at least b(b+h)φ(h)/h. This exceeds two for b≥2 or h≥3. For b=1 and h=1,2 direct evaluation gives the stated minima. Consecutive top deletions therefore need not optimize the lower envelope.

## 9. Fixed-r lower bound

Step 2 still applies. Along a subsequence with bounded normalized objective, the minimizing r prices are O_r(log n). Since R_q≫dℓ(q)log(en/d) and ℓ(q)≫1/L, all chosen d are O_r(L log n). Consequently γ_i(q)R_q=(2+o(1)) d γ_i(q)ℓ(q) log n uniformly by the draft's harmonic estimate.

In the product of 1/(γ_i(q)ℓ(q)) over the chosen labels, a prime occurring on multiple denominators must occur on a single congruence class of d. Apart from the factor i^r, count its first occurrence against P_i(n), and its repeats at most m_p−1 times. Distinct primes above log n cost a logarithmic sum at most 2r/log log n, since the product of all q is ≤n^r. Thus the product of the d γ_i(q)ℓ(q) is at least (1−o(1))B_i(r)/(i^r P_i(n)). AM–GM proves the lower bound.

## 10. Fixed-r attainment

Fix minimizing distances. For p∈S through their maximum prescribe n in a largest residue class. For subsequent p∈S up to X prescribe n≡d_j mod p, choosing a j of largest current value d_j∏(1−1/p') over the primes p' already assigned to that label by congruence. Each new prime affects just its chosen label. Set n≡0 for any excluded prime through X and use the same CRT interval as Step 6.

The final values have ratio tending to one. After any fixed cutoff Y beyond all distances, each label eventually receives an update. Otherwise the maximum stays above a positive constant, so each updated value is at least half that constant, contradicting the product tending to zero by the Euler product estimate. At the last update of each label its value is at least (1−1/Y) times the final maximum. Now let Y grow.

Their product is exactly B_i(r)/∏_{p∈S,p≤X}(p/(p−1)). The denominator is (1+o(1))P_i(n), because log n is of order X and primes between fixed positive multiples of X have reciprocal sum O(1/log X) by the binomial bound in Step 5. Further prime factors can only decrease prices at the leading scale. Step 2 and the harmonic estimate complete the upper bound. The [finite test](fixed_r.py) exhausts the cutoff for r≤2. Its searches for r=3,4 are partial checks only.
