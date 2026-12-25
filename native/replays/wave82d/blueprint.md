# Wave 82D · Ordered jumps and overlapping chart intervals

## THM_W82D_BURST · A quantitative excursion inequality

Step 1 [uses THM_W37A_TWO_TIME, EX_W81D_ENDPOINTS]. Take a stationary simple process of intervals [s,s+l)
with start and length intensity ds ν(dl), exact ordered distinct pairs equal to the product, 0<a≤l≤b<∞, λ=∫dν finite.
Assume coverage a.s. Write Z for multiplicity, m=∫l dν≥1, H={2,3,5,6,…}, T(j)=(j−2)(j−3)1_{j≥5}, Q=E T(Z).
The replay recovers Q=1/3 in the abstract mean-two endpoint law, so the two-time moments alone cannot do better.
Here Q=(m−2)²+2 Pr(Z∈H) by factorial moments. For unit lengths the ordinary excess E(Z−1)₊=m−1 is separately ≥1/2.
Indeed successive start gaps d≤1 have rate measure of mass m and first moment one by tiling, dominated by m² dd.
Thus ∫(1−d) against it is ≥m/m−m²∫₀^{1/m}(1/m−d)dd=1/2 by the tangent cutoff at 1−1/m.

Step 2 [uses 1, OBJ_W82D_JUMPS]. Put h=1/(3λ), 0≤u≤h/2, h+u≤a. We prove
**Q ≥ (m−2)²+1/3−2λu(m−2)−2λ²u² + max{u Q/b, 6u Pr(Z≥5)/(h+u)}.**
Charge twice time spent in H. At each jump across {i,i+1} add −h+u(i−2). Denote up and down by U,D.
For each chronological jump pair at distance d add K=(h−d)₊ for like signs, 2(h+u−d)₊ for UD, 2(h−u−d)₊ for DU.
Exact pairs exclude simultaneous jumps a.s. Same-interval UD contributes zero. For each direction the rate is λ and
the rate weighted by i is λm, counting other intervals over that endpoint by product pairs. Hence expected total charge per time is
2 Pr(Z∈H)−2λh+2λu(m−2)+λ²[h²+(h+u)²+(h−u)²], the difference from the base terms in the display.
Use long finite segments and divide by length, with endpoint truncation of the pair integrals vanishing by bounded support.

Step 3 [uses 2]. Split into excursions from {1,4} back to that set through H, dropping nonnegative cross pairs.
For n jumps over duration L, a gap d plus its adjacent K pays ≥h for like signs and ≥h±u for UD,DU.
These signs alternate among changes of direction, so their net adjustment is at least −u.
Each of the at most two incomplete boundary pieces loses at most h+3u before reserving any high-jump terms
u(i−2) for i≥4, since there are at most two edges at level i=1 per piece. Zero jumps need no payment.
Reserving in addition u at each boundary-piece edge with i=4 costs at most another 2u per piece.

Step 4 [uses 3]. Through 2,3 the two-jump words UD at 1 and DU at 4 pay by 2L+K≥2(h±u) respectively.
Three jumps must be UUU or DDD, with sum of i−2 zero and three pair distances summing to 2L.
For n≥4 first and last adjacent pairs are like, the n−3 interior pairs alternate UD,DU. Spend 2d per gap.
Each like pair pays ≥h and each opposite pair ≥2(h±u). The signed u terms cancel the first and last edge charges
(all middle edges have i=2), leaving ≥(n−4)h. Thus all low excursions pay.

Step 5 [uses 3]. Above four, 2L+ΣK≥nh+2u. This holds directly for n=2. Otherwise n≥4 and some adjacent UD
has gap d. There is one more UD than DU, so adjacent d+K pay ≥(n−1)h+u plus ≥(h+u−d)₊ there. The unused L plus the first-last
pair pays ≥max(h,L) (UD), yielding the claim since (h+u−d)₊+(L−h)₊≥u. Each high excursion therefore pays at least
u Σ(i−2+1_{i=4}) since exactly two edges have i=4. It also pays ≥3nu since all other edges have i≥5.
Thus it pays ≥6uL/(h+u) if 2L≤n(h+u), and otherwise use 2L−nh+2nu for the same conclusion.
On a boundary high piece of duration L including its truncated ends, the latter estimate still holds.
For 2L≤n(h+u), adjacent payments and at most two edges at i=4 give ≥3nu−3u−h, enough up to bounded error.

Step 6 [uses 2–5]. The first high payment per edge equals u[T(i+1)−T(i)]/2. Up and down rates match at
each i by stationarity of 1_{Z>i}. The rate of upward increments of T is ≥Q/b. Indeed all Z(t) active intervals started
in (t−b,t], and at the j-th such start the lower level is ≥j−1. The increments are nondecreasing, so sum to at least T(Z(t)).
Take expectations and use stationarity. The two separate high payments now prove Step 2, including paths never visiting {1,4}.

Step 7 [uses 1–6]. For unit lengths λ=m. If m≤2 take λu=1/24, giving Q≥1/3+1/282.
For every m use λu=1/36 and complete the square, giving (1−u)Q≥1/3−1/432.
For m≤41/20 this gives Q≥1/3+1/448, and above use u=0. With Z≤6 a.s., Q≤12 Pr(Z≥5).
Taking λu=1/18 in the occupation bound gives (1−1/14)Q≥1/3−1/108, hence Q≥1/3+11/702.
Without a cap, if Q≤1/3+1/100 take λu=1/20. Then Pr(Z≥5)≤(23/18)(Q−1/3+3/400)≤161/7200.
In particular E[T(Z)1_{Z≥7}]≥Q−12 Pr(Z≥5)≥3/40 by substitution (the resulting affine bound decreases in Q).

Step 8 [uses 2–6, THM_W37A_TWO_TIME]. For lengths in [1/R,1], 1≤R≤11/2 and m≤2, we have
**Q>1/3+1/(288R²)**. For m<15/8 the ordinary two-time bound suffices, choosing separation t with
∫min(t,l)dν=1/3 by continuity (the exclusive sets are disjoint). Otherwise λ≥m≥R/3+1/24 and λ≤2R.
Take λu=1/(24R), so h+u≤1/R, u≥1/(48R²). Insert Q≥1/3 first in Step 2 and then use strict improvement.

## THM_W82D_BAND · Speed consequence

Step 9 [uses 8, THM_W80D_COMPLETION, THM_W79D_LCM, INPUT_DISTINCT_UI]. For ≤N distinct positive integer speeds in
[B,RB], 1≤R≤11/2, uniformly o(N) in every g[CN] for each fixed C, almost covering at 1/N as N→∞,
liminf Q_N>1/3+1/(288R²). On a subsequence realizing the liminf use Wave 80D Step 7's stationary product-pair cover
of longest elected intervals. Halve its coordinates so lengths lie in [1/R,1], with m=lim 2k_eff/N≤2.
The distinct-center count converges with uniformly integrable squares. Apply Step 8. This requires no stationarity after conditioning.

## THM_W82D_OVERLAP · Heavy charts above height one

Step 10 [uses THM_W81D_ROW, OBJ_W82D_TRACE]. Use that theorem's IIb-2 almost-cover extraction with lim p_N(G)>0.
For a centered integral chart on gj with j≤CN up to o(N) exceptions, 1≤C<2, let X,s,d,d₂ have its meanings.
Suppose X>1/2, hence 1/4<s<1/2. Put r=√(4s−1). Take any common subsequential limits D,e of the averages
of d,2d₂ on (C/2,C/2+ε) as ε↓0. The row inequality gives D≥r/C and 2∫_{C/2}^1 d≥r log(2/C).
We derive a test at all these heights, then exclude X>1/2 for C≤201/200 assuming the prime predecessors through 31
as in Wave 81D and just the following two prefix comparisons for one such limit pair, with p=C/2,
**pD≤∫₀ᵖ d and p(D+e)≤∫₀ᵖ(d+2d₂)**. Both follow from the former monotonicities. Neither density need be monotone.

Step 11 [uses 10, THM_ADELIC_ATLAS]. Use the real row patch method of Wave 81D Step 9 with rows (a,0),(z,1/a),
a uniform in the averaging interval. Choose az strictly between a+ε and a+2ε with a density. Take horizontal residue row
(R,V) with V a unit through prime cutoff M≥2 and R **odd**, otherwise uniform there. The odd choice matches the corrected parity
in Wave 81D Step 9 since odd j must give even R−jV. At the other primes the primitive pair differs from independent Haar
by total variation ≤Σ_{p>M}1/p². At sweep time v only horizontal multiple one is possible since 2a>C, a<1
(vertical multiples miss). In time τ=βv p² the candidates (1,−j), j≥1, approach intervals I_j=[j−C,j].
Indeed |az−j+βv a²|<a and j=0 is strictly absent. Take all candidates through the fixed sweep plus a margin and at least three.
To sample absolutely continuous patches perturb entries 0,1/a to t,(1+tz)/a and first send t→0 at fixed ε,M.
Only finitely many columns can occur by compact invertibility. Vertical multiples still miss, and any extra horizontal
multiples disappear in probability by 2a>C almost surely. The marginals converge
by L¹ approximation since a+kt and R+kV have bounded densities for fixed M. Then take ε↓0 and M→∞, extracting binary laws.
Selection probabilities are e for odd j, 2D−e for even j by the single-column law, with no independence needed.

Step 12 [uses 10–11, THM_W81D_ROW]. If P=1−2D−e>0 condition on cells 1,2,3 blank, of probability ≥P.
Every remaining pattern of positive probability has Euclidean norm of selected run masses ≥r. Mass uses the concave turnover
b of Wave 81D in τ time, extended constantly at one after the sweep. Indeed test finite miss meshes starting at zero
outside the closed selected intervals with positive clearance, valid on approximating patches of positive probability.
Refinement to the boundaries gives the claim by the squared-gap test, including the terminal gap. Since C<2 only
consecutive selected intervals connect. Retain the first even index of each run. All other selected indices are either odd ≥5
or immediately preceded by such a selected odd. Each of these events has conditional probability ≤q=e/P.
With w_j the b-mass of I_j, triangle inequality followed by expectation gives r≤√(Σ_{even j≥4}w_j²)+q Σ_{j≥5}w_j.

Step 13 [uses 12]. Concave turnover is a mixture of uniform prefixes [0,k], k real positive, by integrating the
superlevel sets of its decreasing density. The bound is convex in w, hence bounded by the supremum on these prefixes.
After multiplying by k the numerator is convex between consecutive integers since each intersection length is convex there
(only its onset can occur inside). Thus it suffices to check integer k by linear interpolation, including zero numerator at zero.
Writing θ=C−1 the necessary upper bound for r is the supremum of θ/3 and, for integers k≥4,
**[√(C² floor((k−2)/2)+θ² 1_{k odd}) + q(C(k−4)+θ)]/k**. The θ terms account for the interval starting before k and ending at k+1.

Step 14 [uses 10, THM_W81D_ROW]. Now assume both comparisons and predecessor hypotheses, C≤201/200.
Write η=∫d₂. The height-one bound of Wave 81D Steps 7–8 on the truncation at N, plus the winner union bound
on the extra strip, gives X≤37s/25−12η/25+96/1000+121θ/1000. Indeed truncation preserves predecessors,
and on the strip the same numerator exclusions apply even when predecessors lie below it. The extra constant per width
is at most 2∫(ρ−37/50)₊<121/1000 by the finite prime product. Thus r>300/1000.
Since log(2/C)≥log 2−θ>688/1000, 2s≥(1+688/1000)r by the first comparison, giving r<329/1000.

Step 15 [uses 10,12–14]. For j=300,…,328 and l=j/1000≤r≤x=l+1/1000 put c=201/200.
Then D≥l/c and D+e≤B=(1+x²)/2−688x/1000+(25/3)[37(1+x²)/100+96605/10⁶−1/2].
Indeed C(D+e)≤2s−688r/1000+4η and the substituted bound increases in r here.
The replay checks l/c≤B<1/2, so P>0 and q≤(B−l/c)/(1−B−l/c) by monotonicity at fixed D+e.
Step 13 with this q bound and C replaced by c is strictly below l by squaring for k<100 and using c/10+cq thereafter.
This contradiction proves the exclusion with no restriction on conductor or relative speed range.

Step 16 [uses 10,15, THM_W81D_ROW, EX_W81D_ROW, EX_W82D_NOTCH]. Extend units modulo 30 through cN and keep the prefix through N/20.
On (N/2,51N/100] replace the units by twice units. For each replacement j divisible by 7 also keep j/7.
These new even indices lie between N/20 and CN/2 and add density (2/15)(1/100)/7=1/5250.
Dividing a replacement by 2 gives a retained unit, by 7 a restored index, and by any larger prime an index
in the prefix. Proper divisors of restored indices lie in the prefix. A deleted unit cannot divide a higher
unit since the quotient would be ≥7. Both densities rise somewhere. D=2/15, e=4/15 and the two
prefix comparisons hold although the even density alone exceeds its prefix average there. The prefix integrals of d and 2d₂
increase by 1/5250 and 2/5250 respectively. The mass is s=91/300+1/5250=3187/10500, with C²D²<4s−1<1/4.
The hit exceeds 1/2 even after charging the deleted units 2·(4/15)/100 against Wave 81D Step 12, so the scalar
sweep still passes. The example separates the hypotheses and fails already at D≥r/C.
