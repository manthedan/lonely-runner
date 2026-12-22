# Wave 52D · Marked prediction across a gap

## THM_W52D_VOID · Necessary dependence at every finite intensity

Step 1 [uses THM_W35A_HARMONIC_COLLAPSE]. Assume the unit-length model OBJ_W32A_DILATION, full principal invariance and finite positive intensity m.
Only real stationarity is assumed for translations. Write X_d(I) for the count with mark in dK on half-open I, Y_d=(X_d−1)₊, H_d=X_d−Y_d.
Exact product pairs give, for bounded intervals and positive integers,
`E X_d(I)=m|I|/d` and `Cov(X_d(I),X_e(J))=m|I∩J|/lcm(d,e)` by the same-point diagonal.
We prove consequences of zero void probability at length one. Countable rational translates and local finiteness imply no open gap longer than one.
For deterministic endpoints there are no atoms. Thus every specified length-d test passes a.s. by dilation.
Lengths L>0 reduce to one by real rescaling. Zero intensity has void probability one.

Step 2 [uses 1]. For rational a>0,c, write E(a,c) for infinitely many empty tests on
`[(c−a)d,cd)` at level d=2^k, k≥0. This event is invariant under R₂, which shifts the test sequence.
It is invariant mod null sets under each fixed real shift t too, since the expected count on the symmetric difference is ≤2m|t|/d, summable.
On its complement even the initial test is nonempty a.s. Indeed by R₂ invariance the probability of emptiness there is constant in k and tends to zero by bounded convergence.
Real shifts now give nonemptiness at level one for any other fixed right endpoint c′ on that same complement.
Pulling back by R₂ repeatedly gives nonemptiness at every dyadic level there. Hence E(a,c)=E(a,c′) mod null sets, simultaneously for rational parameters.
This argument needs no ergodic assumption.

Step 3 [uses 2]. Set S=sup{a rational positive : E(a,0) occurs}, with empty supremum zero. Then 0≤S≤1.
Fix rational b>0. For any rational a>0 with S−b<a<S the past tests at a are empty infinitely often by nesting.
Yet E(a+b,b) fails. Thus on all sufficiently late such triggers the future test on [0,bd) has a point at level d.
For S=0 use a=0 and trigger always, with the same conclusion.
For any fixed gap g≥0 replace past tests by [−ad,−g) and future tests by [g,bd), treating reversed intervals as empty.
This changes finitely many tests a.s. since the total expected selected count discarded is ≤Σ 2mg/d.
The conclusion holds simultaneously for every rational a in the indicated range, so an existential test over a uses only the two observed sides.

Step 4 [uses 1,3]. Independently retain future points with probability ρ in (0,1], and add independent marked Poisson noise of any rate ν≥0 with Haar marks.
Use rational b>0 with λ=(ρm+ν)b<ρ. For each candidate a select the first trigger with bd>g+1, then greedily take triggers with d′>d²+2d.
In the joint law for at least one a this gives infinitely many trials, eventually with true hits.
To ensure independent retention trials use only the part [max(g,b d_prev),bd) of each future window (first trial starts at g).
Indeed a.s. eventually no level-d point lies in [0,b√d), by summability of mb/√d over dyadic d.
The resulting intervals are disjoint conditional on the original process. Choosing one original point per successful trial and applying the iid strong law gives liminf average observed count ≥ρ.

Step 5 [uses 1,4]. Under the product of the past and observed future marginals, condition on the past.
For any fixed a producing infinitely many trials, observed counts on these now deterministic disjoint intervals have means and variances ≤λ and zero cross-covariances by Step 1, independent thinning and addition.
Chebyshev along square sample sizes and monotonicity of partial sums give limsup average ≤λ. Take the countable union over a.
Thus the two laws are mutually singular even after the indicated observation noise, at every fixed gap.
In particular any nonzero common component forces positive void probability. This covers past and future conditionally independent given a countable state, since each positive-weight product component is absolutely continuous with respect to the product of marginals.

Step 6 [uses 1]. A finite-scale version uses the uncorrupted observations. Let s be the supremum of lengths with positive void probability (0<s≤1 by the first moment and coverage).
Choose 0<b<min(s,1/m), s−b<a<s and p=P(X₁([−a,0))=0)>0. Choose 0<δ<b with mδ<p(1−mb).
For N≤d<2N set A_d=1−H_d([−ad,0)), Z_d=X_d([δd,bd))−m(b−δ).
Since a+b>s, on A_d=1 there must be a hit in [0,bd). Subtracting the expected count on [0,δd) yields
`E A_d Z_d ≥ p(1−mb)−mδ = c > 0`.
This row is linear in the joint Gram entries of 1,X,Y. It pairs observations separated by ≥δN although all raw cross-count covariances vanish.

Step 7 [uses 1,6]. Let P project onto centered L² of the entire marked past and G,H be the Gram matrices of Z_d and PZ_d respectively.
Then 0≤H≤G in PSD order, tr H≥κN with κ=c²/p by Cauchy against A_d, and G_de≤mb gcd(d,e)/N.
Since Σ gcd(d,e)²≤Σ_{j≤2N} j² floor(2N/j)²≤8N³, tr H²≤tr G²≤8(mb)²N (eigenvalue monotonicity).
At least κ²N/(32(mb)²) eigenvalues of H are ≥κ/2, by discarding the rest from the trace then applying Cauchy.
In particular a latent variable making the past and that future block conditionally independent must have at least this many states if finite, by factoring conditional expectations.
The result excludes sublinear prediction rank across these macroscopic gaps, without a third moment or multiplicity hypothesis.

Step 8 [independent void criterion, direct proof]. Consider a finite or countable superposition of real affine unimodular lattices of dimensions n_i≥2, projected longitudinally through fixed measurable transverse sections S_i with Σ vol(S_i)<∞.
Conditional on the entire list of linear lattices each individual phase projects to uniform measure on its own real torus. No independence of phases is needed.
Assume for each finite prefix and every B≥1 the joint support contains the tuple of diagonal lattices with longitudinal entry B and all other entries B^(−1/(n_i−1)).
This allows one common random lattice in equal dimensions, dependent phases, and non-Haar bases. Independent Haar bases qualify by full support.
Fix a bounded interval of length L>0. Take a prefix of size r≥1 and truncate its sections to bounded boxes so that all discarded volume, including the tail, is below 1/(4L).
Conditional expected discarded hits are below 1/4 by integrating the lattice sum over each fundamental domain and translating its tiles.
Choose B>8rL, B≥1. On the retained bounded region of each layer the last row of the inverse basis has image diameter ≤L/B at the diagonal.
By continuity on the bounding boxes this diameter stays below 1/(4r) in open basis neighborhoods projecting to lattice neighborhoods.
A retained hit requires the corresponding uniform phase coordinate mod one to be in this projected interval.
With positive probability all bases are in these neighborhoods. There the union bound gives conditional void probability >1/2. An empty family or L=0 is immediate.
This extends the independent-layer argument directly, without assumptions on marked pairs or dilation.

## BARRIER_W52D_GRID · Sharp cap below intensity two for a finite divisor system

Step 9 [definition]. On [0,6) use every nonempty interval with integer endpoints and D={1,2,3,6}. Use all simultaneous counts, including both prime selections and their intersection.
Require integer additive counts on cells and Boolean mark atoms, nonnegative on those atoms, invariant in law under grid translations wherever defined.
Impose Step 1's mean and covariance formulas as axioms, and 1≤X_d(I)≤B at length d. Longer windows inherit coverage.
Require equality of single-count laws whenever |I|/d agrees, and the following joint quadratic dilation system.
Take V=(1, all X_d(I), all Y_d(I)), require G=E VVᵀ PSD, and identify all Gram entries under simultaneous pullback (d,I)↦(rd,rI) for integer r whenever the indices fit, allowing common translations.
For any cell additions, adjacent differences or nested-divisor increments use the corresponding row matrix C, so the joint increment Gram is CGCᵀ.
For example X_d−X_e and Y_d−Y_e for the same I and d dividing e are nonnegative, as is X₁−X₂−X₃+X₆.
Include products of all such nonnegative rows and all pointwise quadratic inequalities on the admissible integer counts.
This tests full second-order scaling of the listed variables, without requiring full vector-law scaling.

Step 10 [uses 9]. At m<2 the minimum possible integer cap in this system is exactly five.
If B≤4 then E[(X₁−1)(X₁−4)]=(m−2)²>0 on a unit cell, impossible.
For sufficiency take m=19/10. Draw one of the 84 positive rational rows in verify.py with its displayed probability and uniformly rotate and optionally reflect its six cells (12 equiprobable operations).
Each digit 0,1,2,3 is one point with divisibility mask neither, two only, three only, both respectively.
This is a joint probability law, hence certifies PSD and every pointwise inequality, including products involving increments.
Its orbit construction gives grid stationarity. The masks give actual Boolean atoms. If desired assign independent conditional Haar marks within the atoms.

Step 11 [uses 9,10]. The replay expands 990 distinct outcomes and uses a common integer denominator.
It checks all cyclic length-d tests for every d, every single-count histogram (15 normalized lengths), all 24 elementary means and their 24² joint moments.
Additivity extends the latter to all intervals. The Gram test compares all lower triangles on the available source domains [0,6/r), for r=2,3,6 (matrix sizes 25,13,3 including constants).
Translation handles any common offset. Every other nontrivial integer dilation has no compatible indices. These 422 comparisons include mixed X,Y and Y,Y across divisor levels.
Thus even exact excess correlations subject to those scaling identities, together with a positive law on the grid, cannot force m≥2 or rule out B=5 there.
A negative control separates full vector laws. The pattern (4,1,5) on three consecutive unit cells has positive probability, but the three consecutive length-two counts at divisor two never have this pattern (all outcomes checked).
This specific witness therefore fails full joint dilation already on the grid. No extension to fractional cells or larger divisor families is claimed.

Step 12 [uses 1–11]. OPEN_W35A_DIL_EXISTENCE remains open, including finite caps ≥5. The finite law is a barrier only for Step 9.
The infinite-scale obstruction uses dependence across spatially distant regions. The checks of finite Gram bounds and diagonal neighborhoods in verify.py illustrate the analytic arguments of Steps 1–8, not a finite verification of infinite-law assertions.
