# Residual packing from low holes, upper holes and both together

Sprint 2 at 453570f1. Steps 2–10 give all-n prices and 11–22 give asymptotic regimes. Step 23 rules out low-hole-only methods. No general bridge changes.

**Step 1 [definitions].** Integers n≥3, H=⌊9n/4⌋. S⊆[1,n] contains no pair x,2x. Write A=S∩[1,n/2], B=S∖A, subscripts o,e for odd and even.
Set F=([1,n]∖S)∪2B, X=(n,H]∖2B. A test at t has row {v∈[1,H] : ‖vt‖<1/n}. Use reduced a/q, 0≤a<q, n<q≤2n (P2), or (a+1/n)/q with 0≤a<q≤n, gcd(a,q)=1 (S1).
Let ν be the maximum disjoint packing of r∩X over rows r avoiding F. Under complete doubling every set V with [1,n]∖V=S and q or 2q in V for all q≤n contains F, of size n−|A|. Covering all these rows requires |V|≥n−|A|+ν.

**Step 2 [theorem, uses 3–10].** Put M=⌊(n+2)/4⌋. Sort the degrees d(x)=#{odd y≤2M : gcd(x,y)=1} of odd x≤2M as d₁≤…≤d_M (1 has a loop), d₀=0.
Then dᵢ≥i and

    ν ≥ max( |A_e|, max_{x∈A_e} φ(x), max_{x∈A_o} d(x) − |B_e| )
      ≥ max( |A_e|, d_{|A_o|} − |B_e| )                         (empty maxima zero).

In particular ν≥|A| whenever S consists of odd holes alone, or A consists of even holes alone with B arbitrary. In each case with A nonempty a *single* low hole supplies the packing. The same applies to mixed S when either displayed price reaches |A|. We do not add the two prices.

**Step 3 [switch at n+x, uses 1].** Fix x∈A_o. For every v divisible by 4 in (n,2n], coprime to x, use
- v>n+x: P2 with q=v, ax≡1 mod q. The row is {x,v,v±x,2v,2v±x} clipped at H, by residues 0,±x and 3v−x>H.
- v≤n+x: S1 with q=v−x>x, ax≡−1 mod q. The row is {x,v,v+x,2v,2v+x}, plus v+2x if 2v+x>3n, clipped at H.
Indeed a blocker u has |u−in|<q and u≡ix mod q for i=1,2,3 (i=0 would require 0<u<q a multiple of q). The first two bands give x,v and v+x,2v respectively using v>n and v+x<2n (odd). The third gives the stated last terms since 3x<3n−q, 2v+x>3n−q, 3v>H.
The only speed ≤n is x, and the only even speed ≤2n is v. Indeed the conditional v+2x exceeds 2n since 2v+x>3n and v≤n+x force 3x>n.
Across v the remaining labels are disjoint. Even 2v and v+2x differ modulo 4. Odd v±x lie at most 2n+x, odd 2v±x above 2n+x (the minus sign only in P2). Within each band the two signs differ modulo 4 and each signed map is injective.
Discard centers v∈2B, costing at most |B_e|. Before discarding, their count is d(x): v/4 ranges over (N/2,N] with N=⌊n/2⌋, in bijection by odd part with the M odd roots ≤N. This proves the odd price.

**Step 4 [degree order, uses 5–6].** For m=M≤4095, verify.py checks the degree sequence by incrementally adjoining 2m−1. Otherwise set K=⌊log₂m⌋≥12. For i in [1,m] set α=i/m, β=1−α. It suffices that more than βm vertices have degree ≥i.
If α≤3/5, put λ=x⁻¹φ(x). Counting odd multiples by inclusion-exclusion gives |d(x)−mλ|≤2^{ω(x)−1}≤√m (the ratio 4^ω/x is at most 4/3). Ordering the prime divisors gives λ≥2/(K+3)≥8/√m.
The mean of 1/λ−1 is <31/100. Indeed 1/λ=Σ_{d|x squarefree}1/φ(d). The main product C=∏_{p odd}(1+1/(p(p−1)))<13/10 by primes through 401 and tail factor ≤401/400 by telescoping the sum and bounding the product by a geometric series.
The rounding correction to the mean is ≤(2m)⁻¹Σ_{d≤2m odd}1/φ(d)≤C(1+log(2m))/(2m) by the same expansion. Here and below log is natural.
If d(x)<i then λ≤min((8/7)α,3/5+1/64). Markov on 1/λ−1 bounds this fraction by (31/100)(8/7)α/(1−3/5−1/64)<α.

**Step 5 [high ranks, uses 4 notation].** For β=0 use x=1. For 0<β≤4/(3K) use primes. Writing π for prime count,

    π(2m) ≥ (2m−K−3)/(K+2) > 4m/(3K)+8K,
    π(2m)−π(2m/3) ≥ (2m/3−K−3)/(K+2)−√(2m) > m/(4K).

Indeed binom(2m,m)≥4^m/(2m+1), and each prime contributes at most 2m by the factorial valuation formula. For the second inequality bound contributions up to √(2m) separately, and remaining primes ≤2m/3 by ∏_{p≤u}p≤4^u. The latter follows by induction on integer u, as primes in (h+1,2h+1] divide binom(2h+1,h)≤4^h, and even u>2 is composite.
The numerical comparisons follow after dividing by m using √2<3/2, with the worst upper bounds at K=12. If β≤1/(4K), primes above 2m/3 through 2m miss only themselves. Otherwise use primes above 8K through 2m, missing at most m/(8K)+1/2<βm.

**Step 6 [middle ranks, uses 4 notation].** For 4/(3K)<β≤2/5 set L=2⌈1/(2β)⌉−1, so 3≤L≤2⌈3K/8⌉−1≤3K/4+1. Restrict x to odd numbers without odd prime factors through L. Put P=∏_{3≤p≤L}(1−1/p) over primes, h=2^{π(L)−2}.
There are ≥mP−h such x, and for prime p>L at most mP/p+h divisible by p, by inclusion-exclusion with rounding 1/2. Each such p excludes at most m/p+1/2 neighbors. Subtracting the number with >βm exclusions by Markov, the fraction of all vertices of degree ≥i is at least

    P(1−1/(2(L+1)β)) − E,     E=[h+(3K/4)((h+1/2)·7(K+2)/20+h/2)]/2^K.

Here Σ_{p>L}1/p²≤1/(2(L+1)) by integrating on intervals centered at each odd integer, and Σ_{3≤p≤2m}1/p≤log(2m)/2≤7(K+2)/20 similarly.
The leading term exceeds β by ≥1/(5√K). For L=3,5,7 subtract β and check the endpoints 1/(L+1), min(2/5,1/(L−1)) by concavity. For L≥9, P≥2/√(3L) by telescoping (1−1/p)²≥(p−2)/p over odd integers, retaining the exact factor at 3. The difference is ≥(1/√3−3/8)/√L since √L/(L−1)≤3/8.
Finally E<1/(5√K) directly for 12≤K≤23, then by h≤2^{3K/8−1}, E≤(K+2)²·2^{−5K/8−1}, checking K=24 and successive ratios. This finishes the degree order.

**Step 7 [even price, uses 8–10].** For even x∈A take 2n−x<q≤2n coprime to x and P2 with ax≡1. The other labels are q−x,q,q+x clipped at H, all odd above n since q is odd, 2q−x>H. Their intervals are disjoint. Thus ν≥φ(x).
Let f(a)=#{odd y≥1: φ(y)<a} for integer a≥1. Steps 8–10 show f(a)≤3a/4. On each chain 2y,4y,… with y odd, eligibility φ(x)<a is a prefix. A double-free subset has size at most the number of eligible positions 2·4^j y.
Summing gives capacity C(a)=f(a)+C(⌈a/4⌉) for a≥2 since φ(2·4^j y)=4^j φ(y). Thus C(a)<a by induction from C(1)=0 and C(⌈a/4⌉)≤⌈a/4⌉−1<a/4. Taking a=|A_e|>0 proves the price.

**Step 8 [counting odd inverse totients].** For integer 1≤a≤100000 use the sieve in verify.py. Indeed φ(y)≥√y for odd y by prime powers. Then y<100000² has at most nine distinct odd prime factors, giving φ(y)>y/4 by the first nine. It suffices to sieve y<400000.
For larger a write y/φ(y)=b(y)g(y), with b the factors p/(p−1) from 3,5,7 and g the rest. Expand (g−1)²=Σ_{d|y} c_d over squarefree d>1 coprime to 210, where c_d=∏_{p|d}(2p−1)/(p−1)² − 2∏_{p|d}1/(p−1) ≥0.
We use Σ c_d/d<3165/10⁶, Σ_{d>10000} c_d/d<43/10⁶ and Σ_{d≤10000} c_d<89/100.
For the first sum form G_j=∏_{7<p≤10000}(1+((p/(p−1))^j−1)/p). Write u=Σ_{p>10000}1/(p(p−1))≤10⁻⁴. The extra quadratic term Σ_{p>10000}1/(p(p−1)²)≤10⁻⁸. Hence the sum is ≤G₂/(1−2u−10⁻⁸)−2G₁(1+u)+1, increasing in u since G₂≥G₁. The finite sums include Σ_{d≤10000} c_d/d>3122/10⁶.

**Step 9 [weighted counts, uses 8].** If φ(y)<a then y<abg. For each fixed b, count all y≤11ab/10 first. For y>11ab/10 majorize the indicator by Σ_{d|y}c_d·(y/(ab)−1)⁻².
Partition odd y by the exact subset J of {3,5,7} dividing y. Its density among integers is w_J=(1/2)∏_{p∈J}(1/p)∏_{p∉J}(1−1/p) (complements within this triple). Then Σ w_J b_J=301/480.
In this class, multiples of any d coprime to 210 have interval count w_J·length/d plus error at most 2^{3−|J|} for general intervals, or half that error on intervals from zero. This follows by inclusion-exclusion over the complement counting odd multiples.
For the decreasing weight above 11ab/10 the integral is 10ab, supremum 100. For a general interval starting at 11ab/10 we may need the full error, as opposed to the count from zero.
Thus for d≤10000 the weighted counts times c_d sum to at most (301/480)·10a·3165/10⁶ plus 27·100·89/100. Use interval counts on all superlevel sets and Σ_J 2^{3−|J|}=27.

**Step 10 [completion, uses 8–9].** For d>10000 use b≤35/16 and majorize the weight by 100 through 11a(35/16)/10 and (y/(a·35/16)−1)⁻² thereafter. This decreasing majorant has integral 120a·35/16. Drop all parity and class restrictions, counting y only once. Multiples of d are at most length/d on intervals from zero, so this part costs ≤120a(35/16)·43/10⁶.
Including the initial count with error 27/2, f(a)/a ≤ (301/480)(11/10 + 10·3165/10⁶) + 120(35/16)·43/10⁶ + 27·179/(2·100000) < 3/4.

**Step 11 [stability theorem, uses 12–16].** Write a=|A_e|, b=|B_e|, e=a+b, d=#{odd y∈(n/2,n]∖B}, m=d+e.
- If m=o(n), P2 alone gives ν≥M+a+m/3 for all sufficiently large n, with A_o arbitrary. When m=0 this is sharp since 2[1,n] hits every row by pigeonhole on 0,2t,…,2nt, giving a transversal of M available even labels.
- Any sequence of failures ν<|A| with n→∞ must have |A_o|, e and |A| all Ω(n). In particular ν≥|A| eventually whenever e=o(n), without assumptions on odd holes. These are statements on integral packings, independent of any stability theorem for covers.

**Step 12 [estimates, uses 4].** Use λ(v)=∏_{p|v, p odd}(1−1/p). In any fixed interval of scaled length l the odd labels coprime to v≤2n number nlλ(v)/2+O(√n) by inclusion-exclusion, uniformly also for moving endpoints.
For r=2,4 we have Σ_{v≤2n}λ(v)^{−r}=O(n) by expanding with squarefree weights and bounding by 2n·∏_{p odd}(1+((p/(p−1))^r−1)/p), convergent by comparison with Σj⁻². Thus for any integer s=o(n), s≥1, all except o(s) labels satisfy λ(v)>C(s/n+n^{−1/3}) for any fixed C, by the fourth moment. With s=1 this excludes none eventually.

**Step 13 [reserve, uses 12].** For an even hole x≤9n/10 take coprime q∈(39n/20,2n]. The P2 row at inverse x leaves only q−x,q,q+x clipped at H, all odd above n. Choose the largest of three colors obtained by ⌊q/x⌋ modulo three, avoiding differences x,2x. This gives ≥nλ(x)/120−O(√n) disjoint rows.
For x even above 9n/10 take coprime y∈B_o above 4n/5. At order x+y inverse x we have just {x,y,x+y} by clipping, giving ≥nλ(x)/10−d−O(√n) odd singleton extras.
For m=o(n), if e≥m/4 and m>0 reserve 3m such rows from one even hole (Step 12 with s=m and sufficiently large C). Otherwise reserve none. This uses at most 9m odd extra labels.

**Step 14 [partners, uses 1,13].** Every free even v∈(n,2n]∖2B will be assigned a row except o(m) exceptions (zero if m=0). Put t=v/n. Coordinates of interval endpoints below are scaled by n. Use open intervals and require each odd partner z coprime to v.
- 1<t≤3/2: choose z in (max(t+1/2,(9/4+t)/2), max(2,3t−9/4)). Put x=z−v. If z≤2n take order z inverse x, requiring x∈B_o. Then only x,v,z hit, since 2z−v>H. If z>2n take order v inverse x, requiring x, v−x∈B_o. The hits are x,v−x,v,z clipped at H since 3v−z>H. All required holes belong to (n/2,n] by these bounds.
- 3/2<t≤31/20: take z in (2t−1,3t−9/4), using the same z>2n rule. A formal partner z>H counts as used even though the row leaves only v. All partners so far lie above 3n/2.
- 31/20<t≤7/4: no partner needed. Choose coprime odd x in (3/4,31/40) and require x,v−x∈B_o. Both exceed 3n/4 and are ≤n, so order v inverse x leaves v alone.
- 7/4<t≤2: take odd z in (1, t−1/2), requiring x=v−z∈B_o. Order v inverse x leaves just z and v since v+x>H. These partners are below 3n/2.

**Step 15 [greedy proof, uses 12–14].** For each of the two separate partner ranges let L(t) be the specified interval length. In the upper range L is piecewise affine through (1,3/8), (5/4,1/4), (17/12,1/12), (3/2,1/4), (31/20,3/10).
The measure of {L≤u} is ≤22u/15 for all u≥0 (check the knots). The lower range has L=t−3/2 on (7/4,2], also satisfying this bound. Order v in each range by w=L(t)λ(v).
Uniformly for w>0, at most (49/100)nw multiples of four in the range have score ≤w for large n. Indeed, if w→0 the second moment gives O(nw²) since L≥1/12. Otherwise work along a subsequence with w bounded below. Truncate λ at odd primes ≤P. Outside ≤2n/(Pη) labels, Σ_{p|v,p>P}1/p≤η so truncated score is ≤w/(1−η) when true score ≤w. By CRT for each truncated pattern with density ρ among multiples of four and product λ₀, count at most 11nρw/(30(1−η)λ₀)+O_P(1). Sum using Σρ/λ₀≤13/10, send P→∞ then η↓0 and use 143/300<49/100.
There are d extra centers of class 2 modulo 4. Discard v with λ(v)≤100000(max(1,m)/n+n^{−1/3}), costing o(m) by Step 12 and zero for m=0. Each remaining v with partners has ≥nw/2−O(√n) candidates, losing at most 2d for required holes, 9m for reservations and (49/100)nw+d for earlier partners. This leaves a choice. The singleton range likewise has nλ(v)/80−O(√n) candidates before the 2d loss.
Thus ν≥M+d−b−o(m) plus 3m if e≥m/4, giving Step 11 in the first regime since d−e>m/2 when e<m/4.

**Step 16 [other limits, uses 2–15].** Suppose ν<k=|A| on a sequence n→∞. If k=o(n), Step 13's first price and Step 12 with s=k show only o(k) even holes ≤9n/10. Restrict Step 3 to v≤9n/5, losing at most those o(k) centers to B_e. Each odd low hole thus satisfies nλ(x)/5−O(√n)−o(k)<k, forcing |A_o|=o(k) too, impossible. So k≫n. By Steps 7–10 the even capacity is ≤(4/3)(7152877/9600000)k+O(log k) by iterating with ceilings. Hence |A_o|≫n.
If e=o(n), pass to a subsequence with |A_o|/M tending to α>0. For 0<α<1 Steps 4 and 6 have fixed positive slack in proportions (L bounded). Hence d_{|A_o|}≥|A_o|+Ω(n), by applying their bounds at a slightly larger rank threshold. Equivalently apply the estimates at i=|A_o|+o(n), where their slack exceeds the rank change, ruling out sublinear degree surplus. This contradicts Step 2.
If α=1 take odd x∈A_o with x/n→1/2 and λ(x)→1. Indeed every fixed left neighborhood has positive density of odd labels with λ>1−ε for fixed ε>0 by excluding primes through P then using Step 6's conditional tail count with fixed sufficiently large P. Diagonalize.
As in Step 7, the ordinary terminal rows at this x are disjoint after deleting x, now losing at most |B| rows to forced doubles. Hence ν≥φ(x)−|B|=n/2−|B|−o(n). Since k=n/4+o(n), this requires d=o(n). Steps 13–15 contradict failure. This exhausts e=o(n).

**Step 16b [sparse upper holes, uses 4,7,15–16].** In any such failure |B|≥k/91−o(n), hence |B|≫n. Here is the packing version of the chain count from high/ Steps 4–5, with proof included.
For each odd x∈A use P2 inverse x at coprime orders n+x<q≤2n. Besides x the only labels are jq,jq±x for j=1,2 clipped at H, separated at 2n+x between the two triples. Within each color ⌊q/x⌋ modulo three the rows are disjoint after deleting x: a collision needs order difference x,2x or x/2, the last impossible. Alternatively take all terminal orders 2n−x<q≤2n. Either way at most |B| rows hit forced doubles.
Thus, writing t=x/n and z=(k+|B|)/n+O(1/√n) with sufficiently large positive error, odd x∈A satisfy max(t,(1−t)/3)λ(x)≤z. Even x∈A satisfy tλ(x)/2≤z by Step 7. As in Step 15 truncate odd primes, paying ≤2n/(Pη) exceptions. In a pattern of density ρ and product λ₀ put u=z/((1−η)λ₀).
The even prefix through min(2u,1/2) has capacity ρn·min(2u,1/2)/3+O_P(log n), counting odd 2-adic valuations starting at 1. No odd root qualifies for u<1/4. Otherwise the entire lower even prefix is eligible. Adding a root increases capacity only with evenly many descendants through 1/2, so t∈⋃_{j≥0}(1/(4·4^j),1/(2·4^j)] and 1−3u≤t≤u.
The leading coefficient of ρn is thus at most 2u/3 below 1/4 and at most 1/6+(min(u,1/2)−1/4+min(1/12,max(0,3u−7/8)))/2 thereafter (the smaller intervals lie below 1/8 with total length 1/12). Both are ≤35u/46 by their affine endpoints. Summing, using (35/46)(13/10)=91/92 and taking limits as in Step 15 proves the claim.

**Step 17 [mixed theorem, uses 11–12,18–22].** If all but o(n) odd labels in (n/2,n] are holes (d=o(n)), with *arbitrary lower holes and arbitrary even holes*, then ν≥|A| eventually. Put e₀,e₂ for hole counts modulo four in classes 0,2 through n. We have

    |A|≤M−b+e₀,     ν≥M−b+max((105/104)e₀, c·n·max_{x∈S, x≡2 (4)}λ(x))−o(n)

for c=1/96, with empty maximum zero. Indeed each x counted by e₂ excludes its distinct odd half from A. If e=o(n) use Step 11. If e≫n and e₀≫n on a subsequence, the strict surplus suffices. If e≫n and e₀=o(n), Step 12 gives some x counted by e₂ with λ(x)≫1. This exhausts subsequences. Coordinates in Steps 18–22 are scaled by n when describing intervals, retaining integer congruences.

**Step 18 [two choices of base packing, uses 3,12,16].** For free v divisible by four in (1,2] except o(n), assign a row using v and no other extra except possibly
- base I: multiples of 8 above 2 and odd labels ≡1 mod 4 in (3/2,2],
- base II: multiples of 8 above 2, odd labels ≡1 mod 4 in (3/2,11/6], and odd labels above 2.
In base I through 3/2, or base II through 4/3, use S1 with q=v−x, ax≡−1 mod q, for a common odd hole x≡1 mod 4 approaching 1/2 from above with λ(x)→1 (Step 16 in that progression). Discard o(n) centers not coprime to x or with v+x above the stated upper endpoint.
Though x can exceed q, the band calculation of Step 3 still gives only x,v,v+x,2v clipped. Indeed x≤n, v+x<2n and v+2x<3n, so the lower neighbors x−q,2x,3x are out. We have 2v+x>H, and if 2v+x>3n then v+2x>H since 2x>n. All remaining images are disjoint across centers.
For larger centers v=4j use order v and inverse 2j−1. The holes 2j±1 are odd and coprime. Discard o(n) centers near endpoints (in particular v≤3n/2+2 in this upper part of base I) or with a required hole absent from B. The only other labels besides the center are 6j±1 clipped at H, disjoint across j and either clipped (base I) or above 2 (base II). Total M−b−o(n) in either choice.

**Step 19 [extra rows from a low even hole, uses 3,7,18].** Fix even x∈A and t=x/n. When 4|x take centers v≡3 mod 4 coprime to x in (1,2], using the ordinary/shift rule of Step 3. Its row formulas hold since v+x is odd and v>2x. After removing x the only possible labels are v,v±x,v+2x (all odd ≡3 mod 4), and 2v,2v±x (all ≡2 mod 4 above 2 when present). These avoid base I and F.
Odd collisions require differences x or 2x (v+2x occurs only above 2, so cannot equal any center minus x). Even collisions require x or x/2. Thus ⌊2v/x⌋ modulo three gives disjoint rows within each color. The best color gives nλ(x)/12−o(n) rows. Alternatively restricting to the terminal interval of Step 7 gives nλ(x)t/4−o(n). Use h(t)=max(1/12,t/4) here.
When x≡2 mod 4 instead take v≡1 mod 4 in (11/8,3/2]. Now v±x are 3 mod 4 and v+2x when present is above 2, while 2v,2v±x are clipped. The same three colors give nλ(x)/96−o(n) rows disjoint from base I.

**Step 20 [extra rows from an upper even hole, uses 17–18].** For x∈B even, t=x/n>1/2, take coprime P2 orders q≡3 mod 4 in (l,2] at inverse x, where

    l=1+t             (1/2<t≤5/8),
    l=9/4−t           (5/8<t≤3/4),
    l=9/8+t/2         (3/4<t≤1).

Only x,q,q−x,q+x occur after clipping since 2q−x>H. When q−x≤n require this odd label to be a hole, losing o(n) rows (q−x>n/2). The three extra images have disjoint ranges (below 3/2, above 3/2 through 2, and above 2). They avoid base I. For x≡2 mod 4 this already adds nλ(x)(2−l)/4−o(n) rows, more than the requested price.
For 4|x add all coprime odd orders q in (max(2−t,1+t/2),3/2]. Again q−x is an upper odd hole except for o(n) exclusions. Besides q and the holes only q+x,2q−x can occur, both above 2, with 2q−x≡2 mod 4. Hence these avoid base I. There are no collisions across either set of orders: the only q−x above n come from the first set and are <2n−x, below the second set. Upper images q+x are all odd and both upper maps injective.

**Step 21 [tail alternative, uses 18,20].** For 4|x with t>5/6 use base II and additionally take q≡1 mod 4 in (11/6,2]. All order arguments still hold, and even the smallest q in Step 20 has q+x>H since 1+3t/2>9/4. Thus the new base avoids every extra.
The net addition for each upper hole divisible by four is nλ(x)h(t)−o(n), with h(t)=(2−l)/4 + min(t−1/2,(1−t)/2)/2 + 1_{t>5/6}/24.
Its sublevel lengths on (1/2,1] are zero below 1/8 and ≤min(1/2,8u−1) at threshold u≥1/8. Check the linear pieces with breakpoints 1/2,5/8,2/3,3/4,5/6,1, including both sides of the jump and the plateau. All errors are uniform. Only *one* even hole is needed at a time.

**Step 22 [joint capacity, uses 12,17–21].** Put z=max h(x/n)λ(x) over holes divisible by four (zero for the empty set). We claim e₀/n≤(104/105)z+o(1). Use the truncation in Step 15. In each divisibility pattern at odd primes through P with product λ₀ and density ρ over odd roots, apart from ≤2n/(Pη) exceptions in total, eligible labels satisfy h(t)≤u=z/((1−η)λ₀).
Chain capacity in that pattern is ≤ρnf(u)+O_P(log n), where

    f(u)=0             for u<1/12,
         2u/3          for 1/12≤u<1/8,
         1/12+(8u−1)/6 for 1/8≤u<3/16,
         1/6           for u≥3/16.

Indeed the eligible lower multiples of four form a prefix through min(1/2,4u) once u≥1/12. Count positions of even 2-adic valuation ≥2, density Σ_{j≥1}2^{−2j−1}=1/6, since these are alternate positions starting at the first. An eligible upper label when u≥1/8 adds capacity only if the preceding lower chain has even length, again exactly at even valuation. Its eligible interval length is bounded in Step 21. CRT counts on each valuation and interval have bounded error depending on P.
Average first over divisibility by three: (2f(s)+f(3s/2))/3≤8s/9 by the affine endpoints (including upward jumps). The remaining mean reciprocal product is ≤(13/10)/(7/6). Hence e₀/n≤2/(Pη)+(104/105)z/(1−η)+o_P(1). Send P→∞ and then η↓0. Steps 18–21 give ν≥M−b+nz−o(n) and the separate bound from class 2, proving Step 17.

**Step 23 [failed mechanism, uses 1,3].** At n=16k, k≥1, S all odds plus all multiples of four in (n/2,n], even *unindexed* packing restricted to rows meeting A has maximum 2k, half of |A|=4k.
Such a residual row cannot contain an even hole y. S1 has a single blocker through n by its first band. P2 containing x∈A and y would have order q=x+y by opposite residues, so y+2x∈(n,2n] is a forced double of an odd upper hole. Every row meets 2[1,n] by pigeonhole on 0,2t,…,2nt, so the 2k free even labels v≡4 mod 8 in (n,2n] hit all these restricted residuals. Step 3 with x=1 attains 2k.
Unrestricted RPC succeeds: add the 2k P2 singleton extras q=2y±1 in (3n/2,2n) with 4|y and 3n/4≤y≤n. Invert y, so the only other hits are y,y±1 by clipping (only plus at the lower endpoint, minus at the upper). None clash with v±1 by residues modulo eight, or with upper lifts.

**Step 23b [failure of uniformity, uses 3,23].** At n=4m, m≥2, fix A all low odds, B_e={n}, and compare B_o empty versus full. Test indices residual for both have packing number m−1. They cannot use n (S1 then uses 2n, P2 requires q−n odd and low by the empty case so 2q−n is forced in the full case). Thus they meet the m−1 free multiples of four by the even grid, with equality by Step 3 at x=1. The empty case alone packs m using x=1 at all order centers 2 mod 4 in (n,2n] by the same disjointness since the conditional term is absent. The full case adds singleton 2n−1 to the common packing by Step 23.

**Step 24 [replay].** From the base repository root run `sh native/replays/sprint2_packing/reproduce.sh`. Direct arithmetic controls and finite bounds do not verify asymptotic arguments. Universal RPC and unrestricted U0 remain open here.
