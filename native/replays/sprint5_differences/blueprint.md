# A forced population of odd speeds with few small prime factors

Sprint 5, written against commit fd415a45. Steps 1–13 are self-contained.
They use the primitive difference idea of Sprint 4 third, the marks of Sprint 4 profile and the coupling in native sprint2_odd Step 6.
We condition the coupling on the *third* label avoiding small primes. This permits all nonrough labels there to be selected.

**Step 1 [theorem].** Let n→∞, H=⌊9n/4⌋, V⊆[1,H] integral, |V|≤n+o(n). Write I=(9/8,3/2), λ(u)=∏_{odd primes p|u}(1−1/p).
For integer P≥3 let J(P) be odd h in nI divisible by no odd prime ≤P, K(P) the odd h there with λ(h)>1−1/P.
Write r(W)=|W∩V|/|W|, zero for an empty W. For each fixed P both denominators are Ω_P(n), by Steps 3 and 13.
Test all reduced b/q, 0≤b<q, with 1≤q<n, n<q<2n or H<q<3n. A hit means ‖vb/q‖≤1/n for some v∈V.
Suppose only o(n²) tests miss, or the measure of t with all ‖vt‖>1/n tends to zero.
If liminf min_{g=1,2}|V Δ g[1,n]|/n>0, then for an absolute c>0

    liminf_{P→∞} liminf_{n→∞} min(r(J(P)),r(K(P))) ≥ c.

In particular o(n) selected members of either set at even one fixed P forces min_{g=1,2}|V Δ g[1,n]|=o(n), by subsequences and nesting.
There is no hypothesis on selected or missing pairs x,2x. Neither a growing P as a function of n nor indexed tests alone are asserted.

**Step 2 [reduction].** Under the measure hypothesis remove q within ηn of n,2n,3n, losing O(ηn²+n) indices for 0<η<1/2.
At each remaining miss all distances are at least 1/n+η/(3n), since nonzero distances are positive integer multiples of 1/q.
Arcs of radius η/(20n²) are disjoint by reduced fraction spacing and stay strictly clear by the height bound. Let η↓0.
In a row indexed by 0<x<q coprime to q put b=x⁻¹ mod q. This is injective in (x,q). Discard o(n) choices of either fixed coordinate
so that the retained ones have o(n) misses each, uniformly, by the square root bound on the normalized count.

**Step 3 [distribution].** In a fixed parity the count of labels in an interval of length T prime to u=O(n) equals Tλ(u)/2+O(√n)
unless both are even, by inclusion-exclusion and the divisor bound. In a compatible class mod 4 replace 2 by 4 in the main term.
For a uniformly sampled label in a fixed scaled interval and parity, λ has limiting law Λ=∏_{p odd}(1−1/p)^{B_p}
with independent bits of probability 1/p. Indeed CRT gives the finite laws, while the sum of reciprocal prime factors above Y
over all labels through 3n is ≤3n/Y. Position has the independent uniform limit. The first two moments of 1/Λ are <4/3 and <2
respectively by multiplying 1+((p/(p−1))^r−1)/p through 511 for r=1,2. The remaining increments sum to ≤3/510 by summing
3/(p−1)² over all integers p>511 and bounding by an integral. Their product correction is ≤510/507.

Write D(z)=Pr(Λ≤z). Then D(z)≤2z² and D(z)≤z for 0≤z≤1. For z≤3/5 use Markov on Λ⁻¹−1 for the second bound.
For t=1−z in [1/5,2/5], avoiding 3 and using Σ_{odd k≥5}1/k²≤1/8 gives Pr(Λ>z)≥(2/3)(1−1/(8t))>t by concavity.
For 0<t<1/5 choose odd A within one of 1/t. Avoid odd primes through A with probability at least 1/√A, by multiplying
(k−1)/k≥√((k−2)/k) over all odd k from 3 to A. The remaining reciprocal sum has mean ≤1/(2(A+1)) by telescoping,
so Pr(Λ>z)≥1/(2√A)>t. These arguments use 1−∏(1−b_i)≤Σ b_i.

**Step 4 [pairs and the two gaps].** Almost every y<n has some multiple selected (here and below exceptions number o(n)).
Otherwise a positive proportion of y with y/n and λ(y) bounded below costs Ω(n²) misses, since φ(y)≥yλ(y)/2.
Thus y or 2y is selected almost everywhere above 3n/4 through n. This also holds below 3n/8, by taking x=y and
H+2y<q<3n in Step 2. Only y,2y can hit. Trim a fixed small neighborhood of 3n/8, apply Step 3 and then remove the trim.

Pass to limits for all counts divided by n below. Put s=lim |[1,n]∖V|/n, m its part through 3n/4. The mass above n is ≤s.
For an omitted x≤3n/4 use odd 7n/4<q<2n in Step 2. After x only q,q±x survive the height cut and all exceed n.
Each label answers at most three q, hence λ(x)≤24s+o(1) on retained omissions. Thus m≤864s² by Step 3.
Reserve doubles of paired omissions above 3n/4, leaving mass ≤m. For omitted even y>3n/4 through n take odd n+y<q<2n.
After y the only candidates are q,q−y, odd, above n, disjoint over q. Thus (1−y/n)λ(y)≤2m+o(1).
By Step 3 the limiting even omission mass e there is ≤m E[Λ⁻¹]≤2m (integrate in position for each Λ).
For odd y instead take q≡0 mod 4. Neither candidate is a double of an odd omission. Thus (1−y/n)λ(y)≤4(m+e)+o(1),
giving odd mass ≤4(m+e). Consequently s≤15m≤12960s². Closed mark inequalities here use upper bounds under weak convergence.

For u=lim |2[1,n]∖V|/n the total odd mass is ≤u. For omitted even x≤H/2 the same 7n/4<q<2n odd test has only odd
alternatives q,q±x and gives λ(x)≤24u+o(1). For omitted even H/2<x<2n use order x itself. All φ(x) reduced numerators
except o(n) per retained x must be hit, and each hit requires an odd speed congruent to ±b⁻¹ mod x, covering at most two numerators.
Hence λ(x)≤4u+o(1) there and u≤1152u². Away from both grids, s,u are therefore at least 1/16384.
Indeed zero limiting omissions imply zero normalized symmetric difference by size.

**Step 5 [diagonal choice].** First prove Step 1 just for J(P). If no common positive bound exists, take sequences with
arbitrarily small iterated liminf, then P→∞ and n large enough for r(J(P))→0, size error o(n) and both omission counts
at least n/16384−o(n), by Step 4 applied within each sequence. Set M=∏_{3≤p≤P}p over primes, w=φ(M)/M≥1/√P.
Choose n so M²/n→0, normalized misses are o(w²) and Step 2 discards o(wn) pivots. These are fixed-P requirements before increasing P.
Every fixed subinterval of I contains asymptotically its length times wn/2 odd labels avoiding those primes by CRT.
By Step 3's tail bound, all except o(wn) of them have λ→1 uniformly (use cutoff P^(-1/4) on the tail).
Thus at any specified interior point one can approach it with omitted good odd pivots having λ→1, by shrinking intervals slowly.

**Step 6 [cross-band inequality].** For independent integer d,v in fixed scaled open intervals, 0<d<n<v≤H, of opposite prescribed
parities, take h=v−d or h=v+d with h/n∈I throughout the rectangle. Suppose v>H/2 and h+v<3n, or h=v−d, v+d>H and v<2n.
For gcd(d,v)=1 there is a row with exactly h,v,d. In the first case take q=h+v and x=min(h,v), leaving residues ±x,±2x
and no other lifts since q>H and 2x>H. In the second take q=v,x=d, leaving v,d,v−d since v+d>H and 2v−d=v+h>H.
Each row has bounded reuse. Fix either orientation throughout. Let f,g be the limiting omission fractions of d,v.

Condition independent uniform residues of d,v mod M on h a unit mod M. Each marginal stays uniform.
At each odd p≤P the transition matrix is (all ones minus a permutation)/(p−1). Its norm on mean-zero functions is 1/(p−1).
Tensoring on the orthogonal decomposition into constants and centered functions gives norm ≤1/2 on the centered subspace.
Within each residue choose independent uniform labels of the prescribed parities in their intervals. Compared to unrestricted sampling
the weight is at most (1+o(1))/w, and the marginal errors are o(1), by Step 5 and CRT. The probability of joint omission tends to zero:
misses cost o(1), selected h in J(P) cost o(1) since each h has O(n) representations, and common primes >P cost O(1/(Pw))
by counting multiples through 3n. Smaller common primes are impossible. Apply the norm bound to conditional omission fractions
in each residue, with variances at most f(1−f), g(1−g) in the limit. Hence fg≤√(f(1−f)g(1−g))/2, so

    f+g+3fg≤1,   equivalently   4X+4Y−3XY≥4   for the selected fractions X,Y.

**Step 7 [linear inequalities].** Take parity-specific weak limits F_p(t) of selected labels at t=x/n, normalized by 2/n, and
likewise W_p for the event x or 2x is selected. Densities exist in [0,1] by interval domination. Extend F by zero outside (0,9/4).
For a row of Step 2 fix one coordinate as pivot, with its prescribed parity, and let the other vary in a compatible parity.
If the pivot alone can hit, let Z be its activation density (F for the single label, W for a pair). Whenever the pivot is inactive,
the remaining forms A times the variable coordinate plus a multiple of the pivot, A≠0, must together cover the coprime trials up to o(n) misses.
At Lebesgue points this gives

    Z(pivot) + Σ |A| F_{output parity}(image) ≥ 1.

Indeed, in an arbitrarily small fixed pivot interval the inactive fraction is at most D(z) in the limit if all good inactive labels have λ≤z.
For a precise localization take a subsequential weak limit of inactive labels marked by λ, dominated by dt times the law of Λ from Step 3.
At almost every pivot with positive inactive density the essential supremum z of its conditional marks lies in this joint support at that pivot
(by a countable open basis and closedness). Choose approaching good inactive labels with λ→z. Count trials over a small fixed interval
of the variable coordinate. Step 3 gives fraction z and each image fits into an interval of |A| times the length, up to vanishing endpoint drift.
Divide by trial interval length and shrink at image Lebesgue points. Use 1−Z≤D(z)≤z. At a constant omitted pivot from Step 5 take z=1 and omit Z.
This proof works along any segment with nonconstant pivot and nonconstant remaining images, or with the specified constant pivot.
A constant image strictly beyond the height contributes zero. For a constant order H/n in the limit or 3, use one-sided trial intervals in the open range.

**Step 8 [finite variables].** Use N=16 bins per unit, H'=36 and (L,R)=(18,24). Column 2i+p is the mean of F_p in bin i,
column 2H'+2i+p the mean of W_p there for 6≤i<12. Unused auxiliary columns in the 96-column box are harmless.
The first three rows of system.py base are size and the gaps of Step 4. For i<6 or 12≤i<16, sum the two F columns in i
and the two even F columns in bins 2i,2i+1. This is at least two by Step 4. For 6≤i<12 it dominates the two W columns.
Each individual W is also bounded by its own F plus both even outputs. For i≥8 in this latter range, W plus the sum over
multipliers m≥3 through ⌊36/i⌋ of all F columns in bins mi through m(i+1)−1 of parity mp mod 2 (clipped) is ≥1,
by Step 4's multiple rule and injectivity for each m. No uniform occupation within an image is presumed.

**Step 9 [ordinary rows].** In bin units integrate Step 7 on x=a+sθ, q=b+tθ, 0<θ<1, integer endpoints, slopes
(1,1),(1,−1),(1,2),(1,0),(0,1), and parities (p,r)≠(0,0). Require 0<x<q.
For N<q<2N the candidate forms are x,q,2q,q−x,q+x,2q−x,2q+x,3q−x. If q≥18 pivot at q (so 2q is outside for q>18).
Otherwise require x≤N and pivot at x. This list follows by residues 0,±x and 4q−x>36.
For 36<q<48 and 2x<q use x,2x,q−x,q−2x by residues 0,±x,±2x, pivoting at x. Where W is available use it for x,2x together.
Else bound W by F_p(x)+2F_0(2x), since doubling a fixed parity maps to one class mod 4. All nonpivot coefficients are as in Step 7.
Endpoints on boundaries are interpreted by interior limits, as are constant exterior orders 36 or 48. Segments with x=q or 2x=q
identically in the corresponding test are rejected by the constant zero form. Skip any constant form unless strictly above 36 or the single
odd pivot in (18,24) from Step 5. An image of nonzero integer slope m contributes the sum of its full bins divided by |m|, with zero extension.
No partial bin interpolation is involved.

**Step 10 [rectangles].** For low bin i and high bin j of opposite parities use Step 6 with h=v−d when
L≤j−i−1, j+1−i≤R and either 2j+2−i≤3N or both j+i≥36 and j+1≤2N.
For h=v+d use L≤j+i, j+i+2≤R, 2j≥36 and 2j+3+i≤3N. These are full open rectangles.

**Step 11 [certificate].** Starting with the unit box, at each internal node bisect the indicated column interval, taking both closed halves.
At a leaf propagate each upper bound u in a Step 6 pair to lower bound 4(1−u)/(4−3u) on its partner. For each pair use
4X+(4−3l_X)Y≥4 given lower bound l_X, also the swapped version when l_Y>0. Keep the branch bounds.
For the resulting inequalities A z≥b, verify that the supplied nonnegative integer weights w satisfy
w·b>Σ_j max(0,(wA)_j), impossible for z in the unit box. All 334 leaves pass, with 23,843 positive weights in tree.json.gz.
The check rebuilds 2,780 base rows and 100 pairs. It does not establish the limiting steps. This contradicts Step 5.

**Step 12 [scope].** Thus r(J(P)) has the asserted common positive iterated lower bound c₀. This concerns a different interval from
the native saturation near 2 and strengthens the necessary condition of having odd selections somewhere in (1,2).
It leaves open lists with positive conditional shares in I. No general two-grid stability or priority claim is made.

**Step 13 [λ form].** Fix an integer B>4/c₀. At fixed P and n→∞, the average reciprocal-prime tail beyond BP in J(BP) tends
to Σ_{p>BP}1/p²≤1/(BP), by CRT and truncating first, using Step 3 on the remainder. Thus at most a limiting 1/B fraction has λ≤1−1/P.
Also K(P)⊆J(P), and |J(BP)|/|J(P)| tends to a product ≥1/B by including every integer from P+1 through BP.
Consequently liminf_P liminf_n r(K(P))≥c₀/(2B). This also gives the asserted positive denominator densities without reference to V.

**Step 14 [exact corollary, uses THM_SPRINT2_FIRST_GRID_GAP and THM_SPRINT2_SECOND_GRID_GAP].** If |V|≤n−1 and no time has every
distance ≥1/n, then all ordinary orders through 2n are hit with strict inequality. The two audited gap theorems at the base give
distance Ω(n) from both grids. Hence Step 1 applies. More generally the same holds with these strict hits and Step 1's miss hypothesis.
This does not apply to mere absence of a strictly clear time, as the equality examples in the controls illustrate.
