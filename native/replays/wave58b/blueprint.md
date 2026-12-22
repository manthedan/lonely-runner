# Wave 58B · Flipping Singer fibers and matching Sidon cuts

**1 [scope].** Let L(V)=max_t min_{v∈V} ||vt|| with distance to the nearest integer. Lift residues into [1,M], including M for zero. A cut b lifts S−b. All asymptotics are uniform as the indicated size tends to infinity. Logs are natural.
Steps 2–15 prove strict L>1/k for every sufficiently large square-order Singer lift, including every unit dilation and cut. Steps 16–22 independently bound exceptional cuts for ordinary dense Sidon sets, including prime-order Singer. Both proofs are unaudited.
The square proof uses the norm projection suggested by Wave 54C. We derive it here for every cut. No estimate for exceptional cuts or other unmerged claim is assumed.

## Square orders

**2 [Singer coordinates].** Let s be a prime power of characteristic p, q=s², k=q+1, h=q+s+1, n=q−s+1 and M=hn. The odd factors h,n are coprime since their difference is 2s. Write E=F_(s⁶), F=F_s.
Use a generator g of E* and take S to be the exponents of the points with zero trace to F_q in T(F)=E*/F_q*, a cyclic group of order M. Take any cut b, so v+b∈S.
These give all choices of plane, translate and unit dilation by trace duality and changing generator (units modulo M lift to units modulo |E*| by CRT).
There are k points. Each nonzero directed difference occurs once since two distinct projective lines meet in one point and only scalars stabilize the line (trace duality). Hence every nonprincipal character sum on S has modulus s by squaring.
The norm E→F_(s³) induces π:T→B with B(F)=F_(s³)*/F*, recording exponents modulo h in base Norm(g). The torus involution τ induced by the F-linear field automorphism z↦z^(s³) of E acts by +1 mod h and −1 mod n.

**3 [uses 2, ordered factors].** Here T,B are the multiplicative restriction-of-scalars tori modulo the indicated scalar tori. Over the algebraic closure use the six embeddings numbered by s-powers. Coordinates z_i of T are up to separate common scalings on even and odd indices.
The trace locus D in T has sum zero on each triple. Pair (0,2,4) with (3,5,1), so τ exchanges triples and π takes their three coordinatewise products up to scale. Thus D(F)=S (rational projective points lift by Hilbert 90).
Over (X:Y:Z) in B the triples normalize to (1,t,−1−t),(1,w,−1−w), with tw=Y/X and t+w=(Z−X−Y)/X. Every fiber has at most two points, interchanged by τ. Off the double-root locus this is a finite étale double cover. The formulas describe geometric points, without assuming the two factors descend separately.

**4 [uses 2–3, signed test].** Set l=floor(sqrt(log s)). Take any integer (log s)²<d<(log s)⁴ coprime to M with no speed divisible by hd, and any integer λ coprime to d. Prime choices of d exist by the prime number theorem since M and the at most two multiples of h exclude only O(log s) primes.
For uniform u in the units mod h put adu=1 mod h. At a/h+λ/d a hit at distance ≤l/h is equivalent by CRT to
v≡ju mod h and λhv≡j mod d for some signed j with |j|≤J=ld. Indeed (ad+λh)v≡j mod hd. Zero is excluded by the choice of d.
Write j=p^e r with signed r prime to p. Group j by (r,c), c=b p^(−e) mod h. Since p permutes S by Frobenius, the speeds at j are exactly the lifts of p^e z−b for z∈S over c+ru mod h.

**5 [uses 3–4, comparison].** Leave absent fibers empty. In each nonempty group independently add to one z a uniform multiple of h mod M and subtract it from its mate τz. The law is independent of ordering. Ignore double-root base values throughout, at a cost estimated below.
Conditional on the base, each resulting speed is uniform in its class modulo h since p is invertible modulo n. The probability of any hit in a group G is ≤2|G|(1/d+1/n) by counting a progression.
Our key estimate is an error ≤s^(−1/2+o(1)) comparing actual and randomized joint group-hit probabilities for any ≤201l groups. Here a joint probability means the probability that every group in a specified list hits. We first work on a uniform vector U in F_(s³), using its projective log u when nonzero.

**6 [uses 3–5, branch divisors].** For each selected group pull D back over π(z)=C U^r projectively, C=Norm(g)^c. The three conjugate coordinates x_i of U (ordered as in Step 3) are independent linear coordinates over the closure by separability.
Thus (X,Y,Z)=(C_i x_i^r) with conjugate nonzero constants. Work on the coordinate torus. The branch equation is
Δ=(Z−X−Y)²−4XY=0 for odd p, and H=X+Y+Z=0 for p=2. After clearing denominators these have degree O(J) and their union over all groups costs O(J²/s) probability by polynomial zero counting, also allowing U=0.
For odd p each Δ is squarefree there by smoothness of the projective conic and étale powering. No two groups share a component, as follows.

**7 [uses 6, odd p].** Invert the variables if necessary to make the first r positive. Each homogeneous irreducible factor meets x₀=0 with x₁x₂ nonzero since the restriction there is (Y−Z)². The opposite sign after clearing monomials is nonzero there.
For the same sign set x₂=1 and x₀=t² at such a point. All branches have x₁ equal to its initial value plus a nonzero term of order r and higher terms, since Y=(sqrt Z ± sqrt X)² and r-th roots of units lift uniquely for a specified initial root.
Thus a shared component forces equal r by a common series root (the factorizations split over the Laurent series field). The initial value fixes C₂/C₁. Using x₁=0 similarly fixes C₂/C₀. Proportional triples mean equal c by descent of the common ratio to F*.

**8 [uses 6, p=2].** H is irreducible on the torus by smoothness of the projective Fermat curve for positive |r| and Bézout, then inversion. Its monomial support up to translation determines signed r (a triangle has no central symmetry), and proportionality determines c.
The quadratic extension has Artin–Schreier equation y²+y=P/H² with P=XY by Step 3. On a line with parameter t, at a simple root of H the double pole reduces modulo f²+f over the closure to a simple pole of coefficient P'/H'²+sqrt(P)/H' evaluated there.
This is generically nonzero since P'²+P H'² is nonzero for general direction on H=0. Indeed X,Y,Z are local coordinates and a tangent direction can vary X while fixing Y and H.

**9 [uses 6–8, simultaneous curves].** Average on lines U=V+tW with independent uniform vectors V,W over F. Except for probability s^(−1+o(1)), all distinct irreducible branch components have simple finite intersections of full degree, disjoint from each other and from coordinate zeros, with the nonvanishing in Step 8.
Indeed use leading coefficients, discriminants and pairwise resultants after removing coordinate factors. These tests have total degree polynomial in J. They are nonzero since generic directional derivatives of irreducibles are nonzero of lower degree over a perfect field.
Substituting V+tW for the point preserves coprimality in the polynomial ring with W,t adjoined, hence over the fraction field in V,W by Gauss's lemma. This also applies to the direction test in Step 8 after clearing denominators. Polynomial zero counting gives the exception bound.
Delete coordinate zeros, branch intersections and infinity on such a line. For m≤201l selected groups the fiber product Y of the covers on this open line is geometrically connected with all 2^m independent flips. Each group has private ramification by Steps 7–8, so inertia supplies that single flip. There is no other ramification since at coordinate zeros or infinity one can rescale (X,Y,Z) to integral entries with nonzero reduction of Δ or H (generic direction at infinity, and generic other coordinates at zeros).
The smooth completion has genus s^o(1) and s^o(1) deleted geometric points. Indeed the latter count is O(2^m mJ+2^m), and Riemann–Hurwitz gives the same order for genus since the ramified quadratic different exponents are one in odd characteristic and two for simple Artin–Schreier poles (the inverse of y is a uniformizer moved by valuation two).

**10 [curve input].** A character of a finite group of rational points of one of our tori gives a multiplicative rank-one local system by the Lang cover y↦Frob_s(y)/y. This is a finite étale isogeny (invertible differential and finite kernel), with deck group the rational points. Frobenius translates each fiber by its base point at rational inputs, giving the prescribed trace with the appropriate character convention.
The construction commutes with homomorphisms of these tori. Indeed applying a homomorphism to a Lang preimage gives a Lang preimage downstairs, equivariantly for the map on deck groups. Tensor products correspond to products of characters.
Use ℓ-adic coefficients with ℓ≠p and identify character values with complex roots of unity. All these systems, their products and pullbacks have finite order prime to p, hence are tame and pure of weight zero.
On a smooth geometrically connected affine curve of genus g with b punctures the trace sum for such a geometrically nontrivial system is bounded by (2g−2+b)s^(1/2). Indeed compactly supported H⁰,H² vanish by affineness and duality, Grothendieck–Ogg–Shafarevich gives the dimension of H¹ and the trace formula and Deligne's weights give the bound.
See [Perret-Gentil §2.2.1](https://c.pgdm.ch/publications/probabilistic-aspects-trace-functions.pdf#page=34) for the cohomological inputs. A geometrically trivial system has constant trace of modulus one on rational points.

**11 [uses 2–3,6,9–10, testing one character].** Fix a group and a character χ of T(F) nontrivial on ker π(F). On vectors U sum χ(z) over rational z of its fiber, putting zero at excluded inputs for this group. This function f has |f|≤2 and mean O(J/s).
Indeed u is uniform mod h off zero. Each attained log c+ru has gcd(r,h) preimages. The weight on logs expands as the sum of gcd(r,h) characters up to phases by orthogonality. Each twists χ by a base character, still nonprincipal, so Step 2 bounds the mean by s gcd(r,h)/h before the branch exclusions.
On random lines the sum divided by s of f has variance ≤4/s since values of U at any two distinct parameters are independent uniform vectors. Thus on all but O(1/s) of lines its modulus is <1/2.
On lines good in Step 9 the single cover has s+O(s^(1/2+o(1))) rational points by Hasse–Weil after deletions. Removing other groups' branch points changes the sum by s^o(1) at most. Hence outside these exceptional lines χ pulled to this single cover is geometrically nontrivial by Step 10. The exceptional set may depend on χ.

**12 [uses 5,9–11, flipping].** For tuples of present, unbranched fibers consider Fourier terms consisting of any character of U and characters of each ordered pair z,τz. Sum over both orders per group with weight 1/2 each, giving zero for an absent required fiber.
If the two characters in each pair have identical restrictions to ker π(F), randomization changes nothing. Otherwise it kills the term. In that case take a differing pair χ₁,χ₂ and divide the product system on Y by its pullback under that flip.
The quotient is pulled from the corresponding single cover and is the character (χ₁/χ₂)∘(1−τ) evaluated at z, in additive group notation. On ker π(F) this squares the ratio, still nonprincipal since n is odd.
By Step 11 the quotient on the single cover is geometrically nontrivial for almost all lines with the stated error. It stays so on Y since its order divides odd M and the covering degree is a power of two (restriction to a subgroup of that index).
Thus the original product system is geometrically nontrivial. Steps 9–10 on Y, dividing by s and 2^m, give a bound s^(−1/2+o(1)) for the actual ordered average. Bad lines cost at most their probability as the normalized fiber sums are bounded by one. Averaging lines gives the vector average.

**13 [uses 4–6,12, returning to hits].** Restrict u to units by inclusion-exclusion over prime divisors of h and orthogonality. This introduces only base characters and costs ≤2^ω(h) h/φ(h)=s^o(1), since ω(h)!≤h and h/φ(h)≤2^ω(h).
On each ordered pair a group-hit indicator is the union of ≤2|G| tests. Each test on z or τz has absolute sum O(log M) of normalized Fourier coefficients since the allowed positive lifts in one residue mod d form a progression (geometric summation, d coprime to M), and p^e z−b is an affine permutation.
Expand the unions by inclusion-exclusion. Since |G|≤1+log₂ J, total cost for ≤201l groups is (1+O(log M))^O(l log J)=s^o(1). Apply Step 12 termwise, with the required fibers present, averaging both orders since unions are symmetric. Branch exclusions cost s^(−1+o(1)) before expansion. This proves Step 5's comparison.

**14 [uses 4–5,13, avoidance].** In the randomized model, conditional on an unbranched base, group hits are independent with total probability sum ≤5l and maximum o(1). Avoidance therefore has probability ≥exp(−10l).
Use odd Bonferroni through 200l+1. Its lower bound differs from avoidance by at most the last included binomial moment in the comparison model, ≤(5e/200)^(200l+1) by independence and the factorial bound, apart from negligible branch exceptions (define no hits there).
There are at most (2J+1)^(201l)=s^o(1) terms, so Step 13 and restoring exclusions give actual avoidance on at least exp(−12l) of units. This proves strict L>l/h>1/k eventually for every cut, with no restriction on the heavy class modulo n.

**15 [uses 4,14, stability].** For fixed ε>0 one can adjoin ≤h^(1−ε) positive speeds w with hd not dividing w and retain strict clearance above l/h. Indeed put H=h/gcd(h,w). The phase at a/h+λ/d cannot vanish since ad+λh is a unit mod hd, and lies on the grid of denominator Hd.
For H<h/(dl) there is no hit. Otherwise even over all a mod h the hit fraction is ≤2l/h+1/H by the shifted H-grid. Restricting to units costs h/φ(h)=s^o(1), so the union loss is o(exp(−12l)).

**15a [uses 2, obstruction on the other projection].** Fix a dilation. For each nonzero difference in nZ/M the unique ordered pair from S is fixed by τ, hence both entries lie in nZ/M. Thus S∩nZ/M divided by n is a perfect difference set A mod h of size s+1. All other classes mod n are singletons by difference uniqueness and counting.
The heavy-zero cuts are b=ni, i mod h. For d≤h let m=d/gcd(n,d), W the multiples of m in [1,h], w=|W|. The number X of heavy speeds divisible by d equals |(A−i)∩W| in positive lifts.
Exactly ∑_i X=(s+1)w and ∑_i X(X−1)=w(w−1), by counting ordered pairs. Thus the fraction with X=0 is at most s(h−w)/(h(s+w)) by Cauchy–Schwarz, at most 2d/s since w≥h/(2d).
For 1≤D≤h, outside a fraction ≤D(D+1)/s, every time a/n+c/d with integers a,c and 1≤d≤D has zero clearance, simultaneously including composite denominators and prime powers. In particular this blocks all polylogarithmic choices for almost every heavy-zero cut.
Conversely for every such cut some prime 4s log s<d<8s log s clears the heavy speeds alone by ≥1/d at a/n+1/d for large s. The prime number theorem gives more than s+2 choices and each of n and the s+1 heavy quotients ≤h excludes at most one. This scale falls outside the polylogarithmic degree and counting estimates above.

## Dense Sidon sets at all orders

**16 [statement].** Let S⊂[1,M] have k distinct integers with unique nonzero ordered integer differences, M≤k²(1+k^(−1/3)). Put B equal to the cuts 0≤b<M with fewer than k^(1/3) primes P in [k/2,k) for which no lifted speed is divisible by P.
Take x₀=((log k)²/k)^(1/3). At every dyadic x∈[x₀,1], partition cuts by the half-open intervals of length x containing b/M in [0,1). At most O(1+log(1/x)) cells contain ≥T(x)=k(log k)²/x² members of B.
Consequently |B|=O(k^(5/3)(log k)^(5/3)). Every cut outside B has strict L>1/k by taking time 1/P. This includes each unit dilation of any cyclic Sidon set at this height, since modular difference uniqueness implies ordinary uniqueness. In particular it applies to all Singer orders by the line argument of Step 2 over F_(q³)/F_q for arbitrary prime power q.

**17 [uses 16, interval counts].** Uniformly for intervals of normalized length D≥x₀, the number of points of S is (1+o(1))Dk inside [1,M] (count by position divided by M). Shorter intervals have at most (1+o(1))x₀ k points.
Indeed put W=floor(k^(3/2)). Smooth by adding an independent uniform integer in [1,W] to a uniform S-point. The representation counts have sum kW and sum of squares ≤kW+W(W−1) by distinct differences.
Thus for the smoothed probabilities μ on [1,M+W] we have (M+W)∑(μ−1/(M+W))²≤(M+W)(1/(kW)+1/k²)−1=O(k^(−1/3)). Nonnegativity gives M≥k²(1−O(k^(−1/2))).
Compare the interval enlarged or shrunk by W at the ends. By Cauchy–Schwarz the probability error is O(sqrt(D k^(−1/3))+k^(−1/2))=o(D), proving the claim.

**18 [uses 16, almost complete residues].** Call cells above threshold active. We may take x≤1/4 as larger scales are immediate. Average over primes k−xk≤P<k not dividing M. There are ≫xk/log k by the [short interval prime number theorem, Theorem 28.5](https://personal.science.psu.edu/rcv4/597-5f25/Class597-28.pdf#page=103) since xk≥k^(2/3) (prime powers and divisors of M are negligible).
For A the B-cuts in one active cell, t=|A|, write N_P(r)=# {b∈A:b≡r mod P}. Orthogonality gives
∑_P P∑_r (N_P(r)−t/P)² = ∑_P ∑_(1≤j<P) |f(j/P)|² ≪ k² t, where f(α)=∑_(b∈A) exp(2πibα).
Indeed these fractions are separated by ≥1/k² on the circle. Bound each value of |f|² by its mean on a centered interval of that length plus the integral there of 2|ff'|. Sum and use Parseval, Cauchy–Schwarz and M=O(k²).
The mean number of classes with N_P(r)<t/(2P) is therefore O(k² log k/(xt))=o(xk). Among the other classes, those having no b∈A with a speed divisible by P number on average at most
(2k/t)·t k^(1/3)/#primes = O(k^(1/3) log k/x)=o(xk), using the lower cutoff x₀. Both estimates are uniform.

**19 [uses 17–18, moving cuts].** For b∈[0,M) use the unreduced integers y_b(s)=s+M·1_{s≤b} for s∈S. Divisibility of a speed by P means that b mod P occurs among y_b mod P.
For each active cell take its least B-cut b. Passing from any other B-cut in that cell to b can lose only residues s+M from S-points within the cell. Hence the mean missing count m_b(P) of the y_b residues is ≤(1+o(1))xk by Steps 17–18. The number of entries beyond one per occupied class equals k−P+m_b(P).

**20 [uses 19, matching].** For consecutive chosen cuts b<b' put K=S∩(b,b']. These entries alone move by +M. At least
|K|−m_b(P)−(k−P+m_b'(P))
distinct pairs s,t in K satisfy s≡t+M mod P.
Indeed keep one entry per occupied class after the move, preferring unchanged entries. Among retained moving entries at most m_b(P) were in missing classes before the move, and no retained moving entry shares a class with an unchanged one. Match each remaining entry to an old entry in K. No self-match is possible because P does not divide M.

**21 [uses 17,19–20, packing].** Group consecutive gaps of normalized length D=(b'−b)/M≥16x into dyadic bands a≤D<2a starting with a=16x. Each gap in a band contributes on average ≥ak/2 pairs by Steps 17,19,20.
For each fixed P all these gaps together contribute O(ak) pairs. The K are disjoint and the distinct integer differences s−t lie in (−2aM,2aM) in a single class M mod P. Therefore there are O(1) such gaps per band.
For the gaps below 16x this alone would give no bound. Apply the same band argument to a subsequence taking every 20th chosen cut, whose consecutive normalized gaps are ≥19x because the cells are distinct. Step 20 applies unchanged to the subsequence. This proves the active-cell count in Step 16.

**22 [uses 16,21].** Descend from the root to the last dyadic x≥x₀, stopping on inactive cells. There are O(log k) children of active parents per level. The stopped inactive cells cost in total O(log k · k(log k)²/x₀²) by geometric summation. The last active cells cost O(log k · x₀ M). Both bounds are O(k^(5/3)(log k)^(5/3)).
This proof uses full reciprocal tests. It gives no uniform clearance on the remaining individual cuts for nonsquare orders, including prime orders and odd exponents, and leaves unrestricted Sidon LRC and prescribed small anchor offsets open.

**23 [finite checks only].** For s=2,3,4,5 all 252,6552,39312,234360 dilation-cut pairs respectively admit strict clearance above 1/k at a/h+1/d with unit a and prime d coprime to M. The largest first successful primes in increasing search are respectively 131,23,29,17. The exact replay constructs trace sets, checks paired fibers, signed tests, power groups, flips, character-square identities by integer correlations, heavy-fiber moments, the avoidance truncation and the moving-cut matching inequalities. It uses the shared oracle for small maxima and rational witnesses. The finite tests do not certify the asymptotic estimates.
