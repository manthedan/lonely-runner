# Wave 56F · A single mark against the remote configuration

## THM_W56F_PALM · Prime selection turns absolute continuity into Poisson deletion

Step 1 [hypotheses]. Let Φ on ℝ×K, K the profinite integers with Haar probability H, be locally finite, real-stationary with
intensity μ=m dx H(dn), 0<m<∞, and **exact ordered off-diagonal second factorial moment measure μ⊗μ**.
Thus positions are distinct a.s. and deterministic endpoints null. Suppose selection of pK and division of both coordinates
by p preserves law for p in any prime set D with divergent reciprocal sum. Write R_p for this map and P for the process law.
All primes qualify by Euler's product (the partial product dominates the harmonic sum and its log is Σ1/p+O(1)).
Observe by independent retention ρ∈(0,1] and independent Poisson noise of intensity ν dx H, 0≤ν<∞. This commutes in law with R_p.
Use either (I) the whole exterior and a candidate's full mark n or (II) the left exterior and just its flags (1_{p|n}) for p∈D.
Right follows by reflection. All spaces below are standard Borel. No mixing, entropy or ergodicity hypothesis is imposed.

Step 2 [uses 1]. Sample a point (x,n) in [0,1) by summing over points and dividing expectation by m (Campbell probability).
With Ψ the remaining configuration translated by −x, the law is dx C(dn,dΨ), where C is reduced Palm probability with mark marginal H.
Indeed the corresponding unrestricted measure factors by translation invariance in x, and C has environment intensity μ by the exact product pairs.
Consequently conditional on p|n, (n/p,R_p Ψ) has law C by applying R_p to the unrestricted formula (the spatial Jacobian cancels 1/p).
Under Campbell observe the remaining process in **original** coordinates with Step 1 noise on |y|>r in I or y<−r in II, integer r≥1.
Project to the candidate data specified in Step 1 and this observation, forgetting x. Reference is independent Haar candidate data
and the same observed restriction of P. Let A_r pull back the absolutely continuous part, i.e. the complement of a reference-null
support of the singular part. These events increase modulo Campbell null sets since absolute continuity survives restriction.

Step 3 [uses 2]. Take A=limsup A_r, λ=Pr(A). A is unchanged by bounded edits to the observation, for fixed candidate.
Given (x,n,Ψ), A has conditional probability zero or one by independence of channel randomness on disjoint unit strips
(the exterior tail is independent of every finite set of strips, hence of itself). So A can be used as a latent indicator.
With sums over p∈D up to M, put L=Σ1/p and W(n)=Σ1_{p|n}/L. Under H, E W=1 and Var W≤1/L by CRT.
For bounded measurable F the measures `ν_M(F)=L⁻¹ Σ E[1_A 1_{p|n} F(n/p,R_p Ψ)]`, are dominated by C by Step 2. Their masses tend to λ.
Extract a subsequence converging on all bounded measurable tests to ξ≤C by weak compactness of the densities in L²(C).

Step 4 [uses 1–3]. We claim that ξ in I, or its environment marginal restricted to y<0 in II, is respectively
`h(n,Φ) H(dn)P(dΦ)` or the negative restriction of `h(Φ)P(dΦ)`, with h≥0 spatially translation invariant modulo null sets.
First test ν_M through the channel on finitely many interval × mark-cylinder counts away from zero, on the indicated side(s),
also retaining n/p in I. Use bounded tests of norm ≤1. By Step 3 we can use the same channel as in A_r and scale its output.
Replace A by A_r at limsup cost ≤Pr(A∖A_r) by W→1 in L². Replace centering at x by centering at zero:
in scaled coordinates the displacement is ≤1/p, so by Step 2 and channel intensity the expected boundary error conditional on p|n
is O(1/p) for each fixed test, before imposing A_r. Finitely many small primes have vanishing weight.
Now the tests pull back entirely outside the cutoff r, and use only the Step 2 projected data (in II discard the output candidate).

Step 5 [uses 4]. Hence integrate against the Step 2 reference times the nonnegative integrable density of A_r on those data.
Approximate it in L¹ within ε by a bounded nonnegative f depending on the candidate and a bounded observation region
(by truncation and finite-region conditional expectations). The limsup error is ≤ε: for the unbounded density, its candidate marginal
is bounded by the Haar data law, so the marginal of the absolute approximation error has bounded density, and W→1 in L¹.
For large p the channel test and f use disjoint regions. Conditional on the original reference Φ and n, replace f by its channel mean b(n,Φ).
Thus we are testing the channel on images of b H×P under selection, division and harmonic averaging as in Step 3,
forgetting the candidate in II. These latent image densities are bounded by ‖b‖∞ by invariance of the reference.

Step 6 [uses 5]. Take a further weak L² subsequence for these bounded densities. Every limit is spatially invariant:
fixed original shifts s move scaled endpoints by only s/p. In the pairing with a pulled-back local test one may
replace b by its spatial average over [0,T] at o(1) cost for fixed T, by the endpoint estimate of Step 4 under the reference.
As T→∞ these averages converge in L² to the invariant projection b₀: differences of a function and its fixed translate average to zero,
and their closed span has invariant orthogonal complement. The substitution error is bounded in limsup by the L¹ approximation error
using W and boundedness as in Step 5. Each image of b₀ is invariant since scaled shifts lift to original shifts by pt.
This proves invariance on generating local tests and hence on the whole space.

Step 7 [uses 4–6]. The observed limit is therefore approximable in total variation by channels of invariant densities:
the error bound Pr(A∖A_r)+ε holds uniformly on the generating cylinder algebra, hence for all events by measure approximation.
To see closure take approximants with errors tending to zero. For an invariant density g the observed density is E[g|observation]
(including n in I). In fact g itself is measurable from that observation modulo null sets, even in II.
Indeed bounded local latent tests can be approximated in L² by channel means of bounded local observed tests on the same region.
For a finite disjoint partition with latent counts k_i and observed counts v_i, the conditional mean of ∏t_i^{v_i}, 0<t_i<1,
is a positive constant times ∏(1−ρ+ρt_i)^{k_i}. Orthogonality gives an absolutely summable signed array whose power series vanishes
on an open box, hence coefficientwise by successive one-variable uniqueness. Candidate indicators in I may be included.
Approximate a bounded invariant function by such a mean. Average the corresponding observed test over many disjoint translates
on the available side, keeping the candidate fixed. The mean error in L² does not increase by invariance and the centered channel errors
average to zero by conditional independence. Truncation gives the assertion for integrable g. Thus the observed L¹ distance equals
the latent L¹ distance. Completeness gives a nonnegative invariant limiting density h of mass λ.
Finally the channel is injective on finite measures on the observed domain by the same power series argument applied to count laws.
There is no point at zero under C by Step 2. This proves Step 4's claim.

Step 8 [uses 2–7, case II]. Suppose unit counts are a.s. bounded by B. All rational windows obey this bound simultaneously.
Let K₋ be the supremum over rational unit windows strictly in the past. Under P it equals the global rational supremum a.s.:
for each integer threshold, occurrence somewhere but with a finite leftmost extent would give a finite real infimum with translation-invariant
subprobability law, impossible. Rational tests suffice by small shifts of half-open windows and local finiteness.
Consequently at every point x the preceding open unit interval holds strictly fewer than the past supremum:
otherwise include x too by a small shift, exceeding the global supremum. This holds under C on the punctured past by Campbell.
But under any nonzero invariant hP there is positive mass of equality at the deterministic window (−1,0):
some rational window attains the finite global supremum with positive mass, then use stationarity and diffuse endpoints.
Domination ξ≤C now forces λ=0. Thus even one candidate's flags against the noisy remote past have purely singular Campbell law.
This needs no cover. With unit cover, even the single cell's multiset of flags versus that past is singular to the product:
test for any flag vector in the singular support with the observed past. Under independence the expected hits are zero by intensity.
Thus mutual information is infinite at every fixed gap. A countable product mixture would be dominated in absolute continuity
by the product of its marginals, since both factors of every positive-weight term are dominated separately.

Step 8a [uses 2–7, case II, unit cover without cap]. Here h≤1. Represent 1_{h>1} under P by a past function b:
approximate by [0,1]-valued local functions with summable L¹ errors, averaging each over translates wholly in the past
on a translation interval of length j→∞. By invariance errors stay summable. The limsup is unchanged by every fixed shift
(error ≤2|shift|/j) and bounded edit. Thus E_C b=E_P b by Campbell on [0,T), since Φ([0,T)×K)/(mT)→1 in L² by exact product pairs.
So E_P bh≤E_C b=E_P b by domination, proving h≤1. For v(t)=P(void on (0,t)), counting the first hit gives
−v′(t)=m C(past void of length t)≤m(v(t)+1−λ) a.e. by Step 4 and C−ξ of mass 1−λ (v is absolutely continuous by intensity).
As v(0)=1 and v(1)=0, integration gives 1−λ≥1/(exp(m)−1). Thus at every cutoff a product-null flag test as in Step 8
has positive expected hits, hence positive probability and infinite single-cell mutual information even without a cap.

Step 9 [uses 2–7, case I]. The full absolutely continuous part of C relative to H×P is exactly ξ=h H×P.
Indeed it dominates ξ and its mass is ≤λ since sampling independent x, undoing the centering and observing preserves absolute
continuity relative to the Step 2 reference. Thus A coincides a.s. with membership in that full part under Campbell, even with noise.
Use the noiseless A as a point color O (ordinary), testing each n against the uncentered exterior.
For precision repeat Steps 2–7 on each integer unit cell with the same origin for cutoffs, starting r beyond that cell.
Only the displacement bound changes to (1+|cell index|)/p. At each r take the union of singular supports for all cells
inside the cutoff, still reference-null. This preserves every such cell's AC part and captures its singular part.
Thus the common limsup equals the centered AC criterion almost surely on all points, by the Campbell formula on each cell.
The complementary color S and O are unchanged on surviving points by bounded edits. In the noisy version the same union gives the same colors a.s.

Step 10 [uses 9]. Write θ_x for recentering at x. For any nonnegative test F the resulting deletion identity is
`E Σ_O F(x,n,Φ−δ_(x,n)) = m ∫ dx H(dn) E[h(n,Φ) F(x,n,Φ)]`
by Campbell and h(n,θ_x Φ)=h(n,Φ) almost everywhere. Choose h as an L¹(H)-valued function unchanged by bounded edits:
approximate it in L¹ by bounded local functions and average each over [0,T] with T so large that the effect of edits on [−j,j]
at stage j is ≤1/j uniformly (only translates meeting the edited interval matter). Use summable approximation errors,
possible by invariance, and take the L¹(H) limit, zero if absent. This gives the required version.

Step 11 [uses 10]. Given h and the entire S configuration, O is Poisson with intensity m dx h(n,Φ) H(dn).
Indeed apply deletion on each of finitely many disjoint bounded sets to the indicator of a remaining O count vector k
times any bounded test of h,S. These variables survive deletion. Conditional probabilities satisfy `(k_i+1)P(k+e_i)=rate_i P(k)`, giving independent Poisson counts by normalization. Thus if Φ covers, S alone covers:
conditional O void on a unit window has strictly positive probability. Apply this on rational windows, then use local finiteness.
In particular one uncorrupted unit cell versus the noisy two-sided exterior is singular to the product even without a cap,
by testing for an S mark as in Step 8 (the liminf of the reference-null supports is reference-null). This decomposition does not assert that S inherits dilation invariance.

## BARRIER_W56F_SPECTRUM · The count subspace can miss eigenfunctions even under a cap below intensity two

Step 12 [uses Step 1 moment hypotheses only]. Exact ordered off-diagonal second factorial measure μ⊗μ gives centered count
inner product ∫fg dμ for real simple tests, in particular covariance m|I∩J|/lcm(d,e) for dK,eK. Thus their full marked
linear space closes to a copy of L²(μ) with spatial shifts, Lebesgue spectrum by Fourier transform. This need not extend to products.

Step 13 [uses THM_ADJACENT_JITTER, THM_EXACT_JITTER]. Use the uncompressed eighth-bin construction of those proofs,
including the eight cluster templates (c,w), D₀=83880. Replace Poisson parents by independent-of-jitter parents on randomly phased
width-four cells with count probabilities (1−r+r²/2,r−r²,r²/2) for 0,1,2, r=4Σc/(64D₀). Place uniformly and independently
within each cell, choosing types proportionally to c and child offsets as in the templates. Give all output points Haar marks.
All prescribed random inputs within one cell are independent apart from stated conditioning. For each of the jitter and parent arrays
independently supply the cell seeds by U_i=Σ_{j=0}^7 a_j i^j modulo one with independent uniform circle coefficients.
One seed supplies any finite list of independent uniforms by splitting binary digits. Use independent uniform phases.
These arrays are stationary by triangular coefficient shift and any eight distinct seeds independent by surjective Vandermonde maps.
Jitter cell i uses its own seed and the sign from i+1. Thus all required one- and two-point laws persist, including independent marks:
at most four seeds for jitter pairs, two for parent cells. Parent factorial pairs are product since E(N)₂=r² and EN=r.
The same-parent repair and compression by 8/15 therefore give exact μ⊗μ, m=945435/477184<2 and strict unit cover.
A precompression interval of length 15/8 meets ≤3 jitter cells and possible parents span length ≤15/8+2<4,
so at most four parents of ≤24 children each give total cap 99. R₂ fails: over length 15/4 all jitter marks can be odd
and all relevant parent cells empty with positive probability (≤6 jitter seeds and ≤3 parent seeds suffice).

Step 14 [uses 13]. Time-one entropy is zero: its 32nd power advances the two arrays by 60 and 15 cells, fixing phases.
For each fixed rectangular mesh of coefficient and phase coordinates, the first N iterates cut the cube by polynomially many
hyperplanes since shifted coefficient matrices grow polynomially. In fixed dimension the number of regions is polynomial
(add each plane and induct on dimension), so block entropy is O(log N). Refining meshes generate, giving zero entropy
for this power and thus time one and its factor (any finite partition is approximable in conditional entropy by a fine mesh).
Yet conditional on jitter phase the product of counts on [0,1/32) and [1/2,17/32) before compression has nonconstant mean:
jitter pairs contribute zero in one cell and positive mass with a boundary just below 3/8 (bins 5,1 have density one).
All other terms have constant mean by independence and uniform jitter marginals. Some nonconstant phase Fourier mode therefore
projects nontrivially onto the process, giving an eigenfunction since projection intertwines translations.

Step 15 [uses 8,8a,11,14]. The verifier checks finite identities, not the measure limits. Full dilation with a finite cap,
finite-intensity existence, finite KS entropy under full dilation and feasibility of a fresh refined cap-five law remain open.
