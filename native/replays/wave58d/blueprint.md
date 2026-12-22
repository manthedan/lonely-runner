# Wave 58D — Uniform separation by a sequence of accelerating collisions
Base 615abfe8257a909bd9eb093e0aacbc2e3d9f994c. PROVED_UNAUDITED. The constant here is existential.
Steps 1–3 rederive the expanding-gap argument of the parallel Wave 56E draft, so no draft result is assumed.
## Near equality forces persistence of almost every gap
1. For distinct integer offsets v_i, k>=3, put X_i=k(alpha_i+v_i t) on the circle of length k, t uniform mod one.
Let W be the maximum cyclic gap over time. Then W/2 is k times max_{s,t} min_i ||s+alpha_i+v_i t|| by centering.
Write Gamma for the minimum of that maximum over phases and a_k=inf_V k Gamma(V). We prove inf_{k>=3} a_k>1.
Assume a sequence with W<=2+o(1), either fixed k or k tending to infinity. All averages ignore the null set of ties.
Use an independent uniform spatial origin. Each ordered pair has uniform displacement by integration in t.
Thus the expected number of points in an interval of length l<=k is l. For disjoint fixed label classes of proportions p,q
the expected ordered pair count in intervals of lengths l,m is p q l m, also an upper bound for overlapping classes
when counting distinct labels. For one class the count in length l has variance <=p l by pair independence.

2 [1]. For each ordered pair take all |v_j-v_i| inverse branches in time of its displacement x in (0,k).
Give each branch mass 1/(k²|v_j-v_i|), total mass (k-1)/k. Let I(x) indicate adjacency on the branch.
Then g(x)=sum mass I(x) is the density of a uniformly chosen gap, bounded by one, with mean gap one.
In a sliding unit window with n points, E(n-1)_+=F=int_0^1 (1-x)g(x) dx by counting consecutive pairs.

3 [2]. For generic b in (1,2), join every pair in the window in increasing order at displacement x if I(b)=1
on its branch. The expected count is g(b)/2 by integrating the start weight 1-x. These joins form a forest.
Indeed in a real lift move with velocities k v_i for signed time h=(b-x)/(k(v_j-v_i)). At that time all other
window points lie strictly outside the expanded interval, defining a cut. The joined pair uniquely maximizes
(b-|X_l-X_m|)/(k|v_l-v_m|) across this cut using initial lifted positions, since every other crossing distance
then exceeds b. A lightest join on a cycle contradicts uniqueness. Thus the expected deficit F-g(b)/2 is nonnegative.
Its integral against 2(b-1) tends to zero by the mean identity F=int_1^W (b-1)g(b) db and W<=2+o(1).
So its unweighted integral tends to zero too, by boundedness. Below, b is uniform in (1,2).

4 [2–3]. On the full circle consider all such forward joins of length <1. At a uniform point label, except with
probability o(1), the outdegree equals the indicator of next gap <1. Indeed slide the left window end past it.
With probability 1-O(e) there are no other boundary events within distance e on either side (pair uniformity).
The deficit is constant on both adjacent intervals. The probability either value is positive on this isolated event
is o(1)/e since these intervals have overlap at most two. Take limits then e down to zero.
The jump equals outdegree minus the next-gap indicator up to sign. Its expected absolute value on isolated
events is likewise o(1)/e by integrating both deficits. To control nonisolated starts partition into equal cells
of length d=1/m with random origin, m a fixed integer >=2. All joins of length <=1-d from one cell lie in a
unit window, so by the forest bound their count has bounded second moment by Step 1. A uniform cell has any
nonisolated start with probability O(de) by expected count. Cauchy–Schwarz bounds their short joins per label
in expectation by O(sqrt(de)/d). Longer joins contribute <=d per label by pair uniformity. Send e then d to
zero after taking limsup. Thus the outdegree rule holds in L1, and mean outdegree is E_b g(b) by Step 2.

5 [2–4]. Expected total join length per label is E_b g(b)/2, while the consecutive gaps <1 have total length
per label int_0^1 g-F, asymptotically the same by Steps 3–4. Replacing each join by the next gap can only shorten it.
Thus the expected shortening per label vanishes. A join skipping a point costs at least e unless the gap after
the next point is <e, an event of probability <=e for a uniform label. By Step 4 the mean number of mismatches
per label tends to zero. Equivalently sum mass int_0^1 int_1^2 |I(x)-I(b)| db dx tends to zero.
By the triangle inequality the same holds on (0,2)^2. Rounding each branch to its majority value on (0,2)
therefore costs o(1) in weighted L1. For a random actual gap, with probability tending to one its branch is
one on (0,2) except for length o(1). Minority-one branches contribute only their integrated ones plus o(1)
from x>2, and each majority-one branch has sampling probability at most W times its mass.

6 [5]. Even on every subinterval of (0,2) containing the sampled gap length, the missing fraction is o(1)
in probability. Indeed for each majority-one branch the set where some such fraction exceeds e has length at most
3/e times its missing length (cover compact subsets by finitely many open bad intervals, greedily take disjoint
longest first and triple them). Integrate by Step 2. Gap lengths outside (0,2) have probability o(1).
For adjacent gaps x,y of signed slopes p,q this implies the following limiting rules, sampling a uniform middle label.
Lengths have no endpoint atoms. The ratio |p/q| cannot tend to zero or infinity on a positive mass of samples.
For instance if |p/q| diverges, move in the direction shrinking x by x+y/2. The first point goes halfway into
the second gap while that gap changes by o(1). During a final proportion bounded below for interior limiting x,y
it blocks that gap, contradicting the fraction rule on this tiny displacement interval. Reverse space for the other case.
Hence in any subsequential limit of lengths and signed ratios, almost surely
* for like signs x/|p|=y/|q| (the first gap to vanish otherwise invades the other as time continues),
* for unlike signs x/|p|+y/|q|>=max(2/|p|,2/|q|) (each must reach two before the other vanishes).
Here use slopes normalized by their maximum magnitude. Any strict violation blocks a positive interval of one branch
strictly inside (0,2), stable under perturbation. These arguments apply along convergent samples with vanishing
missing fractions, obtainable by subsequence as in Step 8. All rules here use only ratios, unaffected by common velocity rescaling.
## Passing to a locally finite collection of lines
7 [1,6]. Normalize velocities by translating and scaling so the first and last after trimming floor(k/100)
at each end are 0,1. Denote them by u_i. At uniform initial time and origin evolve in local time tau by u_i tau,
preserving the snapshot law by a time change and common translation. The fraction P_R with |u|>R satisfies limsup P_R=O(1/R), R>=4.
Indeed from such a label look two points ahead. The probability either is outside [0,1] jointly with that start
is <=12 P_R (2 floor(k/100)/k) for large k, by pair uniformity and W<3.
Otherwise |q/p|<=1/(R-1) for these two gaps, forcing y within 2/(R-1) of zero or two in the limit by Step 6.
This costs <=4/(R-1) by the gap density (use the closed ratio condition in a subsequential limit). Absorb the first term.
For fixed k use the minimum and maximum instead, giving bounded velocities without this estimate.

8 [1,7]. Take a joint subsequential limit at every rational local time of the lifted points indexed outward on both
sides of zero, recording positions and velocities. One elementary coupling for countably many coordinates compactified
to [0,1] is to diagonalize the probabilities of all nested dyadic cells (level n splits the first n coordinates
to depth n). Represent cells by successive subintervals of [0,1] of these probabilities in fixed tree order.
A shared uniform draw avoids all limiting boundaries, hence yields coordinatewise convergence by shrinking diameters.
This also works in Step 6 including the bounded maximal missing fractions. Positions stay bounded for fixed index
by W, velocities are finite by Step 7 and the first moment bound in bounded intervals. At each rational time
the limit is locally finite with distinct points, none at zero and no two at distance two by Step 1 (use small
open neighborhoods and finite index truncations). Expected counts of ordered pairs in bounded open regions are
bounded by area for growing k, and with |u|>A,|u'|>B by O(area/(AB)) for A,B>=4, by uniformity and Step 7.
For fixed k apply the bounds without tails on arcs shorter than k for distinct labels, with periodic copies at spacing k.
The snapshots represent the very same lines. A finite position and velocity predict a bounded position at another
rational time, whose index stays bounded by local finiteness and convergence of the ordered lists in both directions.

9 [5–8]. At each rational time, nonparallel consecutive lines bound an empty interval throughout the open time
range where their directed distance lies in (0,2). Indeed an interior intrusion persists over a positive interval
of displacements and survives approximation. Step 5 applies to every fixed index since the expected count of bad
starts in any bounded interval is o(1) by the random origin (pass to a further subsequence for almost sure convergence).
Likewise Step 6 excludes a zero slope next to a nonzero slope.
Indeed the limsup uniform-label probability of a ratio above a cutoff tends to zero as the cutoff grows, and the expected
count of such starts in a fixed interval is that probability times its length. The same transfer gives both sign rules.
At fixed k both extremes persist and the signs must change by periodicity.
For growing k all velocities cannot be equal. Each tail class
u<=0 and u>=1 appears almost surely by Step 1 variance in arbitrarily large intervals (absence probability <=100/l
before passage, with an immaterial rounding error, and these mark conditions are closed). Hence all adjacent slopes
are nonzero. There must be opposite signs somewhere at time zero. Otherwise marks are strictly monotone throughout.
For each rational threshold there is at most one transition across it on this event, impossible by spatial translation
invariance (inherited from uniform origin by convergence off boundaries, so each unit cell has equal probability).
## An impossible sequence at a common collision
10 [6,9]. At the opposite signs orient time and space so the middle line I moves faster than both neighbors J,L
in left-to-right order J,I,L. Write p=i-j>0,r=i-l>0 for velocity differences, lowercase denoting velocities.
At the future meeting T of I,L the distance I-J is D=x+p y/r>=2. The past meeting of J,I similarly gives
y+r x/p>=2. Both equalities require x+y=2, excluded by Step 8. By reversing both axes if necessary take D>2.
Write U for the J,I meeting. Until t0=U+2/p the gap J,I persists from U, and I,L persists from strictly before t0 to T by Step 9.
Throughout, persistence refers to open intervals and forbids even a third line entering strictly for a moment.

11 [10]. At rational times t in (t0,T) let H immediately precede I. It is strictly above J by the gap bound.
At t0 it was at or below J. Indeed H cannot cross I in [t0,T) as it would enter I,L on one side,
and J,I were adjacent immediately before t0. Hence h>i. Its meeting with I must occur at T, since any later
meeting leaves the shrinking gap H,I open to L just after T, contrary to Step 9. This uniquely determines H
independently of t (two candidates through the same event are ordered throughout t<T, only the closer can precede I).
Taking t down to t0 gives H(t0)=J(t0) by the gap bound, so h-i=2/(T-t0). H,I persist throughout (t0,T).

12 [11]. At a rational time just after t0 with H-J<2 take the immediate predecessor B of H. Either B=J or
J<B<H there. In the latter case B(t0)<=J(t0) since J,I were adjacent and B stays below H back to t0:
a crossing into H,I is forbidden. Strict inequality would put J inside B,H at B's crossing of J on the side
just before it, with gap still strictly between zero and two. Thus B(t0)=J(t0), j<b<h.
The growing gap B,H must reach two by T or I invades it just afterwards. Equality would give b=i and B,I
parallel at distance two forever, excluded. Thus b<i. In either case replace (J,I,L) by (B,H,I) with U'=t0,
D'=(h-b)(T-t0) in (2,D]. Step 9 supplies the growing gap, and H,I persist from U' to T. This repeats Step 11.
Since T-U contracts by (D-2)/D at each step with nonincreasing D, the middle velocities increase without bound.
This already contradicts bounded velocities at fixed k.

13 [8,11–12]. For growing k all events are localized near the same finite position at T. Restrict T and this
position to [-M,M] for arbitrary integer M. For late steps put S<=i<2S with S dyadic large. Since j never
decreases, p<=3S and T-U>=2/(3S). If h<=S^5 take dyadic A<=h<2A. At a grid time of mesh 1/A immediately
before T two lines of speeds >S/2,>A/2 occur in [-M-3,M+3]. The union bound by Step 8 costs O_M(1/S)
per A, hence O_M((1+log S)/S). If h>S^5 then D-2=2p/(h-i)<12/S^4. The present J and previous middle
line are separated by two at U and D at T, hence within 12/S^4 of two throughout. Both stay in [-M-6,M+6]
on the last 1/(2S) before T (previous middle speed eventually between zero and 2S). On a grid of mesh 1/(3S)
this costs O_M(S/S^4) by the area bound. Both series converge over dyadic S, so the probability of arbitrarily
late steps is zero. Axis reversals preserve these estimates. This contradiction proves Step 1.
## Higher rank and ordinary covers
14 [1–13]. For distinct rows in any integer dimension define Gamma by allowing independent torus times for
all coordinates and a free common shift. Restrict to an integer direction separating rows (avoid finitely many
hyperplanes by using powers of a large integer). Thus k Gamma>=a_k, sharp over unrestricted distinct rows by
embedding one-dimensional offsets. A positive distinct ordinary projection after adding a common integer gives
c_k<=k Gamma by restriction, with c_k the infimum of k times the ordinary shifted maximum. This inequality
cannot lift small ordinary witnesses in reverse. For ordinary positive speeds of midpoint m and diameter D,
a maximizing free shift can be matched by changing time by <=1/(2m), with residual <=D/(4m). Hence kD/m
tending to zero gives liminf k L_shift>1, uniformly even for unrestricted phases.

15 [1–2]. For a two-by-n grid (n>=2) the two rows can slide independently at a common longitudinal time.
The worst gap W in unit circumference is the maximum over time of the smaller row maximum (align empty arcs).
Each row has all gaps <=W on an event of probability P, with the two probabilities summing to at least one.
A random gap in that row has density <=n-1 by Step 2 rescaled. On this event its mean is 1/n and its conditional
density <=(n-1)/P for P>0, so W-1/n>=P/(2(n-1)) by packing against W. Hence k Gamma>=1+n/(4(n-1)).
At n=2 the row separations t and t+1/2 attain equality. The argument allows arbitrary phases.

16 [1, scope]. Replay tests phases h i²/q by zero-based index on APs of sizes 6–20 and product sets, h=1,2
and q=3,...,13. These give upper bounds by testing all pair collisions (gaps are affine between them). It also
sweeps ordinary intervals after replacing speeds 4,8 without alignment. Exact a_6, the best uniform margin,
general grid optima and liminf c_k remain open. Finite checks do not certify the limiting argument.
