# Ordinary tests force each nonzero even class in the middle

**Step 1 [claim].** Only the orders below enter the proof. The finite controls include extra orders. Let n→∞, H=⌊9n/4⌋, V⊆{1,…,H}, |V|≤n+o(n). Test all reduced b/q, 0≤b<q, with
1≤q<n, n<q<2n or H<q<3n. A hit means ‖vb/q‖≤1/n for some v∈V. Assume o(n²) misses, or assume
the circle measure of times t with all ‖vt‖>1/n tends to zero. If liminf |V Δ [1,n]|/n>0, then for **each**
e=2,4 the lower limit of # {v∈V : n<v<7n/4, v≡e mod 6}/n exceeds an absolute c>0.
In particular o(n) in either class forces |V Δ [1,n]|=o(n) by subsequence extraction. The converse follows by counting.
This excludes 1235 and 1345, even allowing class 0 to be occupied without restriction.

**Step 2 [orders and marks].** For the measure version trim ηn around n,2n,3n for fixed 0<η<1/2 at cost O(ηn²+n).
Each remaining miss has margin at least η/(3n) above 1/n by the mesh 1/q. Arcs of radius η/(20n²) stay clear and
are disjoint by reduced spacing ≥1/(9n²). Send η↓0. From here on write positions and orders in units n/24, retaining
parities, gcds and residues of the actual integers. Ignore fixed interval endpoints at O(1) labels each.
Put ρ(d)=∏_{p|d,p≥5}(1−1/p) over primes. In a class b mod 6 with gcd(b,d,6)=1, the count of coprime partners
of d=O(n) in a moving interval of length L is nLρ(d)/144+O(√n) by inclusion-exclusion and divisor pairing.
In each class position and ρ have limiting product law by CRT and the bound 3n/Y on the sum through 3n of
Σ_{p|d,p>Y}1/p. Write Λ=∏_{p≥5}(1−1/p)^{B_p}, B_p independent Bernoulli(1/p), D(z)=Pr(Λ≤z). Finite expected
reciprocal sum gives Λ>0 a.s. Pass to subsequences for normalized counts and weak limits of activity or selection.
Within each class weight each label by 144/n. Densities lie in [0,1] by interval counts.

**Step 3 [estimates for D].** EΛ⁻²<13/10 by multiplying 1+(2p−1)/(p(p−1)²) through 4096. The remaining product
is ≤4096/4093 by the geometric series since increments sum to ≤Σ_{k>4096}3/(k(k−1))=3/4096. Hence D(z)≤13z²/10 for z≥0.
Also D(z)≤z for z≥0. For 0<z≤4/5 apply Markov to Λ⁻¹−1 with mean <1/5. For 0<t=1−z<1/5 take odd A within one of 1/t.
Avoid primes through A with probability ≥1/√A by multiplying (k−1)/k≥√((k−2)/k) over all odd k from 3 through A.
The independent tail reciprocal sum has expectation ≤Σ_{odd k>A}1/(k²−1)=1/(2(A+1))≤t/2. Thus Pr(Λ>z)≥1/(2√A)>t.

**Step 4 [ordinary lists].** At almost all positive d<24 some multiple is selected, since failure costs φ(d)≥dρ(d)/3 misses
(d in integers), trimming small d and small marks by Step 2. Here almost all permits o(n) exceptions. For each
coprime pair d,h use the inverse of x mod q as numerator. Hits have residues kx with |k|≤⌊q/24⌋, clipped at 54.
For 0<d<24 the following lists are exhaustive, as seen by adding and subtracting q.
* P, q=h, x=d, max(24+d,27+d/2)<h<48 gives d,h,h−d,h+d since 2h−d>54.
* M, q=2h+d, x=h, h>24, 54<q<72 gives d,h,h+d,2h.
* T, q=h+2d, x=d, 12<d<18, 54−d<h<72−2d gives d,2d,h.
* For d<9 invert d at 54+2d<q<72 to get just d,2d. Thus d or 2d is selected almost everywhere by trimming
  near 9 and small marks. This also holds in (18,24) by order d.
Each ordinary index recovers q,x and hence the inputs in its family. Discard o(n) pivots d by averaging so each
remaining good d has uniformly o(n) failed partners in these lists. Subsequent trims of fixed width tend to zero last.

**Step 5 [two activations].** Suppose e=2 or 4 has o(n) selections in (24,42). Keep them in V. For each fixed d
they affect only o(n) partners in any nonconstant affine role. Define low activity below 24 by selection,
also allowing selection of 2d when d>12. Define high activity of an odd v in (24,54) by selection, also allowing
selection of 2v when v<27 and 3∤v. Let W,U be the limits of high active counts times 2/n on all odds and 3/n on
units mod 6 respectively. Thus 0≤W,U≤5/4 and U≤3W/2.
Every odd d in (12,18) is active up to o(n) exceptions. Indeed take h≡e in T with h<42. This has positive length
after trimming, and gcd(d,e,6)=1. All d in (18,24) are active up to o(n) exceptions. Inactive even d in (16,18)
need 3d by order d. A low active omission costs its double below 48. Triples just charged are even, above 48
and divisible by three. High activations cost odd labels or doubles above 48 prime to three. These charges are
disjoint by range, residue and injectivity. In particular no triple charge is made on (12,16), where it could overlap
a low double. The size bound gives
    W ≤ lim (2/n) # inactive d in A,     A = (0,12) together with even d in (12,16).
This accounts for the surviving middle even lifts without imposing any sign symmetry on occupancies.

**Step 6 [rectangles].** Write X(i,r) for the bin mean activity on i<d<i+1, residue r mod 6. Use low activity below
24, high on odd labels above 24, with unused columns arbitrary. Then 72W=Σ high X and 48U=Σ high unit X.
In pairs(e) join a low bin in A to an odd high bin if a single rule covers all interior pairs d,v of those classes. Use
these tests, with gcd(d,v,6)=1. Linear endpoint checks are in system.py, also checked by verify.py.
* For odd d use M with h=v>27 and v+d in the missing class in (24,42), or M with h=v−d>27 in that missing set.
  Also allow M with h=v<27, 3∤v and v+d in the missing set. Here high activity explicitly includes the 2v lift.
* For odd d use P with h=v, v−d in the missing set and v+d either there or above 54.
* For even d in (12,16) use T with h=v. Low activity explicitly includes the 2d lift.
Thus for each good inactive d, all coprime v in a neighbor bin are active except o(n) partners. For means X,Y
at the low and high endpoints this gives 1−X≤D(Y) by Step 2, since ρ(d)≤Y+o(1) and the mark threshold is closed.
Every odd bin in A has k≥10 distinct neighbors. Counting them together gives 1−X≤D(72W/k).

**Step 7 [pair contraction].** For each edge sample residues of d,v modulo the product of primes 5 through P₀
uniformly conditioned on d+v being a unit there. Then sample labels independently in their bins and classes given
these residues. At fixed P₀ both marginals are asymptotically uniform. Relative to independent uniform labels the
weight is at most (1+o(1))√P₀ by Step 3's odd product bound. Smaller common primes are excluded by construction.
Larger common primes cost O(√P₀ Σ_{p>P₀}p⁻²)=O(1/√P₀) by counting multiples. Thus joint inactivity tends to zero by Step 6
taking n→∞ first, then P₀→∞. On each prime the transition is all ones minus a permutation divided by p−1, of
centered norm ≤1/4. Tensor the constant and centered subspaces. Conditional inactivity rates given residues have
variance bounded by their Bernoulli variance. Hence (1−X)(1−Y)≤√(X(1−X)Y(1−Y))/4, equivalently
    16X+16Y−15XY≥16,    X≥16(1−Y)/(16−15Y).
In particular X+Y≥1. This concerns two activity bits, with no independence assumption on three labels.

**Step 8 [even pivot lists].** Fix a good inactive even d in A. For coprime odd h each of the following lists must
contain a high activation up to o(n) errors. M gives h,h+d on 27<h<(72−d)/2 and on max(24,27−d/2)<h<27 with
3∤h. P gives h−d,h,h+d clipped at 54. T gives h alone for d>12.
Partition odd labels by their unique origin z in [24,24+d) modulo d. Eligibility for coprimality is constant on
each progression. For 3|d all eligible labels are units mod 6. Otherwise distinguish phases r=z/d mod 3, so the
lower M rule starting at progression index k requires r+k≠0 mod 3. Take disjoint lists by earliest finish on
each progression. Integrate the number taken over z, averaging phases when 3∤d. For d≥1 only boundedly many
indices occur. On the cells between translated endpoints the lists are constant. Step 2 therefore gives the
integral times nρ(d)/48 if 3∤d and nρ(d)/72 otherwise, up to o(n), for the count of disjoint lists. Thus
    ρ(d)L ≤ 24V₀+o(1),    V₀=W if 3∤d, U otherwise,
for any lower bound L on that integral. When d<1 use M on (27,71/2) with multiplicity ≤2 and P on (75/2,48)
with multiplicity ≤3, disjoint output ranges, giving the same inequality with L=31/4.

**Step 9 [packing.py].** For i≥1, prices takes the minimum in bin i including one-sided limits. Each list starts
at y=h or y=h−d with lower and upper constraints (a+bd)/6 on y. Include the origin 24. Between endpoint
coincidences modulo d the ordered cells and choices are fixed, so the integral is affine. It is continuous since
only finitely many origin endpoints can change lists at a crossing and lengths of collapsing cells vanish. For
a>c compare (a,b),(c,g) at d=(a−c)/m with positive integer m≡g−b mod 6. Equal intercepts give permanent
coincidences or none. packed uses integer units 1/(6·denominator(d)). All prices are ≥6. Hence 1−X≤D(24V₀/L)
on these even bins by Step 2, including bin 0 by Step 8.

**Step 10 [small W].** Every inactive fraction in A is ≤D(8W) by Steps 6,9. Therefore W≤(84/72)(13/10)(8W)²,
so W=0 or W≥1/128. At W=0 all inactivity in A is negligible. For any even omitted d<24 take odd h in
(max(42,24+d),48) in P. All other answers are odd above 24, forcing o(n) even omissions after trimming.
The remaining omissions in bulk are odd above 12 and require their doubles. Size leaves o(n) other selections
above 24. For odd omitted d use the same P interval with h≡0 mod 4, so none of the alternatives can be such a
double. Inclusion-exclusion again forces o(n) omissions. Size gives |V Δ [1,n]|=o(n).

**Step 11 [linear rows].** Besides Step 5 and Step 7 use pure pairs at i<9. For each even r, X(i,r)+X(i,r+3)
plus X(2i,2r)+X(2i+1,2r) is ≥2. Both preimage classes together map bijectively onto the doubled class in those
bins up to endpoints. Higher activity only increases the count. For even d in (0,17), odd h with compatible
classes use M and P as in Step 8. Low activity density at d plus the high densities at the listed answers is ≥1
at common Lebesgue points. Indeed if inactivity density is positive, good inactive pivots approach d with limiting
ρ at least that density, by Step 3's D(z)≤z applied at each smaller z on shrinking intervals. For each fixed
small trial interval inside the h range the coprime fraction approaches this mark. Each answer translates
that interval into its class. Divide by length and shrink, also using one-sided trials at order boundaries. M
uses d=i+2t,h=j+1−t and P uses d=i+t,h=l±2t, 0<t<1. All projections have nonzero slopes so null sets pull
back to null sets. The endpoint tests in base ensure validity, allowing constant 2h+d at 54 or 72 by the
one-sided argument. Each projected average sums full bins divided by absolute slope, with exterior density zero.

**Step 12 [directed distribution].** In sieve start 10²⁵ units at bucket M=4096. For each prime 5≤p≤4096 in turn
move ⌈mass(k)/p⌉ units from k to ⌊k(p−1)/p⌋ in ascending k. This couples below the truncated product by common
uniforms. For tail reciprocal sum Y, blocks starting m=4097+6j contain at most two primes. Thus Σ_{p>4096}p⁻²
≤Σ 2/(m(m−6))=1/(3·4091). Convexity gives E[4^(4096Y)]≤exp(4096/4091)≤(1−4096/(64·4091))⁻⁶⁴<3.
So Y>1/512 costs ≤3/65536. Otherwise the tail factor is ≥511/512. Cumulative mass through ⌊512k/511⌋ plus this
error, capped by one and Step 3's quadratic and rounded up in units 1/M, bounds D(k/M). Round arguments up first.

**Step 13 [exact contradiction].** Start W∈[1/128,5/4], U∈[0,5/4]. At length-five nodes of tree.json.gz split
one of these intervals into both closed children. Length-six nodes give nonempty vertex sets with all cross edges
and a threshold z. Either all listed high means are ≥z or all listed low means are ≥max(1−cdf(z),16(1−z)/(16−15z))
by Steps 6–7, where cdf is Step 12's upper bound. At leaves apply resource lower bounds directly, upper bounds
through Steps 6,9. For every known X≥l on either end of an edge add 16X+(16−15l)Y≥16. For the resulting rows
Ax≥b the replay checks positive integer weights w on a subset with wb>Σ_j max(0,(wA)ⱼ), impossible in the unit box.
It checks all 225 leaves against both signs by transporting weights under r↦−r. This is a relabeling of rows only.
Exploratory optimization supplied the weights. Replay is exact and the limiting arguments require separate review.

**Step 14 [uniformity without assuming a missing class].** Let s,m count omissions divided by n through 24,18 in the limit.
For omitted good d<18 use odd h in (42,48) in P. Each answer other than d serves at most
three h and mass above 24 is ≤s, giving ρ(d)≤36s+o(1). Thus m≤(3/4)(13/10)(36s)². Reserve doubles of higher
omissions, leaving ≤m. For even omitted d in (18,24) use odd h in (24+d,48). The other answers h,h−d are odd
and disjoint over h. Thus (1−d/24)ρ(d)≤3m+o(1). Their omission mass E is ≤(3/2)m E[Λ⁻¹]≤2m by integrating
over position and mark. For odd omitted d there use h≡0 mod 4. Neither answer can be a double of an odd omission,
giving (1−d/24)ρ(d)≤6(m+E)+o(1). In length L inclusion-exclusion counts at least nLρ(d)/72−O(√n) odd or
nLρ(d)/144−O(√n) class 0 mod 4 partners for compatible pivots. Thus odd omission mass there is ≤4(m+E).
Consequently s≤15m and positive s exceeds 1/20000. Positive lower distance implies positive s by size. If the
absolute c failed, diagonalize lists with s bounded away from zero, vanishing normalized errors and negligible
count in one fixed class. Steps 5–13 contradict this. For a weak limit of n⁻¹Σ_{v∈V}δ_{(v/n,v)} relative to length times
profinite Haar probability, Case 1 excludes signed tiling by (2,u) for every profinite unit u. A vanishing distance
subsequence would give the first grid profile, which tiles after signed extension with shift 1 since (−1,1) has
length two. Class masses pass by null boundaries and clopen residues, giving the claimed uniform gap.

**Step 15 [scope].** External draft against fd415a457ea57c60f2c91c7027577ad0768629b2.
This adapts Sprint 6 evenmiddle Steps 2–8,10–14 and units Steps 7–12, with complete bipartite
splits as in mixed/third Steps 6–7. No draft result is assumed. The edges retain their actual signs throughout.
No indexed, exact-clearance, other-height or unrestricted Case 1 classification is asserted.
