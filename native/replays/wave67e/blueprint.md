# Wave 67E — Linear edit distance, simultaneous equality and deep dyadic grids

Step 1 [definitions]. For k distinct positive integer speeds put n=k+1 and let L be the maximum over real t of the minimum distance of vt+α_v to the integers.
Passage includes equality at 1/n. Starts are zero through Step 13. Let P_j=g[1,j]. Strip factors 2,3,5,7 from each integer to get its core. The removed factor is
called smooth. A hole is an index 1≤q<n with gq absent from V. There are r holes and r insertions V outside P_k.

## THM_W67E_LINEAR_EDITS

Step 2 [1]. For g in {2,4,6,12}, k≥15 and max V≤20k, we prove L<1/n forces r≥2^(-60)n and at least 2^(-90)n distinct hole cores. Thus any comparison with P_N, N≥k,
must change at least that many cores, independently of budgets, local certification or how speeds in different cores cooperate.

Step 3 [1–2, unit rows]. Assume n≥2^54 until Step 9. Write d=n−q, M=gq. A partner is an insertion bgq with b≥2 and bd<n. Its index bq lies strictly between (b−1)n
and bn, determining b and q uniquely. Height gives b≤10. If every hole has a partner they exhaust the insertions. At t=1/(gn) no index is divisible by n and passage
follows. Call a hole easy if partnered and d<ηn, η=2^(-16). Set aside one partner per easy hole. There are h remaining insertions and h remaining holes, called hard.
Failure implies h≥1. Choose a hard q maximizing δ=φ(q)/q among them.

Step 4 [3]. Take a uniform unit a mod M (the projection of a profinite Haar unit), t=(a+x/n)/M. For q≥2n/5 use x=min(1/2,d/n), otherwise take independent uniform x
in [1/2,3/5]. Retained indices j not divisible by q start at distance ≥1/q and jx≤d. At j=bq retained, 1≤bx≤n−1. A strict hit by v needs e≡−av mod M with |vx−ne|<M.
For e=0 this needs v=bM and bx<1, impossible when q is unpartnered or d≥n/2. Use this test only in these cases. For a partnered hole with smaller d the zero residue
may block, so we change the displacement in Step 7.

Step 5 [4]. Put f=gcd(v,M). Each e must be divisible by f and costs at most f units by linear congruence. For q≥2n/5 the number of nonzero candidates is at most
max(2M,M+vx)/(nf), by counting each sign separately. Here M≥4n/5 and vx≤10n. Otherwise there are at most (2M+3v/5)/(nf) candidates over the interval each consuming
at most min(1,20M/v) of its length fraction. Either bound gives probability ≤14M/(nφ(M))≤42/(nδ). In both cases |e|≤22. Thus an easy partner bgq' can contribute only
if gcd(q,q')≤22.

Step 6 [3–5, sieve]. Write ω for the number of distinct primes. We have 2^ω(q)≤6√q δ by multiplying 2√p/(p−1) over primes dividing q (only 2,3,5 enlarge the bound).
In an interval of length ηn, the number of q' with gcd(q,q')=j for j dividing q is ≤ηn δ+2^ω(q). Divide by j and use inclusion-exclusion with modulus q/j, noting
φ(q/j)/(q/j)≤jδ. For n≥2^54 the total probability cost of the easy partners is ≤42·22(η+6/√n)<1/2. Hence failure in Step 4 implies h≥nδ/84.

Step 7 [3,5–6, extended rows]. For a partnered hard q with ηn≤d<n/2 we need to disarm its own partner too. Take x=1/2 for all these holes. First suppose d≥n/50. Test
units a with −1/a≡i mod q. Take i in [d,2d) coprime to q and reduce modulo q, allowing i≥q. For retained j, q∤j. A hit requires j≡i mod q since jx+q<2n. The largest
such j<n is i, so jx≤d. No insertion hits via e=0. The i give distinct unit classes mod q since d<q, each with equal fiber mod M. Their proportion among units is
≥(dδ−2^ω(q))/(qδ)≥1/50−6/√n. Use Step 5 at M≥n with the original uniform measure. Step 6 costs ≤42·22(η+6/√n)<3/200. Thus h≥2^(-25)nδ for n≥2^54.

Step 8 [3,6–7]. With n≥2^54 and ηn≤d<n/50 restrict the same interval to gcd(i,210q)=1. There are at least (8/35)dδ−16·2^ω(q)≥ηnδ/8 such i. Choose one unit lift a per
i (surjectivity follows by CRT). A set-aside partner bgq' hitting strictly must have e=gj with 1≤j<1+b/2≤b and ji≡bq' mod q. But ji and b(q'−q) both lie in [0,q),
forcing equality and b dividing j since b≤10. Impossible. Each remaining insertion hits at most 44 chosen units by Step 5's count times f, since M≤12n and vx≤10n.
Thus again h≥2^(-25)nδ. The estimate also covers the case of no easy holes.

Step 9 [3,6–8, second moment]. Summing (q/φ(q))² over all 1≤q<n costs at most n times the product over p<n of 1+((p/(p−1))²−1)/p by squarefree expansion. This is ≤n
exp(6)<2^10 n since the increment is ≤6/p² and the sum of 1/(m(m−1)) for m≥2 is one. Hence h≤2^10 nδ². Together the bounds give δ≥2^(-35) and r≥h≥2^(-60)n. For
n<2^54 even one hole suffices. Smooth parts s>2^136 account for at most n times the sum of 1/s there, ≤2^(-68)n times the product of (1−1/√p)^(-1) for p=2,3,5,7,
which is <40. Each core has ≤137^4<2^29 remaining indices. This proves Step 2. In particular any fixed number of cooperating cores is excluded for all sufficiently
large k.

## THM_W67E_SIMULTANEOUS_EQUALITY

Step 10 [1]. For integers b≥2 and n≥3 replace every q in any H⊂(bn/(b+1),n) of integer indices in [1,n−1] by bq, then multiply all speeds by any positive integer g.
Scaling is immaterial. At 1/n before scaling passage holds. Equality holds iff every pair in H has gcd>1 and for each q in H every integer in [d,bd) has gcd>1 with
q, d=n−q. Indeed two cyclic neighbors among 0,t,…,(n−1)t give a hit ≤1/n. Take the least hitting index q. If deleted, up to reflection t=(a+x/n)/q with gcd(a,q)=1 by
minimality and 0≤x≤1. For x≤1/b use bq. Otherwise take i=−1/a mod q in [1,q). Use j=i if i≥d, j=i+q otherwise. Then bd≤j<n and gcd(j,q)=1, so j is retained and
0≤n−jx≤q. This suffices.

Step 11 [10]. If some pair is coprime, fix the smaller q and the least larger coprime q' in H, and set i=q'−q<d. Otherwise if the interval condition fails, take a
coprime i in [d,bd). Use the same t with −ai≡1 mod q and x=1/b. A retained j hitting even weakly would need j≡i mod q and j≥bd, impossible (in the first case i+q was
deleted). Another replacement bu with u≠q has bux=u at this time. A weak hit needs −abu≡0 or 1 mod q since u+q<2n. Zero would require q dividing b(u−q), impossible
since 0<b|u−q|<q. One requires bu≡i, impossible under pairwise noncoprimality. In the first case u>q would give b(u−q)=i and a closer coprime hole, while for u<q the
residue q−b(q−u)>d by u>bn/(b+1). Only bq touches. Increasing x slightly gives strict passage above 1/n.

Step 12 [10–11]. At b=g=2 use (n,H)=(284,{282,280}) or (23174,{23172,23170,23166}). The cores are respectively {47,1} and {1931,331,143}. Both have nL=1<201/200. For
any finite number of holes choose increasing d≥2 successively, congruent to n at every prime already prescribed. Prescribe n≡d at all primes ≤2d and a fresh prime
>max(2d,7). Finally use CRT with n>3 max d. Each q=n−d is even and satisfies Step 10. Its fresh prime divides no earlier q, so all cores differ. Doubling preserves
cores and the height bound.

Step 13 [1,10–12, screens]. For k=15,…,90, N=k or k+1 and each Step 2 scale choose two or three among the first five available cores in P_N. Delete the last, first
or middle entry in each and install the first, last or middle speed not divisible by g in that core through 20k respectively (upper middles). Skip the first
installation when N=k+1. All 35424 indexed lists have checked rational witnesses. Independently check Step 10 by closed interval coverage for n=5,…,34, b=2,…,6 and
one through three holes. Neither screen supplies the general proof.

## THM_W67E_PLANE_RETURN and BARRIER_W67E_DYADIC_BRANCH

Step 14 [THM_VOLUME_ANCHOR, THM_W58E_ONE_SEVEN, THM_W62C_TWO_SIX]. On a two-dimensional torus take k=8 nonzero integral rows of rank two with ≤1 arbitrary start or
k=7 with ≤2. Assume rows distinct up to sign. Clearance is ≥1/k. If at most k/2 rows per rational line, apply the volume theorem at each radius just below 1/k (width
twice the radius, density parameter k times the radius), then compactness. Otherwise clear the large line by the smaller theorem on its primitive character, signing
rows and phases together and padding to six at k=7. On that connected fiber each remaining row costs 2/k in Haar probability and there are fewer than k/2 of them.

Step 15 [14]. Normalize integer speeds V by gcd. Put B=k(k+1)/2, H=max V. If H>B^(k−1), sort H last and put the H points jV/H mod one into B^(k−1) half-open boxes of
side 1/B in the first k−1 coordinates. A difference gives a nonzero signed representative z of rV/H with last coordinate zero and sup norm <1/B. The plane tV+sz has
rank two and integral columns after rescaling s. At a Step 14 witness round the original s to an integer. This loses <1/(2B), giving clearance above 1/(k+1) at
t+round(s)r/H. Thus even equality requires H≤36^7 at eight and H≤28^6 at seven. This part uses no restriction on 2-adic valuations.

Step 16a [14, THM_W58E_ONE_SEVEN]. At eight with at most one half start, Step 14 needs distinctness only on a line with 5–7 rows. Prove 1/8 on ≤7 rows by induction
on their number, empty case immediate. Sign speeds positively and collapse identical starts at equal speeds. Distinct speeds use the audited theorem. Otherwise
exactly one magnitude u occurs twice, at zero and half. Divide out common powers of two. With one odd row clear the rest by induction and choose a half translate.
With two or three odds and all evens divisible by four, clear the evens by induction and choose a quarter translate. Each odd forbids at most one choice since its
open bad arc has length 1/4. The counts include both copies. Otherwise pad to seven by fresh odd stationary speeds. There are ≥4 odds or ≥2 odds and a speed twice an
odd number, hence an odd stationary anchor.

Step 16b [16a]. Let A be the greatest stationary 2-adic valuation. For A<5 take the least power of two m≥8 above 2^A. Reserve a stationary m/2 modulo m. At m=8 this
follows on failure since 1/8 forces mover residue 4 and its twin has the same residue. Multiply by a unit sending an odd stationary entry to 1 and center up to sign.
‘shallow_pair’ tries every remaining four-entry stationary multiset in [1,m/2] and marks any represented value as mover too. Keep misses on i/m for 0≤i≤m/2 by
reflection. At doubling, restore the anchor by a unit reducing to 1 mod m. Each centered w lifts to w or m−w. Allow both independently, keeping every matching mover,
hence including the true twin. The trees from 8,16,32 die by 512.

Step 16c [16a–b, Wave 58E Steps 4–6,11–13 with Wave 59E corrections]. For A≥5 call rows divisible by 16 heavy, others light. There are 3–6 lights by parity and a
stationary heavy. With three lights they are two odds and twice an odd. Clear the four heavies by induction (all predate padding and the original list had light
rows). Each light forbids at most four of sixteen translates by i/16.

For four or six lights put D=2^(A+3). Replace only the mover u by u+lD for a positive integer l making u+lD larger than every speed. All speeds now differ, all
valuations persist since u has a stationary twin, and all phases agree on the D-grid. The parity test and heavy count are unchanged, so enter the cited
distinct-speed proof after its Step 2. With four lights Step 6 chooses an odd numerator over D or D/2, then uses integer multiples and sixteenth translates. With six
lights the sole heavy is stationary. Steps 11–13 choose an odd numerator over D by anchor inversion or targeting the removed slope 8. All further tests use integer
multiples, reversal, sixteenth translates and reflections with offsets r/32 or r/64. Since 64 divides D, every witness transfers back.

Step 16d [16c, five lights]. Choose y making both heavies pass at py for p=1,2,4,N and at p(r/32−y) for p=1,2,4 for any odd r. For the mixed heavy pair take N=5,
y=5/(32u), where 32 divides u. The raw residues are ±5p/32, unchanged for mover 33u. Otherwise the pair is light and N=3. Divide the two stationary heavy speeds by
their gcd and rescale time back. A raw phase in [120,150]/960 passes all tests, allowing either zero or half reflection offset (doubled offsets vanish). For larger
reduced speed ≥32 fix its phase at 120/960. By coprimality the other ranges over a shifted grid meeting the interval. For smaller speeds ‘heavy_bases’ checks i/960
on 307 reduced pairs, allowing both offsets unless both reduced speeds are odd, when both original speeds are multiples of 32.

Step 16e [16d]. Sign light speeds W so T=rW mod 16 lies in [1,8]. Minimize the sorted five slopes over odd r, obtaining first slope 1 by odd inversion. Use one raw
coordinate for both twins if light, signing them alike. Within ties put the pair first. ‘light_patterns’ tests every such sorted list and mark, imposing Step 16a on
the full multiset. Lift r so rW₀≡1 mod 64. Translate y by ir/16 and reverse if needed so W₀y mod one lies in [0,2]/64. These operations preserve the heavy tests by
self-negation of the offsets.

Step 16f [16e]. For raw Wy mod one in a closed cell [z,z+1]/d, a digit i mod 16 at py+ir/16 passes throughout if [x,x+p] lies in [d/8,7d/8], x=(pz+iT d/16) mod d.
For a marked coordinate require this also with x shifted by d/2 modulo d. ‘missed_boxes’ intersects digit masks for (d,p)=(16,1),(32,2),(64,4), bisecting all misses
and restricting anchor labels to 0, then 0, then 0 or 1. Under global failure the reflected base also misses all three powers, since the heavy rows ignore digit
translations. Its raw phases are rW/32−Wy. The reflected anchor label is 1−z₀ and its other labels are 2T−1−z mod 32, choosing reflected closed cells even at
endpoints. ‘mixed_five’ checks every box with such a possible partner passes at N. Counts (patterns,boxes,partners) are (154,396264,904) for light twins and
(136,7192,3840) for heavy twins. This completes induction, hence Steps 14–15 hold at eight with repetitions and at most one half start.

Step 17 [16a–f]. Keep eight rows with ≤1 half start and all others stationary. W has compatible dyadic residues and some odd entry. At depth m test all t=j/D with
D=2^m using W mod D. Call a centered representative of jW/D short if its sup norm is <1/72. Two independent short vectors, one nonzero on every stationary
coordinate, suffice. Clear column denominators as in Step 15, then round the two original coefficients. A zero mover row always clears and may be replaced for that
proof by a copy of a nonzero row with start zero. Loss is <1/72, giving strict passage.

Step 18 [17]. Let A be the maximal stationary valuation, finite for now. At depth m=A+50 two of the first 72^8+1 multiples occupy the same box of side 1/72. Their
positive index difference r≤72^8<2^50 gives a short vector nonzero on every stationary coordinate. If A≥44, on the depth A subgrid a highest stationary coordinate
vanishes, and 2^A>72^7 distinct points give another short nonzero difference. These are independent. Thus for A≥44 every depth through A fails but depth A+50 passes,
uniformly in all other digits.

Step 19 [15–18]. Exactly the following primitive infinite branches miss every grid at eight. Either a stationary coordinate vanishes identically, or W is a dyadic
unit times an integral primitive signed tuple w with no zero entry, max |w_i|≤36^7 and L(w;α)≤1/9. Indeed if A is finite, fix the first short vector z of Step 18. It
persists at every deeper grid. Each new short vector from r'≤72^8 must be parallel to z. Along infinitely many depths r' is fixed. Clearing denominators in the cross
products gives W_i z_j=W_j z_i over the 2-adic numbers since the corresponding fixed integral relations vanish modulo arbitrarily high powers after multiplying by
r'. Divide the integral direction of z by its gcd. Primitivity makes the proportionality factor a unit. Grid times are permuted by this unit, so density gives L≤1/9.
A zero mover leaves seven stationary rows clearing 1/8 by Step 16a. Step 16f bounds height. Conversely no dyadic distance equals 1/9, proving sufficiency even in the
equality case. The list 1,2,3,4,5,7,8,9 with mover 9 passes at 1/9 and the closed bad intervals cover [0,1] by direct merging.

Step 20 [18–19]. For any finite list of denominators take odd M divisible by all their odd parts. For A≥8 use 1,2,3 with mover 3 and five stationary speeds 2^(A−3)M
times 1,3,5,7,8. Every denominator with odd part dividing M and valuation ≤A+1 fails. The five reduce to a grid of order 16, where 8 kills even numerators and the
odd factors hit ±1 for odd numerators. At depth A+2 use numerator 2^A+s with |s|≤16 and Ms≡15 mod 32. The five pass by substitution and the others are within
48/2^(A+2) of their phases at 1/4. Thus delay is exactly A+2. This excludes bounded mixed grids as well as fixed absolute dyadic depth. It does not exclude adaptive
proofs.

Step 21 [15, THM_W66E_DYADIC_DEFECT]. For one half at eight or two halves at seven it remains to decide the finite primitive range of Step 15 with a stationary
multiple of 32 or 64 respectively. The size of this range precludes treating the reduction as an exhaustive certificate. General cross-core cooperation also remains
open.
