# Parity-only divisibility cannot cover the finite rows at height 9n/4
Sprint at 453570f1. See helium-parity-review and helium-ceiling-review for the checked snapshots.

**Step 1 [claim].** Put C=9/4. Let n→∞, V⊆[1,Cn] integral, |V|≤n+o(n). For each fixed d≥1 and interval I⊆[0,C],
suppose (d/n)#{v∈V : d|v, v/n∈I} converges to a limit depending on d only via gcd(d,2).
Suppose only o(n²) rows miss among reduced 0≤a<q at times a/q for q≤2n and (a+1/(3n))/q for q≤n.
A hit requires some v∈V with ‖vt‖<1/n. Then min_{g=1,2}|V Δ g[1,n]|=o(n).
In particular no such sequence with |V|<n hits all rows. The first shift j=1 in the proposed Step 7 is unnecessary here.

**Step 2 [parity].** Write F₀=E,F₁=O for the even and odd limiting densities, normalized by 2/n, zero off [0,C].
Interval domination by length gives densities in [0,1]. Set S=∫(E+O)≤2. Indices on F are mod 2.
The limits at even d give E, those at odd d give (E+O)/2. By subtraction, on inputs of parity r the density
of 1_V(kq) (zero extended) at q/n=x is F_{kr}(kx) for fixed k≥1, even after requiring any fixed odd divisor of q.
The input normalization for an odd divisor m and one parity is 2m/n. In particular both classes 0 and 2 mod 4 have normalized density E. No balance of 1 and 3 mod 4 is assumed.

**Step 3 [selection].** At any point in the support of (1−F_r)dx restricted to an interval choose missing h of parity r with h/n
approaching the point and Σ_{odd p|h}1/p→0 (p prime). We may require o(n) exceptional rows with h as denominator
or as a fixed inverse label (a≡h⁻¹ mod q) for q>n, h≤n. In the latter role each missed row costs at most one h.
Indeed, discard o(n) labels with more than o(n) exceptions by averaging. In a fixed neighborhood impose coprimality
to all odd primes ≤P. Inclusion-exclusion and Step 2 preserve the positive missing fraction there. Among the allowed
integers the mean remaining reciprocal sum is ≤Σ_{j>P}1/j²+o_P(1) by counting multiples in each progression
(the endpoint errors after normalization are O_{P,I}(log n/n)). Average, then diagonalize with shrinking neighborhoods.
Likewise select q/n→x missing q and 2q if F_r(x)+E(2x)<1 at common Lebesgue points, by subtracting both counts.
Selection of a missing pair also discards exceptional third-shift orders. For these selections all but o(n) labels of any parity compatible with coprimality at 2 are coprime to the selected label.

**Step 4 [plain].** For q≤n only multiples can hit. All but o(n) such q have a multiple in V. Indeed,
Σ_{q≤2n}(q/φ(q))²=O(n) by squarefree expansion and convergence of ∏_p(1+((p/(p−1))²−1)/p).
Discard q<εn and q/φ(q)>1/ε, count φ(q) misses per failure, then let ε↓0. Thus a.e. on 1/2<x<1
    Σ_{k=1}^4 F_{kr}(kx) ≥ 1,       hence F_r(x)+E(2x) ≥ 1 for x>3/4.
This follows by interval summation. For n<q≤2n and h a unit mod q, the hits at inverse h are exactly 0,±h mod q.

**Step 5 [third shifts].** Clearing denominators gives |ne+v/3|<q, e≡av mod q, so e=0,−1. The labels are
q,2q and v>3(n−q) with av≡−1 mod q. Put D_r(x)=F_r(x)+E(2x). For a.e. 0<x<3/4 with D_r(x)<1,
select q by Step 3. For parity j with r or j odd,
    F_j(w)+F_{j+r}(w+x) ≥ 1          for a.e. 3−3x<w<3−2x.
Indeed, for integers v of parity j in compact inner intervals here, the unit class of v requires v or v+q since
v−q is too low and v+2q exceeds Cn. Distinct v there specify distinct numerators. Sum, divide by n/2 and differentiate.
Consequently D_r≥1 a.e. below 3/8. For 3/8<x<3/4 a deficit forces O=1 a.e. on (C−x,3−2x).
The inequality also holds at any common Lebesgue point including one-sided endpoints. In particular we may use
w=z−2x for fixed z with 3−x≤z≤3, a.e. in x, because both arguments have nonzero slopes.

**Step 6 [odd boundary].** Let t be the essential supremum of {0<y<2:O(y)<1}, taking t=0 if empty. Set e=2−t.
Thus O=1 on (t,2) a.e. Step 5 gives D_r(x)≥1 whenever C−x<t<3−2x in its last range, up to null sets.
For t≥3/2 take odd missing q/n→t from below by Step 3. At q, input h of parity r, 0<h<q,
the only candidates besides q are h,q−h,q+h,2q−h up to o(n) endpoints. Since 2q>Cn, interval summation gives
    R_r(x)=F_r(x)+F_{1−r}(t−x)+F_{1−r}(t+x)+F_r(2t−x) ≥ 1      a.e. on (0,t).

**Step 7 [fixed missing small label].** For d in the support restricted to [0,1/2], take missing h≤n/2 of parity r with h/n→d as in Step 3.
On y=q/n∈I=(l,h')⊂(1,2), q of parity j, r or j odd, the other labels are q,q±h,2q,2q±h, since 3q−h>Cn.
Using F[I]=∫_I F, interval summation gives
    |I| ≤ F_j[I]+F_{j+r}[I−d]+F_{j+r}[I+d]+E[2I]/2+(1+r)(F_r[2I−d]+F_r[2I+d])/2.
Indeed each doubled map runs through one class mod 4. For even outputs both classes have density E,
for odd outputs either class costs at most twice O. Moving endpoints lose o(n) labels. If 2l−d≥C only the first three terms remain.
Trimming I by d at each end, then enlarging images back to I and 2I, gives
    |I| ≤ 2d+F_j[I]+2F_{j+r}[I]+E[2I]/2+(1+r)F_r[2I].
For the first missing point d capped at 1/2 this trimmed inequality holds even if the cap is attained, by length.

**Step 8 [wide, e≥1/4].** Use units 1/N with N=48, m=NC. All lengths and integrals scale by N.
Box the two initial full lengths from Step 7 by [a,c],[b,d]⊆[0,24] in these units. For either length p in [A,D],
the corresponding F is full up to A and D F[(0,i)]≥ip for integers 1≤i≤D, since D min(i,p)≥ip.
For t≤3/2 retain only odd fullness on (72,96), code T=0. Otherwise Nt=T+u, T=72,…,83, 0≤u≤1.
Retain odd fullness on (T+u,96) and R over 0<x<2T−m, omitting the fourth term which is beyond support.

**Step 9 [wide rows].** In verify.py macro() emits RHS and terms (r,l,h,k) charging k/12 times F_r[(l,h)]
or the scalar prefix at index l if r=2. On unit x intervals apply Steps 4–6, including the deficit exclusion of Step 6
only when valid throughout the t slab. For x=i+θ, 0<θ<1, apply Step 5 with selected integers 3N−i≤z≤3N.
For a sole lift charge F_j[(v,v+1)] with m−i≤v≤3N−2i−2. Pair x with w=v+1−θ in reverse order.
Then w+x=v+1+i>m lies strictly outside support, w>m−x>3N−3x, and w≤3N−2i−1−θ<3N−2x. Thus a deficit forces F_j(w)=1 at Lebesgue points,
and the slope −1 gives the claimed integral. Add D_r to every lift cost to cover D_r≥1 as well.
Use the prefix rows, trimmed Step 7 and, if D<24, untrimmed Step 7 with shifted images enlarged over [A,D].
All Jacobians are exact. Nonzero dual weights suffice on a subset of these rows.

**Step 10 [narrow, 0<e≤1/4].** Write V₀=∫_{1−e}^1(E+O). Then e≤V₀≤2e by R on (1−e,t/2), since t+1−e≥C.
Step 4 gives V₀+E[(t−e,2)]≥2e. Write W for V₀ plus both masses on (0,2e) and (2−3e,2+e).
Integrate both R on (2e,1−e). The first three image intervals are disjoint outside W, the fourth beyond C,
so S≥W+2(1−3e), whence W≤6e. This uses the three windows of Wave 21B Phase 1 Steps 18–20.

**Step 11 [narrow rows].** In units e/N, N=8, use low coordinate Nx/e and high coordinate N(1+(2−y)/e).
High odd is full on (N,2N). local() uses twice the coefficients, indices 0,1 low, 2,3 high, 4 the scalar NV₀/e.
Use D_r≥1 below e and R on (0,2e), fourth term absent. Add Step 10's scalar row. For d≤e and y∈(2−3e,2)
the triple in Step 7 suffices since 2y−d≥4−7e≥C. For the first missing even d capped at e use four boxes
[a,c] of width 2 in scaled units. Force even fullness to a and for c<N use trimmed odd triples with penalty 2c
and direct odd triples on (l,h) in high coordinates when h+c≤4N, enlarging images over the box.
Use also the following two rows in original units from odd missing labels, adapted from Wave 21B Phase 2 Steps 10–11.
    e ≤ E[(t,2)]+O[(t−e,t)]+O[(2,2+e)]+2O[(e/2,e)],
    e ≤ E[(t−e,t)]+2O[(t−e,t)]+2O[(0,e/2)].
For the first take the last odd gap d=e−s on (e/2,e), so s≤O[(e/2,e)], and use even y∈(t+s,2−s).
For the second trim (t−e,t) by the first gap below e/2. Either row is trivial if the corresponding half is full.

**Step 12 [dual check].** Add rows with nonnegative weights in millionths from weights.json. For unit mass price 1,
integrate the residual 1−load where full, min(0,1−load) elsewhere. For each scalar minimize its residual at the two bounds.
Adding this to the weighted RHS lower-bounds the cost for any measurable profile. In Step 9 endpoints have integer intercepts
and slopes 0,1 in u, so their order is constant on (0,1), and this bound is (1−u)B(0)+uB(1) by continuity at ties.
The exact replay gives S≥192022711/96000000>2 on 237 boxes covering Step 8, W/e≥6020833/1000000>6 on four boxes
covering Step 11. This excludes all e>0. No regularity or constancy inside bins is needed.

**Step 13 [e=0, adapting astra-macro Steps 10–11].** Select missing odd k/n→2 by Step 6. For all but o(n) integers
0<h<k/2 exactly one of h,k−h,k+h,2k−h is present. Indeed there are at least n−o(n) covered disjoint lists and at most n+o(n) selected labels.
Hence E(x)+O(2−x)=1 a.e. on I=(1/4,7/4) by averaging and reflection. For all but o(n) integers 0<m<n/4,
m or 2m is selected by Step 5's exact rows and the totient bound in Step 4. Thus k−m or k−2m is absent by uniqueness.

**Step 14 [order].** In any closed interval J⊂I shorter than one fifth its distance to the endpoints of I, take
h<z in nJ divisible by D=2(P!) with P≥4 fixed. Put m=(z−h)/2. If k−2m is missing use denominator k−2m at inverse h.
If k−m is missing use it first at inverse h then at h+m. In each step of length s the only labels besides k−s
are the starting label l and k−(l+s), since k−s+l>Cn and 2(k−s)−l>Cn. Thus absence at h forces absence at z by
uniqueness at z and, if needed, h+m. Uniqueness extends above k/2 by reflection. Exceptions cost o_P(n²) pairs,
since each missed row determines m and l up to bounded multiplicity. Coprimality at primes ≤P holds eventually.
For a larger common prime p one has (h,z)≡(0,k),(0,2k) or (−k,k) mod p. Thus the cost by CRT is
O(Σ_{P<p≤3n}(n/(Dp)+1)²)=O(n²/(D²P))+o_P(n²). For fixed separated subintervals J₁<J₂ of J count missing h and
present z. Divide by (n/D)², use Step 1 on D and send P→∞. Thus (∫_{J₁}(1−E))(∫_{J₂} E)=0.
Differentiating at ordered points makes E binary nonincreasing a.e. on J and hence by overlap on I.

**Step 15 [cutoffs].** Thus on I the cutoffs of E,O are c,2−c respectively. Step 4 forces c≥7/8, since otherwise
E(x)=E(2x)=0 on a subinterval of (3/4,7/8). If c≠1 one parity is absent just below 1. Then E=1 just below 2
by Step 4, and O=0 just above 0 by Step 13's uniqueness. At d=0 Step 7 with r=1 therefore precludes simultaneous
vanishing of both parities on any interval inside (9/8,2). As 2−c≤9/8 this forces c=7/4.
For c=1 or 7/4, E is full below 1/4 by Step 7 with r=0,j=1 on (11/8,3/2), where all odd leaves would vanish
for any missing d<1/4. For c=1 the same holds for O by r=1,j=1. For c=7/4, E is full on (7/4,2) by Step 4.
By mass these give exactly the two grids in Step 1 in the limit, proving its o(n) conclusion.

**Step 16 [strict separation, adapting astra-search Steps 2–5].** Suppose |V|<n and every ordinary row through 2n hits.
For g=1,2 separately form cells {gx}, x=1,…,n. When x>3n/4 add 2x for g=1, or add x for g=2 and x odd.
Within each family the cells are disjoint. If s cells are empty, s>0 and fewer than s selected labels are outside all cells.
For an empty x≤3n/4 take odd q coprime to x, except in the first line use parity opposite x. Test inverse gx.
The following list gives the q interval (in units n) and the only possible hits, truncated at Cn.
- g=1, x≤3n/8, (11/8,3/2), q and q±x.
- g=1, x>3n/8, (7/4,15/8), q and q±x.
- g=2, x≤3n/8, (7/4,15/8), q, q±2x and 2q−2x.
- g=2, x>3n/8, (1+x/n,9/8+x/n), q, q±2x and 2q−2x.
Indeed q>gx and 2q,3q−gx>Cn. For g=1 all candidates exceed n and are odd or outside (3n/2,2n].
For g=2 all odd candidates are above n or below 3n/4 and the even candidate exceeds 2n.
An empty x>3n/4 is impossible at g=1 by the multiple test at x. At g=2 test q=2x and inverse h for odd n/4<h<n/2
coprime to x. Only h,2x−h,2x+h can hit, all odd outside (3n/4,n].
Each trial thus needs an outside speed and each speed serves ≤4 trials per x. Inclusion-exclusion gives
≥nφ(x)/(16x)−O(√n) trials, by counting the required parity and pairing divisors. Since x/φ(x)≤1+log₂ n
by ordering the prime factors, each empty x satisfies x/φ(x)≫n/s. Step 4's second moment gives s≫n,
contradicting Step 15 for the approximating grid.
Thus there exist fixed D,η>0 such that every sufficiently large proposed cover with n−1 speeds has some d≤D and interval I
where the normalized count in Step 1 differs by ≥η from that at gcd(2,d). Otherwise diagonalize and take weak limits
on every fixed progression by compactness, using interval domination to remove endpoint errors.

**Step 17 [scope].** For the same conclusion it suffices to assume the limits at d dividing 4 times an odd squarefree integer,
and at d=8. Use Step 2 only for the needed divisors, replacing P! in Step 14 by the product of primes ≤P. Only k=4 needs 8.
By triangle.md Steps 4 and 11 one may replace the third shifts in Step 1 by plain rows at 2n<Q≤3n with
least positive signed inverse ≤n. Compare the real almost-cover results THM_W21B_Q2_ALL_5_2 and THM_W21B_Z2_ALL_9_4.
Steps 5 and 7 here replace the extra denominator families used in their wide cases. For nearby height results see
[Peng](https://arxiv.org/abs/2612.20846) and [Dumitru–Nacu](https://arxiv.org/abs/2612.35780). No priority claim.
Run python3 -OB native/replays/sprint_astra_parity/verify.py from the repository root. This checks local finite
identities and dual arithmetic. Limit arguments require review. General divisor bias and the all-n test remain open.
