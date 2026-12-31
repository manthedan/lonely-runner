<!-- Sprint 9 (27 December 2026) source file chair/synthesis/shift.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# A common bound for translated tests on displaced rational grids

Chair draft, 27 December 2026. Independent review needed. This is the counting step for [the main proof](resistance.md). The center θ is completely free. In particular there is no bound on its rational denominator. Every speed and dilation below is a positive integer.

## Full grids

1. **The claim.** Let n≥3, D≥1. For every 1≤q<n choose either λ_q=1 or λ_q=(n−q)/n. Let U be uniform modulo Dq subject to gcd(U,q)=1. Independently sample Y with density at most C/λ_q supported on [c₀λ_q,Cλ_q], where c₀>0 and C<∞ are fixed. Write

       t_q=(U+Y/n)/(Dq).

   Laws at different q may be chosen separately. With ‖ · ‖ distance to the nearest integer, uniformly in v≥1, θ∈R/Z, D and n,

       Σ_{q<n} Pr(‖v t_q−θ‖≤1/n) ≪ 1.                                      (1)

   The constants here and below may depend on c₀,C. A bound on every subcollection follows at once. This estimate concerns the entire sum over the denominators, before any choice of an output. Choosing θ separately for different q is outside the claim.

2. **Why displace?** With Y=0 and v a common multiple of all Dq the sum at θ=0 is n−1. Even uniform Y on (0,1) fails. Set D=1, v=lcm(1,…,m), n=2v+1. For q=v/a, 1≤a≤m, the event at θ=0 has probability at least 1/a. The lower endpoint c₀ matters. For centered tests the nonzero residue argument in [Packing §7](orbits_packing.md) already controls most of the sum. Arbitrary θ may select a residue in a very coarse progression off zero. This is the extra difficulty here.

3. **Reduction to integer points.** Write w=v/D=p/h in lowest terms. If h≥n, each residue of U modulo q has h equally likely phase lifts, so each probability is ≤2/n+1/h. Henceforth h<n. Put

       T=wλ_q/q,       W=q(1+T),       a₀=gcd(p,q),       b=q/a₀,
       β(z)=φ(z)/z     for integers z≥1.

   A displacement of length comparable to T/n with bounded relative density gives probability O(1/n+1/T) by counting crossings. We may therefore discard T≥n at total cost O(1). If any q remains then w<n³ and p<n⁴. A test on a remaining q is bounded by the sum over integers r satisfying

       |r−hqθ|≤C₁ hW/n,          gcd(q,r)=gcd(q,p)=a₀,                        (2)

   with weight at most

       C₂ a₀/(hW β(b))                                                        (3)

   apiece. Indeed pU≡r mod hq gives a single residue of U mod hb, with gcd(U,b)=1. Among the allowed U its probability is exactly 1/(hφ(b)). To see this, p/a₀ is a unit mod hb and gcd(a₀,h)=1. The extra primes in q beyond b exclude their usual proportions among the lifts unless already enforced by b. Conditioning on the residue, the unwrapped displacement meets the tested interval for this r with probability O(1/(1+T)). We use (2) only as an upper bound and retain the actual sign and size of the displacement in Step 4. Here θ is given one fixed real representative and r can include an integral wrap.

4. **One exceptional rational direction.** Fix δ=1/50. Call a term small if h b (1+T)≤n^δ. Then r/(hq) in (2) is within O(n^(δ−1)) of θ and has denominator at most n^δ. Distinct such rationals are separated by at least n^(−2δ), so all these terms have one rational value α. In particular b, the denominator of hα in lowest terms, is fixed. A genuine hit requires

       |n(θ−α)−wY/q|≤1.

   Thus 1+T is comparable to J=1+|n(θ−α)|, since Y/λ_q is bounded above and below by positive constants. The integers A=p/a₀ are coprime to b, and each determines q=pb/A. Under the two respective choices of λ,

       T=A/(hb)      or      T=A/(hb)−w/n.

   Consequently A lies in two intervals of length O(hbJ), containing O(hφ(b)J) eligible integers by counting blocks of length b. Each costs O(1/(hφ(b)J)). This bounds all small terms by O(1). We can now replace β(b) in (3) by β(q) for an upper bound on the other terms.

## Counting the other directions

5. **Boxes.** Separate the two choices of λ, and group W into intervals [L,2L) with L a power of two. Use one of the following regions, always with H=C₃ hL/n and |r−hqθ|≤H. Absolute factors on the side lengths are harmless.

   * For λ=1 take a centered box |q|≤2M, M=min(n,L). Here W=q+w. If w≥n there are at most two dyadic choices with L≥n/2.
   * For λ=(n−q)/n and w≤2n take the same centered box. Here q≤W≤2n.
   * For λ=(n−q)/n and w>2n take |q−n|≤4M, M=nL/w. Indeed W=n+(w/n−1)(n−q). In these translated boxes L>n/2, L≤w, and 1≤B=w/L≪n since W≥w/n. Put B=1 in centered boxes.

   Thus M≤n, and the sum of M/n over the respective dyadic groups is bounded. We use the term box for the rectangle in coordinates (q,r−hqθ). We ignore empty groups.

6. **Coordinates.** Choose a primitive integer vector (e,g) of least nonzero norm

       max(|e|/M, |g−ehθ|/H)=1/X,

   and complete it to an integer basis (e,g),(f,j) of determinant 1. Set Z=MH/X. We have X≥c√(MH), Z≪X, X≤max(M,H). For the first bound, if M≤H use (0,1). Otherwise use pigeonholing of multiples of hθ up to ⌈√(M/H)⌉, giving a nonzero e in this range and error at most 1/⌈√(M/H)⌉. The last bound follows by considering e nonzero or zero. In coordinates

       (q,r)=x(e,g)+y(f,j),       y=er−gq,

   the allowed y lie in an interval of length O(Z) and |y|≪BZ. For fixed y the allowed x lie in an interval of length O(X). These follow by the determinant bound in the two original coordinates and the definition of the norm along a line. No bound on the size of the second basis vector is needed. Also a₀=gcd(x,y) at every point of (2).

7. **The line through the origin.** On y=0 there are at most two choices per divisor a₀ of p since |x|=a₀. Each remaining term has a₀≤2hL n^(−δ), by Step 4, so all these terms over O(log n) groups cost o(1). We use the elementary bounds τ(m),1/β(m)≤n^o(1) for m≤n^C₄ with fixed C₄, by prime factorization. For the other lines note that

       Z/(hL) ≪ √(MH)/(hL) ≪ 1/√n,

   since M≤2L. This small ratio lets us sum the rounding errors even when an individual line is very short.

8. **Which primes may divide the common factor?** For fixed nonzero y, count in the x-interval. Let P be the part of p supported on primes not dividing e. At any point of (2), the part of a₀ supported on primes dividing e is exactly gcd(|y|,p/P). Indeed, if a prime divides e and both y/a₀ and p/a₀ then it divides q/a₀=e(x/a₀)+f(y/a₀), required to be coprime to p/a₀. Together with a₀ dividing both p and y this proves the assertion. The remaining part a of a₀ divides gcd(P,|y|). This includes e=0, for which P=1.

9. **One line.** Fix a₀ and sum the weights a₀/β(q) over x divisible by a₀ with q/a₀ coprime to P/a. Primes of q dividing e divide y since gcd(e,f)=1. Those dividing a₀ also divide y. Removing the union of these two prime sets costs at most 1/β(|y|). Expand the rest by 1/β(z)=Σ_{d|z} μ²(d)/φ(d), with μ the Möbius function. The remaining divisors d of q/a₀ are ≤n and coprime to both e and P/a. By inclusion-exclusion over l|P/a, the condition dl|q/a₀ specifies one residue of x/a₀ mod dl. Consequently the sum is at most

       C₆ X β(P/a)/β(|y|) + a₀ n^o(1).

   For clarity, for each d the count, in the full interval of length O(X/a₀), is at most C₇ X β(P/a)/(a₀d)+O(τ(P/a)). Restricting to positive q≤n or to the original tests can only reduce the count after the exact coprimality test. Use Σ 1/(dφ(d))<∞ and Σ_{d≤n}1/φ(d)≤n^o(1). All relevant |y| are polynomial in n by Step 6. Summing the errors first over y, then over a₀|p, and dividing by hL gives at most

       n^o(1) Σ_{a₀|p, a₀≤2hL n^(−δ)} (Z+a₀)/(hL) = n^(−δ+o(1)) or less,

   since y is a multiple of a₀. Summing an error of order a₀ over every line without this last restriction would lose the estimate.

10. **A short interval average.** Put

       f_P(y)=β(|y|)^(−1) Σ_{a|gcd(P,|y|)} β(P/a)    (y≠0).

   On intervals of length O(Z) inside 0<|y|≤M₁=C₈ B Z this function has sum O((1+Z)B^(1/4)), uniformly in P. Here C₈ is a sufficiently large fixed box constant. To see this, note first that

       Σ_{a|P} β(P/a)/(a β(a)²) ≪ 1.                                        (4)

   Its Euler factor at any prime l of positive exponent is 1+O(1/l²), by adding the terms at exponents 0 and 1 first. If Z<B² use f_P(y)≤τ(|y|)/β(|y|)≪(1+|y|)^(1/12) and M₁≪B³. Otherwise pair each divisor a>√M₁ with gcd(P,|y|)/a≤√M₁. Its weight is at most the paired weight divided by β(|y|), since β(P/a)≤β(P)/β(a). It suffices to bound twice the truncated sum with β(|y|)^(−2). Expand this inverse square into squarefree divisor coefficients c(d) with c(l)=(1−1/l)^(−2)−1=O(1/l) at primes. Then Σ_{d≤M₁} c(d)≤M₁^o(1) and Σ_d c(d)/d≪1. For the first bound use c(d)≤6^ω(d)/d and the elementary divisor bound. On multiples of a the main cost is O(Z/(aβ(a)²)), by including the factors of a first. Use (4) to sum after multiplication by β(P/a). The total rounding error is O(√M₁ M₁^o(1)), hence O(1+Z) since M₁≪Z^(3/2).

11. In a centered box containing nonzero y, Z≫1. Thus Steps 9–10 cost O(XZ/(hL))=O(M/n) for the main term. In a translated box use X/(hL)≪1/B since M=n/B, L>n/2, B≪n and H/(hL)≪1/n. Also XZ/(hL)≪M/n=1/B. Thus the main term costs O(B^(−3/4)). These bounds sum geometrically over L. All power-saving errors tolerate O(log n) groups. This proves (1). It also bounds the sum of (3) with β(q) in place of β(b) on every term outside Step 4 subject to T<n.

## Restricting the inverse residue

12. **Short trials.** Suppose q=n−d>3n/4 and λ=1. Take an interval of positive integers F≤C₉ d and F<q, retaining any M_q≥m of its units modulo q. Use a uniform retained F, take U uniformly among all D lifts with UF≡−1 mod q, and Y as before. On any collection of at most C₉ m such q, the sum of the shifted probabilities in (1) is still O(1), provided

       M_q ≥ c₁ d β(q)       whenever d>n^(1/10).                              (5)

   Here m≥1 and the constants in the conclusion can depend on c₁,C₉. No density assumption beyond M_q≥m is needed below that cutoff. The same proof works for O(m) rows with M_q≥c₂m after adjusting constants. We prove the assertion next.

13. As before h≥n and T≥n are harmless. For a given r in (2), there is only one residue of F mod b, hence O(1+d/b) choices. For each F an allowed U mod q extends to the required residue mod hb with probability 1/h, since gcd(a₀,h)=1 and q=a₀ b. The displacement costs O(1/(1+T)). There are O(1+h(1+T)) choices of r. Thus the term 1 in the number of choices contributes O(1/M_q) per row. For d>n^(1/10), the d/b term after division by M_q costs at most a constant times (3) with β(q) replacing β(b). This was bounded in Step 11 outside Step 4. On the exceptional rational direction b≤n^δ, counting F in its class coprime to q gives at most

       C₉ d β(q)/(b β(b)) + O(1+τ(q))

   by exclusion of primes of q outside b. Since d>n^(1/10) and δ=1/50, the main bound absorbs the error. Thus the original (3) applies, and Step 4 bounds the sum even if many rows choose this direction.

14. For d≤n^(1/10), we have m≤C₉ n^(1/10) if this part is present. We may discard rows with h(1+T)>n^(1/10), since conditional on F the h positions and the displacement give probability O(1/n+1/(h(1+T))). Indeed there are O(1+h(1+T)/n) eligible lifted centers counted with wraps, each costing O(1/(h(1+T))). When b>C₉ n^(1/10) the one-choice bound in Step 13 suffices. Otherwise bh(1+T)≤C₉ n^(1/5), and, as in Step 4, all remaining fractions r/(hq) coincide. Thus b is fixed. Across these q the integer A=pb/q changes by at most

       C₁₀ b h (w/n) n^(−9/10) ≪ n^(−7/10),

   since q>3n/4 and w/n≤T. Hence A and q are unique. Charge at most one for that row. This proves Step 12.

15. **Limits.** All q sums allow arbitrary disjoint subcollections. Short trials condition only on F and then use the full D lifts. The application below discards a bounded proportion of that probability and renormalizes separately on each row. We have made no independence assertion after that discard. A row of very few inverse choices with d large and a shifted target selected after seeing the row are outside the stated sampling bound.
