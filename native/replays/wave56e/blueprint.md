# Wave 56E — Expanding gaps form a forest
Base 0ebe84cef3897f6202ba5f3b340fbb44b3e499e5. All results await independent audit.

## Transport from a short window to a longer empty arc
Step 1 [definitions]. On the unit circle put X_i(t)=alpha_i+v_i t for k>=2 distinct integer offsets, with arbitrary real phases.
Write W for the largest cyclic gap over all t. At ties allow zero gaps, including gap one when all coincide.
Centering an empty arc gives W=2 max_{s,t} min_i ||s+X_i(t)||, hence continuity and attainment.
Gamma(V)=min_alpha W/2 and a_k=inf_V k Gamma(V). Between the finitely many collision times gaps are affine,
so testing collisions computes W. Use Haar probability throughout.

Step 2 [Step 1]. For each ordered pair i,j write d=v_j-v_i. For 0<x<1 the equations X_j-X_i=x mod one
give |d| branches t(x)=t_0+x/d mod one, one per pair collision t_0. Let I(x) on each branch indicate that
i,j bound a positive consecutive gap in this order with neither endpoint tied. Ignore finitely many exceptional x.
The expected counting measure of all gaps has density g(x)=sum_branches I(x)/|d| by change of variables.
Thus integral g=k, integral x g=1, g=0 above W. For 0<a<1 take a random arc of length a at random time t,
with independent uniform start. If n points lie inside, its expected (n-1)_+ equals
F(a)=integral_0^a (a-x)g(x) dx by counting the consecutive pairs inside in linear order.

Step 3 [Step 2]. Fix a<=b<1 outside the exceptional b's. Lift the points inside the arc to a real interval of length a.
For each pair in spatial order y_i<y_j, put x=y_j-y_i. Join them if I(b)=1 on the branch through (t,x).
Equivalently shift time by h=(b-x)/(v_j-v_i) and require the expanded directed arc of length b to be empty
with untied endpoints. In the lift at time h, every other window point y_l+h v_l is strictly to the left of
y_i+h v_i or strictly to the right of y_j+h v_j, since even one point in the lifted interval violates the test.
This partitions the vertices into a cut with i on the left and j on the right.

Step 4 [Step 3]. Give every unordered pair the weight (b-|y_p-y_q|)/|v_p-v_q|. Each joined pair is
the unique heaviest pair across its cut. Its weight is |h|, and any other crossing pair has lifted distance
strictly above b at h, so |y_p-y_q|+|h| |v_p-v_q|>b. A lightest edge on a cycle would have another
cycle edge crossing its cut, impossible. Thus the joins form a forest, with at most (n-1)_+ edges.

Step 5 [Steps 2–4]. The expected edge count is exactly a^2 g(b)/2. Indeed an ordered pair at displacement
x in (0,a) lies in that order in the window for start measure a-x. On each branch its join indicator I(b)
is constant in x, so its contribution is integral_0^a (a-x) I(b) dx/|d|. Consequently
F(a)>=a^2 g(b)/2 for almost every b>=a. Take a=W/2. Then
1-ka=integral_a^{2a} (b-a)g(b) db - F(a) <= 0
by integrating the forest inequality. Hence k Gamma(V)>=1, with equality for k=2 by collision.

## Rigidity and attainment over unbounded offsets
Step 6 [Steps 1–5]. Suppose W=2/k with k>=3. Write a=1/k. For almost every b in (a,2a),
F(a)=a^2 g(b)/2, so the forest saturates for almost every time and window. Fix such b and a generic t
where saturation holds for almost every start and no two points coincide or differ by a.
View joins on the entire circle directed along displacements <a. Slide the window past one point with its
left end. If m points remain, the required edge count falls by one for m>0 and by zero otherwise.
The only lost edges are outgoing from this point, so it has outdegree one iff the next gap is <a, zero otherwise.
The right end gives the corresponding indegree rule. Counts are constant between boundary events.

Step 7 [Step 6]. There is a gap >=a by the mean. Cut at all such gaps. Within each resulting linear run all
joins go forward and each successive pair must be joined. Indeed the second point must receive from the first,
then the third from the second since the first has spent its edge, and so on. Thus the joins coincide exactly
with the consecutive pairs of displacement <a. Changing variables as in Step 2 gives I(x)=I(b) for almost
every (x,b) in (0,a) times (a,2a) on every branch. In particular each branch is constant almost everywhere
on (0,2a). This uses equality in the integrated bound, without any monotonicity assumption on g.

Step 8 [Step 7]. Sort the speeds and take a consecutive pair of minimum difference d, with some third speed
at distance >kd/2 from one endpoint. Such a pair exists. If the two endpoints have indices i,i+1 starting
at one, the distances to opposite extremes are at least (k-i)d and i d. Only a central pair with all
spacings equal could fail, in which case choose the first pair. Orient from slower to faster.
On every branch I(x)=1 for sufficiently small positive x. At the initial collision every coincident third
speed lies outside their speed interval, and the other points stay away locally. But as x runs from 0 to 2/k
the third speed specified above moves by more than one turn relative to its chosen endpoint. It crosses that
endpoint inside this range and enters the arc on one side of the crossing, contradicting Step 7.

Step 9 [Steps 1,8]. The infimum a_k is attained. Take a minimizing sequence (V_n,alpha_n), extract converging
phases alpha_n -> alpha, and diagonalize so for each integer row m the predicate m.V_n=0 stabilizes.
Choose V from the sequence sufficiently late to annihilate a basis of the rational span of the eventually
vanishing rows, chosen among those rows. Every z=Vt is approximated arbitrarily closely by points of
V_n T for all sufficiently large n. Indeed average product_i cos^{2M}(pi(y_i-z_i)) over y=V_n u.
For fixed M and large n every surviving frequency annihilates V, hence has phase one and nonnegative coefficient.
The constant coefficient alone is >=(2M+1)^(-k) by the central binomial maximum. Outside any fixed small
sup-norm neighborhood the product is exponentially small in M. Choose M first, then n. Thus every configuration
alpha+Vt is approximated and Step 1 gives attainment. In particular a_k>1 for every fixed k>=3.

## A numerical separation for six offsets, independent of rigidity
Step 10 [Step 1]. Translate and divide offsets by their common difference gcd by reparametrizing s,t.
For uniform s,t color each s+X_i(t) by floor(3{s+X_i(t)}). At t+j/3 its color advances by j v_i mod 3.
Let failure mean that one of those three times misses a color. Group by speed mod 3 and sort sizes decreasingly,
permitted since all permutations are affine mod 3. For no failure the following are necessary (replay exhausts
all 6 times 3^6 words). For 510,420,411 the largest group must show all colors. For 330 one triple must do so.
For 321 the triple cannot be monochrome. For 222 at most one pair can match. The gcd excludes 600.

Step 11 [Step 10]. Each pair matches with probability 1/3 by uniform differences. For size r=4,5 a full
group has at most binom(r-2,2) matching pairs against mean binom(r,2)/3, so failure probability >=1/21
by bounding the rest by binom(r,2). A triple has monochrome probability P in [1/24,1/6].
Indeed normalize just the triple to 0,h,H with gcd(h,H)=1. Conditional on the two extreme positions
(independent uniform by s,t), the middle is uniform on a rotated H-grid by solving for t.
Given matching extremes, for H>=3 the chance to match lies between floor(H/3)/H and ceil(H/3)/H,
within [1/5,1/2]. For H=2 the two choices are their midpoint plus a fixed shift modulo 1/2.
Within the shared cell the midpoint has triangular density on length 1/3. At most 1/6 of that length
is forbidden modulo 1/2, carrying mass at most 3/4 by centering. Otherwise one choice works.
A triple shows all colors with probability 2P by its mean of one matching pair. Thus 330 fails with
probability >=1/3 and 321 with probability >=1/24.

Step 12 [Steps 1,10–11]. For 222 let Z count matching pairs, E Z=1. At the s-boundary placing the first
point at zero its partner is in a neighboring cell (first or last) with probability 2/3 over t.
Except for measure <=30e all five other points are farther than e=1/90 from all cell boundaries there,
by uniform relative motion. Then Z jumps by one in magnitude if the partner is in either specified cell.
On at least one adjacent interval of length e it differs from one, repeated three times by periodicity.
Thus Pr(Z!=1)>=(2/3-30e)3e=1/90, so Pr(Z>=2)>=1/270 by the mean and Z<=3.
In all cases a specified cell at a specified time shift is empty with probability >=1/2430 by symmetry
and the union bound. This probability is E sum_gaps (gap-1/3)_+ <=2(W-1/3) since at most two contribute.
Therefore a_6>=1+1/1620. Conversely V=(0,1,2,4,5,6) and phases (0,0,1,12,6,13)/14 give W=13/28
by Step 1 (all collisions in replay), so a_6<=39/28. The exact value is open.

## Arbitrary denominators in the local row test
Step 13 [definitions]. Start with even speeds through 2N and radius r=1/(N+1). Keep twice-odd speeds fixed.
Replace the R=floor(N/2) multiples of four by K distinct columns, each a seed multiple of four or any
positive odd speed v, with phase p-r h, p rational mod one and h real. Require for every row q=4,8,...,4R,
every unit l mod q and every z in [-1,1] a column with v l/q+p integral and |v z/q-h|<=1.
This suffices. Two circular neighbors among 0,2t,...,2Nt give an even hit. For the least hitting even q
write qt=l+r z. If 4|q then gcd(l,q/2)=1 by minimality, hence l is a unit mod q and substitution works.
Otherwise the hit remains. This allows any recursion satisfying the final test, with exact alignment required.

Step 14 [Step 13]. Give each row mass one split uniformly over units and both endpoints. For reduced p
of denominator d alignment requires v/q=|m|/d in lowest terms. Each signed m (sign of z) then serves
weight 1/(2 phi(d)) if |m-dh|<=d since units mod q project uniformly onto units mod d by prime powers.
Each m fixes q. A length 2d window has at most 2 phi(d)+1 units, so column weight exceeds one only
for a full window J of all integers coprime to d in [x,x+2d] with both ends units, all available and nonzero.
Reflect to x>=1-d (x=-d cannot overload). Its surcharge is 1/(2 phi(d)). Put L=lcm of absolute members,
u=min |m|. Availability requires and suffices that L|v, 4L|dv and dv<=2Nu, besides column eligibility,
by q=dv/|m|. Even columns thus have 4L|v (if d even then L odd), and odd columns require 4|d.

Step 15 [Step 14]. Saving R-K is at most total surcharge. Assume K<=R. For d=1 a full window forces
24|v by three consecutive integers. For d=2 starts -1,1 force 12|v and v<=N. Together these account for
at most N/8+1 columns (multiples of 12 through N and of 24 above). Remaining odd starts x>=3 force
4x(x+2)(x+4)|v by pairwise coprimality, with v>N for new columns. For each such x this adds upper
density 1/(4L) on (N,2N] with L=x(x+2)(x+4), normalized by N. The counts divided by N are dominated
by 1/(2L), so limsup of the sum is at most sum_{odd x>=3} 1/(4L)=1/240 by differencing
1/(x(x+2)) and 1/((x+2)(x+4)).

Step 16 [Steps 14–15]. Budget 1/32 per used column and charge only larger surcharges above that baseline.
For d>=3 with phi(d)<16 we have d<512 since phi(d)^2/d>=1/2 by prime powers. For each window
count at most N min(d,u)/(2dL) even and, if 4|d, N u/(dL) odd columns by Step 14.
For x>256, L>=x(x+d)(x+2d)/2 by gcds. Summing by integral comparison costs at most N/(2*256^2)
even and, if eligible, 2N/(256d) odd. Replay sums the displayed bounds for x<=256 and these tails,
weighted by 1/(2 phi(d))-1/32, plus N/64 and (1/2-1/32)(1/8+1/240)N for Steps 14–15.
The resulting coefficient is strictly below 1/10, hence limsup saving/N <1/10. This bounds the certified
saving only. Unaligned covers, the actual shift constant and whether inf_{k>=3} a_k>1 remain open.

## Consequence for ordinary translates
Step 17 [Steps 1,5,9]. For positive speeds of midpoint m=(min V+max V)/2 and diameter D, put
L=max_t min_i ||X_i(t)||. At optimal free s,t choose |h|<=1/(2m) with mh=s mod one.
Each position at t+h misses the target by at most D/(4m). Thus kL>=a_k-kD/(4m).
So kD/m -> 0 forces liminf kL>=1, and for fixed k>=3 all sufficiently large translates give kL>1.
This does not exclude small values for ordinary covers with broader speed ranges.
