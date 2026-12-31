<!-- Sprint 9 (27 December 2026) source file round9/sources/primes.md, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Two sufficient prime estimates, with a proof allowing an exceptional zero

27 December 2026. This is a replacement for the two citations in [K §2](kernel.md) **at the qualitative strength needed here**. It does not prove Siegel–Walfisz with its full error. The two cited statements and their exact use are checked separately in REPORT. This note uses elementary arithmetic, finite abelian character orthogonality and basic one-variable complex analysis (power series, residues, the maximum principle, Schwarz's lemma). I give the analytic number theory details to make the dependence testable. No unconditionality claim about a downstream height theorem follows.

## Target

1. Write e(t)=exp(2πit). For real X tending to infinity the following suffice.

   (a) At any **fixed** d≥1 and any unit class b, the sum of log p over primes p≤X in that class is X/φ(d)+o(X). Include d=1.

   (b) If X‖mθ_X‖→∞ for every fixed integer m≥1, then

       Σ_{p≤X} (log p) e(p θ_X) = o(X).

   Here and below arbitrary sequences of the indicated parameters are allowed. Using X=tn for any fixed t>0 thus covers all fixed subintervals by subtraction. Floors are harmless. Set L=log X, and approximate θ=θ_X by reduced a/q with q≤Q=⌊X/L^40⌋ and |θ−a/q|≤1/(qQ)≤1/q² by comparing Q+1 multiples mod 1 in Q bins. An integer translation causes no change. We handle q>L^40 first.

## Large denominators

2. If h runs over an interval of ≤q/2 successive integers, distinct hθ are spaced by at least 1/(2q) mod 1. This follows by comparison with ha/q. Consequently the sum over 1≤h≤H of min(Y,1/‖hθ‖) is

       O((1+H/q)(Y+q log(2q)))                                      (A)

   for q≥2, allowing 1/0=∞. Subdivide into blocks of ⌊q/2⌋, isolating the closest point of each. Also

       Σ_{1≤h≤H} min(X/h,1/‖hθ‖) ≪ (H+q) log(2q)+(X/q) log(2H).        (B)

   The first block needs no isolated point because the same separation holds from 0. In block j≥2 the exception costs O(X/((j−1)q)). These bounds also control geometric sums on arbitrary integer intervals by their length and reciprocal distance.

3. Let Λ be log p on powers p^j (j≥1) and zero otherwise, μ the Möbius function, * divisor convolution, 1 the constant one function. Then 1*Λ=log, μ*1 is the identity. With U=V=⌊X^(2/5)⌋ and subscripts restricting support, the identity used is

       Λ = Λ_{≤V} + μ_{≤U}*log − μ_{≤U}*1*Λ_{≤V} + (μ_{>U}*1)*Λ_{>V}.

   This follows by expanding the right side. In the sum twisted by e(nθ) through X, the first piece costs O(VL). The next two cost O(L) times (B) with H=UV. For the log weight sum by parts in the other variable. In the third piece collect h from μ and Λ, whose combined coefficient has absolute value ≤Σ_{d|h}Λ(d)=log h.

4. In the last piece write n=rs with r>U from μ_{>U}*1 and s>V from Λ. Group R<r≤2R, starting R=U and doubling up to X/V. Write Y=X/R. The squared sum of the r-coefficients is O(R L³), since

       Σ_{r≤2R} τ(r)² ≤ 2R Σ_{i,j≤2R} gcd(i,j)/(ij) ≪ R L³

   by grouping the gcd, with τ the divisor count. By Cauchy–Schwarz the square on one block is bounded by that coefficient bound times

       O(L² Y [R + Σ_{1≤h≤Y} min(R,1/‖hθ‖)]).

   Indeed expand the square in s, use |Λ|≤L, and intersect the two cutoffs rs≤X on r. The diagonal has at most Y terms and each positive difference h has at most Y pairs. Dividing this bound on the block square by X² and using (A) gives

       O(L⁶ (1/Y + 1/R + 1/q + q/X)).

   Here R,Y≫X^(2/5). Even after O(L) blocks, q>L^40 and q≤Q give o(X) in total. The same follows in §3 by (B). Removing prime powers j≥2 costs O(√X L²), proving (b) in this range.

   In fact for 2≤q≤X the same block bound, square-rooted and summed over O(L) blocks, gives the normalized estimate

       O(L⁴ (q^(−1/2) + X^(−1/5) + (q/X)^(1/2))).

   The preceding pieces after division by X cost O(L²(1/q+X^(−1/5)+q/X)) by (B) and the short support. For q=1 or q>X the displayed larger bound is trivial. This proves the needed m=1,b=0 version of [Green's supplementary Lemma 3, p. 2](https://people.maths.ox.ac.uk/greenbj/papers/roth-in-primes-minorarcs.pdf#page=2) and repairs the issues identified in REPORT §2. The assumptions of that lemma are stronger than necessary in this special case.

## Small denominators, including changing ones

5. For any q≤L^40, consider *all* characters χ modulo q, extended by zero on nonunits, including the principal χ₀. For Re s>1 use the absolutely convergent series Lχ(s)=Σ χ(m)m^(−s) and Euler product, giving

       Pχ(s)=−Lχ'(s)/Lχ(s)=Σ Λ(m)χ(m)m^(−s).

   With cχ=φ(q)/q for χ₀ and 0 otherwise, Σ_{m≤u}χ(m)=cχ u+O(q) by periodicity. Integration against s u^(−s−1) on [1,∞) continues Lχ to Re s>0 with only the principal simple pole at 1. For real nonprincipal χ, Lχ(1)≠0. Otherwise ζ(s)Lχ(s), with ζ the q=1 series, is holomorphic on this half-plane and has nonnegative coefficients (1*χ)(m), at least 1 on squares by its prime factors. Taylor expansion about 2 at 1/2 converges. Termwise differentiation at 2 and summing the resulting nonnegative terms at 1/2 would give a finite sum of (1*χ)(m)/√m, contradicting the squares.

6. Here is the local logarithmic derivative estimate we need. Set Iχ=1 for χ₀ and 0 otherwise. At a real t put z₀=2+it. For |s−z₀|≤6/5, away from poles and zeros,

       Pχ(s) = Iχ/(s−1) − Σ_ρ 1/(s−ρ) + O(log(10q(2+|t|))),             (C)

   with multiplicities, including all zeros in |ρ−z₀|≤3/2 and none outside 8/5. Their number is O(log(10q(2+|t|))). To see this, divide (s−1)^Iχ Lχ(s) by its value at z₀ to get f(z), z=s−z₀, f(0)=1. That value is bounded away from zero by the Euler product. On |z|≤7/4 we have |f|≤exp(A) with A=O(log(10q(2+|t|))) by §5, taking A≥1. For any radius R≤7/4 with no zero on its boundary, divide f by the factors R(z−w)/(R²−conj(w)z) for its zeros w inside. Their boundary moduli are 1. At zero the maximum principle gives ∏ R/|w|≤exp(A). Choosing R>17/10 bounds the zero count through 8/5 by O(A). Repeat at any zero-free boundary radius in (3/2,8/5), and divide the resulting nonvanishing function by its value at 0 of modulus ≥1. Its analytic logarithm H has H(0)=0, Re H≤A. Schwarz's lemma on H/(2A−H) bounds H by O(A) on |z|≤13/10, hence H' by O(A) on |z|≤6/5. Each removed factor contributes 1/(z−w) plus O(1) there. This proves (C).

7. Take T=exp(√L), M=log(100q(T+5)). There is an absolute c>0 such that, among all these characters together, at most one zero has

       Re ρ ≥ 1−c/M,     |Im ρ|≤T+2.                                   (D)

   If present it is a simple real zero β<1 of a real nonprincipal character. Here are the details. All zeros have real part ≤1 by the Euler product, so in upper bounds for Re Pχ at σ>1 we can drop any unwanted zero terms in (C). Write u=d/M, σ=1+u for a sufficiently small absolute d, and take c=d/100. For a candidate ρ=1−v+iγ with 0≤v≤u/100, positivity of 3+4 cos y+cos(2y) on the units gives

       0 ≤ 3P₀(σ)+4 Re Pχ(σ+iγ)+Re P_{χ²}(σ+2iγ)
         ≤ 3/u − 4/(u+v)
           + 4 Iχ u/(u²+γ²) + I_{χ²} u/(u²+4γ²) + O(M).

   Here P₀=P_{χ₀} and all error constants are absolute. This is impossible for nonreal χ, or for |γ|≥3u, since even 4/10+1/37<1/2. Principal zeros at |γ|<3u are excluded for large X by the pole of ζ and L₀=ζ∏_{p|q}(1−p^(−s)), whose finite factors are nonzero at positive real part. For remaining real nonprincipal characters use P₀(σ')+Pχ(σ')≥0 at σ'=1+10u. Two such zeros for χ, including multiplicities or conjugates, subtract at least

       2·10u/((10.01u)²+(3u)²) > 0.18/u

   against a pole term 0.1/u and O(M), impossible on shrinking d. For two distinct real characters χ,ψ use P₀+Pχ+Pψ+P_{χψ}≥0 there, since (1+χ)(1+ψ) is nonnegative on units and χψ is nonprincipal. Again two zero terms are impossible. Now use conjugation and §5. This proves (D), without any uniform lower bound on 1−β.

8. For 1≤x≤2X the smoothed sum Σ_{m≤x} Λ(m)χ(m)(x−m) equals the vertical integral divided by 2πi of

       Pχ(s) x^(s+1)/(s(s+1))       on Re s=1+1/L.

   Indeed insert the absolutely convergent series. The scalar kernel integrates y^s/(s(s+1)) to (1−1/y)₊ by closing to the left for y>1 and right for y<1, with the same value at 1 by continuity. The tail above height T in absolute value costs O(X² L²/T) by summing log m. Move the truncated line to σ*=1−d'/M with d' one of c/2,3c/4 chosen to stay ≥c/(8M) from β in real part if present. On this line through height T and on the horizontal connectors, (C),(D) give |Pχ|≪M². All local zeros there have |Im ρ|≤T+2, and even a possible exceptional zero is far from the connectors. The new vertical integral costs O(M² (2X)^(1+σ*)), the connectors O(M² X²/T²). Since M is comparable with √L this proves, for some absolute c₁>0,

       Σ_{m≤x} Λ(m)χ(m)(x−m)
         = Iχ x²/2 − Eχ x^(β+1)/(β(β+1)) + O(X² exp(−c₁√L)),

   where Eχ selects the exceptional character only if its zero was crossed. Terms with Eχ=0 are omitted. Taking a forward difference at distance X exp(−c₁√L/2), dividing by this distance and bounding new terms trivially by log(2X) each, gives uniformly on 1≤x≤X

       Σ_{m≤x} Λ(m)χ(m) = Iχ x − Eχ x^β/β + O(X exp(−c₂√L))            (E)

   for some c₂>0. The two main terms in the smoothed formula have second derivatives bounded by one there. For fixed q the exception disappears eventually by §7 and isolated zeros near 1 for finitely many functions. Orthogonality and removal of higher powers now prove (a).

9. For q≤L^40 and ξ=θ−a/q, expand e(am/q) on the units in characters. Orthogonality here is the finite Fourier expansion on a product of cyclic groups, or follows by simultaneous diagonalization of commuting translation matrices. The coefficients have modulus ≤1. The principal coefficient is μ(q)/φ(q) by inclusion-exclusion. For any χ the unnormalized coefficient has squared modulus ≤qτ(q). Indeed substitute m=wr in the product with its conjugate, obtaining a sum over units w with inner sum

       Σ_{r unit} e(a(w−1)r/q) = Σ_{j|gcd(w−1,q)} j μ(q/j).

   On taking absolute values each j|q costs ≤j(q/j). Thus every coefficient tends uniformly to zero as q→∞ since q/φ(q)≤τ(q)≪q^(1/8). The last estimate follows by bounding e+1 by p^(e/8) on sufficiently large primes and paying fixed factors on the finitely many smaller ones.

10. Multiply (E) by the twist e(ξm) via partial summation. Since |ξ|X≤2L^40/q, the total errors after summing over characters are o(X), even including O(1) endpoint errors per main term. Nonunit prime powers cost O(log(2q)L). The only main terms are integrals of e(ξy) and possibly y^(β−1)e(ξy) on [1,X], each O(X), with their respective coefficients and signs. For q→∞ both are o(X) after multiplication by §9. Along a bounded-q subsequence fix q and use X|ξ|→∞ by the hypothesis at m=q. There is no exceptional term eventually and the principal integral is o(X) by direct integration. Every subsequence has a further subsequence handled by these alternatives or §4. This proves (b).

11. **Dependency boundary.** The error for varying small moduli was used for a single additive frequency, which attenuates the possible exceptional character. Claiming the same error with Eχ simply dropped in each varying residue class would require another argument. The proof above needs neither such a claim nor a citation for minor arcs estimates in arithmetic progressions. It also explains why fixed-θ equidistribution without control of changing θ would be inadequate.
