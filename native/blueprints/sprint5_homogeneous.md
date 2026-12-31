# Two-grid stability for constant rates within each parity

Sprint 5, written against commit fd415a45. All proof inputs are derived here. Decimals denote exact rationals.

**Step 1. Claim.** As n→∞ take sets of integers V⊆[1,H], H=⌊9n/4⌋, |V|≤n+o(n). Scale labels by n. On every fixed open subinterval of (0,1) suppose omissions have constant limiting proportions a_e,a_o within even and odd labels respectively. On every such subinterval of (1,2) suppose selections have proportions b_e,b_o. We allow arbitrary finer arithmetic bias and impose no density assumption above 2. For τ on the unit circle, a hit requires some v∈V with ‖vτ‖ (distance to the nearest integer) as specified. Use all reduced 0≤a<q with integral q≥1. Assume any one of the following.

* Ordinary tests at a/q for q<3n except n,2n have o(n²) misses with hits at distance ≤1/n.
* Indexed tests at a/q through 2n and (a+1/(jn))/q through n for j=1,3 have o(n²) misses with hits at distance <1/n. The j=1 tests can all be dropped.
* The measure of times with ‖vτ‖>1/n for every v∈V tends to zero.

Then the rate vector (a_e,a_o,b_e,b_o) is (0,0,0,0) or (0,1,1,0), and min over g=1,2 of |V Δ g[1,n]| is o(n). Step 16 extends the same implication to H=⌊Cn⌋ for every fixed 0<C<3.

**Step 2 [1]. Reduction.** In the measure case discard orders within ξn of n,2n,3n for fixed 0<ξ<1/2, losing O(ξn²+n) ordinary indices. At any remaining ordinary miss the distances are at least ⌈q/n⌉/q ≥ 1/n+ξ/(3n). Reduced fractions here have circular separation ≥1/(9n²). Arcs of radius ξ/(20n²) about misses are disjoint and strictly clear since H≤3n. This leaves o(n²) misses for fixed ξ. Send ξ to zero.
Counts from Step 1 have uniform additive error o(n) on moving subintervals up to the endpoints, by rounding both ends to a fixed mesh, bounding the uncovered lengths, then refining. This also gives the whole-interval counts.

**Step 3. Arithmetic.** All prime products and sums below use odd primes. Put λ(x)=∏_{p|x}(1−1/p). Let Λ be the analogous random product with independent inclusion probabilities 1/p, F(c)=Pr(Λ≤c) its cumulative distribution function (CDF), and F_P the CDF for factors p>P alone, P an integer ≥2. Write w_P=∏_{p≤P}(1−1/p), h_P=∏_{p≤P}(1−2/p), S_P=Σ_{p>P}1/p². Thus F=F₂. We have S_P≤1/P by integral comparison and S_P≤1/(2(P−1)) by telescoping 1/(j(j−2)) over odd j>P.

On any interval of length ≫n in [1,3n], also within either parity, λ has this weak limit. The Chinese remainder theorem (CRT) gives each finite law. The reciprocal sum over divisors p>R totals ≤3n/R over all labels, bounding the product error as well. The same proof works uniformly for moving endpoints. Closed thresholds c+o(1) therefore give limsup at most F(c) by first enlarging c by any fixed amount. No continuity assumption is required.

We also use a translated version. For finitely many translates of one such input, all in [1,3n], condition on residues through fixed P retaining proportion bounded below. At each translate the mean reciprocal sum above P is S_P+o(1), uniformly even for varying translates. Apply CRT for P<p≤R, then divide the unconditional tail bound by the retained count and send R→∞. In particular avoiding all small primes gives the residual law F_P for that label.

**Step 4 [3]. Exact upper bounds.** Each inverse-square moment factor is 1+(2p−1)/(p(p−1)²). Beyond 500 the corrections sum to ≤3/500 by comparison with 3/(j(j−1)), so their product after adding one to each correction is ≤500/497 by the geometric series. The finite product with this tail bound gives EΛ⁻²<1.783. Hence F(c)≤2c² for c≥0, including F(0)=0.

For P=2,23,29,53,251, the verifier starts 10²⁰ units at bin 8000. At each P<p≤4096 move a rounded-up 1/p share of each mass at i to ⌊i(p−1)/p⌋, processing i in increasing order. Bin 0 absorbs. Dividing the bin by 8000 gives a lower random product under coupling by common uniforms, since the downward probability is increased, both exact maps are increasing and the new position rounds down.

For the reciprocal sum Z of included primes beyond 4096, independence gives E[2^(4096Z)]=∏_{p>4096}(1+(2^(4096/p)−1)/p)≤exp(4096 S₄₀₉₆)<2 since 2^x≤1+x on [0,1] and exp(.51)≤1+.51/(1−.51/2)<2 by k!≥2^(k−1). So Z>12/4096 costs at most 2/4096. Otherwise the tail product is ≥4084/4096. At j/1000 use cumulative mass fraction through bin ⌊8000·4096j/(4084·1000)⌋ plus 2/4096, clipped at one. Call this upper bound D_P[j]. For the five table cutoffs and P=19 bound S_P above by S⁺_P using terms through 10000 rounded up in units 10⁻¹⁰ plus 1/10000.

**Step 5 [3,4]. Scalar checks.** For 0<z≤.01 take P=⌈20/z⌉≥2000. We have S_P<.001 and F_P(1−z)≤S_P/z<.026 by Markov and (P−1)z≥19.99. Multiplying (j−2)/j over every odd j from 2001 to P gives w_P≥w₂₀₀₀·1999/P>A z with A=.14·1999/20.01, since w₂₀₀₀>.14. Thus 1−F(1−z)≥w_P(1−S_P/z)>3z.

The exact table gives D₂[600]<1/8 and 1−D₂[870]>.443. For j=3,…,699 it gives 1−D₂[1000−j]−(j+1)/1000>.13 (minimum rounded down to millionths .130225). On d∈[j,j+1]/1000 the displayed difference bounds 1−F(1−d)−d below by monotonicity. Consequently

    1−F(1−d)−d > .13    for .003≤d≤.7,
    1−F(1−d) > d        for 0<d<1.

For the second line use the preceding small-z estimate below .003 and F(c)≤2c²<c at c=1−d for .7<d<1.

**Step 6 [1–4]. Pair coverage.** Use the open intervals

    X=(.80,.84),  Y=(.85,.97),  U=(1,1.01),  Q=(1.85,1.98),  L=(.75,.85).

Membership of a label means its ratio to n lies there. Define b=b_o, r=(a_e+a_o)/2, m=b_e−r, t=a_e−b, d=a_o−b. Size gives b_e+b≤2r. At order y in Y only y,2y can hit, since y<n and 3y>H. For n/8<x<n/4 the indexed j=3 shift at order x admits exactly x,2x. Indeed |3n(av−kx)+v|<3x for some integer k forces av=kx as 3n−H>3x. Thus x divides v and v<3x, with 3x a boundary contact. For ordinary tests invert x at each coprime order H+2x<q<3n. Residues 0,±x,±2x leave exactly x,2x in [1,H].

Orders y and shifted orders x give φ(l)≥lλ(l)/2 trials for l=y,x. The ordinary lower test gives ≥nλ(x)/8−O(√n) trials by inclusion-exclusion, with x recovered by inversion. In general counting coprimes to l≤3n in an interval of one compatible parity (odd if l even) gives λ(l) times its population up to O(√n), by summing the odd squarefree divisor errors, at most the divisor count.

Thus only o(n) pairs in either band can fail coverage. A positive fraction would still leave linearly many with λ bounded below by Steps 3–4, costing Ω(n²) misses. Comparing omissions with even selections in the doubled bands gives r≤b_e and r≤1−a_e. On subintervals of Y the simultaneous selection count for y,2y is m times the population up to o(n) uniformly, since y↦2y exhausts the even labels of the doubled interval and (1−r)+b_e−1=m. In particular

    0≤2m≤t+d,    b≤r,    t≤1−2b,    3t+d≤2−4b.                    (1)

**Step 7 [2,6]. Three blockers.** For coprime summands x,z of q with n<q<2n, take a=x⁻¹ mod q. Both conventions admit residues 0,±x without boundary ties. If q+min(x,z)>H, the entire list is x,z,q. We use the following splits.

    B.  y+u,     y in Y, odd u in U, with y+u in Q.
    A.  u+(2y−u), y in Y, odd u in U, with (2y−u)/n in (.69,.94).
    YX. y+x,     y in Y, x in X of opposite parity.
    QX. x+(q−x), odd q in Q, even x in X, with (q−x)/n in (1.01,1.18).
    Sum. u+v,    odd u in U, odd v in L, with y=(u+v)/2 in Y.

All orders lie strictly between n and 2n. In A the sum plus its smaller summand is 4y−u>2.39n. In the other splits it exceeds 2.4n. The order and inverse recover the two inputs in each role. For each pivot role below, discard o(n) labels to leave uniformly o(n) missed coprime pairs per pivot, by a square-root cutoff on the missed fraction.

**Step 8 [3,6,7]. Omission thresholds.** At a retained omitted pivot, the two other positions must cover the coprime trials up to these errors. Count selections over their entire image intervals, which preserve length and parity class up to translation or reflection. Divide by the partner population and apply Step 6. This bounds λ of the pivot as follows, with uniform o(1) added.

* Even y in Y has bounds 2b from B and 1−a_o+b=1−d from YX with odd x.
* Odd y in Y has bounds b+b_e from B and 1−a_e+b=1−t from YX with even x.
* Omitted 2y for y in Y gives λ(y)=λ(2y)≤1−a_o+b=1−d from A, using odd u.
* Odd u in U has bound 1−t from B varying even y. Odd q in Q has bound 1−t from QX varying even x.

In particular a_e≤F(2b) and 1−F(1−t)≤b. For d>0, even y with λ(y)>1−d+ε force both y and 2y selected apart from o(n) exceptions. Even labels constitute half of Y. Count these forced simultaneous selections among all y in Y and let ε↓0 to obtain

    2m ≥ 1−F(1−d).                                               (2)

**Step 9 [4–8]. Reduction to two variables.** If d=1 then b=a_e=0, a_o=1 and (2) forces b_e=1. Otherwise t≥0 by (1) for d≤0, and t+d≥1−F(1−d)>d for 0<d<1. In this remaining case d<1, if b=0 then a_e≤F(0)=0. Thus t=0, which excludes positive d, and a_o≥0 gives d=0, hence m=0. In either grid case whole-interval counts give all but o(n) grid members and size leaves o(n) extras.

Suppose b>0. Then b≤a_e≤F(2b)≤8b², giving b≥1/8. Since F(.6)<1/8, actually b>.3. Also b≤.5 by (1). If t≥.13 then b≤.435 but b≥1−F(.87)>.443. Hence t<.13. Now d≤1−b<.7, and .003≤d≤.7 would give t≥1−F(1−d)−d>.13. For 0<d<.003 we have 3d<2m≤t+d. We conclude

    .3<b≤.5,    0≤t<.13,    −t≤d≤t/2,    d<.003.                  (3)

**Step 10 [3,6–9]. Endpoint b=.5, adapting Sprint 4 flat.** Here t=d=m=0 by (1),(3). All four rates equal .5. Remove exceptional y in Y and all simultaneous selections, costing o(n). Assign letter A when 2y is absent and B otherwise, when y is absent. Let f be the indicator of V. For fixed large P, if λ(y)≥1−12/P then on odd u in U, outside a fraction ≤24/P+o(1), we have

    A. f(u)=1−f(2y−u)          or          B. f(u)=1−f(y+u),

according to the letter. Indeed in both cases at most 12/P+o(1) of the inputs are noncoprime or missed. The sum of the two means is 1+o(1), so the fraction with both 1 differs by o(1) from that with both 0.

For each positive integer h≤.005n divisible by 15, start y/n in (.86,.94). All five positions y+ih, 0≤i≤4, lie in Y. Avoid odd primes through P at these positions. At most one residue each is lost at 3 and 5, at most five per larger prime. CRT leaves ≫_P n starts uniformly in h. The conditional mean reciprocal tail summed over the five positions is ≤5/P+o(1) by Step 3. Markov at 12/P and deletion of the five translates of the exceptions leave a start with all λ≥1−12/P.

Every five-letter word has adjacent A's or B's two places apart (32 words checked). Compare the A identities at y′,y′+h on u,u+2h, or the B identities at y′,y′+2h on u+2h,u. Then f(u)=f(u+2h) on the overlap except on O(n/P)+o_P(n) inputs uniformly in h, with absolute implied constant. Each unordered pair of odd labels in U in the same class mod 30 is counted once by these shifts. Sum, send n→∞ and then P→∞. In each class the selected count times the omitted count is o(n²). The 15 classes have equal asymptotic size, so their aggregate mean must approach the finite set {j/15: 0≤j≤15}, impossible at .5.

**Step 11 [3,7–9]. Forced overlap.** Suppose t>0. For any even y in Y and odd u uniform in U, avoid divisibility of u,u+y by primes through P=19. At most two residues per prime are excluded. Conditional on avoiding them, the mean total reciprocal tail is 2S_P+o(1) uniformly in y by Step 3. Thus for fixed 0<z<t a fraction at least h_P max(0,1−2S_P/z)−o(1) has both λ>1−z. By the two odd-label bounds in Step 8, both are selected except on o(n) inputs. For an omitted even y subtract this overlap in B from 2b, counting the union on **all** odd inputs, which contains the covered coprime trials. The coprime fraction λ(y) is therefore at most 2b−h_P max(0,1−2S_P/z)+o(1). Apply Step 3 on even y, then let z↑t using right continuity. This gives

    b+t ≤ F(2b − h₁₉ max(0,1−2S₁₉/t)).                            (4)

**Step 12 [3,7]. Conditioning the sum.** Choose independent uniform odd u in U and v in L. Condition on y=(u+v)/2 avoiding odd primes through fixed P≥3, an event of probability w_P+o(1). At each such prime p the limiting joint residue law has uniform marginals and transition matrix (J−R)/(p−1), with J all ones and R the permutation v=−u mod p. On centered functions J vanishes, giving norm 1/(p−1). CRT gives the tensor product transition. Decompose each coordinate into constants and centered functions. Each nonconstant tensor block contains a factor of norm ≤1/2, the others of norm ≤1, so the centered norm is ≤1/2.

Given allowed residues modulo the product, the two labels are independent within their odd classes. Class omission means may vary arbitrarily with the residues and n. Their marginal averages approach 1−b and a_o=b+d. Each has variance ≤1/4 across uniform residues and the finite residue weights differ from the limiting ones by o(1) in total variation for fixed P. Applying Cauchy–Schwarz with the centered norm, the conditional probability that both labels are omitted is at least

    (1−b)(b+d) − 1/8 − o(1).

**Step 13 [3,6–9,12]. Charging these omissions.** A small prime cannot divide both labels under the condition. Common primes >P cost ≤S_P+o(1) by CRT through R, then bounding pairs sharing a prime >R by O(n²/R) before division by the fixed conditioning probability. For each fixed u, y traverses a full integer interval in Y of length .05n+O(1). Uniformly, λ(y) has conditional limiting CDF F_P in the weak sense. If t>0 both parities of omitted y have threshold c=1−t by Step 8 and 2b≤1−t. If t=0 then d=m=0, b_e=b, and both have threshold c=2b. Thus omitted y cost at most F_P(c) in the limsup.

For the remaining pairs of omissions, u,v are coprime and y is selected. The sum trial forces 2y selected except on o(n²) ordered pairs by injectivity. Simultaneous selections cost at most m/w_P+o(1) conditionally by Step 6 on the moving intervals before conditioning. Therefore

    (t+d)/2 ≥ m ≥ w_P ((1−b)(b+d) − 1/8 − S_P − F_P(c)).           (5)

For t>0 the rightmost expression minus the leftmost decreases in d since w_P(1−b)≤(2/3)·.7<1/2. We can test for contradiction at any upper bound for d.

**Step 14 [5,9,10,13]. Zero and small t.** We have b<.5. At t=0 divide (5) by w_P>0 before sending P→∞. Since F_P(2b)≤S_P/(1−2b), this gives b(1−b)≤1/8, contradicting b(1−b)≥.21. For 0<t≤.01 take P=⌈20/t⌉ and substitute d=t/2. The rightmost expression in (5) is at least

    A (.21−1/8−.027)t > 3t/4

by Step 5 and b(1−b)≥.21. This exceeds the leftmost side.

**Step 15 [1,4,6,9,11,13,14]. Closed cells.** Cover the remaining range with the original 58,000 rectangles (including surplus range), 1000b∈[j,j+1], 1000t∈[k,k+1], j=300,…,499, k=10,…,299. Each rejection uses a strict inequality.
1. By (1),(3), 1000d≤B=min(3,2000−4j−3k) and 1000d≥−(k+1). Reject if B<−(k+1).
2. Put O=⌊1000 h₁₉ max(0,1−2000 S⁺₁₉/k)⌋, rounding the overlap down at the smaller t. Reject by (4) if (j+k)/1000>D₂[2j+2−O].
3. Substitute d=B/1000 in (5). With j+B≥0 on survivors, bound both product factors below, F_P above and the leftmost side above. Reject if any P in {251,53,29,23} gives

       w_P ((999−j)(j+B)/10⁶ − 1/8 − S⁺_P − D_P[1000−k]) > (k+1+B)/2000.

The verifier rejects 22,185 by size, 31,745 by overlap and 4,070 by (5). In each of the last 4,070 cells some cutoff gives a gap greater than .00225. This exhausts b>0, proving Step 1.

**Step 16 [1–15]. Other fixed heights.** Enlarge smaller bounds to 9n/4. For 9/4<C<3 fix s=4(3−C)/3. Replace the scaled intervals of the summands and upper roots by their images under T(x)=1+s(x−1), those of the sums and doubles by D(q)=2+s(q−2). Take actual integers inside these intervals with the same parity and coprimality tests. The relations persist since D(x+z)=T(x)+T(z), and T preserves midpoints and the sides of 1. The bounds on q+min(x,z) and 3y in units of n become strictly greater than 3−3s/4=C. All triple orders stay between n and 2n.

Use x/n∈(s/8,s/4) for the lower pair. Now 3n−3x>Cn and H+2x<(3−s/4)n, leaving a fixed positive order length in units of n. The ordinary lower trial count becomes ≥snλ(x)/8−O(√n). The comparisons use the same rates. Transform the starting interval in Step 10 by T and take h≤.005sn, still covering every required pair in the shortened U. The sum trial still samples all consecutive y in an interval of length .05sn+O(1). Thus all limiting estimates apply unchanged for fixed s>0. This argument gives no uniform limit as C↑3.

**Step 17 [1,16]. Height boundary control.** Merely assuming H<3n would fail. For H=3n−3 the set V=3[1,n−1] has rates (2/3,2/3,1/3,1/3) by counting mod 6 and intersects each grid in ⌊n/3⌋ labels. For any τ, two of the n circle points 0,3τ,…,3(n−1)τ have distance ≤1/n, so the clear measure and ordinary miss count vanish. A strict miss requires all circular gaps equal to 1/n, hence 3nτ integral. There are at most 3n such reduced unshifted indices. For the first shift, q must divide 3(na+1), allowing at most three numerators since na≡−1 modulo q/gcd(q,3). For the third shift q must divide 3na+1, allowing at most one. Thus indexed misses are at most 7n.

**Sources and scope.** Gemini Helium’s Sprint 5 rates Steps 1–3 supplied the pair and omission tests. Astra’s rates review E1–E7 and R2–R7 supplied the extension and repairs, drawing on Sprint 5 differences Step 6 and upper Step 11. Sprint 4 flat Steps 1–5 supplied the endpoint translation. The fresh Astra homogeneous review supplied the direct reduction in Steps 5,9 and contraction in Step 16 (also rates review H), and its Step 12 supplied the boundary control. Everything needed from them is proved here. No separate box search, residue-model exclusion or external theorem is assumed.

At 9/4, native THM_SPRINT2_BOTH_PARITIES already handles a_e=0 for the full indexed and measure hypotheses. Here the four rates can differ, with arbitrary dependence on divisibility. Inhomogeneous limits remain outside this result. OPEN_CASE1_3N, OPEN_CASE1_ALL_CN and OPEN_W66B_STABILITY remain open.
