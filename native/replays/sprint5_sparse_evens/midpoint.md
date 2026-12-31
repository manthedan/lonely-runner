# Coprime midpoint descent when extra upper evens are sparse

Sprint 5 proof. The argument starts with the corrected joint midpoint condition of Step 2 and includes all needed proofs. The reciprocal-moment fact quoted from ordinary.md Step 2 is proved in blueprint.md Step 2.

**1. Statement.** Let n→∞, H=⌊9n/4⌋, V⊆[1,H] a set of integers. Let K count missed reduced b/q, n<q<2n, where a hit means ‖bv/q‖<1/n for some v∈V. A weak blocker convention gives the same rows. Write

    D = {odd y∈(3n/4,n] : y∉V},
    R = {even v∈V∩(3n/2,2n] : v∉2D}.

Assume K=o(n²), |R|=o(n). No size or doubling assumption is needed. Then D² has only o(n²) ordered coprime pairs, and |D|≤n/24+o(n). More precisely put a=24|D∩3ℤ|/n and b=12|D∖3ℤ|/n. We have

    b≤1/5+o(1),   a+√b≤1+o(1),   24|D|/n≤1−(√5−2)b+o(1).

At |D|=n/24+o(n), D differs in o(n) places from the odd multiples of three in its interval. In that case all but o(n) odd s∈(5n/8,5n/4) not divisible by three belong to V. In particular at least n/12−o(n) odd speeds are selected above n.

**2. Corrected charge.** Let y∈D, s odd and absent, (H−y)/2<s<2n−y, gcd(y,s)=1. Then q=y+s satisfies 3n/2<q<2n since q+s>H, q+y>H by 3y>H, and both integer sums exceed 9n/4. At q with numerator inverse to y the only blockers are y,s,q since these are the first positive representatives of ±y,0 and every next lift is too large. The test index recovers y as its inverse and s=q−y. If (y+s)/2∉D either the test misses or q∈R. Thus there are at most B=K+|D||R| such pairs with midpoint outside D. This includes every coprime (y,s)∈D² with midpoint outside D. It is essential here to test membership in **all** of D.

**3. Descent.** Let T count the ordered coprime pairs of D². Write Tₖ for the part with ν₂(y−s)=k≥1, and Bₖ for those among them with midpoint outside D. For large n there are no diagonal coprime pairs. The remaining pairs inject into level k−1 by (y,s)↦(y,(y+s)/2), since y is odd and the midpoint is coprime to y. Level zero is empty. Thus Tₖ≤Bₖ+Tₖ₋₁, and for every integer L≥1,

    T≤LB+|D|⌊n/2^(L+3)⌋.

Indeed ∑Bₖ≤B and the tail has s≡y mod 2^(L+1), s≠y, in an interval of length n/4. Fix L, let n tend to infinity and then let L increase. This gives T=o(n²). The same bound with B equal to the actual number of missing midpoints holds for arbitrary D in the indicated odd interval, independent of V. Thus o(n²) failures of **joint** coprime midpoint closure are equivalent to o(n²) coprime pairs. The full interval and its proper subintervals of positive relative length fail joint closure because pairs of opposite residues mod 4 have even midpoint.

**4. Conditional prime patterns.** Pass to limits of a and b. Condition the top odd interval separately on 3 dividing and 3 not dividing the label. These classes have n/24+O(1), n/12+O(1) labels. At fixed P≥5, the divisibility patterns A of the primes from 5 through P have the same limiting product law μ in both classes, with probabilities 1/p, by CRT. Pass to limits of the conditional proportions of D for each pattern, denoted f(A),g(A), respectively. Their means are a,b. For disjoint patterns A,B,

    f(A)g(B)≤1/P,     g(A)g(B)≤1/P.

Indeed in the two indicated pairings no common prime ≤P is possible. For each prime l>P dividing both labels the ambient counts per pattern are the class size times μ(pattern)/l plus O_P(1), by CRT. Multiply and sum to n. The total error is O_P(n log n) and ∑_{l>P}l⁻²≤1/P. Add T, divide by the two ambient pattern counts and take n→∞ first.

**5. Density and equality.** Let F,G consist of patterns with f,g respectively above 1/√P. Then F,G are cross-intersecting and G is intersecting including self-pairs. Their μ-masses are ≥a−1/√P,b−1/√P. Assign each prime independently to one of five boxes, probability 1/p each and otherwise unused. Each box has law μ, and at most one can belong to G, so μ(G)≤1/5. To bound the cross term, take two independent sets whose inclusion probabilities are 1−1/p. Their intersection stochastically dominates μ because (1−1/p)²≥1/p independently in each coordinate. If this intersection contains a member of G, both complements avoid F. Thus μ(G)≤(1−μ(F))². Send P→∞ for b≤1/5 and a+√b≤1. Since √b≥√5 b, the bound on a+2b follows. Equality at 1 requires b=0,a=1. This applies on every convergent subsequence.

**6. Propagation.** In Step 2 the pairs whose midpoint does belong to D inject into the T coprime pairs. Hence the whole set of tested pairs has size ≤B+T=o(n²). At equality in Step 1, fix δ>0 and an odd absent s with 3∤s and 5/8+δ<s/n<5/4−δ. Eligible y/n include the open interval

    (max(3/4,9/4−2s/n), min(1,2−s/n)).

Its length is bounded below at fixed δ wherever the trimmed range is nonempty. Among its odd multiples of three the number coprime to s is the interval length times nλ(s)/6+O(√n), by inclusion-exclusion since gcd(s,6)=1. All but o(n) of these are in D. A linear set of such s contains a linear subset with λ bounded below, by the bounded mean of 1/λ from ordinary.md Step 2. That would give Ω(n²) pairs. Let δ decrease to zero.

**7. Scope and sharpness.** The odd multiples of three attain n/24+O(1) in the abstract problem of coprime midpoint closure, vacuously. Replacing those labels by their doubles in the first grid does not give evidence for a sharp bound among full test covers. The explicit rows at n=400 and 1200 in results.txt (last two lines of the midpoint part) miss those lists. For arbitrary |R| the finite inequalities of Steps 2–3 remain valid, while the classification requires |R|=o(n). For the two candidate grids R is empty at the first and linear at the second. Neither the unrestricted |B_e|=o(n) branch nor general stability is resolved.
