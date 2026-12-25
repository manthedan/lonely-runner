# Wave 79D · Joint chart avoidance, recurrent bursts and one mark per center

## THM_W79D_AFFINE_WINDOW

Step 1 [THM_ADELIC_ATLAS, OBJ_W79D_WINDOW]. Take at most N distinct positive integer speeds, N→∞, t uniform modulo N!.
Use K=Ẑ, p_N for miss probability at radius 1/N, numerator n and z=N(vt−n). Centered-grid sparse means o(N) labels uniformly on g[CN] at each fixed C.
For γ=(d,b,u) write γt=(t+b+u/(NB))/d, d positive rational, b rational, u real, B=B_N>0. Write F_γ for the miss indicator of the designated chart part G at γt. The other part S gives packets Π at t, grouping by equal n/v.
Keep the full rational record for inverse clocks, including rational numerator cosets at every denominator, all residue levels, speed marks, errors and packet order. For fixed d,b and bounded shear, only finitely many candidate columns at the required denominator meet the enlarged bounded window per frame and layer. Their affine error tests are jointly measurable in frame and shear. Order by increasing speed in each packet. Read the integral window by n∈K. Write Π_γ for the observation at γt. In joint limits for bounded measurable w,f, E[w(F) f(Π_γ)] = E[w((F_{α γ⁻¹})_α) f(Π)] with composition acting on time and F=(F_α)_α. Use the σ-field of cylinder tests.
Indeed the transformed numerators are (n+bv)/d. The errors become (z+uv/B)/d. At each fixed precision a change of time sweeps complete periods.
Use u=0 without speed control. In Step 3 speeds are O(B), so bounded shears pass on enlarged gates as well. Extend from cylinders by measurable approximation.

Step 2 [1, BARRIER_W76E_GATE_JOINING, THM_W77D_SHEPP, obstruction screen]. At b=u=0 abbreviate by d. Let X_d count S packets in [−d,d]×dK,
T={1<|z|≤3/2}×6K. Then E[F₂(1−F₁)1{X₁=0<X(T)}] = E[F₄(1−F₂)1{X₂=0<X(2T)}]. In EX_W76E_GATE_JOINING the right side vanishes, the left equals Pr(F₂=1,F₁=0)/(2·10⁷) by the omitted core atoms.
The multiplier is positive. Near a primitive column (1/25,4/5) with odd numerator, no second line fits by determinant and no higher multiple fits width 1/20.
EX_W32A_SHEAR obeys Step 1. Conditioning on F₁ destroys stationarity of the translated block. Differences within (1/500,1/50) of (1/5,0) lie in the forbidden box,
then escape after shear 6 with |Δx|+(2/5)|Δz|<1, so primitive differences force chart miss there. Include the translated layer in G below.
At chart cost |G|/N→1/5 even a stationary exact-pair unit cover at 8/5 exists under the weaker hypotheses of THM_W32A_JITTER that omit division. See also BARRIER_W77B_PAIR_CEILING.

Step 3 [1, THM_AFFINE_PAIRS]. Suppose V=G⊔S up to o(N) exceptions (cost o(1) per fixed clock). Use finitely many separated steps g (pairwise reduced heights tending to infinity), each with a fixed finite vector of integer offsets h.
G consists of arbitrary selections of v=gj+k·h, |j|≤CN, bounded integral layer k, Ng+|h|=O(B). Assume no nonzero relation
gj+k·h=0 at bounded |j|/N+|k| eventually in each presentation. Keep the marked affine frames O at all levels, including selection bits.
Every F_γ is O-measurable. Use rational columns, residues and the limiting coefficients Ng/B,h/B on extraction. Real boundaries are null by the letter mean.
For continuous u averages one can read the whole interval from finitely many columns on each bounded sweep, ignoring endpoints.
S⊂[B,RB], R≥1 fixed, meets every translated progression of O(N) terms in o(N) speeds uniformly. Let ξ=lim N⁻¹Σ_{v∈S} δ_{v/B}. At each integral letter put y=v/B, position x=NB(n/v−t), length a=2/y. Keep the packet partition even at ties.

Step 4 [3, THM_ADELIC_ATLAS, THM_AFFINE_PAIRS]. Under any bounded mean-one nonnegative weight on O the limiting letter measure on position, y and numerator valuations is at most dx y ξ(dy) times the Haar valuation law, and ordered different-packet letter pairs at most its square.
Here is a reduction to a single containing election. Use one or two roles with bounded position intervals I, continuity bins of y, and tests
n=r m, p∤m for p in a finite set P, r supported on P (exact valuations). Take L divisible by each r∏_{p∈P}p. At time s=t/L use
target speed q=Lv/r and smaller competitors q/p for p∈P. A center m/q at s reads rm/v at t. The target tests N(qs−m)∈−yI/r.
Its own competitors enforce the valuation test. Its mean before other competition is |I|y/(Nr)·∏(1−1/p), or zero outside its bin.

Step 5 [4]. Independently per v, choose one role (probability θ each) or leave unused.
Use all assigned targets and competitors in one least-speed election. Give ambiguous targets (duplicated among entries) empty tests. Ignore draws exceeding N entries,
of probability o(1) even given two assignments for fixed sufficiently small θ by concentration. These scaled lists retain translated sparsity by fixed dilations.
For fixed assignments apply THM_AFFINE_PAIRS at s, using the same presentations with rows multiplied by L (so their observations at s are O at t).
Sampling s modulo N! is equivalent at fixed levels. For bounded continuous O weights the o(1) is uniform over admissible assignments. Otherwise choose a deterministic violating assignment at each index of a subsequence with excess bounded below. Extract convergent assigned means and joint limits for the finitely many roles and scaled presentations. THM_AFFINE_PAIRS on this sequence bounds the limit by the corresponding product, a contradiction.
Thus for normalized weights the first or distinct-pair expectation is at most the product of Step 4 assigned mean sums plus o(1).
Averaging the sums costs at most θ or θ² times their full versions by exclusivity. Take nonnegative tests throughout.

Step 6 [5]. Lower bound this experiment on windows containing ≤J raw S letters at t, enclosing both roles in position. A desired pair from distinct packets uses distinct labels for large N, since one label's spacing in position is ≥N/R.
Neither assigned label can interfere with the other at a different center, since any competitor there also gives an original letter there.
Even duplication of a target speed would do so. All other interferers therefore belong to the ≤J visible labels. The probability of retaining each desired tuple of size i=1,2 is ≥θ^i((1−2θ)^J−o(1)). Pass N→∞ first with this truncation,
then θ↓0, J→∞. The discrete packet partitions pass on bounded windows by Atlas compactness, with null position and bin boundaries by raw means.
This proves Step 4 by measure comparison, extending continuous weights to bounded measurable ones. Infinite valuations have zero mass by the original raw bound.

Step 7 [1,3–6]. Draw d uniformly from products of the first l primes with exponents 0,…,l, D their largest product, H=lD.
Independently choose b uniform on {0,…,H−1} and u uniform on [−H,H]. Write A_l=avg_γ F_γ in the original joint limit. If p_N(V)→0 and limsup_l ||A_l||∞=1, take a subsequence and normalized indicators w_l of positive events A_l>1−o(1).
Average the images Π_γ of the same weighted law. Their mixture has miss o(1), since F_γ forces an S hit a.s. at each fixed clock. Integrate by Fubini.
By Step 1 this mixture is the original Π under the O-weight avg_γ w_l((F_{α γ⁻¹})_α), so Step 4 applies uniformly.
Use the full rational record of Step 1 for inverse clocks. Its finite-column tests on each bounded sweep give joint measurability for cylinders and hence for bounded measurable weights by monotone class. At integer d,b the image on integral letters selects d|n+bv and sends (x,n) to ((x−u)/d,(n+bv)/d), keeping speed colors and lengths.

Step 8 [7, THM_W76C_DIVISION proof Steps 9–10]. Postcomposition by (e,c,w) with e positive integral and c integral changes parameters to (de,b+dc,u+dw). Variation tends to zero by fixed shifts of prime exponents and the bound D(|c|+|w|)/H.
Extract a local weak limit. The common first bound controls counts and packet sizes, hence tightness, and excludes fixed position boundaries.
Use finite lists with partitions and compact marks (including v in K). Truncating nonnegative counts preserves both bounds, excluding coincident different packets.
The operations pass on bounded windows by clopen residue tests. Closed coverage of zero passes by bounded lengths, then stationarity gives coverage everywhere.
Keep valuations and replace each p-adic unit part independently by a fresh uniform unit per letter and prime.
This converts Step 4 to the full Haar bounds and commutes in law with ordinary division (b=u=0), since unit multiplication preserves Haar.
No assertion about b shifts after refreshing is needed. This is a stationary division-invariant packet cover at cost ∫a y ξ(dy)=2ξ([1,R]).

Step 9 [8, THM_W75C_WALK, THM_W72C_CONTACT, THM_W74C_NEIGHBORS]. Hence liminf p_N(V)>0 if every extracted limit has limsup_l ||A_l||∞=1 and limsup |S|/N≤809/1000 for R≤2, 1601/2000 for R≤5/2, 159/200 for R≤3 or 15061/20000 for any fixed R.
Indeed rescale lengths and positions together by R/2, preserving cost, and apply the respective strict bounds along a putative vanishing subsequence.
This includes empty S. In particular >N/4 speeds in G suffice asymptotically at any fixed R. By THM_W77D_SHEPP a heavy centered chart alone costs >1/4.
This tests the full affine G, allowing translated layers at the heavy step. A positive single miss alone is insufficient. For G=g[⌊N/5⌋] the next test even permits |S|/N→4/5 at R=2.

Step 10 [3,7, INPUT_AFFINE_COLORS]. Explicit sufficient test per presentation. Enclose the allowed j/N at layer k and j≡r mod M in closed bounded
finite unions I_{k,r}. Find a>0, a unit U mod M, a real offset vector τ and residue vector ρ such that la+k·τ ∉ I_{k,lU+k·ρ} for every integral l and allowed k except (l,k)=(0,0). Require a<1 if 0∈I_{0,0}.
At fixed averaging stage take the real basis (a,0),(0,1/a), offset columns (τ_i,0), and finite horizontal row (U,0,ρ)
through a level divisible by M and every sampled d, lifting U to a unit at that level. Take diagonal linear part there with inverse second entry (using −n in the vertical residue row).
Only the exceptional row can hit. For its vertical multiple m≠0, d|n+bv requires d|m since the horizontal index is zero modulo d.
Then |m|/a>d if a<1, even with shear since the horizontal coordinate is zero. Otherwise the exceptional row is absent near zero.
Only finitely many columns can enter the bounded swept boxes locally by invertibility. Thus a positive open patch works with strict margins,
simultaneously by the ordinary affine Haar law with levels. Hence ||A_l||∞=1 at every stage. For example take centered j in (0,cN] and layers k=1,…,K with j in (0,cN], c<1, at the same step and offset h. Any a∈(c,1) and −(a−c)/K<τ<0 work for K≥1.

Step 11 [10, converse for one centered mask]. Suppose Ng/B→β∈(0,∞), G exactly gj with j>0, j/N in the finite union I_{j mod M}⊂[0,C] of closed nondegenerate intervals.
If Step 10 fails, 0∈I₀ (else take a>C), and every 0<a<1 and unit U has some l≥1 with la∈I_{lU}.
There is a common T<∞ such that for every generic frame some shear in [−T,T] gives a strict hit at d=1 or M, b=0. Otherwise choose generic frames missing both for growing intervals.
Here generic excludes vertical vectors, horizontal coordinates at endpoints or their rational multiples, and equality at fixed vertical thresholds.
The initial interval of I₀ prevents a short vector, since M times it up to sign would hit gate M. Extract convergent bases with levels by lattice compactness.
Without a vertical vector the limit has dense horizontal projection and some column enters that initial interval after multiplication by M and a finite shear.
With primitive vertical (0,y), y>0, orient approaching columns (x_i,y_i) similarly (compare Wave 32A phase 2 Step 12). Gate M forces y_i≥1 eventually by the same multiplication.
Choose companions (s_i,z_i) with s_i y_i−x_i z_i=1. Adding multiples of the primitive makes the companion horizontal residue a unit by CRT,
and z_i opposite in sign to x_i by further multiples of M, all bounded. Then 0<s_i<1 and s_i→1/y. Some bounded multiple lands inside its mask and hits gate one by a bounded shear, contradicting the choice.

Step 12 [7,11]. Normalized errors at d=1,M have slopes bounded by K=1+Cβ since j/N≤C. From a strict hit move toward zero error (either way at zero). The hit persists for at least 1/K inside [−T−1,T+1].
Apply this at γt. Averaging the bounded extra shift w in (1,0,w)γ and (M,0,w)γ gives total hit proportion bounded below a.s. by Fubini.
Both parameter laws differ from Step 7 by o(1) in variation by Step 8, hence limsup ||A_l||∞<1. This proves sharpness of the patch criterion for this class.
EX_W79D_TWO_GATES takes M=6, all units through N plus residue zero through N/10. It fails Step 10, yet admits arbitrarily long base misses.
take primitive vertical height 4/5 with horizontal residue 2 and spacing 5/4 horizontally. Only ±1 vertical multiples can fit and their residues miss near zero.

## THM_W79D_RECURRENT_BURST

Step 13 [THM_JOINT_QUARTER Steps 2–5, THM_JOINT_REMOVAL, THM_W37A_CLOCK_BURST]. For any centered-grid sparse almost cover take the upper cut there,
translated-sparse tight scales Y, tagging each bin by its scale index and integer offset from the moving reference dyadic bin of that scale, and the covering law on the support of their original packet limit.
On this law the top plus slower count has E T(Z)≥(EZ−2)²+1/3, T(j)=(j²−5j+6)1_{j≥5}. Hence with positive probability at least five packets hit,
with first integral letters in five fixed choices of moving dyadic bins (repetitions allowed) and ε<|z|<1−ε for some ε>0. Indeed exhaust the countably many tight scale bins and strict shells by the preserved intensity and null boundaries.
Require five distinct packet occurrences with the prescribed discrete tags, first integral letters (clopen integrality and earlier nonintegrality at the gate), and strict shell inequalities. This open finite-gate event has positive probability in the original limit by support, hence probability bounded below along the extraction.
Use original V winners. In each packet the first integral letter hitting at the gate is the Y winner since absolute errors increase with speed. Apply equality of limiting original and internal winning mass on Y
(Joint Removal Step 10, unchanged below the upper cut). The expected number lost is o(1). Include finite bin colors before taking the support law.

Step 14 [13, INPUT_SZEMEREDI]. Extract bin ratios bounded or divergent. For any integers k,b≥2 choose a power q of b with qε above all bounded speed ratios within and across these bins.
Test the same winner event at t/q^j, 0≤j<L. Each has probability ≥δ>0, so a δ/2 fraction occur together with probability ≥δ/2.
For fixed sufficiently large L, Szemerédi gives a k-term progression of successful j. Among at most L² choices, fix one on further extraction with probability ≥η=δ/(2L²), absorbing its start into uniform time.
Thus for some fixed e=q^r, r≥1, with probability bounded below all gates d=1,e,…,e^{k−1} exhibit these five hits at t/d.
At a shared pulled-back center dn/v, absolute original errors N|vt−dn| scale as the speeds. Different gates would force a ratio >qε but ≤q^L/ε,
impossible also for divergent ratios eventually. A repeated label would force that same center by integer spacing. This gives 5k distinct labels and centers, also distinct modulo E=e^{k−1} since all are within E/N of t.
Greedily obtain Ω(N) such tuples disjoint in both labels and pulled-back centers (constants may depend on extraction, k and base b).
Indeed on one period E each used label costs ≤2k/N in probability over all gates, each used center ≤2/N by that proximity. Each tuple therefore removes at most 10k(k+1)/N of the event, giving at least ηN/[10k(k+1)] tuples.

## THM_W79D_LCM

Step 15 [THM_ADELIC_ATLAS, INPUT_DISTINCT_UI, OBJ_W79D_LCM]. For any centered-grid sparse S⊂[B,RB], use its actual integral packet limit of Step 3
without conditioning or translated sparsity. Translation invariance follows by shifting t, division invariance by t/d. Packet first and distinct-pair measures
are intensity and its square by Atlas Step 7. Put C(S)=Σ_{q dividing some v∈S} φ(q), the distinct centers per period, and λ=lim C(S)/(NB).
A packet survives d if some n belongs to dK. Pass to limits along the extraction. For d,e≥1, L=lcm(d,e), its split intensity (survives both but not L) is the limit of
[(L/d+L/e−1) C(S) − C((L/d)S ∪ (L/e)S)]/(LNB). Indeed the d centers are d times the original center set on the line. Over period L their union with the e centers is counted by scaling down by L.
Subtract the survivors at L from the intersection. It suffices to test coprime d,e by dividing both by their gcd (split rate scales inversely). Counts on compact positions pass by uniform square integrability on enlarged gates.

Step 16 [15]. One profinite mark per packet preserving ALL these decisions exists iff every split intensity is zero.
Necessity is divisibility. Conversely the finite set of letters has a greatest valuation vector a.s. since the divisor flags are downward and lcm-closed.
If no letter realizes the coordinatewise maxima, choose one missing prime power per letter and take their lcm, a contradiction. Infinite valuations are null.
Use those maxima with independent Haar unit parts. Since survival d has intensity λ/d, inclusion-exclusion yields intensity λ dx dn.
Product packet pairs give product marked pairs by the same inclusion-exclusion on both flags. Division subtracts the divisor valuations from the maxima of survivors and preserves the fresh unit laws.
If S almost covers, zero is covered in the limit by null boundaries. Enlarge lengths to 2, halve positions and lengths and use stationarity on rational translates.
This gives a unit cover of intensity 2λ as in OPEN_W35A_DIL_EXISTENCE. For v/B→1 uniformly no enlargement is needed in the limit and 2λ=lim 2k_eff(S)/N by squeezing. Other bands may pay more than two.
In particular k_eff(S)/N→1 suffices for compatibility. Each split needs a losing letter, of total rate (Σv−C(S))/(NB)≤R(|S|−k_eff(S))/N by weighting each lost fraction by v/B.

## BARRIER_W79D_BURST_LCM

Step 17 [15, EX_W79D_CUBE]. Let δ↓0. Pick distinct primes p_i,q_i>3 with |log(2p_i/(3q_i))|<δ/2, p_i<2q_i and 1/200≤Σ1/p_i≤1/100.
Indeed in disjoint dyadic blocks pair primes near 2^j and 3·2^{j−1} in sufficiently small fixed relative intervals. By the prime number theorem
there are ≫_δ 2^j/j pairs, and the reciprocal sum diverges. Take at least two pairs and all binary choices of one prime per coordinate,
multiplying the product by 2 for evenly many p choices and 3 otherwise. Edges 2p_i z ↔ 3q_i z have weight 1/p_i, z the product of other choices.
Each coordinate gives edges numbering a quarter of the vertices, so total weight per vertex is Σ1/(4p_i). A uniformly shifted log partition of width δ retains at least half in expectation,
so a single bin W has internal weight ≥|W|/1600. Put A=min W. For each retained edge, centers a/z with gcd(a,6z)=1 have exactly these two letters
by unique factorization. Numerators 2p_i a,3q_i a split 2 and 3. Different edges use different centers. Rate per unit of original time is φ(z)/3≥(49/50)z/3.
Since z≥A/(2p_i), split rate exceeds A|W|/20000. Each label keeps at least 49/50 of its centers uniquely by avoiding its chosen primes in the numerator.

Step 18 [17]. For each fixed W take r copies M_j W, M_j=T^r+T^j, 0≤j<r, N=r|W|+1, B=A min M_j. Send integer T→∞ before r→∞.
No fixed nonzero integer relation persists among the multipliers by distinct powers. Hence no three labels from different copies fit one N²-term progression
eventually by the bounded relation between three indices. Taking r→∞ gives translated sparsity. Across copies gcd(M_i v,M_j w)/min M_j→0
(otherwise bounded reduced ratios recur), so shared centers cost o(B) at fixed W,r even over period six. Within copies rates multiply by M_j.
Thus the normalized split persists with liminf ≥1/20000, max v/B→1 on diagonalization, and the actual processes have all joint clock symmetries. Divide out any common gcd if desired.

Step 19 [14,17–18]. For fixed W,r the phases M_j t converge jointly to independent uniforms by the character test. Thus the distinct hit count converges
to the sum of independent W counts at radius 1/N, since cross-copy mergers cost o(1) and boundaries are null. At fixed W for large r the distinct
W centers have disjoint windows, so the sum is binomial with parameters r, 2k_eff(W)/N. Taking r large then diagonalizing gives Poisson counts
of limiting mean m∈[39/20,2] on extraction and positive void. The limiting penalty is m²−4m+6−exp(−m)(6+2m+m⁴/12)≥2−(34/3)exp(−39/20)>1/3
by the degree-five exponential lower sum at 39/20 (pass second moments by INPUT_DISTINCT_UI). Even Step 14 applies here. Pr(Z≥5) stays positive, the excluded shells cost ≤4ε by raw means, and at most two dyadic bins suffice, so fix a pattern by pigeonhole.
Thus large recurrent bursts at one limiting ratio do not force Step 16. The example has positive miss. Unrestricted joining and unit cover existence stay open.
