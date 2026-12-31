<!-- Sprint 9 (27 December 2026) source file round10/prime/rough.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# A rough integer for the first multiplier

27 December 2026, phase 10. A variant for the scalar marker proof, independent of prime exponential sums, progressions of primes or short prime intervals. The second modulus is still prime. The resonance integral is adapted from Kernel §§3–8, whose prime version I am not invoking in this variant. The upper bound on stationary multiplicities below is for a fixed power of the logarithm in the individual log heights. It would not by itself replace the prime argument at all the larger heights in the sprint.

## The elementary estimates

1. Write L=log n. Take either Y=L^E for fixed E>0, or Y=exp((log L)²) and W the product of primes up to Y. Call a positive integer k rough if (k,W)=1. Put δ=φ(W)/W. We have δ≫Y^(−1/2) by retaining the factor at 2 and replacing the rest by the product over all odd integers 3 through Y. Indeed log(1−1/m)=−1/m+O(1/m²), and the odd harmonic sum here is at most (log Y)/2+O(1).

   The sum θ(X) of the logs of the primes ≤X is ≤4X log 2. At dyadic endpoints sum the bounds from divisibility of the central binomial by the primes in each upper half and round X up. Also θ(X)≥(log 2−o(1))X. For m=⌊X/2⌋, the central binomial is at least 4^m/(2m+1) and its prime valuation at each level gains at most one by the factorial formula. Prime powers of exponent ≥2 contribute at most O(√X log² X) in log. In particular [X/16,X] contains ≫X/log X primes for all large X.

2. **An elementary truncation.** Put r=⌈100 log Y⌉ and D=Y^r=n^o(1). Up to any fixed multiple of n, the indicator of rough k differs in total absolute sum by O(nY^(−30)) from

       ∑_{d|W, ω(d)≤r, d|k} μ(d).

   Here ω counts prime factors without repetition and μ(d)=(−1)^ω(d) on these squarefree integers. If m primes divide both k and W the pointwise error is zero for m≤r and binomial(m−1,r) otherwise, by the alternating partial binomial sum. Bound by binomial(m,r+1) and sum multiples. The total reciprocal sum at level j is at most (log Y)^j/j! by the harmonic bound. The resulting tail for j>r is O(Y^(−30)) using j!≥(j/e)^j by log integration. In particular on any fixed nondegenerate proportional interval the count is δ times its length plus o(nδ), since there are ≤D truncated divisors. For any fixed h the rough k in such intervals are asymptotically uniform on the units modulo h. Indeed eventually h has no prime factors above Y. For a unit residue the truncated sum uses just (d,h)=1, contributing length times

       (1/h) ∏_{ℓ≤Y prime, ℓ∤h}(1−1/ℓ) = δ/φ(h)

   up to the same tail and O(D) counting error. These assertions also give the joint limit of k/n and the residues, by subdividing the interval.

3. **Varying phase.** If n‖l x_n‖→∞ for every fixed integer l≥1 then k x_n modulo one on the rough integers in any fixed nondegenerate proportional interval tends to uniform circle measure independently of k/n. Here is a proof to keep track of moduli growing with n. Test e(kα), e(t)=exp(2πit), α=l x_n with l nonzero and fixed. Approximate α by a reduced a/q, q≤F=⌊n/D⁴⌋ and |α−a/q|≤1/(qF), by comparing F+1 multiples in F bins. Work with the truncated indicator of §2. When q>D² every d in the sum has ‖dα‖≥1/(2q), so the geometric sums over multiples cost O(Dq)=o(nδ).

   If q≤D² and q∤d, the same sums with a/q in place of α cost O(q). Summation by parts for the remaining factor multiplies by O(1+D⁴/q). When q|d, writing β=α−a/q, the sum equals (1/d) times the integral of e(βt) over the test interval up to error O(1+D⁴/q), by variation. All these errors total O(D⁵+D³)=o(nδ). The coefficient of the integral is zero unless q|W. In that case extending the truncated coefficient by the reciprocal tail of §2 gives

       ∑_{d|W, q|d} μ(d)/d = (−1)^ω(q) δ/φ(q).

   Thus q→∞ costs o(nδ), since φ(q)→∞ by its product formula. For bounded q one has n|β|→∞ by assumption, so the integral is o(n). This subsequence dichotomy proves the asserted cancellation. The real indicator was replaced only once, before introducing phases of large variation. Trigonometric approximation and subdivision give the joint limit, including interval tests with null limiting boundary.

4. **A bounded resonance average.** Set N=m n, with m≥2 an arbitrary fixed integer. Take 0<b<1/4, and Z a sufficiently large positive integer multiple of log 2 depending on b. Put a=b exp(−Z). Give the rough k in [aN,bN) probability proportional to 1/k. Then, uniformly in x for all sufficiently large n,

       E [(N/k) 1{∃z∈ℤ, k∤z, |kx−z|≤k/N}] ≤ 4.                      (R)

   Here the normalization sum is δ(Z+o(1)) by §2. On a sequence escaping all fixed denominators the limit superior is ≤2 by §3 after dropping the exclusion k∤z. Otherwise pass to a subsequence and change the representative by an integer to write x=r/h+λ_n/N with (r,h)=1, h fixed and λ_n→λ real. The excluded condition removes zero from i=kr−hz when h=1. For h>1, i=0 is impossible by §2 and the unit condition. The remaining i are bounded for fixed h,λ, and k|z would imply k|i, impossible eventually. Thus §2 gives the limit I/Z, with

       I = (1/φ(h)) ∑_{i≠0, (i,h)=1} ∫_a^b 1{|i/h+λu|≤u} du/u².

   Boundaries have zero measure since i≠0. For h>exp(4Z), inclusion-exclusion in the interval for i gives 2uφ(h)+O(τ(h)) admissible integers. Here τ(h)≪h^(1/8) by bounding each e+1 by ℓ^(e/8) for all sufficiently large primes ℓ and a constant times that for each remaining prime. Since h/φ(h)≤τ(h), this gives I≤2Z+O(1/(a h^(3/4))).

5. For h≤exp(4Z), substitute y=1/u, then t=i y/h. This gives

       I = ∫_{−λ−1}^{−λ+1} (h/φ(h))
              ∑_{a h |t|≤j≤b h |t|, j≥1, (j,h)=1} 1/j dt.

   For any interval [X,X exp Z], X>0, multiply this inner sum before its h/φ(h) factor by the sum of 1/R over integers R≤exp(√Z) supported on primes of h. The products jR are distinct by unique factorization and have reciprocal sum ≤1+Z+√Z by integral comparison. The multiplier is (1−o(1)) h/φ(h) uniformly here. Indeed the normalized full law on such R has mean log R equal to ∑_{ℓ|h prime} log ℓ/(ℓ−1)=O(1+log²(2+Z)), by summing over all integers up to 2+Z and using log h≤4Z above. Apply Markov. This bounds I by 2Z+o(Z) and proves (R) by contradiction with Z fixed sufficiently large before n. In fact 4 can be replaced by 2+ε, which is not needed below.

## Two independent choices in each band

6. **Law.** Fix a starting integer M₁≥1 and 0<κ≤1. Use m≥2/κ fixed integral. Choose 0<b<1/4 so small that bm<1/(8M₁). With Z from §4, partition [aN,bN) into disjoint intervals [2xN,4xN), where x ranges over the corresponding fixed finite set of successive dyadic multiples of b/4. Choose one interval uniformly. Independently within it choose

   * k uniform among rough integers of that interval,
   * p uniform among primes in [xn/16,xn].

   Both are comparable to n. Conditional on the band the k atoms are O(√Y/n) and p atoms O(L/n) by §§1–2. Also 2m≤k/p≤64m, so p∤k eventually by roughness. The marginal law of k is bounded by 3 times the law of §4 for large n, by §2 and the factor-two variation of k on each band. The constant 3 here is independent of M₁.

7. **Center tests.** Fix 0<η<1/10 and put θ=1+η/8. For x₀=vs and integral normalized A the moving contact

       ‖(kx₀+AJ)/p‖≤θ/n,            p∤A, J uniform modulo p,

   requires a unique z with |kx₀−z|≤θ p/n<k/N, and at most one J. For ‖x₀‖≥κ/n, k∤z is necessary. If also ‖l x₀‖≤M₁/n for some 1≤l≤M₁, then |l z−k round(l x₀)|<1 by the choice of b, forcing k|z by (l,k)=1. So this case never costs. On any nondeep label the averaged contact loss is ≤C₀/n for an absolute C₀, say 1000, by (R) and 1/p≤64m/k. This bound does not depend on M₁. Discard any restrictions on movement or center eligibility after dominating by the indicator times 1/p. On a deep label all moving contacts together at fixed k,p cost ≤1/p, whose implied constant in O(1/n) may depend on the band.

8. For a fixed size bound H and any family of forbidden denominators d≤H let w be the density of z divisible by none. Given M₁, some fixed M₂>M₁ suffices so that outside C_{M₂} the moving event with z so restricted costs at most (2θw+η)/n for all large n. If not, along a violating sequence with M₂→∞ pass to a fixed family with lcm d₀, using 1 if empty. As n‖l x₀/d₀‖→∞ for every fixed l≥1, §3 applies at fixed band to k x₀/d₀. The permitted arcs have radius θp/(nd₀) about the allowed residues divided by d₀ and total length 2θwp/n. The error is o(1) uniformly in p in the band, by compactness of p/n and null limiting boundaries. Divide by p using conditional independence in §6. This proves the claim. It is the sharp nonresonant cost, even though the crude cost for arbitrary offsets in §7 is much larger. A chain of more than C₀/η successive enlargements M₁→M₂ starting at M has a step with ≤ηn/C₀ newly concentrated labels. Choose it before sampling. When the weight outside C_M is ≤(1/2−ξ)n, the total nondeep cost is at most

       2θ(1/2−ξ)+2η < 1

   for η sufficiently small in terms of ξ. Only finitely many fixed laws occur.

9. **Stationarity check.** For fixed p and ‖x₀‖≥κ/n consider k with ‖k x₀/p‖≤(1+η/4)/n. The nearest integer j to kx₀/p cannot be a multiple of k because (p/k)(1+η/4)<κ. All fractions j/k so obtained coincide, since cross multiplication bounds the integer discrepancy by (k+k′)(1+η/4)/n<1. Their common reduced denominator is >1 and divides every such k, hence is >Y. At most O(n/Y+1) integers k occur. The conditional mass within a band at fixed p is O(1/√Y), using §6. This is the replacement for the one-prime-numerator spacing argument. If the expected number of eligible stationary labels is O(L^D) for a fixed D, choose E>2D or use the second choice of Y from §1. In the latter choice one can even use D≤√log L. At a deep stationary contact one instead needs p|round(x₀), since |k round(x₀)−p j|≤(kκ+p(1+η/4))/n<1 and p∤k.

10. **Scope and failure mode.** This proves the elementary interface used in the common sublist proof. It does not verify a prime exponential-sum estimate or state a prime law with a different density. Without sieving k, even x₀=p/2 with p odd gives an exactly integral stationary phase on every even k. With a fixed sieve, x₀=p/d for an unremoved fixed prime d yields the same issue at multiples of d (when p≠d). The growing sieve bound has to dominate the logarithmic height budget. None of these tests supplies the marker at an arbitrary race.
