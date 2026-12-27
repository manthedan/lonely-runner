# From one free order to positive density using two sides of 2

External draft. The new step uses an ordinary test just above 2 to pay for all the parallel multiples in the averaging method of [Wave 9B §§2–3](../wave9b/report.md). This removes the need for an order near the height cap for interval extraction. The size of the resulting constant is immaterial.

**1. Claim.** Use the setting and definitions of [gap Steps 1–2](../../blueprints/sprint7_gap.md). In addition to the left band suppose there are o(n²) missed reduced trials at ordinary a/q in 2<q/n<2+α, with the same threshold. The following are equivalent.

* There are free orders k/n→2 from below with φ(k)/k→1 and o(n) missed reduced trials at k.
* Each weak limit admits a tiling (1) of gap at some profinite unit s.
* The free fraction β of gap is positive.

When these hold, β has an effective positive lower bound depending only on C. Every weak limit gives the finite signed intervals of gap with an effective period bound depending only on C. In particular, if a limit tiles at s and −s then its intervals are centered. The conclusion allows asymmetric intervals for just one direction. It does not assert grid stability or existence of a free order.

**2. Easy implications.** The first condition implies the second by compactness and gap Step 2. For β>0 use fixed filters P→∞ and successively small fixed windows on which at least β/2 of the orders in U are eventually free. At each stage the free ones include orders with totient loss ≤4/(βP) and o(n) misses, by the conditional tail estimate and averaging in gap Step 3. Diagonalization gives the first condition along the whole sequence.

**3. Positive slopes.** Fix one weakly convergent extraction with a tiling direction s. Write K=⌈C⌉+5. The key inequality for almost all sufficiently small x>0 and almost every r∈G is

    1 ≤ F(x,r)+F(2x,2r)
        + Σ_{j=1}^K Σ_{a=−2}^2 F(2j+(3j+a)x, js+(3j+a)r).             (2)

Indeed take inverse h and order q with h/n and q/n in small neighborhoods of x and y=2+3x, respectively. Require 0<h<q/2 and 2<q/n<min(3,2+α). For primitive pairs any hit has a signed speed equal to h or 2h, or jq+ah with 1≤j≤K, |a|≤2, by reducing the inverse numerator times the speed modulo q. Missing pairs cost o(n²) because the inverse determines h. It is important that y exceeds two and that **every** 3j+a is positive.

**4. Transfer to the specified line.** At fixed M=P! restrict h,q to r,s+3r modulo M. No prime through P divides both. Average the sum of signed selection indicators of Step 3 on the entire rectangle in these two classes without requiring coprimality. For n→∞ at fixed radii and P, the lower limit is at least 1−Σ_{p>P}1/p². Indeed use CRT up to an arbitrary fixed cutoff R>P and the remaining crude estimate Σ_{R<p≤3n} O((n/p+1)²) before dividing by the population and sending R→∞. No product of selection indicators is being passed through a weak limit.

For each integer linear form z=jq+ah, not both coefficients zero, put g=gcd(j,a)>0. This includes h,2h. Its limiting mean is the mean of F at the real pushforward of the independent uniform interval variables, with normalized Haar in the class js+(3j+a)r mod gM. To verify this, choose representatives h₀,q₀ of the two classes. Values z lie in jq₀+ah₀+gMℤ. For each such z the solutions in the two progression coordinates form a translate of the primitive vector (j/g,−a/g) in (h,q) progression indices. Their number in the box is its line-section length in these step units up to O(1). More explicitly, writing h=h₀+Mi and q=q₀+Ml, complete ((a/g),(j/g)) to a unimodular matrix on (i,l). In coordinates scaled by M/n the second-coordinate section length is bounded piecewise linear with finitely many jumps. Summation against the selected z uses weak convergence in the finer progression and this section length, with an o(1) error after normalization. The normalization is the stated pushforward, as is also seen by setting all indicators to one. The possible jumps have zero limiting measure.

Use equal real half-widths tending to zero. Each pushforward has density O(1/width) on an interval of length O(width), so ordinary differentiation applies to the fixed cylinder means for almost every x since each real slope is nonzero. There are only countably many such means. Finally send P→∞. Conditional means mod gP! converge to F almost everywhere by martingale differentiation, and (x,r)↦(2j+(3j+a)x,js+(3j+a)r) preserves null preimages by scaling and finite index. The two initial maps do too. This proves (2) without specializing a null exceptional set to a line.

**5. Averaging.** Take A=3K+2 and B the products of primes through A to exponents 0,…,D−1. Choose D so large that for each 1≤c≤A the proportion |cB Δ B|/|B| is ≤e=1/(1000(K+1)). For example D=2000A(K+1) works by counting the lost layers, since the total number of prime factors with multiplicity is at most A. Let J=max B. Use E for the average over m∈B. Substitute (mx,mr) into (2) for sufficiently small x. For any summand one may replace cm by m inside E at cost ≤e. Thus

    E[F(mx,mr)+Σ_{j=1}^K F(2j+mx,js+mr)] ≥ (1−(2+5K)e)/5.

Tiling at (mx,mr) and reflection leave at most the complementary mass for the terms F(2j−mx,js−mr), j=1,…,K. Replacing m by jm separately now gives

    E[1−Σ_{j=1}^K F(2j−jmx,js−jmr)] ≥ (1−(2+5K)e)/5−Ke > 1/6.      (3)

All pullbacks preserve null preimages. This is a uniform deficit for the multiples of orders just below 2.

**6. Directions and a finite modulus.** Here are the remaining steps to specify the use of the averaging argument. Average (3) over 0<x<δ/J and r∈r₀+QG, Q=P!, δ sufficiently small. Some m∈B has mean deficit ≥1/6. The substitution (2−mx,s−mr) is uniform on an interval of width mδ/J and a class mod mQ. By weak convergence this deficit is the limit of the empirical mean of 1−Σ_{j=1}^K 1_V(jq) on that progression. Indeed multiplication by j takes it to an interval j times longer in one class mod jmQ. The empirical deficit is bounded above by the free indicator. Enlarging to width δ and the class s−mr₀ mod Q therefore gives limiting lower free fraction ≥1/(6J).

If each s−mr₀ is a unit, some such direction tiles. Send P→∞ and δ→0 along a subsequence with m fixed. The chosen classes avoid small primes, and the same conditional average and diagonal extraction as in Step 2 give gap Step 2 at s−mr₀. This applies to r₀=0 as well, giving the positive free fraction in class s mod Q for **every** P and sufficiently small fixed δ.

For any nonzero arithmetic Fourier mode of F of order l>1, gap Step 4's polynomial argument gives |T mod l|≤H=⌊C⌋ without any prior lower bound on β. For p^a dividing l vary r₀ only at p. At least max(1,p−|B|)p^{a−1} choices mod p^a leave all the s−mr₀ units, since each m excludes at most one nonzero digit. Each must hit T for at least one m. Therefore

    max(1,p−|B|)p^{a−1} ≤ H Σ_{m∈B} gcd(m,p^a) ≤ H Σ_{m∈B} m.

Only finitely many prime powers meet this bound. Take L to be the lcm of all of them, using 1 if none. It depends only on C. As in gap Step 4 the profile factors through L.

**7. Finish.** For P≥L and arbitrarily small fixed δ the free fraction in class s mod Q is bounded below by 1/(6J). Apply gap Steps 6–8 with that class and this fixed density in place of β/2. Those estimates use only a fixed positive lower proportion, finite dependence and tiling for the chosen class. In particular the counts in Step 8 give the ordered interval model in direction s. Gap Step 9 then excludes contacts precisely for tiling directions, and gives centering in the case of opposite directions by its last argument. Every weak limit now has at least one good class mod L. Gap Step 10's compactness argument uses just the common finite period, binarity and the positive zero interval for each limit, all established above. Thus β≥1/φ(L)>0. This proves all implications. The proof works on individual extractions as well, with β for that extraction.
