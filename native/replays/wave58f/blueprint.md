# Wave 58F · Which spatial information must survive prime selection?

## THM_W58F_LOCATION

Step 1 [hypotheses]. Φ on ℝ×K, K the profinite integers with Haar probability H, is locally finite and real-stationary,
with μ=m dx H(dn), 0<m<∞, and **exact ordered off-diagonal second factorial measure μ⊗μ**. Positions are therefore simple.
For every prime p, R_p retains pK and divides both coordinates by p, preserving law. Independently retain points with
probability ρ>0 and add independent Poisson noise of intensity ν dx H, 0≤ν<∞. This observation commutes in law with R_p.
Write X,Y for the original and observed **unmarked** positions. No cap, cover or ergodicity is needed for Steps 2–11.

Step 2 [uses 1]. For δ=2^(−j), j≥0, let X_i,Y_i be the counts on successive δ-cells. Put
`J_j = lim_n I(X_[0,n);Y_[0,n))/(nδ) = (h_seq(Y_i) − H(Y_0|X_0))/δ` in nats per length.
All count entropies are finite by comparison with a geometric distribution of the same mean. Conditional on X the channels
are independent and each depends only on X_i. Block entropy divided by block size converges by subadditivity.
J_j increases under refinement by data processing on equal physical blocks. It is at most the entropy rate of the vector
of X-counts in one unit, hence at most h(X,θ₁)≤h(Φ,θ₁), with θ₁ spatial shift by one. The bound follows also for countable
finite-entropy partitions by truncation. With no noise or deletion J_j is exactly this vector rate.

Step 3 [uses 2]. Subdivide each δ-cell into 2^s parts. Let A_i,B_i be its true and observed count vectors and C_i=Y_i.
Then
`δ(J_{j+s}−J_j) ≥ I(A_0 ; B_0 | C_0, Y outside cell 0)`.
Indeed the block difference before normalization is I(A_block ; B_block | C_block), since coarse observations
depend only on coarse true counts. Expand in B_i. In each term H(B_i|earlier B, all C) can only decrease on adding
the entire exterior Y, while the subtracted entropy already equals H(B_i|A_i,C_i) by channel independence.
Translation also allows an arbitrary deterministic origin. Write E for this unmarked observed exterior.

Step 4 [uses 1,3]. Restrict the conditional information to X_0=C_0=1 by first splitting off X_0, a function of A_0.
Given X_0=1 the probability of C_0=1 is a=e^(−νδ)(ρ+(1−ρ)νδ), regardless of E or the true location bin Z.
Given these two ones, B_0 reports Z with independent branch probability t=ρ/(ρ+(1−ρ)νδ), otherwise a fresh uniform bin.
Revealing the branch can increase information by at most its binary entropy H₂(t). Thus
`δ(J_{j+s}−J_j) ≥ P(X_0=1) a [t H(Z | E, X_0=1) − H₂(t)]`.
Here P(X_0=1)≥mδ−m²δ² by exact pairs. The largest posterior bin probability is ≥exp(−posterior entropy).
Consequently a deterministic guess from E under X_0=1 has error ≤H(Z | E, X_0=1), uniformly bounded above by
`C (J_{j+s}−J_j + (j+1)2^(−j))` for large j, with C independent of s. Indeed 1−t=O(δ), a t→ρ.

Step 5 [uses 1,4]. Sample one candidate (x,n) in a fixed bounded interval I of positive length by summing over its points
and normalizing expectation by m|I|. This Campbell probability gives uniform x independent of Haar n.
Fix any bounded interval G containing I. Choose integer k≥0 so that a window of length 2^k centered at G contains G.
For 2^l≤p<2^(l+1), take j=l−k and a window W of length pδ centered there. In R_p coordinates W/p is one δ-cell.
Use Step 4 to guess one of its subbins from the observed pK positions outside W alone, divided by p.
Conditional on p|n, the guessed midpoint in physical coordinates misses x by more than 2^(k+1−s) with probability at most
`C_G (J_{l−k+s}−J_{l−k} + (l+1)2^(−l))` for l sufficiently large.
Indeed in the Campbell numerator the unique-hit errors cost at most mδ times Step 4's bound and multiple hits at most
m²δ² by the scaled factorial moment. Divide by m|I|/p. Constants can depend on I. No independence across p is used.

Step 6 [uses 5]. If h(X,θ₁)<∞ this even gives **exact** position guesses with conditional error o(1) as p→∞.
For fixed p bound the bin error uniformly in s by replacing J_{j+s} by sup J. For the conditional law of the unique
hit given E, maximum nested bin masses decrease to the largest atom mass (zero if diffuse). Indeed arbitrarily fine
bins of mass ≥b>0 have a subsequence converging in location, forcing an atom ≥b there. A largest positive atom
can be selected measurably by listing conditional quantiles at rational probabilities in (0,1) and taking the first
maximizer of atom mass, with a fixed default. Bounded convergence gives the same error bound for exact guessing.

Step 7 [elementary prime weights]. For x≥2, Σ_{p≤x} log(p)/p = log x + O(1).
Indeed primes in (n,2n] divide binomial(2n,n)≤4^n, so dyadic summation gives Σ_{p≤x} log p=O(x).
In log(floor(x)!) the first powers therefore contribute x Σ log(p)/p + O(x), higher powers O(x) by
Σ_{n≥2} log(n)/(n(n−1))<∞. Integral comparison finishes. Thus each dyadic prime range l has bounded log(p)/p weight
and Σ_{2^a≤p<2^b} 1/p ≥ ((b−a)log 2−O(1))/(b log 2).

Step 8 [uses 5,7]. Suppose liminf J_N/N=0. For any fixed s, the sum of J_{l−k+s}−J_{l−k} over large l≤N−s
is ≤s J_N by telescoping. For each fixed threshold ε>0 the dyadic ranges with increment >ε thus number o(N)
along a subsequence. Even after discarding these, the remaining primes have divergent reciprocal sum.
Indeed in [N/2,N−s] the discarded weight is o(1) in reciprocal units by Step 7, and the whole range has weight
bounded below. Use disjoint such ranges. For each s≥1 choose finitely many good primes at ε=2^(−s)
so large that (l+1)2^(−l)≤ε, with total reciprocal weight between s² and s²+1.

Step 9 [uses 5,8]. Among those primes dividing n take the median of their guesses (default zero).
The number selected has mean L equal to the reciprocal weight and variance ≤L by Haar CRT.
The expected number of inaccurate guesses is ≤2 C_G L 2^(−s). By Chebyshev and Markov, except with probability
≤4/L+8 C_G 2^(−s), a strict majority is accurate. These errors are summable. The medians converge a.s. to x.
Thus x is determined by **just the candidate prime flags and the noisy prime-selected position rows outside G**.
One may impose any fixed lower prime cutoff. No candidate position or other local information is supplied.
Conditional location law is a point mass. Against the reference uniform x independent of the joint input the graph
is null, so mutual information is infinite. If recovery fails then liminf J_N/N>0, forcing infinite KS entropy
already on unmarked positions. The rate conclusion concerns information with the signal, even with clutter.

Step 10 [uses 2]. There is a separate one-sided obstruction even with marks entirely discarded.
For any integer L≥1 let A,B be the vectors of δ-counts of X,Y on [0,L), D the entire unmarked observed past.
Then I(A;B|D)≤L J_j since H(B|D)≤L h_seq(Y_i)/δ by the chain rule and the limit of finite pasts,
and H(B|A,D)=H(B|A). If h(X,θ₁)=0, conditional independence forces the law of B given A to be fixed given D.
It determines A by its vector of means ρA+νδ. Thus the noisy past determines the whole true future on all dyadic grids.

Step 11 [uses 10]. If h(X,θ₁)<∞, let F denote all true points in [0,L) retained and no clutter there.
Revealing F costs ≤log 2, and B=A on F. Hence
`P(F) H(A|D,F=1) ≤ L h(X,θ₁)+log 2`.
As j increases these entropies converge to expected negative log conditional atom mass by nested partitions
and monotone convergence. Thus even given only the noisy **unmarked past**, the true block has countably supported
conditional law: weighting by P(F|X,D)=ρ^(X([0,L))) exp(−νL)>0 preserves conditional null sets.
With cap B₀ on unit counts the original conditional entropy is at most (L h+log 2) exp(νL) ρ^(−LB₀)
by cross-entropy comparison against the conditional law on F. These one-sided tests need no dilation.

Step 12 [uses 1]. Finite positive marked entropy cannot be excluded separately from zero in this class.
From any solution of finite marked entropy h, preserve its positions, all valuation flags, any cap and cover, and μ⊗μ.
Independently per point multiply its mark by a unit with components independent signs at r fixed odd primes,
+1 elsewhere, each negative with probability t∈[0,1/2]. This preserves Haar for each fixed sign vector and commutes
with selection and division. Entropy h_t≤h+mr H₂(t) by adjoining independent bit lists ordered inside each unit cell.
Indeed include the cell count (finite entropy) in each approximating partition of the base, then use the conditional
list entropy on blocks. At t=1/2, the r signs of the first nonzero digits (choose one residue in each ± pair)
are iid fair bits conditional on positions. Therefore h_{1/2}≥mr log 2 by the cell lists, whose entropy is finite.
Coupling two t values by common uniforms, the flips are iid given the original Φ, with mean conditional
entropy mr H₂(|t−t′|) per cell given counts. Adjoining flips to either output recovers the other, so this also bounds
|h_t−h_t′|. Hence every finite rate ≥h occurs. Infinite independent fair signs give infinite marked entropy.

Step 13 [uses THM_W35A_ADELIC_LATTICE]. For unmarked entropy there is a different barrier if no cap is required.
Take the audited lattice process at any intensity λ>0 with a box section. Its entire marked action has entropy zero.
Indeed the base (g,c) is fixed and each fiber is translation on a compact metrizable abelian group with Haar probability.
For any finite partition on a fiber, choose disjoint compact cores losing mass <ε and partition into sets of diameter
below their pairwise distances in an invariant metric. Given the starting set, each iterate's label is predictable
except on the lost mass, so the rate is ≤H₂(ε)+ε log(number of labels) for small ε, then zero.
This gives zero globally: for block length n approximate conditioning on the base by finite base partitions, which cost
zero rate since invariant. Subadditivity bounds the rate by conditional n-block entropy divided by n, tending to zero
by bounded convergence. Apply to arbitrary finite partitions.

Step 14 [uses 1,12,13 and THM_W35A_ADELIC_LATTICE]. Independently retain lattice points with probability u∈(0,1].
The resulting process has full dilation, exact product pairs and intensity a=λu. Superpose it independently on any
Step 1 process, or on the empty process. Mixed pairs factor and each selection respects independence. Cover, if present,
persists. In either marked or unmarked entropy the increase is exactly λH₂(u). Indeed adjoining the parent lattice
costs zero by subadditivity. With that parent one recovers precisely the retained lists by matching positions
(no independent coincidences by diffuse intensity), hence the initial process too. The parent plus lists has rate
λH₂(u) by the list calculation of Step 12, independent of the initial process, so rates add by product partitions.
At any fixed added a>0 this ranges continuously from zero to infinity as λ goes from a to infinity (all finite values).
Thus without cover all finite rates occur at fixed intensity. A finite-entropy cover would yield every higher finite
rate at arbitrarily small positive intensity cost, still below two if initially below two. This construction gives no cap.

## BARRIER_W58F_CROSSING

Step 15 [grid assumptions]. Work on [0,6) or [0,12), mesh 1/q, with grid stationarity, additive nonnegative integer
counts, μ=m dx H, **exact ordered off-diagonal second factorial measure μ⊗μ** on grid atoms, m<2, and 1 through B
points of dK per sliding length d. Use levels 1,3 with equal unit-normalized laws, required by compatible R₃.
For the unmarked relaxation keep level 1 only. For unit count U, E[(U−1)(U−4)]=(m−2)² forces B≥5.
At B=5 write p_i=P(U=i), so p₁>0 and 4p₅=(m−2)²+2(p₂+p₃).

Step 16 [uses 15]. At level d with 2d within the horizon put Q=dq, let i,j count adjacent length-d windows.
For r=2,3,4 put c_r=½ 1{min(i,j)<r<max(i,j)}+2(1{i=r}+1{j=r}). The exact LP dual rows in verify.py give
`E c_r ≥ (−3+5m−m²)/24, (5−2m+m²)/48, (5−4m+m²)/16` respectively, each ≥m²/64 on [1,2].
Indeed on the 25 atoms they minorize c_r by linear forms in 1,(i+j)/2,((i)₂+(j)₂)/2,ij of means 1,m,m²,m².
Either crossing direction visits r at an interior mesh time or needs ≥2 entering (respectively exiting) points
in one strip. Each strip costs ≤m²/(2Q²) by the factorial moment. Hence (Q+3)p_r ≥ m²(1/64−1/(2Q)).
All five counts are mandatory for Q>32, including d=3,q=12. For a real process with exact μ⊗μ, unit jumps follow since
pairs at displacement zero or one have zero measure. Passing Q→∞ alone loses the quantitative bound.

Step 17 [uses 15]. The level-1 relaxation attains B=5 even simultaneously for every q on the twelve-unit horizon.
Draw one of 99 weighted words in verify.py, rotate uniformly on 192 bins, jitter each occurrence independently and
uniformly in its width-1/16 bin, then rotate the circle by an independent uniform phase. Each cyclic gap in bin indices
is ≤15 and each five-step span is ≥17, giving strict unit cover and cap. The replay checks bin means m/16 at m=199/100
and all ordered distinct-point products (including within-bin factorial pairs) equal to (m/16)² after rotation.
Jitter gives exact product pairs on the circle. Independent Haar marks preserve μ⊗μ but fail R₂ by positive odd-only
probability. Rational meshes have rational laws by integrating piecewise polynomials with rational breakpoints.
This blocks all position-only crossing tests on this horizon. Fresh joint marked feasibility, finite-entropy covers
and existence under full dilation remain open. The replay checks finite arithmetic, not the entropy limits.
