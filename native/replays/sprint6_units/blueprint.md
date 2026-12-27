# Both unit classes must occur in the middle interval

External draft against fd415a457ea57c60f2c91c7027577ad0768629b2. The finite argument is self-contained.
We adapt Sprint 5 differences Steps 2–11 and filters Steps 2–4, splitting the variables themselves mod 6.
The interval is now (1,7/4). The earlier (9/8,3/2) result for the union gives no individual class bound.

**Step 1 [claim].** Let n→∞, H=⌊9n/4⌋, V⊆[1,H] integral, |V|≤n+o(n). Test every reduced b/q, 0≤b<q,
for 1≤q<n, n<q<2n or H<q<3n. A hit is ‖vb/q‖≤1/n for some v∈V. Assume o(n²) misses,
or that the circle measure of t with every ‖vt‖>1/n tends to zero. Suppose liminf min_{g=1,2}|V Δ g[1,n]|/n>0.
Then for **each** e=1,5, Ω(n) selected labels h satisfy n<h<7n/4 and h≡e mod 6. Hence even one class with
o(n) such selections implies min_{g=1,2}|V Δ g[1,n]|=o(n), by passing to a subsequence. Full ordinary tests suffice.

**Step 2 [stronger statement].** At integer P≥3 take M with prime divisors precisely the primes ≤P. Choose nonempty W
of units mod M all ≡e mod 6. On G=6ℤ/Mℤ require the operator T f(x)=avg_{a∈W} f(x+a−e)
to have norm ≤1/4 on mean-zero L²(G) with uniform probability. Define
J={h∈ℤ : n<h<7n/4, h mod M∈W}, K={h∈J : λ(h)>1−1/P}, λ(u)=∏_{odd primes p|u}(1−1/p).
Write r(A)=|V∩A|/|A|, zero if empty. Under Step 1 there is an absolute c>0 such that

    liminf_{P→∞} inf_{e,M,W} liminf_{n→∞} min(r(J),r(K)) ≥ c.

The filter is fixed before taking n→∞. For example use all units ≡e, or a CRT product keeping at least 4/5
of each local ambient fiber, within the units. The ambient fibers modulo powers of 2 and 3 fix the class of e
modulo 2 and 3 respectively, and at other primes are unrestricted. On a fiber of size m an average of k
allowed translations has centered norm ≤(m−k)/k by summing the complementary translations instead.
Tensor the orthogonal decomposition into constants and centered functions. This also proves admissibility
after adjoining full unit sets at new primes ≥5. Without splitting residues, the single-class condition at 3
gives a permutation on residues, of centered norm one. It cannot give the old contraction by itself.

**Step 3 [orders].** In the measure case discard q within ηn of n,2n,3n for fixed 0<η<1/2 at cost O(ηn²+n).
At other misses distances are ≥1/n+η/(3n) by the mesh 1/q. Arcs of radius η/(20n²) stay strictly clear
by the height bound and are disjoint by spacing ≥1/(9n²). Let η↓0. For q>n write b=x⁻¹ mod q, 0<x<q.
The parametrization is injective in (x,q). For either coordinate, discard o(n) labels with too many misses,
leaving o(n) per coordinate uniformly by the square-root bound. Call remaining pivots good.

**Step 4 [marks].** For a fixed parity, the count of labels coprime to u=O(n) in length T is Tλ(u)/2+O(√n)
unless both are even. For a compatible class mod 4 replace 2 by 4, and for a compatible class mod 6
use Tλ₆(u)/6 with λ₆ omitting the factor at 3. Compatibility means gcd of the class, modulus and u is one.
This is inclusion-exclusion with the divisor bound. Within a parity λ has limiting law Λ=∏_{p odd}(1−1/p)^{B_p}
with independent Bernoulli(1/p) bits. Within a class mod 6, λ₆ has the same law with 3 omitted.
Position in a fixed scaled interval is independently uniform, by CRT and the bound 3n/Y on the total of
Σ_{p>Y,p|u}1/p through 3n. E[Λ⁻¹]<4/3 and E[Λ⁻²]<2 by multiplying factors 1+((p/(p−1))^j−1)/p
through 511 for j=1,2 and bounding the remaining product by 510/507 since increments sum to ≤Σ_{k>511}3/(k−1)²≤3/510.
For 0≤z≤1 we have Pr(Λ≤z)≤min(2z²,z). Use the second moment and, for z≤3/5, Markov on Λ⁻¹−1.
For t=1−z in [1/5,2/5], avoiding 3 and using Σ_{odd k≥5}1/k²≤1/8 gives Pr(Λ>z)≥(2/3)(1−1/(8t))>t
by concavity. For 0<t<1/5 take odd A within one of 1/t. Avoiding odd primes through A costs probability factor
≥1/√A by multiplying (k−1)/k≥√((k−2)/k) over all odd k≥3 through A. The remaining reciprocal sum has mean
≤1/(2(A+1))≤t/2 by telescoping 1/(k²−1), so Pr(Λ>z)≥1/(2√A)>t. The same upper bounds hold with 3 omitted.

**Step 5 [absolute gaps].** Except at o(n) labels y<n, some multiple of y is selected, since otherwise φ(y)≥yλ(y)/2
misses per y and Step 4 give a contradiction. Thus y or 2y is selected a.e. for 3n/4<y<n. The same holds below 3n/8
by testing x=y at H+2y<q<3n, where only y and 2y can hit. Trim a fixed neighborhood of the upper endpoint,
apply Steps 3–4, then remove the trim. Here and below a.e. for labels allows o(n) exceptions.
Pass to limits of counts divided by n. Let s count omissions from [1,n], m its part through 3n/4.
Above n there is mass ≤s. For good omitted x≤3n/4 take odd 7n/4<q<2n. Only q,q±x remain, above n,
with each answer serving at most three q. Hence λ(x)≤24s+o(1), so m≤864s².
Reserve the doubles of omissions above 3n/4 through n, leaving ≤m. For good omitted even y there, take odd
n+y<q<2n. Only q and q−y remain, odd, above n and disjoint over q. Thus (1−y/n)λ(y)≤2m+o(1).
The even omission mass E there is ≤m E[Λ⁻¹]≤2m by integrating in position. For omitted odd y use q≡0 mod 4,
so neither answer is a double of an odd omission. Then (1−y/n)λ(y)≤4(m+E)+o(1) and the corresponding mass
is ≤4(m+E). These closed mark bounds use weak convergence. Hence s≤15m≤12960s².
Let u count omissions from 2[1,n]. Odd mass is ≤u. For omitted even x≤H/2 the same odd 7n/4<q<2n test
leaves only odd alternatives q,q±x, giving λ(x)≤24u+o(1). For H/2<x<2n use order x itself.
Only odd answers congruent to ±b⁻¹ mod x can remain, each covering at most two numerators, so λ(x)≤4u+o(1).
Thus u≤1152u². Both s,u are positive by size and distance, hence ≥1/16384.

**Step 6 [diagonal].** If the absolute bound for r(J) fails, take sequences and filters with P→∞ then n sufficiently
large at each stage so r(J)→0, the size error is o(n), and both omission counts are ≥n/16384−o(n) by Step 5.
Fix e by subsequence. Write w=6|W|/M. Require M²/n→0 and misses o(w²n²), so discarded pivots number o(wn).
In any fixed subinterval of (1,7/4) the J count is asymptotic to length times wn/6. At fixed filter the limiting
mean on J of Σ_{p>P,p|h}1/p is Σ_{p>P}1/p²≤1/P by CRT up to Y and Step 4's tail divided by the fixed density,
then Y→∞. Choose n large enough for mean ≤2/P. Thus every interior point admits approaching good omitted
class-e pivots with λ₆→1 by shrinking intervals slowly. All further fixed-filter error conditions below are finite
at each stage and imposed before increasing P.

**Step 7 [localized linear inequalities].** For each class mod 6 take subsequential weak limits with weight 6/n
at x/n for selected x, and for activation of x or 2x. Denote their densities by F and Z with class understood.
Both lie in [0,1] by interval domination. Extend F by zero outside (0,9/4). Fix x or q as pivot in Step 3
and vary the other coordinate in a class satisfying gcd(x,q,6)=1. Write A for pivot activation density,
F for a single answer or Z for a pair. At Lebesgue points we use

    A(pivot) + Σ |a| F(image) ≥ 1,

where other answers have form a times the trial coordinate plus a multiple of the pivot, a≠0, in the resulting class.
Indeed take a joint weak limit of inactive labels marked by λ₆, dominated by length times the Step 4 law with 3 omitted.
At almost every position with inactive density >0 let z be the essential supremum of the conditional inactive marks.
Then 1−A≤Pr(Λ≤z)≤z by domination (omitting 3 only increases Λ), and (position,z) belongs to joint support by a countable open basis and closure.
Approach it by good inactive pivots. Over a small fixed trial interval the coprime fraction tends to z by Step 4;
each injective image fits in an interval |a| times as long up to vanishing drift. Divide by trial length and shrink.
This works along segments with nonconstant pivot and nonconstant contributing images since null sets pull back to null sets.
For a constant omitted pivot of Step 6 take z=1, A=0. A constant strictly exterior image contributes zero.

**Step 8 [bins].** In units n/8 let column 6i+r be the mean of F in bin (i,i+1), class r, for 0≤i<18,
and 6(18+i)+r the mean of Z for i=3,4,5,8. Unused columns in the 162-column box are harmless.
The first three rows in system.py base are size and Step 5's gaps. For 0≤i<9, p=0,1,2 sum F in classes p,p+3
and the two F means of class 2p in bins 2i,2i+1. This dominates the sum of the two activations by injectivity
of doubling. The latter sum is two by Step 5 when i=0,1,2,6,7. Else bound each Z also by its own F and the same
two doubled outputs. For i=4,5 and each r, Z plus all F means of class mr mod 6 in bins mi through m(i+1)−1,
summed over m≥3 and clipped to 0..17, is ≥1 by the multiple test and injectivity for each m.

**Step 9 [segments].** Integrate Step 7 over x=a+sθ, q=b+tθ in bin units, integers 0≤a<18, 8≤b≤24,
(s,t)=(1,1),(1,−1),(1,2),(1,0),(0,1), 0<θ<1, 0<x<q. Take all compatible class pairs.
For 8<q<16 the possible answers are x,q,2q,q−x,q+x,2q−x,2q+x,3q−x by residues 0,±x and 4q−x>18.
Pivot at q on segments with q≥9 throughout, else at x requiring x≤8 throughout. For 18<q<24 require 2x<q, giving x,2x,q−x,q−2x by residues 0,±x,±2x.
Pivot at x, taking Z where available for varying x. Else bound pair activation by F(x)+2F(2x) by injectivity
in a fixed class, or by Step 6 when x is a permitted constant and 2x>18. For a fixed exterior order 18 or 24
approach from inside the open order range by one-sided trials. Reject constant forms unless strictly above 18
or the single pivot in class e strictly between 8 and 14. Thus degenerate zero forms are rejected too.
A form with nonzero slope m averages to the sum of its full bins divided by |m|. No within-bin interpolation occurs.

**Step 10 [rectangles].** Take independent coordinates d∈(i,i+1), v∈(j,j+1) in bin units, 0≤i<8≤j<18.
Require throughout that h=v±d is in (8,14), specifying classes mod 6 giving h class e.
If min(h,v)>9 and h+v<24 use q=h+v, x=min(h,v). Otherwise allow h=v−d, v+d>18, v<16
with q=v, x=d (then v+h>18 since h>d). Require a single choice throughout, checked on corners with
weak inequalities. In either case for coprime integer d,v in these scaled bins the only answers are h,v,d
by Step 9, with bounded reuse of (x,q) since each fixed sign and geometry is invertible. This yields the list pairs in system.py.

**Step 11 [coupling].** Sample independent uniform residues of d,v modulo M in their prescribed mod-6 classes
conditioned on h mod M∈W. Then sample the two labels independently in their bins given these residues.
Marginals on residues stay uniform. On identifying each class with G the transition is T up to translations
and reflection, hence centered norm ≤1/4. The sampling weight relative to uniform labels of the prescribed
classes is at most (1+o(1))/w by Step 6. Common primes ≤P are impossible, and at fixed filter the limsup
probability of any larger common prime is ≤Σ_{p>P}1/p² by CRT through Y and counting both multiples
above Y at cost O(1/(wY)), then Y→∞. Impose error ≤1/P on the diagonal for these finitely many rectangles.
Thus joint omission has probability o(1), since missed rows cost o(1) and each selected h in J has O(n) representations.
For limiting omission fractions f,g, the two conditional omission rates given residues have means tending to f,g
and variances at most f(1−f),g(1−g) in the limit. Apply the norm bound to their centered parts to obtain
fg≤√(f(1−f)g(1−g))/4, i.e. 16X+16Y−15XY≥16 for selected fractions X=1−f,Y=1−g, including zero cases.

**Step 12 [exact contradiction].** Bisect the indicated column interval into both closed halves at each tree node.
At leaves an upper bound u for X forces Y≥16(1−u)/(16−15u) and conversely. With lower bound l for X use
16X+(16−15l)Y≥16 and likewise with X,Y swapped. For the resulting rows Az≥b and nonnegative integer weights t
verify t·b>Σ_j max(0,(tA)_j), impossible in the unit box. Per class there are 5,289 linear rows, 94 pairs,
46 leaves and 4,548 positive weights. The class-5 tree transports to class 1 by r↦−r on columns, preserving
all forms and compatibility. verify.py rebuilds both systems and checks both contradictions at every leaf.
This symmetry is of inequalities only. The half mixture of grid profiles passes the linear rows but violates 47 pairs.
The exact finite replay does not verify the analytic steps.

**Step 13 [consequences].** For the resulting bound c₀>0 on r(J), adjoin all unit sets at P<p≤BP with fixed
integer B>4/c₀. The retained fraction tends to ∏_{P<p≤BP}(1−1/p)≥1/B by including all integers P+1 through BP.
Of these retained labels at most a limiting 1/B fail K by Step 6's mean bound at BP. Since |K|≤|J|, r(K) has iterated bound c₀/(2B)
in Step 2. Extending any fixed filter shows positive linear counts in it, giving Step 1.
This excludes 012/045, 013/035, 123/345 and 134/235 as middle supports. It leaves 015,125,145,135 undecided.
For actual weak limits the class masses agree with interval counts divided by n. A Case 1 limit is away from
both grids since a vanishing distance subsequence yields a grid limit, each satisfying signed tiling at unit shift 1.
For grid 1 a unique translate lies in (−1,1). For grid 2 the two in (−2,2) have opposite marked parity a.e.
No exclusion of general mixed profiles, indexed-test conclusion or exact-clearance claim is made.
