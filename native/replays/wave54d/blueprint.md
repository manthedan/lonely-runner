# Wave 54D · Full finite vector laws and information across a gap

## 1. BARRIER_W54D_VECTOR

Step 1 [definition]. On six unit cells take D={1,2,3,6}. Each point has the two Boolean flags for 2K and 3K, K the profinite integers.
Write X_d(I) for the count on a half-open interval with both flags required by d (none for d=1). Use all integer endpoints in [0,6].
Impose grid stationarity in law, additive nonnegative integer atom counts, and 1≤X_d(I)≤B for |I|=d.
The first measure and ordered off-diagonal second factorial moment measure on these cells and mark atoms are the restrictions of
μ=m Leb×Haar and **exactly μ⊗μ**, respectively. Equivalently E X_d(I)=m|I|/d and Cov(X_d(I),X_e(J))=m|I∩J|/lcm(d,e).
Keep equal single-count laws for equal normalized lengths. For each integer r>1 require full simultaneous array equality in law
`(X_d([i,i+1))) =law (X_rd([ri,ri+r)))` for all d,rd in D and 0≤i<floor(6/r), allowing translations of either array.
This includes all jointly admissible subintervals, Boolean atoms by subtraction, and every function of the arrays, including the entire excess Gram.

Step 2 [uses 1]. For m<2 the minimum feasible integer B is five. For B≤4 the unit count U has E[(U−1)(U−4)]=(m−2)²>0 despite nonpositive integrand.
For sufficiency use m=199/100 and EX_W54D_VECTOR. Draw a word proportionally to its positive integer weight in verify.py.
Choose a uniform cyclic rotation and independently a fair reflection. A digit indexes (1,2,3,6) starting at zero and encodes exactly that divisibility type.
The replay checks all cyclic cover/cap tests, 24 means, 576 raw products and 15 normalized-length histograms in integer mass units.
The divisibility coordinates span the Boolean atom counts, so the product checks suffice by bilinearity after subtracting the shared-point diagonal.
The 480 orbits yield 5730 outcomes. Numerical support search was followed by exact rational solution and independent verification of all rows. For r=2 compare the entire three cells with levels (1,3) to three double cells with levels (2,6).
For r=3 compare two cells with (1,2) to two triple cells with (3,6). For r=6 compare one total to the six-cell intersection count.
The exact paired histograms agree with respective support sizes 876,130,4. The triple of totals (4,1,5) has positive mass on both sides.

Step 3 [uses 1,2]. A finer test separates this law. Put U_t=X_1([t,t+1)). On any stationary 1/q refinement with the same exact product pairs, integer q≥1,
`P(U_0≤2,U_1≥4) ≤ (q−1)P(U_0=3) + m²/(2q)`.
Indeed a crossing visits 3 at an interior mesh time or has an upward jump ≥2 in one step. The latter requires two entering points
in one width-1/q strip, of probability ≤m²/(2q²) by its second factorial moment. Union bound proves the row.
Here 3 has zero probability and the crossing probability exceeds 1/6 > m²/24. Thus even q=12 rules out this specific extension.
This is a sharp cap barrier for the six-cell projection only.

## 2. THM_W54D_INFORMATION

Step 4 [hypotheses for Steps 5–16]. Let Φ be locally finite and real-stationary on R×K with 0<m<∞, intensity μ=m Leb×Haar,
**exact ordered off-diagonal second factorial moment measure μ⊗μ**, unit cover a.s., and law invariant under every principal R_d,
which selects dK and divides position and mark by d. Here X_d counts marks in dK. The moment formulas in Step 1 hold for all levels and intervals.
No ergodicity or multiplicity cap is assumed. There are no deterministic endpoint atoms. Intensity zero cannot cover.
On each half-line independently observe iid retention 0<ρ_±≤1 plus independent Haar-marked Poisson noise of rate 0≤ν_±<∞.
All randomization is independent of Φ. Write P for the joint observed law, Q for its product of marginals. These channels commute in law
with every R_d because restriction and division preserve Leb×Haar and the sign of position. On each side Step 1 holds with m replaced by λ_±=ρ_± m+ν_±.

Step 5 [uses 4, THM_W52D_VOID proof Steps 2–3]. For a rational length a>0 and right endpoint c let E(a,c) denote infinitely many empty
level h=2^k windows [(c−a)h,ch), k≥0. Recall the recurrence argument. E is R₂-invariant and invariant mod null sets under each fixed shift t
by summability of 2m|t|/h. On its complement the probability of emptiness intersected with that complement is constant in k and tends to zero.
Thus even one empty test implies E a.s. By shifts on the complement and then pulling back by R₂, E(a,c)=E(a,0) mod null sets for rational c.
Use only countably many such assertions.

Step 6 [uses 5]. Choose rational b>0 with mb<1/2. Look at a=jb, 0≤j≤floor(1/b), and k=0,...,K₀.
Select the largest j with an empty past [−ah,0) at level h=2^k, breaking ties by least k. Length zero always qualifies.
As K₀ grows this pair eventually stabilizes. Its future [0,bh) must have a level-h hit a.s.
Otherwise the empty combined test implies E(a+b,b)=E(a+b,0), contradicting maximality, or contradicting cover by dilation when a+b>1.
Consequently for any ε>0 a finite K₀ gives a hit with probability >1−ε. Trim both sides at distance u>0 from zero before selecting and counting.
Taking 0<u<b sufficiently small costs <ε by the union bound on removed points. Denote the trimmed past selection indicators by A_h, summed over j for each h.
With Z_h=X_h([u,bh))−m(b−u/h) and F=2Σ_h A_h Z_h, we have F≥1 on success, F≥−1 always, hence E(1−F)₊≤4ε.

Step 7 [uses 4,6]. For the observed future take W_h=(observed level-h count on [u,bh) minus λ_+(b−u/h))/ρ_+, of conditional mean Z_h given Φ.
Each A_h can be approximated arbitrarily well in L² by conditional means given Φ of bounded observed past functions f_h on the same finite region.
Indeed partition the past tests into finitely many disjoint position-mark atoms. For original counts n_i, observed counts v_i,
the conditional mean of ∏ t_i^{v_i}, 0<t_i<1, is a nonzero constant times ∏(1−ρ_-+ρ_- t_i)^{n_i}, by thinning and Poisson independence.
Their linear span is dense in L² of the count law. An orthogonal function times that law defines an absolutely summable signed array,
whose power series vanishes on an open real box, hence coefficientwise by one-variable uniqueness in each coordinate.
For T₀=2Σ_h f_h W_h use conditional independence and Cauchy with the finite second moments to obtain E|E(T₀|Φ)−F|<ε.

Step 8 [uses 4,7]. Average T₀ after R_{s^j}, j=0,...,J−1, with integer s so large that the original regions involved are disjoint
(they lie at distances in [u,C₀] before scaling). Call the average T. Given Φ the centered channel errors are independent.
Their average has L² norm ≤‖T₀‖₂/√J. Conditional means transform by pullback. Convexity and invariance thus give E_P(1−T)₊≤6ε for large finite J.
In particular T is a finite sum of bounded observed past functions times centered observed future counts with fixed coefficients,
supported at distances in [u,C] for some finite C. E_Q T=0. All constants may depend on ε and on the channels.

Step 9 [uses 4,8]. Put S_N=N⁻¹ Σ_{N≤d<2N} T∘R_d. Under P, P(S_N<1/2)≤12ε by convexity.
Under Q the past coefficients factor from future products. For fixed future levels h,h′ and pulled-back intervals, the covariance is
at most 2λ_+ CN/lcm(dh,eh′) ≤ 2λ_+ C gcd(d,e)/N for N≤d,e<2N. All coefficients are bounded.
Since Σ_{d,e} gcd(d,e) ≤ Σ_{j≤2N} j floor(2N/j)² ≤ 4N²(1+log(2N)), E_Q S_N²=O_ε((1+log N)/N).
Thus Q(S_N≥1/2)=O_ε((1+log N)/N). This comparison uses only product pairs on the future side.

Step 10 [uses 9]. For any g(L)≥0 with g(L)=o(L), observe [−L,−g(L)) and [g(L),L). Take N=floor(L/(2C)) for fixed ε.
Eventually uN>g(L), so the test is measurable there. For its two probabilities p,q, mutual information in nats is ≥p log(1/q)−log 2
by partition into success and failure (infinite if p>0 and q=0). Divide by log L, take liminf, then ε↓0. The liminf is **at least one**.
For a fixed sufficiently small ε this also gives a positive logarithmic coefficient across some proportional gap g(L)=cL, 0<c<u/(2C).
Taking ε summably small along a sequence and L large enough that q is summable and uN→∞ gives an eventual-success event of P-mass one and Q-mass zero.
It lies in the joint exterior tail ⋂_R σ(observations at |x|≥R), separating the laws even after deletion of any bounded gap.
Hence mutual information across every fixed gap is infinite. The separating event is P-trivial and need not give a nontrivial one-sided tail.

Step 11 [uses 8,10]. Any conditionally independent observed past–future representation across the gap by a countable state gives a countable mixture
of products dominated in absolute continuity by Q, impossible. More generally finite mutual information through a separating state fails by data processing.
Even half-line strong mixing fails for the observed process. A single T has strictly positive mean difference for ε<1/6, and clipping its future factors
at a fixed large threshold preserves this by L¹ convergence. Under arbitrary R_d these bounded product tests retain the difference across gaps ≥2ud.
A pair of bounded factors has covariance bounded by four times their sup norms times the half-line mixing coefficient, by integrating indicator covariances.
In particular any discrete separator for the two growing blocks needs entropy ≥(1−o(1))log L by Step 10.
No claim about arbitrary continuous hidden states or finite Kolmogorov–Sinai entropy rate follows from infinite past–future information.

## 3. Prime selection and local coding (same theorem)

Step 12 [uses 4]. Throughout, strong mixing means α(n)→0, where α(n) is the supremum of absolute event covariances between indices ≤0 and ≥n.
Consider any stationary row of integer subcounts 0≤Y_{d,i}≤X_d([i,i+1)), i∈Z, for each d in an unbounded sequence.
Suppose its half-line strong mixing coefficient α_d(floor(ηd)) tends to zero for each η>0. Along any subsequence with d E Y_{d,0}→θ∈[0,m],
Σ_{i=0}^{d−1} Y_{d,i} converges in law to Poisson(θ). Indeed choose gaps r_d=o(d) with α_d(r_d)→0 by a diagonal choice.
For fixed J take J blocks of floor(d/J)−r_d cells separated by these gaps, discarding o(d) cells at expected cost o(1).
For a block sum V, E V→θ/J and E[V(V−1)]≤m²/J² by the original exact product pairs.
Replacing sums by hit indicators costs at most m²/(2J) in probability over all blocks, and hit probabilities differ from means by at most m²/(2J²).
The joint indicator law differs from its product by o(1) at fixed J, by telescoping each of 2^J atom probabilities with error ≤(J−1)α_d(r_d).
Hence the limsup total variation distance to Binomial(J,θ/J) is ≤m²/J for J>m. Let J→∞, using the elementary binomial limit.

Step 13 [uses 4,12]. The full sum has the fixed unit-count law by R_d. It stochastically dominates Poisson(θ).
Moreover m−θ≥exp(−θ) since a missed block of d cells requires at least one residual point. Thus limsup d E Y_{d,0}<m.
If the unit count has any finite a.s. cap, d E Y_{d,0}→0. These conclusions apply to counts certified by local rules of radius o(d)
from a stationary strongly mixing source: the row coefficient is bounded by the source coefficient at the separation minus twice the radius.

Step 14 [uses 4,13]. Let Ψ be a stationary strongly mixing sequence of submultisets of the unit-cell mark multisets of Φ with mean δ points per cell.
Its cell intensity on marks is h Haar with 0≤h≤m. For primes p the selected row has p E Y_{p,0}=p∫_{pK}h.
With H=Σ_{p≤x}1/p, their average weighted by 1/p is ∫h (Σ_{p≤x}1_{pK})/H → δ.
Indeed the normalized sum has Haar mean one and variance ≤1/H by independent prime coordinates. H diverges since
∏_{p≤x}(1−1/p)⁻¹ dominates the harmonic sum through x and its log is H+O(1).
Some subsequential limit θ is ≥δ. Hence the unit count dominates Poisson(δ) and m−δ≥exp(−δ) by monotonicity of t+exp(−t).
In particular under any finite cap every such subcollection is empty a.s.

Step 15 [uses 13,14]. There is no finitary factor from a stationary strongly mixing sequence, including iid, producing the full cell mark multisets.
Precisely, require shift-equivariant local rules of radius r that certify the exact multiset or abstain, with abstention probability tending to zero.
Blank abstentions. For fixed r the resulting subcollection has strongly mixing mark multisets and mean δ_r→m by integrability,
contradicting Step 14. This needs no moment bound on the coding radius. Separate radii for each finite mark quotient do not by themselves certify the full output.
Even if only X_d([i,i+1)) is certified by a separate finite radius R_{d,i}, those radii cannot be uniformly integrable in d.
Otherwise one could take r_d=o(d) with d P(R_{d,0}>r_d)→0 by choosing a slowly decreasing fraction of d (first fix each fraction).
Blank uncertified counts at radius r_d. For Z=X_d([0,1)), d E[Z 1_{R_{d,0}>r_d}]≤d P(R_{d,0}>r_d)+m²/d by Z≤1+Z(Z−1).
The resulting local row would have scaled mean tending to m, contradicting Step 13.

Step 16 [uses 3,10,13–15]. OPEN_W35A_DIL_EXISTENCE remains open, including the possibility of a finite cap.
A cap controls entropy of the unit count only. A long total can take up to BN+1 values on N cells and real positions need not have finite discrete entropy.
The verifier certifies the finite law and stress-tests finite inequalities, without simulating the infinite-process limits.
