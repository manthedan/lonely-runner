# A sharp five-hit test for actual clear measure at height 9/4

External Sprint 8 draft on fd415a457ea57c60f2c91c7027577ad0768629b2. Self-contained. The pure triples and small-list repairs follow the observations in reviews/shift. The ordinary reduction vocabulary and sparse example technique are from reduction. The arguments needed here are included below. No Case 1 hypotheses.

**Step 1 [setting].** For integers n≥3 and H=⌊Cn⌋, a complete list at time t∈ℝ/ℤ consists of all 1≤a≤H with ‖at‖≤1/n (closed), or <1/n (strict). A set V⊆[1,H] of integers misses a list if disjoint. Write pₙ(V) for the measure of times missing the closed list. The two rules agree off a finite set of times. A lift is (a,k) with residual n(at−k) in the specified range. Lifts are unique at a given speed.

**Step 2 [1, small lists at every C≥2].** Both rules give at least two hits. By the circle gap principle on 0,t,…,2nt one finds a speed ≤2n with distance ≤1/(2n+1). If it is ≤n double it, else use the same principle through n for a different hit. On one ray the list is an initial segment of primitive multiples by convexity. In rank two let a be the least speed, b the least speed on another ray. Use the same letters for lifts, and put u=a/n, v=b/n for speed ratios.

The lifts form a basis over ℤ. The origin triangle contains no fourth lattice point, since such a point has positive speed <b, is a hit by convexity and, if on the a-ray, lies strictly below a. If a prime divides the determinant, a nonzero dependence mod that prime gives a fourth lattice point by dividing the combination with coefficients in [0,p−1] by p, complementing both coefficients if their sum exceeds p. Thus |det|=1. The difference b−a cannot hit with the difference lift, by minimality of b. After reflection the residuals are R,−B with R,B>0, R+B>1 for closed hits or ≥1 for strict hits, and

    vR+uB=1.

Mixed-sign combinations miss by the difference bound. Every other hit is a nonnegative combination ia+jb. If both coefficients are positive, subtract a when its residual iR−jB is nonnegative, else subtract b. The remainder still hits. For a single nonzero coefficient just subtract its generator.

**Step 3 [2, full classification for sizes ≤4].** If u+v>C then only the a-ray can double. Since 1=u(R+B)+(v−u)R implies u<1, we have 2u<C. If a did not double we would have R≥1/2, forcing 1≥(u+v)/2>1. Thus a doubles. If u+v≤C then a+b hits. In particular a two-element list is always the pure double. For size three the options besides a pure ray are {a,2a,b} and {a,b,a+b}. For size four they are {a,2a,3a,b} and {a,b,a+b} with one of 2a,2b,2a+b,a+2b added, by the subtraction rule. In any rank-two list without doubling the first three generators a,b,a+b already give a primitive triangle.

The height two is sharp for exclusion of independent pairs. For 1<C<2 and n>2/(2−C) take t=(1−(1/2−1/(4n))/n)/(n−1). The basis lifts (n−1,1),(n,1) have residuals −1/2+1/(4n), 1/2+3/(4(n−1)). Mixed signs exceed the bound and any positive sum of length ≥2 exceeds height.

**Step 4 [1–3, main result].** Henceforth C=9/4. For arbitrary V=Vₙ, pₙ(V)→0 **if and only if** there are o(n) missed roots in Step 5 and o(n²) missed ordered coprime input pairs in Step 6, counting each named test separately. A test is missed when all displayed speeds are absent. No independence of selection bits is assumed. The tests have ordinary implementations as complete lists on open cells. Two other equivalent criteria are (a) the measure of misses on complete lists of size ≤5 tends to zero, and (b) only o(n²) reduced fractions modulo one of order ≤9n/2 with complete list of size ≤5 are missed. Either rule works in each criterion. The catalogue is inclusion-minimal in the sense of Step 10. Even at size ≤(1+ε)n for each fixed ε>0 one cannot discard either five-element family, or any open piece of any row (Steps 13–15).

**Step 5 [pure tests].** Test {a,2a} for 0<u<3/8 or 3/4<u<1. Test {a,2a,3a} for 3/8<u<3/4. Here and below u=a/n. These tests imply only o(n) failed triples on all 0<u<3/4. In particular any joint weak density of the maximum of the three selection bits on this interval is one a.e. for length × Haar on the profinite integers, by progression counts.

Two implementations suffice. P uses any reduced numerator at order a<n when exactly the displayed multiples fit. D uses an order q coprime to a, with numerator the inverse of a, at

    max(k,C+ku)<q/n<k+1

for k=2 or 3 listed multiples. The residues 0,±a,…,±ka give just the prescribed list through H. This works for the lower double interval and for triples up to u≤9/16. P works for the upper double interval and for the remaining triples.

Conversely any one-ray complete list away from u=3/8,3/4,1 contains the prescribed test at its primitive root. The least speed is ≤n by the gap principle. Only a double as the entire list with 3/8<u<3/4 needs exclusion. Reflect so its primitive residual is R≥0. Since 3a fits but misses while 2a hits, 1/3≤R≤1/2. Choose b∈(Cn−a,Cn] with ak'−bk=1, possible by primitivity. Then v=b/n gives 1−u<(C−u)/3<vR≤C/2<1+u. Thus b has residual (vR−1)/u strictly between −1 and 1, an independent hit.

**Step 6 [two-generator tests].** Take coprime integers a,b at 0<u=a/n<v=b/n<C. Write s=u+v, r=2u+v, t'=u+2v, Q=3u+2v, J=4u+3v, K=2u+3v. Lists are in normalized positions, so multiply by n. Write L={u,v,s}. The last column gives (x,y) for an ordinary order ny with numerator inverse to nx modulo ny. Use the first applicable option in each family. T(u,v) means the union of its three domains below.

| Name | List | Domain | (x,y) |
|---|---|---|---|
| T | L | r>C, s<2 | (u,s) |
| T | L | v>9/8, t'<3 | (v,t') |
| T | L | t'>C, K<4 | (s,K) |
| D | u,2u,v | u>3/8, s>C, r<3 | (u,r) |
| Ua | L plus 2u | u<3/4, 2<s<C, 3u+v>3, r<3 | (u,r) |
| Ub | L plus 2v | 1<v<9/8, K>4, r<C | (v,t') |
| Mb | L plus t' | s>9/8, 2<t'<C | (s,K) |
| Ma | L plus r | r<C, neither T(u,v) nor T(u,s), and one of (i)–(iii) below | see below |
| Fb | L plus 2v,t' | v>1, s<9/8 | (v,u+3v) |
| Fs | L plus t',2s | t'>2, s<9/8 | (s,K) |

Ma alternatives are (i) 1<s<2 and t'>C with (u,s), (ii) s>9/8, 3<Q<4 and 3u+v>C with (s,Q), (iii) s>9/8 and 4<J<2C with (s,J). Throughout, ignore finitely many boundary lines for the limiting test. Equivalently count all displayed inequalities as written, since changing any such lines costs O(n) pairs.

The five-element rows together are just {|d−e|,d,e,d+e,2d} on 1<d<9/8, 2−d<e<9/8, e≠d with coprime underlying labels. Use (d,e)=(v,s) or (s,v). In particular a double above n can be indispensable.

**Step 7 [2, continuous reduction].** Consider rank two with 0<R,B<1, R+B>1, hence 0<u<1, u+v>1. For fixed n these strict residual conditions hold at every rank-two time except finitely many. We now also exclude speed equalities w=C. These give lines in the position plane and are counted separately in Step 12. Write w=iu+jv and δ=iR−jB. Then i=Bw+vδ<C+v<9/2 and j=Rw−uδ<C+u<13/4 for an interior hit. It suffices to consider 0≤i≤4, 0≤j≤3, 0<w<C. The free coordinate satisfies

    (1−u)/v < R < min(1,1/v,(1−u)/(v−u)),     |wR−j|<u for hits.

All comparisons are linear in u,v after cancellation. For E(i,j,c)=(j+cu)/(iu+jv) with positive denominator, E(i,j,c)<E(k,l,d) iff (ck−di)u+(cl−dj)v<li−jk. The displayed lower endpoint is E(0,1,−1), the upper choices are E(1,0,1), E(0,1,0), E(−1,1,−1). Hit endpoints have c=±1.

**Step 8 [5–7, exact finite proof in verify.py].** Work on the triangle 0<u<v<C outside finitely many rational lines. Whenever a linear comparison cuts the interior of the current polygon, split at that line and restart on both parts. Values at vertices determine the sign throughout each open piece. Edge intersections are by exact linear interpolation. Each cut preserves total area with both pieces positive. Only finitely many forms occur. The following two exhaustive checks are proof steps.

1. `catalogue` checks the eight rows on their domains. For the prescribed (x,y) it checks unimodularity, 1<y<2C, 0<x<y/2, and equality of coefficient rows with

       { ix+jy : |i|<y, 0<ix+jy<C }.

   Indeed a reduced trial at order ny with inverse nx has precisely those lifts, since multiplication by the numerator makes the signed residue i. One needs |i|≤4, −2≤j≤4 by the displayed bounds. It tests absence of a pure subtest and of every proper Step 6 subtest by taking **every** independent ordered pair from the row set as new generators, with no determinant restriction. The 52 cells give positive areas for all eight ordered shapes.
2. `continuous` partitions the Step 7 interval at all internal hit endpoints, sorting by the comparison there. In each consecutive open interval it takes exactly the rows whose hit intervals contain it. It checks that some Step 5 subtest occurs, or a Step 6 subtest occurs on two rows with determinant ±1. The aggregate interval counts on 95 cells are in results.txt. No restriction on the original time being ordinary enters.

The pure search checks for z,2z in the double domains or z,2z,3z below 3/4 (below 3/8 the double already works). The three-element pure test has no proper pure subtest on its specified middle interval. The row search first checks formal inclusion, then the linear domain predicates. All trials are on rows, with no rounding or substitution of sample coordinates.

**Step 9 [7–8, strict endpoint detail].** For generic positions the containment in Step 8.2 holds even at an internal threshold for strict hits. Distinct nonnegative rows cannot have identical endpoint functions with c,d=±1 by Step 7. Thus at most one row is at threshold away from finitely many lines, and one adjacent interval gives the same strict list. At R+B=1 the strict difference misses. The upper endpoint (1−u)/(v−u) cannot be identical to a threshold for a nonnegative row, again by Step 7. Take the adjacent interval inside. Interior limits with generic positions will suffice in Step 14.

**Step 10 [5–9, ordinary minimality].** For 0<x<y/2, 0<y<2C call the Step 8.1 row set an ordinary list. Work generically, e.g. 1,x,y rationally independent. Dominance allows extracting a complete pure list by P or D, or a complete ordinary list at a nonsingular integral change of coordinates whose rows lie in the original list. At actual primitive inputs the change must preserve primitivity. Our reductions always use determinant ±1 for rank two. In every rank-two output the inverse is a listed row and its order is a listed row plus j times the inverse for 0≤j≤3. These are P,D,M reductions for the full band.

For y<1 only multiples of y occur. For y>1 the row x occurs. If rank one then with k=⌊y⌋ we have y−kx>C, since the successive decrements by x<C cannot skip the height interval. Thus kx<y−C<C, and k≥2. For k=2 this gives x<3/8, for k≥3 it gives x<C/3. Otherwise use the Step 2 basis proof on the lattice of rows with coordinates (ix+jy,i/y), of covolume one. There are no ties generically and Step 8.2 applies. Hence every list contains a catalogue test. A proper pure or nonsingular ordinary sublist of a catalogue test would in turn contain a proper catalogue subtest, excluded by Step 8.1 even without the primitivity restriction. This classifies inclusion-minimal lists independently of residue marks. It concerns open cells, with no exact assertion at exceptional order ratios.

**Step 11 [5–8, necessity for measure].** The condition pₙ→0 implies (a) immediately. Under (a), at reduced orders q≤2Cn there are o(n²) misses with complete list size ≤5. Outside strips of width ηn around integer multiples of n any label outside the complete list has clearance at least η/(2Cn) above 1/n by the residue mesh. The two rules agree here. Disjoint arcs of radius cη/n² remain clear by height and reduced spacing ≥1/(4C²n²) for sufficiently small c>0, and throughout each arc all hits are in the original list, so there are still at most five. The strips cost O(ηn²+n) trials. Send n→∞ then η↓0 to get (b). Under (b), each Step 6 implementation recovers its pair from the inverse and order by unimodularity. Exceptional lines including integer y cost O(n) pairs.

For Step 5, trim to compact interior intervals with a fixed implementation and positive width of available orders in D. Except for O(n/K₀) roots we have φ(a)/a≥exp(−2K₀) by summing ∑_{p|a}1/p over roots and using ∑_{m≥2}1/m²<∞. For these roots each omission costs ≫n misses via φ(a) in P or counting coprime orders by inclusion-exclusion in D with error ≤2√a. The order in P or inverse in D identifies the root. Send K₀→∞ then exhaust the intervals.

**Step 12 [5–8, sufficiency for measure].** Times hitting any missed pure root cost o(1), since one speed hits on measure 2/n. The finitely many boundary roots cost O(1/n). Discard times hitting some speed below ηn at cost ≤2η. In rank two the first two independent speeds a,b are coprime by the determinant. For each such pair there are at most two choices of k mod a by ak'−bk=±1, so total time ≤4/(an)≤4/(ηn²). The exceptional lines in Step 8 cost O(n) pairs. Every remaining missed list yields a missed test by Step 8.2. Each possible unimodular change to its two test inputs is injective, and there are finitely many by Step 7. Thus o(n²) missed pairs suffice. Send η↓0. This proves Step 4's equivalence directly.

**Step 13 [5–12, local sharpness].** Fix ε>0, one catalogue test and any nonempty open subregion of its domain (an interval for a pure test). For all large n we construct V of gcd one, size ≤(1+ε)n, liminf pₙ(V)>0, such that **every missed strict complete list is exactly that shape with inputs in that subregion**.

Choose positions X there with 1 and its one or two coordinates rationally independent. Write U for the formal rows of that test. For each direction of rows choose a disjoint finite block of primes >5, with product P, such that the sum of C(1/P+φ(P)/P) over directions is <ε. This is possible by divergence of the sum of reciprocal primes (otherwise the Euler products would bound the harmonic sums). Delete from [1,H] only the holes

    |v/n−z(X)|<ρ,     P divides v,     z∈U with direction product P.

Take ρ small so intervals are disjoint inside (0,C). Denote the remainder by W. At each block prime prescribe a residue pair, not both zero, annihilating its direction for a two-generator test, or root residue zero in the pure case. All prescribed tests near X on these inputs miss W. There are Ω(n²) missed ordinary fractions with fixed margin. Indeed for rank two choose a small box and Step 6's fixed implementation, which is injective and preserves primitivity by unimodularity. For a pure test use a small box of (inverse,order) in P or D with the required root residue, taking the other coordinate a unit at each block prime. In either box coprimality costs only a fixed factor by CRT through a fixed large prime cutoff and the remaining common divisors cost O(n²∑_{m>cutoff}m⁻²). The infinite product for unmarked primes is positive. Keep order ratios away from integers. Step 11's disjoint arcs give positive lower clear measure.

**Step 14 [13, exclusion of every other strict miss].** If this failed for arbitrarily small ρ and arbitrarily large n, take ρ→0, n→∞ along failures, with the complete strict list in the holes. Pass to a subsequence fixing the hole assignments of the primitive root or first independent pair. In rank one the limiting root is a row evaluation and avoids all boundary ratios by rational independence. Step 5 forces a pure test in the holes. In rank two the two assigned rows are independent, since proportional rows share a block prime while the speeds are coprime. The limiting pair therefore avoids all nontrivial rational lines. Steps 8–9 give a catalogue test in the holes on a unimodular change of generators or on a single row. On the strict list, the coefficient bounds of Step 7 hold even with w=C or R+B=1, since |δ|<1. Thus all possible coefficient rows are bounded in rank two, and in rank one by the positive minimum hole position. Freeze the rows and assignments by extraction.

In the limit, coincidences of evaluations identify formal rows by rational independence. The extracted test thus embeds in U with the correct domain and independent images in rank two for a two-generator test. By Step 8.1 and pure minimality it equals U. There cannot be any extra hit because distinct rows in the chosen basis have distinct limiting evaluations. The ordered generators are intrinsic, being the smallest and the smallest independent row, or the primitive root. Hence the inputs approach X in the chosen subregion, a contradiction. This proves the assertion for W for sufficiently small fixed ρ and all large n.

**Step 15 [13–14, thinning].** Retain from W every speed ≤n and every speed divisible by or coprime to at least one direction product P. The resulting V contains 1 eventually and has the stated size by periodic counting. At any time let a≤n be the least strict hit with nearest integer k, so gcd(a,k)=1 by minimality. If V misses, a lies in a hole, hence P|a. For any strict hit b with lift k' we have |ak'−bk|<C+1. A zero determinant forces a|b, and otherwise no prime of P divides b. Thus any strict hit in W would have been retained. This proves Step 13 for V. Consequently all tests outside the chosen shape and subregion pass up to the allowed errors. Indeed they have strict complete realizations off boundary lines (in the pure D implementation use Step 11 on compact intervals outside negligible exceptional sets). Two ordered catalogue descriptions of the same list agree away from finitely many lines. To see this, match the finitely many rows by a permutation. The second generators must be rows of the first list. All resulting equalities hold formally or impose rational lines. Proportional generators cannot span a rank-two row set, and in rank one the root is the least speed. In rank two the least and least independent generators then identify the ordered shape. In particular choosing either five-hit row forces strict coverage at **every real time with at most four strict hits** while liminf pₙ>0. This sharpness does not impose size n+o(n).

**Step 16 [controls and limit].** At n=17, H=38 deleting exactly {1,18,19,37,z} with z=36 or 38 gives only the indicated missed strict list and clear measure 13/5491 or 1/510. The verifier checks every endpoint and intervening interval, and checks both time signs from the shift review at n=16. The classification and tests do not settle stability. A remaining concrete question is whether the five-hit tests follow at size n+o(n) from the smaller rows.
