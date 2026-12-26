# Ordinary fractions force a change in residue densities across the speed range

Sprint at 453570f1. This proof uses ordinary fractions only. The key is to average a reflection over residues h with 2h−q avoiding the small odd primes. This choice makes the averaging operator a product of explicit finite matrices.

**Step 1 [claim].** Put C=9/4. There are constants η>0, integers D,N, such that if n≥N, V⊆[1,Cn] is integral, |V|≤(1+η)n and at most ηn² indexed ordinary tests miss, then for some 1≤d≤D, residue b mod d and interval I⊆(0,C),
    | #{v∈V : v/n∈I, v≡b mod d} − (|I|/C) #{v∈V : v≡b mod d} | ≥ ηn.          (1)
The tests are reduced 0≤a<q with q/n∈(3/4,1)∪(19/10,2), and a hit means ‖av/q‖<1/n for some v∈V.
In particular even arbitrary periodic patterns with a sublinear period, changed at o(n) positions over the full window, miss Ω(n²) tests when |V|≤n+o(n). The period can have any prime factors.

**Step 2 [compactness].** If (1) fails, take D=N=i, η=1/i, and failures as i→∞. Pass to a subsequence with all full-window densities in fixed residue classes converging, normalized by dividing by the number of available positions. Then in every fixed positive-length subinterval the limiting densities in each such class are the same as over the full window. In fact the only subintervals used below are (3/4,1), (3/2,2), J=(4/5,6/5), and (2−s,2) for arbitrarily small fixed s>0. Let e_j be the density in the class ν₂(v)=j, put u=e₀, and write
    m=Σ_{j≥0} 2^{−j−1}e_j=lim |V|/(Cn) ≤ 4/9.
The tails are bounded by counting multiples of powers of two.

**Step 3 [doubling].** For q in the lower band only q,2q can hit. Thus q or 2q is present off o(n) orders. Indeed failure costs φ(q) indices and Σ_{q≤n} q/φ(q)≤n∏_p(1+1/(p(p−1)))=O(n) by divisor expansion. Since q>3n/4 the reciprocal totients sum to O(1) over that band, so Cauchy–Schwarz applies. On the class ν₂(q)=j, doubling is a bijection onto the class j+1 in twice this interval. Hence e_j+e_{j+1}≥1. The same inequality holds between the densities on any refinement by q≡c mod 3 and its doubled class 2c. In particular
    m = u/2 + e₁/6 + (1/3)Σ_{j≥1}2^{−j−1}(e_j+e_{j+1}) ≥ 1/3+u/3.
Therefore u≤1/3. At u=1/3 equality forces e₁=1−u and the three mod-3 inequalities for j=0 are equalities.

**Step 4 [odd input distribution].** For an integer P≥3 write M=∏_{3≤p≤P}p over primes, θ=φ(M)/M. On the product of uniform independent residues mod odd primes let a_P(x) be the limiting occupancy of odd labels congruent to x mod M. Its mean is u. The functions are consistent under averaging away later coordinates. They converge in L² to a function a∈[0,1] because the increments are orthogonal and the norms bounded.
Define T_P a_P(z) as the average of a_P(x) over x with gcd(x−z,M)=1. At each coordinate this averages all residues except the given one. These operators are contractions, preserve the mean and agree on earlier functions. Thus T_P a_P converges in L² to Ta.

**Step 5 [upper reflection].** We claim, for every fixed j≥1,
    e_j ≥ Pr(Ta < 1/2).                                                   (2)
Fix τ>0 small and take 0<s<min(1/10,τ|J|/4). At an absent q with q/n∈(2−s,2), ν₂(q)=j, take odd h∈nJ with gcd(2h−q,M)=1. There are θ|J|n/2+O_P(1) such h. For gcd(h,q)=1 at the ordinary numerator h⁻¹ mod q, the only possible hits are q,h,q−h, since q+h and 2q−h exceed Cn. Distinct h give distinct numerators.
With z=q/2 mod M the number of selected h is (θ|J|n/2) T_P a_P(z)+o_P(n) uniformly in q. The reflected labels q−h are odd and satisfy the identical sieve. Their interval is a translate of nJ by q−2n. The count selected there is at most the same expression plus θsn/2+O_P(1), by bounding the additional strip by all eligible odd labels.

**Step 6 [tail].** If T_P a_P(z)<1/2−τ the two counts leave ≫τθn choices without a hit for large n at fixed P. Across all q, the h not coprime to q that passed the sieve cost O(n²/P) pairs, since a common prime must exceed P and the pairs of its multiples cost O(n²/p²). Other failures cost o(n²) by hypothesis. Hence the number of absent q of this type is at most O(n/(τθP))+o_{P,τ}(n), with absolute leading constant.
For fixed j, q/2 mod M is uniform among such orders before imposing absence, by the Chinese remainder theorem. Divide by the population sn/2^{j+1}+O(1), let n→∞, then P→∞. We have θ≥1/√P by 1−1/l≥√((l−2)/l) for odd l≥3 and telescoping. L² convergence implies e_j≥Pr(Ta<1/2−2τ). Send τ↓0. The argument also works restricted to q≡b mod 3, giving (2) conditional on 2z≡b mod 3 for that refined e_j.

**Step 7 [variance].** Write v=Var(Ta). On a mean-zero function in a single coordinate p the operator is multiplication by −1/(p−1). In an orthogonal tensor basis the multipliers multiply. The only nonconstant space with absolute multiplier above 1/4 is the mean-zero space at 3 alone, with multiplier −1/2. Thus
    v ≤ (1/16)Var(a)+(3/16)Var(a₃) ≤ (u+5u²)/16 = B.
Indeed Var(a)≤u(1−u) and the three nonnegative values of a₃ sum to 3u, giving Var(a₃)≤2u². Apply the finite calculation first and pass to L² limits. Equality in the latter variance bound for u=1/3 forces one value 1 and two zero. Since 0≤a≤1, a is then the indicator of a single mod-3 class.

**Step 8 [contradiction below equality].** With A=(1/2−u)², (2) gives e_j≥β=A/(A+B) for every j≥1 by one-sided Chebyshev. Indeed for a centered variable of variance v and threshold d>0 apply Markov to its square after adding v/d, giving upper tail ≤v/(v+d²). Also e_j≥1−2u by the first moment.
For 0≤u≤1/6, summing e₁≥1−u and e_j≥1−2u for j≥2 gives m≥1/2−u/4>4/9. For 1/6≤u≤1/3, group j=2,3 then 4,5 and so on. Each pair gives 2e_j+e_{j+1}≥1+β. Therefore
    m ≥ u/2+(1−u)/4+(1+β)/12 = 1/3+u/4+β/12.
Now A−(4/3−3u)(A+B)=(3u−1)(63u²−36u+4)/48. The quadratic is negative at both ends and convex, hence negative throughout. Thus β>4/3−3u for u<1/3 in this interval and m>4/9, impossible.

**Step 9 [endpoint].** At u=1/3 we must have v=B, since otherwise using v in place of B strictly improves Step 8's lower bound above 4/9. By Step 7 the odd profile is the indicator of one class c mod 3. Hence Ta(z)=0 for z≡c mod 3. By the refined (2), all even orders with ν₂(q)=1 and q≡2c mod 3 have limiting density one. But Step 3 forces this density to be zero since the corresponding odd class is full. This proves (1).

**Step 10 [consequence and checks].** If the length-⌊Cn⌋ membership word consists of repetitions of a word of length l, with a clipped final copy, its intersection with a fixed residue class mod d has period lcm(l,d)≤ld. The discrepancy in (1) is O(ld+1) before edits. Thus for some absolute c>0, even after cn edits a period shorter than cn is impossible under the hypotheses. In particular a hypothetical large counterexample to the finite test has this property. No comparable assertion about lists of period proportional to n follows.
Run `python3 -OB native/replays/sprint_stationary/verify.py` from the project root for the exact row identities, the averaging and variance bounds on all 32,808 binary masks at moduli 3,5,15, and the scalar algebra. No optimizer or external theorem is needed for this argument.
