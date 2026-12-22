# Wave 52C — Short initial windows and exceptional Sidon translates

**Step 1 [definitions].** Let V be k distinct positive integers at most M, k≥2, N=k+1, and L the maximum over real t of the minimum distance of vt to an integer.
Sidon means distinct nonzero ordered differences, equivalently unique unordered two-term sums including repetitions. B_h requires the analogous sum property at length h.
All lifts use [1,M], including M for residue zero. A cut b of S modulo M lifts S−b. Cyclic Sidon means difference uniqueness modulo M.

**Step 2 [uses 1, directed test].** Fix 2≤q≤k, a unit a modulo q and any positive H in V divisible by q. For integer c put D=NH and
r_v = (av(D/q)+cv) mod D in [0,D). At t=a/q+c/D the exact weak test is H≤r_v≤D−H for every v.
Replacing the upper inequality by a strict one is equivalent to strict clearance above 1/N at t+1/(2MD), since each numerator increases by at most half a unit and strictly increases.
The symmetric backward test makes only the lower inequality strict. With c=1, H itself gives equality on the lower side, so opposed contacts block both infinitesimal directions.
Reflection replaces a by −a and c by −c. If there is no multiple, 1/q clears at least 1/q.

**Step 3 [uses 1–2, short window].** For 2≤q<k let H be the least multiple in V. If absent, L>1/k. If (k−q)H>qM then for every unit a,
t=a/q+(1+1/(2qM))/(kH) gives strict clearance above 1/k.
Indeed each increment is strictly below 1/q−1/k since qv+v/(2M)<(k−q)H, and on multiples it exceeds 1/k. The same argument works with N replacing k.
Thus even the c=1 test of Step 2 permits strict improvement at target 1/N (on nonmultiples both margins are strict before nudging).
For q≤k/2 one only needs absence from q,2q,...,q floor(M/(k−q)). Failure of this shortcut forces an early multiple for every such q.

## Power bounds for cuts

**Step 4 [uses 1–3, statement].** Let S⊂[1,M] be ordinary Sidon of size k. For each row below suppose M≤k²(1+R^(-8)), with k and R tending to infinity.
Write X_q(b)=sum over 1≤j≤l_q of 1_S(b+jq) cyclically, E_q=1_{X_q=0}. In each row, except for fewer than M/R cuts, more than an R^(-4) fraction of the stated denominators have E_q=1, hence L>1/k.
- For short windows choose any R with R^19≤k, Q=R^16. Take primes Q/100≤q≤Q, l_q=floor(M/(k−q)). In particular R=k^(1/24) gives Q=k^(2/3).
- For full windows put R=k^(1/2048), Q=k. Take integers k−k/R³≤q<k with no prime factor ≤R^16 and q not dividing M, l_q=floor(M/q). Here the witnesses are pure reciprocals.

This applies uniformly after every unit dilation of cyclic Sidon sets with these heights, including the three algebraic families for the indicated powers of k by Step 15a.
Steps 5–13 prove the statement directly. The starting point is the gap argument of Wave 48B §6. The new ingredients are short windows, separation of fractions and two-sided mass within each block.

**Step 5 [uses 4, denominators].** Write P for the number of denominators, J for the largest multiplicity among their nonzero fractions a/q in (0,1) with 1≤a<q (allow nonunits).
In the short row J=1 and P ≫ Q/log Q. Indeed the central binomial coefficient lies between 4^n/(2n+1) and 4^n.
Each prime contributes a power at most 2n by the factorial floor formula, and every prime in (n,2n] divides it. Hence eventually π(x)≥x/(3 log x) and π(x)≤10x/log x
(for the latter sum the log-prime bound 2n log 2 dyadically above sqrt(x), rounding n up and allowing one missed prime per interval).
In the full row J≤k/R^16 by reduction of fractions. We need P ≫ (k/R³)/(log k)^C for an absolute C.

**Step 6 [uses 5, elementary sieve].** Put z=R^16=k^(1/128) in the full row. Group primes into bands (sqrt(y),y] for y=z^(2^(-i)), i≥0, y≥2.
Each band has sum of reciprocal primes at most 4 since log(floor(y)!)≤y log y and floor(y/p)≥y/(2p) for p≤y. Its independent survival product over p of (1−1/p) is at least exp(−8).
For a candidate integer let U_i,L_i be inclusion-exclusion for avoiding that band's primes through degrees 40+2i,41+2i. They bound survival above and below by the alternating binomial identity.
A lower bound for joint survival is product U_i minus the sum over i of (U_i−L_i) times the product of all other U_j, by telescoping with the true indicators.
Under independent divisibility of probabilities 1/p the expected loss relative to product of the means of U_i is at most
exp(8) times the sum of 4^(41+2i)/(41+2i)!, less than 1/2 (successive ratios below 1/2).
Thus the expectation is ≫ (log k)^(-C) since there are O(log log k) bands.
The expansion contains squarefree divisor indicators with coefficients of modulus at most one (at most one band has its extra degree), supported through z^(sum (41+2i)2^(-i))=z^86.
Summing over the interval costs O(z^86) total endpoint error relative to length times expectation. Rough divisors of M cost O(1) more since M≤2k² has boundedly many prime factors above z counted with multiplicity. This proves Step 5's estimate.

**Step 7 [uses 4–6, smoothing].** Let B indicate cuts with average E_q at most R^(-4), β its mean. Use normalized averages on Z/M, and uniform averages over q. The pairing of B with the average E_q is at most β/R^4 by construction.
Set A=floor(k/R^4), W=floor(kQ/R^8), and F(b)=average of B(b+i) for 1≤i≤W. We show mean(F times the average E_q)=O(R^(-4)).
Since M≥1+k(k−1)/2 by Sidonicity, replacing each E_q by its average at shifts jq, 1≤j≤A, costs O(A/k) in mean absolute error
(the window loses and gains one endpoint per step, changing emptiness at ≤2k cuts). It suffices to bound the pairing of F−B with the averaged replacement.

**Step 8 [uses 7, separation].** At frequency α=r/M write m_q for the mean of exp(2πiαjq) over j≤A, f for the analogous multiplier of F at step one and length W.
By geometric summation |m_q|≤min(1,1/(2A||qα||)), with value one at resonance. If the nearest integer to qα is zero modulo q, then |1−f||m_q|≪W/(AQ)≪R^(-4), since |1−f|≤2πW||α||, ||qα||=q||α|| in this case and q≥Q/100.
Otherwise that integer selects a nonzero fraction a/q at circular distance ||qα||/q. Distinct selected fractions have circular spacing ≥1/Q².
Consequently the sum of |m_q|² over this second case is O(J(1+Q/A)): group distances into bands of width 1/(AQ), each containing O(1+Q/A) distinct fractions, with weights O((1+j)^(-2)) in band j≥0.
By Steps 5–6, (J/P)(1+Q/A)≪R^(-8) in both rows (in the full row it is O(R^(-9)(log k)^C)).
Thus the q-mean of |1−f|²|m_q|² is uniformly O(R^(-8)). If G is the averaged replacement in Step 7, Cauchy–Schwarz over q at each frequency gives
`|1−f|² |Ĝ(r)|² ≤ O(R^(-8)) mean_q |Ê_q(r)|²` for normalized Fourier coefficients. Sum over r and apply Parseval, since each E_q has mean square ≤1.
The resulting L² norm is O(R^(-4)), and pairing with B costs at most this by Parseval. This proves Step 7.

**Step 9 [uses 4,7–8, local uniformity].** The sum of a uniform s in S and an independent uniform i in [1,W] has total variation O(R^(-4)) from uniform modulo M.
Indeed on the integers its representation counts have sum kW and sum of squares ≤kW+W(W−1) by unique differences. Cauchy–Schwarz bounds squared L¹ error against uniform on [1,M+W] by
(M+W)(1/(kW)+1/k²)−1=O(R^(-8)), since R^16≤Q≤k. Reduction modulo M costs a further O(W/M) in comparison of uniforms.
Thus for each q, mean(F X_q)=(kl_q/M)(β+O(R^(-4))) by summing the estimates at all shifts −jq. Also kl_q/M=1+O(R^(-3)).
By |X_q−1|=X_q−1+2E_q and Step 7, the q-average of mean(F |X_q−1|) is O(β/R³+R^(-4)).

**Step 10 [uses 7,9, blocks].** Suppose β≥1/R. Put u=floor(k/(100R)). For each q split the circle into consecutive blocks of lengths between uq/3 and uq, possible eventually by nearly equal division into ceil(M/(uq)) parts.
Retain blocks with F-mass at least β/2 times length. They carry at least βM/2 total mass.
In each retained block of mass m take the interval from the first cumulative quarter to the first cumulative three-quarters, inclusive. Its length is at least m/2 and on each side strictly outside this middle interval there is mass ≥m/4−1.
These middle intervals have total length ≥βM/4. By Step 9 they contain at least βk/5 starts s in S eventually: trim W points at each end before testing s+i, losing proportion O(W/(uq))=O(R^(-7)).
For each such s, each of the sums of F(s±jq) for 1≤j≤u is ≫βu. Indeed the uq consecutive sites in that direction have mass ≥m/4−1≫βuq, and sampling one site per q changes the average by at most q/W≪R^8/k=o(β) since F changes by at most 1/W per site.

**Step 11 [uses 4,10, directed gaps].** From each s count steps of size q to the next S-point in its cycle (returning to itself if alone). The period exceeds l_q+u, since it is ≥M/q in the short row and ≥2M/q in the full row. Also l_q>u.
At most 2(2u+1) starts have gap within u of l_q: each such length gives a nonzero modular difference with at most two integer lifts. This leaves ≥βk/10 of Step 10's starts.
For longer gaps the u forward sites s+jq have X_q=0 and are disjoint between starts. For shorter gaps the u backward sites s−jq see at least two points, including s, so multiplicity there is ≤X_q≤2|X_q−1|.
Thus 2M times mean(F |X_q−1|) is ≫β²ku for every q.

**Step 12 [uses 9–11].** Since M≤2k² this implies β²/R ≪ β/R³+R^(-4), impossible as R tends to infinity and β≥1/R. This proves the exceptional bound.

**Step 13 [uses 3–4,12].** Empty short windows give the stated strict witness by Step 3. Full windows are exactly the multiples in the lift. No fixed choice of cut is guaranteed by this averaging.

## Finite test and obstructions

**Step 14 [uses 1–2, exact ceiling].** For {6,8,9,14,26,30}, {2,11,15,16,18}, {3,14,16,17} respectively, 11/21, 7/12 and 18/35 have minimum exactly 1/N. Step 2 gives strict witnesses 1321/2520, 253/432 and 35/68 using M=max V.
For V={5,8,9,23,28,30} modulo 31, every 2≤q<6 is occupied. Over these q, all units, either sign and even any anchor divisible by q, the maxima at c=1,2,3 respectively are 1/9, 4/35, 6/35.
The same maxima hold for least anchors alone, attained at 43/63, 16/35, 24/35. The exact unrestricted maximum is 2/7 at 2/35 by oracle.exact_L.
This is a Singer lift, three times the log set {0,1,29,18,22,6} plus five modulo 31. This ceiling applies to the specified offsets only.

**Step 15 [uses 1, orbit coverage].** At every prime power r≤32, verify.py cycles X through all nonzero vectors in monic polynomial quotients over the prime field (hence fields).
With generator θ and subfield K of order r (zero and the subgroup of order r−1), take logs of θ+K. For Singer use degree three over K, add log(1) and reduce modulo r²+r+1. For Bose use degree two modulo r²−1.
Changing generator gives a unit change of log base and a translate: affine lines in degree two differ here by scaling, and in degree three any plane U contains λ and λθ' for some nonzero λ by intersecting U and (θ')^(-1)U for the new generator θ'. They span U.
At odd primes p≤31 Ruzsa uses x=g^x mod p modulo p(p−1). Replacing primitive g by g^j amounts to dilation by the unit 1 mod p and j^(-1) mod p−1.
The replay checks all directed differences. For each unit dilation it stores the lexicographically least sorted translate containing zero, then checks all cuts per distinct key. A nonzero period would repeat a difference, so all M cuts are distinct per key.

**Step 15a [uses 1,15, algebraic application].** For arbitrary field orders, two equal log pair sums yield equal products at θ up to a base-field scalar for Singer, exactly for Bose.
The factors are monic linear polynomials or the constant one in the Singer case, and monic linear polynomials in the Bose case. The difference after scaling has degree below the field degree (leading terms cancel for Bose), so is identically zero. Monicity and factorization recover the unordered pair.
For Ruzsa a nonzero difference d=x−y determines g^y=d/(g^d−1) mod p, since a zero denominator forces d=0 modulo both p−1 and p. This recovers y by CRT. Thus all three constructions are cyclic Sidon with M=k²+O(k).

**Step 16 [uses 2,15].** With 2≤q<k, least anchor and c=1, classify in priority order by empty denominator, forward strict nudge, weak only, failure.
The totals are (1182459,42099,12,35) counting distinct lifts within each family and order, or (5692511,189318,38,89) counting all dilation-cut pairs.
All orders ≥7 tested are in the first two classes. Allowing q=k and c in {1,2} suffices for strict clearance on all orders ≥4 tested.
The oracle checks every remaining case from the original last two classes. Only {1,2} for Bose at two and Ruzsa at three gives equality.

**Step 17 [uses 1, polynomial height obstruction].** For all integers k≥6,h≥2 let T=100h(k+1)k^(2h). Start with T²/4,T²/4+1.
Pair consecutive integers in (k/2,k], allowing a final singleton. For each group product d choose an integer x in (T/4,T/3] divisible by d and insert both x,Tx. There are ceil(k/4) groups, so this fits. Fill to k by inserting only Tx at a time with d=1.
Preserve B_h greedily. The initial pair is B_h. Every ordered pair of length-h words involving a new letter costs at most one x unless its x coefficients agree.
In that case the two new multiplicities agree separately since T>h, and old sums agree only for identical multisets by padding. There are at most 4h k^(2h−1) word pairs involving new letters, while at least T/(12d)−1 choices are available, strictly more since d≤k².
The set is primitive, and is even cyclic B_h for any M>hT². At 1/(T−1) all phases lie in [1/4,1/2] because T is congruent to one there.

**Step 18 [uses 17].** Every 2≤q≤k divides a small x by repeated doubling into (k/2,k]. For any anchor H divisible by q and any integer a, |c|≤T/2 integral, take t=a/q+c/(NH).
If H is small, TH has integral phase since N divides T. Otherwise H≥T²/4 and the small multiple of q has distance at most (T/3)(T/2)/(NT²/4)=2/(3N).
Thus every such test fails even weakly although L≥1/4. The large height leaves strict LRC on all sufficiently large Singer lifts and general Sidon LRC open.
