# A per-n minimum via a finite allocation of primes

Sprint 5 proof, based on the [strip proof](strips.md), Steps 1–7. The prime allocation and its error analysis below are additional proposals.

## 1. Prices and objective

Let n tend to infinity. Use the proof's integer g≥1, grid g[1,n−1], holes D, count r=o(n), outsiders W, s=|W|, and measure p. Assume |V|≤n−1 and **exactly** u≥1 unpaired holes. Thus s≤r and at most u outsiders have nonintegral ratios to g. Indeed one integral outsider per paired hole is reserved injectively, because kq lies strictly between (k−1/2)n and kn.

For q>3n/4, q<n, d=n−q put

    R_q = (2n/q) Σ_{d≤F<n, gcd(F,q)=1} d/F.

Choose u distinct such q and, for each, a set P_q of primes dividing g but not q, with Σ|P_q|≤u. Write γ_q=∏_{p∈P_q}(1−1/p). Minimize Σ γ_q R_q, calling the result M=M(n,g,u). This is a rational finite calculation. With a prescribed number of primes the smallest eligible ones minimize each price. A table indexed by number of chosen q and total primes used suffices. Primes may be reused at distinct q.

**Claim.** Uniformly in g, r, u under these hypotheses,

    (1−o(1)) M − 12us  ≤ n²p.

There exists a list of size n−1, height below 2gn, with those parameters and n²p ≤ M + 3r². Thus whenever r²=o(M) this determines the asymptotic minimum for each n. The lower bound does not require a height restriction.

Write T=log(en/u), L=log(e+log n), A_q=d ℓ(q) log(en/d). By draft (3) with no outsiders and a single top deletion, R_q ≫ A_q. Direct integral comparison gives R_q ≤ (2n/q)(d log(n/d)+1) ≤ 3d log(en/d). Thus

    u² T / L^(1/u) ≪ M ≤ 3u² T.

For the lower inequality use (4), AM–GM and ∏γ_q≥2^(−u). For the upper choose d≤u and no primes. In particular r=u gives an asymptotic equivalent, since T/L^(1/u)→∞ uniformly. For u≥1 and r=o(n), the mixed lower bound in THM_S5_MIXED_GRID_MINIMUM also gives a two-sided estimate of order M+r², using THM_QUADRATIC_ISOLATION.

## 2. Realizing any assignment

Delete the chosen u labels gq. Also delete r−u more gq among the top r indices, and insert 2gq for these additional holes. For each assigned (q,p) insert gq/p. These positive integers are genuine outsiders and are distinct by uniqueness of the reduced fraction q/p. Fill to s=r with g(n+j), starting at j=0. For 4r<n the fillers cannot be partners. Every doubler has multiplier 2 and cannot pair a second hole by injectivity. All u original holes remain unpaired.

At a chosen q, the event p|U forces Z_q≥p. Hence E_q≤γ_q R_q by independence of the eligible prime residues. For each doubler, only d≤F<2d contributes, with d/F−1/2≤1/2. Hence E_q≤(4/3)d. The paired total is at most (2/3)r(r+1). Draft (1) gives the advertised upper bound.

## 3. One principal charge per outsider

For each unpaired q and each w∈W with w/g=a/b reduced and b>1, consider only incidences q|a, writing a=lq. Then b is coprime to q. A zero obstruction requires b|U and x≤b/l. Set j=⌊ld/n⌋. For a fixed w the relation ld=ln−a gives a different nonnegative integer j at each incident q.

When j=0 assign any prime dividing b to P_q, removing repetitions. This uses at most u assignments globally. The fraction γ_q of lifts avoiding them is exact. Define

    B_q = Σ_{1≤j<b} (1+log(b/j))/b

over the other incident w. Then Σ B_q≤2u, because for each b the sum of log(b/j) over 1≤j<b is at most ∫₀ᵇ log(b/t)dt=b. Also Σ H_q≤2u by draft Step 4.

For q>3n/4 consider only lifts avoiding P_q and only x>2d/n. Every integral zero obstruction is then absent by nonpairing. Cutting away shorter x costs at most 4dℓ(q) in E_q. Incidences with j≥b have b/l≤d/n, hence cost nothing further. Each remaining incidence costs at most

    (2n/q)(1/b) Σ_{d≤F<n, gcd(F,q)=1} min(d/F,b/l).

This uses the unconditional fraction 1/b, so no independence from the other cuts is needed. The summand is at most one and decreasing. Its unrestricted sum is at most the integral on (0,n), which is d(1+log(bn/(ld))) ≤ d(1+log(b/j)). Alternatively, integration of its level sets on [d,n) and the elementary coprime discrepancy give a bound of ℓ(q) times that integral plus 2^ω(q). Consequently

    E_q ≥ γ_q R_q − 4dℓ(q) − (2n/q) B_q min(d, dℓ(q)+2^ω(q)).   (*)

## 4. Retaining the main term uniformly

Set δ=(u/n)^(1/4), K=√(log T). Both δ→0 and K→∞. Discard unpaired holes with |P_q|+B_q+H_q>K. There are at most 5u/K. On every remaining hole γ_q≥1/(K+1) by telescoping with the ith prime at least i+1.

For remaining d<δn, (*) gives E_q≥(1−o(1))γ_q R_q uniformly. In detail, if d<n^(2/3), divide the error by γ_q R_q≫dℓ(q)log(en/d)/(K+1). The ratio is O((K+1)² L/log n)=o(1). Otherwise 2^ω(q)≤2√n=o(dℓ(q)) and the ratio is O((K+1)²/T)=o(1), since log(en/d)≥T/4.

For remaining d≥δn, keep the price E_q to pay for a substitution whenever E_q≥3uT. If E_q<3uT, draft (3) implies ℓ(q)≪exp(2K)uT/(δn). The number k of these last holes is bounded by

    k ≪ exp(4K)u² T²/(δ² n).

Indeed Σ_{q<n} ℓ(q)^(−2) ≪ n by expanding over squarefree divisors with coefficients ∏_{p|m}((1−1/p)^(−2)−1) and counting multiples by n/m. The resulting Euler product converges.

## 5. Completing the comparison

Keep the assigned primes on the remaining near-top holes d<δn. Replace all other unpaired holes by distinct unused d≤u with no primes, at cost at most 3uT each. There are enough places since only u labels are needed in total. The large E_q in Step 4 pay their replacements. The unpaid cost for k exceptions is O(exp(4K)u² T³√(u/n))=o(u²). The initial discarded holes cost O(u² T/K), which is o(M). Indeed if there is any such hole then 5u≥K. For u≤√n this implies log L/u=O(log L/√(log log n))=o(1). For u>√n the same limit holds directly. Thus L^(1/u)→1 whenever any initial discard occurs.

This produces a feasible allocation with M≤(1+o(1))Σ_{unpaired q} E_q + o(M). Applying the lower side of (1) just to those u holes proves the claim.

## 6. The doubled grid at height ⌊9n/4⌋

For a prime power g=p^a the sole available prime can be assigned at every eligible hole. Thus M is the sum of the u smallest R_q times (1−1/p) when p∤q, and R_q otherwise, sorting **after** multiplication. For g=1 there is no multiplier. At g=2, height ⌊9n/4⌋, necessarily u=r. The construction fits this height for 8r≤n. There is a stronger error estimate

    M(n,2,r) − (12+o(1))r² ≤ n² inf p ≤ M(n,2,r)+2r(r−1),

where the infimum ranges over |V|≤n−1 with exactly r omissions from 2[1,n−1]. The same bounds hold imposing |V|=n−1.

Indeed above 3n/4 the cheapest possible E_q equals R_q for even q and R_q/2 for odd q, since only v=q can clip a lift and only if q is odd. Below or at 3n/4, discard every even lift when q is odd. The other lifts avoid every nonintegral zero, and (3)'s proof gives E_q≫dℓ(q)≫nℓ(q) since d≥n/4. Repeat Step 4 with δ=1/4 and no K loss. At most O(r²T²/n) of these holes cost less than 3rT, so their replacement costs O(r³T³/n)=o(r²). Equation (1) finishes the bound.

A finite version for every n uses the price e_q=(1 if q even else 1/2) times (2n/q)Σ(d/F−z)_+ on the same coprime range, with z=1/2 if 4q≤⌊9n/4⌋ and z=0 otherwise. It equals E_q when all labels through the height except 2q are selected, hence is a lower bound via monotonicity. For q odd, one lift is killed by v=q. For each remaining lift U is odd, and the smallest admissible zero multiple is 4q, if present. Summing the r smallest e_q over all indices and subtracting 12rs gives a finite lower bound on n²p.
