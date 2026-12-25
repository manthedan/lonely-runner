# Wave 76E — Finite-grid majorities and compatibility of three adelic gates

## THM_W76E_MAJORITY

Step 1 [definitions]. Write [x]={1,…,⌊x⌋}, V a set of n−1 distinct positive integers, L=max_t min_{v∈V} ||vt||.
Strict failure means L<1/n. Write p_n(U) for the circle probability that every u∈U clears 1/n strictly.
A grid is h[2n] for real h>0. A grid meeting V has rational h=u/w reduced, and every integer on it lies on u[2n].
Merge by u, allowing enlargement. Fix J≥1 integral and κ>0. A majority means ≥(1/2+κ)n speeds on ≤J grids.
Existence is unchanged by requiring integer grids. Let F(J,κ) say all such V satisfy L≥1/n for all sufficiently large n.

Step 2 [1]. In OPEN_W74E_COMPACT_LOADS let O(J,κ) be its proposed conclusion with all its hypotheses.
Thus some fixed R₀,c>0 work for large n under strict failure and a majority on ≤J designated merged grids,
provided at each designated g at most J merged steps u have H(u,g)=max(u,g)/gcd(u,g)≤R₀.
The family must leave Ω(n/log n) outsiders, requiring Ω(n/log n) more grids when their number is ≤cn.
There is no bound on other steps or compact labels. The unused parameter M can be fixed arbitrarily.

Step 3 [1–2]. F implies O vacuously. Conversely, from arbitrarily large failures of F keep only the designated
integer grids. For every still uncovered v add v[2n] unless H(v,g)≤R₀ at some designated g.
Each omitted v has v/g=a/b with a,b≤R₀, hence at most J⌊R₀⌋² omissions altogether. The added steps are all far.
This violates both lower bounds since one extra grid per omission suffices. The same proof works for outsiders
measured before or after merging, even replacing either lower bound by any function tending to infinity.
This proves equivalence for each fixed J,κ, without restricting the heights of the other speeds.

Step 4 [3]. Quantify F over all fixed J,κ. This is equivalent to allowing a majority on any fixed finite number
of dilates h[Cn] with fixed C and a fixed positive margin. Indeed take a fixed finite prime set P above max(2,C)
with C∏_{p∈P}(1−1/p) smaller than half the margin divided by the number of blocks.
Such products tend to zero since reciprocal Euler products through X dominate the harmonic sum through X.
The grids hp[2n] cover every index divisible by some p∈P. Inclusion-exclusion leaves at most
Cn∏(1−1/p)+O(2^|P|) indices per block, uniformly in h. Use F at half the margin. The converse takes C=2.
This includes all V⊆[Cn] and arbitrary dilates, also a majority block with an unrestricted complement.

## THM_W76E_TIGHT_CHART

Step 5 [1, THM_ADELIC_ATLAS, THM_W32A_FIRST]. Take a sequence of strict failures with the fixed majority.
In any cardinality atlas extraction the remainder W meets each linear grid in o(n) uniformly at fixed length factor.
Hence total raw chart mass is ≥1/2+κ and the effective remainder ratio r≤lim |W|/n≤1/2−κ.
Indeed chart independence and summable hit probabilities give positive simultaneous miss P unless one chart covers.
Given all charts the expected remainder packet count is 2r. Full miss is ≥P(1−2r), impossible for P>0.
Thus some tight chart list U has p_n(U)→0 by convergence on fixed apertures and the raw mean bound on tails.

Step 6 [5, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Apply polynomial majority to U with any fixed small positive
target miss. It gives |U|>51n/100 eventually, so limiting mass ≥51/100>1/2+1/200.
Only one chart can cover. It overlaps a designated grid in positive proportion after extraction by counting.
A fixed aperture capturing enough of this overlap lies on a grid of length O(n) at bounded relative height to its
chart step by clearing bounded denominators. Two such grids intersect in O(n/H) labels by counting common multiples.
Hence the covering chart step has bounded relative height to some designated step, since heights are submultiplicative.

Step 7 [4–6]. Thus universal F is also equivalent to absence of any sequence of strict failures with a tight
almost-covering atlas chart. Indeed any such chart has Step 6's mass bound and one fixed aperture retains
a majority, so Step 4 applies. Even the existence of one bounded-height majority block along a subsequence
would suffice to violate universal F. These are reductions, leaving the majority LRC itself open.

## BARRIER_W76E_GATE_JOINING

Step 8 [THM_ADELIC_ATLAS]. Put K=Ẑ with Haar mass one, G_d=[−d,d]×dK in the real times finite adèles.
Use the same packet partition throughout. In a finite list group letters (z,b)=(n(vt+b),b) by −b/v for rational b.
A packet scores I_d=1 if some letter has |z|≤d and b∈dK, equivalently b∈dℤ for rational b.
Even different letters can witness different gates on one packet. For remainder sums X_d=Σ I_d and marked charts B,
E[X_d|B]=m=2r and Cov(X_d,X_e)=κ₀(I_d I_e) for remainder packet intensity κ₀.
For chart hit indicators H_d, simultaneous coverage requires X_d≥1 whenever H_d=0, jointly.
The entire law is invariant under dividing both vertical coordinates by d, including in B. In particular for
any measurable fringe F and remainder packet count X(F), the events X_1=0<X(F) and X_d=0<X(dF) are equiprobable.

Step 9 [8]. Test d=1,2,3 jointly. We construct a relaxation with actual chart law, exact conditional products
for every pair of distinct-packet tests given B, simultaneous coverage, and the same entire one-gate law
including B after rescaling. This even imposes products on all adelic windows, stronger than needed for Step 8.
It targets the translated-progression-sparse case without assuming conditional stationarity or a speed realization.
Take one chart from n![n/20] with limiting profinite speed zero. By the chart raw mean each H_d has probability
h∈(0,1/10] of being one, so all charts miss all three gates with probability ≥7/10.
Use singleton remainder packets of color zero with intensity 19/20 times Haar, so m=19/10.
Now a joint hit by one packet requires the very same letter and Cov(X_d,X_e)=m min(d,e)/lcm(d,e).

Step 10 [9]. Write A,B',C for the three gates in order and index them by i=1,2,3.
In units of one sixth of a gate, the triple atom has size 1 and the pair-only atoms B'C, AC, AB' have sizes
1,1,2 respectively, by numerator divisibility and real lengths. Call these four atoms the core of size 5.
Private sizes r_i are 2,2,3. First construct a law covering all three in which each gate has a count L₀ with
probabilities (877/1400,127/1800,1/6,1/12,1/24,143/12600) on (1,2,3,4,5,8), and iid Haar locations given L₀.
Its mean is m and second factorial moment m². Every sampling within atoms below is independent uniform given counts.

Step 11 [10]. Draw L₀ points on the core plus one dummy unit, iid uniform given L₀, then forget the dummy points.
For each gate let k count its visible core, i.e. its intersection with the core, and D its omitted core count.
For r=r_i the reference joint law (k,J) of visible and private counts splits L₀ binomially with visible probability
(6−r)/6. Given k, the actual D has the law of thinning this reference J with probability (r−1)/r.
Indeed the omitted core and dummy have sizes r−1 and 1. Conditional on k,D the visible locations are iid uniform.

Step 12 [11, verify.py]. Given k couple D,J either independently or by opposite quantiles (uniform u,1−u).
Let e,f be the respective E[DJ] averaged over k. Mix in the opposite coupling with weight
α=(e−r(r−1)m²/36)/(e−f). The floors of 1000α are 651,267 for r=2,3. Read the resulting conditional law
of J given k,D as the private kernel for this gate given the core. It preserves the reference split and has
E[DJ]=E[D]E[J]. Given D,k the D points are uniform on the omitted atom, so all private-core products hold.
Within each gate the reference count and full iid location law follow by binomial splitting.

Step 13 [12, verify.py]. Given the core start with the three private kernels independently. For each pair i,j
let e,f be the unconditional private cross moments for independence and for coupling just this pair by opposite
quantiles given the core, leaving the third independent. Give this latter scheme weight (e−r_i r_j m²/36)/(e−f).
For pairs 12,13,23 the floors after multiplying by 1000 are 379,73,73. Use independence for the balance.
Each scheme affects only its named pair, giving every required product. The core itself has exact products by Step 10.
The verifier intersects quantile intervals by matching smallest to largest remaining masses and checks all 10563
count states, the three splits and all 28 unordered atom products including factorial diagonals.

Step 14 [13]. Introduce dependence on the charts. Put T={(z,b)∈G_1: 2/3<|z|≤1, b coprime to 6}.
Each dT lies in the private atom of G_d and occupies fraction 2/(3r_d) of it. Let Q_{d,j} place one uniform
core point on the atom omitted by gate d, j iid uniform points in dT and nothing else in the union.
Given B add to the law on the union, for each H_d=1, the signed measure
ε(Q_{d,0}−3Q_{d,1}+3Q_{d,2}−Q_{d,3}), ε=1/10⁷.
The negative parts use disjoint core events for different d. The verifier checks the original probabilities
of their count states times (2/(3r_d))^j exceed 3ε and ε respectively for j=1,3. Thus this is a probability law.

Step 15 [14]. The signed differences kill all polynomials in j of degree ≤2, hence preserve every first and
second factorial measure, even given B. Put independent Poisson points of the same intensity outside the union.
This gives the packet identities for arbitrary bounded gate-supported scores since all packets are singletons.
Each correction vanishes on projection to either other gate. In G_d after division by d it is the same signed
change on T controlled by the rescaled chart's base hit. Hence the whole rescaled restricted process together
with the rescaled charts has identical law for d=1,2,3. The remainder misses G_d with conditional probability
εH_d and then hits both others. Thus the union covers all three, with no covering chart or covering remainder.

Step 16 [15]. Even each two-gate projection on G_1,G_d separately admits a d-power invariant extension in law.
Take states consisting of all charts and the restricted pattern in base coordinates. The pair gives a transition
by regular conditioning with identical input and output marginals. Form the two-sided stationary Markov chain.
Chart evolution is deterministic rescaling. Return state j to d^j G_1 by multiplying by d^j. Adjacent patterns
agree on overlaps by construction, and membership along the chain is consecutive by the two coordinate tests.
Glue them and use independent homogeneous Poisson points off their union. Local finiteness follows by the common
first intensity on the countable union, partitioned by first appearance in an enumeration. This preserves adjacent
laws and coverage along that chain. No products at distant lags or common extension of the chains are claimed.

Step 17 [14–16]. The obstruction already appears inside the three gates. Take F={1<|z|≤3/2}×6K.
On X_1=0 the sole union point lies uniformly in B'C only, half of which is F. Thus Pr(X_1=0<X(F))=εh/2.
On X_2=0 the sole point lies in AC only, disjoint from 2F⊂C. Thus Pr(X_2=0<X(2F))=0.
This violates Step 8 inside the union itself. The two projections must agree under dilation also on events
linking a whole gate to part of a different gate. Separate rescaled marginals and all pair moments miss this constraint.

Step 18 [8,17, regression controls]. EX_W32A_SHEAR has translated structure. Differences near (1/5,0) lie in
its forbidden chart box before shear 6, then escape with |Δx|+(2/5)|Δz|<1, so primitive differences force miss.
EX_W32A_DYADIC_CELLS has the repaired index 2^k canceling vertical compression, so joint doubling enforces Step 8
despite its third moment switch at fixed first two moments. EX_W35A_ADELIC_LATTICE_ND also obeys doubling
and exact products but has positive void. The replay checks the shear boxes, dyadic lattice and cell witnesses,
primitive residue mixtures and a lattice void patch. None licenses stationarity after conditioning.
The barrier concerns the stated finite tests. OPEN_ADELIC_JOINING with the full joint action remains open.
