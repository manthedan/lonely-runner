<!-- Sprint 9 (27 December 2026) source file chair/mid/kernel.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Averaging a translated prime grid at its exact mean cost

New chair lemma, 27 December 2026. Research draft for review. This is a pointwise statement about **arbitrary offsets**, independent of any distribution of runner speeds.

1. For a prime p define

       Dₚ(x) = (n/p) 1{there is j∈ℤ, p∤j, |p x−j|≤p/n}.

   Given 0<b<1/4 and η>0 there is a constant 0<a<b such that for every sufficiently large n the law on primes a n<p≤b n proportional to (log p)/p satisfies

       sup_{x∈ℝ}  E Dₚ(x) ≤ 2+η.                                        (K)

   Constants may depend on b,η. In particular the lower endpoint a is fixed before n. When ‖x‖≥1/n, the probability of a **strict** hit after adding a uniform multiple of 1/p is at most Dₚ(x)/n. Indeed the untranslated residue is already safe and at most one of the p translates hits. With the strict hit in the indicator, its integral over x is 2(1−1/p). Thus the uniform constant 2 is optimal in the limit. Without the exclusion p∤j the asserted estimate with the displayed weak inequality would fail at zero and at x=1/n for 2+η<1/b, since the cost would be at least 1/b.

2. **Primary input.** I use [Ben Green, *Roth's theorem in the primes*, arXiv:math/0302311v3, 7 September 2004, Proposition 4.2, p. 7](https://arxiv.org/pdf/math/0302311v3#page=7) and [Lemma 4.9, (4.18), p. 12, with the normalization on p. 3](https://arxiv.org/pdf/math/0302311v3#page=12). I checked those statements directly. They supply a prime sum on reduced residue classes through any fixed logarithmic power of the cutoff, and a bound on the normalized prime exponential sum for |θ−a/q|≤q⁻². Use m=1 and residue 0 in the latter. The exponent A in §4 can be taken as a large fixed constant by choosing the restriction exponent close enough to 2. For partial sums whose continuous integral starts at zero, start the prime interval at 1 and allow an O(1) error per class. The paper does not state (K). The related pinned prime approximation uses the same two classical estimates in Steps 9–10 for a different averaging problem.

3. **Two types of offset.** Fix Z>0 and put a=b exp(−Z). For any sequence x=xₙ we can pass to a subsequence falling in one of two cases.

   * For every fixed integer d≥1 one has n‖d xₙ‖→∞.
   * After changing the real representative, xₙ=r/h+λₙ/n with (r,h)=1, h fixed, λₙ→λ real. Include h=1.

   For the second case it suffices that n‖dxₙ‖ stay bounded on some subsequence for one d. In either case the weights have total Z+o(1) by the prime sum with modulus one.

4. In the first case the joint variables (p/n,p xₙ mod 1) converge with these unnormalized weights to du/u times uniform circle measure on a<u≤b. Indeed test any nonzero fixed integer frequency l in the second variable. Write θ=l xₙ and approximate by a reduced c/q using Dirichlet with q≤⌊n/(log n)^40⌋ and |θ−c/q|≤1/(q⌊n/(log n)^40⌋)≤1/q². If q>(log n)^40 the stated bound in Green gives cancellation on every fixed initial interval p≤t n, a≤t≤b, since the normalized estimate is

       O((log n)^10 (q^(−1/2)+n^(−1/5)+(q/n)^(1/2))) = o(1).

   One may translate θ by an integer to make c positive. For q≤(log n)^40, split the sum weighted by log p by residues modulo q. The primes dividing q cost o(n). Proposition 4.2 and partial summation give

       (μ(q)/φ(q)) ∫₀^{tn} exp(2πi(θ−c/q)y) dy + o(n).

   The factor follows by inclusion-exclusion on the residues, since c is a unit. The total error is still o(n) after the fixed powers of log n for the number of classes and phase variation. Either q tends to infinity or one passes to bounded q, when n|θ−c/q|→∞. Both yield o(n). Approximation in the first coordinate and trigonometric approximation in the second give the claimed convergence, since a>0 is fixed. Dropping the exclusion in Dₚ, the remaining event ‖p xₙ‖≤u has limit boundary mass zero. Its weighted contribution to the unnormalized expectation is at most ∫ₐᵇ 2u du/u²=2Z in the limit.

5. In the second case use the same prime sum with fixed modulus h. The limiting unnormalized expectation is

       I = (1/φ(h)) Σ_{k≠0, (k,h)=1} ∫ₐᵇ 1{|k/h+λ u|≤u} du/u² .

   Indeed k=p r−hj is bounded for fixed h,λ. For h>1 the classes of p r are uniform on units and k=0 is impossible. For h=1 remove k=0 by the exclusion in Step 1. No other bounded k can be divisible by p eventually. Boundaries of the remaining intervals have zero length because k≠0. All limits here precede any increase of Z.

6. **Uniform treatment of all resonances.** When h>exp(4Z), at a given u the integer interval for k has length 2hu. Inclusion-exclusion gives its unit count as 2u φ(h)+O(τ(h)), where τ counts divisors. We have τ(h)≪h^(1/8) by bounding e+1 by p^(e/8) on all sufficiently large primes and using a constant for each remaining prime. Also h/φ(h)≤τ(h). Thus I≤2Z+O(1/(a h^(3/4)))=2Z+o_b(1).

7. For h≤exp(4Z), set y=1/u and z=k y/h. Splitting by the sign of z gives the exact integral

       I = ∫_{−λ−1}^{−λ+1} (h/φ(h))
              Σ_{a h |z|≤j≤b h |z|, j≥1, (j,h)=1} 1/j dz.

   The value at z=0 is immaterial. The ratio of the two endpoints in each nonempty positive sum is exp Z. Uniformly in X>0 we claim

       (h/φ(h)) Σ_{X≤j≤exp(Z)X, j≥1, (j,h)=1} 1/j ≤ Z+o(Z).

   Let R be a positive integer with all prime factors dividing h, assigning mass (φ(h)/h)/R to each such R. The geometric series give total one and E log R=Σ_{p|h} log p/(p−1)=O(1+log²(2+Z)). For p≤2+Z bound by the sum over all integers and above it use log h≤4Z. Thus R≤exp(√Z) carries 1−o(1) of the mass. Multiply the unnormalized sum over j by the sum of 1/R over this truncated range. The products jR are distinct by unique factorization. Their reciprocal sum is ≤1+Z+√Z by interval comparison. Dividing proves the claim, including h=1.

8. Consequently I≤2Z+o_b(Z) uniformly in h and λ. Choose Z sufficiently large depending on b,η alone. If (K) failed for arbitrarily large n, take the offending sequence and apply Step 3 at this fixed Z. Both alternatives now give a strict upper bound below 2+η after normalization, a contradiction. There is no dependence of the prime law on x. This order of limits is important when many integer speeds and an arbitrary offset are chosen together.
