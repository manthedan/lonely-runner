# Wave 58A — strict triples and two reflected thresholds
AI-assisted, for audit. Base 0ebe84cef3897f6202ba5f3b340fbb44b3e499e5. Replay with bash reproduce.sh.
Steps 1–9 prove THM_W58A_CONTACT. Steps 1–2 and 10–18 prove BARRIER_W58A_TRIPLES.

## Contact on dyadic chains

**Step 1** [setting]. V_n consists of positive integers ≤Cn, 2<C≤9/4 fixed, |V_n|≤n+o(n), p_n→0. Take a Case 1 weak limit f on real
position × profinite Haar, zero extended. Use E,O for conditional parity means (even first), [v] for membership, ρ for the product of
1−1/p over primes dividing the mark or integer. Statements on limits are almost everywhere. No conductor, divisor independence or
local detection assumption.

**Step 2** [THM_RIGHT_CONTACT Steps 2–7, THM_W28B_NEXT_INTERVAL Step 3]. Write b=C−2. At each fixed cutoff P choose one odd q=2n+D>Cn
per unit word through P, with D/n→b, ρ(q)→1, J_q=o(n). At each precision require units at finitely many more primes in a fixed right
interval. Conditional mean reciprocal tail loss is arbitrarily small by counting multiples in the progression (rounding O(log n)
before normalization). Use ΣJ_q=o(n²) for free denominators and diagonalize. J_q counts primitive shifted failures. On 0<v<q/2 put
z=[v]+[q−v], a₀=1_{z=0}, B=(z−1)₊ and R(v)=B(v)−a₀(v/2), halving modulo q up to sign. Then ΣR≤−D/2+o(n). Outside o(n) exceptions
negatives occur only at v=2h with h≤D or at selected odd v≤D. This uses only the finite outward-shift argument, including the
endpoint where n−D≤h≤3n/4 costs o(n). Sum over even v≤2D, expanding B=z−1+a₀ through D. The even subtractions cancel. Odd a₀(h), h≤D,
and remaining negative terms together cost ≤D/2+o(n) by disjoint absent and present odd labels. Thus for any W⊂(2D,q/2), with
positive indices,

    Σ_{even v≤D} z(v) + Σ_{even D<v≤2D} B(v) + Σ_{v∈W} R(v) ≤ D/2+o(n).             (A)

For W empty this gives ∫₀ᵇ E + ∫₂ᶜ O + ∫_{b}^{2b} (E(x)+O(C−x)−1)₊ dx ≤ b. Indeed each fixed subinterval gives the positive part of
the integrated excess by reflection and weak convergence with atomless endpoints. Refine partitions and use L¹ convergence of cell
averages.

**Step 3** [1, THM_UNIT_MEAN, THM_UNIT_PRESSURE]. For the contact proof set l=1/320, H=1/300, l≤b≤H, a=(1−H)/3, L=a+l. On 0<2−y<a the
mean conditional on any typical 2,3-adic unit pair is ≥5/12. Here is the extension of THM_UNIT_MEAN beyond its stated quarter
interval. Repeat its Steps 1–8 with the shell width 1/4 replaced by a and height 2+H. Initial positive essential infimum β follows
from THM_UNIT_PRESSURE (1). For d=2−y<a the single-slot fold Z at v<y/2 still has only y,v,y±v since 3y/2>2+H. For odd h<d
(normalized positions), the odd payment uses 2y−3h>4−5a>2+H, h<(1−H)/2, 1−a<(y±h)/2<1, y+(y−h)/2>2+H. Thus its bit implications,
primitive forms and pivot bounds are unchanged. The three images remain disjoint by 2d<1−d. The unused pairs h,2h with
h<max(d,a−d)/2, positive even valuation and 3|h still use the pure pair and miss all three images by valuation and position. The
remaining positions have the original pivot cost from THM_UNIT_MEAN Steps 2–5. The same heavy-gap comparison gives gain β/5 on one
slot for a near-minimizer if β<5/12. Since max(d,a−d)≥1/8, the resulting β/180≤(β·1000/486)^40/2+8(β·1000/546)^40 fails by replay at
5/12 and hence below by monotonicity after division by β. Each odd mod-four mean is therefore ≥5/18 on this shell.

**Step 4** [3, THM_UNIT_PRESSURE (5), THM_W38D_P2_NONCOPRIME Step 1]. For odd r in class j mod four let D'=1−ρ(r), B' be total mass
sharing a prime with r and b' its portion in class j on (2−2d,2). Set K=(1−a)/3+a+(1/2−a)/2. Then B'−b'/2≥D'(K−min(d/12,1/48)). Use
the cited measure-preserving packing restricted to inputs sharing a prime, with these modified ranges. Low pairs start in
((1−a)/4,(1−a)/2) times 4^(−k), k≥0. High pairs start in (1−a,1). Middle odd inputs in (1/2,1−a) use multiples through floor((2+H)/x)
by the horizontal pure test. These image families are disjoint. Low doubles end at 1−a, middle doubles lie below the high doubles,
middle triples are odd above 3/2 and fourth images even above two. The low outputs above 1/2 are even, so they miss the odd middle
inputs. Only triples can meet the discount, on a preimage of length ≤min(2d/3,1/6) and class probability 1/4, independent of sharing
an odd prime. At an omitted (y,r), (5) multiplied by ρ gives 1−B'−ρ≥μ_j/8−b'/2 for μ_j the class integral on (2−2d,2). By Step 3,
μ_j≥(5/18)min(2d,a). Thus the following nondecreasing threshold forces presence:

    1−ρ < T(d) = (5/144) min{2d/(1−K+d/12), a/(1−K+1/48)}.

On compact subintervals all but o(n) labels strictly inside this bound by a fixed margin are present. Use weak convergence on finite
cylinders and let the prime cutoff grow, then exhaust the open intervals.

**Step 5** [2–4, OBJ_W58A_CHAINS]. In (A) retain ∫₂ᶜ O/2>0 per n from the prefix reflections by THM_UNIT_PRESSURE (1). For h≤D of
positive odd 2-valuation use the disjoint pairs h,2h. At least one is selected except o(n) failures by THM_UNIT_PRESSURE Step 5.
Through D/2 this costs bn/6 up to o(n) since those valuations have density 1/3. Above D/2 put v=2h. Either h pays or B(v) pays when
q−v is forced. At s=v/D∈(1,2), use the single threshold T(l(s−1)).

**Step 6** [5]. For j=1,2,3 take every 4|v with x=v/n in I_j=(max(2H,L/4^j),2L/4^j). Take w=v if present and 2v otherwise, discarding
o(n) pure failures. These pairs are disjoint by real bands. The selected w lie above 2D and below q/2 up to negligible endpoints. Use
them as W. R(w) pays one if q−w/2,q−w are present, otherwise at least zero apart from Step 2 exceptions. Their respective losses may
be tested at T(x/2−H),T(x−H) since w/n≤L, L−l=a. The choice precedes sampling q. This allows different thresholds even when w varies
with the low bits.

**Step 7** [2,5–6]. Sample the words uniformly. At odd p≤P the two divisibility events are disjoint, each of probability 1/(p−1) if
p∤v, zero otherwise, for either choice of w. Thus the joint law depends only on divisibilities of v. Averaging over v gives
independent prime trials, one outcome per reflection of probability 1/p each, by CRT (truncate valuations in Step 5). This also holds
for the single test. At fixed P changing D by o(n) only affects o(n) inputs at the finitely many partition endpoints. Above P each
reflected map in each family is injective for fixed q, so total reciprocal tail is O(n/P) per map. Take n→∞ then P→∞ before removing
any fixed threshold margin. Strict reciprocal sums below the tests suffice since 1−ρ≤Σ_{p dividing label}1/p. Use increasing strict
sublevels for the margin limit.

**Step 8** [7, verify.py contact]. At threshold t forbid primes pt≤1 for that output, multiplying the joint avoidance factors 1−(#
forbidden outputs)/p. Return zero if 5000t<1. Conditional on avoidance each remaining marginal is dominated by independent hits of
probability 1/(p−1). Round each hit through 5000 up to ceil(96/(pt)) units of t/96, dropping totals ≥96. Bound failure beyond by
Markov against remaining room using Σ1/(p(p−1)), ceiled through a million then telescoped. Union-bound both failures. Replay floors
product and probability updates at 10^16 and final prices at 10^6. Use equal subdivisions (64 in s, 128 per I_j), left endpoints,
zero on each first bin. Trim endpoints before taking limits. The prefix mean price U is 43971/512000. Tail integral W₀ including
density 1/4 is 27074827987/26214400000000.

**Step 9** [5–8, THM_CASE2_ALL_HEIGHT]. The two-block price b(1+U)/6+W₀ is sharp for this relaxation. Keep only pure edges within
each block, vertices even through 2b then multiples of four in (2H,L). Prefix costs one through b and Step 8 single prices
thereafter. Tail costs equal the pair price on both matched endpoints and zero elsewhere. The matching lower bound is attained by
selecting positive even valuations in the prefix and all lower matched endpoints in the tail. Every intermediate edge there touches
such an endpoint by alternating bands (L/64<2H<L/32). This sharpness ignores all cross edges. By strict right mass, b(1+U)/6+W₀<b/2,
i.e. b>6W₀/(2−U)=81224483961/25088742400000. This lies between l and H. Pad smaller heights to 2+l. Case 2 and subsequence
compactness now give min_{m=1,2}|V_n Δ m[1,n]|=o(n) throughout the excluded interval.

## Frame geometry and repair

**Step 10** [THM_ALL_RAYS 8–9, THM_W34B_MOD6_PRESSURE Step 12]. Classify strict frames of ≤3 individual hits up to sign. Use positive
horizontal coordinates, ignoring equality loci. The determinant is one and Minkowski gives a nonzero point. If three directions
occur, their six signed vectors have adjacent determinants one in absolute value by Pick on the empty origin triangles. Thus the
middle positive vector is the sum of its neighbors (expand in two adjacent bases). Write the hits x≤y and x+y, with vertical
components R,−S on x,y after reflection. Equal signs give a difference, so R,S>0, R+S>1 and yR+xS=1. Hence x<1, R>1/2 to avoid a
double and x+y<2. If 2x+y>C this is O. Otherwise 2R−S>1, hence R>2/3 and x+2y>C since 2S−R>1 is impossible. When y>C/2 this gives M,
x+2y<3. Otherwise S>1/2, R>3/4, giving X, x+2y>C and 2x+3y<4. Conversely O uses denominator x+y at zero shear. For M take R just
above (1+x)/(y+2x), S=(1−yR)/x. Then R+S>1, 2R−S>1, and 2y>C as in the cited construction. For X with y≤C/2 interpolate from
(3/4,1/2) towards (1,1) inside 2R−S>1 to reach determinant one (perturb the starting point strictly inward). Opposite signs of
coefficients cannot fit, nor two y or two x with at most one y. For y>C/2 X implies M.

**Step 11** [10, BARRIER_W45C_PURE Step 1]. With two directions they form a basis by the same triangles. Without a double, the
missing sum and difference require x+y>C and R+S>1, contradicting Step 10. With x,2x,y, now R<1/2, y>C−x, R+S>1, so x<1 and either
x>C/3 or R>1/3. The latter gives 2x+y<3, while x>C/3 already gives a pure pair. Conversely for x+y>C, 2x+y<3, y<C choose R just below
(1−x)/(y−x) and S=(1−yR)/x. Then 1/3<R<1/2, S<1 and R+S>1. This gives D2 by sign and size. For a lone direction (x,R), R≥0,
transverse columns (y,−S) have y spaced by x and S=(1−yR)/x. Avoiding them requires x≤1 and R≤(1−x)/(C−x) (otherwise the admissible y
interval has length >x). Thus at least two multiples, and at least three for (3−C)/2<x<C/3. For the pure rows use the cited pair
constructions, and triples by zero shear with max(3,C+3x)<z<4 up to C/4, then horizontal columns. Hence higher shears add no further
independent lists of ≤3 hits.

**Step 12** [10–11, THM_W45C_REPAIR]. For O,M,X average the sum ≥1 on primitive parity pairs. At each odd prime allocate 1/p per
kernel line of the three forms, split the remainder equally over unused lines, uniform nonzero points and Haar lifts. All outputs are
Haar, local variation from Haar is O(p⁻²), hence absolute continuity by truncation. Use independent binary lifts. D2 uses the same
law on x,y,x+y before doubling x. Nonconstant affine images permit line restriction by trimming, translating to good lines by Fubini
and passing by L¹ continuity. Pure rows use positive-measure primitive partners.

**Step 13** [2,12]. At 9/4 take parity means on width 1/112 bins indexed 2i+e, 504 entries. Add the unit box, mass ≤1 and 28 epigraph
variables in [0,1] for the bin excesses of Step 2. LINE uses every (112x,112y)=(i+t,j+t), 0<t<1, within O,M,X by the weak endpoint
tests in rows(False), i≤j. Sum output averages two bins. For D2 require i+j≥252, 2i+j+3≤336. The doubled term costs both image bins
with coefficient one since the binary lift lands in one mod-four class. Also sum input parities at fixed odd y mark, using each
doubled bin only once. Pure bins use K=2 except 42≤i<84 where K=3. Each k-fold image costs all k bins once by subgroup index k
(density ≤k relative to output parity), also after summing both parities (double counted only once across both, triple uses both
parities). These are outer constraints on arbitrary profiles.

**Step 14** [12–13, THM_BINARY_CONTACT Steps 8–9, THM_W34B_MOD6_PRESSURE Step 14]. Add 49 integrated O/M sums ≥1 (eight P follow from
pure). For 182 Q/D/L use the cited enlarged lists, parity of the specified residues and coefficients 2 gcd(j,k) on each signed image
average in LINE. Indeed primitive odd conditioning costs <2 and the remaining subgroup index relative to parity is gcd(j,k). No
divisor independence is used. Raw parity coefficients one need not follow by that projection.

**Step 15** [13–14]. STEP instead tests parity step functions, raw Q/D/L and all pointwise lists of Steps 10–11. Pure images resolve
on sixths. In sum triangles u,v∈(0,1), t<u+v<t+1 for fractional parts u,v, O and M use the extreme values in rows(True). For X
require u+2v>lo, 2u+3v<hi. Necessarily lo<t+2 and hi>max(2t,lo+t), sufficient by approaching the minimum second form (for t=0, lo=1
it is 3/2, and hi is integral). D2 uses t<2u<t+1, u+v>lo and 2u+v<hi, possible iff lo≤1 and hi>max(t,lo). Cell boundaries are null.
STEP tests a restricted model. Only LINE transfers its lower bound to actual limits.

**Step 16** [13–15]. Reference NEW of EX_W45C_BITS. Multiply L¹ by 224, giving constant 223 and costs 1−2 NEW. Replay checks every
primal row and the matching sparse dual completed by box prices through oracle.verify_lp_dual_exact. LINE has 21514 rows before
boxes, optimum 3467/6720 in L¹, hence this lower bound holds for actual limits too. STEP has 42583 rows, optimum 34477/58464. Neither
includes forced bins. The primal and dual arrays use common denominators and zero-based generator order, including repetitions.

**Step 17** [2, BARRIER_W34B_PARITY Steps 3–4]. For every C take 1/2 below two except on odds above one, where use 1 on marks
avoiding odd primes through 23 and 1/4 otherwise. Above two use that odd avoidance indicator through 2+b/32 only, zero elsewhere. Odd
mean on (1,2) is 1339591/2704156. Mass <1 implies empty tiling set. Every strict frame passes the individual linear sum almost
everywhere. At height two either a double fits (first two sum to one or more), or at least three directions including an even mark
fit by the cited lattice argument. Raw Q/D/L pass by replay on a lower parity mask. In Step 2 the excess vanishes on (b,2b), and the
first two terms total ≤b/2+b/32.

**Step 18** [17, THM_W36B_MARGINAL_SATURATION]. The forced cylinder 1−ρ<μ_j/8 is included since μ_j/8<1/24. Small two-sided near-unit
widths hold. This is a linear barrier only. It does not certify the nonlinear disjunctions, full joint signed costs or actual
feasibility. Both bridges remain open at 9/4.
